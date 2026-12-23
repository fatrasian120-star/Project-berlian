# SFX disintesis sendiri (tanpa file pihak lain), dicampur dengan narasi.wav -> audio.mp3
import numpy as np, subprocess, wave
SR=44100; N=int(46.3*SR); rng=np.random.default_rng(3); fx=np.zeros(N)
def t(d): return np.arange(int(d*SR))/SR
def put(at,x,g=1):
    i=int(at*SR); x=x[:N-i]; fx[i:i+len(x)]+=x*g
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def noise(d): return rng.uniform(-1,1,int(d*SR))
def ring(f,d,k): a=t(d); return sum(np.sin(2*np.pi*f*m*a)/m for m in (1,2.76,5.4))*np.exp(-a*k)*np.minimum(1,a*400)
def whoosh(at,d=.45,g=.3): a=t(d); n=noise(d); put(at,(lp(n,6)-lp(n,40))*np.sin(np.pi*a/d)**2,g)
def coins(a,b,g=.1):
    for x in np.arange(a,b,.09): put(x+rng.uniform(0,.05),ring(rng.uniform(2200,3400),.18,28),g*rng.uniform(.5,1))
def gems(at,n=7,g=.09):
    for i in range(n): put(at+i*.06,ring(1400*2**(i/6),.4,11),g)
def thud(at,g=.4): a=t(.22); put(at,(np.sin(2*np.pi*(90-60*a)*a)+lp(noise(.22),25)*1.5)*np.exp(-a*22),g)
def steps(a,b,g=.22):
    for x in np.arange(a,b,.285): thud(x,g)
def boom(at): a=t(.9); put(at,(np.sin(2*np.pi*(70-30*a)*a)+lp(noise(.9),12))*np.exp(-a*6),.6)
def cheer(at,d=1.6):
    a=t(d); v=sum(np.sin(2*np.pi*(f*a+4*np.sin(2*np.pi*rng.uniform(4,7)*a)/6))for f in rng.uniform(280,700,14))/14
    put(at,(v*.8+(lp(noise(d),4)-lp(noise(d),30))*.8)*np.sin(np.pi*a/d),.22)
for c in (0,6.83,9.63,14.13,16.35,19.23,21.6,27.48,31.58,33.06,37.0,40.82,42.1): whoosh(max(0,c-.2))
steps(1.2,4.2,.18); put(.1,ring(520,1.2,3),.12); gems(4.3,10)
put(7.0,ring(180,.5,5),.2); gems(8.0,6); put(9.0,ring(660,.5,6),.1)
put(9.75,ring(1046,.9,4),.14); put(9.87,ring(1568,.9,4),.12); coins(10.2,13.8,.08)
coins(14.8,16.1); gems(15.2,4)
for x in np.arange(16.6,19.1,.7): thud(x,.45); gems(x+.3,4,.06)
for x in np.arange(16.35,19.2,.16):  # jangkrik
    put(x,np.sin(2*np.pi*4300*t(.07))*np.sin(np.pi*t(.07)/.07)*(1+np.sin(2*np.pi*55*t(.07))),.025)
put(19.3,lp(noise(2.2),60)*(1+np.sin(2*np.pi*7*t(2.2))),.5); steps(19.3,21.4,.16)
for x in np.arange(21.8,27.3,.7): thud(x,.35); put(x,ring(900,.15,35),.08)
for x in (22.6,23.9,24.5): gems(x,8)
for a0,b0 in ((14.9,16.1),(27.7,31.4),(44.0,45.6),(25.9,27.3)):
    for q in np.arange(a0,b0,.23): put(q,(noise(.12)-lp(noise(.12),3))*np.sin(np.pi*t(.12)/.12),.07)
thud(25.7,.7); gems(25.72,14,.06); put(25.7,noise(.25)*np.exp(-t(.25)*16),.25)
cheer(25.75,1.7); coins(27.6,31.4,.11); put(30.9,ring(1318,.8,4),.12)
steps(31.65,33.0,.3); whoosh(31.7,.9,.45)
steps(33.1,34.9,.2); gems(35.2,5,.05); put(36.3,ring(740,.6,5),.1)
for x in (37.15,37.5,37.85): gems(x,3)
put(38.6,ring(150,.8,4),.25)
boom(41.0); put(41.0,noise(.08)*np.linspace(1,0,int(.08*SR)),.4)
steps(42.1,43.7,.16)
for i in range(6): put(44.6+i*.08,ring(rng.uniform(380,620),.6,9),.12)
coins(44.0,45.6,.06)
wind=lp(noise(46.3),90); env=np.zeros(N)
for a,b in ((19.23,27.48),(31.58,40.82),(42.1,46.3)): env[int(a*SR):int(b*SR)]=1
fx+=wind*lp(env,1) *.25
raw=subprocess.run(['ffmpeg','-v','error','-i','narasi.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
v=np.frombuffer(raw,np.float32)[:N]; mix=np.zeros(N); mix[:len(v)]=v
mix=mix+fx*.55; mix/=max(1,np.abs(mix).max()/.97)
with wave.open('mix.wav','wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-b:a','192k','audio.mp3'],check=True)
print('puncak sfx',np.abs(fx*.55).max().round(2),'narasi',np.abs(v).max().round(2))
