# -*- mode: python ; coding: utf-8 -*-
import os


a = Analysis(
    ['apex_voice_switcher.py'],
    pathex=[],
    binaries=[],
    datas=[(os.path.join(SPECPATH, 'samples', '*.wav'), 'samples')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Apex语音切换器',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    version=os.path.join(SPECPATH, 'version_info.txt'),
    icon=[os.path.join(SPECPATH, 'app_icon.ico')],
)
