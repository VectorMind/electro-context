"""Every file of an unpacked folder must be in the zip that stays, in the twin SDK, or in the safety copy. Read-only."""
import os,sys,zipfile,zlib,shutil,tempfile,hashlib
from collections import Counter
P='\\\\?\\C:\\Projects\\'; S='\\\\?\\'+os.path.expanduser('~\\My Drive\\Projects\\old-projects')
def crc(p):
    c=0
    with open(p,'rb') as f:
        while b:=f.read(1<<20): c=zlib.crc32(b,c)
    return c
def files(r):
    for d,_,fs in os.walk(r):
        for f in fs: yield d+'\\'+f
def zipkeys(a,k):
    for i in a.infolist():
        if i.is_dir(): continue
        k.add((i.file_size,i.CRC))
        if i.filename.lower().endswith('.zip'):
            with tempfile.TemporaryFile() as t: shutil.copyfileobj(a.open(i),t); t.seek(0); zipkeys(zipfile.ZipFile(t),k)
saved={(os.path.getsize(f),crc(f)) for f in files(S)}
D='Decawave\\'; N='NordicRF\\'; V9=D+'DWM1001_DWM1001-DEV_MDEK1001_Sources_and_Docs_v9.zip'
T=[(D+'v9',[V9]),(D+'trek1000',[D+'trek1000.zip']),(D+'DWM1001_TDoA_TAG_1_3',[D+'DWM1001_TDoA_TAG_1_3.zip']),(D+'dw1000_api_rev2p14',[D+'dw1000_api_rev2p14.zip']),(D+'sources\\android_DRTLS_Manager_source_R2.0',[D+'DRTLS_Manager_source_R2.0.zip']),
(D+'sources\\dw1000_api_rev2p14_stsw',[D+'dw1000_api_rev2p14.zip']),(D+'sources\\arm-mbed',[D+'arm-mbed-DW1000-6c2ce1749d4a.zip']),(D+'sources\\DW3000_API_C0_rev4p0',[D+'DWS3000_Software-and-API-Guide.zip']),(D+'sources\\module_DWM1001C_TDoA_Tag_Sources_1.3',[D+'DWM1001_TDoA_TAG_1_3.zip']),
(D+'sources\\html',[V9]),(D+'sources\\v9_dwm1001_host_api',[V9]),(D+'sources\\v9_dwm_on_board_package',[V9]),
('Qorvo\\DW3xxx_XR6.0C_24Feb2022',['Qorvo\\DW3xxx_QM33_XR6.0C.zip']),
(N+'nRF5_SDK_15.0.0_a53641a',[N+'nRF5SDK1500a53641a.zip']),(N+'nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8',[N+'nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8.zip']),(N+'RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha',[N+'RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha.zip']),
(N+'nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_current',N+'nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_org'),
('Thingy53\\thingy53---hardware-files-0_8_0',['Thingy53\\thingy53---hardware-files-0_8_0.zip']),('Thingy53\\2022-08-03-precompiled-application-firmware',['Thingy53\\2022-08-03-precompiled-application-firmware.zip']),
('ESP32\\1.28inch_ESP32-2424S012',['ESP32\\1.28inch_ESP32-2424S012.zip']),('BME688\\bme_ai-studio-v2-0-0-win',['BME688\\bme_ai-studio-v2-0-0-win.zip']),
('zigbee\\cc2538-bsl-master',['zigbee\\cc2538-bsl-master.zip']),('eagle\\Eagle-Libraries-master',['eagle\\Eagle-Libraries-master.zip']),('eagle\\Smart-Prototyping_2Layer_Gerber with name layer',[])]
cache={}
from concurrent.futures import ThreadPoolExecutor
def run(t):
    folder,ref=t
    if isinstance(ref,str): k={(os.path.getsize(f),crc(f)) for f in files(P+ref)}
    else:
        k=set()
        for z in ref: zipkeys(zipfile.ZipFile(P+z),k)
    n=b=sv=0; bad=[]
    for f in files(P+folder):
        if f.lower().endswith('desktop.ini'): continue
        s=os.path.getsize(f); n+=1; b+=s; key=(s,crc(f))
        if key in k: continue
        if key in saved: sv+=1
        else: bad.append((f[len(P+folder)+1:],s))
    return folder,n,b,sv,bad
with ThreadPoolExecutor(4) as ex:
    for folder,n,b,sv,bad in ex.map(run,T):
        print(f'{folder}: {n} files {b/1e6:.0f} MB, {sv} in safety copy, {len(bad)} nowhere else, types {dict(Counter(os.path.splitext(x[0])[1] for x in bad).most_common(8))}',flush=True)
        for x in [x for x in bad if x[0].lower().endswith(('.hex','.bin','.c','.h','.txt','.emsession','.emproject','.md','.py','.zip','.json'))][:14]: print('    ',x)
        for x in [] if len(bad)>14 else bad: print('   *',x)
