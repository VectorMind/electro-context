"""Read-only inventory of C:\\Projects: size, files, newest change per folder to depth 4, and every Git repo's state."""
import os,sys,json,subprocess,datetime
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
R='C:\\Projects'
def lp(p): return '\\\\?\\'+p
def walk(top):
    agg={}; repos=[]; errs=0; base=len(R)+1
    st=[top]
    while st:
        d=st.pop()
        try: es=list(os.scandir(lp(d)))
        except OSError: errs+=1; continue
        n=s=0; t=0; names={e.name for e in es}
        if '.git' in names: repos.append(d)
        for e in es:
            p=d+'\\'+e.name
            try:
                if e.is_dir(follow_symlinks=False) and not e.is_junction(): st.append(p)
                else:
                    i=e.stat(follow_symlinks=False); n+=1; s+=i.st_size; t=max(t,i.st_mtime)
            except OSError: errs+=1
        parts=d[base:].split('\\')
        for k in range(1,min(len(parts),4)+1):
            a=agg.setdefault('\\'.join(parts[:k]),[0,0,0]); a[0]+=n; a[1]+=s; a[2]=max(a[2],t)
    return agg,repos,errs
def git(r):
    def g(*a):
        x=subprocess.run(['git','-c','safe.directory=*','-c','core.fsmonitor=false','-C',r,*a],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=600,env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'}); return x.stdout.strip() if x.returncode==0 else None
    st=g('status','--porcelain','--ignore-submodules=all'); L=(st or '').splitlines()
    up=g('rev-list','--count','HEAD','--not','--remotes')
    return dict(path=r,origin=g('remote','get-url','origin'),head=g('rev-parse','HEAD'),desc=g('describe','--tags','--always'),date=g('log','-1','--format=%cs'),
      modified=[l for l in L if not l.startswith('??')][:400],nmod=sum(not l.startswith('??') for l in L),untracked=[l[3:] for l in L if l.startswith('??')][:200],unpushed=up,stash=len((g('stash','list') or '').splitlines()),status_ok=st is not None)
if __name__=='__main__':
    tops=[]
    for e in os.scandir(R):
        if e.is_dir(): 
            tops.append(e.path)
    with ProcessPoolExecutor(8) as ex: res=list(ex.map(walk,tops))
    agg={};repos=[];er=0
    for a,r,e in res: agg.update(a); repos+=r; er+=e
    with ThreadPoolExecutor(6) as ex: gs=list(ex.map(git,repos))
    json.dump(dict(agg=agg,repos=gs,errors=er),open('inventory.json','w'),indent=1)
    print('files',sum(v[0] for k,v in agg.items() if '\\' not in k),'GB',round(sum(v[1] for k,v in agg.items() if '\\' not in k)/1e9,1),'repos',len(gs),'errors',er)
    for k,v in sorted(agg.items()):
        if k.count('\\')<=1 and (v[1]>2e6 or '\\' not in k): print(f"{k:60} {v[0]:7} {v[1]/1e6:9.1f} MB {datetime.date.fromtimestamp(v[2]) if v[2] else '-'}")
    print('--- repos with local state')
    for g in gs:
        if g['nmod'] or g['untracked'] or g['stash'] or (g['unpushed'] not in('0',None)) or not g['status_ok'] or not g['origin']: print(g['path'][12:],'|',g['origin'],'| mod',g['nmod'],'untr',len(g['untracked']),'unpushed',g['unpushed'],'stash',g['stash'],'ok',g['status_ok'])
