# /// script
# dependencies = ["marimo", "pysmt", "z3-solver"]
# requires-python = ">=3.14"
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")

with app.setup:
    import marimo as mo
    from pathlib import Path  # [LLM] Localização do diagrama junto do notebook.


@app.cell(hide_code=True)
def _():
    # [LLM] Apresentação do modelo a partir do enunciado.
    mo.md(r"""
    # TP4 · Exercício 1 — Pâncreas artificial
    *Lógica Computacional · Versão 0.2*

    ## 1. Autómato híbrido

    A bomba ajusta a infusão de insulina $u$ (U/min) a cada leitura.
    O período de amostragem é $\Delta=10$ min. Como a insulina já administrada continua
    a atuar após a suspensão, o controlador usa a glicose prevista
    $G_p=G-\frac{a}{b}I=G-0{,}4I$ para decidir quando suspender a infusão.

    **Estado inicial.** O modo é BASAL. As variáveis contínuas são

    | Variável | Significado | Valor inicial |
    |---|---|---|
    | $G$ | Glicose (mg/dL) | $[100,180]$ |
    | $I$ | Insulina ativa (U) | $[0,20]$ |
    | $t$ | Relógio do controlador (min) | $0$ |

    Em cada passo, a entrada de glicose $r$ é escolhida de forma não determinista
    em $[0,r_{\max}]$, com $r_{\max}=1{,}2$ mg/dL/min. Os coeficientes
    $a=0{,}02$ e $b=0{,}05$ determinam o efeito da insulina na glicose e a
    taxa de eliminação da insulina, respetivamente.

    ### Modos e transições discretas

    Cada seta indica a guarda e, quando existe, o *reset* após a barra.
    Os *jumps* são instantâneos e preservam as variáveis sem atualização explícita.
    Se várias guardas estiverem ativas, qualquer uma das transições correspondentes
    pode ocorrer, pois o enunciado não define prioridades.
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Diagrama e integração no Marimo.
    mo.image(Path(__file__).with_name("automato_pancreas.svg"), width="100%",
             alt="Modos, guardas e resets do pâncreas artificial")
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Fluxos, dedução dos invariantes e das condições de evolução.
    mo.md(r"""
    ### Fluxos e discretização

    Em BASAL, BOLUS e SUSP, o modo determina a taxa $u$ (respetivamente
    $u_b=1$, $u_B=3$ e $0$ U/min). Durante um passo
    temporizado o modo mantém-se e aplicamos o método de Euler.

    $$
    \begin{aligned}
    \dot G &= r-aI  & G' &= G+\Delta(r-aI)\\
    \dot I &= u-bI  & I' &= I+\Delta(u-bI)\\
    \dot t &= 1     & t' &= t+\Delta
    \end{aligned}
    $$

    ### Invariantes e urgência

    Um **invariante de modo** vale em todas as leituras desse modo. A **condição
    de evolução** permite iniciar um passo de Euler apenas se nenhuma guarda
    de saída estiver ativa. Para abreviar, $D\equiv I\geq0\land t\geq0$.

    | Modo | Fluxo de $I$ | Invariante | Condição de evolução na origem |
    |---|---|---|---|
    | BASAL | $u_b-bI$ | $D$ | $G_p\geq L_s\land 50\leq G\leq180$ |
    | BOLUS | $u_B-bI$ | $D\land t\leq T_B$ | $G_p\geq L_s\land t<T_B\land 140<G\leq300$ |
    | SUSP | $-bI$ | $D$ | $(G\leq100\lor t<T_S)\land 50\leq G\leq300$ |
    | ALARME | — | $D$ | Nunca |

    Com os parâmetros originais, $I'=0{,}5I+10u\geq0$ para $I,u\geq0$.
    O relógio começa em zero, avança, mantém-se ou é reiniciado.
    Em ALARME, adotámos uma auto-transição instantânea que preserva o estado
    para representar o comportamento absorvente.

    Em BOLUS, $t$ começa em zero e atinge exatamente $T_B=30$ porque
    $\Delta=10$ divide $T_B$. Nesse instante a saída é urgente. Se o período
    mudar, a última leitura pode ultrapassar $T_B$. Por isso, $t\leq T_B$
    é uma consequência dos parâmetros originais e não uma restrição adicional.
    Em SUSP, $T_S$ é um tempo mínimo de suspensão.
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Exemplo numérico e registo das contribuições.
    mo.md(r"""
    ### Exemplo · De BASAL para BOLUS

    Em BASAL, com $(G,I,t)=(175,0,0)$ e $r=1$, nenhuma guarda está ativa.
    Um passo de Euler produz $(185,10,10)$. Agora $G_p=185-0{,}4\times10=181$,
    pelo que $G>180$ e $G_p\geq L_s$. A bomba passa imediatamente para BOLUS
    com $(185,10,0)$.

    Exigir $G\leq180$ também no destino do passo eliminaria a leitura que
    desencadeia a mudança de modo. É por isso que verificamos a urgência na origem.

    **Referências.** Enunciado do TP4.1, «O sistema» e «Notas técnicas»,
    e Capítulo 5, *Sistemas Híbridos*, exemplo do termóstato.

    | Secção | Contributo da LLM |
    |---|---|
    | Alínea 1 | Redação, diagrama, dedução das condições e invariantes, exemplo e integração no Marimo. |

    **Diálogo utilizado (código complementar)** — [ligação a inserir]
    """)
    return


if __name__ == "__main__":
    app.run()
