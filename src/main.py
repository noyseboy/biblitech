import os
import sys
from pathlib import Path
from datetime import date

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.dao import (
    UsuarioDAO, TelefoneDAO, FuncionarioDAO, FornecedorDAO,
    LivroDAO, AutorDAO, CategoriaDAO, EmprestimoDAO, MultaDAO
)
from src.models import (
    Usuario, Telefone, Funcionario, Fornecedor,
    Livro, Autor, Categoria, Emprestimo, Multa
)


def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')


def so_digitos(v):
    return ''.join(c for c in v if c.isdigit())


def parse_data(v):
    from datetime import datetime as dt
    return dt.strptime(v, '%d/%m/%Y').date()


def menu_principal():
    print("=" * 50)
    print("  BiblioTech - Sistema de Gestao de Biblioteca")
    print("=" * 50)
    print("1. Usuario")
    print("2. Funcionario")
    print("3. Livro")
    print("4. Fornecedor")
    print("5. Emprestimo")
    print("6. Multa")
    print("7. Relatorios")
    print("0. Sair")
    print("-" * 50)
    return input("Escolha: ").strip()


def menu_crud(nome, busca="ID"):
    print(f"\n--- {nome} ---")
    print("1. Listar todos")
    print(f"2. Buscar por {busca}")
    print("3. Inserir")
    print("4. Atualizar")
    print("5. Excluir")
    print("6. Voltar")
    return input("Escolha: ").strip()


def listar(dao_get_all, cabecalho, campos):
    itens = dao_get_all()
    if not itens:
        print("Nenhum registro encontrado.")
        return
    print(f"\n{cabecalho}")
    print("-" * 60)
    for item in itens:
        linha = " | ".join(f"{c}={getattr(item, a)}" for c, a in campos)
        print(linha)
    print("-" * 60)


def inserir_usuario():
    print("\n--- Novo Usuario ---")
    cpf = so_digitos(input("CPF: "))
    nome = input("Nome: ")
    data_nasc = input("Data de nascimento (DD/MM/AAAA): ")
    rua = input("Rua: ")
    numero = input("Numero: ")
    bairro = input("Bairro: ")
    cep = so_digitos(input("CEP: "))
    u = Usuario(cpf, nome, parse_data(data_nasc), rua, numero, bairro, cep)
    UsuarioDAO().insert(u)
    tel = so_digitos(input("Telefone: "))
    if tel:
        TelefoneDAO().insert(Telefone(cpf, tel))
    print("Usuario inserido com sucesso!")


def atualizar_usuario():
    cpf = so_digitos(input("CPF do usuario: "))
    dao = UsuarioDAO()
    u = dao.get_by_cpf(cpf)
    if not u:
        print("Usuario nao encontrado.")
        return
    u.nome = input(f"Nome [{u.nome}]: ") or u.nome
    u.data_nascimento = parse_data(
        input(f"Data nascimento (DD/MM/AAAA) [{u.data_nascimento.strftime('%d/%m/%Y')}]: ") or u.data_nascimento.strftime('%d/%m/%Y'))
    u.rua = input(f"Rua [{u.rua}]: ") or u.rua
    u.numero = input(f"Numero [{u.numero}]: ") or u.numero
    u.bairro = input(f"Bairro [{u.bairro}]: ") or u.bairro
    u.cep = so_digitos(input(f"CEP [{u.cep}]: ")) or u.cep
    dao.update(u)
    tels = TelefoneDAO().get_by_cpf(cpf)
    tel_atual = tels[0].numero_telefone if tels else ""
    novo_tel = so_digitos(input(f"Telefone [{tel_atual}]: "))
    if novo_tel:
        if tels:
            TelefoneDAO().update(cpf, tels[0].numero_telefone, novo_tel)
        else:
            TelefoneDAO().insert(Telefone(cpf, novo_tel))
    print("Usuario atualizado!")


def excluir_usuario():
    cpf = so_digitos(input("CPF do usuario: "))
    UsuarioDAO().delete(cpf)
    print("Usuario excluido!")


