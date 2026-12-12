import hashlib,json
from pathlib import Path
from core.contracts import validate_envelope,operation_result
from services.storage import JsonStore
PERMISSIONS={"school.get_status":"read","school.validate":"read","course.get":"read","review.get_due":"read","continuity.export":"read","lesson.record":"teach","review.complete":"teach","continuity.import":"admin","course.create":"admin"}
class Application:
 def __init__(self,data_dir,school_dir=None): self.store=JsonStore(data_dir); self.school=Path(school_dir).resolve() if school_dir else None
 def execute(self,envelope,permissions):
  validate_envelope(envelope); op=envelope["operation_id"]; required=PERMISSIONS.get(op)
  if required is None: return operation_result("unsupported",op,error="Operation not implemented")
  if required not in permissions and "admin" not in permissions: return operation_result("rejected",op,error="Permission required: "+required)
  idem="idempotency/"+hashlib.sha256(envelope["idempotency_key"].encode()).hexdigest()+".json"; old=self.store.read(idem)
  if old is not None: return old
  try: response=operation_result("success",op,self.dispatch(op,envelope["payload"]))
  except (ValueError,KeyError,FileNotFoundError) as exc: response=operation_result("rejected",op,error=str(exc))
  self.store.audit({"event_id":envelope["idempotency_key"],"actor":envelope["actor"],"source":envelope["source"],"operation":op,"status":response["status"],"payload_sha256":hashlib.sha256(json.dumps(envelope["payload"],sort_keys=True).encode()).hexdigest()})
  if response["status"]=="success": self.store.write_atomic(idem,response)
  return response
 def dispatch(self,op,payload):
  if op=="school.get_status": return {"service":"pai-mei","contract_version":"1.0.0","storage":str(self.store.root)}
  if op=="school.validate":
   req=("motor/metodo.md","motor/seguranca.md","ferramentas/escola.py"); missing=[x for x in req if not self.school or not (self.school/x).is_file()]; return {"valid":not missing,"errors":["Missing "+x for x in missing]}
  if op=="course.get":
   slug=payload["course_id"]
   if not slug.replace("-","").isalnum(): raise ValueError("Invalid course_id")
   path=self.school/"cursos"/slug/"course.yaml" if self.school else None
   if not path or not path.is_file(): raise FileNotFoundError("Course manifest not found: "+slug)
   return {"course_id":slug,"manifest":path.read_text(encoding="utf-8")}
  if op=="review.get_due": return {"items":self.store.read("reviews/due.json",[])}
  if op=="continuity.export": return self.store.read("continuity/latest.json",{"schema_id":"pai-mei/continuity","schema_version":"1.0.0","status":"empty"})
  if op=="continuity.import":
   package=payload["package"]
   if package.get("schema_id")!="pai-mei/continuity" or package.get("schema_version")!="1.0.0": raise ValueError("Unsupported continuity package")
   self.store.write_atomic("continuity/latest.json",package); return {"imported":True}
  if op=="lesson.record":
   record=payload["record"]
   if not record.get("course_id") or not record.get("session_id"): raise ValueError("record requires course_id and session_id")
   rel="progress/"+record["course_id"]+"/sessions/"+record["session_id"]+".json"
   if self.store.read(rel) is not None: raise ValueError("Session already exists")
   self.store.write_atomic(rel,record); return {"persisted":True,"record":rel}
  if op=="review.complete":
   item=payload["item"]; items=self.store.read("reviews/due.json",[]); match=next((x for x in items if x.get("id")==item.get("id")),None)
   if match is None: raise FileNotFoundError("Review not found")
   items.remove(match); self.store.write_atomic("reviews/due.json",items); return {"completed":item["id"]}
  if op=="course.create": raise ValueError("Course creation requires a validated package installer; direct writes are disabled")
  raise ValueError("Unsupported operation")
