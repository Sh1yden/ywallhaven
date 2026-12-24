"""Right panel: preview and properties of the selected wallpaper."""

import os
import time
from typing import Any, Callable, Dict, List

from flet import (
    AlertDialog,
    Alignment,
    Blur,
    BoxFit,
    ClipBehavior,
    Colors,
    Column,
    Container,
    CrossAxisAlignment,
    FilledButton,
    FilledTonalButton,
    GestureDetector,
    Icon,
    IconButton,
    Icons,
    Image,
    ListView,
    MainAxisAlignment,
    Matrix4,
    Offset,
    Padding,
    Row,
    Stack,
    Text,
    TextButton,
    Transform,
    UrlTarget,
)
from app.core import get_logger
from app.core.resources import register
from app.interface import bus
from app.service import WallhavenAPI
from app.service.wallpaper import is_supported as is_wallpaper_supported

_lg = get_logger()


class RightPanel(Container):
    """Preview and properties panel for the selected wallpaper."""

    PREVIEW_RADIUS = 12
    GAP = 12
    TAG_CHIP_LIMIT = 10
    ZOOM_MIN = 1.0
    ZOOM_MAX = 5.0
    ZOOM_WHEEL_STEP = 0.25
    ZOOM_BUTTON_STEP = 0.5
    PRESET_RESOLUTIONS = [
        (1920, 1080),
        (2560, 1440),
        (3440, 1440),
        (3840, 2160),
    ]

    def __init__(
        self,
        on_navigate: Callable[[int, int | None], Any] | None = None,
    ) -> None:
        """Build the panel; navigation stays a direct callback.

        Fullscreen prev/next needs the resolved wallpaper back, which
        fire-and-forget pubsub cannot return, so on_navigate is the
        one deliberate exception to the bus.

        Args:
            on_navigate: Resolver for adjacent gallery items.
        """
        super().__init__()
        self._on_navigate = on_navigate
        self._api_client = WallhavenAPI()
        register(self._api_client.close)
        self.expand = 1
        self.padding = 14
        self.bgcolor = Colors.SURFACE_CONTAINER
        self.border_radius = 16
        self.alignment = Alignment.CENTER
        self.content = self._build_empty_state()
        self._last_wallpaper: Dict[str, Any] | None = None
        self._current_index: int | None = None
        self._fullscreen_layer: Container | None = None
        self._fullscreen_image: Image | None = None
        self._backdrop_image: Image | None = None
        self._zoom_box: Container | None = None
        self._zoom = self.ZOOM_MIN
        self._zoom_origin: Offset | None = None
        self._pinch_base: float | None = None
        self._tags_fetch_generation = 0
        self._tags_expanded = False
        self._dialog: AlertDialog | None = None

    def did_mount(self) -> None:
        """Create and mount the fullscreen layer above the page."""
        super().did_mount()
        self._build_fullscreen_layer()
        self._subscribe_bus()
        self.page.overlay.append(self._fullscreen_layer)

    def will_unmount(self) -> None:
        """Remove the fullscreen layer from the page overlay.

        The HTTP client is intentionally NOT closed here (same
        reason as MiddlePanel: unmount/remount cycles must keep it
        usable; shutdown closing goes through close_all).
        """
        self._unsubscribe_bus()
        super().will_unmount()
        if (
            self._fullscreen_layer is not None
            and self._fullscreen_layer in self.page.overlay
        ):
            self.page.overlay.remove(self._fullscreen_layer)

    def _subscribe_bus(self) -> None:
        """Listen for preview/download/api-key bus topics."""
        page = getattr(self, "page", None)
        bus.subscribe(page, bus.TOPIC_PREVIEW, self._on_preview_message)
        bus.subscribe(
            page, bus.TOPIC_DOWNLOAD_REQUEST, self._on_download_request
        )
        bus.subscribe(page, bus.TOPIC_API_KEY, self._on_api_key_message)

    def _unsubscribe_bus(self) -> None:
        """Stop listening for preview/download/api-key bus topics."""
        page = getattr(self, "page", None)
        bus.unsubscribe(page, bus.TOPIC_PREVIEW)
        bus.unsubscribe(page, bus.TOPIC_DOWNLOAD_REQUEST)
        bus.unsubscribe(page, bus.TOPIC_API_KEY)

    def _on_preview_message(self, topic: str, message: Any) -> None:
        """Render a preview received over the bus.

        Args:
            topic: Bus topic (always TOPIC_PREVIEW here).
            message: {"wallpaper": dict, "index": int | None} payload.
        """
        payload = message or {}
        wallpaper = payload.get("wallpaper")
        if wallpaper is None:
            return
        self.update_preview(wallpaper, payload.get("index"))

    def _on_download_request(
        self, topic: str, message: Any
    ) -> None:
        """Open the resolution dialog for a bus download request.

        Args:
            topic: Bus topic (always TOPIC_DOWNLOAD_REQUEST here).
            message: {"wallpaper": dict} payload.
        """
        self.request_download((message or {}).get("wallpaper"))

    def _on_api_key_message(self, topic: str, message: Any) -> None:
        """Apply an API key received over the bus.

        Args:
            topic: Bus topic (always TOPIC_API_KEY here).
            message: {"api_key": str} payload.
        """
        self.set_api_key((message or {}).get("api_key", ""))

    # Public API ----------------------------------------------------

    def set_api_key(self, api_key: str) -> None:
        """Update the API key used for wallpaper detail requests.

        Args:
            api_key: New Wallhaven API key or an empty string.
        """
        _lg.debug("Updating the API key of the right panel client.")
        self._api_client.apik = api_key

    def update_preview(
        self, wallpaper: Dict[str, Any], index: int | None = None
    ) -> None:
        """Show the preview and properties of a wallpaper.

        Args:
            wallpaper: Wallpaper dict from the Wallhaven API.
            index: Index of the wallpaper in the loaded grid cache.
        """
        start = time.perf_counter()
        self._last_wallpaper = wallpaper
        self._tags_expanded = False
        if index is not None:
            self._current_index = index

        if (
            self._fullscreen_layer is not None
            and self._fullscreen_layer.visible
        ):
            self._refresh_fullscreen_image()

        self.content = Column(
            expand=True,
            spacing=self.GAP,
            controls=[
                self._build_preview(wallpaper),
                self._build_properties_view(wallpaper),
                self._build_download_button(),
            ],
        )
        self.update()
        _lg.debug(
            f"Preview rendered in "
            f"{(time.perf_counter() - start) * 1000:.0f} ms."
        )

        self.page.run_task(self._load_tags, wallpaper)

    async def _load_tags(self, wallpaper: Dict[str, Any]) -> None:
        """Fetch and render the clickable tags of a wallpaper.

        The search endpoint omits tags, so the wallpaper detail is
        fetched separately and the tag chips are rendered once known.

        Args:
            wallpaper: Wallpaper dict from the search results.
        """
        wallpaper_id = wallpaper.get("id")
        if not wallpaper_id or wallpaper.get("tags"):
            return

        generation = self._tags_fetch_generation + 1
        self._tags_fetch_generation = generation
        try:
            detail = await self._api_client.get_wallpaper(wallpaper_id)
        except Exception as e:
            _lg.warning(f"Failed to fetch tags for {wallpaper_id}: {e}", exc_info=True)
            return

        if generation != self._tags_fetch_generation:
            return
        if wallpaper is not self._last_wallpaper:
            return

        tags = (detail or {}).get("tags")
        if not tags:
            return

        wallpaper["tags"] = tags
        self.content = Column(
            expand=True,
            spacing=self.GAP,
            controls=[
                self._build_preview(wallpaper),
                self._build_properties_view(wallpaper),
                self._build_download_button(),
            ],
        )
        self.update()

    def _build_download_button(self) -> Container:
        """Build the download row with the set-as-wallpaper button.

        C3: Sticky container with the expanded download button plus
        the platform wallpaper button. On unsupported platforms
        (e.g. Android) the wallpaper button is omitted entirely
        (not just disabled); availability comes from the wallpaper
        service backend, never from a ``sys.platform`` check here.
        """
        download = FilledButton(
            content="Download",
            icon=Icons.DOWNLOAD,
            height=48,
            expand=True,
            on_click=self._handle_download_click,
        )
        controls: List[Any] = [download]
        if is_wallpaper_supported():
            controls.append(
                IconButton(
                    icon=Icons.WALLPAPER,
                    tooltip="Set as Wallpaper",
                    icon_size=22,
                    on_click=self._handle_wallpaper_click,
                ),
            )
        return Container(
            padding=Padding(top=8, right=0, bottom=0, left=0),
            content=Row(
                spacing=8,
                vertical_alignment="center",
                controls=controls,
            ),
        )

    def _handle_download_click(self, e) -> None:
        """Open the resolution chooser for the current wallpaper.

        Args:
            e: Click event from the download button.
        """
        self.request_download(self._last_wallpaper)

    def _handle_wallpaper_click(self, e) -> None:
        """Set the current wallpaper as the desktop background.

        Only reachable on supported platforms (the button is
        hidden elsewhere). The async installer runs via bus +
        page.run_task in flet_app.

        Args:
            e: Click event from the wallpaper button.
        """
        wallpaper = self._last_wallpaper
        if wallpaper is None:
            return
        url = wallpaper.get("path") or ""
        if not url:
            return
        bus.publish(
            getattr(self, "page", None),
            bus.TOPIC_SET_WALLPAPER,
            {"url": url},
        )

    def request_download(
        self, wallpaper: Dict[str, Any] | None
    ) -> None:
        """Show the resolution chooser for the given wallpaper.

        Args:
            wallpaper: Wallpaper dict from the search results.
        """
        if wallpaper is None:
            return

        self._last_wallpaper = wallpaper
        self._show_resolution_dialog(wallpaper)

    def _show_resolution_dialog(self, wallpaper: Dict[str, Any]) -> None:
        """Show the resolution chooser dialog for a wallpaper.

        When the search response lacks the wallpaper dimensions, the
        detail endpoint is polled in the background and the dialog is
        refreshed with the resolution presets once they are known.

        Args:
            wallpaper: Wallpaper dict from the search results.
        """
        width = int(wallpaper.get("dimension_x") or 0)
        height = int(wallpaper.get("dimension_y") or 0)

        base, ext = self._file_parts(wallpaper)
        controls: List[Any] = [
            self._resolution_option("Original", None, base, ext),
        ]
        if width and height:
            controls.extend(
                self._resolution_option(f"{w}x{h}", (w, h), base, ext)
                for w, h in self.PRESET_RESOLUTIONS
                if w <= width and h <= height
            )

        dialog = AlertDialog(
            modal=False,
            barrier_color=Colors.TRANSPARENT,
            title=Text("Download wallpaper"),
            actions_alignment=MainAxisAlignment.CENTER,
            actions=[
                TextButton("Cancel", on_click=self._close_dialog),
            ],
            content=Column(
                tight=True,
                spacing=8,
                controls=controls,
            ),
            on_dismiss=self._close_dialog,
        )
        # Dismissible non-modal dialog: a click outside it closes it via
        # the managed on_dismiss handler, Cancel stops it directly. Both
        # live in page._dialogs handled by show_dialog()/pop_dialog().
        self._close_dialog()
        self._dialog = dialog
        self.page.show_dialog(dialog)

        if not width or not height:
            self.page.run_task(
                self._load_resolution_details, wallpaper, dialog
            )

    async def _load_resolution_details(
        self, wallpaper: Dict[str, Any], dialog: AlertDialog
    ) -> None:
        """Fetch the missing wallpaper dimensions and refresh the dialog.

        Args:
            wallpaper: Wallpaper dict from the search results.
            dialog: The open resolution chooser to refresh.
        """
        detail = await self._api_client.get_wallpaper(
            str(wallpaper.get("id", ""))
        )
        if not detail:
            return

        if dialog is not self._dialog or not dialog.open:
            return

        width = int(detail.get("dimension_x") or 0)
        height = int(detail.get("dimension_y") or 0)
        if not width or not height:
            return

        wallpaper["dimension_x"] = width
        wallpaper["dimension_y"] = height
        base, ext = self._file_parts(wallpaper)
        dialog.content = Column(
            tight=True,
            spacing=8,
            controls=[
                self._resolution_option("Original", None, base, ext),
                *(
                    self._resolution_option(f"{w}x{h}", (w, h), base, ext)
                    for w, h in self.PRESET_RESOLUTIONS
                    if w <= width and h <= height
                ),
            ],
        )
        dialog.update()

    def _file_parts(
        self, wallpaper: Dict[str, Any]
    ) -> tuple[str, str]:
        """Split the wallpaper file name into base and extension.

        Args:
            wallpaper: Wallpaper dict from the search results.

        Returns:
            Tuple of the base name and the extension with the dot.
        """
        file_name = WallhavenAPI.build_filename(wallpaper)
        return os.path.splitext(file_name)

    def _close_dialog(self, e=None) -> None:
        """Close the resolution chooser dialog.

        The dialog is managed by page.show_dialog()/pop_dialog(): an
        outside click closes it through the managed on_dismiss handler,
        the Cancel/resolution buttons close it directly.

        Args:
            e: Optional click event from the cancel button or dismiss.
        """
        if e is not None:
            source = (
                "cancel/resolution button"
                if getattr(e, "control", None) is not None
                else "dismiss (outside click)"
            )
            _lg.debug(f"Closing resolution dialog from {source}.")
        self._dialog = None
        self.page.pop_dialog()

    def _resolution_option(
        self,
        label: str,
        size: tuple[int, int] | None,
        base: str,
        ext: str,
    ) -> FilledButton:
        """Build a resolution option button for the download dialog.

        Args:
            label: Human-readable resolution label.
            size: Requested pixel size, or None for the original file.
            base: File name without extension.
            ext: Original file extension (with the leading dot).

        Returns:
            Button that triggers the download in the given resolution.
        """
        file_name = f"{base}{ext}" if size is None else f"{base}-{label}.jpg"

        def choose(e, size=size, file_name=file_name) -> None:
            self._close_dialog(e)
            bus.publish(
                getattr(self, "page", None),
                bus.TOPIC_DOWNLOAD,
                {
                    "url": self._last_wallpaper.get("path", ""),
                    "file_name": file_name,
                    "size": size,
                },
            )

        return FilledButton(
            content=label,
            width=240,
            height=38,
            on_click=choose,
        )

    # Private builders ----------------------------------------------

    def _build_empty_state(self) -> Container:
        """Build the placeholder shown when nothing is selected.

        C3: Centered icon + two lines + hint.
        """
        return Container(
            alignment=Alignment.CENTER,
            content=Column(
                tight=True,
                horizontal_alignment=CrossAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    Container(
                        width=64,
                        height=64,
                        border_radius=32,
                        bgcolor=Colors.SURFACE_CONTAINER_HIGHEST,
                        alignment=Alignment.CENTER,
                        content=Text(
                            "🖼️",
                            size=28,
                        ),
                    ),
                    Text(
                        "Select a wallpaper",
                        size=14,
                        weight="w700",
                        color=Colors.ON_SURFACE,
                        text_align="center",
                    ),
                    Text(
                        "Click any thumbnail to preview\ndouble-click to download",
                        size=11,
                        color=Colors.ON_SURFACE_VARIANT,
                        text_align="center",
                    ),
                ],
            ),
        )

    def _build_preview(self, wallpaper: Dict[str, Any]) -> Container:
        """Build the rounded preview container for a wallpaper.

        C3: 16px radius, surface container high, subtle border.

        Args:
            wallpaper: Wallpaper dict from the Wallhaven API.

        Returns:
            Rounded container with the full-size image.
        """
        small_thumb = (wallpaper.get("thumbs") or {}).get("small")
        return Container(
            expand=True,
            border_radius=16,
            clip_behavior=ClipBehavior.HARD_EDGE,
            bgcolor=Colors.SURFACE_CONTAINER_HIGHEST,
            border=None,
            on_click=self.open_fullscreen,
            content=Stack(
                expand=True,
                controls=[
                    Image(
                        src=wallpaper.get("path"),
                        fit=BoxFit.COVER,
                        expand=True,
                        border_radius=16,
                        placeholder_src=small_thumb,
                        gapless_playback=True,
                    ),
                    Container(
                        alignment=Alignment.BOTTOM_RIGHT,
                        padding=8,
                        content=Container(
                            padding=6,
                            border_radius=20,
                            bgcolor=Colors.BLACK_54,
                            content=IconButton(
                                icon=Icons.OPEN_IN_FULL,
                                icon_size=16,
                                icon_color=Colors.WHITE,
                                bgcolor=Colors.TRANSPARENT,
                                on_click=self.open_fullscreen,
                            ),
                        ),
                    ),
                ],
            ),
        )

    def _build_fullscreen_layer(self) -> Container:
        """Build the modernized fullscreen overlay shown on preview click.

        The wallpaper is centered with generous window margins, the area
        behind it is blurred and dimmed to remove black bars, and the
        previous / close / next buttons are placed in a centered row
        below the image.

        Returns:
            Fullscreen container with the wallpaper image.
        """
        self._fullscreen_image = Image(
            src="",
            fit=BoxFit.CONTAIN,
            expand=True,
        )

        self._backdrop_image = Image(
            src="",
            fit=BoxFit.COVER,
            expand=True,
        )

        self._backdrop = Container(
            expand=True,
            clip_behavior=ClipBehavior.HARD_EDGE,
            content=self._backdrop_image,
        )

        self._zoom_box = Container(
            transform=None,
            content=self._fullscreen_image,
        )
        zoom_detector = GestureDetector(
            on_scroll=self._on_zoom_scroll,
            on_scale_start=self._on_pinch_start,
            on_scale_update=self._on_pinch_update,
            content=self._zoom_box,
        )

        self._fullscreen_layer = Container(
            visible=False,
            expand=True,
            content=Stack(
                expand=True,
                controls=[
                    self._backdrop,
                    Container(
                        expand=True,
                        bgcolor=Colors.BLACK_54,
                        blur=Blur(24, 24),
                    ),
                    Column(
                        expand=True,
                        horizontal_alignment=CrossAxisAlignment.CENTER,
                        controls=[
                            Container(
                                expand=True,
                                padding=Padding(
                                    top=36, right=36, bottom=14, left=36
                                ),
                                alignment=Alignment.CENTER,
                                on_click=self._on_fullscreen_tap,
                                content=zoom_detector,
                            ),
                            Row(
                                spacing=12,
                                alignment=MainAxisAlignment.CENTER,
                                controls=[
                                    self._nav_button(
                                        Icons.CHEVRON_LEFT,
                                        self._go_previous,
                                    ),
                                    self._nav_button(
                                        Icons.ZOOM_OUT,
                                        self.zoom_out,
                                    ),
                                    self._nav_button(
                                        Icons.ZOOM_IN,
                                        self.zoom_in,
                                    ),
                                    self._nav_button(
                                        Icons.RESTART_ALT,
                                        self.zoom_reset,
                                    ),
                                    self._nav_button(
                                        Icons.CLOSE,
                                        self.close_fullscreen,
                                    ),
                                    self._nav_button(
                                        Icons.CHEVRON_RIGHT,
                                        self._go_next,
                                    ),
                                ],
                            ),
                        ],
                    ),
                ],
            ),
        )

        return self._fullscreen_layer

    def _nav_button(self, icon: Any, handler) -> IconButton:
        """Build a fullscreen navigation button.

        Args:
            icon: Icon to show on the button.
            handler: Click handler for the button.

        Returns:
            Rounded half-transparent navigation button.
        """
        return IconButton(
            icon=icon,
            icon_color=Colors.WHITE,
            icon_size=40,
            padding=10,
            bgcolor=Colors.BLACK_26,
            on_click=handler,
        )

    def _refresh_fullscreen_image(self) -> None:
        """Update the fullscreen image and its blurred backdrop.

        The backdrop reuses the full-size source so both layers stay
        in sync and no half-blurred thumbnail shows up at the edges.
        """
        if self._last_wallpaper is None or self._fullscreen_layer is None:
            return

        src = self._last_wallpaper.get("path")
        self._fullscreen_image.src = src
        self._backdrop_image.src = src
        self._reset_zoom()

    def _apply_zoom(self, anchor: Offset | None = None) -> None:
        """Clamp the zoom level and push it to the zoom container.

        Zooming anchors at the given point (e.g. the cursor), so the
        pixel under the pointer stays put; without an anchor the view
        scales around its center.

        Args:
            anchor: Point to zoom towards, in local pixels, or None
                for the previously used anchor (center by default).
        """
        self._zoom = max(self.ZOOM_MIN, min(self.ZOOM_MAX, self._zoom))
        if anchor is not None:
            self._zoom_origin = anchor
        if self._zoom_box is not None:
            if self._zoom <= self.ZOOM_MIN:
                self._zoom_box.transform = None
            elif self._zoom_origin is not None:
                self._zoom_box.transform = Transform(
                    matrix=Matrix4.diagonal3_values(
                        self._zoom, self._zoom, 1.0
                    ),
                    origin=self._zoom_origin,
                )
            else:
                self._zoom_box.transform = Transform(
                    matrix=Matrix4.diagonal3_values(
                        self._zoom, self._zoom, 1.0
                    ),
                    alignment=Alignment.CENTER,
                )
            try:
                self._zoom_box.update()
            except Exception as e:
                _lg.debug(f"Zoom update deferred: {e}")

    def zoom_in(self, e=None) -> None:
        """Zoom the fullscreen image in by one button step."""
        self._zoom += self.ZOOM_BUTTON_STEP
        self._apply_zoom()

    def zoom_out(self, e=None) -> None:
        """Zoom the fullscreen image out by one button step."""
        self._zoom -= self.ZOOM_BUTTON_STEP
        self._apply_zoom()

    def zoom_reset(self, e=None) -> None:
        """Reset the fullscreen zoom to 1.0."""
        self._reset_zoom()

    def _reset_zoom(self) -> None:
        """Reset the zoom level without touching the image source."""
        self._zoom = self.ZOOM_MIN
        self._zoom_origin = None
        self._pinch_base = None
        if self._zoom_box is not None:
            self._zoom_box.transform = None
            try:
                self._zoom_box.update()
            except Exception as e:
                _lg.debug(f"Zoom reset deferred: {e}")

    @staticmethod
    def _event_point(value: Any) -> Offset | None:
        """Extract a local pixel point from a gesture event.

        Args:
            value: Event with local_position/local_focal_point Offset.

        Returns:
            Offset with the point, or None when unavailable.
        """
        for attr in ("local_position", "local_focal_point"):
            point = getattr(value, attr, None)
            if point is not None:
                try:
                    return Offset(float(point.x), float(point.y))
                except (TypeError, ValueError, AttributeError):
                    return None
        return None

    def _on_zoom_scroll(self, e) -> None:
        """Zoom towards the cursor (up zooms in, down zooms out)."""
        delta = getattr(getattr(e, "scroll_delta", None), "y", 0) or 0
        if delta < 0:
            self._zoom += self.ZOOM_WHEEL_STEP
        elif delta > 0:
            self._zoom -= self.ZOOM_WHEEL_STEP
        else:
            return
        self._apply_zoom(self._event_point(e))

    def _on_pinch_start(self, e) -> None:
        """Remember the zoom level a pinch gesture starts from."""
        self._pinch_base = self._zoom

    def _on_pinch_update(self, e) -> None:
        """Scale the zoom relative to the pinch gesture start."""
        base = self._pinch_base
        if base is None:
            base = self._zoom
            self._pinch_base = base
        self._zoom = base * (getattr(e, "scale", 1.0) or 1.0)
        self._apply_zoom(self._event_point(e))

    def _on_fullscreen_tap(self, e) -> None:
        """Close on background tap, but never on a misclick while zoomed."""
        if self._zoom > self.ZOOM_MIN:
            _lg.debug("Fullscreen tap ignored while zoomed.")
            return
        self.close_fullscreen(e)

    def open_fullscreen(self, e) -> None:
        """Show the current wallpaper image in fullscreen.

        Args:
            e: Click event from the preview container.
        """
        if self._last_wallpaper is None or self._fullscreen_layer is None:
            return

        _lg.debug(f"Fullscreen opened for {self._last_wallpaper.get('id')}.")
        self._refresh_fullscreen_image()
        self._fullscreen_layer.visible = True
        self._fullscreen_layer.update()

    def close_fullscreen(self, e) -> None:
        """Hide the fullscreen overlay.

        Args:
            e: Click event from the fullscreen layer.
        """
        if self._fullscreen_layer is None:
            return

        _lg.debug("Fullscreen closed.")
        self._reset_zoom()
        # Release the bitmaps: visibility alone keeps both Image
        # sources (and the blurred backdrop) in the Flutter cache.
        if self._fullscreen_image is not None:
            self._fullscreen_image.src = ""
        if self._backdrop_image is not None:
            self._backdrop_image.src = ""
        self._fullscreen_layer.visible = False
        self._fullscreen_layer.update()

    def _go_previous(self, e) -> None:
        """Show the previous wallpaper in fullscreen.

        Args:
            e: Click event from the previous button.
        """
        self.page.run_task(self._navigate, -1)

    def _go_next(self, e) -> None:
        """Show the next wallpaper in fullscreen.

        Args:
            e: Click event from the next button.
        """
        self.page.run_task(self._navigate, 1)

    async def _navigate(self, delta: int) -> None:
        """Move to an adjacent wallpaper and refresh the fullscreen view.

        Args:
            delta: Direction and step of the navigation.
        """
        if self._on_navigate is None:
            return

        _lg.debug(f"Fullscreen navigate: delta={delta}.")
        result = await self._on_navigate(delta, self._current_index)
        if not result:
            return

        index, wallpaper = result
        if index == self._current_index:
            return

        self.update_preview(wallpaper, index)
        if self._fullscreen_layer is not None:
            self._fullscreen_layer.update()

    def _build_properties_view(self, wallpaper: Dict[str, Any]) -> ListView:
        """Build a scrollable properties list for the right panel.

        The properties and tags are placed in a scrollable list so the
        download button stays pinned at the bottom of the panel.

        Args:
            wallpaper: Wallpaper dict from the API.

        Returns:
            Scrollable list view with all the property rows.
        """
        return ListView(
            expand=True,
            spacing=6,
            controls=[c for c in self._build_properties(wallpaper)],
        )

    def _build_properties(self, wallpaper: Dict[str, Any]) -> List[Any]:
        """Build the properties controls from a wallpaper dict.

        Args:
            wallpaper: Wallpaper dict from the Wallhaven API.

        Returns:
            List with property rows, colors, tags and links.
        """
        rows = [
            self._make_row("Resolution", wallpaper.get("resolution")),
            self._make_row("Aspect ratio", wallpaper.get("ratio")),
            self._make_row(
                "File size",
                self._format_size(wallpaper.get("file_size")),
            ),
            self._make_row("Type", wallpaper.get("file_type")),
            self._make_row("Category", wallpaper.get("category")),
            self._make_row("Purity", wallpaper.get("purity")),
            self._make_row("Views", wallpaper.get("views")),
            self._make_row("Favorites", wallpaper.get("favorites")),
            self._make_row("Added", wallpaper.get("created_at")),
        ]

        controls: List[Any] = [row for row in rows if row is not None]
        controls.append(self._make_colors_row(wallpaper.get("colors")))
        controls.append(self._make_tags_row(wallpaper.get("tags")))
        controls.append(self._make_links_row(wallpaper))

        return [c for c in controls if c is not None]

    @staticmethod
    def _make_row(label: str, value: Any) -> Row | None:
        """Build a single label/value row.

        Args:
            label: Property label.
            value: Property value.

        Returns:
            Row with label and value, or None if the value is missing.
        """
        if value is None or value == "":
            return None

        return Row(
            spacing=8,
            controls=[
                Text(
                    label,
                    width=110,
                    size=12,
                    color=Colors.ON_SURFACE_VARIANT,
                    weight="w500",
                ),
                Text(
                    str(value),
                    size=12,
                    selectable=True,
                    expand=True,
                    color=Colors.ON_SURFACE,
                ),
            ],
        )

    @staticmethod
    def _format_size(size: Any) -> str | None:
        """Format a file size in bytes as a human-readable string.

        Args:
            size: File size in bytes.

        Returns:
            Formatted size in MB, or None if the size is missing.
        """
        if size is None:
            return None

        return f"{int(size) / (1024 * 1024):.2f} MB"

    def _make_colors_row(self, colors: Any) -> Row | None:
        """Build a row of clickable color dots.

        Each dot publishes its hex on the color bus topic,
        which the left panel turns into a color filter search.

        Args:
            colors: List of hex color strings.

        Returns:
            Wrapped row with color dots, or None if no colors.
        """
        if not colors:
            return None

        dots: List[Any] = []
        for color in colors:
            dot = Container(
                width=18,
                height=18,
                border_radius=9,
                bgcolor=color,
                tooltip=self._color_tooltip(color),
            )
            if self._normalize_color(color) is None:
                dots.append(dot)
            else:
                dots.append(
                    GestureDetector(
                        on_tap=self._make_color_handler(color),
                        content=dot,
                    )
                )
        if not dots:
            return None
        return Row(
            wrap=True,
            spacing=6,
            run_spacing=6,
            controls=dots,
        )

    @staticmethod
    def _normalize_color(raw: Any) -> str | None:
        """Normalize a raw color value to a 6-char hex string.

        Args:
            raw: Raw color value from the API (with or w/o '#').

        Returns:
            Lowercase hex without '#', or None when invalid.
        """
        if raw is None:
            return None
        text = str(raw).strip().lstrip("#").lower()
        if len(text) != 6:
            return None
        if any(c not in "0123456789abcdef" for c in text):
            return None
        return text

    @staticmethod
    def _color_tooltip(raw: Any) -> str | None:
        """Return a tooltip text for a color dot, if valid."""
        norm = RightPanel._normalize_color(raw)
        return f"#{norm}" if norm else None

    def _make_color_handler(self, color: Any) -> Callable:
        """Return a tap handler running a color search.

        Args:
            color: Raw color value of the dot.

        Returns:
            Click handler publishing the normalized hex.
        """

        def handler(e) -> None:
            self._open_color(color)

        return handler

    def _open_color(self, color: Any) -> None:
        """Publish a color search for the given dot.

        Args:
            color: Raw color value of the dot.
        """
        norm = self._normalize_color(color)
        if norm:
            bus.publish(
                getattr(self, "page", None),
                bus.TOPIC_COLOR,
                {"color": norm},
            )

    def _make_tags_row(self, tags: Any) -> Row | None:
        """Build a row of clickable tag chips.

        When there are more tags than :attr:`TAG_CHIP_LIMIT`, only the
        first chips are rendered together with a "+N more" button that
        reveals the rest (see :meth:`_expand_tags`).

        Args:
            tags: List of tag dicts from the API.

        Returns:
            Wrapped row with tag chips, or None if no tags are present.
        """
        if not tags:
            return None

        visible_tags = (
            list(tags)
            if self._tags_expanded
            else list(tags)[: self.TAG_CHIP_LIMIT]
        )
        hidden_count = len(tags) - len(visible_tags)

        chips = [
            GestureDetector(
                on_tap=self._make_tag_handler(tag),
                content=Container(
                    padding=Padding(top=6, right=10, bottom=6, left=10),
                    border_radius=20,
                    bgcolor=Colors.SURFACE_CONTAINER_HIGHEST,
                    border=None,
                    content=Text(
                        tag.get("name", ""),
                        size=11,
                        color=Colors.ON_SURFACE,
                        weight="w500",
                    ),
                ),
            )
            for tag in visible_tags
        ]

        if hidden_count > 0:
            chips.append(
                TextButton(
                    content=f"+{hidden_count} more",
                    on_click=self._expand_tags,
                )
            )

        return Row(
            wrap=True,
            spacing=6,
            run_spacing=6,
            controls=chips,
        )

    def _make_tag_handler(self, tag: Dict[str, Any]) -> Callable:
        """Return an async-safe tap handler for a single tag chip.

        Args:
            tag: Tag dict from the API.

        Returns:
            Click handler that opens the tag search.
        """
        name = tag.get("name", "")

        def handler(e) -> None:
            self._open_tag(name)

        return handler

    def _open_tag(self, name: str) -> None:
        """Run a search for the given tag.

        Args:
            name: Tag name to search for.
        """
        if name:
            bus.publish(
                getattr(self, "page", None),
                bus.TOPIC_TAG,
                {"name": name},
            )

    def _expand_tags(self, e) -> None:
        """Show the full list of tag chips for the current wallpaper.

        Args:
            e: Click event from the "+N more" button.
        """
        if self._last_wallpaper is None:
            return

        self._tags_expanded = True
        self.content = Column(
            expand=True,
            spacing=self.GAP,
            controls=[
                self._build_preview(self._last_wallpaper),
                self._build_properties_view(self._last_wallpaper),
                self._build_download_button(),
            ],
        )
        self.update()

    def show_collection(
        self,
        collection: Dict[str, Any] | None,
        folder: Dict[str, Any] | None = None,
        folder_count: int = 0,
    ) -> None:
        """Show the properties of a collection or a folder.

        Replaces the wallpaper preview content; returning to the
        gallery preview goes through :meth:`update_preview` again.

        Args:
            collection: Collection dict from the favorites store.
            folder: Linked folder entry (when a folder is selected).
            folder_count: Scanned photo count of the folder.
        """
        from app.interface.components.collections_panel import (
            resolve_cover,
        )

        if collection is None and folder is None:
            return
        if folder is not None:
            header: Any = Text(
                folder.get("name", "?"),
                size=16,
                weight="w700",
                color=Colors.ON_SURFACE,
            )
            props = [
                self._make_row("Path", folder.get("path", "")),
                self._make_row("Photos", folder_count),
            ]
            actions = self._download_action("folder", folder.get("id", ""))
        else:
            assert collection is not None
            walls = collection.get("wallpapers") or []
            settings = collection.get("settings") or {}
            kind, value = resolve_cover(collection)
            header = self._collection_cover(kind, value)
            count = len(walls)
            noun = "wallpaper" if count == 1 else "wallpapers"
            props = [
                self._make_row(
                    "Name", collection.get("name", "?")
                ),
                self._make_row("Wallpapers", f"{count} {noun}"),
                self._make_row(
                    "Slideshow",
                    "on" if settings.get("slideshow") else "off",
                ),
                self._make_row(
                    "Interval", f"{settings.get('interval', 300)}s"
                ),
                self._make_row(
                    "Order", settings.get("order", "sequential")
                ),
            ]
            actions = self._collection_actions(collection, count)
            actions = [
                *self._download_action(
                    "collection", collection.get("id", "")
                ),
                *actions,
            ]
            if count == 0:
                props = [
                    Text(
                        "Add wallpapers to favorites <3",
                        size=12,
                        color=Colors.ON_SURFACE_VARIANT,
                        text_align="center",
                    ),
                    *props,
                ]
        self.content = Column(
            expand=True,
            spacing=self.GAP,
            controls=[
                header,
                ListView(
                    expand=True,
                    spacing=6,
                    controls=[c for c in props if c is not None],
                ),
                *actions,
            ],
        )
        try:
            self.update()
        except Exception as e:
            _lg.debug(f"Collection view update deferred: {e}")

    def _collection_cover(self, kind: str, value: Any) -> Container:
        """Build the cover preview of a collection."""
        if kind == "image" and value:
            content: Any = Image(
                src=value,
                fit=BoxFit.COVER,
                expand=True,
                border_radius=16,
                error_content=Icon(
                    Icons.BROKEN_IMAGE,
                    color=Colors.OUTLINE_VARIANT,
                    size=24,
                ),
            )
        else:
            icon_name = "FAVORITE" if kind == "heart" else value
            content = Container(
                expand=True,
                alignment=Alignment.CENTER,
                content=Icon(
                    getattr(Icons, str(icon_name), Icons.IMAGE),
                    size=48,
                    color=Colors.PRIMARY,
                ),
            )
        return Container(
            expand=True,
            border_radius=16,
            clip_behavior=ClipBehavior.HARD_EDGE,
            bgcolor=Colors.SURFACE_CONTAINER_HIGHEST,
            content=content,
        )

    def _download_action(self, kind: str, item_id: str) -> List[Any]:
        """Build the download-all button for a collection/folder."""
        return [
            FilledTonalButton(
                content="Download all",
                icon=Icons.DOWNLOAD,
                on_click=lambda e: bus.publish(
                    getattr(self, "page", None),
                    bus.TOPIC_COLLECTION_DOWNLOAD,
                    {"kind": kind, "id": item_id},
                ),
            ),
        ]

    def is_fullscreen_open(self) -> bool:
        """Return True while the fullscreen overlay is visible."""
        layer = self._fullscreen_layer
        return bool(layer is not None and layer.visible)

    def _collection_actions(
        self, collection: Dict[str, Any], count: int
    ) -> List[Any]:
        """Build delete/clear buttons for a collection."""
        _ = count
        buttons: List[Any] = [
            FilledTonalButton(
                content="Clear",
                icon=Icons.DELETE_SWEEP,
                on_click=lambda e: bus.publish(
                    getattr(self, "page", None),
                    bus.TOPIC_COLLECTION_CLEAR,
                    {"id": collection.get("id", "")},
                ),
            ),
        ]
        if not collection.get("builtin", False):
            buttons.append(
                FilledTonalButton(
                    content="Delete",
                    icon=Icons.DELETE,
                    on_click=lambda e: bus.publish(
                        getattr(self, "page", None),
                        bus.TOPIC_COLLECTION_DELETE,
                        {"id": collection.get("id", "")},
                    ),
                )
            )
        return [
            Container(
                padding=Padding(top=8, right=0, bottom=0, left=0),
                content=Row(
                    spacing=8,
                    controls=buttons,
                ),
            )
        ]

    def _make_links_row(self, wallpaper: Dict[str, Any]) -> Row | None:
        """Build compact buttons for a wallpaper links.

        Args:
            wallpaper: Wallpaper dict from the Wallhaven API.

        Returns:
            Wrapped row with compact link buttons, or None if no links exist.
        """
        links = {
            "Page": wallpaper.get("url"),
            "Short": wallpaper.get("short_url"),
            "Source": wallpaper.get("source"),
        }
        links = {k: v for k, v in links.items() if v}

        if not links:
            return None

        return Row(
            wrap=True,
            spacing=8,
            run_spacing=6,
            controls=[
                FilledTonalButton(
                    height=28,
                    content=Text(label, size=11),
                    icon=Icons.OPEN_IN_NEW,
                    on_click=self._make_launcher(url),
                )
                for label, url in links.items()
            ],
        )

    def _make_launcher(self, url: str) -> Callable:
        """Return a handler that opens the URL in the system browser.

        Args:
            url: URL to open.

        Returns:
            Async click handler for the link control.
        """

        async def _launch(e) -> None:
            await self.page.launch_url(
                url,
                web_popup_window_name=UrlTarget.BLANK,
            )

        return _launch
