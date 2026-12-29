import json,sys,soundfile as sf,librosa,numpy as np
from faster_whisper import WhisperModel
v,sr=sf.read(sys.argv[1]);v=v if v.ndim==1 else v.mean(1);T=json.load(open('timeline.json'));m=WhisperModel('small',device='cpu',compute_type='int8')
for l in T['lines']:
    x=librosa.resample(v[int(l['t0']*sr):int(l['t1']*sr)].astype('float32'),orig_sr=sr,target_sr=16000);f,vo,_=librosa.pyin(x,fmin=70,fmax=600,sr=16000)
    print(l['who'],l['t0'],l['t1'],'f0',int(np.nanmedian(f)),'|',' '.join(s.text for s in m.transcribe(x,language='ar')[0]))
