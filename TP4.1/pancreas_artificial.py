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
    # [LLM] R1 — pySMT e domínio dos modos.
    from fractions import Fraction
    from pysmt.shortcuts import And, Equals, Int, Ite, Not, Or, Real, Solver, Symbol
    from pysmt.typing import INT, REAL
    MODOS = tuple(Int(i) for i in range(4))
    BASAL, BOLUS, SUSP, ALARME = MODOS


@app.cell(hide_code=True)
def _():
    # [LLM] Apresentação do modelo a partir do enunciado.
    mo.md(r"""
    # TP4 · Exercício 1 — Pâncreas artificial
    *Lógica Computacional · Versão 0.3*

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
    # [LLM] Exemplo numérico.
    mo.md(r"""
    ### Exemplo · De BASAL para BOLUS

    Em BASAL, com $(G,I,t)=(175,0,0)$ e $r=1$, nenhuma guarda está ativa.
    Um passo de Euler produz $(185,10,10)$. Agora $G_p=185-0{,}4\times10=181$,
    pelo que $G>180$ e $G_p\geq L_s$. A bomba passa imediatamente para BOLUS
    com $(185,10,0)$.

    Exigir $G\leq180$ também no destino do passo eliminaria a leitura que
    desencadeia a mudança de modo. É por isso que verificamos a urgência na origem.
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Tradução do autómato para FOTS.
    mo.md(r"""
    ## 2. Codificação do autómato como FOTS

    Construímos $\langle\mathsf X,\mathsf I,\mathsf T\rangle$ em pySMT e usamos
    Z3 para testar as fórmulas. A função `cria_modelo(P)` devolve, por esta ordem,
    as funções que criam um estado, definem a inicialização e relacionam dois estados.

    **Estado e inicialização.** Cada cópia $X_i=(m_i,G_i,I_i,t_i,r_i)$ tem um
    modo inteiro de 0 a 3 e quatro reais. O predicado inicial aplica os limites
    da alínea 1. Cada $r_i$ é livre em $[0,r_{\max}]$. Só o passo de Euler usa
    a entrada da origem. As constantes decimais são convertidas de texto em
    frações exatas antes de construir as fórmulas.

    **Transições.** Cada linha de `saltos` contém a guarda $g_j$ com o modo de
    origem, o destino e o próximo valor do relógio. Usamos as mesmas guardas
    para decidir quando o tempo pode avançar.

    $$\mathsf T(X,X')=\mathrm{Dom}(X)\land\mathrm{Dom}(X')\land
    \left(\mathrm{untimed}\lor\mathrm{timed}\right)$$

    Os saltos preservam $G$ e $I$. Um passo temporizado exige
    $\neg\bigvee_j g_j(X)$, mantém o modo e aplica Euler. O domínio restringe
    apenas o modo e a entrada. Os invariantes derivados na alínea 1 não são
    impostos como hipóteses.
    """)
    return


@app.function
def cria_modelo(P):
    # [LLM] R1 — constantes exatas e cópias indexadas do estado.
    d, a, b = (Fraction(P[k]) for k in ("Delta", "a", "b"))
    ub, uB, rmax, Ls, TB, TS = (Real(Fraction(P[k])) for k in
                               ("ub", "uB", "rmax", "Ls", "TB", "TS"))

    def estado(i):
        return {k: Symbol(f"{k}_{i}", INT if k == "m" else REAL)
                for k in ("m", "G", "I", "t", "r")}

    def dominio(X):
        return And(X["m"] >= BASAL, X["m"] <= ALARME,
                   X["r"] >= Real(0), X["r"] <= rmax)

    def init(X):
        return And(dominio(X), Equals(X["m"], BASAL), Equals(X["t"], Real(0)),
                   X["G"] >= Real(100), X["G"] <= Real(180),
                   X["I"] >= Real(0), X["I"] <= Real(20))

    def trans(X, Y):
        m, G, I, t, r = (X[k] for k in ("m", "G", "I", "t", "r"))
        basal, bolus, susp, alarme = (Equals(m, q) for q in MODOS)
        Gp = G - Real(a / b) * I

        # [LLM] Guarda de origem, modo de destino e relógio após o jump.
        saltos = [
            (And(basal, Gp < Ls), SUSP, Real(0)),
            (And(basal, G > Real(180), Gp >= Ls), BOLUS, Real(0)),
            (And(bolus, Gp < Ls), SUSP, Real(0)),
            (And(bolus, Or(t >= TB, G <= Real(140))), BASAL, t),
            (And(susp, G > Real(100), t >= TS), BASAL, t),
            (And(Not(alarme), Or(G < Real(50), G > Real(300))), ALARME, t),
            (alarme, ALARME, t),
        ]
        untimed = And(Equals(Y["G"], G), Equals(Y["I"], I),
                      Or(And(g, Equals(Y["m"], q), Equals(Y["t"], tempo))
                         for g, q, tempo in saltos))

        # [LLM] Urgência na origem e passo de Euler com o mesmo modo.
        u = Ite(basal, ub, Ite(bolus, uB, Real(0)))
        timed = And(Not(Or(g for g, _, _ in saltos)), Equals(Y["m"], m),
                    Equals(Y["G"], G + Real(d) * (r - Real(a) * I)),
                    Equals(Y["I"], I + Real(d) * (u - Real(b) * I)),
                    Equals(Y["t"], t + Real(d)))
        return And(dominio(X), dominio(Y), Or(untimed, timed))

    return estado, init, trans


@app.cell
def _():
    # [LLM] Parâmetros do enunciado. Os decimais são escritos como texto.
    P = dict(Delta=10, a="0.02", b="0.05", ub=1, uB=3, rmax="1.2",
             Ls=90, TB=30, TS=30)
    modelo = cria_modelo(P)
    return P, modelo


@app.cell
def _(modelo):
    # [LLM] Testes locais com sucessores calculados independentemente.
    _estado, _init, _trans = modelo
    _X, _Y = _estado(0), _estado(1)
    _T = _trans(_X, _Y)

    def _fixa(X, m, G, I, t):
        return And(Equals(X["m"], m), Equals(X["G"], Real(G)),
                   Equals(X["I"], Real(I)), Equals(X["t"], Real(t)))

    # Origem (m, G, I, t), entrada r e todos os destinos esperados.
    _casos = [
        ((BASAL, 175, 0, 0), 1, [(BASAL, 185, 10, 10)]),
        ((BASAL, 185, 10, 10), 0, [(BOLUS, 185, 10, 0)]),
        ((BASAL, 180, 0, 0), "1.2", [(BASAL, 192, 10, 10)]),
        ((BASAL, 98, 20, 10), 0, [(BASAL, 94, 20, 20)]),  # Gp = Ls
        ((BASAL, 97, 20, 10), 0, [(SUSP, 97, 20, 0)]),
        ((BOLUS, 170, 20, 20), 0, [(BOLUS, 166, 40, 30)]),
        ((BOLUS, 166, 40, 30), 0, [(BASAL, 166, 40, 30)]),
        ((BOLUS, 100, 30, 10), 0, [(SUSP, 100, 30, 0), (BASAL, 100, 30, 10)]),
        ((SUSP, 100, 10, 30), 0, [(SUSP, 98, 5, 40)]),
        ((SUSP, 101, 10, 30), 0, [(BASAL, 101, 10, 30)]),
        ((SUSP, 49, 10, 20), 0, [(ALARME, 49, 10, 20)]),
        ((ALARME, 49, 10, 20), 0, [(ALARME, 49, 10, 20)]),
    ]
    with Solver(name="z3") as _s:
        assert _s.is_sat(And(_init(_X), _fixa(_X, BASAL, 100, 20, 0)))
        assert not _s.is_sat(And(_init(_X), _X["G"] > Real(180)))
        assert _s.is_sat(And(_T, Equals(_X["r"], Real(0)), Equals(_Y["r"], Real(1))))
        assert not _s.is_sat(And(_T, Or(_X["r"] < Real(0), _Y["r"] > Real(Fraction("1.2")))))
        for _origem, _r, _destinos in _casos:
            _passo = And(_T, _fixa(_X, *_origem), Equals(_X["r"], Real(Fraction(_r))))
            _previstos = [_fixa(_Y, *_dest) for _dest in _destinos]
            for _destino in _previstos:
                assert _s.is_sat(And(_passo, _destino)), _origem
            assert not _s.is_sat(And(_passo, Not(Or(_previstos)))), _origem

    mo.md(f"**Testes locais.** Passaram as verificações da inicialização, da entrada "
          f"e os {len(_casos)} casos de transição. Em cada caso, o Z3 admitiu "
          "todos os destinos previstos e excluiu os restantes para $(m',G',I',t')$. "
          "O caso BOLUS com $G=100$ e $I=30$ admite tanto SUSP como BASAL.")
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Referências e registo das contribuições.
    mo.md(r"""
    **Referências.** Enunciado do TP4.1, «O sistema», R1 e «Notas técnicas»,
    e Capítulo 5, *Sistemas Híbridos*, exemplo do termóstato e `cap5_termostato_backend.py`.

    | Secção | Contributo da LLM |
    |---|---|
    | Alínea 1 | Redação, diagrama, dedução das condições e invariantes, exemplo e integração no Marimo. |
    | Alínea 2 | Formulação do FOTS, implementação em pySMT e testes locais com Z3. |

    **Diálogo utilizado (código complementar)** — [ligação a inserir]
    """)
    return


if __name__ == "__main__":
    app.run()
