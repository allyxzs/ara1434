import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo, plan
from .web import PAGE
PORT=14340
def make_server(port=PORT):
    class H(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def send_body(self,code,body,ctype):
            data=body.encode() if isinstance(body,str) else body
            self.send_response(code); self.send_header("Content-Type",ctype)
            self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
        def do_GET(self):
            if self.path=="/": self.send_body(200,PAGE,"text/html; charset=utf-8")
            elif self.path=="/api/health": self.send_body(200,json.dumps({"ok":True,"agente":"ara1434","porta":PORT}),"application/json")
            elif self.path=="/api/demo": self.send_body(200,json.dumps(demo()),"application/json")
            else: self.send_body(404,json.dumps({"error":"not found"}),"application/json")
        def do_POST(self):
            try:
                length=int(self.headers.get("Content-Length",0)); payload=json.loads(self.rfile.read(length) or b"{}")
                if self.path=="/api/plan": self.send_body(200,json.dumps(plan(payload["observations"])),"application/json")
                else: self.send_body(404,json.dumps({"error":"not found"}),"application/json")
            except Exception as e: self.send_body(400,json.dumps({"error":str(e)}),"application/json")
    return ThreadingHTTPServer(("127.0.0.1",port),H)
def serve():
    print(f"ARA 1434 on http://127.0.0.1:{PORT}"); make_server().serve_forever()
