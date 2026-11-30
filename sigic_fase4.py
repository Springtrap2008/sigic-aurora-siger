# SIGIC - Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia
# Colônia Aurora Siger - Capítulo 1
# Módulos = vértices | Conexões = arestas | Peso = distância em metros
# As importações de pandas e dijkstra foram removidas: não são necessárias.


modulos = {
    "Habitação": {"consumo": 120, "prioridade": "Alta", "capacidade": "30 kWh", "comunicacao": "Média", "status": "Ativo"},
    "Suporte Médico": {"consumo": 75, "prioridade": "Crítica", "capacidade": "40 kWh", "comunicacao": "Alta", "status": "Ativo"},
    "Produção de Oxigênio": {"consumo": 130, "prioridade": "Crítica", "capacidade": "80 kg O2", "comunicacao": "Alta", "status": "Ativo"},
    "Gerador": {"consumo": 40, "prioridade": "Crítica", "capacidade": "500 kWh", "comunicacao": "Alta", "status": "Ativo"},
    "Centro de Controle": {"consumo": 90, "prioridade": "Crítica", "capacidade": "20 kWh", "comunicacao": "Muito Alta", "status": "Ativo"},
    "Agricultura": {"consumo": 110, "prioridade": "Alta", "capacidade": "60 kg", "comunicacao": "Média", "status": "Ativo"},
    "Laboratório": {"consumo": 85, "prioridade": "Média", "capacidade": "35 amostras", "comunicacao": "Média", "status": "Ativo"},
    "Comunicação": {"consumo": 60, "prioridade": "Alta", "capacidade": "15 GB", "comunicacao": "Muito Alta", "status": "Ativo"},
}


# Tupla: (origem, destino, peso)
# Peso = distância em metros entre os módulos
arestas = [
    ("Centro de Controle", "Gerador", 18),
    ("Centro de Controle", "Comunicação", 32),
    ("Centro de Controle", "Produção de Oxigênio", 20),
    ("Centro de Controle", "Suporte Médico", 31),
    ("Centro de Controle", "Agricultura", 32),
    ("Centro de Controle", "Laboratório", 32),
    ("Gerador", "Habitação", 21),
    ("Gerador", "Suporte Médico", 14),
    ("Habitação", "Suporte Médico", 15),
    ("Agricultura", "Produção de Oxigênio", 21),
    ("Agricultura", "Laboratório", 40),
    ("Produção de Oxigênio", "Laboratório", 21),
    ("Laboratório", "Comunicação", 28),
]


# --------------------------------------------------
# Função de apoio: monta a lista de vizinhos
# --------------------------------------------------
def construir_vizinhos(lista_arestas):
    vizinhos = {}
    for nome in modulos:
        vizinhos[nome] = []

    for origem, destino, peso in lista_arestas:
        # Conexão nos dois sentidos
        vizinhos[origem].append((destino, peso))
        vizinhos[destino].append((origem, peso))
    return vizinhos


# --------------------------------------------------
# 1 - Visualizar a rede
# --------------------------------------------------
def visualizar_colonia():
    print("\n========================== REDE DA COLÔNIA - AURORA SIGER ==========================")
    # Cabeçalho com as 6 colunas
    print(f"{'Módulo':<22} {'Consumo':<12} {'Prioridade':<12} {'Capacidade':<14} {'Comunicação':<13} {'Status':<10}")
    print("-" * 85)

    # Linhas - mesma ordem e mesma largura do cabeçalho
    for nome, dados in modulos.items():
        consumo_txt = f"{dados['consumo']} kWh"
        print(f"{nome:<22} {consumo_txt:<12} {dados['prioridade']:<12} {dados['capacidade']:<14} {dados['comunicacao']:<13} {dados['status']:<10}")

    # Extra que conta ponto: mostra o consumo total
    total = sum(dados['consumo'] for dados in modulos.values())
    print(f"\nConsumo total da colônia: {total} kWh/dia")


