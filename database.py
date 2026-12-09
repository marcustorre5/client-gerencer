"""Camada de acesso ao banco (repositório de clientes)."""
from contextlib import contextmanager

import mysql.connector
from mysql.connector import Error, errorcode

from config import DB_CONFIG
from validators import Cliente


class DatabaseError(Exception):
    """Erro amigável de banco de dados."""


class EmailDuplicadoError(DatabaseError):
    pass


@contextmanager
def _cursor(dictionary: bool = False):
    """Abre conexão/cursor, faz commit ou rollback e sempre fecha."""
    conn = None
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cur = conn.cursor(dictionary=dictionary)
        try:
            yield cur
            conn.commit()
        except Error:
            conn.rollback()
            raise
        finally:
            cur.close()
    except Error as exc:
        if exc.errno == errorcode.ER_DUP_ENTRY:
            raise EmailDuplicadoError("Já existe um cliente com este e-mail.") from exc
        raise DatabaseError(f"Erro de banco de dados: {exc.msg}") from exc
    finally:
        if conn is not None and conn.is_connected():
            conn.close()


class ClienteRepository:
    def criar(self, c: Cliente) -> int:
        sql = ("INSERT INTO clientes (nome, telefone, email, endereco) "
               "VALUES (%s, %s, %s, %s)")
        with _cursor() as cur:
            cur.execute(sql, (c.nome, c.telefone, c.email, c.endereco))
            return cur.lastrowid

    def listar(self, busca: str = "") -> list[Cliente]:
        sql = "SELECT id, nome, telefone, email, endereco FROM clientes"
        params: tuple = ()
        if busca:
            sql += " WHERE nome LIKE %s OR email LIKE %s OR telefone LIKE %s"
            termo = f"%{busca}%"
            params = (termo, termo, termo)
        sql += " ORDER BY nome"
        with _cursor(dictionary=True) as cur:
            cur.execute(sql, params)
            return [Cliente(**row) for row in cur.fetchall()]

    def atualizar(self, c: Cliente) -> None:
        sql = ("UPDATE clientes SET nome=%s, telefone=%s, email=%s, endereco=%s "
               "WHERE id=%s")
        with _cursor() as cur:
            cur.execute(sql, (c.nome, c.telefone, c.email, c.endereco, c.id))

    def excluir(self, cliente_id: int) -> None:
        with _cursor() as cur:
            cur.execute("DELETE FROM clientes WHERE id=%s", (cliente_id,))
