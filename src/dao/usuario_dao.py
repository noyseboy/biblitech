from src.config import get_connection
from src.models import Usuario


class UsuarioDAO:
    def insert(self, usuario: Usuario):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO usuario (cpf, nome, data_nascimento, rua, numero, bairro, cep)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (usuario.cpf, usuario.nome, usuario.data_nascimento,
              usuario.rua, usuario.numero, usuario.bairro, usuario.cep))
        conn.commit()
        cur.close()
        conn.close()

    def get_by_cpf(self, cpf: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM usuario WHERE cpf = %s", (cpf,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        if row:
            return Usuario(*row)
        return None

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM usuario ORDER BY nome")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Usuario(*row) for row in rows]

    def update(self, usuario: Usuario):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE usuario SET nome=%s, data_nascimento=%s, rua=%s,
                numero=%s, bairro=%s, cep=%s
            WHERE cpf=%s
        """, (usuario.nome, usuario.data_nascimento, usuario.rua,
              usuario.numero, usuario.bairro, usuario.cep, usuario.cpf))
        conn.commit()
        cur.close()
        conn.close()

    def delete(self, cpf: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM usuario WHERE cpf = %s", (cpf,))
        conn.commit()
        cur.close()
        conn.close()