# --------------------------------------------------
# 2 - Consultar um módulo
# --------------------------------------------------
def consultar_modulo():
    nomes = list(modulos.keys())

    while True:
        print("\n-------- CONSULTAR MÓDULO --------")
        for i in range(len(nomes)):
            print(f"    {i+1}- {nomes[i]}")
        print("    0- Voltar ao menu principal")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números!\n")
            continue

        if opcao == 0:
            print("Voltando ao menu principal...")
            break

        if opcao < 1 or opcao > len(nomes):
            print("Módulo inexistente!\n")
            continue

        nome_escolhido = nomes[opcao - 1]
        dados = modulos[nome_escolhido]

        print(f"\n=== {nome_escolhido} ===")
        print(f"Consumo: {dados['consumo']} kWh/dia")
        print(f"Prioridade: {dados['prioridade']}")
        print(f"Capacidade: {dados['capacidade']}")
        print(f"Comunicação: {dados['comunicacao']}")
        print(f"Status: {dados['status']}")

        # Mostra as conexões desse módulo
        vizinhos = construir_vizinhos(arestas)
        print("Conexões:")
        for vizinho, peso in vizinhos[nome_escolhido]:
            print(f"  -> {vizinho} ({peso}m)")


# --------------------------------------------------
# 3 - Dijkstra: caminho mínimo
# --------------------------------------------------
def dijkstra(origem, destino):
    # Caso especial: origem igual ao destino
    if origem == destino:
        return [origem], 0

    vizinhos = construir_vizinhos(arestas)

    # 9999 funciona como "infinito", ainda não sabemos chegar
    distancias = {}
    for nome in modulos:
        distancias[nome] = 9999
    distancias[origem] = 0

    # Guarda por onde viemos, para montar o caminho no final
    anteriores = {}
    visitados = []

    # Repete até visitar todos
    while len(visitados) < len(modulos):
        # Escolhe o módulo não visitado com menor distância
        atual = ""
        menor = 9999
        for nome in modulos:
            if nome not in visitados and distancias[nome] < menor:
                menor = distancias[nome]
                atual = nome

        # Se não achou ninguém, para
        if atual == "":
            break
        # Se chegou no destino, pode parar
        if atual == destino:
            break

        visitados.append(atual)

        # Tenta melhorar a distância dos vizinhos passando por atual
        for vizinho, peso in vizinhos[atual]:
            nova_dist = distancias[atual] + peso
            if nova_dist < distancias[vizinho]:
                distancias[vizinho] = nova_dist
                anteriores[vizinho] = atual

    # Se continua 9999, não há caminho
    if distancias[destino] == 9999:
        return None, 9999

    # Monta o caminho de volta, do destino até a origem
    caminho = []
    atual = destino
    while atual != origem:
        caminho.append(atual)
        atual = anteriores[atual]
    caminho.append(origem)

    # Inverte a lista para ficar origem -> destino
    caminho_invertido = []
    for i in range(len(caminho)-1, -1, -1):
        caminho_invertido.append(caminho[i])

    return caminho_invertido, distancias[destino]

def caminho_minimo():
    print("\n--- CAMINHO MÍNIMO (DIJKSTRA) ---")
    print("Módulos disponíveis:")
    for nome in modulos:
        print(" - " + nome)

    origem = input("Origem: ").strip()
    destino = input("Destino: ").strip()

    if origem not in modulos or destino not in modulos:
        print("Módulo inválido. Confira o nome com acento e maiúscula.")
        return

    caminho, custo = dijkstra(origem, destino)

    if caminho is None:
        print("Não há caminho entre esses módulos.")
        return

    # Monta o texto do caminho sem usar join, para ficar mais claro
    texto_caminho = caminho[0]
    for i in range(1, len(caminho)):
        texto_caminho = texto_caminho + " -> " + caminho[i]

    print(f"\nCaminho mais eficiente: {texto_caminho}")
    print(f"Custo total: {custo}m")

    # Perda da modelagem matemática: perda = k * distancia
    k = 0.02
    perda = k * custo
    print(f"Perda estimada: {perda:.2f} kWh")


# --------------------------------------------------
# 4 - BFS e DFS: explorar a rede
# --------------------------------------------------
def bfs(origem, lista_arestas=None):
    if lista_arestas is None:
        lista_arestas = arestas

    vizinhos = construir_vizinhos(lista_arestas)
    visitados = [origem]
    fila = [origem]

    # A fila retira o primeiro elemento (busca em largura)
    while len(fila) > 0:
        atual = fila.pop(0)

        for vizinho, peso in vizinhos[atual]:
            if vizinho not in visitados:
                visitados.append(vizinho)
                fila.append(vizinho)

    return visitados


