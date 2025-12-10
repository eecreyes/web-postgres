from fastapi import APIRouter
from database import get_connection
from utils import rows_to_dicts

router = APIRouter(prefix="/recetas", tags=["Recetas"])

@router.get("/todos")
def listar():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM recetas")
    rows = rows_to_dicts(cur)
    cur.close()
    conn.close()
    return {"status": "ok", "data": rows}

@router.get("/consultar/{id_receta}")
def listar(id_receta: int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            r.id_receta,
            p.nombre        AS pastel,
            r.nombre        AS nombre_receta,
            i.nombre        AS ingrediente,
            ri.cantidad,
            i.unidad_medida,
            r.instrucciones
        FROM recetas r
        JOIN pasteles p
            ON p.id_pastel = r.id_pastel
        JOIN receta_ingredientes ri
            ON ri.id_receta = r.id_receta
        JOIN ingredientes i
            ON i.id_ingrediente = ri.id_ingrediente
        WHERE r.id_receta = %s
        ORDER BY i.nombre
    """, (id_receta,))

    rows = rows_to_dicts(cur)

    cur.close()
    conn.close()

    return {"status": "ok", "data": rows}


