# PyInstaller spec for Jarvis Free API (Windows)
block_cipher = None

a = Analysis(['jarvis.py'],
             pathex=['.'],
             binaries=[],
             datas=[('assets/JarvisFree.ico','assets')],
             hiddenimports=['tkinter'],
             hookspath=[],
             hooksconfig={},
             runtime_hooks=[],
             excludes=[],
             noarchive=False)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)
exe = EXE(pyz, a.scripts, a.binaries, a.zipfiles, a.datas,
          [],
          name='Jarvis',
          debug=False,
          bootloader_ignore_signals=False,
          strip=False,
          upx=True,
          console=False,
          icon='assets/JarvisFree.ico')
coll = COLLECT(exe, a.binaries, a.zipfiles, a.datas, strip=False, upx=True, name='Jarvis')
