# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Elite Edge Strength.
Build with:  pyinstaller elite_edge.spec
"""

import os
from PyInstaller.utils.hooks import collect_all, collect_data_files

block_cipher = None

# Collect all data files needed
datas = [
    ('templates', 'templates'),
    ('static',    'static'),
    ('data',      'data'),
]

# Collect passlib, bcrypt, jinja2 data
for pkg in ['passlib', 'jinja2', 'fastapi', 'starlette']:
    pkg_datas, pkg_binaries, pkg_hiddenimports = collect_all(pkg)
    datas += pkg_datas

hiddenimports = [
    'uvicorn.logging',
    'uvicorn.loops',
    'uvicorn.loops.auto',
    'uvicorn.loops.asyncio',
    'uvicorn.protocols',
    'uvicorn.protocols.http',
    'uvicorn.protocols.http.auto',
    'uvicorn.protocols.http.h11_impl',
    'uvicorn.protocols.websockets',
    'uvicorn.protocols.websockets.auto',
    'uvicorn.lifespan',
    'uvicorn.lifespan.on',
    'uvicorn.lifespan.off',
    'passlib.handlers.bcrypt',
    'passlib.handlers.sha2_crypt',
    'bcrypt',
    'sqlalchemy.dialects.sqlite',
    'sqlalchemy.pool',
    'itsdangerous',
    'multipart',
    'email.mime.text',
    'email.mime.multipart',
    # App modules
    'models',
    'models.user',
    'models.exercise',
    'models.workout',
    'models.strength',
    'models.coach',
    'models.set_scheme',
    'models.team',
    'models.program',
    'models.workout_template',
    'routers',
    'routers.users',
    'routers.workouts',
    'routers.coach',
    'routers.athlete',
    'routers.teams',
    'routers.program',
    'routers.print_routes',
    'services',
    'services.auth',
    'services.auth_deps',
    'services.seeder',
    'services.program_seeder',
    'services.program_service',
    'services.overload',
    'services.strength_calc',
    'services.template_service',
    'services.workout_gen',
    'database',
]

a = Analysis(
    ['launcher.py'],
    pathex=['.'],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter', 'matplotlib', 'numpy', 'pandas', 'PIL'],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='EliteEdgeStrength',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,   # Show console window so coach can see server status
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    # icon='static/logo.ico',  # Uncomment if you convert logo.png to .ico
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='EliteEdgeStrength',
)
