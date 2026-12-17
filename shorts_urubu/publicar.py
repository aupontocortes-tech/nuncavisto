"""Publica UM Short do vídeo do urubu (Nunca Visto). Uso: python3 shorts_urubu/publicar.py 01
Só sai pelo botão do app (estado 'manual'). Pasta fora de publicar/, então o robô diário não mexe."""
import os, sys, json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.auth.transport.requests import Request
alvo = sys.argv[1] if len(sys.argv) > 1 else ''
d = os.path.join('shorts_urubu', alvo); mf = os.path.join(d, 'meta.json')
if not alvo or not os.path.exists(mf): sys.exit('short não encontrado')
m = json.load(open(mf, encoding='utf-8'))
if m.get('estado') != 'manual': sys.exit('já publicado ou não liberado')
c = Credentials.from_authorized_user_info(json.loads(os.environ['YT_TOKEN_JSON']))
if not c.valid: c.refresh(Request())
yt = build('youtube', 'v3', credentials=c)
body = {'snippet': {'title': m['titulo'][:100], 'description': m['descricao'][:4900], 'tags': m.get('tags', []), 'categoryId': '15', 'defaultLanguage': 'pt-BR', 'defaultAudioLanguage': 'pt-BR'},
        'status': {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': bool(m.get('sintetico'))}}
v = yt.videos().insert(part='snippet,status', body=body, media_body=MediaFileUpload(os.path.join(d, 'short.mp4'), chunksize=-1, resumable=True)).execute()
capa = os.path.join(d, 'capa.jpg')
if os.path.exists(capa):
    try: yt.thumbnails().set(videoId=v['id'], media_body=MediaFileUpload(capa, mimetype='image/jpeg')).execute()
    except Exception as e: print('AVISO capa:', str(e)[:200])
m['estado'] = 'publicado'; m['video_id'] = v['id']; m['link'] = 'https://youtube.com/shorts/' + v['id']
json.dump(m, open(mf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('PUBLICADO', v['id'])
