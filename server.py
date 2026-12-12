from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json, sqlite3, re, time, os
ROOT=Path(__file__).resolve().parent
DB=Path(os.environ.get('KHUM_DB', str(ROOT/'feedback.sqlite3')))
VALID={f'{g}-{i}' for g,n in enumerate([7,4,2,2,2,2]) for i in range(n)}
with sqlite3.connect(DB) as c:
    c.execute('CREATE TABLE IF NOT EXISTS reviews (drink TEXT, client TEXT, name TEXT, stars INTEGER, comment TEXT, ts INTEGER, PRIMARY KEY(drink,client))')
def entry(row):
    return dict(phone=row[0],name=row[1],stars=row[2],comment=row[3],time=row[4],verified=False)
class Handler(BaseHTTPRequestHandler):
    def send(self,status,data,ctype='application/json; charset=utf-8'):
        if not isinstance(data,bytes): data=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status); self.send_header('Content-Type',ctype); self.send_header('Content-Length',str(len(data))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        path=self.path.split('?')[0]
        if path=='/': self.send(200,(ROOT/'index.html').read_bytes(),'text/html; charset=utf-8')
        elif path=='/api/reviews':
            result={}
            with sqlite3.connect(DB) as c:
                for drink,*row in c.execute('SELECT drink,client,name,stars,comment,ts FROM reviews ORDER BY ts'):
                    item=entry(row)
                    if item['phone']!=self.headers.get('X-Khum-Client'): item['phone']=''
                    result.setdefault(drink,[]).append(item)
            self.send(200,result)
        else: self.send(404,{'error':'Not found'})
    def do_POST(self):
        if self.path!='/api/reviews': return self.send(404,{'error':'Not found'})
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=8192: raise ValueError()
            d=json.loads(self.rfile.read(n)); drink=d['id']; client=d['client']; name=d['name'].strip(); stars=d['stars']; comment=d['comment'].strip()
            if drink not in VALID or not re.fullmatch(r'mk-[0-9a-f]{32}',client) or not 1<=len(name)<=100 or type(stars)!=int or not 1<=stars<=5 or not 1<=len(comment)<=500: raise ValueError()
        except (ValueError,TypeError,KeyError,AttributeError): return self.send(400,{'error':'Invalid review'})
        ts=int(time.time()*1000)
        with sqlite3.connect(DB) as c:
            c.execute('INSERT INTO reviews VALUES (?,?,?,?,?,?) ON CONFLICT(drink,client) DO UPDATE SET name=excluded.name, stars=excluded.stars, comment=excluded.comment, ts=excluded.ts',(drink,client,name,stars,comment,ts))
        self.send(200,entry((client,name,stars,comment,ts)))
if __name__=='__main__':
    port=int(os.environ.get('PORT','8000')); print(f'Matcha Khum: http://localhost:{port}',flush=True); ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
