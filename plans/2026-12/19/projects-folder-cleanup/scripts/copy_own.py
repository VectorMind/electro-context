"""Second copy of the owner's work from C:\\Projects, with checksums. Never writes to or deletes from the source."""
import os,shutil,hashlib,subprocess,json
S='\\\\?\\C:\\Projects\\'; D='\\\\?\\C:\\Users\\wassi\\My Drive\\Projects\\old-projects\\'
SKIP_DIRS={'.git','build','Output','node_modules','__pycache__','venv'}
items=['thread-tag/*','eagle','Thingy53/current-scope','BME688/samples_projects','zigbee/Pairing-Ikea-button.pcapng','zigbee/lifo_fail_errors',
 'NordicRF/design','net_capture.log','putty.log','ESP32/chip','micropython/ports/nrf/boards/thread_sensor_tag','Decawave/sources/lib_cmd.txt','Decawave/sources/r2.0_cmd.txt',
 'Decawave/sources/dwm1001-examples/deca_driver_4','Decawave/sources/dwm1001-examples/examples/rx_sniff',
 'NordicRF/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_current/examples/thread/mqttsn_client_publisher_/main.c',
 'VectorMind/tesseract-test/test_slide-boxes.png']
EX=('eagle\\Eagle-Libraries-master','eagle\\STM32_IoT_Boards')
def files(rel):
    rel=rel.replace('/','\\')
    if rel.endswith('\\*'):
        r=rel[:-2]; return [r+'\\'+e.name for e in os.scandir(S+r) if e.is_file()]
    if os.path.isfile(S+rel): return [rel]
    out=[]
    for d,ds,fs in os.walk(S+rel):
        ds[:]=[x for x in ds if x not in SKIP_DIRS and not (d+'\\'+x)[len(S):].startswith(EX)]
        out+=[(d+'\\'+f)[len(S):] for f in fs if f.lower()!='desktop.ini' and not (d+'\\'+f)[len(S):].startswith('eagle\\Eagle-Libraries-master')]
    return out
def sha(p):
    with open(p,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
L=[f for i in items for f in files(i)]; assert len(L)==len(set(L)); man={}
for f in L:
    a=sha(S+f); t=D+f; os.makedirs(os.path.dirname(t),exist_ok=True)
    if os.path.exists(t): assert sha(t)==a,('exists and differs',f)
    else: shutil.copy2(S+f,t)
    assert sha(t)==a,f; man[f]=a
# patches
P=D+'patches\\'; os.makedirs(P,exist_ok=True); inv=json.load(open('inventory.json')); rows=[]
for g in inv['repos']:
    if not g['nmod']: continue
    r=g['path']; name=r[12:].replace('\\','-'); name='-'.join(name.split('-')[-3:]) if len(name)>80 else name
    x=subprocess.run(['git','-c','safe.directory=*','-c','core.autocrlf=false','-C',r,'diff','--binary','HEAD'],capture_output=True); assert x.returncode==0,x.stderr
    (open(P+name+'.patch','wb')).write(x.stdout); man['patches\\'+name+'.patch']=hashlib.sha256(x.stdout).hexdigest()
    chk=subprocess.run(['git','-c','safe.directory=*','-C',r,'apply','--check','-R','--ignore-whitespace','-'],input=x.stdout,capture_output=True)
    rows.append((name,r[12:],g['origin'],g['head'],g['nmod'],len(x.stdout),chk.returncode==0))
A='C:/Projects/NordicRF/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_org'; B=A.replace('_org','_current')
ch=['examples/peripheral/serial_uartes/pca10056/blank/armgcc/Makefile','examples/peripheral/usbd_cdc_acm/pca10056/blank/armgcc/usbd_cdc_acm_gcc_nrf52.ld','examples/thread/mqttsn_client_publisher/pca10056/blank/armgcc/Makefile','examples/thread/mqttsn_client_publisher/pca10056/blank/config/sdk_config.h','examples/thread/mqttsn_client_publisher/pca10056/blank/ses/thread_mqtt_sn_client_publisher_pca10056.emSession']
out=b''.join(subprocess.run(['git','diff','--no-index','--binary',f'{A}/{c}',f'{B}/{c}'],capture_output=True,cwd='C:/Projects').stdout for c in ch)
open(P+'nRF5_SDK_Thread_Zigbee_2.0.0_29775ac.patch','wb').write(out); man['patches\\nRF5_SDK_Thread_Zigbee_2.0.0_29775ac.patch']=hashlib.sha256(out).hexdigest()
with open(D+'SHA256SUMS.txt','w',encoding='utf-8',newline='\n') as f: f.writelines(f'{v}  {k.replace(chr(92),"/")}\n' for k,v in sorted(man.items()))
json.dump(rows,open('patches.json','w'),indent=1)
print(len(L),'files',round(sum(os.path.getsize(S+f) for f in L)/1e6,1),'MB, patches',len(rows)+1)
import collections; c=collections.defaultdict(lambda:[0,0])
for f in L: k='\\'.join(f.split('\\')[:2]); c[k][0]+=1; c[k][1]+=os.path.getsize(S+f)
for k,v in c.items(): print(f'  {k:55}{v[0]:5}{v[1]/1e6:8.1f} MB')
for r in rows: print(r[0],'| files',r[4],'bytes',r[5],'reverses cleanly',r[6],r[3][:9])
