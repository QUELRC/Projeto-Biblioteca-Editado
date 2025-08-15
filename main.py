import tkinter as tk
from tkinter import messagebox
from livro import livro
from leitor import usuario
from biblioteca import Biblioteca

biblioteca = Biblioteca()

def cadastrar_livro():
    titulo = entrada_titulo.get()
    autor = entrada_autor.get()
    ano = entrada_ano.get()
    qtd = entrada_qtd.get()

    if titulo and autor and ano.isdigit() and qtd.isdigit():
        biblioteca.cadastrar_livro(livro(titulo, autor, int(ano), int(qtd)))
        messagebox.showinfo("Sucesso", f"Livro '{titulo}' cadastrado!")
        resumo()
    else:
        messagebox.showwarning("Atenção", "Preencha os campos corretamente.")

def cadastrar_usuario():
    nome = entrada_nome.get()
    email = entrada_email.get()
    id_usuario = entrada_id.get()

    if not "@" in email:
        messagebox.showwarning("Atenção", "O e-mail deve conter um domínio válido.")
        return

    if nome and email and id_usuario.isdigit():
        biblioteca.cadastrar_usuario(usuario(nome, email, int(id_usuario)))
        messagebox.showinfo("Sucesso", f"Usuário '{nome}' cadastrado!")
    else:
        messagebox.showwarning("Atenção", "Preencha os campos corretamente.")

def listar_livros():
    livros = biblioteca.listar_livros()
    messagebox.showinfo("Lista de Livros", "\n".join(livros) if livros else "Nenhum livro cadastrado.")

def listar_usuarios():
    usuarios = biblioteca.listar_usuarios()
    messagebox.showinfo("Lista de Usuários", "\n".join(usuarios) if usuarios else "Nenhum usuário cadastrado.")

def resumo():
    total_disponivel = sum(l.quantidade for l in biblioteca.livros)
    total_emprestado = sum(len(u.livros_emprestados) for u in biblioteca.usuarios)
    label_resumo.config(
        text=f"📈 Livros Disponíveis: {total_disponivel} || Livros Emprestados: {total_emprestado}"
    )

def emprestar_livro():
    titulo = entrada_titulo.get()
    id_usuario = entrada_id.get()

    if not titulo or not id_usuario.isdigit():
        messagebox.showwarning("Atenção", "Informe o título do livro e um ID de usuário válido.")
        return

    sucesso = biblioteca.emprestar_livro(titulo, int(id_usuario))
    if sucesso:
        messagebox.showinfo("Sucesso", f"Livro '{titulo}' emprestado com sucesso!")
    else:
        messagebox.showerror("Erro", f"Não foi possível emprestar o livro '{titulo}'. Verifique disponibilidade.")
    resumo()

def devolver_livro():
    titulo = entrada_titulo.get()
    id_usuario = entrada_id.get()

    if not titulo or not id_usuario.isdigit():
        messagebox.showwarning("Atenção", "Informe o título do livro e um ID de usuário válido.")
        return

    sucesso = biblioteca.devolver_livro(titulo, int(id_usuario))
    if sucesso:
        messagebox.showinfo("Sucesso", f"Livro '{titulo}' devolvido com sucesso!")
    else:
        messagebox.showerror("Erro", f"Não foi possível devolver o livro '{titulo}'.")
    resumo()

def ver_livros_emprestados():
    id_usuario = entrada_id.get()

    if not id_usuario.isdigit():
        messagebox.showwarning("Atenção", "Informe um ID de usuário válido.")
        return

    usuario_encontrado = next((u for u in biblioteca.usuarios if u.id_usuario == int(id_usuario)), None)
    if not usuario_encontrado:
        messagebox.showerror("Erro", "Usuário não encontrado.")
        return

    if usuario_encontrado.livros_emprestados:
        messagebox.showinfo("Livros Emprestados", "\n".join(usuario_encontrado.livros_emprestados))
    else:
        messagebox.showinfo("Livros Emprestados", "Este usuário não possui livros emprestados.")

# ----------------- Interface Tkinter -----------------
root = tk.Tk()
root.title("Biblioteca APP")

# Campos de cadastro de livros
tk.Label(root, text='Título').grid(row=0, column=0)
entrada_titulo = tk.Entry(root)
entrada_titulo.grid(row=0, column=1)

tk.Label(root, text='Autor').grid(row=1, column=0)
entrada_autor = tk.Entry(root)
entrada_autor.grid(row=1, column=1)

tk.Label(root, text='Ano').grid(row=2, column=0)
entrada_ano = tk.Entry(root)
entrada_ano.grid(row=2, column=1)

tk.Label(root, text='Quantidade').grid(row=3, column=0)
entrada_qtd = tk.Entry(root)
entrada_qtd.grid(row=3, column=1)

tk.Button(root, text="Cadastrar Livro", command=cadastrar_livro).grid(row=4, column=1)

# Campos de cadastro de usuários
tk.Label(root, text='Nome').grid(row=5, column=0)
entrada_nome = tk.Entry(root)
entrada_nome.grid(row=5, column=1)

tk.Label(root, text='E-mail').grid(row=6, column=0)
entrada_email = tk.Entry(root)
entrada_email.grid(row=6, column=1)

tk.Label(root, text='ID Usuário').grid(row=7, column=0)
entrada_id = tk.Entry(root)
entrada_id.grid(row=7, column=1)

tk.Button(root, text="Cadastrar Usuário", command=cadastrar_usuario).grid(row=8, column=1)

# Funções de listagem
tk.Button(root, text="Listar Livros", command=listar_livros).grid(row=9, column=1)
tk.Button(root, text="Listar Usuários", command=listar_usuarios).grid(row=10, column=1)

# Funções de empréstimo e devolução
tk.Button(root, text="📚 Emprestar Livro", command=emprestar_livro).grid(row=11, column=0)
tk.Button(root, text="📤 Devolver Livro", command=devolver_livro).grid(row=11, column=1)

# Novo botão: ver livros emprestados
tk.Button(root, text="🔍 Ver Livros Emprestados", command=ver_livros_emprestados).grid(row=12, column=0, columnspan=2)

# Resumo
label_resumo = tk.Label(root, bd=1, anchor="w")
label_resumo.grid(row=13, column=0, columnspan=2, sticky="we")

resumo()
root.mainloop()