def dfs(origem, lista_arestas=None):
    if lista_arestas is None:
        lista_arestas = arestas

    vizinhos = construir_vizinhos(lista_arestas)
    visitados = []
    pilha = [origem]

    # A pilha retira o último elemento (busca em profundidade)
    while len(pilha) > 0:
        atual = pilha.pop()

        if atual not in visitados:
            visitados.append(atual)

            for vizinho, peso in vizinhos[atual]:
                if vizinho not in visitados:
                    pilha.append(vizinho)

    return visitados


def explorar():
    print("\n--- EXPLORAR REDE ---")
    for nome in modulos:
        print(" - " + nome)

    origem = input("Módulo inicial: ").strip()

    if origem not in modulos:
        print("Módulo inválido!")
        return

    print("    1- BFS (Busca em largura)")
    print("    2- DFS (Busca em profundidade)")
    print("    3- Executar ambos")
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1" or opcao == "3":
        resultado = bfs(origem)
        print("\nOrdem de visita BFS:")
        print(" -> ".join(resultado))
        print(f"Módulos alcançados: {len(resultado)}")

    if opcao == "2" or opcao == "3":
        resultado = dfs(origem)
        print("\nOrdem de visita DFS:")
        print(" -> ".join(resultado))
        print(f"Módulos alcançados: {len(resultado)}")

    if opcao not in ["1", "2", "3"]:
        print("Opção inválida!")


# --------------------------------------------------
# 5 - Simular falha de módulo
# --------------------------------------------------
def simular_falha():
    print("\n--- SIMULAR FALHA NO MÓDULO ---")
    for nome in modulos:
        print(" - " + nome)

    falha = input("Módulo com falha: ").strip()

    if falha not in modulos:
        print("Módulo inválido!")
        return

    novas_arestas = []
    print("\nConexões interrompidas:")

    # Remove as conexões da falha em uma nova lista
    # A lista original não é alterada
    for origem, destino, peso in arestas:
        if origem == falha or destino == falha:
            print(f" - {origem} <-> {destino} ({peso}m)")
        else:
            novas_arestas.append((origem, destino, peso))

    print(f"\nStatus simulado de {falha}: Em alerta")
    print(f"Prioridade: {modulos[falha]['prioridade']}")
    print(f"Conexões perdidas: {len(arestas) - len(novas_arestas)}")

    # Se o gerador falhar, a fonte da rede fica indisponível
    if falha == "Gerador":
        acessiveis = []
        print("ALERTA: fonte energética indisponível!")
    else:
        acessiveis = bfs("Gerador", novas_arestas)

    print("\nMódulos conectados à fonte:")
    for nome in acessiveis:
        print(" - " + nome)

    isolados = []
    print("\nMódulos sem acesso à fonte (além da falha):")
    for nome in modulos:
        if nome != falha and nome not in acessiveis:
            isolados.append(nome)
            print(" - " + nome)
            if modulos[nome]["prioridade"] == "Crítica":
                print("   ALERTA: Sistema crítico afetado!")

    if len(isolados) == 0:
        print("Nenhum módulo adicional isolado.")

    if modulos[falha]["prioridade"] == "Crítica":
        print("\nALERTA: Manutenção prioritária necessária.")

    print(f"Módulos afetados: {len(isolados) + 1} de {len(modulos)}")
    print("Simulação encerrada. Dados originais preservados.")


