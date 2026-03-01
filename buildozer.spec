[app]

# ── Identity ──────────────────────────────────────────────────────────────────
title         = SkillBond
package.name  = skillbond
package.domain = com.skillbond
version       = 1.0

# ── Source ────────────────────────────────────────────────────────────────────
source.dir              = .
source.include_exts     = py,png,jpg,kv,atlas,ttf
source.exclude_dirs     = venv,.venv,.git,__pycache__,.github,tests

# ── Requirements ──────────────────────────────────────────────────────────────
# IMPORTANT: all on ONE line — buildozer fails with multiline requirements
# KivyMD 2.0.1 is not on PyPI as stable — install directly from GitHub tag
requirements = python3,kivy==2.3.0,https://github.com/kivymd/KivyMD/archive/refs/tags/2.0.1.zip,pillow,certifi,sdl2_ttf

# ── Android ───────────────────────────────────────────────────────────────────
android.permissions     = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api             = 33
android.minapi          = 24
android.ndk             = 25b
android.ndk_api         = 24
android.archs           = arm64-v8a
android.accept_sdk_license = True
android.allow_backup    = False

# ── Python-for-Android ────────────────────────────────────────────────────────
p4a.branch = master

# ── Orientation & Display ─────────────────────────────────────────────────────
orientation = portrait
fullscreen  = 0

# ── Optional: icon & splash (add files if you have them) ─────────────────────
# icon.filename       = %(source.dir)s/icon.png
# presplash.filename  = %(source.dir)s/splash.png

# ── Log ───────────────────────────────────────────────────────────────────────
log_level = 2

[buildozer]
log_level  = 2
warn_on_root = 1
