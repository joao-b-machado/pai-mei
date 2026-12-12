import tempfile,unittest
from datetime import datetime,timezone
from core.capabilities import build_profile,maximum_level
from core.contracts import validate_envelope,ContractError
from services.application import Application
class CoreConformance(unittest.TestCase):
 def test_unknown_capability_default(self): self.assertEqual(build_profile("generic","test")["capabilities"]["python_execution"]["status"],"unknown")
 def test_level_is_cumulative(self): self.assertEqual(maximum_level({"read_spec":True,"identify_course_version":True}),"P0"); self.assertEqual(maximum_level({}),"NONE")
 def test_invalid_envelope(self):
  with self.assertRaises(ContractError): validate_envelope({})
 def test_permission_gate(self):
  with tempfile.TemporaryDirectory() as d:
   app=Application(d); env={"contract":"pai-mei/operation","contract_version":"1.0.0","operation_id":"school.get_status","idempotency_key":"0123456789abcdef","actor":"test","source":"test","occurred_at":datetime.now(timezone.utc).isoformat(),"payload":{}}
   self.assertEqual(app.execute(env,{"read"})["status"],"success"); env["idempotency_key"]="fedcba9876543210"; self.assertEqual(app.execute(env,set())["status"],"rejected")
if __name__=="__main__": unittest.main()
