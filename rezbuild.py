# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True)

def clean_build_dir(build_path):
    if os.path.isdir(build_path):
        print(f"🧹 Cleaning build directory: {build_path}")
        shutil.rmtree(build_path, ignore_errors=True)

def clean_install_dir(install_path):
    if os.path.isdir(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path, ignore_errors=True)

def ensure_source(version, source_path):
    src = os.path.join(source_path, "source", f"libpng-{version}")
    if not os.path.isdir(src):
        print(f"🔁 Source missing: {src}, running get_source.sh")
        run_cmd(f"bash {os.path.join(source_path, 'get_source.sh')}", cwd=source_path)
    else:
        print(f"✅ Source present: {src}")
    return src

def copy_license(src_dir, install_path):
    for fname in ("LICENSE", "COPYING", "COPYRIGHT"):
        lic = os.path.join(src_dir, fname)
        if os.path.isfile(lic):
            dst = os.path.join(install_path, "LICENSE")
            print(f"📄 Copying {fname} → {dst}")
            shutil.copy(lic, dst)
            break

def copy_package_py(source_path, install_path):
    pkg = os.path.join(source_path, "package.py")
    if os.path.isfile(pkg):
        dst = os.path.join(install_path, "package.py")
        print(f"📄 Copying package.py → {dst}")
        shutil.copy(pkg, dst)

def write_build_marker(build_path):
    marker = os.path.join(build_path, "build.rxt")
    print(f"📝 Touching build marker: {marker}")
    open(marker, "a").close()

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "1.6.43")
    # 1) 소스 확보
    src_dir = ensure_source(version, source_path)

    # 1.1) 이전 configure 결과물(clean up)
    print(f"🧹 Cleaning previous in-source config in {src_dir}")
    # errors 무시하고 무조건 시도
    subprocess.run("make distclean", shell=True, cwd=src_dir)

    # 2) 빌드 디렉터리 준비
    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)
    os.chdir(build_path)

    # 3) 설치 경로 결정
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/libpng/{version}"
        clean_install_dir(install_root)
    else:
        install_root = install_path

    # 4) Configure & Make & Test
    run_cmd(f"{src_dir}/configure --prefix={install_root}")
    run_cmd("make -j$(nproc)")
    run_cmd("make check")

    # 5) Install & 후처리
    if "install" in targets:
        run_cmd("make install")
        copy_license(src_dir, install_root)
        copy_package_py(source_path, install_root)

    # 6) 빌드 마커
    write_build_marker(build_path)
    print(f"✅ libpng {version} build & install completed.")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )
