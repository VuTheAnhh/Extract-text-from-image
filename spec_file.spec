# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

# Danh sách các file dữ liệu (ảnh, file cấu hình...)
datas = [
    ('git-icon.png', '.'),     
    ('git.png', '.'),       
    # Thêm các file ảnh khác nếu cần
]

a = Analysis(
    ['core.py'],        
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='ITM_OCR_Extractor',  # Tên file output
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,             # Không hiển thị console
    icon='git-icon.png',            
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)