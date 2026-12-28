# soft footsteps on dry leaves for the six backward steps, under the voice
import numpy as np,wave
w=wave.open('/tmp/fx/v2s/mix28i.wav');n,ch,sr=w.getnframes(),w.getnchannels(),w.getframerate();assert w.getsampwidth()==2
x=np.frombuffer(w.readframes(n),'<i2').reshape(-1,ch).astype(float)/32768;r=np.random.default_rng(5);y=np.zeros_like(x)
for i in range(6):
    t0=7.60+.44*(i+1)-.03;m=int(.26*sr);t=np.arange(m)/sr
    s=r.standard_normal(m);f=np.fft.rfft(s);q=np.fft.rfftfreq(m,1/sr);s=np.fft.irfft(f*np.exp(-((np.log2(np.maximum(q,1)/2300))/1.1)**2),m);s/=abs(s).max()
    g=(np.convolve((r.random(m)<.004)*r.random(m),np.exp(-np.arange(int(.012*sr))/(.003*sr)))[:m]);g/=g.max()+1e-9
    e=np.exp(-t/.07)*np.minimum(1,t/.006);th=np.sin(2*np.pi*(70-60*t)*t)*np.exp(-t/.05)
    v=(.6*s*e*(.35+.65*g)+.5*th)*.36;a=int(t0*sr);pan=(.8,1.) if i%2 else (1.,.8)
    for c in range(ch): y[a:a+m,c]+=v*pan[c%2]
z=np.clip(x+y,-.98,.98);o=wave.open('/tmp/fx/v2s/mix28s.wav','w');o.setparams(w.getparams());o.writeframes((z*32767).astype('<i2').tobytes());o.close()
a,b=int(7.6*sr),int(10.4*sr);d=lambda k:20*np.log10(np.sqrt((k[a:b]**2).mean()));print('voice mix',d(x),'steps',d(y),'peak',abs(z).max())
