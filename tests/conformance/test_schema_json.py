import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
class InteropSchemaTests(unittest.TestCase):
 def test_all_interop_schemas_are_valid_json(self):
  for path in (ROOT/"schemas"/"interop").glob("*.schema.json"):
   with self.subTest(path=path.name): json.loads(path.read_text(encoding="utf-8"))
if __name__=="__main__": unittest.main()
