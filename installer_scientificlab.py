"""Create a local macOS launcher for ScientificLab; no dependencies installed."""
import sys
import plistlib
from pathlib import Path
import shlex
import tempfile
import shutil


def main():
    if sys.platform != 'darwin':
        raise RuntimeError('Cet installateur est réservé à macOS.')
    from PIL import Image
    project = Path.home() / 'scientificLab'
    python = Path('/Library/Frameworks/Python.framework/Versions/3.12/bin/python3')
    for p in (project / 'interface.py', project / 'logo.png', python):
        if not p.is_file():
            raise FileNotFoundError(str(p))
    apps = Path.home() / 'Applications'
    apps.mkdir(exist_ok=True)
    target = apps / 'ScientificLab.app'
    if target.exists():
        raise FileExistsError(f'Application déjà présente : {target}. Renomme-la avant de relancer cet installateur.')
    with tempfile.TemporaryDirectory(dir=apps) as tmp:
        app = Path(tmp) / target.name
        contents = app / 'Contents'
        macos = contents / 'MacOS'
        resources = contents / 'Resources'
        macos.mkdir(parents=True)
        resources.mkdir()
        info = {'CFBundleName':'ScientificLab','CFBundleDisplayName':'ScientificLab','CFBundleIdentifier':'org.scientificlab.local','CFBundleVersion':'1.0','CFBundleShortVersionString':'1.0','CFBundlePackageType':'APPL','CFBundleExecutable':'ScientificLab','CFBundleIconFile':'ScientificLab.icns','LSMinimumSystemVersion':'10.13','NSHighResolutionCapable':True}
        with (contents / 'Info.plist').open('wb') as f:
            plistlib.dump(info, f)
        with Image.open(project / 'logo.png') as im:
            im = im.convert('RGBA')
            im.thumbnail((1024,1024), Image.Resampling.LANCZOS)
            canvas = Image.new('RGBA',(1024,1024))
            canvas.paste(im,((1024-im.width)//2,(1024-im.height)//2))
            canvas.save(resources / 'ScientificLab.icns')
        script = '#!/bin/bash\n' + f'cd {shlex.quote(str(project))} || exit 1\n' + 'mkdir -p "$HOME/Library/Logs"\n' + f'exec {shlex.quote(str(python))} interface.py >> "$HOME/Library/Logs/ScientificLab.log" 2>&1\n'
        launcher = macos / 'ScientificLab'
        launcher.write_text(script, encoding='utf-8')
        launcher.chmod(0o755)
        (contents / 'PkgInfo').write_text('APPL????', encoding='ascii')
        shutil.move(str(app), str(target))
    print(f'Application créée : {target}')
    print('Dans Finder, Command + Shift + G, puis ~/Applications')

if __name__ == '__main__':
    main()
