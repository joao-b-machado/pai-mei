from datetime import datetime,timezone
CAPABILITIES=("persistent_instructions","document_read","full_document_read","python_execution","terminal","github_read","github_write","web_browsing","persistent_memory","scheduling","mcp","http_api","durable_storage","human_approval")
STATUSES={"available","unavailable","conditional","unknown"}
def build_profile(platform,adapter,evidence=None,adapter_version="0.1.0"):
 evidence=evidence or {}; now=datetime.now(timezone.utc).isoformat(); caps={}
 for name in CAPABILITIES:
  item=evidence.get(name,{}); status=item.get("status","unknown")
  if status not in STATUSES: raise ValueError("Invalid capability status: "+name)
  caps[name]={"status":status,"evidence":item.get("evidence","Not verified"),"checked_at":item.get("checked_at",now),"scope":item.get("scope","current session"),"limitations":item.get("limitations",[])}
 return {"schema_id":"pai-mei/capability-profile","schema_version":"1.0.0","platform":platform,"adapter":adapter,"adapter_version":adapter_version,"checked_at":now,"capabilities":caps}
def maximum_level(checks):
 levels=[("P0",("read_spec","identify_course_version")),("P1",("teach_with_gates","protect_answer_key","follow_progression")),("P2",("read_state","write_validated_progress","restore_continuity")),("P3",("preregister_assessment","grade_by_rubric","audit_assessment")),("P4",("admin_operations","backup_restore","concurrency_safety","security_suite"))]; level="NONE"
 for candidate,required in levels:
  if all(checks.get(x) is True for x in required): level=candidate
  else: break
 return level
