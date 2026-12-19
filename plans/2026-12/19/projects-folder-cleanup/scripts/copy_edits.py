"""Copy files in unversioned vendor folders that look hand-edited. Same checksum list as copy_own.py."""
import os,shutil,hashlib,time,calendar
S='\\\\?\\C:\\Projects\\'; D='\\\\?\\C:\\Users\\wassi\\My Drive\\Projects\\old-projects\\'
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
SK={'.git','Output','build','_build','install','log','__pycache__','node_modules'}
EXT={'.c','.h','.cpp','.hpp','.py','.ino','.ipynb','.ld','.emsession','.yaml','.yml','.launch','.xml','.json','.md','.txt','.sh','.rviz','.urdf'}
B='Decawave\\sources\\'; R='room_view_bot\\yahboom-study'
rules=[(B+'v9_dwm_on_board_package','2021-01-01'),(B+'DW3000_API_C0_rev4p0','2021-01-01'),(B+'module_DWM1001C_TDoA_Tag_Sources_1.3','2020-01-01'),
 ('NordicRF\\nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8','2021-02-01'),('ESP32\\S3-Wall-LCD-TFT\\4.0inch_ESP32-4848S040\\1-Demo\\Demo_Arduino\\2_1_Helloworld','2024-02-01'),
 ('room_view_bot\\ros_samples\\x3_yahboomcar_ws\\src','2023-12-01'),(R+'\\ROSMASTER-X3-PLUS\\ROSMASTER-X3Plus_ROS1_code\\Rosmaster\\Sample','2025-10-01')]
L=[B+'arm-mbed\\Grob&Stadler - DecaWave.zip']
for r,since in rules:
    t0=calendar.timegm(time.strptime(since,'%Y-%m-%d'))
    for d,ds,fs in os.walk(S+r):
        ds[:]=[x for x in ds if x not in SK]
        for f in fs:
            p=d+'\\'+f
            if os.path.splitext(f)[1].lower() in EXT and os.stat(p).st_mtime>=t0: L.append(p[len(S):])
sums=dict(reversed(l.rstrip('\n').split('  ',1)) for l in open(D+'SHA256SUMS.txt',encoding='utf-8'))
for f in L:
    t=D+f; os.makedirs(os.path.dirname(t),exist_ok=True); shutil.copy2(S+f,t); assert sha(t)==sha(S+f); sums[f.replace('\\','/')]=sha(t)
    print(os.path.getsize(S+f),time.strftime('%Y-%m-%d',time.gmtime(os.stat(S+f).st_mtime)),f)
open(D+'SHA256SUMS.txt','w',encoding='utf-8',newline='\n').writelines(f'{v}  {k}\n' for k,v in sorted(sums.items()))
print(len(L),'copied;',len(sums),'entries')
