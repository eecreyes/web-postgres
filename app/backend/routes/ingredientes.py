from fastapi import APIRouter
from database import get_connection
from utils import rows_to_dicts

router = APIRouter(prefix="/ingredientes", tags=["Ingredientes"])

@router.get("/todos")
def listar():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM ingredientes")
    rows = rows_to_dicts(cur)
    cur.close()
    conn.close()
    return {"status": "ok", "data": rows}


@router.get("/consultar/{id_ingrediente}")
def obtener_ingrediente(id_ingrediente: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM ingredientes WHERE id_ingrediente=%s", (id_ingrediente,))
    row = cur.fetchone()
    cols = [c[0] for c in cur.description]
    cur.close()
    conn.close()

    if not row:
        return {"status": "no_encontrado"}

    return {"status": "ok", "data": dict(zip(cols, row))}
