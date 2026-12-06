import os, json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
REVISION=1
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health': status, data=200, {'ok':True}
        elif self.path == '/': status, data=200, {'ok':True,'runtime':'github-lab-python','revision':REVISION,'message':os.environ.get('APP_MESSAGE','GitHub V1')}
        else: status, data=404, {'ok':False}
        raw=json.dumps(data).encode('utf-8')
        self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
ThreadingHTTPServer(('0.0.0.0',int(os.environ.get('PORT','8080'))),Handler).serve_forever()
