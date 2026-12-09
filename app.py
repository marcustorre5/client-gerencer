"""Interface gráfica (Tkinter) do sistema de clientes."""
import tkinter as tk
from tkinter import messagebox, ttk

from database import ClienteRepository, DatabaseError
from validators import ValidationError, validar_cliente


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cadastro de Clientes")
        self.geometry("900x560")
        self.minsize(780, 480)

        self.repo = ClienteRepository()
        self.cliente_id: int | None = None  # None = novo cadastro

        self.var_nome = tk.StringVar()
        self.var_telefone = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_endereco = tk.StringVar()
        self.var_busca = tk.StringVar()

        self._montar_formulario()
        self._montar_tabela()
        self.var_busca.trace_add("write", lambda *_: self.carregar())
        self.carregar()

    # ---------- Layout ----------
    def _montar_formulario(self):
        frame = ttk.LabelFrame(self, text="Dados do cliente", padding=12)
        frame.pack(fill="x", padx=12, pady=(12, 6))
        frame.columnconfigure(1, weight=1)
        frame.columnconfigure(3, weight=1)

        campos = [
            ("Nome", self.var_nome, 0, 0),
            ("Telefone", self.var_telefone, 0, 2),
            ("E-mail", self.var_email, 1, 0),
            ("Endereço", self.var_endereco, 1, 2),
        ]
        for rotulo, var, linha, col in campos:
            ttk.Label(frame, text=rotulo).grid(row=linha, column=col, sticky="w", padx=(0, 6), pady=4)
            ttk.Entry(frame, textvariable=var).grid(row=linha, column=col + 1, sticky="ew", padx=(0, 14), pady=4)

        botoes = ttk.Frame(frame)
        botoes.grid(row=2, column=0, columnspan=4, sticky="e", pady=(8, 0))
        self.btn_salvar = ttk.Button(botoes, text="Salvar", command=self.salvar)
        self.btn_salvar.pack(side="left", padx=4)
        ttk.Button(botoes, text="Novo / Limpar", command=self.limpar).pack(side="left", padx=4)
        ttk.Button(botoes, text="Excluir", command=self.excluir).pack(side="left", padx=4)

    def _montar_tabela(self):
        topo = ttk.Frame(self)
        topo.pack(fill="x", padx=12, pady=(6, 0))
        ttk.Label(topo, text="Buscar:").pack(side="left")
        ttk.Entry(topo, textvariable=self.var_busca).pack(side="left", fill="x", expand=True, padx=6)

        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, padx=12, pady=8)

        colunas = ("nome", "telefone", "email", "endereco")
        titulos = {"nome": "Nome", "telefone": "Telefone", "email": "E-mail", "endereco": "Endereço"}
        larguras = {"nome": 200, "telefone": 120, "email": 220, "endereco": 280}

        self.tree = ttk.Treeview(frame, columns=colunas, show="headings", selectmode="browse")
        for c in colunas:
            self.tree.heading(c, text=titulos[c])
            self.tree.column(c, width=larguras[c], anchor="w")
        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self.selecionar)

        self.status = ttk.Label(self, anchor="w")
        self.status.pack(fill="x", padx=12, pady=(0, 8))

    # ---------- Ações ----------
    def carregar(self):
        try:
            clientes = self.repo.listar(self.var_busca.get().strip())
        except DatabaseError as exc:
            messagebox.showerror("Erro", str(exc))
            return
        self.tree.delete(*self.tree.get_children())
        for c in clientes:
            self.tree.insert("", "end", iid=str(c.id),
                             values=(c.nome, c.telefone, c.email, c.endereco))
        self.status.config(text=f"{len(clientes)} cliente(s) encontrado(s)")

    def selecionar(self, _event=None):
        sel = self.tree.selection()
        if not sel:
            return
        nome, telefone, email, endereco = self.tree.item(sel[0], "values")
        self.cliente_id = int(sel[0])
        self.var_nome.set(nome)
        self.var_telefone.set(telefone)
        self.var_email.set(email)
        self.var_endereco.set(endereco)
        self.btn_salvar.config(text="Atualizar")

    def limpar(self):
        self.cliente_id = None
        for v in (self.var_nome, self.var_telefone, self.var_email, self.var_endereco):
            v.set("")
        self.tree.selection_remove(self.tree.selection())
        self.btn_salvar.config(text="Salvar")

    def salvar(self):
        try:
            cliente = validar_cliente(self.var_nome.get(), self.var_telefone.get(),
                                      self.var_email.get(), self.var_endereco.get(),
                                      id=self.cliente_id)
            if self.cliente_id is None:
                self.repo.criar(cliente)
                msg = "Cliente cadastrado com sucesso."
            else:
                self.repo.atualizar(cliente)
                msg = "Cliente atualizado com sucesso."
        except ValidationError as exc:
            messagebox.showwarning("Dados inválidos", "\n".join(exc.errors))
            return
        except DatabaseError as exc:
            messagebox.showerror("Erro", str(exc))
            return
        messagebox.showinfo("Sucesso", msg)
        self.limpar()
        self.carregar()

    def excluir(self):
        if self.cliente_id is None:
            messagebox.showinfo("Excluir", "Selecione um cliente na tabela.")
            return
        if not messagebox.askyesno("Confirmar", f"Excluir o cliente \"{self.var_nome.get()}\"?"):
            return
        try:
            self.repo.excluir(self.cliente_id)
        except DatabaseError as exc:
            messagebox.showerror("Erro", str(exc))
            return
        self.limpar()
        self.carregar()


if __name__ == "__main__":
    App().mainloop()
