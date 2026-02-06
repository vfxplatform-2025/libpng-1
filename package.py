# package.py
# -*- coding: utf-8 -*-
name        = "libpng"
version     = "1.6.43"
authors     = ["Glenn Randers-Pehrson"]
description = "The official PNG reference library"

build_requires = [
    "gcc-11.5.0",
    "zlib-1.2.13",
]

requires = [
    "zlib-1.2.13",
]

build_command = 'python {root}/rezbuild.py {install}'

def commands():
    # 실행 바이너리 검색
    env.PATH.prepend("{root}/bin")
    # 런타임 라이브러리 로딩
    env.LD_LIBRARY_PATH.prepend("{root}/lib")
    # pkg-config 검색 경로
    env.PKG_CONFIG_PATH.prepend("{root}/lib/pkgconfig")
