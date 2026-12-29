import asyncio,os,ssl,json,subprocess,wave,re,difflib,numpy as np,edge_tts,edge_tts.communicate as C
C._SSL_CTX=ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
SR=48000;F='/home/claude/nuncavisto/roteirista/2026-12-29_orcas-presente-ou-isca/'
rows=[]
for l in open(F+'2-editor.md'):
    m=re.match(r'\|\s*(\d+)\s*\|[^|]*\|([^|]*)\|([^|]*)\|',l)
    if m: rows.append((int(m[1]),m[2].strip(),m[3].strip()))
assert [r[0] for r in rows]==list(range(1,106)),len(rows)
json.dump(rows,open('rows.json','w'),ensure_ascii=False)
def par(f): return [p.strip() for p in open(F+f).read().split('\n\n') if p.strip()]
V=par('1-voz.txt')
norm=lambda s:re.sub(r'\W','',s.lower())
async def one(t):
    for n in range(7):
        try:
            a=b'';w=[]
            async for k in edge_tts.Communicate(t,'pt-BR-AntonioNeural',rate='-5%',boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY')).stream():
                if k['type']=='audio': a+=k['data']
                elif k['type']=='WordBoundary': w.append([k['offset']/1e7,(k['offset']+k['duration'])/1e7,k['text']])
            return a,w
        except Exception:
            if n==6: raise
            await asyncio.sleep(3+n*3)
# pausas maiores pedidas no roteiro
cortes=['e ele dava o bote.','Ela solta','e espera a resposta']
pcm=[np.zeros(int(.2*SR),np.int16)];t=.2;heard=[]
for i,p in enumerate(V):
    partes=[p]
    for c in ['e ele dava o bote','Ou quase.','Ela solta a comida']:
        partes=[y for x in partes for y in (re.split(r'(?='+re.escape(c)+')',x) if c in x else [x]) if y.strip()]
    for j,pt in enumerate(partes):
        a,w=asyncio.run(one(pt.strip()));open('c.mp3','wb').write(a)
        x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','c.mp3','-f','s16le','-ac','1','-ar',str(SR),'-']),np.int16)
        s=max(0,int((w[0][0]-.03)*SR));e=min(len(x),int((w[-1][1]+.15)*SR));x=x[s:e]
        gap=0 if i==0 and j==0 else (.75 if j==0 else .6)
        pcm.append(np.zeros(int(gap*SR),np.int16));t+=int(gap*SR)/SR
        heard+=[[t+a0-s/SR,t+b0-s/SR,k] for a0,b0,k in w];pcm.append(x);t+=len(x)/SR
    print(i+1,len(V),round(t),flush=True)
y=np.concatenate(pcm)
# pausa depois de "e espera" (cenas 2)
f=wave.open('voz.wav','wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes(y.tobytes());f.close()
# alinha o texto das cenas com o que foi falado
real=[(w,r[0]) for r in rows for w in r[1].split()]
sm=difflib.SequenceMatcher(None,[norm(w) for w,_ in real],[norm(k[2]) for k in heard],autojunk=False)
T=[None]*len(real);eq=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if i2==i1: continue
    if tag=='equal':
        for k in range(i1,i2): T[k]=heard[j1+k-i1][:2]; eq+=1
        continue
    a0=heard[min(j1,len(heard)-1)][0];b0=heard[j2-1][1] if j2>j1 else a0+.15*(i2-i1)
    for k in range(i1,i2): T[k]=[a0+(b0-a0)*(k-i1)/(i2-i1),a0+(b0-a0)*(k-i1+1)/(i2-i1)]
json.dump([[T[k][0],T[k][1],w,n] for k,(w,n) in enumerate(real)],open('words.json','w'),ensure_ascii=False)
print('dur',t,'iguais',eq,len(real),len(heard))
