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
    from pysmt.shortcuts import And, Equals, Implies, Int, Ite, Not, Or, Real, Solver, Symbol
    from pysmt.exceptions import SolverReturnedUnknownResultError  # [LLM] R2
    from pysmt.typing import INT, REAL
    MODOS = tuple(Int(i) for i in range(4))
    BASAL, BOLUS, SUSP, ALARME = MODOS


@app.cell(hide_code=True)
def _():
    # [LLM] Apresentação do modelo a partir do enunciado.
    mo.md(r"""
    # TP4 · Exercício 1 — Pâncreas artificial
    *Lógica Computacional · Versão 0.8*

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
    # [LLM] R2 — formulação e interpretação do BMC.
    mo.md(r"""
    ## 3. Segurança até 20 transições

    Verificamos separadamente $G\geq70$ e $m\neq\mathrm{ALARME}$. Para cada
    $k=0,\ldots,20$, procuramos um traço que termine numa violação de $P$.

    $$\mathsf I(X_0)\land\bigwedge_{i=0}^{k-1}\mathsf T(X_i,X_{i+1})
    \land\neg P(X_k)$$

    Em $k=0$ testamos apenas a inicialização. Cada salto e cada passo de Euler
    contam como uma transição. Com `push` e `pop`, o solver conserva o prefixo
    e testa temporariamente a negação de $P$. O primeiro `sat` dá um contraexemplo
    de comprimento mínimo. Só devolvemos `None` após todos os testes darem
    `unsat`. Um `unknown` interrompe a pesquisa com indicação de $k$.
    """)
    return


@app.function
def extrai_traco(s, X):
    # [LLM] Leitura exata do modelo do solver, comum ao BMC e à indução.
    return [{nome: s.get_value(v).constant_value() for nome, v in x.items()} for x in X]


@app.function
def bmc(modelo, prop, K):
    # [LLM] R2 — pesquisa incremental adaptada do termóstato.
    if K < 0:
        raise ValueError("O limite deve ser não negativo.")
    estado, init, trans = modelo
    X = [estado(0)]
    with Solver(name="z3") as s:
        s.add_assertion(init(X[0]))
        for k in range(K + 1):
            s.push()
            s.add_assertion(Not(prop(X[k])))
            try:
                sat = s.solve()
            except SolverReturnedUnknownResultError as erro:
                raise RuntimeError(f"BMC inconclusivo (unknown) em k={k}") from erro
            if sat:
                return k, extrai_traco(s, X)
            s.pop()
            if k < K:
                X.append(estado(k + 1))
                s.add_assertion(trans(X[k], X[k + 1]))
    return None


@app.function
def valida_traco(traco, P, *, exigir_init=True):
    # [LLM] Verificação aritmética exata, sem consultar o solver.
    if not traco:
        return False
    basal, bolus, susp, alarme = range(4)
    d, a, b, ub, uB, rmax, Ls, TB, TS = (
        Fraction(P[k]) for k in ("Delta", "a", "b", "ub", "uB", "rmax", "Ls", "TB", "TS"))
    x = traco[0]
    if exigir_init and not (x["m"] == basal and x["t"] == 0 and
                            100 <= x["G"] <= 180 and 0 <= x["I"] <= 20):
        return False
    if any(x["m"] not in range(4) or not 0 <= x["r"] <= rmax for x in traco):
        return False

    for x, y in zip(traco, traco[1:]):
        m, G, I, t, r = (x[k] for k in ("m", "G", "I", "t", "r"))
        gp = G - a / b * I
        saltos = set()  # Pares admissíveis (modo seguinte, relógio seguinte).
        if m == alarme or G < 50 or G > 300:
            saltos.add((alarme, t))
        if m in (basal, bolus) and gp < Ls:
            saltos.add((susp, 0))
        if m == basal and G > 180 and gp >= Ls:
            saltos.add((bolus, 0))
        if m == bolus and (t >= TB or G <= 140):
            saltos.add((basal, t))
        if m == susp and G > 100 and t >= TS:
            saltos.add((basal, t))

        if saltos:  # Urgência. O tempo não pode avançar.
            if (y["m"], y["t"]) not in saltos or y["G"] != G or y["I"] != I:
                return False
        else:
            u = (ub, uB, 0)[m]
            esperado = (m, G + d * (r - a * I), I + d * (u - b * I), t + d)
            if (y["m"], y["G"], y["I"], y["t"]) != esperado:
                return False
    return True


@app.function
def tabela_traco(traco, *, tempo=False, gp=None):
    # [LLM] Só os avanços positivos de t contribuem para o tempo físico.
    nomes = ("BASAL", "BOLUS", "SUSP", "ALARME")
    colunas = ["k", "Modo", "G", "I", "t", "r"]
    if gp is not None:
        colunas.append("Gp")
    if tempo:
        colunas.append("Tempo (min)")
    linhas = ["| " + " | ".join(colunas) + " |", "|---" * len(colunas) + "|"]
    minutos = 0
    for i, x in enumerate(traco):
        valores = [i, nomes[x["m"]], x["G"], x["I"], x["t"], x["r"]]
        if gp is not None:
            # Na alínea 6 as frações podem ser longas. Só a apresentação é arredondada.
            valores[2:] = [f"{float(v):.3f}".replace(".", ",") for v in (*valores[2:], gp[i])]
        if tempo:
            if i:
                minutos += max(0, x["t"] - traco[i-1]["t"])
            valores.append(minutos)
        linhas.append("| " + " | ".join(map(str, valores)) + " |")
    return mo.md("\n".join(linhas))


@app.cell
def _(P, modelo):
    # [LLM] Duas pesquisas distintas com o mesmo FOTS.
    K = 20
    hipoglicemia = bmc(modelo, lambda x: x["G"] >= Real(70), K)
    alarme = bmc(modelo, lambda x: Not(Equals(x["m"], ALARME)), K)
    _saida = []
    for _nome, _resultado in [("G ≥ 70", hipoglicemia), ("Modo ≠ ALARME", alarme)]:
        if _resultado is None:
            _saida.append(mo.md(f"**{_nome}** — unsat para todos os comprimentos de 0 a {K}."))
        else:
            _k, _traco = _resultado
            assert valida_traco(_traco, P)
            _saida.extend([mo.md(f"**{_nome}** — primeira violação em k = {_k}."), tabela_traco(_traco)])
    if hipoglicemia is None and alarme is None:
        _saida.append(mo.md(f"Nos traços com até {K} transições, a glicose nunca desce "
                            "abaixo de 70 e ALARME é inalcançável. Para traços mais longos "
                            "a questão fica em aberto, motivando a prova por indução."))
    mo.vstack(_saida)
    return K, alarme, hipoglicemia


@app.cell
def _(P, modelo):
    # [LLM] Teste positivo e rejeição de um avanço temporal indevido.
    _k, _traco = bmc(modelo, lambda x: Not(Equals(x["m"], BOLUS)), 2)
    assert _k == 2 and len(_traco) == 3 and _traco[-1]["m"] == BOLUS.constant_value()
    assert valida_traco(_traco, P)
    _x = _traco[1]
    _d, _a, _b, _u = (Fraction(P[k]) for k in ("Delta", "a", "b", "ub"))
    _ilegal = dict(_x, G=_x["G"] + _d * (_x["r"] - _a * _x["I"]),
                   I=_x["I"] + _d * (_u - _b * _x["I"]), t=_x["t"] + _d)
    assert not valida_traco(_traco[:2] + [_ilegal], P)
    mo.vstack([
        mo.md("### Teste do BMC e da urgência\n"
              "Para obter um traço, testámos a afirmação auxiliar «BOLUS é inalcançável». "
              f"A primeira violação ocorre em $k={_k}$."),
        tabela_traco(_traco),
        mo.md("A primeira transição é um passo de Euler em BASAL. A segunda é um salto "
              "instantâneo para BOLUS. As duas transições representam apenas dez minutos "
              "de tempo físico, apesar de o relógio voltar a zero. O validador aceitou o traço. "
              "Ao substituir esse salto por mais um passo de Euler em BASAL, "
              "o validador rejeitou o traço. Apenas os passos temporizados usam $r$.")
    ])
    return


@app.cell(hide_code=True)
def _():
    # [LLM] R3 — generalização da indução simples do termóstato.
    mo.md(r"""
    ## 4. Segurança para qualquer número de transições

    ### 4.1. Tentativa de indução direta sobre $P(X)\equiv G\geq70$

    O BMC da alínea 3 só considera traços iniciados em $\mathsf I$ e
    limitados a 20 transições. Para eliminar esse limite, tentamos provar
    que, após **$k$ estados consecutivos** com $P$, o estado seguinte também
    satisfaz $P$. Procuramos refutar duas obrigações.

    **Base.** Reutilizamos o BMC até $k-1$ transições. Para cada $0\leq j<k$
    procuramos uma violação a partir de um estado inicial.

    $$\mathsf I(X_0)\land\bigwedge_{i=0}^{j-1}\mathsf T(X_i,X_{i+1})
    \land\neg P(X_j)$$

    **Passo indutivo.** Partimos de um estado arbitrário. Assumimos $P$
    nos primeiros $k$ estados e procuramos uma violação no seguinte.

    $$\left(\bigwedge_{i=0}^{k-1}
    \left(P(X_i)\land\mathsf T(X_i,X_{i+1})\right)\right)\land\neg P(X_k)$$

    A prova exige `unsat` na base e no passo. Usamos $k=1$ para reproduzir
    a indução simples do termóstato e $k=2$ para testar se acrescentar
    um estado à hipótese é suficiente.
    """)
    return


@app.function
def k_inducao(modelo, prop, k):
    # [LLM] R3 — resultados das consultas de refutação e traço do passo.
    if k < 1:
        raise ValueError("A indução requer pelo menos uma hipótese.")
    base = "unsat" if bmc(modelo, prop, k - 1) is None else "sat"
    estado, _, trans = modelo
    X = [estado(i) for i in range(k + 1)]
    with Solver(name="z3") as s:
        for i in range(k):
            s.add_assertion(prop(X[i]))
            s.add_assertion(trans(X[i], X[i + 1]))
        s.add_assertion(Not(prop(X[k])))
        try:
            if s.solve():
                return base, "sat", extrai_traco(s, X)
        except SolverReturnedUnknownResultError as erro:
            raise RuntimeError(f"Passo indutivo inconclusivo (unknown) em k={k}") from erro
    return base, "unsat", None


@app.cell
def _(P, modelo):
    # [LLM] Validação numérica das hipóteses, transições e violação final.
    _linhas = ["| k | Base | Passo indutivo |", "|---|---|---|"]
    _exemplos = []
    for _k in (1, 2):
        _base, _passo, _traco = k_inducao(modelo, lambda x: x["G"] >= Real(70), _k)
        _linhas.append(f"| {_k} | {_base} | {_passo} |")
        if _passo == "sat":
            assert len(_traco) == _k + 1 and valida_traco(_traco, P, exigir_init=False)
            assert all(x["G"] >= 70 for x in _traco[:-1]) and _traco[-1]["G"] < 70
            _exemplos.extend([mo.md(f"**Contraexemplo do passo para $k={_k}$**"),
                              tabela_traco(_traco)])
            if _k == 1:
                _x, _y = _traco
                _exemplos.append(mo.md(
                    f"Em SUSP, a infusão é zero, mas ainda há {_x['I']} U de insulina ativa. "
                    f"Com $r={_x['r']}$, em {P['Delta']} minutos a glicose passa de "
                    f"{_x['G']} para {_y['G']} mg/dL e a insulina desce para {_y['I']} U. "
                    "O estado de partida satisfaz a hipótese, mas não é inicial, pois a bomba "
                    "teria de começar em BASAL."))
    mo.vstack([mo.md("\n".join(_linhas)), *_exemplos])
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alcance dos resultados da tentativa direta.
    mo.md(r"""
    **Porque falha o passo?** A condição $G\geq70$ não relaciona a glicose
    atual com a insulina que ainda vai atuar. Mesmo com a bomba suspensa,
    essa insulina pode fazer descer a glicose abaixo do limiar.

    Nos dois casos, a base passa e o passo falha. O validador confirma as
    transições, a urgência, as hipóteses e a violação final, sem exigir
    $\mathsf I(X_0)$. Estes segmentos não demonstram que o controlador
    consiga atingir os estados de partida a partir da inicialização.
    A tentativa falhou para $k=1$ e $k=2$. Nada concluímos sobre outros $k$.
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] R3 — evolução de Gp e origem dos limites.
    mo.md(r"""
    ### 4.2. Invariante indutivo para as duas propriedades

    A glicose prevista inclui o efeito da insulina ativa. Seguindo a pista do
    enunciado, substituímos as equações de Euler em $G_p'=G'-\frac ab I'$.

    $$
    \begin{aligned}
    G_p' &= G+\Delta(r-aI)-\frac ab\left(I+\Delta(u-bI)\right)\\
         &= G-\frac ab I+\Delta r-\Delta aI-\Delta\frac ab u+\Delta aI\\
         &= G_p+\Delta\left(r-\frac ab u\right).
    \end{aligned}
    $$

    Os termos em $\Delta aI$ anulam-se. Com $0\leq r\leq1{,}2$, basta conhecer
    o modo para limitar a variação em cada passo.

    | Transição | $G_p'-G_p$ | Variação possível |
    |---|---|---|
    | BASAL | $10r-4$ | $[-4,8]$ |
    | BOLUS | $10r-12$ | $[-12,0]$ |
    | SUSP | $10r$ | $[0,12]$ |
    | Salto discreto | $0$ | $G$ e $I$ mantêm-se |

    **Insulina ativa.** Como $0\leq u\leq3$, temos $0\leq I'\leq0{,}5I+30$
    para $I\geq0$. O limite $I\leq60$ preserva-se porque $0{,}5\times60+30=60$.
    Assim, $G_p\leq G=G_p+0{,}4I\leq G_p+24$.

    **Limite inferior.** Em BASAL e BOLUS só pode decorrer tempo se $G_p\geq90$.
    A maior descida possível é 12, em BOLUS. Logo, $G_p'\geq90-12=78$.
    Em SUSP, $G_p$ nunca diminui. Basta, portanto, conservar $G_p\geq70$.

    **Limite superior.** Antes de um passo em BASAL, $G_p\leq G\leq180$,
    pois uma leitura mais alta obrigaria a um salto. Assim, $G_p'\leq180+8=188$.
    Em BOLUS, $G_p$ nunca aumenta. Falta justificar este limite em SUSP.
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Condição temporal de SUSP e prova de preservação.
    mo.md(r"""
    **Porquê relacionar a suspensão com o relógio?** Em SUSP, com $G_p=188$,
    $I=0$, $t=0$ e $r=1{,}2$, um passo daria $G_p'=200$. Os limites anteriores
    admitem esse estado, embora a entrada em SUSP exija $G_p<90$ e reponha
    $t=0$. Como $G_p$ cresce no máximo $1{,}2$ por minuto, conservamos a condição

    $$G_p\leq90+1{,}2t \quad\Longrightarrow\quad
      G_p'\leq90+1{,}2t+1{,}2\Delta=90+1{,}2t'.$$

    Pela urgência, só podemos avançar em SUSP se $G\leq100$ ou $t<30$.

    - Se $G\leq100$, então $G_p'\leq100+12=112$.
    - Se $t<30$, então $G_p'<90+1{,}2\times30+12=138$.

    Ambos os casos preservam $G_p\leq188$. Reunimos as condições no invariante

    $$
    \begin{aligned}
    \mathrm{Inv}(X)\equiv{}& 0\leq I\leq60\ \land\ 70\leq G_p\leq188\\
    &{}\land m\neq\mathrm{ALARME}\\
    &{}\land(m=\mathrm{SUSP}\Rightarrow G_p\leq90+1{,}2t).
    \end{aligned}
    $$

    **Inicialização.** Em BASAL, $0\leq I\leq20$ e
    $100-0{,}4\times20=92\leq G_p\leq180$. A condição de SUSP não se aplica.

    **Preservação e segurança.** Os passos de Euler preservam os limites acima
    e mantêm o modo. Os saltos preservam $G$ e $I$, e cada entrada em SUSP
    estabelece a condição do relógio. Como $70\leq G\leq188+24=212$,
    a guarda $G<50\lor G>300$ é falsa. Incluímos $m\neq\mathrm{ALARME}$ para
    excluir estados que já estão em ALARME. A prova evita circularidade
    ao verificar que começamos em BASAL e que nenhum salto a partir de
    um estado que satisfaz o invariante pode entrar em ALARME.
    """)
    return


@app.function
def cria_invariante(P):
    # [LLM] R3 — limites deduzidos para os parâmetros originais.
    d, a, b, ub, uB, rmax, Ls = (
        Fraction(P[k]) for k in ("Delta", "a", "b", "ub", "uB", "rmax", "Ls"))
    Imax = uB / b
    Gpmax = 180 + d * (rmax - (a / b) * ub)

    def inv(X):
        Gp = X["G"] - Real(a / b) * X["I"]
        return And(X["I"] >= Real(0), X["I"] <= Real(Imax),
                   Gp >= Real(70), Gp <= Real(Gpmax), Not(Equals(X["m"], ALARME)),
                   Implies(Equals(X["m"], SUSP), Gp <= Real(Ls) + Real(rmax) * X["t"]))
    return inv


@app.function
def e_invariante(modelo, inv):
    # [LLM] R3 — procurar uma refutação de cada obrigação, em separado.
    estado, init, trans = modelo
    X, Y = estado(0), estado(1)
    consultas = {
        "Inicialização": And(init(X), Not(inv(X))),
        "Preservação": And(inv(X), trans(X, Y), Not(inv(Y))),
        "Implicação de G ≥ 70": And(inv(X), X["G"] < Real(70)),
        "Implicação de modo ≠ ALARME": And(inv(X), Equals(X["m"], ALARME)),
    }
    resultados = {}
    for nome, formula in consultas.items():
        with Solver(name="z3") as s:
            s.add_assertion(formula)
            try:
                resultados[nome] = "sat" if s.solve() else "unsat"
            except SolverReturnedUnknownResultError:
                resultados[nome] = "unknown"
    return resultados


@app.cell
def _(P, modelo):
    # [LLM] Resultados das quatro consultas para o mesmo invariante.
    inv = cria_invariante(P)
    provas = e_invariante(modelo, inv)
    _linhas = ["| Obrigação | Pesquisa de contraexemplo |", "|---|---|"]
    _linhas.extend(f"| {nome} | {res} |" for nome, res in provas.items())
    if "sat" in provas.values():
        _conclusao = "Existe uma refutação de pelo menos uma obrigação. A prova falhou."
    elif "unknown" in provas.values():
        _conclusao = "Pelo menos uma consulta foi inconclusiva. A prova ficou em aberto."
    else:
        _conclusao = ("Todas as refutações deram **unsat**. Por indução, em qualquer "
                      "estado alcançável, $G ≥ 70$ e o modo ALARME é inalcançável, "
                      "sem limite no número de transições.")
    mo.md("\n".join(_linhas) + "\n\n" + _conclusao)
    return inv, provas


@app.cell(hide_code=True)
def _():
    # [LLM] R4 — condição de permanência e critério de paragem.
    mo.md(r"""
    ## 5. Vivacidade limitada após uma refeição

    Partimos de BOLUS com $(G,I,t)=(210,0,0)$ e limitamos cada entrada a
    $0\leq r_i\leq0{,}5$. Mantemos a relação de transição da alínea 2.
    Procuramos o maior $k$ para o qual existe um traço que satisfaz

    $$\mathsf I_{\rm ref}(X_0)\land
      \bigwedge_{i=0}^{k-1}\mathsf T(X_i,X_{i+1})\land
      \bigwedge_{i=0}^{k}(G_i>180).$$

    No BMC da alínea 3 testávamos uma violação no último estado. Agora
    conservamos $G>180$ em **todos** os estados do prefixo e testamos a
    leitura seguinte sem fixar os valores de $r$. Ao primeiro `unsat`,
    nenhum traço mais longo é possível, pois teria de conter esse prefixo.
    Retiramos só a última condição $G>180$ para obter, na mesma execução,
    o prefixo máximo e a primeira leitura de recuperação.
    """)
    return


@app.function
def vivacidade_limitada(P5):
    # [LLM] R4 — reutilizar a transição do FOTS com a inicialização pós-refeição.
    estado, _, trans = cria_modelo(P5)
    X = [estado(0)]
    x = X[0]
    with Solver(name="z3") as s:
        s.add_assertion(And(Equals(x["m"], BOLUS), Equals(x["G"], Real(210)),
                            Equals(x["I"], Real(0)), Equals(x["t"], Real(0))))
        try:
            while True:
                s.add_assertion(X[-1]["G"] > Real(180))
                X.append(estado(len(X)))
                s.add_assertion(trans(X[-2], X[-1]))
                s.push()
                s.add_assertion(X[-1]["G"] > Real(180))
                continua = s.solve()
                s.pop()
                if not continua:
                    break
            # Só retiramos G > 180 na última leitura, conservando a transição.
            if not s.solve():
                raise RuntimeError("Não existe uma leitura seguinte para o prefixo.")
            completo = extrai_traco(s, X)
        except SolverReturnedUnknownResultError as erro:
            raise RuntimeError(f"Pesquisa inconclusiva (unknown) em k={len(X)-1}") from erro
    traco = completo[:-1]
    n = sum(y["t"] > x["t"] for x, y in zip(traco, traco[1:]))
    return len(traco) - 1, n, traco, completo[-1]


@app.cell
def _(P):
    # [LLM] Validação independente do cenário, incluindo a leitura de recuperação.
    P5 = dict(P, rmax="0.5")
    k5, n5, traco5, recuperacao = vivacidade_limitada(P5)
    _x = traco5[0]
    assert (_x["m"], _x["G"], _x["I"], _x["t"]) == (1, 210, 0, 0)
    assert valida_traco(traco5 + [recuperacao], P5, exigir_init=False)
    assert all(x["G"] > 180 for x in traco5) and recuperacao["G"] <= 180
    assert recuperacao["t"] == traco5[-1]["t"] + P5["Delta"]
    _min = n5 * P5["Delta"]
    mo.vstack([
        mo.md(f"### Traço máximo acima de 180 mg/dL\n"
              f"**{k5} transições** ({len(traco5)} estados), das quais **{n5} temporizadas**. "
              f"A pesquisa deu `sat` para $k={k5}$ e `unsat` para $k={k5+1}$."),
        tabela_traco(traco5, tempo=True),
        mo.md(f"**Última leitura acima de 180** aos {_min} min, com $G={traco5[-1]['G']}$. "
              f"**Primeira leitura de recuperação** aos {_min + P5['Delta']} min, "
              f"com $G={recuperacao['G']}$. Esta última leitura fica fora da tabela. "
              "A entrada da última linha é usada no passo que conduz à recuperação.")
    ])
    return P5, k5, n5, recuperacao, traco5


@app.cell(hide_code=True)
def _():
    # [LLM] Justificação do máximo em tempo físico, independente do comprimento.
    mo.md(r"""
    ### Porque é este o pior caso em minutos?

    O limite $I\leq60$ mantém-se, pois $I$ começa em zero e a dinâmica é a mesma.
    Enquanto $G>180$, temos $G_p=G-0{,}4I>156$, o que exclui a suspensão.
    Em BASAL, a guarda de entrada em BOLUS está então ativa. Assim, o tempo
    só avança em BOLUS, onde $G_p'-G_p=10r-12\leq-7$. Como $G_p$ começa
    em 210 e os saltos o preservam, $G\leq210+24=234$, excluindo o alarme.

    Aos 30 e aos 60 minutos, o fim de BOLUS obriga a passar para BASAL.
    A glicose ainda elevada força o regresso imediato a BOLUS, com reset
    de $t$. Estes quatro saltos não consomem tempo. Contamos um passo
    temporizado sempre que $t'>t$.

    Após $n$ passos temporizados, $G\leq210-7n+24$. Com oito passos,
    $G\leq178$. Logo, nenhum traço pode manter $G>180$ na oitava leitura
    após a refeição. O traço apresentado atinge sete passos, provando o máximo.
    A amostragem só permite situar a passagem pelo limiar entre as duas leituras.
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] R5 — experiência com o limiar de suspensão reduzido.
    mo.md(r"""
    ## 6. Suspensão com $L_s=72$

    Retomamos a inicialização em BASAL e $0\leq r\leq1{,}2$. Alteramos apenas
    $L_s$ no controlador e testamos o **mesmo invariante** da alínea 4,
    incluindo a condição $G_p\leq90+1{,}2t$ em SUSP.
    """)
    return


