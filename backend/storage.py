import json
import os
import sqlite3
from typing import Optional, Dict, Any, List
from models import SimulationResult, CounterfactualResult

DB_PATH = os.path.join(os.path.dirname(__file__), "counterlook.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS simulations (
            id TEXT PRIMARY KEY,
            created_at TEXT,
            product_id TEXT,
            occasion TEXT,
            total_score INTEGER,
            data_json TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS counterfactuals (
            simulation_id TEXT PRIMARY KEY,
            baseline_score INTEGER,
            winning_score INTEGER,
            improvement_delta INTEGER,
            data_json TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_simulation(sim: SimulationResult):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO simulations (id, created_at, product_id, occasion, total_score, data_json)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        sim.id,
        sim.created_at,
        sim.product.id,
        sim.context.occasion,
        sim.total_score,
        sim.model_dump_json()
    ))
    conn.commit()
    conn.close()

def get_simulation(sim_id: str) -> Optional[Dict[str, Any]]:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT data_json FROM simulations WHERE id = ?", (sim_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return json.loads(row[0])
    return None

def save_counterfactual(cf: CounterfactualResult):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO counterfactuals (simulation_id, baseline_score, winning_score, improvement_delta, data_json)
        VALUES (?, ?, ?, ?, ?)
    """, (
        cf.simulation_id,
        cf.baseline_score,
        cf.winning_score,
        cf.improvement_delta,
        cf.model_dump_json()
    ))
    conn.commit()
    conn.close()

init_db()
