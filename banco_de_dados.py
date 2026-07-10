import sqlite3

def conectar():
    conn = sqlite3.connect("dados_diario.db")
    return conn

def criar_banco():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
    """CREATE TABLE IF NOT EXISTS paginas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data STRING NOT NULL,
        titulo STRING NOT NULL,
        humor STRING NOT NULL,
        conteudo STRING NOT NULL)
    """
    )
    conn.commit()
    conn.close()

def escrever_pagina(data, humor, titulo, conteudo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
    """INSERT INTO paginas(data, humor, titulo, conteudo) VALUES (?, ?, ?, ?)
    """,(data, humor, titulo, conteudo))
    conn.commit()
    conn.close()

def listar_paginas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, data, titulo, humor
        FROM paginas
        ORDER BY id DESC
        """
    )

    resposta = cursor.fetchall()

    conn.close()

    return resposta

def ler_pagina_titulo(entrada):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
    """ SELECT titulo, humor, conteudo FROM paginas WHERE titulo = ?
    """, (entrada,))
    response = cursor.fetchone()
    conn.close()
    return response

def ler_pagina_id(entrada):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
    """ SELECT titulo, humor, conteudo FROM paginas WHERE id = ?
    """, (entrada,))
    response = cursor.fetchone()
    conn.close()
    return response