# Importa o módulo 'os', que permite trabalhar com caminhos
# e recursos do sistema operacional
import os
# Abre (ou cria) o arquivo "dados1.txt" no modo de escrita ('w')
# Se o arquivo já existir, ele será sobrescrito
arquivo1 = open("dados1.txt", 'w', encoding='UTF-8')
# Mostra o caminho absoluto (abspath, completo) do arquivo criado
# Exemplo: C:\Users\...\dados1.txt
print(os.path.abspath(arquivo1.name))
# Escreve o texto "Olá mundo!!!" dentro do arquivo
arquivo1.write("Olá mundo!!! Bem vindo ao Curso de RAD Python.")
# Mostra o caminho relativo do arquivo (em relação à pasta atual do projeto)
print(os.path.relpath(arquivo1.name))
# Mostra informações do objeto arquivo (modo, nome, status aberto/fechado, etc.)
print(arquivo1)
# Fechar arquivo1
arquivo1.close()