import random
import time

def executar_hill_climbing():
    # 1. Gerar entrada aleatória (Terreno de altitudes)
    tamanho_terreno = random.randint(15, 30)
    # Criamos o terreno com valores entre 0 e 100
    terreno = [random.randint(0, 100) for _ in range(tamanho_terreno)]
    
    # 2. Definir uma posição inicial aleatória para o agente
    posicao_atual = random.randint(0, tamanho_terreno - 1)
    
    print("=" * 60)
    print(" SIMULAÇÃO HILL CLIMBING (SUBIDA DE ENCOSTA) ")
    print("=" * 60)
    print(f"Configuração Inicial do Terreno (Tamanho {tamanho_terreno}):")
    print(terreno)
    print(f"Posição Inicial do Agente: Índice {posicao_atual} (Altitude: {terreno[posicao_atual]})\n")
    print("-" * 60)
    
    passo = 1
    
    # 3 e 4. Lógica do Hill Climbing e Apresentação Visual
    while True:
        altitude_atual = terreno[posicao_atual]
        
        # Criação de uma representação visual simples do terreno com o agente 'A'
        representacao_visual = [str(x) for x in terreno]
        representacao_visual[posicao_atual] = f"[{altitude_atual}]<-Agente"
        
        print(f"Passo {passo}:")
        print(f"Terreno: {terreno}")
        print(f"Posição atual: {posicao_atual} | Altitude atual: {altitude_atual}")
        
        # Inicializa variáveis para os vizinhos
        vizinho_esquerda = -1
        vizinho_direita = -1
        
        # Observar vizinho da esquerda (respeitando o limite do array)
        if posicao_atual > 0:
            vizinho_esquerda = terreno[posicao_atual - 1]
            
        # Observar vizinho da direita (respeitando o limite do array)
        if posicao_atual < tamanho_terreno - 1:
            vizinho_direita = terreno[posicao_atual + 1]
            
        # Determinar o melhor vizinho
        maior_vizinho = max(vizinho_esquerda, vizinho_direita)
        
        # Decisão do movimento
        if maior_vizinho > altitude_atual:
            # Se o maior vizinho for o da esquerda (e ele for estritamente maior que o da direita ou a direita não existir)
            if maior_vizinho == vizinho_esquerda:
                print("Decisão: Subiu para a ESQUERDA ⬅️")
                posicao_atual -= 1
            else:
                print("Decisão: Subiu para a DIREITA ➡️")
                posicao_atual += 1
        else:
            print("Decisão: PAROU 🛑 (Nenhum vizinho é mais alto)")
            print("-" * 60)
            break
            
        print("-" * 60)
        passo += 1
        time.sleep(0.5) # Pequena pausa para facilitar a leitura da simulação
        
    # 5. Comparação com o Ótimo Global
    ótimo_local_encontrado = terreno[posicao_atual]
    ótimo_global = max(terreno)
    indices_global = [i for i, x in enumerate(terreno) if x == ótimo_global]
    
    print(" RESULTADO FINAL ")
    print(f"Posição de parada: Índice {posicao_atual}")
    print(f"Ótimo Local encontrado (Altitude): {ótimo_local_encontrado}")
    print(f"Ótimo Global real do terreno (Altitude): {ótimo_global} (no(s) índice(s) {indices_global})")
    
    if ótimo_local_encontrado == ótimo_global:
        print("\nSucesso! O agente conseguiu encontrar o Ótimo Global! 🎉")
    else:
        print("\nO agente ficou preso em um Ótimo Local (pico secundário). 🏔️")
        print("Isso acontece porque o Hill Climbing é um algoritmo 'guloso' e não olha o mapa inteiro, apenas os vizinhos imediatos.")
    print("=" * 60)

# Executar o código
executar_hill_climbing()
