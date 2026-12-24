# LGI evidence library

Reference evidence for building a Liquid Glass style Linux desktop: material behavior, shell components, graphics infrastructure and resource measurement.

Collected 24 December 2026. This is an evidence library, not a working desktop implementation or a claim of macOS parity.

## Read the evidence

- [Observed Mac configuration](evidence/macos/2026-12-24/observations.md): directly inspected Dock, appearance, window and accessibility settings.
- [Native design evidence](docs/design-evidence.md): twelve original captures, light/dark and clear/tinted comparisons, geometry, color and typography measurements.
- [Machine and process samples](evidence/macos/2026-12-24/baseline.json): filtered hardware/OS facts and ten process samples from the current session.
- [Component behavior atlas](docs/component-atlas.md): component responsibilities, Linux boundaries and the evidence each component still needs.
- [Graphics and resource architecture](docs/graphics-and-resources.md): input to scanout, live backdrop effects, synchronization, memory and frame budgets.
- [Capture and verification protocol](docs/capture-protocol.md): repeatable experiments, acceptance evidence and outstanding captures.
- [Source register](docs/sources.md): primary documentation and protocol specifications, with claim boundaries.

## Evidence labels

| Label | Meaning |
| --- | --- |
| Observed | A setting or fact read from the reference machine; does not prove an animation or its implementation. |
| Measured, uncontrolled | An instrument produced a value in a live session; background work was not isolated. |
| Documented | An external specification or vendor document describes behavior; local implementation support is not implied. |
| Proposed | An LGI architecture or test requirement; not an assertion about Apple internals. |
| Pending | Required evidence has not been captured. |

Twelve native-window screenshots are available, including material previews and selected control states. No shader source, hidden Apple rendering algorithm, controlled performance comparison, Linux runtime result or motion recording is present yet. Live Dock and Control Center captures remain blocked by the available capture interface. Component experiments are pending except for the specific partial observations linked in the design evidence.

## Reproduce the Mac baseline

Requires macOS and Python 3. Uses installed system utilities, does not install anything or change preferences.

```sh
python3 tools/capture_macos_baseline.py evidence/macos/new-run/baseline.json --samples 10 --interval 1
```

The collector writes only selected hardware fields and four named shell processes. It excludes serial numbers, hardware UUIDs, usernames, window titles, command arguments, network details and application inventories. Review every new artifact before publishing.

Apple descriptions establish observable design intent, not Linux implementation instructions. Linux protocol availability must be checked on the exact compositor, driver and versions under test. Original summaries link to upstream material. Native reference screenshots include the visible OS-provided preview; standalone upstream source, font files, extracted artwork and recordings are not bundled.
