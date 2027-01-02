# Muzik latar dan bunyi kesan, dijana sendiri (tiada hak cipta pihak lain)
import numpy as np,wave,os
sr=44100;T=21.;n=int(sr*T);o=np.zeros(n);rg=np.random.default_rng(7)
f=lambda m:440*2**((m-69)/12)
def add(x,t,g):
    i=int(t*sr);j=min(n,i+len(x));o[i:j]+=g*x[:j-i]
tt=lambda d:np.arange(int(d*sr))/sr
beat=60/100;C=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]]
for i in range(int(T/(beat*4))+1):
    t=tt(beat*4+.5);e=np.minimum(1,t/.3)*np.exp(-t*.5)
    for m in C[i%4]:add(np.sin(2*np.pi*f(m)*t)*e,i*beat*4,.05)
    add(np.sin(2*np.pi*f(C[i%4][0]-12)*t)*e,i*beat*4,.09)
for k in range(int(T/beat*2)):
    t=tt(.4);add(np.sin(2*np.pi*f(C[int(k/8)%4][k%3]+12)*t)*np.exp(-t*10),k*beat/2,.05)
    if k%2==0:
        t=tt(.25);add(np.sin(2*np.pi*np.cumsum(50+90*np.exp(-t*30))/sr)*np.exp(-t*18),k*beat/2,.2)
    else:
        t=tt(.05);add(rg.standard_normal(len(t))*np.exp(-t*90),k*beat/2,.02)
def whoosh(a):
    t=tt(.35);x=np.convolve(rg.standard_normal(len(t)),np.ones(12)/12,'same');add(x*np.sin(np.pi*t/.35)**2,a-.1,.45)
def hit(a):
    t=tt(.4);add(np.sin(2*np.pi*np.cumsum(45+100*np.exp(-t*25))/sr)*np.exp(-t*10)+.3*rg.standard_normal(len(t))*np.exp(-t*60),a,.6)
def pop(a):
    t=tt(.12);add(np.sin(2*np.pi*np.cumsum(700+6000*t)/sr)*np.exp(-t*30),a,.22)
def ding(a):
    t=tt(1.);add((np.sin(2*np.pi*1568*t)+.5*np.sin(2*np.pi*2352*t))*np.exp(-t*4),a,.13)
for a in(3.2,7.6,12.6,16.8):whoosh(a)
hit(.5);hit(5.6);hit(10.9);ding(10.95)
for a in(7.9,8.6,9.8,12.95,13.35,13.75,14.15,14.75):pop(a)
pop(17.5);ding(17.55)
o[-int(sr):]*=np.linspace(1,0,sr);o*=.8/np.abs(o).max()
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out/audio.wav')
w=wave.open(p,'w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
