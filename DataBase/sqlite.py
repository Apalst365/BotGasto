import sqlite3 as sql
from pathlib import Path
from datetime import date

db=Path(__file__).parent / 'database.db'

def Conexdb(file):
    connect=sql.connect(file)
    command=connect.cursor()
    command.execute("PRAGMA foreign_keys = ON;")
    return command,connect

def CreateTables(file):
    command,connect=Conexdb(file)
    try:
        command.executescript("""
            CREATE TABLE IF NOT EXISTS entidad(
                id_entidad INTEGER PRIMARY KEY AUTOINCREMENT,
                entidad TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS gasto(
                id_gasto INTEGER PRIMARY KEY AUTOINCREMENT,
                id_entidad INTEGER NOT NULL,
                importe INTEGER NOT NULL CHECK (importe >= 0),
                fecha TEXT NOT NULL,
                FOREIGN KEY (id_entidad) REFERENCES entidad(id_entidad)
                    ON UPDATE CASCADE ON DELETE RESTRICT
            );

            CREATE TABLE IF NOT EXISTS tipo(
                id_tipo INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS tiene(
                id_tipo INTEGER NOT NULL,
                id_gasto INTEGER NOT NULL,
                PRIMARY KEY (id_tipo, id_gasto),
                FOREIGN KEY (id_tipo) REFERENCES tipo(id_tipo)
                    ON UPDATE CASCADE ON DELETE RESTRICT,
                FOREIGN KEY (id_gasto) REFERENCES gasto(id_gasto)
                    ON UPDATE CASCADE ON DELETE RESTRICT
            );
        """)
        connect.commit()
    finally:
        connect.close()

def AgregarEntidad(command, nombre):
    nombre = nombre.strip()
    command.execute(
        "SELECT id_entidad FROM entidad WHERE entidad = ? COLLATE NOCASE",
        (nombre,)
    )
    fila = command.fetchone()
    if fila:
        return fila[0]          # ya existía: devuelvo su id
    command.execute("INSERT INTO entidad (entidad) VALUES (?)", (nombre,))
    return command.lastrowid    # nueva: devuelvo el id generado

def AgregarTipo(command, nombre):
    nombre = nombre.strip()
    command.execute(
        "SELECT id_tipo FROM tipo WHERE tipo = ? COLLATE NOCASE",
        (nombre,)
    )
    fila = command.fetchone()
    if fila:
        return fila[0]
    command.execute("INSERT INTO tipo (tipo) VALUES (?)", (nombre,))
    return command.lastrowid

def AgregarGasto(command, id_entidad, importe, fecha):
    # importe llega en euros (ej. "12,50") y se guarda en céntimos como entero
    centimos = round(float(str(importe).replace(",", ".")) * 100)
    command.execute(
        "INSERT INTO gasto (id_entidad, importe, fecha) VALUES (?, ?, ?)",
        (id_entidad, centimos, fecha)
    )
    return command.lastrowid

def VincularTipo(command, id_tipo, id_gasto):
    command.execute(
        "INSERT OR IGNORE INTO tiene (id_tipo, id_gasto) VALUES (?, ?)",
        (id_tipo, id_gasto)
    )

def RegistrarGasto(importe, tipos, entidad, fecha=None):
    if fecha is None:
        fecha = date.today().isoformat()   # formato AAAA-MM-DD

    command, connect = Conexdb(db)
    try:
        id_entidad = AgregarEntidad(command, entidad)
        id_gasto = AgregarGasto(command, id_entidad, importe, fecha)
        for tipo in tipos:
            id_tipo = AgregarTipo(command, tipo)
            VincularTipo(command, id_tipo, id_gasto)
        connect.commit()
        return id_gasto
    except Exception:
        connect.rollback()
        raise
    finally:
        connect.close()

def CrearEntidad(nombre):
    command, connect = Conexdb(db)
    try:
        id_entidad = AgregarEntidad(command, nombre)
        connect.commit()
        return id_entidad
    finally:
        connect.close()

