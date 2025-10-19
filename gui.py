import tkinter as tk
from tkinter import ttk, messagebox
from dados import ENCANTAMENTOS, carregar_estado, salvar_estado


class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Encantamentos Minecraft")
        self.root.geometry("800x600")
        self.root.configure(bg="#1a1a1a")
        self.estado = carregar_estado()

        # Variáveis para filtros
        self.item_selecionado = tk.StringVar(value="Todos")
        self.pesquisa = tk.StringVar(value="")
        self.estado_filtro = tk.StringVar(value="Todos")  # Novo filtro: estado

        # Itens disponíveis para filtro
        self.itens_disponiveis = ["Todos", "Picareta", "Machado", "Pá", "Enxada", "Tesoura",
                                  "Pincel", "Espada", "Arco", "Besta", "Tridente",
                                  "Maça", "Capacete", "Peitoral", "Calças", "Botas", "Elytra",
                                  "Escudo", "Vara de Pescar", "Pederneira"]

        # Opções de estado para filtro
        self.opcoes_estado = ["Todos", "Tenho", "Não tenho"]

        self.create_ui()
        self.root.bind_all("<MouseWheel>", self._on_mousewheel)
        self.atualizar_lista()

    def create_ui(self):
        # Frame para filtros
        frame_filtros = tk.Frame(self.root, bg="#1a1a1a", pady=10)
        frame_filtros.pack(fill="x")

        tk.Label(frame_filtros, text="Pesquisar:", bg="#1a1a1a", fg="#FFD700").pack(side="left", padx=5)
        tk.Entry(frame_filtros, textvariable=self.pesquisa, width=20, bg="#333333", fg="#FFFFFF").pack(side="left", padx=5)

        tk.Label(frame_filtros, text="Filtrar por item:", bg="#1a1a1a", fg="#FFD700").pack(side="left", padx=5)
        tk.OptionMenu(frame_filtros, self.item_selecionado, *self.itens_disponiveis, command=lambda _: self.atualizar_lista()).pack(side="left", padx=5)

        tk.Label(frame_filtros, text="Estado:", bg="#1a1a1a", fg="#FFD700").pack(side="left", padx=5)
        tk.OptionMenu(frame_filtros, self.estado_filtro, *self.opcoes_estado, command=lambda _: self.atualizar_lista()).pack(side="left")

        # Canvas e scrollbar
        self.canvas = tk.Canvas(self.root, bg="#1a1a1a", highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#1a1a1a")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Checkbox storage
        self.check_vars = {}

        # Botão de salvar
        self.btn_salvar = tk.Button(self.root, text="💾 Salvar Estado", command=self.salvar_estado_gui,
                                    bg="#444444", fg="#FFD700", font=("Arial", 12, "bold"), padx=10, pady=5)
        self.btn_salvar.pack(pady=5)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    def atualizar_lista(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        pesquisa_lower = self.pesquisa.get().lower()
        item_filtro = self.item_selecionado.get()
        estado_filtro = self.estado_filtro.get()

        # Filtrar encantamentos
        encantamentos_filtrados = []
        for enc in ENCANTAMENTOS:
            nome = enc["nome"]
            uso = enc["uso"]
            uso_lista = uso if isinstance(uso, list) else [uso]

            # Verifica se satisfaz os filtros de pesquisa e item
            if (pesquisa_lower in nome.lower()) and (item_filtro == "Todos" or item_filtro in uso_lista):
                # Verifica filtro de estado
                tem = self.estado.get(nome, False)
                if estado_filtro == "Todos" or (estado_filtro == "Tenho" and tem) or (estado_filtro == "Não tenho" and not tem):
                    encantamentos_filtrados.append(enc)

        # Mostrar encantamentos filtrados por categoria
        categorias = sorted(set(enc.get("categoria", "Geral") for enc in encantamentos_filtrados))
        for categoria in categorias:
            frame_categoria = tk.LabelFrame(self.scrollable_frame, text=categoria, bg="#2a2a2a", fg="#FFD700",
                                            font=("Arial", 14, "bold"), padx=10, pady=10, bd=2)
            frame_categoria.pack(fill="x", padx=10, pady=10, anchor="n")

            for enc in [e for e in encantamentos_filtrados if e.get("categoria", "Geral") == categoria]:
                nome = enc["nome"]
                uso = ", ".join(enc["uso"]) if isinstance(enc["uso"], list) else enc["uso"]
                texto = f"[Aplicável em: {uso}] {nome}"

                var = self.check_vars.get(nome, tk.BooleanVar(value=self.estado.get(nome, False)))
                self.check_vars[nome] = var

                chk = tk.Checkbutton(frame_categoria, text=texto, variable=var,
                                     anchor="w", justify="left", wraplength=750,
                                     bg="#2a2a2a", fg="#FFFFFF", selectcolor="#333333",
                                     activebackground="#333333", activeforeground="#FFD700")
                chk.pack(fill="x", pady=2)

    def salvar_estado_gui(self):
        for nome, var in self.check_vars.items():
            self.estado[nome] = var.get()
        salvar_estado(self.estado)
        messagebox.showinfo("Salvo", "Estado salvo com sucesso!")


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()