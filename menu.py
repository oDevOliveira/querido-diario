import tkinter as tk
from tkinter import messagebox

from banco_de_dados import (
    listar_paginas,
    ler_pagina_titulo,
    ler_pagina_id,
    escrever_pagina
)


class Aplicativo:

    def __init__(self):

        self.janela = tk.Tk()
        self.janela.title("Meu Diário")
        self.janela.geometry("600x500")

        self.telas = {}

        self.telas["Menu"] = Menu(
            self.janela,
            self
        )

        self.telas["Escrever"] = Escrever(
            self.janela,
            self
        )

        self.telas["Visualizar"] = Visualizar(
            self.janela,
            self
        )


        for tela in self.telas.values():
            tela.pack(
                fill="both",
                expand=True
            )
            tela.pack_forget()


        self.mostrar("Menu")


    def mostrar(self, nome):

        for tela in self.telas.values():
            tela.pack_forget()


        self.telas[nome].pack(
            fill="both",
            expand=True
        )


        if nome == "Menu":
            self.telas["Menu"].carregar_lista()



    def abrir_visualizacao(self, pagina):

        self.telas["Visualizar"].mostrar_pagina(pagina)

        self.mostrar("Visualizar")



    def iniciar(self):

        self.janela.mainloop()



class Menu(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent)

        self.app = app


        tk.Label(
            self,
            text="Meu Diário",
            font=("Arial", 20)
        ).pack(pady=10)


        tk.Label(
            self,
            text="Pesquisar por título:"
        ).pack()


        self.campo_titulo = tk.Entry(self)
        self.campo_titulo.pack()


        tk.Button(
            self,
            text="Buscar título",
            command=self.buscar_titulo
        ).pack(pady=5)



        tk.Label(
            self,
            text="Pesquisar por ID:"
        ).pack()


        self.campo_id = tk.Entry(self)
        self.campo_id.pack()


        tk.Button(
            self,
            text="Buscar ID",
            command=self.buscar_id
        ).pack(pady=5)



        tk.Label(
            self,
            text="Páginas existentes:"
        ).pack(pady=10)


        self.lista = tk.Listbox(
            self,
            width=60,
            height=10
        )

        self.lista.pack()



        tk.Button(
            self,
            text="Abrir selecionada",
            command=self.abrir_selecionada
        ).pack(pady=5)


        tk.Button(
            self,
            text="Escrever nova página",
            command=lambda: app.mostrar("Escrever")
        ).pack()



    def carregar_lista(self):

        self.lista.delete(
            0,
            tk.END
        )


        paginas = listar_paginas()


        for pagina in paginas:

            pagina_id = pagina[0]
            data = pagina[1]
            titulo = pagina[2]


            self.lista.insert(
                tk.END,
                f"{pagina_id} - {titulo} ({data})"
            )



    def buscar_titulo(self):

        titulo = self.campo_titulo.get()


        resultado = ler_pagina_titulo(titulo)


        if resultado:

            self.app.abrir_visualizacao(resultado)

        else:

            messagebox.showinfo(
                "Busca",
                "Página não encontrada"
            )



    def buscar_id(self):

        pagina_id = self.campo_id.get()


        resultado = ler_pagina_id(pagina_id)


        if resultado:

            self.app.abrir_visualizacao(resultado)

        else:

            messagebox.showinfo(
                "Busca",
                "Página não encontrada"
            )



    def abrir_selecionada(self):

        selecionado = self.lista.curselection()


        if not selecionado:

            return


        texto = self.lista.get(
            selecionado[0]
        )


        pagina_id = texto.split("-")[0].strip()


        resultado = ler_pagina_id(pagina_id)


        if resultado:

            self.app.abrir_visualizacao(resultado)



class Escrever(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent)

        self.app = app


        tk.Label(
            self,
            text="Nova página",
            font=("Arial", 20)
        ).pack(pady=10)



        tk.Label(
            self,
            text="Data:"
        ).pack()


        self.data = tk.Entry(self)
        self.data.pack()



        tk.Label(
            self,
            text="Humor:"
        ).pack()


        self.humor = tk.Entry(self)
        self.humor.pack()



        tk.Label(
            self,
            text="Título:"
        ).pack()


        self.titulo = tk.Entry(self)
        self.titulo.pack()



        tk.Label(
            self,
            text="Conteúdo:"
        ).pack()


        self.conteudo = tk.Text(
            self,
            width=50,
            height=10
        )

        self.conteudo.pack()



        tk.Button(
            self,
            text="Salvar",
            command=self.salvar
        ).pack(pady=5)



        tk.Button(
            self,
            text="Voltar",
            command=lambda: app.mostrar("Menu")
        ).pack()



    def salvar(self):

        escrever_pagina(
            self.data.get(),
            self.humor.get(),
            self.titulo.get(),
            self.conteudo.get(
                "1.0",
                tk.END
            )
        )


        messagebox.showinfo(
            "Sucesso",
            "Página salva!"
        )


        self.app.mostrar("Menu")



class Visualizar(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent)

        self.app = app


        self.texto = tk.Text(
            self,
            width=60,
            height=20
        )

        self.texto.pack(
            pady=20
        )


        tk.Button(
            self,
            text="Voltar",
            command=lambda: app.mostrar("Menu")
        ).pack()



    def mostrar_pagina(self, pagina):

        self.texto.delete(
            "1.0",
            tk.END
        )


        titulo = pagina[0]
        humor = pagina[1]
        conteudo = pagina[2]


        self.texto.insert(
            tk.END,
            f"Título: {titulo}\n\n"
            f"Humor: {humor}\n\n"
            f"{conteudo}"
        )



if __name__ == "__main__":

    app = Aplicativo()

    app.iniciar()