@app.cell
def _(K, P, inv, provas):
    # [LLM] Comparação das consultas de refutação e validação independente do erro.
    P6 = dict(P, Ls=72)
    modelo6 = cria_modelo(P6)
    provas6 = e_invariante(modelo6, inv)
    if "unknown" in provas6.values():
        raise RuntimeError(f"Verificação inconclusiva do invariante. {provas6}")
    assert provas6["Preservação"] == "sat"
    _linhas = ["| Obrigação | Ls = 90 | Ls = 72 |", "|---|---|---|"]
    _linhas.extend(f"| {nome} | {provas[nome]} | {res} |" for nome, res in provas6.items())

    _erro = bmc(modelo6, lambda x: x["G"] >= Real(70), K)
    assert _erro is not None, f"Sem violação até {K} transições."
    k6, traco6 = _erro
    assert len(traco6) == k6 + 1 and valida_traco(traco6, P6)
    assert all(x["G"] >= 70 for x in traco6[:-1]) and traco6[-1]["G"] < 70
    _c = Fraction(P6["a"]) / Fraction(P6["b"])
    _gp = [x["G"] - _c * x["I"] for x in traco6]
    _j = next(i for i, g in enumerate(_gp) if g < P6["Ls"])
    _s = next(i for i, x in enumerate(traco6) if x["m"] == SUSP.constant_value())
    _fim = traco6[-1]

    def _valor(v):
        return f"{float(v):.3f}".replace(".", ",")

    mo.vstack([
        mo.md("\n".join(_linhas)),
        mo.md("A preservação falha. Um estado que satisfaz o invariante pode ter um "
              "sucessor que o viola. Esse estado poderia ser inalcançável. Para demonstrar "
              "a hipoglicemia, o BMC procura um traço que comece na inicialização."),
        mo.md(f"### Primeira violação em $k={k6}$\n"
              f"O BMC deu `unsat` de 0 a {k6-1} transições e `sat` em {k6}. "
              "Os valores são arredondados a três casas apenas na apresentação."),
        tabela_traco(traco6, tempo=True, gp=_gp),
        mo.md(f"Em $k={_j}$, $G_p$ passa de {_valor(_gp[_j-1])} para {_valor(_gp[_j])}, abaixo de "
              f"{P6['Ls']}. A glicose atual ainda é {_valor(traco6[_j]['G'])}. "
              f"Em $k={_s}$ a bomba entra em SUSP e reinicia o relógio no mesmo instante. "
              f"A infusão cessa, mas restam {_valor(traco6[_s]['I'])} U de insulina ativa. "
              f"Enquanto a insulina desce para {_valor(_fim['I'])} U, a glicose cai para "
              f"{_valor(_fim['G'])} mg/dL, abaixo de 70.")
    ])
    return P6, k6, modelo6, provas6, traco6


