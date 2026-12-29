import asyncio,os,ssl,json,subprocess,wave,re,difflib,numpy as np,edge_tts,edge_tts.communicate as C
C._SSL_CTX=ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
SR=48000
P=[('Uma orca solta uma foca morta do lado de um barco... e espera.',None,.2),
('Isso é um presente, ou é uma isca?',None,.9),
('Aconteceu no Canadá, em dois mil e dezoito. E não foi um caso isolado.','Aconteceu no Canadá, em 2018. E não foi um caso isolado.',.6),
('Em vinte anos, foram trinta e quatro encontros parecidos, em quatro oceanos.',None,.35),
('A orca chega por conta própria, larga alguma coisa na frente de uma pessoa e fica olhando o que ela vai fazer.',None,.55),
('Em sete deles, a pessoa não quis. E a orca ofereceu de novo.',None,.5)]
async def one(t):
    for n in range(6):
        try:
            a=b'';w=[]
            async for k in edge_tts.Communicate(t,'pt-BR-AntonioNeural',rate='-5%',boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY')).stream():
                if k['type']=='audio': a+=k['data']
                elif k['type']=='WordBoundary': w.append([k['offset']/1e7,(k['offset']+k['duration'])/1e7,k['text']])
            return a,w
        except Exception:
            if n==5: raise
            await asyncio.sleep(3+n*3)
norm=lambda s:re.sub(r'\W','',s.lower())
pcm=[];words=[];t=0
for i,(v,l,gap) in enumerate(P):
    a,w=asyncio.run(one(v));open('c.mp3','wb').write(a)
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','c.mp3','-f','s16le','-ac','1','-ar',str(SR),'-']),np.int16)
    s=max(0,int((w[0][0]-.03)*SR));e=min(len(x),int((w[-1][1]+.15)*SR));x=x[s:e]
    pcm.append(np.zeros(int(gap*SR),np.int16));t+=int(gap*SR)/SR
    real=(l or v).split()
    sm=difflib.SequenceMatcher(None,[norm(r) for r in real],[norm(k[2]) for k in w],autojunk=False)
    T=[None]*len(real)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='insert' or i2==i1: continue
        a0=w[j1][0] if j2>j1 else w[min(j1,len(w)-1)][0];b0=w[j2-1][1] if j2>j1 else a0+.2
        if tag=='equal':
            for k in range(i1,i2): T[k]=tuple(w[j1+k-i1][:2])
            continue
        for k in range(i1,i2): T[k]=(a0+(b0-a0)*(k-i1)/(i2-i1),a0+(b0-a0)*(k-i1+1)/(i2-i1))
    for r,(a0,b0) in zip(real,T): words.append([t+a0-s/SR,t+b0-s/SR,r,i])
    pcm.append(x);t+=len(x)/SR
y=np.concatenate(pcm)
f=wave.open('voz.wav','wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes(y.tobytes());f.close()
json.dump(words,open('words.json','w'),ensure_ascii=False);print(len(words),t)
for k,w_ in enumerate(words): print(k,round(w_[0],2),w_[2],end='; ')
