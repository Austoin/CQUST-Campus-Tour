"""Prepare a Windows export template from the Godot installation or the published build."""
import hashlib
import os
from pathlib import Path
import shutil
import struct
import sys

root = Path(__file__).resolve().parents[1]
dest = root / '制作/godot_release.exe'
standard = Path(os.getenv('APPDATA', '')) / 'Godot/export_templates/4.8.stable/windows_release_x86_64.exe'
if standard.is_file():
    shutil.copyfile(standard, dest)
    print('Godot 4.8 Windows release template ready.')
    sys.exit(0)

# Only reuse the engine from the known, unmodified Windows release.
release = 'CQUST-Campus-Tour-Windows-x64.exe'
digest = '8eec51e8d3486d61413ba544ce9d6f08f1043c54ae670106e8b136021d0c541f'
candidates = [p / name for p in (root, root.parent) for name in (release, '樱风庭院.exe')]
for file in candidates:
    if file.is_file() and file.stat().st_size == 135332600:
        exe = file.read_bytes()
        if hashlib.sha256(exe).hexdigest() == digest:
            break
else:
    sys.exit('请安装 Godot 4.8 stable 导出模板，或将 v1.0.0 发布页的原始 EXE 放在工程根目录。')

end=len(exe)-12-struct.unpack_from('<Q',exe,len(exe)-12)[0]
assert exe[end:end+16]==struct.pack('<4sIII',b'GDPC',4,4,8)
runner=bytearray(exe[:end])
pe=struct.unpack_from('<I',runner,60)[0]
assert runner[pe:pe+4]==b'PE\0\0'
n=struct.unpack_from('<H',runner,pe+6)[0]
table=pe+24+struct.unpack_from('<H',runner,pe+20)[0]
sections=[table+i*40 for i in range(n)]
pck=next(at for at in sections if runner[at:at+8].rstrip(b'\0')==b'pck')
assert struct.unpack_from('<I',runner,pck+20)[0]==end
struct.pack_into('<II',runner,pck+16,0,0)
dest.write_bytes(runner)
print('4.8 template', len(runner))
