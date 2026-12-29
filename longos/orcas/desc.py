import json
src=open('/home/claude/nuncavisto/roteirista/2026-12-29_orcas-presente-ou-isca/2-editor.md').read()
d=src.split('**Descrição:**\n')[1].split('\n**Tags:**')[0]
a=d.split('Capítulos:')[0];f=d.split('Fontes:\n')[1].split('\nImagens reais')[0]
w=json.load(open('words.json'));S={}
for x in w: S.setdefault(x[3],x[0]-.12)
caps='\n'.join(f"{int(0 if n==1 else S[n])//60:02d}:{int(0 if n==1 else S[n])%60:02d} {t}" for n,t in ((1,'A oferta'),(13,'Os dois irmãos'),(24,'A foca e a lista estranha'),(38,'A orca que usava isca'),(48,'O detalhe que muda tudo'),(61,'O que a comida significa pra elas'),(75,'O que ninguém sabe'),(85,'O lugar que respondeu'),(99,'Presente ou isca?')))
cred={**json.load(open('../dl/inat_cred.json')),**json.load(open('../dl/inat_cred2.json'))}
ft='; '.join(f"{n}: {cred[k]}" for n,k in (('foca','seal1'),('arraia','ray0'),('água-viva','jelly0'),('tartaruga','turtle1'),('peixe-lua','mola3'),('alga','kelp0'),('salmão','nerka4'))).replace('some rights reserved (CC BY)','CC BY').replace('no rights reserved','domínio público (CC0)')
tail=d.split('\n#orcas')[1] if '\n#orcas' in d else ' #vidamarinha #oceano #curiosidades'
out=f"""TÍTULO: A orca te deu comida. É isca?

DESCRIÇÃO:
{a.strip()}

Capítulos:
{caps}

Fontes:
{f.strip()}

Imagens reais meramente ilustrativas: os animais mostrados não são os da história. As cenas de Old Tom são ilustrações.
Vídeos: NOAA Fisheries / Vancouver Aquarium. Filmed under NMFS ESA/MMPA Permit #16163 and DFO research permit MML#18. Cinematography: Paul B. Hillman e NOAA Fisheries.
Fotos (iNaturalist), CC BY 4.0 salvo indicação: {ft}.
Música: Kevin MacLeod (incompetech.com), CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ - Floating Cities, Dreamy Flashback, Constancy Part Three, Hidden Past, Ossuary 6 - Air.

#orcas #vidamarinha #oceano #curiosidades

TAGS: orca, orcas e humanos, orca oferece comida, inteligência das orcas, Old Tom, vida marinha, animais, Nunca Visto

COMENTÁRIO FIXADO: Orca parada na sua frente, esperando. Você conseguia não fazer nada?
"""
open('descricao.txt','w').write(out);print(out)
