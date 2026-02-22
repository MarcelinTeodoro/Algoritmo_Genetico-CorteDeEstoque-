# individuo.py

class Individuo:
    def __init__(self, cromossoma, padroes_validos, demanda):
        self.cromossoma = cromossoma
        self.padroes = padroes_validos
        self.demanda = demanda
        self.pecas_produzidas = self._calcular_pecas_produzidas()
        self.atende_demanda = self._verifica_demanda()
        self.fitness = 0.0
        self.custo_total = 0.0 # Usado para o gráfico (Barras + Penalidades)

    def _calcular_pecas_produzidas(self):
        produzidas = dict.fromkeys(self.demanda, 0)
        for indice_padrao, quantidade_uso in enumerate(self.cromossoma):
            if quantidade_uso > 0:
                padrao = self.padroes[indice_padrao]
                for tamanho, qtd_peca in padrao.cortes.items():
                    produzidas[tamanho] += qtd_peca * quantidade_uso
        return produzidas

    def _verifica_demanda(self):
        for tamanho, qtd_necessaria in self.demanda.items():
            if self.pecas_produzidas[tamanho] < qtd_necessaria:
                return False
        return True
        
    def total_barras_usadas(self):
        return sum(self.cromossoma)