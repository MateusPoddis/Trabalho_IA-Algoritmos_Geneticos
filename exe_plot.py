import matplotlib.pyplot as plt
from AG import AlgoritmoGenetico

def geracao_convergencia(historico, margem=0.97):
    """Retorna a primeira geração em que o AG atingiu o melhor valor final.

       Considerando uma margem de erro.
    """
    alvo = historico[-1] * margem
    for i, valor in enumerate(historico):
        if valor >= alvo:
            return i + 1 
    return len(historico)


def gerar_grafico_convergencia(grupos, nome_arquivo="grafico_convergencia.png"):
    """Gera o gráfico de barras com a geração de convergência para cada grupo de configurações de testes.

    Parâmetros:
        grupos -- dicionário { 'Nome do grupo': [ {'label': str, 'geracao_conv': int}, ... ] }
        nome_arquivo -- caminho do PNG de saída
    """
    cores = ['#378ADD', '#1D9E75', '#EF9F27', '#D85A30']
    n_grupos = len(grupos)

    fig, axes = plt.subplots(1, n_grupos, figsize=(4 * n_grupos, 5))
    if n_grupos == 1:
        axes = [axes]

    fig.suptitle(
        'Geração em que o AG atingiu o melhor valor final\n(Obs: Valor final mostrado na barra)',
        fontsize=13, fontweight='bold'
    )

    for ax, (nome_grupo, configs) in zip(axes, grupos.items()):
        labels  = [c['label']        for c in configs]
        valores = [c['geracao_conv'] for c in configs]
        valores_funcao = [f"P: {c['ponto']:.2f}\nV: {c['valor']:.2f}" for c in configs]

        barras = ax.bar(labels, valores, color=cores[:len(configs)], alpha=0.75, edgecolor='white')

        for barra, val in zip(barras, valores_funcao):
            ax.text(
                barra.get_x() + barra.get_width() / 2,
                barra.get_height() / 2,
                str(val),
                ha='center', va='bottom', fontsize=9, fontweight='bold'
            )

        ax.set_title(f'Variando {nome_grupo}', fontsize=11, fontweight='bold')
        ax.set_ylabel('Geração de convergência', fontsize=10)
        ax.set_ylim(0, max(valores) * 1.3 if valores else 10)
        ax.tick_params(axis='x', labelsize=8, rotation=20)
        ax.tick_params(axis='y', labelsize=9)
        ax.grid(True, axis='y', alpha=0.3, linestyle=':')

    plt.tight_layout()
    plt.savefig(nome_arquivo, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Gráfico salvo em: {nome_arquivo}")


# ── Bloco de Testes ─────────────────────────────────────────────────────────
if __name__ == "__main__":

    FUNCAO = "x**2 - 3*x + 4"
    X_MIN, X_MAX = -10, 10
    NUM_BITS = 10

    # Configurações a testar em cada grupo
    variacoes = {
        "População": [
            {"tam_populacao":  p, "taxa_crossover": 0.70, "taxa_mutacao": 0.01, "num_geracoes": 5} 
            for p in [8, 12, 16, 20]
        ],
        "Gerações": [
            {"tam_populacao": 4, "taxa_crossover": 0.70, "taxa_mutacao": 0.01, "num_geracoes": g} 
            for g in [10, 20, 30, 40]
        ],
        "Crossover": [
            {"tam_populacao": 4, "taxa_crossover": c, "taxa_mutacao": 0.01, "num_geracoes": 5} 
            for c in [0.60, 0.65, 0.75, 0.80]
        ],
        "Mutação": [
            {"tam_populacao": 4, "taxa_crossover": 0.70, "taxa_mutacao": m, "num_geracoes": 5}
            for m in [0.05, 0.10, 0.15, 0.20]
        ],
    }

    # Labels legíveis para cada configuração dentro de cada grupo
    labels_por_grupo = {
        "População": ["Pop=8",  "Pop=12",  "Pop=16", "Pop=20"],
        "Gerações":  ["Ger=10", "Ger=20", "Ger=30", "Ger=40"],
        "Crossover": ["Cx=60%", "Cx=65%", "Cx=75%", "Cx=80%"],
        "Mutação":   ["Mut=5%", "Mut=10%", "Mut=15%", "Mut=20%"],
    }

    grupos_grafico = {}

    # Roda cada configuração e coleta a geração de convergência
    for nome_grupo, configs in variacoes.items():
        print(f"\n{'='*60}")
        print(f" GRUPO: Variando {nome_grupo}")
        print(f"{'='*60}")

        entradas_grupo = []
        for cfg, label in zip(configs, labels_por_grupo[nome_grupo]):
            ag = AlgoritmoGenetico(
                funcao_expressao=FUNCAO,
                x_min=X_MIN,
                x_max=X_MAX,
                num_bits=NUM_BITS,
                **cfg
            )
            melhor_final, historico = ag.executar()
            gen_conv = geracao_convergencia(historico)
            print(f"  [{label}] -> convergiu na geração {gen_conv} | melhor f(x) = {historico[-1]:.4f}")
            entradas_grupo.append({"label": label, "geracao_conv": gen_conv, "ponto": melhor_final.x, "valor": melhor_final.aptidao})

        grupos_grafico[nome_grupo] = entradas_grupo

    gerar_grafico_convergencia(grupos_grafico, nome_arquivo="grafico_convergencia.png")