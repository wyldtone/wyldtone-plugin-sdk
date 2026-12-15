# Wyldtone Plugin SDK — Release notes

## v0.2.0-beta.2

The second source-only public beta improves plugin authoring, WAP packaging,
JUCE compatibility and onboarding. It is intended for developers preparing
plugins for the Wyldtone Closed Beta and other WAP-compatible hosts.

### Developer experience

- Create starter projects for Vanilla C++, Faust and experimental JUCE with
  consistent plugin names, then build, inspect, validate and render them.
- Use the Linux launcher or Windows Docker Desktop launcher; local Compose
  overrides support external project directories.
- Generate configurations for existing JUCE AudioProcessor projects with
  `init-juce`, explicit processor selection and a required category.
- Follow the bilingual [SDK Getting Started guide](https://wyldtone.com/sdk/getting-started/)
  from the first effect to publishing in Developer Studio.

### WAP packaging and interoperability

- Optional plugin descriptions and a canonical, versioned category taxonomy.
- Optional SPDX license expressions and embedded full license notices.
- Version-specific HTTPS source and build-instruction URLs for applicable
  license obligations; Wyldtone Cloud requires both for new GPL/LGPL/AGPL submissions.
- Check declared license files and artwork before compilation; reject missing
  promised notices and invalid package entries.
- Compile mixed C99 and C++ projects with the appropriate compilers.
- Optional current and maximum DSP latency exports in host-rate frames,
  including a latency-change event and legacy defaults.

### Fixes

- The gain example is now Vanilla Gain 0.1.1; package paths in CI, Docker help
  and documentation match the actual output.
- Correct generated C++ plugin names, JUCE configuration examples and the
  executable flag of the Linux launcher.
- Improve project-relative error messages for missing license files and icons.
- Add regression coverage for licensing, latency ABI and onboarding.

### Compatibility and limitations

- WAP manifest format remains version 1. Optional metadata and ABI exports
  do not require existing plugins to be rebuilt; older hosts may ignore new
  optional capabilities. Unknown explicit categories are rejected by validation.
- JUCE support remains experimental and requires a separately obtained,
  appropriately licensed upstream checkout.
- The offline reference host is not a real-time DAW or a hardened sandbox for
  untrusted public uploads. Structural validation and DSP probes do not certify
  safety, licensing compliance or audio quality.
- Windows Docker Desktop instructions are provided; no separate Windows CI
  runner is configured. macOS/ARM has not been validated by CI.
- This is a source-only pre-release: no precompiled WAPs, Docker images,
  proprietary Wyldtone audio engine or JUCE framework sources are distributed.
- Original SDK code is Apache-2.0; third-party components retain their own
  license requirements. Paid-license DRM and signing remain proposals.

See [developer workflow](docs/developer-workflow.md),
[WAP format](docs/wap-format.md), [security guidance](SECURITY.md)
and [third-party notices](THIRD-PARTY-NOTICES.md).

Full changes: https://github.com/wyldtone/wyldtone-plugin-sdk/compare/v0.2.0-beta.1...v0.2.0-beta.2