def crud_usuario():
    while True:
        op = menu_crud("Usuario", "CPF")
        if op == "1":
            rows = UsuarioDAO().get_all_with_telefones()
            if not rows:
                print("Nenhum usuario encontrado.")
            else:
                print("\nUSUARIOS")
                print("-" * 80)
                agrupado = {}
                for row in rows:
                    cpf = row[0]
                    if cpf not in agrupado:
                        agrupado[cpf] = {
                            "cpf": cpf, "nome": row[1], "nasc": row[2],
                            "rua": row[3], "numero": row[4], "bairro": row[5],
                            "tels": []
                        }
                    if row[7]:
                        agrupado[cpf]["tels"].append(row[7])
                for u in agrupado.values():
                    tels_str = ", ".join(u["tels"]) if u["tels"] else "-"
                    print(f"CPF={u['cpf']} | Nome={u['nome']} | Nasc={u['nasc']}")
                    print(f"  Endereco: {u['rua']}, {u['numero']}, {u['bairro']} | Telefones: {tels_str}")
                    print("-" * 80)
        elif op == "2":
            cpf = so_digitos(input("CPF: "))
            u = UsuarioDAO().get_by_cpf(cpf)
            if u:
                print(vars(u))
            else:
                print("Nao encontrado.")
        elif op == "3":
            inserir_usuario()
        elif op == "4":
            atualizar_usuario()
        elif op == "5":
            excluir_usuario()
        elif op == "6":
            break


def inserir_funcionario():
    print("\n--- Novo Funcionario ---")
    nome = input("Nome: ")
    salario = float(input("Salario: "))
    cargo = input("Cargo: ")
    f = Funcionario(0, nome, salario, cargo)
    FuncionarioDAO().insert(f)
    print(f"Funcionario inserido! Matricula: {f.matricula}")


def crud_funcionario():
    while True:
        op = menu_crud("Funcionario", "Matricula")
        if op == "1":
            listar(FuncionarioDAO().get_all, "FUNCIONARIOS",
                   [("Matricula", "matricula"), ("Nome", "nome"),
                    ("Salario", "salario"), ("Cargo", "cargo")])
        elif op == "2":
            mat = int(input("Matricula: "))
            f = FuncionarioDAO().get_by_matricula(mat)
            if f:
                print(vars(f))
            else:
                print("Nao encontrado.")
        elif op == "3":
            inserir_funcionario()
        elif op == "4":
            mat = int(input("Matricula: "))
            dao = FuncionarioDAO()
            f = dao.get_by_matricula(mat)
            if not f:
                print("Nao encontrado.")
                continue
            f.nome = input(f"Nome [{f.nome}]: ") or f.nome
            f.salario = float(input(f"Salario [{f.salario}]: ") or str(f.salario))
            f.cargo = input(f"Cargo [{f.cargo}]: ") or f.cargo
            dao.update(f)
            print("Atualizado!")
        elif op == "5":
            mat = int(input("Matricula: "))
            FuncionarioDAO().delete(mat)
            print("Excluido!")
        elif op == "6":
            break


def inserir_livro():
    print("\n--- Novo Livro ---")
    isbn = input("ISBN: ")
    titulo = input("Titulo: ")
    editora = input("Editora: ")
    ano = int(input("Ano publicacao: "))
    qtd = int(input("Quantidade exemplares: "))
    cnpj = so_digitos(input("CNPJ fornecedor: "))
    LivroDAO().insert(Livro(isbn, titulo, editora, ano, qtd, cnpj))
    # Autores
    autores = input("Autores (separados por virgula): ").split(",")
    for a in autores:
        if a.strip():
            AutorDAO().insert(Autor(isbn, a.strip()))
    # Categorias
    cats = input("Categorias (separadas por virgula): ").split(",")
    for c in cats:
        if c.strip():
            CategoriaDAO().insert(Categoria(isbn, c.strip()))
    print("Livro inserido!")


def crud_livro():
    while True:
        op = menu_crud("Livro", "ISBN")
        if op == "1":
            livros = LivroDAO().get_all()
            if not livros:
                print("Nenhum livro.")
                continue
            for l in livros:
                autores = AutorDAO().get_by_isbn(l.isbn)
                cats = CategoriaDAO().get_by_isbn(l.isbn)
                print(f"{l.isbn} | {l.titulo} | {l.editora} | Exemplares: {l.qtd_exemplares}")
                print(f"  Autores: {', '.join(a.nome_autor for a in autores)}")
                print(f"  Categorias: {', '.join(c.nome_categoria for c in cats)}")
                print("-" * 40)
        elif op == "2":
            isbn = input("ISBN: ")
            l = LivroDAO().get_by_isbn(isbn)
            if l:
                print(vars(l))
            else:
                print("Nao encontrado.")
        elif op == "3":
            inserir_livro()
        elif op == "4":
            isbn = input("ISBN: ")
            dao = LivroDAO()
            l = dao.get_by_isbn(isbn)
            if not l:
                print("Nao encontrado.")
                continue
            l.titulo = input(f"Titulo [{l.titulo}]: ") or l.titulo
            l.editora = input(f"Editora [{l.editora}]: ") or l.editora
            l.ano_publicacao = int(input(f"Ano [{l.ano_publicacao}]: ") or str(l.ano_publicacao))
            l.qtd_exemplares = int(input(f"Exemplares [{l.qtd_exemplares}]: ") or str(l.qtd_exemplares))
            l.cnpj = so_digitos(input(f"CNPJ [{l.cnpj}]: ")) or l.cnpj
            dao.update(l)
            print("Atualizado!")
        elif op == "5":
            isbn = input("ISBN: ")
            LivroDAO().delete(isbn)
            print("Excluido!")
        elif op == "6":
            break