def CrearTipo(nombre):
    command, connect = Conexdb(db)
    try:
        id_tipo = AgregarTipo(command, nombre)
        connect.commit()
        return id_tipo
    finally:
        connect.close()

def Consultar(sentencia, parametros=()):
    """Ejecuta un SELECT y devuelve todas las filas como lista de tuplas."""
    command, connect = Conexdb(db)
    try:
        command.execute(sentencia, parametros)
        return command.fetchall()
    finally:
        connect.close()

def BuscarEntidad(nombre, exacto=False):
    nombre = nombre.strip()
    if exacto:
        return Consultar(
            "SELECT id_entidad, entidad FROM entidad WHERE entidad = ? COLLATE NOCASE",
            (nombre,)
        )
    return Consultar(
        "SELECT id_entidad, entidad FROM entidad WHERE entidad LIKE ?",
        (f"%{nombre}%",)
    )

def BuscarTipo(nombre, exacto=False):
    nombre = nombre.strip()
    if exacto:
        return Consultar(
            "SELECT id_tipo, tipo FROM tipo WHERE tipo = ? COLLATE NOCASE",
            (nombre,)
        )
    return Consultar(
        "SELECT id_tipo, tipo FROM tipo WHERE tipo LIKE ?",
        (f"%{nombre}%",)
    )

def GastosPorEntidad(nombre):
    return Consultar("""
        SELECT g.id_gasto, e.entidad, g.importe / 100.0, g.fecha,
               GROUP_CONCAT(t.tipo, ', ')
        FROM gasto g
        JOIN entidad e ON e.id_entidad = g.id_entidad
        LEFT JOIN tiene ti ON ti.id_gasto = g.id_gasto
        LEFT JOIN tipo t ON t.id_tipo = ti.id_tipo
        WHERE e.entidad LIKE ?
        GROUP BY g.id_gasto
        ORDER BY g.fecha DESC
    """, (f"%{nombre.strip()}%",))

def GastosPorTipo(nombre):
    return Consultar("""
        SELECT g.id_gasto, e.entidad, g.importe / 100.0, g.fecha,
               GROUP_CONCAT(t.tipo, ', ')
        FROM gasto g
        JOIN entidad e ON e.id_entidad = g.id_entidad
        LEFT JOIN tiene ti ON ti.id_gasto = g.id_gasto
        LEFT JOIN tipo t ON t.id_tipo = ti.id_tipo
        WHERE g.id_gasto IN (
            SELECT ti2.id_gasto
            FROM tiene ti2
            JOIN tipo t2 ON t2.id_tipo = ti2.id_tipo
            WHERE t2.tipo LIKE ?
        )
        GROUP BY g.id_gasto
        ORDER BY g.fecha DESC
    """, (f"%{nombre.strip()}%",))

def Resumen():
    return Consultar("""
        SELECT G.IMPORTE,G.FECHA,T.TIPO,E.ENTIDAD,G.ID_GASTO FROM GASTO G
        JOIN ENTIDAD E
            ON E.id_entidad=G.id_entidad
            JOIN TIENE TI
        ON TI.id_gasto=G.id_gasto
        JOIN TIPO T
        ON T.id_tipo=TI.id_tipo
        ORDER BY G.FECHA DESC
    """)

def EliminarGasto(id_gasto):
    command, connect = Conexdb(db)
    try:
        # Primero la relación con los tipos (on delete restrict en tiene)
        command.execute("DELETE FROM tiene WHERE id_gasto = ?", (id_gasto,))
        command.execute("DELETE FROM gasto WHERE id_gasto = ?", (id_gasto,))
        eliminado = command.rowcount > 0   # False si ese id no existía
        connect.commit()
        return eliminado
    except Exception:
        connect.rollback()
        raise
    finally:
        connect.close()

CreateTables(db)