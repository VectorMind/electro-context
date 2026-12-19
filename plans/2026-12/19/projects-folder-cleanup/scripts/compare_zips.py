"""Compare unpacked vendor folders with the zip they came from, by size and CRC. Read-only."""
import os,shutil,tempfile,zipfile,zlib
P='\\\\?\\C:\\Projects\\'
def crc(p):
    c=0
    with open(p,'rb') as f:
        while b:=f.read(1<<20): c=zlib.crc32(b,c)
    return c
pairs=[('Decawave\\DWM1001_DWM1001-DEV_MDEK1001_Sources_and_Docs_v9.zip','Decawave\\v9'),('Decawave\\trek1000.zip','Decawave\\trek1000'),('Decawave\\DRTLS_Manager_source_R2.0.zip','Decawave\\sources\\android_DRTLS_Manager_source_R2.0'),
('Decawave\\DWM1001_TDoA_TAG_1_3.zip','Decawave\\DWM1001_TDoA_TAG_1_3'),('Decawave\\dw1000_api_rev2p14.zip','Decawave\\dw1000_api_rev2p14'),('NordicRF\\nRF5SDK1500a53641a.zip','NordicRF\\nRF5_SDK_15.0.0_a53641a'),
('NordicRF\\nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8.zip','NordicRF\\nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8'),('NordicRF\\RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha.zip','NordicRF\\RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha'),
('Thingy53\\thingy53---hardware-files-0_8_0.zip','Thingy53\\thingy53---hardware-files-0_8_0'),('Thingy53\\2022-08-03-precompiled-application-firmware.zip','Thingy53\\2022-08-03-precompiled-application-firmware'),('Qorvo\\DW3xxx_QM33_XR6.0C.zip','Qorvo\\DW3xxx_XR6.0C_24Feb2022'),('ESP32\\1.28inch_ESP32-2424S012.zip','ESP32\\1.28inch_ESP32-2424S012'),('BME688\\bme_ai-studio-v2-0-0-win.zip','BME688\\bme_ai-studio-v2-0-0-win')]
GEN=('\\Output\\','\\_build\\','\\Listings\\','\\Objects\\')
for z,folder in pairs:
    Z=zipfile.ZipFile(P+z); known={}
    names={}
    def read(archive):
        for i in archive.infolist():
            if i.is_dir(): continue
            known.setdefault((i.file_size,i.CRC),i.filename); names.setdefault(os.path.basename(i.filename).lower(),[]).append(i.filename)
            if i.filename.lower().endswith('.zip'):               # vendors pack zips inside zips
                with tempfile.TemporaryFile() as t:
                    shutil.copyfileobj(archive.open(i),t); t.seek(0); read(zipfile.ZipFile(t))
    read(Z)
    sizes={k[0] for k in known}; bad=[];n=0;gen=0
    for d,_,fs in os.walk(P+folder):
        for f in fs:
            if f.lower()=='desktop.ini': continue
            p=d+'\\'+f; n+=1; s=os.path.getsize(p)
            if s not in sizes or (s,crc(p)) not in known:
                if any(g in p for g in GEN): gen+=1
                else: bad.append((p[len(P+folder)+1:],s,'changed' if f.lower() in names else 'new'))
    print(f'{z} ({os.path.getsize(P+z)/1e6:.0f} MB) vs {folder}: {n} files, {len(bad)} not in the zip, {gen} build output',flush=True)
    for b in bad[:25]: print('    ',b)