# --------------------------------------------------
# 6 - Simular consumo e eficiência
# --------------------------------------------------
def simular_consumo():
    print("\n--- SIMULAR CONSUMO / EFICIÊNCIA ---")
    consumo_total = 0
    perda_total = 0
    k = 0.02
    demandas = {}

    # O coeficiente é hipotético: kWh por metro por entrega diária
    print("\nConsumo e perdas por módulo:")
    for nome, dados in modulos.items():
        caminho, distancia = dijkstra("Gerador", nome)

        if caminho is None:
            print(f"{nome}: Sem conexão com o gerador!")
            return

        consumo = dados["consumo"]
        perda = k * distancia
        consumo_total += consumo
        perda_total += perda
        demandas[nome] = consumo + perda
        print(f"{nome}: {consumo} kWh/dia | {distancia}m | Perda: {perda:.2f} kWh/dia")

    demanda_total = consumo_total + perda_total
    eficiencia = 0
    if demanda_total > 0:
        eficiencia = consumo_total / demanda_total * 100

    print(f"\nConsumo total: {consumo_total:.2f} kWh/dia")
    print(f"Perda total estimada: {perda_total:.2f} kWh/dia")
    print(f"Demanda total: {demanda_total:.2f} kWh/dia")
    print(f"Eficiência teórica com todos os módulos: {eficiencia:.2f}%")

    # Hipótese: o gerador possui reserva integrada de 500 kWh
    # Capacidade de armazenamento é diferente da geração diária
    capacidade = 500
    try:
        geracao = float(input("\nEnergia gerada no dia (kWh): ").replace(",", "."))
        reserva = float(input("Energia inicial armazenada (0 a 500 kWh): ").replace(",", "."))
    except ValueError:
        print("Digite apenas números!")
        return

    if not (0 <= geracao < float("inf")) or not (0 <= reserva <= capacidade):
        print("Valores inválidos!")
        return

    disponivel = geracao + reserva
    restante = disponivel
    prioridades = ["Crítica", "Alta", "Média"]
    atendidos = []
    consumo_atendido = 0
    gasto = 0

    print("\n--- DISTRIBUIÇÃO POR PRIORIDADE ---")
    # O consumo do gerador é atendido primeiro, pois sustenta a fonte
    ordem = ["Gerador"]
    for prioridade in prioridades:
        for nome in modulos:
            if nome != "Gerador" and modulos[nome]["prioridade"] == prioridade:
                ordem.append(nome)

    falha_critica = False
    for nome in ordem:
        necessario = demandas[nome]
        if not falha_critica and restante + 0.0000001 >= necessario:
            restante = max(0, restante - necessario)
            gasto += necessario
            consumo_atendido += modulos[nome]["consumo"]
            atendidos.append(nome)
            print(f"{nome}: Operacional")
        else:
            print(f"{nome}: Não atendido")
            # Não fornece energia a cargas de menor prioridade
            # se um módulo crítico não puder ser atendido por inteiro
            if modulos[nome]["prioridade"] == "Crítica":
                falha_critica = True

    if falha_critica:
        print("ALERTA: Sistema crítico não atendido!")
    elif len(atendidos) < len(modulos):
        print("ALERTA: Operação parcial da colônia.")
    else:
        print("STATUS: Operação normal.")

    # Utiliza primeiro a geração e depois a energia armazenada
    descarga = max(0, gasto - geracao)
    excedente = max(0, geracao - gasto)
    carga = min(excedente, capacidade - reserva)
    reserva_final = reserva - descarga + carga
    sobra = excedente - carga

    print("\n--- BALANÇO ENERGÉTICO ---")
    print(f"Energia disponível: {disponivel:.2f} kWh")
    print(f"Energia distribuída (com perdas): {gasto:.2f} kWh")
    print(f"Consumo atendido: {consumo_atendido:.2f} kWh")
    print(f"Perdas das entregas realizadas: {gasto - consumo_atendido:.2f} kWh")
    if gasto > 0:
        print(f"Eficiência das entregas: {consumo_atendido / gasto * 100:.2f}%")
    else:
        print("Eficiência das entregas: não aplicável (sem distribuição)")
    print(f"Demanda não atendida: {max(0, demanda_total - gasto):.2f} kWh")
    print(f"Energia retirada da reserva: {descarga:.2f} kWh")
    print(f"Energia armazenada no dia: {carga:.2f} kWh")
    print(f"Reserva final: {reserva_final:.2f} de {capacidade} kWh")
    print(f"Excedente não armazenado: {sobra:.2f} kWh")
    print(f"Módulos atendidos: {len(atendidos)} de {len(modulos)}")
    print("\nRecomendação: reduzir desperdícios e priorizar módulos essenciais.")
    print("Cada simulação representa um dia independente.")


