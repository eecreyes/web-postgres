from fastapi import APIRouter
from database import get_connection
from utils import rows_to_dicts

router = APIRouter(prefix="/pasteles", tags=["Pasteles"])

@router.get("/todos")
def listar():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM pasteles")
    rows = rows_to_dicts(cur)
    cur.close()
    conn.close()
    return {"status": "ok", "data": rows}

@router.get("/consultar/{id_pastel}")
def obtener_pastel(id_pastel: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM pasteles WHERE id_pastel=%s", (id_pastel,))
    row = cur.fetchone()
    cols = [c[0] for c in cur.description]
    cur.close()
    conn.close()

    if not row:
        return {"status": "no_encontrado"}

    return {"status": "ok", "data": dict(zip(cols, row))}
