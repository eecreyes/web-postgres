from fastapi import APIRouter
from database import get_connection
from utils import rows_to_dicts

router = APIRouter(prefix="/ventas", tags=["Ventas"])

@router.get("/consultar/{id_venta}")
def consultar(id_venta: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM ventas WHERE id_venta=%s", (id_venta,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    return {"status": "ok", "data": row}


@router.get("/todos")
def listar_ventas():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM ventas")
    rows = rows_to_dicts(cur)
    cur.close()
    conn.close()
    return {"status": "ok", "data": rows}