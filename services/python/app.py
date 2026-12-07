import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import colorama
revision=1
dependency_ok=colorama.__version__=='0.4.6'
try: build=json.loads(Path('build.json').read_text(encoding='utf-8'))
except (OSError, ValueError): build={'built':False}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path=self.path.split('?',1)[0]
        status=200
        if path=='/health':
            body={'ok':dependency_ok}; status=200 if dependency_ok else 503
        elif path=='/build':
            body=build; status=200 if build.get('built') else 503
        elif path=='/':
            body={'ok':dependency_ok,'runtime':'github-ci-python','revision':revision,'message':os.environ.get('APP_MESSAGE','CI LAB'),'dependency':'colorama','dependencyOK':dependency_ok,'built':build.get('built',False)}
        else: body={'ok':False};status=404
        raw=json.dumps(body).encode('utf-8')
        self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
ThreadingHTTPServer(('127.0.0.1',int(os.environ.get('PORT','8080'))),Handler).serve_forever()