def crud_fornecedor():
    while True:
        op = menu_crud("Fornecedor", "CNPJ")
        if op == "1":
            listar(FornecedorDAO().get_all, "FORNECEDORES",
                   [("CNPJ", "cnpj"), ("Razao Social", "razao_social"), ("Email", "email")])
        elif op == "2":
            cnpj = so_digitos(input("CNPJ: "))
            f = FornecedorDAO().get_by_cnpj(cnpj)
            if f:
                print(vars(f))
            else:
                print("Nao encontrado.")
        elif op == "3":
            cnpj = so_digitos(input("CNPJ: "))
            rs = input("Razao Social: ")
            email = input("Email: ")
            FornecedorDAO().insert(Fornecedor(cnpj, rs, email))
            print("Inserido!")
        elif op == "4":
            cnpj = so_digitos(input("CNPJ: "))
            dao = FornecedorDAO()
            f = dao.get_by_cnpj(cnpj)
            if not f:
                print("Nao encontrado.")
                continue
            f.razao_social = input(f"Razao Social [{f.razao_social}]: ") or f.razao_social
            f.email = input(f"Email [{f.email}]: ") or f.email
            dao.update(f)
            print("Atualizado!")
        elif op == "5":
            cnpj = so_digitos(input("CNPJ: "))
            FornecedorDAO().delete(cnpj)
            print("Excluido!")
        elif op == "6":
            break


def inserir_emprestimo():
    print("\n--- Novo Emprestimo ---")
    cpf = so_digitos(input("CPF do usuario: "))
    mat = int(input("Matricula do funcionario: "))
    data_ret = input("Data retirada (DD/MM/AAAA): ")
    data_prev = input("Data devolucao prevista (DD/MM/AAAA): ")
    isbns = [i.strip() for i in input("ISBNs dos livros (separados por virgula): ").split(",") if i.strip()]

    from src.dao import LivroDAO
    livro_dao = LivroDAO()
    for isbn in isbns:
        disp = livro_dao.get_disponiveis(isbn)
        if disp <= 0:
            print(f"Livro {isbn} sem exemplares disponiveis!")
            return

    dao_emp = EmprestimoDAO()
    emp = Emprestimo(None, None, "ativo",
                     parse_data(data_prev),
                     parse_data(data_ret), cpf, mat)
    dao_emp.insert(emp)

    from src.dao import ContemDAO
    from src.models import Contem
    contem_dao = ContemDAO()
    for isbn in isbns:
        contem_dao.insert(Contem(emp.id_emprestimo, isbn, 1))
    print(f"Emprestimo #{emp.id_emprestimo} criado com {len(isbns)} livro(s)!")


def crud_emprestimo():
    while True:
        op = menu_crud("Emprestimo", "CPF")
        if op == "1":
            lista = EmprestimoDAO().get_all()
            if not lista:
                print("Nenhum emprestimo.")
                continue
            from src.dao import ContemDAO
            for e in lista:
                livros = ContemDAO().get_by_emprestimo(e.id_emprestimo)
                livros_str = ", ".join(f"{c.isbn}({c.qtd_emprestada})" for c in livros) if livros else "-"
                print(f"#{e.id_emprestimo} | Usuario: {e.cpf} | Status: {e.status}")
                print(f"  Livros: {livros_str}")
                print(f"  Retirada: {e.data_retirada} | Prevista: {e.data_devolucao_prevista} | Devolucao: {e.data_devolucao_real or '-'}")
                print("-" * 50)
        elif op == "2":
            cpf = so_digitos(input("CPF do usuario: "))
            lista = EmprestimoDAO().get_by_cpf(cpf)
            if not lista:
                print("Nenhum emprestimo encontrado para este CPF.")
            else:
                for e in lista:
                    print(f"#{e.id_emprestimo} | Status: {e.status} | Retirada: {e.data_retirada} | Devolucao: {e.data_devolucao_real or '-'}")
                    print("-" * 40)
        elif op == "3":
            inserir_emprestimo()
        elif op == "4":
            id_e = int(input("ID do emprestimo: "))
            dao = EmprestimoDAO()
            e = dao.get_by_id(id_e)
            if not e:
                print("Nao encontrado.")
                continue
            status = input(f"Status ({e.status}): ") or e.status
            data_real = input(f"Data devolucao real (DD/MM/AAAA): ")
            e.status = status
            e.data_devolucao_real = parse_data(data_real) if data_real else None
            dao.update(e)
            print("Atualizado!")
        elif op == "5":
            id_e = int(input("ID do emprestimo: "))
            EmprestimoDAO().delete(id_e)
            print("Excluido!")
        elif op == "6":
            break


