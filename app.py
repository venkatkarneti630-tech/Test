from fastapi import FastAPI
from pydantic import BaseModel
from composio import ComposioToolSet

app = FastAPI()   # 👈 THIS is missing in your file

toolset = ComposioToolSet()

class Req(BaseModel):
    summary: str
    start: str
    end: str

@app.post("/create-event")
def create_event(req: Req):
    result = toolset.execute_action(
        action="GOOGLECALENDAR_CREATE_EVENT",
        params={
            "summary": req.summary,
            "start_datetime": req.start,
            "end_datetime": req.end
        }
    )
    return result