"""Write patches of local changes, ignoring line endings; leave out the zigbee2mqtt configuration, which holds keys."""
import json,os,subprocess,hashlib
D='C:/Users/wassi/My Drive/Projects/old-projects/'; P=D+'patches/'
G=['git','-c','safe.directory=*','-c','core.autocrlf=true','-c','core.safecrlf=false','-c','core.filemode=false']
sums=dict(reversed(l.rstrip('\n').split('  ',1)) for l in open(D+'SHA256SUMS.txt',encoding='utf-8'))
rows=[]
for g in json.load(open('inventory.json'))['repos']:
    if not g['nmod']: continue
    r=g['path']; name=r[12:].replace('\\','-'); name='-'.join(name.split('-')[-3:]) if len(name)>80 else name
    f=P+name+'.patch'; key='patches/'+name+'.patch'
    if name=='zigbee-zigbee2mqtt':
        if os.path.exists(f): os.remove(f)
        sums.pop(key,None); rows.append([name,r[12:],g['origin'],g['head'],g['nmod'],0,'left out: holds keys']); continue
    def run(*a,**k): return subprocess.run(G+['-C',r,*a],capture_output=True,**k)
    x=run('diff','--binary','--ignore-space-at-eol','HEAD'); assert x.returncode==0,x.stderr
    ok=run('apply','--check','-R','--ignore-whitespace','-',input=x.stdout).returncode==0 if x.stdout else None
    stat=run('diff','--stat','--ignore-space-at-eol','HEAD').stdout.decode(errors='replace').strip().splitlines()
    if x.stdout: open(f,'wb').write(x.stdout); sums[key]=hashlib.sha256(x.stdout).hexdigest()
    else:
        if os.path.exists(f): os.remove(f)
        sums.pop(key,None)
    rows.append([name,r[12:],g['origin'],g['head'],g['nmod'],len(x.stdout),ok]); print(rows[-1]); print('   ','\n    '.join(stat[-6:]))
open(D+'SHA256SUMS.txt','w',encoding='utf-8',newline='\n').writelines(f'{v}  {k}\n' for k,v in sorted(sums.items()))
json.dump(rows,open('patches.json','w'),indent=1)
bad=[k for k,v in sums.items() if hashlib.sha256(open('//?/'+os.path.abspath(D+k) if 0 else '\\\\?\\'+os.path.abspath(D+k),'rb').read()).hexdigest()!=v]
print(len(sums),'entries, mismatches',bad)