def crud_multa():
    while True:
        op = menu_crud("Multa", "CPF")
        if op == "1":
            listar(MultaDAO().get_all, "MULTAS",
                   [("ID", "id_multa"), ("Valor", "valor"),
                    ("Status", "status_pagamento"), ("Emprestimo", "id_emprestimo")])
        elif op == "2":
            cpf = so_digitos(input("CPF do usuario: "))
            lista = MultaDAO().get_by_cpf(cpf)
            if not lista:
                print("Nenhuma multa encontrada para este CPF.")
            else:
                for m in lista:
                    print(vars(m))
                    print("-" * 40)
        elif op == "3":
            cpf = so_digitos(input("CPF do usuario: "))
            emp_lista = EmprestimoDAO().get_by_cpf(cpf)
            if not emp_lista:
                print("Nenhum emprestimo encontrado para este CPF.")
                continue
            print("Emprestimos do usuario:")
            for e in emp_lista:
                print(f"  #{e.id_emprestimo} | Status: {e.status} | Retirada: {e.data_retirada}")
            id_emp = int(input("ID do emprestimo da multa: "))
            valor = float(input("Valor: "))
            MultaDAO().insert(Multa(None, valor, "pendente", id_emp))
            print("Multa inserida!")
        elif op == "4":
            id_m = int(input("ID da multa: "))
            dao = MultaDAO()
            m = dao.get_by_id(id_m)
            if not m:
                print("Nao encontrado.")
                continue
            m.valor = float(input(f"Valor [{m.valor}]: ") or str(m.valor))
            m.status_pagamento = input(f"Status [{m.status_pagamento}]: ") or m.status_pagamento
            dao.update(m)
            print("Atualizado!")
        elif op == "5":
            id_m = int(input("ID da multa: "))
            MultaDAO().delete(id_m)
            print("Excluido!")
        elif op == "6":
            break


def relatorios():
    while True:
        print("\n--- RELATORIOS ---")
        print("1. Emprestimos com dados do usuario e funcionario (JOIN)")
        print("2. Livros mais emprestados (GROUP BY)")
        print("3. Total de multas por usuario (JOIN + GROUP BY)")
        print("4. Voltar")
        op = input("Escolha: ").strip()
        if op == "1":
            rows = EmprestimoDAO().relatorio_join()
            print("\n--- EMPRESTIMOS (JOIN) ---")
            print(f"{'ID':<5} {'Usuario':<20} {'Funcionario':<20} {'Retirada':<12} {'Prevista':<12} {'Status':<12}")
            print("-" * 85)
            for r in rows:
                print(f"{r[0]:<5} {str(r[1]):<20} {str(r[2]):<20} {str(r[3]):<12} {str(r[4]):<12} {str(r[5]):<12}")
        elif op == "2":
            rows = EmprestimoDAO().relatorio_group_by()
            print("\n--- LIVROS MAIS EMPRESTADOS (GROUP BY) ---")
            print(f"{'ISBN':<15} {'Titulo':<40} {'Total':<5}")
            print("-" * 65)
            for r in rows:
                print(f"{str(r[0]):<15} {str(r[1]):<40} {str(r[2]):<5}")
        elif op == "3":
            rows = MultaDAO().relatorio_multas_por_usuario()
            print("\n--- MULTAS POR USUARIO (JOIN + GROUP BY) ---")
            print(f"{'CPF':<15} {'Nome':<20} {'Qtd Multas':<10} {'Valor Total':<12}")
            print("-" * 60)
            for r in rows:
                print(f"{str(r[0]):<15} {str(r[1]):<20} {str(r[2]):<10} {str(r[3]):<12}")
        elif op == "4":
            break


def main():
    while True:
        limpar()
        op = menu_principal()
        if op == "1":
            crud_usuario()
        elif op == "2":
            crud_funcionario()
        elif op == "3":
            crud_livro()
        elif op == "4":
            crud_fornecedor()
        elif op == "5":
            crud_emprestimo()
        elif op == "6":
            crud_multa()
        elif op == "7":
            relatorios()
        elif op == "0":
            print("Saindo...")
            break
        input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()
