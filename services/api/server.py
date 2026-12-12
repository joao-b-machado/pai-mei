import json,os
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from services.application import Application
def handler_for(app,tokens):
 class Handler(BaseHTTPRequestHandler):
  def send_json(self,code,data):
   body=json.dumps(data,ensure_ascii=False).encode(); self.send_response(code); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
  def do_GET(self):
   if self.path=="/health": return self.send_json(200,{"status":"ok","service":"pai-mei-api"})
   return self.send_json(404,{"error":"not_found"})
  def do_POST(self):
   if self.path!="/v1/operations": return self.send_json(404,{"error":"not_found"})
   auth=self.headers.get("Authorization",""); token=auth[7:] if auth.startswith("Bearer ") else ""; roles=tokens.get(token)
   if not roles: return self.send_json(401,{"error":"unauthorized"})
   try:
    size=int(self.headers.get("Content-Length","0"))
    if size<1 or size>1000000: return self.send_json(413,{"error":"invalid_body_size"})
    env=json.loads(self.rfile.read(size)); result=app.execute(env,set(roles)); code={"success":200,"rejected":403,"conflict":409,"failed":500,"unsupported":501}[result["status"]]; return self.send_json(code,result)
   except (ValueError,json.JSONDecodeError) as exc: return self.send_json(400,{"error":"invalid_request","message":str(exc)})
 return Handler
def main():
 tokens=json.loads(os.environ.get("PAI_MEI_TOKENS","{}"))
 if not tokens: raise SystemExit("Set PAI_MEI_TOKENS as JSON token-to-role mapping")
 app=Application(os.environ.get("PAI_MEI_DATA","./pai-mei-data"),os.environ.get("PAI_MEI_SCHOOL")); server=ThreadingHTTPServer((os.environ.get("PAI_MEI_HOST","127.0.0.1"),int(os.environ.get("PAI_MEI_PORT","8765"))),handler_for(app,tokens))
 try: server.serve_forever()
 except KeyboardInterrupt: pass
 finally: server.server_close()
if __name__=="__main__": main()
