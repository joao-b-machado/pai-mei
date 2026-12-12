from __future__ import annotations
class ContractError(ValueError): pass
def validate_envelope(value: dict) -> None:
 required=("contract","contract_version","operation_id","idempotency_key","actor","source","occurred_at","payload")
 missing=[k for k in required if k not in value]
 if missing: raise ContractError("Missing fields: "+", ".join(missing))
 if value["contract"]!="pai-mei/operation" or value["contract_version"]!="1.0.0": raise ContractError("Unsupported operation contract/version")
 if not isinstance(value["payload"],dict): raise ContractError("payload must be an object")
 for k in required[2:7]:
  if not isinstance(value[k],str) or not value[k].strip(): raise ContractError(k+" must be non-empty")
 if len(value["idempotency_key"])<16: raise ContractError("idempotency_key must contain at least 16 characters")
def operation_result(status,operation_id,data=None,error=None):
 if status not in {"success","rejected","conflict","failed","unsupported"}: raise ContractError("Invalid status")
 return {"status":status,"operation_id":operation_id,"data":data,"error":error}
