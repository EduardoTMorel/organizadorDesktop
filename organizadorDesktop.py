import os
import shutil
from pathlib import Path

# Caminho da área de trabalho
desktop = Path.home() / "Desktop"

# Pasta principal onde os arquivos serão organizados
pasta_destino = desktop / "Organizados"
pasta_destino.mkdir(exist_ok=True)

# Extensões e pastas de destino
categorias = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Vídeos": [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "Documentos": [".pdf", ".xlsx"],
    "Edições": [".psd", "prproj"],
}

# Cria subpastas
for categoria in categorias:
    (pasta_destino / categoria).mkdir(exist_ok=True)

# Percorre arquivos da área de trabalho
for arquivo in desktop.iterdir():
    if arquivo.is_file():
        extensao = arquivo.suffix.lower()
        for categoria, extensoes in categorias.items():
            if extensao in extensoes:
                destino = pasta_destino / categoria / arquivo.name
                shutil.move(str(arquivo), destino)
                print(f"Movido: {arquivo.name} → {categoria}")
                break