# --------------------------------------------------
# 7 - Matriz de adjacência
# --------------------------------------------------
def matriz_adjacencia():
    nomes = list(modulos.keys())
    tamanho = len(nomes)
    matriz = []

    for i in range(tamanho):
        matriz.append([0] * tamanho)

    for origem, destino, peso in arestas:
        i = nomes.index(origem)
        j = nomes.index(destino)
        matriz[i][j] = peso
        matriz[j][i] = peso

    print("\n--- MATRIZ DE ADJACÊNCIA ---")
    print("0 representa ausência de conexão direta.")
    for i in range(tamanho):
        print(f"{i+1}- {nomes[i]}")

    print("    ", end="")
    for i in range(tamanho):
        print(f"{i+1:>4}", end="")
    print()

    for i in range(tamanho):
        print(f"{i+1:>3} ", end="")
        for valor in matriz[i]:
            print(f"{valor:>4}", end="")
        print()

    return matriz


# --------------------------------------------------
# 8 - Detectar conexões críticas
# --------------------------------------------------
def conexoes_criticas():
    print("\n--- CONEXÕES CRÍTICAS ---")
    total_original = len(bfs("Gerador"))
    criticas = []

    # Testa a retirada de uma aresta por vez
    for aresta in arestas:
        novas_arestas = arestas.copy()
        novas_arestas.remove(aresta)
        acessiveis = bfs("Gerador", novas_arestas)

        if len(acessiveis) < total_original:
            criticas.append(aresta)
            origem, destino, peso = aresta
            print(f"{origem} <-> {destino} ({peso}m)")
            print("Módulos isolados:")
            for nome in modulos:
                if nome not in acessiveis:
                    print(" - " + nome)

    if len(criticas) == 0:
        print("Nenhuma conexão crítica encontrada.")

    print(f"Total de conexões críticas: {len(criticas)}")
    print("\nMódulos cuja falha isola outros módulos da fonte:")
    for falha in modulos:
        if falha == "Gerador":
            continue
        novas_arestas = []
        for origem, destino, peso in arestas:
            if origem != falha and destino != falha:
                novas_arestas.append((origem, destino, peso))
        acessiveis = bfs("Gerador", novas_arestas)
        if len(acessiveis) < total_original - 1:
            print(f" - {falha}: {total_original - 1 - len(acessiveis)} módulo(s) isolado(s)")

    return criticas


