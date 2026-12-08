import argparse
from pathlib import Path

import pandas as pd
from preprocessamento import PreprocessadorVestuario
from eclat import MineradorECLAT
from analise import analisar_resultados, exemplos_recomendacao

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mineração de cestas de vestuário com ECLAT")
    parser.add_argument("--dados", type=Path, default=Path("vendas_dataset.csv"))
    parser.add_argument("--saida", type=Path, default=Path("."))
    parser.add_argument("--graficos", action="store_true")
    args = parser.parse_args()

    # 1) Pré-processamento (usar categorias para reduzir esparsidade)
    prep = PreprocessadorVestuario()
    df_proc = prep.processar(args.dados)
    transacoes = df_proc["lista_produtos"].tolist()
    print(f"\nTransações após processamento: {len(transacoes)}")

    # 2) ECLAT
    miner = MineradorECLAT(min_suporte=0.06, min_confianca=0.40, min_lift=1.10)
    miner.minerar_itemsets(transacoes, max_tamanho=3).gerar_regras()

    # 3) Análise e exemplos
    analisar_resultados(miner)
    exemplos_recomendacao(miner)

    # 4) Salvar saídas
    fi_df = pd.DataFrame(
        [
            {
                "itemset": tuple(sorted(itens)),
                "count": round(suporte * miner.total_transacoes),
                "support": suporte,
            }
            for itens, suporte in miner.itemsets_frequentes.items()
        ],
        columns=["itemset", "count", "support"],
    ).sort_values(["support","count"], ascending=[False, False]).reset_index(drop=True)
    regras_df = miner.regras_df()

    args.saida.mkdir(parents=True, exist_ok=True)
    fi_df.to_csv(args.saida / "itemsets_frequentes_eclat.csv", index=False)
    regras_df.to_csv(args.saida / "regras_associacao_eclat.csv", index=False)

    if args.graficos:
        from graficos.visualizacoes_graficos import gerar_relatorio_visual_completo

        gerar_relatorio_visual_completo(miner, args.saida)

