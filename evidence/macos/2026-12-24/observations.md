# Reference machine observations

Date: 24 December 2026. Evidence class: observed configuration. OS and hardware come from `sw_vers` and allowlisted `system_profiler` fields. Settings were read through the native accessibility interface in System Settings. No preference values were changed.

## Hardware and OS

| Field | Reported value |
| --- | --- |
| OS | macOS 27.2.1 |
| Build | 26B131 |
| Model identifier | Mac17,9 |
| Chip / graphics label | Apple M5 Pro |
| Physical memory | 24 GB |
| CPU layout text | `proc 15:5:10:0` |
| Display type | Built-in Liquid Retina XDR |
| Main display / online | Yes / yes |
| Actual mode, refresh, scale, HDR mode | Not established by the retained fields |

Treat these as this machine's reported values, not independently verified product specifications. The display's marketing name does not establish a specific material shader, refresh rate or HDR operating mode.

## Dock

Native route: System Settings → Desktop & Dock.

| Setting | Value read | Accessibility identifier or description |
| --- | --- | --- |
| Position | Bottom | `position` |
| Dock size slider | 0.2410714328289032 | Dock Size |
| Magnification size slider | 0 | Dock Magnification Size |
| Minimized window animation | Scale Effect | `minimize-windows` |
| Title bar double-click | Minimize | `double-click` |
| Minimize into app icon | Off | `minimize-into-app` |
| Automatically hide/show | Off | `auto-hide-dock` |
| Animate opening applications | On | `animate-app-opening` |
| Running app indicators | On | `show-indicators` |
| Suggested/recent apps | On | `show-recents` |

Slider values are accessibility values, not pixels or physical dimensions. Magnification's zero value alone does not establish its undocumented scale mapping. No hover, bounce, drag, auto-hide or minimization trajectory was measured. Direct access to the Dock app timed out; the observations above come from its settings page, not its live accessibility tree.

## Windows, desktop and workspaces

| Setting | Value read |
| --- | --- |
| Stage Manager | Off |
| Show desktop items | On |
| Click wallpaper to reveal desktop | Always |
| Desktop widgets | On |
| Dim desktop widgets | Automatically |
| Drag left/right edge to tile | On |
| Drag to menu bar to fill | Off |
| Hold Option while dragging to tile | On |
| Tiled window margins | Off |
| Automatically reorder Spaces | On |
| Switch to Space containing app windows | On |
| Mission Control groups by application | Off |
| Displays have separate Spaces | On |
| Drag to screen top for Mission Control | On |

These are selected policies. They do not prove the visual result, gesture threshold, persistence or multi-monitor behavior.

## Material and accessibility configuration

Native routes: Appearance; Accessibility → Display; Accessibility → Motion.

| Setting | Value read |
| --- | --- |
| Appearance | Dark selected |
| Liquid Glass tint amount | Slider value 0 |
| Icon/widget style | Default selected |
| Tint window background with wallpaper | On |
| Sidebar icon size | Small |
| Reduce transparency | Off |
| Increase contrast | Off |
| Display contrast slider | 0 |
| Differentiate without color | Off |
| Reduce motion | Off |
| Auto-play animated images | On |

The Appearance page exposes a Liquid Glass preview and tint slider on this OS build. Do not generalize older Clear/Tinted instructions to every macOS version. The later design collection adds selected before/after transparency states; a reduced-motion behavior comparison remains pending.

## Resource sample limitations

[baseline.json](baseline.json) contains timestamped process CPU and RSS observations. The current session was not idle-controlled. Samples cannot attribute CPU or memory to Liquid Glass, distinguish shader passes, establish GPU utilization, or compare Linux efficiency. A missing process means it was not observed by that sampling invocation, not that the OS never uses it.

The preference table is a curated transcription, not a raw accessibility dump. Personal sidebar content and unrelated panels are excluded. [Native design screenshots and raster measurements](../../../docs/design-evidence.md) were subsequently added. Recordings, display mode measurements, compositor traces and controlled effect-on/off resource experiments remain pending.
