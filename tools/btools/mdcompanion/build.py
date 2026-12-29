# SPDX-License-Identifier: GPL-3.0-only
"""Build with python3 build.py MDCompanion-0.71-BananaOS-arm64.zip OUTPUT."""
import hashlib, json, stat, sys, zipfile
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()

here = Path(__file__).resolve().parent
archive, out = map(Path, sys.argv[1:])
if digest(archive.read_bytes()) != 'a40280683490e1796a2b2049afc3b3492896b9879382a9503584873337fabbca':
    raise ValueError('Expected upstream BananaOS arm64 v0.71')
icon = (here / 'icon.png').read_bytes()
files = {'assets/icon.png': icon, **{n: (here/n).read_bytes() for n in ('start','launch')}}
with zipfile.ZipFile(archive) as z:
    for n in ('mdcompanion','LICENSE.txt','NOTICES.txt','README.txt'):
        files[n] = z.read('MDCompanion/' + n)
meta = dict(id='mdcompanion', name='MD Companion', version='0.71.0')
manifest = dict(**meta, schema=1, platform='rgds-plus', api=1, kind='binary',
                entry='start', icon='assets/icon.png', files={
                    n: dict(sha256=digest(b), mode=0o755 if n in ('start','launch','mdcompanion') else 0o644)
                    for n,b in files.items()})
files['manifest.json'] = json.dumps(manifest,sort_keys=True).encode()
out.mkdir(parents=True, exist_ok=True)
path = out/'mdcompanion-rgds-plus-0.71.0.zip'
with zipfile.ZipFile(path,'x') as z:
    for n,b in sorted(files.items()):
        info = zipfile.ZipInfo(n)
        info.external_attr = (stat.S_IFREG | manifest['files'].get(n,{}).get('mode',0o644)) << 16
        z.writestr(info,b,compress_type=zipfile.ZIP_DEFLATED)
thumb = path.with_suffix('.icon.png')
thumb.write_bytes(icon)
meta.update(filename=path.name, description='Experimental dual-screen Mega Drive / Genesis emulator. Uses separate saves.',
            icon=dict(filename=thumb.name, size=len(icon), sha256=digest(icon)),
            variant=dict(platforms=['rgds-plus'], architectures=['aarch64'], native=True, api=1,
                         requires=['peel-runtime-v1'], size=path.stat().st_size, sha256=digest(path.read_bytes()),
                         unpacked_size=sum(map(len,files.values()))))
path.with_suffix('.metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
