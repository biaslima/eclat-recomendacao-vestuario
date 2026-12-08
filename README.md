# Recomendações de vestuário com ECLAT

Projeto acadêmico de análise de cestas de compra. O código implementa o ECLAT em Python e transforma padrões de coocorrência em sugestões de categorias para complementar um carrinho ou montar combos de produtos.

## Contexto acadêmico

| | |
| --- | --- |
| Instituição | Centro Universitário de Excelência, Feira de Santana |
| Curso | Sistemas de Informação |
| Disciplina | Mineração de Dados |
| Semestre | 5º semestre do curso, em 2025 |
| Atividade | OAT 2.1 · Desafio 3 |
| Docente | Prof. Lucas Almeida Silva |
| Equipe | Anna Beatriz Lima, Ian Salomão e Valéria Soares |

## Como o projeto foi feito

1. **Exploração da base.** A atividade forneceu 4.992 transações de vestuário. A equipe examinou valores ausentes, duplicatas e frequências das descrições. A apresentação original registra 3.008 produtos distintos. A variedade de nomes tornava as combinações de descrições completas pouco frequentes.
2. **Categorização.** Um dicionário manual agrupa termos como `camiseta` e `polo` em `camisa`, e `bermuda` em `short`. A mineração usa a descrição em minúsculas e sem acentos e procura os termos por substring. Cada categoria é contada uma vez por cesta. A configuração contém 20 categorias e reteve 4.561 transações (91,4% da base). A rotina de limpeza mais ampla existia no código original, e seu resultado não alimentava a categorização.
3. **ECLAT em formato vertical.** Cada categoria mapeia para um conjunto de IDs de transação. A interseção de dois conjuntos fornece as cestas em que os itens aparecem juntos. A busca em profundidade estende os conjuntos frequentes e descarta ramos abaixo do suporte mínimo. A execução padrão usa suporte de **6%** (274 cestas da base tratada), conjuntos de até **3** categorias, confiança de **40%** e lift de **1,10**.
4. **Regras e recomendações.** Para cada conjunto frequente, o código testa as divisões em antecedente e consequente. O suporte mede a fração das cestas com ambos. A confiança divide esse suporte pelo suporte do antecedente. O lift divide a confiança pelo suporte do consequente. Quando o carrinho contém todo o antecedente, cada categoria nova do consequente recebe uma pontuação de `lift × confiança`, somada entre as regras aplicáveis.

## Resultados na base da atividade

A execução encontrou **18 conjuntos frequentes** (11 categorias isoladas e 7 pares) e **5 regras**. O par **camisa + short** apareceu em 574 cestas (12,58%), e **regata → short** teve o maior lift observado.

| Regra | Suporte | Confiança | Lift |
| --- | ---: | ---: | ---: |
| Regata → short | 9,32% | 55,8% | 2,42 |
| Short → regata | 9,32% | 40,4% | 2,42 |
| Camisa → short | 12,58% | 40,4% | 1,75 |
| Short → camisa | 12,58% | 54,6% | 1,75 |
| Regata → camisa | 7,96% | 47,6% | 1,53 |

O carrinho com **camisa** recebe a sugestão de **short**. Com **camisa e short**, a sugestão é **regata**. A equipe propôs testar essas categorias juntas em combos ou em seções próximas na loja.

![Suporte de cada par frequente de categorias de vestuário](graficos/top_pares.png)

Os resultados descrevem a própria amostra. O estudo não mediu efeito sobre vendas nem avaliou as recomendações em transações futuras. O dicionário depende do vocabulário da base, e a busca por substring pode gerar falsos positivos. As sugestões representam categorias e podem ficar vazias quando nenhuma regra cobre o carrinho.

## Como executar

Com Python 3.13, a partir da raiz do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -X utf8 main.py --dados dados/exemplo.csv --saida resultados --graficos
```

Em macOS e Linux, use `.venv/bin/python`. A demonstração usa cestas fictícias e produz seus próprios resultados. Para reproduzir os números acima, use a base acadêmica original com `--dados vendas_dataset.csv`. O CSV deve ter as colunas `id_transacao` e `descricao_produtos`, com os produtos separados por ponto e vírgula dentro da descrição. A base bruta é mantida localmente.

O programa imprime as regras e os exemplos de recomendação. Também grava `itemsets_frequentes_eclat.csv` (contagem e suporte) e `regras_associacao_eclat.csv` (suporte, confiança e lift). A opção `--graficos` gera os PNGs aplicáveis à execução na mesma pasta de saída.

| Arquivo | Papel |
| --- | --- |
| `exploracao_dataframe.py` | Inspeção da base original e frequência das descrições |
| `preprocessamento.py`, `cobertura_categorias.py` | Mapeamento das cestas e inspeção da cobertura |
| `eclat.py` | Mineração, regras e pontuação das recomendações |
| `analise.py`, `main.py` | Análise, exemplos, execução e exportação |
| `graficos/` | Código das visualizações e gráficos agregados da atividade |

## Revisão para o portfólio

A exportação agora grava a contagem de cestas e o suporte relativo em suas colunas corretas. O limite de tamanho passou a podar a busca durante a mineração. A revisão também reduziu as dependências, removeu Tornado e Pygments do ambiente exigido pelo projeto e atualizou os requisitos de Pillow e FontTools para versões corrigidas. [Aviso do Pillow](https://github.com/advisories/GHSA-cfh3-3jmp-rvhc) · [Aviso do FontTools](https://github.com/advisories/GHSA-768j-98cg-p3fv)

Referência da implementação: [Association Rules — The ECLAT Algorithm, Gabriel Reversi](https://medium.com/@gabrielreversi/association-rules-the-eclat-algorithm-96d47f32f992).
