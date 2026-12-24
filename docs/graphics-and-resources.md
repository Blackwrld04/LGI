# Graphics and resource architecture

Evidence classes: documented interfaces and proposed LGI architecture. No Apple shader internals or Linux runtime implementation were inspected.

## Where the work happens

The documented Wayland model lets clients render buffers and submit changes; the compositor places surfaces and produces the desktop [L1–L2]. DRM/KMS represents output/display state including planes, CRTCs and connectors [L3]. The following is a proposed responsibility map for LGI:

```text
Input device
  → kernel input events
  → compositor input routing
  → dock/toolkit state change
  → client buffer submission
  → compositor scene + live backdrop/material rendering
  → output color transform
  → DRM/KMS presentation
  → physical display
```

This is a conceptual path; hardware cursors, direct scanout and driver-specific paths can differ. It is not a trace captured on the reference Mac.

| Resource/layer | Responsibility in an LGI design | Failure evidence to collect |
| --- | --- | --- |
| CPU | Input, layout, scene updates, IPC, command submission | Event queue stalls, excessive layout, continuous idle work |
| GPU | Rasterization, backdrop filtering, displacement, compositing | Per-pass GPU durations, shader stalls, excessive affected pixels |
| Memory | Client buffers, scene textures, backdrop intermediates, icon atlases | Allocations by owner, growth over repeats, stale output-size caches |
| Memory bandwidth | Reading/writing render targets and sampled background | Compare target sizes, passes and scales on the same workload |
| Compositor | Stacking, damage, window transitions and output scheduling | Wrong backdrop, stale pixels, redraw storms, missed presentation |
| Kernel/driver | Buffer/device facilities, scheduling and display commits | Commit errors, output recovery behavior and driver attribution |
| Display | Scanout, refresh, scaling and actual visible presentation | Mode/refresh records; capture is not an input-to-photon instrument |

## Backdrop effects require the right ownership

Core Wayland does not give an ordinary client an arbitrary texture of other clients' windows [L1–L2]. A dock rendering translucent pixels therefore cannot independently guarantee live background refraction. [ext-background-effect-v1](https://wayland.app/protocols/ext-background-effect-v1) defines a blur region and capabilities; its current v1 capability is blur, with algorithm policy left to the compositor [L8]. It does not specify LGI's custom lensing shader.

Proposed split: the dock owns app state, layout and input; a compositor integration owns scene access, behind-surface filtering and custom displacement. When that integration is unavailable, expose a deliberate opaque or translucent fallback. A capability advertisement is a prerequisite, not proof of the desired appearance.

Proposed material sequence: determine glass shape and bounds; obtain the scene behind that layer; filter within expanded bounds; apply bounded distortion; composite tint/edge/shadow; draw crisp foreground icons/text. This sequence is a design hypothesis. Apple has not been shown to use it.

Foreground text should not be included in the material's own background sample. Multiple glass surfaces need explicit ordering. When background content changes under stationary glass, invalidate the dependent effect region. Expand damage by the maximum filter/distortion support; otherwise old pixels can survive at the boundary. These are correctness requirements inferred from a sampled-backdrop design, not benchmark results.

## Buffers, synchronization and timing

Wayland surface commits and buffer release govern when content is submitted and when storage can be reused [L2]. linux-drm-syncobj-v1 describes acquire/release timeline synchronization; APIs managing their own surface commits may already handle it [L9]. Do not add a second competing synchronization owner.

Presentation feedback reports realized display timing for a submitted update [L10]. A frame callback or finished draw call alone does not prove display presentation. Track simulation time, buffer submission, GPU completion and presentation as distinct timestamps, preserving clock domains.

Proposed acceptance: interruptible animations follow monotonic elapsed time, settle exactly at the target, and stop scheduling when idle. Measure missed intervals and p50/p95/p99 frame times; average FPS can hide long stalls. Publish per-output results at the actual configured refresh rate.

KMS atomic updates provide a validation/commit model for related display state [L3]. A material effect is not itself a new kernel display primitive; it is typically compositor rendering work in the proposed design. Whether a scene can use hardware planes/direct scanout depends on the actual driver and compositor. Record scanout changes during translucent overlays instead of assuming either outcome.

## Calculated budgets, not benchmarks

At 60 Hz, one refresh interval is about 16.67 ms; at 120 Hz, about 8.33 ms. These are `1000 / Hz`, not measured LGI processing allowances. Input, CPU, GPU, queueing and presentation share the overall pipeline.

At 3840 × 2160, one RGBA8 image holds 33,177,600 bytes, about 31.64 MiB. Three such images hold about 94.92 MiB before padding, metadata, extra intermediates or other surfaces. RGBA16F doubles nominal pixel storage. These are arithmetic examples; the reference display's actual mode and chosen formats have not been measured.

A single full-image read plus write of RGBA8 at 4K/120 corresponds to roughly 7.96 GB/s of nominal traffic. Actual traffic differs with compression, caches, tiling, samples and passes. This estimate does not establish a hardware bandwidth requirement. A 2× increase in each texture dimension gives 4× as many pixels; keep logical and physical coordinates separate.

## Color, scale and outputs

Fractional-scale negotiation informs clients about preferred scaling; it is separate from a complete multi-output rendering policy [L11]. Record logical dimensions, buffer dimensions, output transform and actual scale for each capture. Test dock geometry and hit regions across outputs rather than checking screenshots alone.

Color-management-v1 describes image/output color information [L12]. LGI must define the spaces used for blending, blur, tint and output conversion. A saved SDR screenshot cannot prove HDR luminance. Record display mode and capture transform; distinguish an algorithm error from an incorrectly interpreted image.

## Measurement boundaries

[The Mac sample](../evidence/macos/2026-12-24/baseline.json) is only a live-session CPU/RSS observation. It cannot isolate the cost of Liquid Glass. No GPU or energy measurement has been obtained.

On Linux, DRM fdinfo may expose engine and memory accounting depending on driver support [M1]. Account for shared DRM clients to avoid duplicate totals. Mesa's Gallium HUD can expose selected rendering statistics on applicable drivers [M2]; a HUD in one application is not automatically a compositor-wide measurement. Record tool/backend/driver versions and unavailable metrics explicitly.

The proposed controlled comparisons are: opaque baseline; alpha-only; blur; blur with bounded refraction; then motion. Keep scene, output mode, power state and app workload constant. Report both full composition cost and each instrumented pass, plus profiler/capture overhead. No numerical Linux performance target is asserted until a specific target machine is available.
