# libpng 1.6.43 (Major v1)

VFX Platform 2025 compatible build package for libpng.

## Package Information

- **Package Name**: libpng
- **Version**: 1.6.43
- **Major Version**: 1
- **Repository**: vfxplatform-2025/libpng-1
- **Description**: The official PNG reference library

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
libpng/
├── 1.6.43/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/libpng/1.6.43`

## Version Strategy

This repository contains **Major Version 1** of libpng. Different major versions are maintained in separate repositories:

- Major v1: `vfxplatform-2025/libpng-1`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
