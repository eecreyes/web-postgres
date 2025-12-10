from fastapi import APIRouter
from database import get_connection
from utils import rows_to_dicts

router = APIRouter(prefix="/clientes", tags=["Clientes"])

# --------------------------------------------------------------------------- #
# CREAR CLIENTE
# --------------------------------------------------------------------------- #
@router.post("/crear")
def crear_cliente(data: dict):
    conn = get_connection()
    cur = conn.cursor()

    sql = """
        INSERT INTO clientes
        (nombre, paterno, materno, correo, telefono,
         calle, num_ext, num_int, colonia, cp, ciudad)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        RETURNING id_cliente;
    """

    cur.execute(sql, (
        data["nombre"],
        data["paterno"],
        data.get("materno"),
        data.get("correo"),
        data.get("telefono"),
        data.get("calle"),
        data.get("num_ext"),
        data.get("num_int"),
        data.get("colonia"),
        data.get("cp"),
        data.get("ciudad")
    ))

    new_id = cur.fetchone()[0]
    conn.commit()

    cur.close()
    conn.close()

    return {"status": "ok", "id_cliente": new_id}

# --------------------------------------------------------------------------- #
# LISTAR TODOS (ahora con rows_to_dicts)
# --------------------------------------------------------------------------- #
@router.get("/todos")
def listar_clientes():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM clientes")
    rows = rows_to_dicts(cur)
    cur.close()
    conn.close()
    return {"status": "ok", "data": rows}

# --------------------------------------------------------------------------- #
# CONSULTAR POR ID
# --------------------------------------------------------------------------- #
@router.get("/consultar/{id_cliente}")
def obtener_cliente(id_cliente: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM clientes WHERE id_cliente=%s", (id_cliente,))
    row = cur.fetchone()
    cols = [c[0] for c in cur.description]
    cur.close()
    conn.close()

    if not row:
        return {"status": "no_encontrado"}

    return {"status": "ok", "data": dict(zip(cols, row))}

# --------------------------------------------------------------------------- #
# ACTUALIZAR
# --------------------------------------------------------------------------- #
@router.put("/actualizar/{id_cliente}")
def actualizar_cliente(id_cliente: int, data: dict):
    conn = get_connection()
    cur = conn.cursor()

    sql = """
        UPDATE clientes SET
        nombre=%s, paterno=%s, materno=%s, correo=%s, telefono=%s,
        calle=%s, num_ext=%s, num_int=%s, colonia=%s, cp=%s, ciudad=%s
        WHERE id_cliente=%s;
    """

    cur.execute(sql, (
        data["nombre"],
        data["paterno"],
        data.get("materno"),
        data.get("correo"),
        data.get("telefono"),
        data.get("calle"),
        data.get("num_ext"),
        data.get("num_int"),
        data.get("colonia"),
        data.get("cp"),
        data.get("ciudad"),
        id_cliente
    ))

    conn.commit()
    cur.close()
    conn.close()

    return {"status": "ok", "message": "actualizado"}

# --------------------------------------------------------------------------- #
# ELIMINAR (nada modificado)
# --------------------------------------------------------------------------- #
@router.delete("/eliminar/{id_cliente}")
def eliminar_cliente(id_cliente: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM clientes WHERE id_cliente=%s", (id_cliente,))
    conn.commit()
    cur.close()
    conn.close()

    return {"status": "ok", "message": "eliminado"}
