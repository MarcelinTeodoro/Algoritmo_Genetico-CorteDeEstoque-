# main.py
import matplotlib.pyplot as plt

from padrao_corte import gerar_padroes_validos
from algoritmo_genetico import AlgoritmoGenetico

if __name__ == "__main__":
    # 1. Configuração do Problema
    TAMANHO_BARRA = 600
    DEMANDA = {
        85: 45,   # 45 peças de 85 cm
        115: 30,  # 30 peças de 115 cm
        150: 25,  # 25 peças de 150 cm
        210: 15,  # 15 peças de 210 cm
        270: 10   # 10 peças de 270 cm
    }
    TAMANHOS_DISPONIVEIS = list(DEMANDA.keys())

    print("Gerando padroes de corte validos...")
    padroes = gerar_padroes_validos(TAMANHO_BARRA, TAMANHOS_DISPONIVEIS)
    print(f"{len(padroes)} padroes gerados.\n")

    # 2. Configuração do Algoritmo Genético
    ag = AlgoritmoGenetico(
        tamanho_populacao=150,
        geracoes=500,
        taxa_mutacao=0.15
    )

    print("Iniciando a evolucao...")
    melhor_solucao, historico_custos = ag.executar(padroes, DEMANDA)

    # 3. Exibição dos Resultados no Terminal
    print("\n" + "="*40)
    print(" MELHOR SOLUCAO ENCONTRADA ")
    print("="*40)
    print(f"Atende a demanda? {'Sim ' if melhor_solucao.atende_demanda else 'Não'}")
    print(f"Total de Barras Originais Usadas: {melhor_solucao.total_barras_usadas()}")
    print(f"Peças Produzidas: {melhor_solucao.pecas_produzidas}")
    print(f"Demanda Original: {DEMANDA}")
    
    print("\nPadroes Utilizados nesta Solucao:")
    for i, quantidade in enumerate(melhor_solucao.cromossoma):
        if quantidade > 0:
            print(f" -> {quantidade}x Barra(s) com o Padrao [{padroes[i]}]")

    # 4. Geração do Gráfico com Matplotlib
    
    plt.figure(figsize=(10, 5))
    plt.plot(historico_custos, color='blue', linewidth=2, label="Custo (Barras + Penalidades)")
    plt.title("Evolucao do Algoritmo Genetico - Problema de Corte de Estoque")
    plt.xlabel("Geracoes")
    plt.ylabel("Custo Total (Menor é Melhor)")
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.tight_layout()
    
    plt.savefig("grafico_evolucao_ag.png", dpi=300)
    print("\nGrafico salvo como 'grafico_evolucao_ag.png'. Feche a janela do grafico para encerrar o programa.")
    plt.show()