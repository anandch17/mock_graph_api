from fastapi import FastAPI
import json

app = FastAPI()

with open("mock_graph.json", "r") as f:
    db = json.load(f)

@app.get("/v1.0/users")
def get_users():
    return db["users"]

@app.get("/v1.0/groups")
def get_groups():
    return db["groups"]

@app.get("/v1.0/places/microsoft.graph.room")
def get_rooms():
    return db["places"]["rooms"]

@app.get("/v1.0/events")
def get_events():
    return db["events"]

@app.get("/v1.0/mailboxSettings")
def get_mailbox_settings():
    return db["mailboxSettings"]

@app.get("/v1.0/me/calendar/getSchedule")
def get_schedule():
    return db["schedules"]

@app.post("/v1.0/me/calendar/getSchedule")
def get_schedule():
    return db["schedules"]