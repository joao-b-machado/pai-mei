import tempfile,unittest
from datetime import datetime,timezone
from core.capabilities import build_profile,maximum_level
from core.contracts import validate_envelope,ContractError
from services.application import Application
class CoreConformance(unittest.TestCase):
 def envelope(self,op="school.get_status",key="0123456789abcdef",payload=None):
  return {"contract":"pai-mei/operation","contract_version":"1.0.0","operation_id":op,"idempotency_key":key,"actor":"test","source":"test","occurred_at":datetime.now(timezone.utc).isoformat(),"payload":payload or {}}
 def test_unknown_capability_default(self): self.assertEqual(build_profile("generic","test")["capabilities"]["python_execution"]["status"],"unknown")
 def test_level_is_cumulative(self): self.assertEqual(maximum_level({"read_spec":True,"identify_course_version":True}),"P0"); self.assertEqual(maximum_level({}),"NONE")
 def test_invalid_envelope(self):
  with self.assertRaises(ContractError): validate_envelope({})
  with self.assertRaises(ContractError): validate_envelope(self.envelope(key="short"))
 def test_permission_gate(self):
  with tempfile.TemporaryDirectory() as d:
   app=Application(d); self.assertEqual(app.execute(self.envelope(),{"read"})["status"],"success"); self.assertEqual(app.execute(self.envelope(key="fedcba9876543210"),set())["status"],"rejected")
 def test_idempotent_replay_and_safe_session_id(self):
  with tempfile.TemporaryDirectory() as d:
   app=Application(d); first=app.execute(self.envelope("lesson.record",payload={"record":{"course_id":"python","session_id":"s-1","notes":"ok"}}),{"teach"}); second=app.execute(self.envelope("lesson.record",payload={"record":{"course_id":"python","session_id":"s-1","notes":"different"}}),{"teach"})
   self.assertEqual(first,second); bad=app.execute(self.envelope("lesson.record",key="abcdef0123456789",payload={"record":{"course_id":"../audit","session_id":"bad"}}),{"teach"}); self.assertEqual(bad["status"],"rejected")
 def test_continuity_import_requires_human_approval(self):
  with tempfile.TemporaryDirectory() as d:
   app=Application(d); package={"schema_id":"pai-mei/continuity","schema_version":"1.0.0","school_id":"test","exported_at":datetime.now(timezone.utc).isoformat(),"engine_version":"0.4.1","courses":[]}
   denied=app.execute(self.envelope("continuity.import",payload={"package":package}),{"admin"}); self.assertEqual(denied["status"],"rejected")
   approved=app.execute(self.envelope("continuity.import",key="fedcba9876543210",payload={"package":package,"human_approved":True}),{"admin"}); self.assertEqual(approved["status"],"success")
if __name__=="__main__": unittest.main()
