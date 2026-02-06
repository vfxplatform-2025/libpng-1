#!/bin/bash
set -e

VERSION=1.6.43
TAR_NAME=libpng-${VERSION}.tar.xz
URL=https://download.sourceforge.net/libpng/${TAR_NAME}

mkdir -p source
cd source

if [ ! -f "$TAR_NAME" ]; then
    echo "⬇️ Downloading libpng ${VERSION}"
    curl -LO "$URL"
fi

if [ ! -d "libpng-${VERSION}" ]; then
    tar -xf "$TAR_NAME"
fi

echo "✅ libpng source ready."

