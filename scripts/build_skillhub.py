"""Build a Tencent SkillHub distribution without changing the portable Skill.

Uses only Python's standard library. Platform identity fields are inserted in a
staged SKILL.md; instructions, references, and invocation metadata stay intact.
"""
from pathlib import Path
import hashlib,json,re,shutil,zipfile,argparse

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=ROOT/'dist')
args=parser.parse_args()

meta={}
for line in (ROOT/'publication/skillhub-frontmatter.yaml').read_text(encoding='utf-8').splitlines():
 if not line or line[0].isspace() or ':' not in line:continue
 key,value=line.split(':',1)
 if key in {'name','slug','version','displayName','author','license'}:
  meta[key]=value.strip().strip('"\'')
assert set(meta)=={'name','slug','version','displayName','author','license'}
assert re.fullmatch(r'[a-z0-9][a-z0-9-]{1,127}',meta['slug'])
assert re.fullmatch(r'\d+\.\d+\.\d+',meta['version'])

output=args.output.resolve();stage=output/(meta['slug']+'-v'+meta['version'])
names=[line.strip() for line in (ROOT/'publication/package-files.txt').read_text(encoding='utf-8').splitlines() if line.strip() and not line.startswith('#')]
assert len(names)==len(set(names))
files=[]
for name in names:
 p=(ROOT/name).resolve();assert ROOT.resolve() in p.parents and p.is_file() and not p.is_symlink(),name
 files.append(p)
if stage.exists():
 existing={p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.is_file()}
 assert existing.issubset(set(names)),'Unexpected files in staging directory; use a fresh output location.'
stage.mkdir(parents=True,exist_ok=True)
for p in files:
 dest=stage/p.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
source=(ROOT/'SKILL.md').read_text(encoding='utf-8')
assert source.startswith('---\n')
platform_fields=''.join(k+': '+json.dumps(meta[k],ensure_ascii=False)+'\n' for k in ['slug','version','displayName','license','author'])
staged='---\n'+platform_fields+source[4:]
(stage/'SKILL.md').write_bytes(staged.encode('utf-8'))
assert staged.split('---',2)[2]==source.split('---',2)[2]
for p in files:
 if p.name!='SKILL.md':assert (stage/p.relative_to(ROOT)).read_bytes()==p.read_bytes()

archive=output/(meta['slug']+'-skillhub-v'+meta['version']+'.zip')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(stage.rglob('*')):
  if p.is_file():z.write(p,meta['slug']+'/'+p.relative_to(stage).as_posix())
with zipfile.ZipFile(archive) as z:assert z.testzip() is None and len(z.namelist())==len(files)
print(json.dumps({'slug':meta['slug'],'version':meta['version'],'stage':str(stage),'archive':str(archive),'files':len(files),'instruction_body_identical':True,'sha256':hashlib.sha256(archive.read_bytes()).hexdigest()},ensure_ascii=False,indent=2))
