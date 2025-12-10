from fastapi import APIRouter
from database import get_connection
from utils import rows_to_dicts

router = APIRouter(prefix="/proveedores", tags=["Proveedores"])

@router.post("/crear")
def crear_proveedor(data: dict):
    conn = get_connection()
    cur = conn.cursor()

    sql = """
        INSERT INTO proveedores
        (nombre, paterno, materno, correo, telefono,
         calle, num_ext, num_int, colonia, cp, ciudad)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        RETURNING id_proveedor;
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

    return {"status": "ok", "id_proveedor": new_id}


@router.get("/todos")
def listar_proveedores():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM proveedores")
    rows = rows_to_dicts(cur)
    cur.close()
    conn.close()
    return {"status": "ok", "data": rows}


@router.get("/consultar/{id_proveedor}")
def obtener_proveedor(id_proveedor: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM proveedores WHERE id_proveedor=%s", (id_proveedor,))
    row = cur.fetchone()
    cols = [c[0] for c in cur.description]
    cur.close()
    conn.close()

    if not row:
        return {"status": "no_encontrado"}

    return {"status": "ok", "data": dict(zip(cols, row))}


@router.put("/actualizar/{id_proveedor}")
def actualizar_proveedor(id_proveedor: int, data: dict):
    conn = get_connection()
    cur = conn.cursor()

    sql = """
        UPDATE proveedores SET
        nombre=%s, paterno=%s, materno=%s, correo=%s, telefono=%s,
        calle=%s, num_ext=%s, num_int=%s, colonia=%s, cp=%s, ciudad=%s
        WHERE id_proveedor=%s;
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
        id_proveedor
    ))

    conn.commit()
    cur.close()
    conn.close()

    return {"status": "ok", "message": "actualizado"}


@router.delete("/eliminar/{id_proveedor}")
def eliminar_proveedor(id_proveedor: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM proveedores WHERE id_proveedor=%s", (id_proveedor,))
    conn.commit()
    cur.close()
    conn.close()

    return {"status": "ok", "message": "eliminado"}
