import os
from services.application import Application
def main():
 try: from mcp.server.fastmcp import FastMCP
 except ImportError as exc: raise SystemExit("Install optional dependency: pip install '.[mcp]'") from exc
 app=Application(os.environ.get("PAI_MEI_DATA","./pai-mei-data"),os.environ.get("PAI_MEI_SCHOOL")); server=FastMCP("PAI-MEI")
 def invoke(operation,payload=None):
  from datetime import datetime,timezone
  import uuid
  env={"contract":"pai-mei/operation","contract_version":"1.0.0","operation_id":operation,"idempotency_key":str(uuid.uuid4()),"actor":os.environ.get("PAI_MEI_MCP_ACTOR","mcp-client"),"source":"mcp","occurred_at":datetime.now(timezone.utc).isoformat(),"payload":payload or {}}
  return app.execute(env,set(os.environ.get("PAI_MEI_MCP_ROLES","read").split(",")))
 @server.tool()
 def school_get_status()->dict:
  \"\"\"Read PAI-MEI service status.\"\"\"
  return invoke("school.get_status")
 @server.tool()
 def school_validate()->dict:
  \"\"\"Validate configured school structure.\"\"\"
  return invoke("school.validate")
 @server.tool()
 def course_get(course_id:str)->dict:
  \"\"\"Read a course manifest by stable ID.\"\"\"
  return invoke("course.get",{"course_id":course_id})
 @server.tool()
 def review_get_due()->dict:
  \"\"\"Read due reviews.\"\"\"
  return invoke("review.get_due")
 server.run()
if __name__=="__main__": main()