# --------------------------------------------------
# 9 - Gerar mapa visual da rede
# --------------------------------------------------
def gerar_mapa():
    # Coordenadas apenas para visualização, sem escala real
    posicoes = {
        "Gerador": (120, 150),
        "Habitação": (120, 400),
        "Suporte Médico": (320, 400),
        "Centro de Controle": (420, 220),
        "Produção de Oxigênio": (420, 65),
        "Agricultura": (680, 65),
        "Laboratório": (680, 220),
        "Comunicação": (680, 400),
    }

    # Gera um desenho simples em SVG usando strings e um arquivo de texto
    # Não é necessário instalar bibliotecas gráficas
    with open("mapa_colonia.svg", "w", encoding="utf-8") as arquivo:
        arquivo.write('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="490" viewBox="0 0 800 490">\n')
        arquivo.write('<rect width="800" height="490" fill="white"/>\n')
        arquivo.write('<g font-family="sans-serif" fill="#182536">\n')
        arquivo.write('<text x="400" y="25" text-anchor="middle" font-size="18">Aurora Siger - Rede de infraestrutura</text>\n')

        for origem, destino, peso in arestas:
            x1, y1 = posicoes[origem]
            x2, y2 = posicoes[destino]
            x = (x1 + x2) / 2
            y = (y1 + y2) / 2
            arquivo.write(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#64748b" stroke-width="2"/>\n')
            arquivo.write(f'<rect x="{x-15}" y="{y-9}" width="30" height="18" fill="white"/>\n')
            arquivo.write(f'<text x="{x}" y="{y+4}" text-anchor="middle" font-size="12">{peso}m</text>\n')

        for nome in modulos:
            x, y = posicoes[nome]
            arquivo.write(f'<rect x="{x-88}" y="{y-18}" width="176" height="36" rx="8" fill="#e2e8f0" stroke="#334155"/>\n')
            arquivo.write(f'<text x="{x}" y="{y+5}" text-anchor="middle" font-size="13">{nome}</text>\n')

        arquivo.write('<text x="400" y="465" text-anchor="middle" font-size="12">Distâncias em metros | Grafo não direcionado | Desenho sem escala</text>\n')
        arquivo.write('</g></svg>\n')

    print("\nMapa gerado: mapa_colonia.svg")
    print("Abra o arquivo no navegador para visualizar a rede.")


# --------------------------------------------------
# 10 - Modelagem matemática e sustentabilidade
# --------------------------------------------------
def modelagem_esg():
    print("\n--- MODELAGEM MATEMÁTICA ---")
    print("P(d) = k * d")
    print("P(d): perda estimada por entrega diária (kWh/dia)")
    print("d: distância total da rota em metros")
    print("k = 0.02 kWh/dia por metro (valor hipotético)")
    print("Derivada: P'(d) = 0.02")
    print("A função é crescente e linear: cada metro acrescenta a mesma perda.")
    print("Como k é positivo e constante, minimizar a distância minimiza a perda estimada.")
    print("O Dijkstra encontra as menores rotas para esse modelo simplificado.")
    print("O modelo não representa correntes, resistências ou limites reais da rede elétrica.")

    # Compara a conexão direta e uma rota alternativa existente
    direta = 18 + 31
    menor = dijkstra("Gerador", "Suporte Médico")[1]
    print("\nExemplo: Gerador -> Centro de Controle -> Suporte Médico")
    print(f"Rota alternativa: {direta}m | Perda: {direta * 0.02:.2f} kWh/dia")
    print(f"Menor rota: {menor}m | Perda: {menor * 0.02:.2f} kWh/dia")
    print(f"Economia estimada: {(direta - menor) * 0.02:.2f} kWh/dia")

    print("\n--- JUSTIFICATIVA DAS ESTRUTURAS ---")
    print("Listas: armazenam as arestas, a fila BFS e a pilha DFS.")
    print("Matrizes: representam as distâncias diretas entre os módulos.")
    print("Tuplas: mantêm origem, destino e peso de cada conexão juntos.")
    print("Dicionários: organizam os módulos, seus dados e os vizinhos.")
    print("Grafo não direcionado: permite analisar conexões nos dois sentidos.")
    print("A rede combina um centro de controle com rotas redundantes.")
    print("Os pesos representam distâncias; caminhos menores reduzem as perdas do modelo.")

    print("\n--- SUSTENTABILIDADE E GOVERNANÇA ESG ---")
    print("Ambiental: reduzir perdas, usar energia renovável e armazenar excedentes.")
    print("Social: priorizar oxigênio, suporte médico e demais sistemas críticos.")
    print("Governança: usar critérios de prioridade explícitos e revisão humana.")
    print("Expansão: criar uma rota redundante entre o gerador e o setor de oxigênio.")
    print("Revisar capacidade da fonte, armazenamento e conexões antes de expandir.")
    print("Registrar as decisões de distribuição e validar os dados antes de agir.")


# --------------------------------------------------
# Menu principal
# --------------------------------------------------
def main():
    print("\n=== SIGIC - Aurora Siger ===\n")

    while True:
        print("\n---------MENU-----------")
        print("    1- Visualizar Rede da Colônia")
        print("    2- Consultar Módulo")
        print("    3- Caminho mínimo")
        print("    4- Explorar Rede")
        print("    5- Simular falha no módulo")
        print("    6- Simular consumo / eficiência")
        print("    7- Matriz de adjacência")
        print("    8- Analisar conexões críticas")
        print("    9- Gerar mapa visual")
        print("    10- Modelagem matemática e ESG")
        print("    0- Sair")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números!\n")
            continue

        if opcao == 1:
            visualizar_colonia()
        elif opcao == 2:
            consultar_modulo()
        elif opcao == 3:
            caminho_minimo()
        elif opcao == 4:
            explorar()
        elif opcao == 5:
            simular_falha()
        elif opcao == 6:
            simular_consumo()
        elif opcao == 7:
            matriz_adjacencia()
        elif opcao == 8:
            conexoes_criticas()
        elif opcao == 9:
            gerar_mapa()
        elif opcao == 10:
            modelagem_esg()
        elif opcao == 0:
            print("Obrigado por usar!")
            break
        else:
            print("Opção inválida!\n")

if __name__ == "__main__":
    main()
