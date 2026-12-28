#!/usr/bin/python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Make the next engine from the last one when Wine did not change:
repack.py <last Engine.tar.xz> <engine checkout with target/metal built> <output folder> <version>

Wine and everything else built stay byte for byte as they were packed before (pack.py makes those). When a Rust file changed,
winmac.exe and winmac have to be built again as well. It stops when a Wine patch changed, because Wine would then be older than
its source.
"""
import hashlib, os, re, shutil, subprocess, sys

last, src, out = map(os.path.abspath, sys.argv[1:4])
version = sys.argv[4]
assert re.fullmatch(r"\d+\.\d+-\d+", version), "A version such as 1.3-14."
stage = out + "/engine-stage"
HOME = os.path.expanduser("~").encode()
NEUTRAL = b"/Users/" + b"_" * (len(HOME) - 7)
assert HOME.startswith(b"/Users/"), "Pack from a normal user account."
BUILT = ("metal/x86_64-unix/winmac_metal.so", "metal/x86_64-unix/winmac-msc-worker", "metal/x86_64-unix/dualsense-volume",
         "metal/x86_64-windows/winmac_metal.dll", "metal/arm64-unix/winmac_metal.dylib", "metal/gpu-family", "metal/winmac-family.h")

# Wine's own small tools that nothing here starts and that antivirus programs take for malware. SECURITY.md says why.
LEFT_OUT = {"fsutil.exe"}

def run(*command):
    return subprocess.run(command, check=True, stdout=subprocess.PIPE).stdout
def read(path):
    with open(path, "rb") as file: return file.read()
def neutral(data): return data.replace(HOME, NEUTRAL)

assert not run("git", "-C", src, "status", "--porcelain"), "Commit the engine first."
os.makedirs(out, exist_ok=True)
shutil.rmtree(stage, ignore_errors=True)
os.makedirs(stage)
run("/usr/bin/tar", "-xJf", last, "-C", stage)
for folder, _, files in os.walk(stage + "/target/wine-cx"):
    for name in LEFT_OUT.intersection(files):
        os.remove(folder + "/" + name)
        print("left out:", name)

# 1. The source, exactly as committed. What needs a program that is not built here may not differ.
tracked = [n for n in run("git", "-C", src, "ls-files", "-z").decode().split("\0") if n]
changed = [n for n in tracked if not os.path.isfile(stage + "/" + n) or read(stage + "/" + n) != neutral(read(src + "/" + n))]
gone = [n for n in (os.path.relpath(f + "/" + x, stage) for f, _, files in os.walk(stage) for x in files)
        if not n.startswith(("target/", "licenses/")) and n not in tracked and not n.startswith(".silvex")]
stale = [n for n in changed + gone if n.startswith("tools/macos/patches/")]
assert not stale, "These need a full build and pack.py: " + ", ".join(stale)
rust = [n for n in changed if n.endswith((".rs", "Cargo.lock", "Cargo.toml", ".s", ".def")) and not n.startswith("xtask/")]
for name in gone: os.remove(stage + "/" + name)
print("gone:", ", ".join(gone) or "nothing")
for name in changed:
    os.makedirs(os.path.dirname(stage + "/" + name), exist_ok=True)
    shutil.copy2(src + "/" + name, stage + "/" + name)
# On the player's Mac nothing may be compiled: there is no Rust. A merge once lost these lines.
ready = read(src + "/tools/macos/winmac.sh").decode().split('if [ -f "$ROOT/.silvex-prebuilt" ]; then', 1)[1].split("elif", 1)[0]
assert "_WINMAC_WIN_BUILT=1" in ready and "_WINMAC_NATIVE_BUILT=1" in ready, "winmac.sh would compile the ready-built engine again"
print("changed:", ", ".join(changed) or "nothing")

# 2. The bridge, newer than its source, without debug data.
newest = max(os.path.getmtime(src + "/" + n) for n in tracked if n.startswith("tools/metal/bridge/") or n == "tools/macos/metal-bridge.sh")
for name in BUILT:
    assert os.path.getmtime(src + "/target/" + name) >= newest, "Build the bridge again: " + name
    shutil.copy2(src + "/target/" + name, stage + "/target/" + name)
programs = ("x86_64-pc-windows-gnullvm/release/winmac.exe", "release/winmac") if rust else ()
if rust: newest = max(os.path.getmtime(src + "/" + n) for n in rust)
for name in programs:
    assert os.path.getmtime(src + "/target/" + name) >= newest, "Build it again: " + name
    shutil.copy2(src + "/target/" + name, stage + "/target/" + name)
dll = stage + "/target/metal/x86_64-windows/winmac_metal.dll"
strip = next((p for p in [shutil.which("x86_64-w64-mingw32-strip"), "/opt/homebrew/bin/x86_64-w64-mingw32-strip", os.environ.get("MINGW_STRIP")] if p and os.path.exists(p)), None)
assert strip, "Set MINGW_STRIP to an x86_64-w64-mingw32-strip."
mark = read(dll)[0x40:0x60]
subprocess.run([strip, "--strip-debug", dll], check=True)
assert mark.startswith(b"Wine ") and read(dll)[0x40:0x60] == mark, "Lost Wine's mark"
if rust: subprocess.run([strip, "--strip-debug", stage + "/target/" + programs[0]], check=True)

# 3. No path of this Mac, a signature for each changed program, one time for all.
for name in changed + ["target/" + n for n in BUILT + programs]:
    path = stage + "/" + name
    data = read(path)
    if HOME in data:
        with open(path, "r+b") as file: file.write(neutral(data))
    if data[:4] == b"\xcf\xfa\xed\xfe":
        subprocess.run(["codesign", "--force", "--sign", "-", path], check=True, stderr=subprocess.DEVNULL)
count = size = 0
minimum = (0, 0)
for folder, _, files in os.walk(stage):
    for name in files:
        path = folder + "/" + name
        when = 1767225600 if folder.startswith(stage + "/target") else 1767139200
        if not os.path.islink(path):
            size += os.path.getsize(path)
            data = read(path)
            assert HOME not in data, "Private path left in " + path
            if data[:4] == b"\xcf\xfa\xed\xfe":
                for line in run("otool", "-l", path).decode().split("\n"):
                    if line.strip().startswith("minos "): minimum = max(minimum, tuple(int(n) for n in line.split()[1].split(".")[:2]))
        assert "D3DMetal" not in path, "One of Apple's files: " + path
        os.utime(path, (when, when), follow_symlinks=False)
        count += 1

# 4. One archive, unpacked again and compared.
archive = out + "/Engine.tar.xz"
run("/usr/bin/tar", "--no-xattrs", "--no-mac-metadata", "--uid", "0", "--gid", "0", "--uname", "", "--gname", "",
    "--options", "xz:compression-level=9,xz:threads=0", "-cJf", archive, "-C", stage, ".")
names = [n for n in run("/usr/bin/tar", "-tJf", archive).decode().split("\n") if n and not n.endswith("/")]
assert len(names) == count, "%d files packed of %d" % (len(names), count)
with open(out + "/Engine.txt", "w") as file:
    file.write("version=%s\nmacos=%d.%d\nfiles=%d\nsize=%d\nsha256=%s\n" % (version, *minimum, count, size, hashlib.sha256(read(archive)).hexdigest()))
shutil.rmtree(stage)
print(open(out + "/Engine.txt").read() + "archive", os.path.getsize(archive))