@app.cell(hide_code=True)
def _():
    # [LLM] R5 — margem suficiente para o passo de Euler mais desfavorável.
    mo.md(r"""
    ### Que margem deve deixar o controlador?

    Pela urgência, um passo com infusão só começa com $G_p\geq L_s$.
    Para $r\geq0$, $0\leq u\leq u_B$, $a\geq0$ e $b,\Delta>0$, a maior
    descida por passo ocorre com entrada nula e infusão máxima.

    $$G_p'=G_p+\Delta\left(r-\frac ab u\right)
      \geq L_s-\Delta\frac ab u_B.$$

    Em SUSP, $G_p$ não diminui e os saltos preservam-no. Partindo de
    $G_p\geq70$ e $I\geq0$, basta reservar acima de 70 a margem correspondente
    à dose máxima $\Delta u_B$ multiplicada pelo fator $a/b$.

    $$\boxed{L_s\geq70+\Delta\frac ab u_B}$$

    Com $0<\Delta b\leq1$, a atualização $I'=(1-\Delta b)I+\Delta u$
    preserva $I\geq0$. Logo, $G=G_p+(a/b)I\geq G_p\geq70$.

    Aqui, a margem é $10\times0{,}4\times3=12$ mg/dL. **82 mg/dL é suficiente**.
    O cálculo admite um passo em BOLUS mesmo junto do limiar, sem demonstrar
    que esse estado seja alcançável. Por isso, não determina o mínimo seguro.
    Com 72, até um passo em BASAL pode fazer $G_p$ descer de 72 para 68.

    A relação garante a ausência de hipoglicemia e exclui o alarme por
    $G<50$. Para excluir $G>300$ precisamos também do limite superior.
    Mantendo os restantes parâmetros originais e $82\leq L_s\leq90$,
    toda a entrada em SUSP continua a ocorrer com $G_p<90$. Assim, a prova
    da alínea 4 mantém $G\leq212$ e exclui também a entrada em ALARME.
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Referências e registo das contribuições.
    mo.md(r"""
    **Referências.** Enunciado do TP4.1, «O sistema», R1–R5, «Como testar/validar» e «Notas técnicas»,
    e Capítulo 5, *Sistemas Híbridos*, exemplo do termóstato e `cap5_termostato_backend.py`.

    | Secção | Contributo da LLM |
    |---|---|
    | Alínea 1 | Redação, diagrama, dedução das condições e invariantes, exemplo e integração no Marimo. |
    | Alínea 2 | Formulação do FOTS, implementação em pySMT e testes locais com Z3. |
    | Alínea 3 | BMC incremental, validação numérica, apresentação dos traços e interpretação dos resultados. |
    | Alínea 4.1 | Formulação e implementação da indução direta, validação e interpretação dos contraexemplos. |
    | Alínea 4.2 | Dedução do invariante, prova por modo e verificação das obrigações em pySMT. |
    | Alínea 5 | Pesquisa incremental, validação, tempo acumulado e demonstração do máximo. |
    | Alínea 6 | Verificação com limiar reduzido, interpretação do traço e dedução da condição suficiente. |

    **Diálogo utilizado (código complementar)** — [ligação a inserir]
    """)
    return


if __name__ == "__main__":
    app.run()
