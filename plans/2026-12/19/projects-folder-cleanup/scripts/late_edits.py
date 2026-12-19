"""In folders without Git, list source files changed clearly after most of the folder, which hints at own edits. Read-only."""
import os,time,collections
P='\\\\?\\C:\\Projects\\'
F=['BME688\\DevKit-HUZZAH32','BME688\\bme_ai-studio-v2-0-0-win','Decawave\\DWM1001_TDoA_TAG_1_3','Decawave\\dw1000_api_rev2p14','Decawave\\sources\\android_DRTLS_Manager_source_R2.0','Decawave\\sources\\dw1000_api_rev2p14_stsw','Decawave\\sources\\DW3000_API_C0_rev4p0','Decawave\\sources\\arm-mbed','Decawave\\sources\\html','Decawave\\sources\\module_DWM1001C_TDoA_Tag_Sources_1.3','Decawave\\sources\\v9_dwm1001_host_api','Decawave\\sources\\v9_dwm_on_board_package','Decawave\\v9','Decawave\\trek1000','ESP32\\1.28inch_ESP32-2424S012','ESP32\\S3-Wall-LCD-TFT','NordicRF\\nRF5_SDK_15.0.0_a53641a','NordicRF\\nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8','NordicRF\\jLink','NordicRF\\RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha','Qorvo','Thingy53\\2022-08-03-precompiled-application-firmware','Thingy53\\thingy53---hardware-files-0_8_0','stm\\STM32_Examples','stm\\STM32H747','zigbee\\cc2538-bsl-master',
'room_view_bot\\ros_samples\\robot_localization','room_view_bot\\ros_samples\\robot_localization_official','room_view_bot\\ros_samples\\x3_yahboomcar_tutorials','room_view_bot\\ros_samples\\x3_yahboomcar_ws','room_view_bot\\yahboom-study']
SK={'.git','Output','build','_build','Debug','Release','Objects','Listings','install','log','node_modules','__pycache__'}
for r in F:
    L=[]
    for d,ds,fs in os.walk(P+r):
        ds[:]=[x for x in ds if x not in SK and not os.path.exists(d+'\\'+x+'\\.git')]
        for f in fs:
            if f.lower()=='desktop.ini': continue
            s=os.stat(d+'\\'+f); L.append((s.st_mtime,(d+'\\'+f)[len(P+r)+1:],s.st_size))
    if not L: print(r,'empty'); continue
    L.sort(); bulk=L[int(len(L)*.9)][0]; late=[x for x in L if x[0]>bulk+3*86400]
    print(f"{r} | {len(L)} files, 90% by {time.strftime('%Y-%m-%d',time.gmtime(bulk))}, later {len(late)}")
    for t,f,s in late[-14:]: print('     ',time.strftime('%Y-%m-%d',time.gmtime(t)),s,f[:150])
