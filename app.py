#  2026 Julius Cameron Hill / TitanU AI LLC. All rights reserved. Patent pending JCH-2026-001.
from fastapi import FastAPI
from agent import MultiSourceCustomer360Agent

app = FastAPI(title="TitanU - Multi-Source-Customer-360")
agent = MultiSourceCustomer360Agent()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
