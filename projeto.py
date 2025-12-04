import PyPDF2
import os

merger = PyPDF2.PdfMerger()

# Caminho da pasta onde estão os PDFs
pasta = "arquivos"

# Lista os arquivos dentro da pasta 'arquivos'
lista_arquivos = os.listdir(pasta)
lista_arquivos.sort()

print("Arquivos encontrados:")
for arquivo in lista_arquivos:
    if arquivo.endswith(".pdf"):
        print(arquivo)
        # Junta o caminho da pasta + nome do arquivo
        merger.append(os.path.join(pasta, arquivo))

# Gera o PDF final
merger.write("PDF Final.pdf")
merger.close()

print("\nPDF mesclado com sucesso!")

