# System toolchain (not installed via pip)

The following are **not** Python packages on PyPI in a portable way. Install them with your OS package manager or use the [Dockerfile](Dockerfile) for a reproducible Linux environment.

| Tool | Purpose |
|------|---------|
| QEMU | Optional hardware simulation for embedded targets |
| `gcc-arm-none-eabi` | ARM cross-compilation for PLC / MCU targets |
| CMake 3.20+ (3.25+ for `CMakePresets.json` / CI `ci-native`) | Native and cross builds (`runtime/`, CMSIS integration) |

CMSIS-NN and CMSIS-DSP are typically vendored from ARM or integrated via the `runtime/third_party` tree rather than `pip install`.
