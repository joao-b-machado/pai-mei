from pathlib import Path
from datetime import datetime,timezone
import json,os,tempfile,threading
class JsonStore:
 def __init__(self,root): self.root=Path(root).resolve(); self.root.mkdir(parents=True,exist_ok=True); self.lock=threading.RLock()
 def path(self,relative):
  target=(self.root/relative).resolve()
  if self.root not in target.parents: raise ValueError("Path escapes storage root")
  return target
 def read(self,relative,default=None):
  p=self.path(relative); return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default
 def write_atomic(self,relative,value):
  p=self.path(relative); p.parent.mkdir(parents=True,exist_ok=True); fd,tmp=tempfile.mkstemp(prefix=".pai-mei-",dir=p.parent)
  try:
   with os.fdopen(fd,"w",encoding="utf-8") as f: json.dump(value,f,ensure_ascii=False,indent=2); f.write("\n"); f.flush(); os.fsync(f.fileno())
   with self.lock: os.replace(tmp,p)
  finally:
   if os.path.exists(tmp): os.unlink(tmp)
 def audit(self,event):
  p=self.path("audit/events.jsonl"); p.parent.mkdir(parents=True,exist_ok=True); item={**event,"recorded_at":datetime.now(timezone.utc).isoformat()}
  with self.lock,p.open("a",encoding="utf-8") as f: f.write(json.dumps(item,ensure_ascii=False,sort_keys=True)+"\n"); f.flush(); os.fsync(f.fileno())
