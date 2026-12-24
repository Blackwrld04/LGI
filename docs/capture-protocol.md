# Capture and verification protocol

Status: proposed controlled method; twelve native-window reference captures are available in the [design evidence](design-evidence.md). Controlled runs and motion recordings remain pending. This document makes missing evidence explicit rather than filling gaps with estimated Apple behavior.

## Reproducible run record

Every run needs an ID, UTC start/end, operator action, component IDs from the [atlas](component-atlas.md), evidence class and verdict. Record:

- OS/build, kernel where applicable, compositor/build, toolkit/backend, GPU and driver.
- Display physical mode, logical size, scale, refresh, transform and SDR/HDR state.
- Power source, power profile, brightness, thermal conditions and background workload policy.
- Appearance, material/tint setting, reduced motion/transparency/contrast settings.
- Fixture revision, window geometry/z-order, pointer path and exact interaction sequence.
- Instrument version, sample interval, clock domain and capture frame rate.
- Raw artifact paths, missing data, analysis method and uncertainty.

Do not treat the hardware display label as its active mode. Do not treat a nominal video frame rate as measured display refresh. Record whether the cursor is captured and whether timestamps come from video, input events or compositor presentation.

## Fixtures and capture sequence

For controlled experiments use original local fixtures: a numbered high-contrast grid; small text at several sizes; uniform dark/light panels; saturated color bands; a slowly scrolling grid. Native reference captures may include the OS-provided material preview, labeled as vendor-provided content rather than an original fixture. Keep personal documents, notifications, account panels and music out of published media.

For each component: capture rest, hover, press, active/open, dismiss, reverse/interrupt and return-to-rest where those states apply. Repeat over light, dark and moving backgrounds. Use the same initial geometry and input sequence on Mac and Linux. An observed difference must name its OS/version/settings and the matching artifact pair.

For each recording, retain native resolution and timestamps. Export a filmstrip with frame indices and a separate analysis table of position, size and state. A low-frame-rate recording can document appearance but may not resolve short animation phases. Screen recording also changes resource usage; run resource comparisons with and without recording.

## Material experiments

| ID | Experiment | Evidence needed for a conclusion |
| --- | --- | --- |
| G01 | Stationary material over numbered grid | Distinguish blur from geometric displacement using matched grid landmarks |
| G02 | Translate background under stationary material | Determine whether appearance follows live content or a static sample |
| G03 | Translate material over fixed background | Separate material-local edge response from scene changes |
| G04 | Swap light/dark/color fixtures | Matched interior/edge/foreground samples and legibility checks |
| G05 | Open/close and reverse mid-transition | Time-indexed contour/opacity trajectory; no jump or stale target |
| G06 | Overlapping material elements | Stacking and foreground clarity evidence; label any untested arrangement |
| G07 | Reduced transparency/motion comparison | Same action and fixture, before/after settings, restored original values |
| G08 | Move between mixed-scale outputs | Geometry, sampling and pointer alignment; capture actual output settings |

No animation duration, spring coefficient, blur radius, IOR, shadow kernel or physical optical model has been recovered. Fit parameters only from suitable captures, publish residual/error bounds, and label fitted approximations as approximations. A visual match does not establish identical internal implementation.

## Controlled resource runs

Proposed protocol: stabilize the machine; warm up the fixture for 10 seconds; record a 30-second resting interval; perform one repeatable 10-second interaction; record 30 seconds after settling. Repeat at least five times per condition and report the run order. These durations are protocol choices, not measured system constants.

Compare opaque, alpha-only, blur, refraction and animated conditions on the same Linux implementation. Isolate changes one at a time. Report raw samples plus median, p95 and p99 where sample size supports them; state the percentile method. Preserve outliers with explanations rather than deleting inconvenient runs.

| Metric | Instrument/evidence | Limit |
| --- | --- | --- |
| Process CPU | Named-process samples or interval CPU accounting | OS CPU semantics differ; normalize only with a stated formula |
| CPU/RAM pressure | System counters paired with timestamps | Background applications can dominate |
| Resident/unique memory | RSS plus unique/proportional measure when available | RSS totals can count shared pages repeatedly |
| GPU work | Supported driver counters and timestamped render passes | CPU percentage is not GPU percentage; absent counters are unknown |
| Graphics memory | Instrumented allocations plus driver accounting [M1](sources.md) | Unified memory and shared buffers complicate ownership |
| Frame timing | Submission/GPU/presentation records [L10](sources.md) | A draw-call timer is not final presentation |
| Energy | Supported power instrumentation with units and scope | Battery percentage alone is too coarse for a short effect test |
| Wakeups/idle work | Scheduler/instrument counters and redraw count | Instrumentation itself adds overhead |
| Visible latency | Synchronized input and physical-display measurement | Screen capture alone is not photon timing |

Keep all instrumentation scoped to the test session. On Linux, inspect advertised Wayland interfaces before selecting a backend. Portal capture is one documented route [S4](sources.md); it is not a substitute for compositor timing instrumentation. No tools were installed and no Linux profiler was executed during this collection.

## Linux compatibility record

All targets are currently **untested**. For each chosen compositor record:

| Capability | Evidence to retain |
| --- | --- |
| Dock placement/input | Negotiated layer-shell support or explicit native adapter |
| Running windows | Enumeration and app-identity adapter; lifecycle events |
| Focus/minimize/restore | Supported management interface and resulting window state |
| Background blur | Advertised capability and observed matching region |
| Custom refraction | Specific compositor extension/effect and rendered proof |
| Fractional scale | Negotiated interface version and observed correct geometry |
| Presentation feedback | Interface version, clock and sample records |
| GPU synchronization | Backend/API ownership and buffer-lifetime verification |
| Color | Surface/output color metadata and captured mode |
| Notifications/launch/icons | Service/metadata fixture results with actual failures |

Do not assign a “supported” label from a web compatibility table alone. Record the exact compositor, protocol/backend and driver used.

## Evidence ledger

| Evidence set | Current state |
| --- | --- |
| Reference OS and allowlisted hardware facts | Collected |
| Dock/appearance/window/accessibility selected settings | Collected; curated transcription |
| Ten shell-process CPU/RSS samples | Collected; uncontrolled live session |
| Public source register | Collected; linked, not archived |
| Native material/control reference images | Twelve collected; scope and measurements in design evidence |
| Motion recordings/filmstrips | Pending; available interface exposes no video stream |
| Dock interaction traces D01–D15 | Pending |
| Other component interaction traces C01–C20 | Pending |
| Material experiments G01–G08 | Full controlled experiments pending; partial preview/tint/scroll and transparency-state references collected |
| Controlled Mac effect-on/off resource comparison | Pending |
| Linux implementation/runtime capability results | Pending |
| GPU timings, energy and input-to-photon results | Pending |

## Publication check

Every claim must link to an artifact or source and carry its evidence class. Check that identifiers, private content and unrelated telemetry are absent; that recordings use original fixtures; and that copies of third-party source/assets are not bundled without an appropriate license. Publish failed and unsupported states alongside successful results. Keep the raw measurement when it supports a numerical claim. Update the ledger only after inspecting the artifact.
