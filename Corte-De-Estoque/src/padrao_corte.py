# padrao_corte.py

class PadraoCorte:
    def __init__(self, cortes, tamanho_barra):
        self.cortes = cortes 
        self.tamanho_barra = tamanho_barra
        self.desperdicio = self._calcular_desperdicio()

    def _calcular_desperdicio(self):
        tamanho_usado = sum(tamanho * qtd for tamanho, qtd in self.cortes.items())
        return self.tamanho_barra - tamanho_usado

    def __repr__(self):
        cortes_ativos = {tam: qtd for tam, qtd in self.cortes.items() if qtd > 0}
        return f"Cortes: {cortes_ativos} | Sobra: {self.desperdicio}cm"


def gerar_padroes_validos(tamanho_barra, tamanhos_disponiveis):
    padroes_gerados = []

    def buscar_combinacoes(indice_tamanho_atual, espaco_livre, cortes_atuais):
        if indice_tamanho_atual == len(tamanhos_disponiveis):
            if espaco_livre < tamanho_barra: # Evita padrão vazio
                padroes_gerados.append(PadraoCorte(cortes_atuais.copy(), tamanho_barra))
            return

        tamanho_atual = tamanhos_disponiveis[indice_tamanho_atual]
        qtd_maxima = espaco_livre // tamanho_atual

        for qtd in range(qtd_maxima + 1):
            cortes_atuais[tamanho_atual] = qtd
            novo_espaco_livre = espaco_livre - (qtd * tamanho_atual)
            buscar_combinacoes(indice_tamanho_atual + 1, novo_espaco_livre, cortes_atuais)
            del cortes_atuais[tamanho_atual]

    buscar_combinacoes(0, tamanho_barra, {})
    return padroes_gerados