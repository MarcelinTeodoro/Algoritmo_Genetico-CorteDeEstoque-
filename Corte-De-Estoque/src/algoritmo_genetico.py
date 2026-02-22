# algoritmo_genetico.py
import random
from individuo import Individuo

class AlgoritmoGenetico:
    def __init__(self, tamanho_populacao, geracoes, taxa_mutacao):
        self.tamanho_populacao = tamanho_populacao
        self.geracoes = geracoes
        self.taxa_mutacao = taxa_mutacao

    def _gerar_populacao_inicial(self, padroes_validos, demanda):
        populacao = []
        num_genes = len(padroes_validos)
        max_qtd_uso = max(demanda.values())
        
        for _ in range(self.tamanho_populacao):
            cromossoma_aleatorio = [random.randint(0, max_qtd_uso) for _ in range(num_genes)]
            populacao.append(Individuo(cromossoma_aleatorio, padroes_validos, demanda))
        return populacao

    def _avaliar_fitness(self, individuo):
        penalidade = 0
        for tamanho, qtd_necessaria in individuo.demanda.items():
            falta = qtd_necessaria - individuo.pecas_produzidas.get(tamanho, 0)
            if falta > 0:
                penalidade += falta * 100 # Penalidade severa
                
        individuo.custo_total = individuo.total_barras_usadas() + penalidade
        individuo.fitness = 1.0 / (individuo.custo_total + 1.0)

    def _selecao_roleta(self, populacao):
        soma_fitness = sum(ind.fitness for ind in populacao)
        limite = random.uniform(0, soma_fitness)
        acumulado = 0.0
        for individuo in populacao:
            acumulado += individuo.fitness
            if acumulado >= limite:
                return individuo
        return populacao[-1]

    def _cruzamento_um_ponto(self, pai1, pai2):
        tamanho = len(pai1.cromossoma)
        ponto_corte = random.randint(1, tamanho - 1) if tamanho > 1 else 1
            
        filho1_cromossoma = pai1.cromossoma[:ponto_corte] + pai2.cromossoma[ponto_corte:]
        filho2_cromossoma = pai2.cromossoma[:ponto_corte] + pai1.cromossoma[ponto_corte:]
        
        filho1 = Individuo(filho1_cromossoma, pai1.padroes, pai1.demanda)
        filho2 = Individuo(filho2_cromossoma, pai2.padroes, pai2.demanda)
        return filho1, filho2

    def _mutacao(self, individuo):
        sofreu_mutacao = False
        for i in range(len(individuo.cromossoma)):
            if random.random() < self.taxa_mutacao:
                alteracao = random.choice([-1, 1])
                individuo.cromossoma[i] = max(0, individuo.cromossoma[i] + alteracao)
                sofreu_mutacao = True
                
        if sofreu_mutacao:
            individuo.pecas_produzidas = individuo._calcular_pecas_produzidas()
            individuo.atende_demanda = individuo._verifica_demanda()

    def executar(self, padroes_validos, demanda):
        populacao = self._gerar_populacao_inicial(padroes_validos, demanda)
        historico_custo_melhor = [] 

        for _geracao in range(self.geracoes):
            for ind in populacao:
                self._avaliar_fitness(ind)
                
            populacao.sort(key=lambda x: x.fitness, reverse=True)
            melhor_da_geracao = populacao[0]
            historico_custo_melhor.append(melhor_da_geracao.custo_total)
            
            # Elitismo: mantém os 2 melhores
            nova_populacao = [populacao[0], populacao[1]]
            
            while len(nova_populacao) < self.tamanho_populacao:
                pai1 = self._selecao_roleta(populacao)
                pai2 = self._selecao_roleta(populacao)
                
                filho1, filho2 = self._cruzamento_um_ponto(pai1, pai2)
                
                self._mutacao(filho1)
                self._mutacao(filho2)
                
                nova_populacao.extend([filho1, filho2])
                
            populacao = nova_populacao[:self.tamanho_populacao]

        # Avaliação final
        for ind in populacao:
            self._avaliar_fitness(ind)
        populacao.sort(key=lambda x: x.fitness, reverse=True)
        
        return populacao[0], historico_custo_melhor