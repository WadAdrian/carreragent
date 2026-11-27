from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import os, json, base64
from engine import *
ROOT=Path(__file__).parent
class Handler(BaseHTTPRequestHandler):
 def send(self,status,data,kind='application/json'):
  b=data if isinstance(data,bytes) else json.dumps(data).encode(); self.send_response(status); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(b))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(b)
 def do_GET(self):
  if self.path in ('/','/app.js','/style.css'):
   file,typ={'/':('index.html','text/html; charset=utf-8'),'/app.js':('app.js','text/javascript; charset=utf-8'),'/style.css':('style.css','text/css; charset=utf-8')}[self.path]; self.send(200,(ROOT/'static'/file).read_bytes(),typ)
  elif self.path=='/api/config': self.send(200,{'questions':QUESTIONS,'ai':bool(os.getenv('LLM_BASE_URL') and os.getenv('LLM_MODEL')),'adzuna':bool(os.getenv('ADZUNA_APP_ID') and os.getenv('ADZUNA_APP_KEY'))})
  else: self.send(404,{'error':'Not found'})
 def do_POST(self):
  try:
   host=self.headers.get('Host','')
   origin=self.headers.get('Origin')
   if host not in (f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}') or (origin and origin != 'http://'+host):
    self.send(403,{'error':'Only requests from the local app are accepted.'}); return
   if self.headers.get('Content-Type','').split(';')[0].strip()!='application/json':
    self.send(415,{'error':'Expected JSON.'}); return
   length=int(self.headers.get('Content-Length','0'))
   if length>10*1024*1024: raise ValueError('Request too large')
   d=json.loads(self.rfile.read(length)); p=d.get('profile',{})
   if self.path=='/api/intake': out=intake(d['text'],d.get('kind'))
   elif self.path=='/api/upload':
    t=extract_upload(d['name'],base64.b64decode(d['data'],validate=True)); out={'text':t,**intake(t)}
   elif self.path=='/api/followup': out=followup(p,d.get('history',[]))
   elif self.path=='/api/roles': out=roles(p)
   elif self.path=='/api/search': out=search(p,d.get('boards',''),d.get('demo',False))
   elif self.path=='/api/rank': out=rank(p,job(d['title'],d.get('company',''),d.get('location',''),d['description'],d.get('url',''),'manual'))
   elif self.path=='/api/plan': out=resume_plan(p,d.get('target',''),d.get('description',''))
   elif self.path=='/api/pdf': out=render_resume(p,d['items'])
   else: self.send(404,{'error':'Not found'}); return
   self.send(200,out)
  except (ValueError,KeyError,TypeError) as e: self.send(400,{'error':str(e)})
  except Exception as e: self.send(500,{'error':f'Operation failed ({type(e).__name__}). Check local server and configuration.'})
if __name__=='__main__':
 port=int(os.getenv('PORT','8000')); print(f'Career Agent: http://127.0.0.1:{port}',flush=True); ThreadingHTTPServer(('127.0.0.1',port),Handler).serve_forever()
