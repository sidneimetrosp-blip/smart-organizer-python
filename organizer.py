import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from datetime import datetime

pasta_selecionada = None
PASTA_RELATORIOS = Path("relatorios")
PASTA_RELATORIOS.mkdir(exist_ok=True)


categorias = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Planilhas": [".xlsx", ".csv"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musicas": [".mp3", ".wav"]
}


def selecionar_pasta():
    global pasta_selecionada

    pasta = filedialog.askdirectory()

    if pasta:
        pasta_selecionada = Path(pasta)
        label_pasta.config(text=str(pasta_selecionada))


def descobrir_categoria(extensao):

    for categoria, extensoes in categorias.items():

        if extensao in extensoes:
            return categoria

    return "Outros"


def gerar_relatorio(estatisticas, arquivos):

    data_execucao = datetime.now().strftime(
        "%d/%m/%Y %H:%M:%S"
    )

    nome_arquivo = (
        PASTA_RELATORIOS /
        f"relatorio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )

    with open(
        nome_arquivo,
        "w",
        encoding="utf-8"
    ) as relatorio:

        relatorio.write(
            "===== SMART ORGANIZER =====\n\n"
        )

        relatorio.write(
            f"Data da execução: {data_execucao}\n\n"
        )

        relatorio.write(
            f"Pasta analisada:\n{pasta_selecionada}\n\n"
        )

        relatorio.write(
            "===== RESUMO =====\n\n"
        )

        for categoria, total in estatisticas.items():

            relatorio.write(
                f"{categoria}: {total} arquivo(s)\n"
            )

        relatorio.write(
            "\n===== ARQUIVOS =====\n\n"
        )

        for arquivo in arquivos:

            categoria = descobrir_categoria(
                arquivo.suffix.lower()
            )

            relatorio.write(
                f"{arquivo.name} -> {categoria}\n"
            )

def gerar_nome_unico(destino):

    contador = 1

    novo_destino = destino

    while novo_destino.exists():

        novo_destino = (
            destino.parent /
            f"{destino.stem}_{contador}{destino.suffix}"
        )

        contador += 1

    return novo_destino

def simular_organizacao():

    resultado.delete(1.0, tk.END)

    if not pasta_selecionada:

        resultado.insert(
            tk.END,
            "Selecione uma pasta primeiro.\n"
        )

        return

    arquivos = [
        f
        for f in pasta_selecionada.iterdir()
        if f.is_file()
    ]

    if not arquivos:

        resultado.insert(
            tk.END,
            "Nenhum arquivo encontrado.\n"
        )

        return

    estatisticas = {}

    for arquivo in arquivos:

        categoria = descobrir_categoria(
            arquivo.suffix.lower()
        )

        estatisticas[categoria] = (
            estatisticas.get(categoria, 0) + 1
        )

    # Gera o relatório TXT

    gerar_relatorio(
        estatisticas,
        arquivos
    )

    resultado.insert(
        tk.END,
        "===== RESUMO =====\n\n"
    )

    for categoria, total in estatisticas.items():

        resultado.insert(
            tk.END,
            f"{categoria}: {total} arquivo(s)\n"
        )

    resultado.insert(
        tk.END,
        "\n========================\n\n"
    )

    for arquivo in arquivos:

        categoria = descobrir_categoria(
            arquivo.suffix.lower()
        )

        resultado.insert(
            tk.END,
            f"{arquivo.name} → {categoria}\n"
        )

    resultado.insert(
        tk.END,
        "\n\n✅ Relatório gerado com sucesso!"
    )

def organizar_arquivos():

    resultado.delete(1.0, tk.END)

    if not pasta_selecionada:

        resultado.insert(
            tk.END,
            "Selecione uma pasta primeiro.\n"
        )

        return

    confirmacao = messagebox.askyesno(
        "Confirmação",
        "Deseja realmente organizar os arquivos?"
    )

    if not confirmacao:
        return

    arquivos = [
        f
        for f in pasta_selecionada.iterdir()
        if f.is_file()
    ]

    arquivos_movidos = 0

    for arquivo in arquivos:

        categoria = descobrir_categoria(
            arquivo.suffix.lower()
        )

        pasta_destino = (
            pasta_selecionada /
            categoria
        )

        pasta_destino.mkdir(
            exist_ok=True
        )

        destino = (
            pasta_destino /
            arquivo.name
        )

        destino = gerar_nome_unico(
            destino
        )

        arquivo.rename(destino)

        arquivos_movidos += 1

    resultado.insert(
        tk.END,
        f"✅ {arquivos_movidos} arquivo(s) organizados com sucesso!"
    )

janela = tk.Tk()

janela.title("Smart Organizer")

janela.geometry("800x600")

titulo = tk.Label(
    janela,
    text="📁 Smart Organizer",
    font=("Arial", 20, "bold")
)

titulo.pack(pady=20)

botao_pasta = tk.Button(
    janela,
    text="Selecionar Pasta",
    command=selecionar_pasta
)

botao_pasta.pack(pady=10)

label_pasta = tk.Label(
    janela,
    text="Nenhuma pasta selecionada",
    wraplength=700
)

label_pasta.pack(pady=10)

botao_simular = tk.Button(
    janela,
    text="Simular Organização",
    command=simular_organizacao
)

botao_simular.pack(pady=10)

botao_organizar = tk.Button(
    janela,
    text="Organizar Arquivos",
    command=organizar_arquivos,
    bg="#4CAF50",
    fg="white"
)

botao_organizar.pack(pady=10)

resultado = tk.Text(
    janela,
    height=20,
    width=90
)

resultado.pack(pady=20)

janela.mainloop()