import fitz
import tkinter as tk
from tkinter import filedialog, messagebox

def processar_pdf():
    caminho_entrada = filedialog.askopenfilename(
        title="Selecione o arquivo PDF original",
        filetypes=[("Arquivos PDF", "*.pdf")]
    )
    if not caminho_entrada: return

    caminho_saida = filedialog.asksaveasfilename(
        title="Salvar PDF sem fundo como...",
        defaultextension=".pdf",
        filetypes=[("Arquivos PDF", "*.pdf")]
    )
    if not caminho_saida: return

    try:
        doc = fitz.open(caminho_entrada)
        for page in doc:
            imagens = page.get_images(full=True)
            for img in imagens:
                xref = img[0]
                page.delete_image(xref)
        doc.save(caminho_saida)
        doc.close()
        messagebox.showinfo("Sucesso!", "O fundo do PDF foi removido com sucesso!")
    except Exception as erro:
        messagebox.showerror("Erro", f"Ocorreu um problema:\n{str(erro)}")

# Nota: Quando usamos eventos de clique no Tkinter (bind), a função precisa
# estar preparada para receber o argumento 'event', mesmo que não o usemos.
def mostrar_sobre(event=None):
    texto_sobre = (
        "PDF BG Cleaner v1.0\n\n"
        "Desenvolvido por: Louise Braga\n"
        "Estudante de Análise e Desenvolvimento de Sistemas\n\n"
        "Contato para networking:\n"
        "E-mail: bragamlouise@gmail.com\n"
        "LinkedIn: linkedin.com/in/louise-braga-071772387/"
    )
    messagebox.showinfo("Sobre a Autora", texto_sobre)

# Construindo a Interface Gráfica
janela = tk.Tk()
janela.title("PDF BG Cleaner")
janela.geometry("350x160") 

texto_instrucao = tk.Label(janela, text="Clique abaixo para escolher\no PDF que deseja remover o fundo.", pady=15)
texto_instrucao.pack()

botao_selecionar = tk.Button(janela, text="Selecionar PDF", command=processar_pdf, padx=20, pady=10)
botao_selecionar.pack()

# CRIANDO O EFEITO DE HYPERLINK NO RODAPÉ
# fg="blue" pinta de azul, cursor="hand2" muda o ponteiro do mouse
link_sobre = tk.Label(janela, text="Sobre", fg="blue", cursor="hand2", font=("TkDefaultFont", 9, "underline"))

# Empacotar ele no fundo da janela (side="bottom") com um pady
link_sobre.pack(pady=10)

# O método .bind() entende o clique esquerdo do mouse e chama a função
link_sobre.bind("<Button-1>", mostrar_sobre)

janela.mainloop()