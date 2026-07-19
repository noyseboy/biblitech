from src.config import get_connection
from src.models import Funcionario


class FuncionarioDAO:
    def insert(self, funcionario: Funcionario):
        conn = get_connection()
        cur = conn.cursor()
        if funcionario.matricula:
            cur.execute("""
                INSERT INTO funcionario (matricula, nome, salario, cargo)
                VALUES (%s, %s, %s, %s)
            """, (funcionario.matricula, funcionario.nome,
                  funcionario.salario, funcionario.cargo))
        else:
            cur.execute("""
                INSERT INTO funcionario (nome, salario, cargo)
                VALUES (%s, %s, %s)
                RETURNING matricula
            """, (funcionario.nome, funcionario.salario, funcionario.cargo))
            funcionario.matricula = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()

    def get_by_matricula(self, matricula: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM funcionario WHERE matricula = %s", (matricula,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        if row:
            return Funcionario(*row)
        return None

    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM funcionario ORDER BY nome")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [Funcionario(*row) for row in rows]

    def update(self, funcionario: Funcionario):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE funcionario SET nome=%s, salario=%s, cargo=%s
            WHERE matricula=%s
        """, (funcionario.nome, funcionario.salario,
              funcionario.cargo, funcionario.matricula))
        conn.commit()
        cur.close()
        conn.close()

    def delete(self, matricula: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM funcionario WHERE matricula = %s", (matricula,))
        conn.commit()
        cur.close()
        conn.close()
