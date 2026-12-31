from pathlib import Path
from shutil import copy2, copytree
from tempfile import TemporaryDirectory
import subprocess, sys, json, os, re

out = Path('.generated')
out.mkdir(exist_ok=True)
with TemporaryDirectory() as tmp:
    for name in ('places.txt','routes.txt'):
        copy2(name,tmp)
    subprocess.run([sys.executable,Path('build.py').resolve()],cwd=tmp,check=True)
    for name in ('assets','style.css','app.js'):
        if Path(name).is_dir():
            copytree(name,tmp+'/'+name)
        else:
            copy2(name,tmp)
    for file in Path(tmp).rglob('*.html'):
        html=file.read_text().replace('<nav><a href="/#circuits">Circuits</a>', '<nav><a href="/yatras/">Yatras</a>').replace('href="/#process">How it works','href="/yatras/#gateways">Gateways').replace('href="/#agents">For agents','href="/concierge/">Concierge')
        file.write_text(html)
    catalog=json.loads(Path(tmp,'briefs.json').read_text())
    attrs=json.loads(Path('planning.json').read_text())
    for page in catalog:
        page.update(attrs.get(page['url'],{}))
    Path(tmp,'briefs.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2))
    copytree(tmp,out,dirs_exist_ok=True)
Path('src/generated.json').write_text(json.dumps(dict(
    phone=os.getenv('DESK',''),routes=[dict(name=r[1],faith=r[0],city=r[2],stops=r[3],season=r[4],note=r[5],nights=n)
    for r,n in zip([line.split('|') for line in Path('routes.txt').read_text().splitlines()],
    [int(x) for x in re.findall(r'data-length="(\d+) nights"',(out/'index.html').read_text())],strict=True)])))
