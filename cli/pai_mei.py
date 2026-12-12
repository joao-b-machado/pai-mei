import argparse,json,uuid
from datetime import datetime,timezone
from services.application import Application
def main():
 p=argparse.ArgumentParser(); p.add_argument("--data",default="./pai-mei-data"); p.add_argument("--school",default="."); sub=p.add_subparsers(dest="cmd",required=True); sub.add_parser("status"); sub.add_parser("validate"); a=p.parse_args(); app=Application(a.data,a.school); op="school.get_status" if a.cmd=="status" else "school.validate"
 env={"contract":"pai-mei/operation","contract_version":"1.0.0","operation_id":op,"idempotency_key":str(uuid.uuid4()),"actor":"cli","source":"cli","occurred_at":datetime.now(timezone.utc).isoformat(),"payload":{}}
 print(json.dumps(app.execute(env,{"read","teach","assessment","admin"}),ensure_ascii=False,indent=2))
if __name__=="__main__": main()
