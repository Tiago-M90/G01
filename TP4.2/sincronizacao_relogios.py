# /// script
# dependencies = ["marimo", "pysmt", "z3-solver"]
# requires-python = ">=3.14"
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")

with app.setup:
    import marimo as mo


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section>
    <h1>Sincronização de relógios numa rede de sensores</h1>
    <p>O mestre difunde o tempo de referência T, que avança à taxa 1, a cada P unidades de tempo. Os sensores corrigem os relógios quando recebem a mensagem. Pretendemos saber se, enquanto ambos estão em SINC, a diferença entre as suas leituras se mantém dentro de uma tolerância δ.</p>
    <h2>1. Autómatos híbridos e composição</h2>
    <p>Usamos P = 10, ρ = 0,01, d<sub>min</sub> = 0,1, d<sub>max</sub> = 0,5 e K = 3. Inicialmente, todos os relógios, desvios e contadores valem zero. A seta de entrada indica o modo inicial.</p>
    <p>Em cada modo indicamos o <i>flow</i> e as restrições de permanência. Nas setas, cada <i>jump</i> tem um evento, uma eventual guarda entre parênteses retos e as atualizações após a barra. Os saltos são instantâneos. Cada variável omitida conserva o seu valor.</p>
    </section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section><h3>1.1. Mestre</h3><p>O único modo mede em x o tempo desde o último envio. Ao atingir P, o tempo só pode voltar a avançar depois do envio.</p><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Autómato do mestre" viewBox="0 0 760 157" style="width:100%;display:block;background:white;break-inside:avoid">
    <defs><marker id="seta-mestre" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#204766"/></marker></defs>
    <g text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="17" fill="#133650">
    <rect x="290" y="74" width="180" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="380" y="103" font-weight="bold">MESTRE</text><text x="380" y="129">ẋ = 1,   x ≤ P</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-mestre)" d="M207 111H290"/><text x="238" y="99">x = 0</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-mestre)" d="M325 74V57Q325 40 342 40H418Q435 40 435 57V74"/>
    <text x="380" y="26">envia [x = P] / x := 0</text>
    </g></svg></section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section><h3>1.2. Canal</h3><p>O temporizador y fica parado em LIVRE. Em TRÂNSITO mede a idade da mensagem. A guarda da entrega e o invariante do modo delimitam o atraso admissível.</p><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Autómato do canal" viewBox="0 0 760 180" style="width:100%;display:block;background:white;break-inside:avoid">
    <defs><marker id="seta-canal" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#204766"/></marker></defs>
    <g text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="17" fill="#133650">
    <rect x="81" y="47" width="156" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="159" y="76" font-weight="bold">LIVRE</text><text x="159" y="102">ẏ = 0</text><rect x="522" y="47" width="212" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="628" y="76" font-weight="bold">TRÂNSITO</text><text x="628" y="102">ẏ = 1,   y ≤ d_max</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-canal)" d="M12 84H81"/><text x="41" y="70">y = 0</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-canal)" d="M237 66H522"/><text x="380" y="50">envia / y := 0</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-canal)" d="M522 104H237"/><text x="380" y="133">entrega [y ≥ d_min]</text>
    </g></svg></section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section><h3>1.3. Sensor genérico, i ∈ {1, 2}</h3>
    <p>Cada instância tem modo próprio, contador inteiro fᵢ ≥ 0 e desvio real eᵢ = cᵢ − T. Em ambos os modos, <b>−ρ ≤ ėᵢ ≤ ρ</b> e fᵢ permanece constante durante a passagem do tempo. Como c₁ − c₂ = e₁ − e₂, a mudança de variáveis preserva a comparação dos relógios.</p>
    <p>Todas as setas entre modos e todos os ciclos têm o rótulo <b>entrega</b>. R e L distinguem os dois resultados locais desse mesmo evento.</p><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Autómato do sensor" viewBox="0 0 760 260" style="width:100%;display:block;background:white;break-inside:avoid">
    <defs><marker id="seta-sensor" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#204766"/></marker></defs>
    <g text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="17" fill="#133650">
    <rect x="75" y="99" width="180" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="165" y="128" font-weight="bold">SINC</text><text x="165" y="154">0 ≤ fᵢ < K</text><rect x="512" y="99" width="180" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="602" y="128" font-weight="bold">DESSINC</text><text x="602" y="154">fᵢ ≥ K</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M10 136H75"/>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M115 99V76Q115 55 136 55H194Q215 55 215 76V99"/>
    <text x="165" y="39">L [fᵢ + 1 &lt; K]</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M552 99V76Q552 55 573 55H631Q652 55 652 76V99"/>
    <text x="602" y="39">L</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M255 118H512"/><text x="384" y="103">L [fᵢ + 1 = K]</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M512 155H255"/><text x="384" y="180">R</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M215 173V198Q215 216 197 216H133Q115 216 115 198V173"/>
    <text x="165" y="242">R</text>
    </g></svg>
    <p><b>R · Recebe.</b> eᵢ′ = d<sub>min</sub> − y e fᵢ′ = 0. O sensor passa a SINC. Usa-se y antes do salto, pois o carimbo é T − y e a correção acrescenta d<sub>min</sub>.</p>
    <p><b>L · Perde.</b> eᵢ′ = eᵢ e fᵢ′ = fᵢ + 1. A terceira perda leva de 2 para 3 e suspende a recolha. Perdas posteriores continuam a incrementar o contador em DESSINC até uma receção.</p></section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section><h3>1.4. Composição paralela por rótulos</h3>
    <p><b>H = Mestre ∥ Canal ∥ Sensor₁ ∥ Sensor₂.</b> Para cada rótulo a, seja A(a) o conjunto dos participantes. Se Xⱼ reúne o modo e as variáveis locais de j, o passo global satisfaz</p>
    <div style="text-align:center;font-size:1.08em">Jₐ = (⋀<sub>j ∈ A(a)</sub> Jⱼ,ₐ) ∧ (⋀<sub>j ∉ A(a)</sub> Xⱼ′ = Xⱼ).</div>
    <p>Cada passo escolhe um só rótulo. Todas as relações locais participantes têm de ser satisfeitas em simultâneo.</p>
    <ul>
    <li><b>envia</b> sincroniza mestre e canal. Ambos reiniciam os respetivos temporizadores. Os sensores preservam modo, desvio e contador.</li>
    <li><b>entrega</b> sincroniza canal e sensores. O canal fornece o mesmo atraso y às duas instâncias. Cada uma escolhe R ou L, permitindo RR, RL, LR e LL. O mestre mantém x.</li>
    <li><b>tempo(τ)</b> faz avançar os quatro componentes pela mesma duração τ &gt; 0, respeitando os <i>flows</i> e invariantes durante todo o intervalo. Os modos não mudam e as derivas são independentes.</li>
    </ul>
    <small>Fontes · Enunciado do TP4, exercício 2, e Capítulo 5 — Sistemas Híbridos. Formulação e diagramas elaborados com auxílio de LLM.</small></section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 2 — formulação do sistema de transição.
    mo.md(r"""
    ## 2. Codificação como FOTS (R1)

    Representamos o sistema por $S=\langle\mathsf X,\mathsf I,\mathsf T\rangle$
    em pySMT, usando Z3 para resolver as fórmulas.

    | Tipo | Variáveis de estado | Significado |
    |---|---|---|
    | Real | $x,y,e_1,e_2$ | Temporizadores e desvios dos sensores |
    | Inteiro | $f_1,f_2$ | Contadores de perdas, sem saturação |
    | Booleano | $q,s_1,s_2$ | TRÂNSITO e SINC quando verdadeiros |
    | Inteiro | $a$ | Rótulo do passo que conduziu ao estado |
    | Real | $\tau$ | Duração desse passo |
    | Booleano | $r_1,r_2$ | Receções nesse passo |

    Os identificadores de $a$ são 0 (início), 1 (envia), 2 (entrega)
    e 3 (tempo). O rótulo, a duração e as escolhas são informação
    global associada ao estado de destino. Em passos discretos $\tau'=0$;
    fora das entregas, $r_1'=r_2'=\bot$ (sem significado de perda).
    Nas entregas, cada escolha é livre e verdadeira significa receção.

    Inicialmente os temporizadores, desvios e contadores são nulos,
    $q=\bot$, $s_1=s_2=\top$, $a=0$, $\tau=0$ e $r_1=r_2=\bot$.

    Definimos o domínio dos estados físicos por

    $$
    D(\mathsf X) \equiv
    0\le x\le P\land y\ge 0\land(q\Rightarrow y\le d_{max})
    \land\bigwedge_{i=1}^{2}
    (f_i\ge0\land(s_i\leftrightarrow f_i<K)).
    $$

    Nos passos temporais, $\tau'>0$, $x'=x+\tau'$ e
    $y'=y+\tau'$ em TRÂNSITO, ou $y'=y$ em LIVRE.
    Os modos e contadores mantêm-se e cada desvio evolui segundo

    $$
    e_i-\rho\tau'\le e_i'\le e_i+\rho\tau'.
    $$

    Os invariantes temporais são garantidos pelo domínio antes e depois
    do passo. Como os temporizadores ativos evoluem monotonamente, isso
    garante também os limites em todos os instantes intermédios.
    O desvio não tem limite de modo.

    Para cada rótulo, a composição conjuga as relações locais dos
    participantes e igualdades de preservação para os restantes.
    A pertença de cada variável a um componente é declarada separadamente do
    alfabeto, pois o sensor lê $y$ sem possuir o temporizador do canal.
    As escolhas e a duração são reguladas globalmente por $M$:

    $$
    \mathsf T = D(\mathsf X)\land D(\mathsf X')\land M
      \land \bigvee_{\ell\in\{1,2,3\}}
        (a'=\ell\land J_\ell).
    $$

    Utilizamos aritmética inteira e real linear, combinada com lógica
    booleana. Todas as constantes temporais são racionais exatas.
    """)
    return


@app.cell
def _():
    # [LLM] Tipos, símbolos e constantes exatas.
    from fractions import Fraction
    from pysmt.shortcuts import (
        And, Or, Not, Implies, Iff, Ite, Equals, EqualsOrIff,
        Symbol, Real, Int, Bool, Plus, Minus, Times, LE, LT, GE, GT,
        Solver,
    )
    from pysmt.typing import REAL, INT, BOOL

    rotulos = {"inicio": 0, "envia": 1, "entrega": 2, "tempo": 3, "cessa_perdas": 4}

    def racional(valor):
        return Real(Fraction(str(valor)))

    def estado(k):
        """Devolve a cópia X_k do vetor de estado."""
        tipos = {
            "x": REAL, "y": REAL, "q": BOOL,
            "e1": REAL, "e2": REAL, "f1": INT, "f2": INT,
            "s1": BOOL, "s2": BOOL,
            "a": INT, "tau": REAL, "r1": BOOL, "r2": BOOL,
        }
        return {v: Symbol(f"{v}_{k}", tipo) for v, tipo in tipos.items()}

    def preserva(X, Xp, variaveis):
        return And([EqualsOrIff(Xp[v], X[v]) for v in variaveis])

    return (
        And, Bool, Equals, EqualsOrIff, Fraction, GE, GT, Iff,
        Implies, Int, Ite, LE, LT, Minus, Not, Or, Plus, Solver,
        Times, estado, preserva, racional, rotulos,
    )


@app.cell
def _(And, Equals, GE, Iff, Int, Ite, LE, LT, Minus, Not,
      Or, Plus, Times, preserva, racional):
    # [LLM] Relações locais por rótulo.

    def mestre(X, Xp, parametros):
        P = racional(parametros["P"])
        return {
            "envia": And(Equals(X["x"], P), Equals(Xp["x"], racional(0))),
            "tempo": And(
                Equals(Xp["x"], Plus(X["x"], Xp["tau"])),
                LE(Xp["x"], P),
            ),
        }

    def canal(X, Xp, parametros):
        d_min = racional(parametros["d_min"])
        d_max = racional(parametros["d_max"])
        return {
            "envia": And(Not(X["q"]), Xp["q"], Equals(Xp["y"], racional(0))),
            "entrega": And(
                X["q"], GE(X["y"], d_min), LE(X["y"], d_max),
                Not(Xp["q"]), preserva(X, Xp, ("y",)),
            ),
            "tempo": And(
                preserva(X, Xp, ("q",)),
                Equals(Xp["y"], Ite(X["q"], Plus(X["y"], Xp["tau"]), X["y"])),
                Or(Not(X["q"]), LE(Xp["y"], d_max)),
            ),
        }

    def sensor(i, X, Xp, parametros):
        e, f, s, r = (f"{v}{i}" for v in ("e", "f", "s", "r"))
        K = Int(parametros["K"])
        deriva = Times(racional(parametros["rho"]), Xp["tau"])
        perdas = Plus(X[f], Int(1))
        recebe = And(
            Xp[r], Equals(Xp[e], Minus(racional(parametros["d_min"]), X["y"])),
            Equals(Xp[f], Int(0)), Xp[s],
        )
        perde = And(
            Not(Xp[r]), preserva(X, Xp, (e,)), Equals(Xp[f], perdas),
            Iff(Xp[s], LT(perdas, K)),
        )
        return {
            "entrega": Or(recebe, perde),
            "tempo": And(
                preserva(X, Xp, (s, f)),
                GE(Xp[e], Minus(X[e], deriva)),
                LE(Xp[e], Plus(X[e], deriva)),
            ),
        }

    return canal, mestre, sensor


@app.cell
def _(And, Equals, Fraction, GE, GT, Iff, Implies, Int, LE, LT,
      Not, Or, canal, estado, mestre, preserva, racional, rotulos, sensor):
    # [LLM] Composição genérica e construção parametrizada do FOTS.

    def compoe(componentes, X, Xp):
        """Cada componente fornece (variáveis próprias, relações locais)."""
        alfabeto = sorted({a for _, relacoes in componentes for a in relacoes})
        alternativas = []
        for a in alfabeto:
            locais = [
                relacoes[a] if a in relacoes else preserva(X, Xp, variaveis)
                for variaveis, relacoes in componentes
            ]
            alternativas.append(And(Equals(Xp["a"], Int(rotulos[a])), And(locais)))
        return Or(alternativas)

    def cria_sistema(P=10, rho="0.01", d_min="0.1", d_max="0.5", K=3):
        parametros = {
            "P": Fraction(str(P)), "rho": Fraction(str(rho)),
            "d_min": Fraction(str(d_min)), "d_max": Fraction(str(d_max)),
            "K": K,
        }
        if not (isinstance(K, int) and not isinstance(K, bool) and K > 0):
            raise ValueError("K tem de ser um inteiro positivo.")
        if not (parametros["P"] > 0 and 0 <= parametros["rho"] < 1
                and 0 <= parametros["d_min"] <= parametros["d_max"]):
            raise ValueError("Parâmetros temporais ou de deriva inválidos.")

        X, Xp = estado(0), estado(1)

        def dominio(U):
            condicoes = [
                GE(U["x"], racional(0)), LE(U["x"], racional(parametros["P"])),
                GE(U["y"], racional(0)),
                Implies(U["q"], LE(U["y"], racional(parametros["d_max"]))),
            ]
            for i in (1, 2):
                f, s = U[f"f{i}"], U[f"s{i}"]
                condicoes.extend([GE(f, Int(0)), Iff(s, LT(f, Int(K)))])
            return And(condicoes)

        componentes = [
            (("x",), mestre(X, Xp, parametros)),
            (("q", "y"), canal(X, Xp, parametros)),
            *[(tuple(f"{v}{i}" for v in ("e", "f", "s")),
               sensor(i, X, Xp, parametros)) for i in (1, 2)],
        ]

        I = And([
            Equals(X[v], racional(0)) for v in ("x", "y", "e1", "e2", "tau")
        ] + [
            Equals(X[v], Int(0)) for v in ("f1", "f2", "a")
        ] + [Not(X["q"]), X["s1"], X["s2"], Not(X["r1"]), Not(X["r2"])])

        tempo = Equals(Xp["a"], Int(rotulos["tempo"]))
        entrega = Equals(Xp["a"], Int(rotulos["entrega"]))
        metadados = And(
            Implies(tempo, GT(Xp["tau"], racional(0))),
            Implies(Not(tempo), Equals(Xp["tau"], racional(0))),
            Implies(Not(entrega), And(Not(Xp["r1"]), Not(Xp["r2"]))),
        )
        T = And(dominio(X), dominio(Xp), metadados, compoe(componentes, X, Xp))

        def inicial(k=0):
            U = estado(k)
            return I.substitute({X[v]: U[v] for v in X})

        def passo(k):
            U, Up = estado(k), estado(k + 1)
            substituicoes = {X[v]: U[v] for v in X}
            substituicoes.update({Xp[v]: Up[v] for v in Xp})
            return T.substitute(substituicoes)

        return {
            "X": X, "Xp": Xp, "I": I, "T": T,
            "estado": estado, "inicial": inicial, "passo": passo,
            "parametros": parametros, "dominio": dominio,
        }

    S = cria_sistema(P=10)
    return S, compoe, cria_sistema


@app.cell(hide_code=True)
def _():
    # [LLM] Documentação da interface e dos testes.
    mo.md(r"""
    As funções pedidas em R1 são `mestre`, `canal`, `sensor`,
    `compoe` e `cria_sistema`. O resultado de `cria_sistema(P)`
    disponibiliza `X`, `I` e `T`, além de `Xp` e de
    `estado(k)`, `inicial(k)` e `passo(k)` para instanciar as
    fórmulas sobre cópias indexadas. Em particular, `passo(k)`
    representa a relação entre os estados $\mathsf X_k$ e $\mathsf X_{k+1}$.

    Os testes seguintes usam os parâmetros originais e confrontam a relação global com transições
    concretas derivadas dos autómatos. Verificamos a existência de
    sucessores esperados e, quando a atualização física é determinística,
    a impossibilidade de um sucessor com valores físicos diferentes.
    São testes locais de uma transição; alguns estados de origem são
    escolhidos diretamente para testar guardas e não se afirma que sejam
    alcançáveis a partir do estado inicial. Nas linhas SAT / UNSAT,
    a primeira consulta confirma o efeito esperado e a segunda exclui
    qualquer efeito físico diferente.
    """)
    return


@app.cell
def _(And, Bool, EqualsOrIff, Int, Not, S, Solver, cria_sistema, mo, racional, rotulos):
    # [LLM] Testes dirigidos do FOTS, com estados e efeitos esperados.
    def testar_fots(S):
        X, Xp = S["X"], S["Xp"]
        resultados = []
        consultas = 0

        def fixa(U, valores):
            def constante(v, valor):
                tipo = U[v].symbol_type()
                if tipo.is_bool_type():
                    return Bool(valor)
                if tipo.is_int_type():
                    return Int(valor)
                return racional(valor)
            return And([EqualsOrIff(U[v], constante(v, val))
                        for v, val in valores.items()])

        def verifica(nome, formula, esperado):
            nonlocal consultas
            consultas += 1
            with Solver(name="z3") as solver:
                solver.add_assertion(formula)
                obtido = solver.solve()
            assert obtido == esperado, f"Falhou: {nome}"
            resultados.append((nome, "SAT" if esperado else "UNSAT", "OK"))

        def fisico(**mudancas):
            return dict(x=0, y=0, q=False, e1=0, e2=0,
                        f1=0, f2=0, s1=True, s2=True) | mudancas

        def relacao(origem, evento, tau=0, r1=False, r2=False):
            return And(S["T"], fixa(X, origem), fixa(Xp, dict(
                a=rotulos[evento], tau=tau, r1=r1, r2=r2,
            )))

        def efeito(nome, rel, destino, unico=True):
            alvo = fixa(Xp, destino)
            verifica(nome, And(rel, alvo), True)
            if unico:
                verifica(nome + " — efeito diferente", And(rel, Not(alvo)), False)
                resultados[-2:] = [(nome, "SAT / UNSAT", "OK")]

        inicial = fisico() | dict(a=0, tau=0, r1=False, r2=False)
        verifica("Estado inicial", And(S["I"], fixa(X, inicial)), True)
        verifica("Outro estado inicial", And(S["I"], Not(fixa(X, inicial))), False)

        livre = fisico(x=10, y="0.4", e1="0.2", e2="-0.1", f2=2)
        efeito("Envio no limite", relacao(livre, "envia"),
               livre | dict(x=0, y=0, q=True))
        verifica("Envio prematuro", relacao(livre | dict(x="9.9"), "envia"), False)
        verifica("Envio com canal ocupado", relacao(livre | dict(q=True), "envia"), False)
        verifica("Tempo além do período", relacao(livre, "tempo", tau="0.01"), False)

        transito = fisico(x="0.1", y="0.1", q=True, e1="0.15", e2="-0.2", f1=2)
        verifica("Entrega prematura", relacao(transito | dict(x="0.09", y="0.09"),
                                               "entrega"), False)
        verifica("Entrega em LIVRE", relacao(transito | dict(q=False), "entrega"), False)
        verifica("Tempo além do atraso máximo",
                 relacao(transito, "tempo", tau="0.41"), False)
        verifica("Tempo nulo", relacao(transito, "tempo"), False)

        # As quatro combinações cobrem ambos os extremos do atraso.
        for r1, r2, atraso, correcao in (
            (True, True, "0.1", 0), (True, False, "0.5", "-0.4"),
            (False, True, "0.5", "-0.4"), (False, False, "0.1", 0),
        ):
            origem = transito | dict(x=atraso, y=atraso)
            destino = origem | dict(
                q=False, e1=correcao if r1 else origem["e1"],
                e2=correcao if r2 else origem["e2"],
                f1=0 if r1 else 3, s1=r1, f2=0 if r2 else 1,
            )
            nome = "Entrega " + ("R" if r1 else "L") + ("R" if r2 else "L")
            efeito(nome, relacao(origem, "entrega", r1=r1, r2=r2), destino)

        segunda = transito | dict(f1=1)
        efeito("Segunda perda mantém SINC", relacao(segunda, "entrega", r2=True),
               segunda | dict(q=False, f1=2, e2=0))
        dessinc = transito | dict(f1=3, s1=False)
        efeito("Quarta perda sem saturação", relacao(dessinc, "entrega", r2=True),
               dessinc | dict(q=False, f1=4, e2=0))
        efeito("Recuperação após receção",
               relacao(dessinc, "entrega", r1=True, r2=True),
               dessinc | dict(q=False, f1=0, s1=True, e1=0, e2=0))

        # Evolução contínua: extremos independentes da deriva.
        rel = relacao(transito, "tempo", tau="0.4")
        fixos = transito | dict(x="0.5", y="0.5")
        del fixos["e1"], fixos["e2"]
        verifica("Tempo em TRÂNSITO e derivas extremas",
                 And(rel, fixa(Xp, fixos | dict(e1="0.154", e2="-0.204"))), True)
        verifica("Alteração indevida durante o tempo",
                 And(rel, Not(fixa(Xp, fixos))), False)
        verifica("Deriva fora do intervalo", And(rel, fixa(Xp, {"e1": "0.155"})), False)

        rel_livre = relacao(fisico(y="0.4"), "tempo", tau=1)
        verifica("Tempo em LIVRE", And(rel_livre, fixa(Xp, {"x": 1, "y": "0.4"})), True)
        verifica("Temporizador LIVRE alterado",
                 And(rel_livre, Not(fixa(Xp, {"y": "0.4"}))), False)

        # As fórmulas indexadas têm de usar apenas os estados pretendidos.
        assert S["passo"](0) == S["T"]
        assert S["inicial"](2).get_free_variables() == set(S["estado"](2).values())
        assert S["passo"](2).get_free_variables() == (
            set(S["estado"](2).values()) - {S["estado"](2)[v]
                                             for v in ("a", "tau", "r1", "r2")}
            | set(S["estado"](3).values())
        )
        # Verificação pontual de parametrização, sem procurar contraexemplos.
        S8 = cria_sistema(P=8)
        verifica("P = 8: envio em x = 7 proibido",
                 And(S8["T"], fixa(S8["X"], fisico(x=7)),
                     fixa(S8["Xp"], {"a": rotulos["envia"]})), False)
        verifica("P = 8: envio em x = 8 permitido",
                 And(S8["T"], fixa(S8["X"], fisico(x=8)),
                     fixa(S8["Xp"], {"a": rotulos["envia"]})), True)
        return resultados, consultas

    resultados_r1, consultas_r1 = testar_fots(S)
    mo.vstack([
        mo.md(f"**Validação de R1 — {consultas_r1} consultas ao solver concluídas.**"),
        mo.ui.table([{"Teste": n, "Esperado e obtido": e, "Validação": v}
                     for n, e, v in resultados_r1], pagination=False,
                    selection=None),
    ])
    return consultas_r1, resultados_r1, testar_fots

@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 3 — verificação limitada.
    mo.md(r"""
    ## 3. Verificação por BMC (R2)

    Para cada profundidade $k=0,\ldots,K$, procuramos um modelo de

    $$
    \mathsf I(\mathsf X_0)\land
    \bigwedge_{j=0}^{k-1}\mathsf T(\mathsf X_j,\mathsf X_{j+1})
    \land\neg\varphi_\delta(\mathsf X_k).
    $$

    A propriedade é $\varphi_\delta=(s_1\land s_2)
    \Rightarrow(-\delta\le e_1-e_2\le\delta)$.

    A resolução é incremental: mantemos as restrições do prefixo e,
    com `push` e `pop`, verificamos apenas a negação da propriedade no
    novo estado. O primeiro SAT tem comprimento mínimo, pois todas as
    profundidades anteriores foram verificadas como UNSAT.
    Após UNSAT, conservamos a propriedade provada nesse prefixo.
    UNSAT até $K$ exclui violações apenas nesse horizonte.
    UNKNOWN interrompe a procura sem estabelecer segurança nem minimalidade.

    O tempo absoluto é reconstruído por $T_0=0$ e
    $T_j=T_{j-1}+\tau_j$. Os relógios locais são $c_{i,j}=T_j+e_{i,j}$.
    """)
    return


@app.cell
def _(And, Fraction, Implies, LE, Minus, Not, Solver, racional):
    # [LLM] Propriedade parametrizada e BMC incremental.
    from pysmt.exceptions import SolverReturnedUnknownResultError

    def seguranca(delta):
        limite = racional(delta)

        def prop(U):
            diferenca = Minus(U["e1"], U["e2"])
            return Implies(And(U["s1"], U["s2"]),
                           And(LE(diferenca, limite),
                               LE(Minus(racional(0), limite), diferenca)))

        return prop

    def extrair_traco(S, modelo, k):
        traco = []
        T = Fraction(0)
        for j in range(k + 1):
            linha = {v: modelo.get_value(simbolo).constant_value()
                     for v, simbolo in S["estado"](j).items()}
            T += linha["tau"]
            linha.update(T=T, c1=T + linha["e1"], c2=T + linha["e2"])
            traco.append(linha)
        return traco

    def bmc(S, prop, K):
        """Primeiro (k, traço) com violação, ou None se UNSAT até K.

        UNKNOWN propaga a exceção do pySMT; não equivale a None.
        """
        if not (type(K) is int and K >= 0):
            raise ValueError("A profundidade deve ser um inteiro não negativo.")
        with Solver(name="z3", solver_options={"random_seed": 0}) as solver:
            solver.add_assertion(S["inicial"](0))
            for k in range(K + 1):
                if k > 0:
                    solver.add_assertion(S["passo"](k - 1))
                solver.push()
                solver.add_assertion(Not(prop(S["estado"](k))))
                if solver.solve():
                    traco = extrair_traco(S, solver.get_model(), k)
                    solver.pop()
                    return k, traco
                solver.pop()
                # A propriedade no prefixo é consequência do UNSAT anterior.
                solver.add_assertion(prop(S["estado"](k)))
        return None

    return SolverReturnedUnknownResultError, bmc, extrair_traco, seguranca


@app.cell
def _(Fraction):
    # [LLM] Validação concreta e independente do solver.
    def validar_traco(S, traco):
        p = S["parametros"]
        P, rho, d_min, d_max, K = (p[v] for v in ("P", "rho", "d_min", "d_max", "K"))

        def exige(condicao, j, motivo):
            if not condicao:
                raise ValueError(f"Traço inválido no passo {j}: {motivo}")

        exige(bool(traco), 0, "traço vazio")
        inicial = dict(x=0, y=0, q=False, e1=0, e2=0, f1=0, f2=0,
                       s1=True, s2=True, a=0, tau=0, r1=False, r2=False,
                       T=0, c1=0, c2=0)
        exige(all(traco[0][v] == val for v, val in inicial.items()),
               0, "estado inicial")
        T = Fraction(0)
        for j, B in enumerate(traco):
            exige(0 <= B["x"] <= P and B["y"] >= 0, j, "temporizadores")
            exige(not B["q"] or B["y"] <= d_max, j, "atraso máximo")
            for i in (1, 2):
                f, s = B[f"f{i}"], B[f"s{i}"]
                exige(type(f) is int and f >= 0 and s == (f < K),
                       j, f"contador/modo do sensor {i}")
            T += B["tau"]
            exige(B["T"] == T and B["c1"] == T + B["e1"]
                   and B["c2"] == T + B["e2"], j, "relógios reconstruídos")
            if j == 0:
                continue
            A = traco[j - 1]
            a, tau = B["a"], B["tau"]

            def iguais(*vs):
                return all(A[v] == B[v] for v in vs)

            exige(a in (1, 2, 3), j, "rótulo desconhecido")
            exige(tau > 0 if a == 3 else tau == 0, j, "duração")
            exige(a == 2 or not (B["r1"] or B["r2"]), j, "escolhas fora da entrega")
            if a == 1:  # envia
                exige(A["x"] == P and not A["q"], j, "guarda do envio")
                exige(B["x"] == B["y"] == 0 and B["q"], j, "efeito do envio")
                exige(iguais("e1", "f1", "s1", "e2", "f2", "s2"),
                       j, "sensores alterados no envio")
            elif a == 2:  # entrega
                exige(A["q"] and d_min <= A["y"] <= d_max, j, "guarda da entrega")
                exige(not B["q"] and iguais("x", "y"), j, "efeito da entrega")
                for i in (1, 2):
                    e, f, s, r = (f"{v}{i}" for v in ("e", "f", "s", "r"))
                    if B[r]:
                        exige(B[e] == d_min - A["y"] and B[f] == 0 and B[s],
                               j, f"receção do sensor {i}")
                    else:
                        exige(B[e] == A[e] and B[f] == A[f] + 1
                               and B[s] == (B[f] < K), j, f"perda do sensor {i}")
            else:  # tempo
                exige(iguais("q", "f1", "s1", "f2", "s2"), j, "modos/contadores")
                exige(B["x"] == A["x"] + tau, j, "evolução de x")
                exige(B["y"] == A["y"] + (tau if A["q"] else 0), j, "evolução de y")
                for i in (1, 2):
                    exige(abs(B[f"e{i}"] - A[f"e{i}"]) <= rho * tau,
                           j, f"deriva do sensor {i}")
        return True

    return (validar_traco,)


@app.cell
def _(Fraction, mo, rotulos):
    # [LLM] Apresentação dos traços com valores exatos.
    def formatar(v):
        v = Fraction(v)
        for casas in range(7):
            escala = 10 ** casas
            if escala % v.denominator == 0:
                n = v.numerator * (escala // v.denominator)
                sinal = "-" if n < 0 else ""
                inteiro, resto = divmod(abs(n), escala)
                return (f"{sinal}{inteiro}.{resto:0{casas}d}"
                        if casas else f"{sinal}{inteiro}")
        return str(v)

    def evento(B):
        nome = next(a for a, v in rotulos.items() if v == B["a"])
        if nome == "entrega":
            nome += " " + "".join("R" if B[r] else "L" for r in ("r1", "r2"))
        return nome

    def apresentar_traco(traco):
        linhas = ["| k | Evento | τ | x | y | Canal | f₁ / modo | f₂ / modo |",
                  "|---|---|---:|---:|---:|---|---|---|"]
        relogios = ["| k | T | e₁ | e₂ | c₁ | c₂ | Desvio |",
                    "|---|---:|---:|---:|---:|---:|---:|"]
        for k, B in enumerate(traco):
            canal = "TRÂNSITO" if B["q"] else "LIVRE"
            modos = [f'{B[f"f{i}"]} / {"SINC" if B[f"s{i}"] else "DESSINC"}'
                     for i in (1, 2)]
            valores = [formatar(B[v]) for v in ("tau", "x", "y")]
            linhas.append("| " + " | ".join([str(k), evento(B), *valores,
                                             canal, *modos]) + " |")
            valores = [formatar(B[v]) for v in ("T", "e1", "e2", "c1", "c2")]
            relogios.append("| " + " | ".join([str(k), *valores,
                              formatar(abs(B["e1"] - B["e2"]))]) + " |")
        return mo.md("\n".join(linhas) + "\n\n" + "\n".join(relogios))

    return apresentar_traco, evento, formatar


@app.cell
def _(Fraction, S, SolverReturnedUnknownResultError, apresentar_traco,
      bmc, evento, formatar, mo, seguranca, validar_traco):
    # [LLM] Experiências pedidas em R2 e interpretação a partir dos modelos.
    from time import perf_counter

    def verificar_limite(S, delta, profundidade):
        inicio = perf_counter()
        try:
            resultado = bmc(S, seguranca(delta), profundidade)
        except SolverReturnedUnknownResultError:
            return dict(estado="UNKNOWN", resultado=None,
                        segundos=perf_counter() - inicio)
        segundos = perf_counter() - inicio
        if resultado is None:
            return dict(estado="UNSAT", resultado=None, segundos=segundos)
        k, traco = resultado
        validar_traco(S, traco)
        B = traco[-1]
        assert B["s1"] and B["s2"] and abs(B["e1"] - B["e2"]) > Fraction(delta)
        assert k == len(traco) - 1
        assert all(not (A["s1"] and A["s2"] and
                        abs(A["e1"] - A["e2"]) > Fraction(delta)) for A in traco[:-1])
        return dict(estado="SAT", resultado=resultado, segundos=segundos)

    def apresentar_resultado(delta, profundidade, r):
        cab = f"### δ = {delta} — {r['estado']}"
        if r["estado"] == "UNSAT":
            return mo.md(cab + f"\n\nNão existe violação até {profundidade} "
                         "transições. Este resultado não demonstra segurança ilimitada.")
        if r["estado"] == "UNKNOWN":
            return mo.md(cab + "\n\nA verificação é inconclusiva.")
        k, traco = r["resultado"]
        B = traco[-1]
        texto = (f"{cab}\n\nContraexemplo mínimo com **{k} transições**, "
                 f"validado concretamente. No instante T = {formatar(B['T'])}, "
                 f"ambos os sensores estão em SINC e o desvio "
                 f"**{formatar(abs(B['e1'] - B['e2']))} > {delta}**.")
        analise = []
        for j, A in enumerate(traco[1:], 1):
            anterior = traco[j - 1]
            if A["a"] == 3:
                analise.append(f"- Passo {j}: decorrem {formatar(A['tau'])} unidades "
                               f"de tempo; os desvios passam de "
                               f"({formatar(anterior['e1'])}, {formatar(anterior['e2'])}) "
                               f"para ({formatar(A['e1'])}, {formatar(A['e2'])}).")
            elif A["a"] == 2:
                analise.append(f"- Passo {j}: {evento(A)} com atraso {formatar(anterior['y'])}. "
                               f"Os desvios passam para ({formatar(A['e1'])}, "
                               f"{formatar(A['e2'])}); os contadores ficam "
                               f"em ({A['f1']}, {A['f2']}).")
                if A["r1"] != A["r2"]:
                    recebido = 1 if A["r1"] else 2
                    perdido = 3 - recebido
                    antes = abs(anterior["e1"] - anterior["e2"])
                    depois = abs(A["e1"] - A["e2"])
                    analise.append(
                        f"  O atraso efetivo {formatar(anterior['y'])} é compensado "
                        f"apenas por {formatar(A[f'e{recebido}'] + anterior['y'])}; "
                        f"o sensor {recebido} fica com erro "
                        f"{formatar(A[f'e{recebido}'])}. O sensor {perdido} "
                        f"conserva o erro acumulado {formatar(A[f'e{perdido}'])}. "
                        f"A diferença passa de {formatar(antes)} para "
                        f"{formatar(depois)} nesse salto."
                    )
        return mo.vstack([mo.md(texto), apresentar_traco(traco),
                          mo.md("\n".join(analise))])

    profundidade_r2 = 16
    resultados_r2 = {delta: verificar_limite(S, delta, profundidade_r2)
                     for delta in ("0.5", "1")}
    assert resultados_r2["0.5"]["estado"] == "SAT", (
        f"Contraexemplo obrigatório para δ=0,5 não confirmado: "
        f"{resultados_r2['0.5']['estado']}"
    )
    assert resultados_r2["1"]["estado"] == "UNSAT", (
        f"Regressão para δ=1 até {profundidade_r2} transições: "
        f"{resultados_r2['1']['estado']}"
    )
    # Testes negativos do validador sobre o contraexemplo efetivamente obtido.
    resultado05 = resultados_r2["0.5"]["resultado"]
    testes_validador = 0
    if resultado05 is not None:
        _, original = resultado05
        j_entrega = next(j for j, A in enumerate(original) if A["a"] == 2)
        for j, v, valor in ((0, "f1", 1),
                            (j_entrega, "x", original[j_entrega]["x"] / 2)):
            adulterado = [dict(A) for A in original]
            adulterado[j][v] = valor
            try:
                validar_traco(S, adulterado)
            except ValueError:
                testes_validador += 1
            else:
                raise AssertionError("O validador aceitou um traço inválido.")
    mo.vstack([*(apresentar_resultado(d, profundidade_r2, r)
                 for d, r in resultados_r2.items()),
               mo.md(f"Testes negativos do validador: {testes_validador}/2 rejeitados.")
               if resultado05 is not None else mo.md("Sem contraexemplo para testar.")])
    return profundidade_r2, resultados_r2, testes_validador, verificar_limite


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 4 — dedução analítica.
    mo.md(r"""
    ## 4. Estimativa do maior desvio (R3)

    ### 4.1. Majorante analítico

    Escrevemos $D=d_{max}-d_{min}$. Uma receção com atraso
    $d\in[d_{min},d_{max}]$ estabelece

    $$
    e_i=d_{min}-d\in[-D,0].
    $$

    O erro introduzido pela comunicação é, portanto, sempre não positivo.

    **Tempo sem correção.** Para os parâmetros do protocolo,
    $P>d_{max}$, pelo que cada envio tem uma entrega antes do próximo
    envio. Se a última receção ocorreu na entrega do envio $n$, com
    atraso $d_0$, o sensor pode perder as $K-1$ entregas seguintes
    mantendo-se em SINC. Imediatamente antes da entrega do envio
    $n+K$, ainda pode estar em SINC. Até esse instante decorrem no máximo

    $$
    KP+d_{max}-d_0\le KP+D.
    $$

    Se nunca recebeu uma mensagem, parte de $e_i=0$ no instante zero
    e pode permanecer em SINC até à entrega do envio $K$, no máximo
    $KP+d_{max}$. Assim, um limite uniforme para ambas as situações é

    $$
    A=KP+d_{max}.
    $$

    A deriva acumulada durante esse intervalo está entre
    $-\rho A$ e $\rho A$. Juntando o erro de receção (ou o erro
    inicial nulo), qualquer sensor em SINC satisfaz

    $$
    -D-\rho A\le e_i\le\rho A.
    $$

    Quando ambos estão em SINC, a largura desse intervalo dá

    $$
    |e_1-e_2|\le
    \boxed{B=D+2\rho(KP+d_{max})}.
    $$

    O canal partilhado importa: se os sensores receberam na mesma
    entrega, os seus desvios foram reiniciados no mesmo valor e a
    diferença resulta apenas da deriva posterior. Se as últimas
    receções foram em entregas distintas, as suas idades e os atrasos
    de correção podem diferir, mas os envios estão espaçados de $P$.
    Se as últimas receções foram em envios diferentes, as suas idades
    diferem pelo menos $P-D>0$. Se nenhum recebeu, ambos partiram do
    mesmo erro inicial. Se apenas um recebeu, a outra idade é medida
    desde o instante zero. Não podemos escolher as duas histórias como
    se fossem totalmente independentes. O intervalo individual é válido para ambos e basta
    para o majorante; os extremos individuais não têm de ser atingíveis
    em simultâneo. Também incluímos o caso em que um sensor ainda não
    recebeu nenhuma mensagem. Logo, não afirmamos que $B$ é ótimo.

    A dedução limita o desvio em qualquer execução do protocolo com
    $P>d_{max}$. A prova indutiva sobre o FOTS será tratada separadamente
    na alínea 5.
    """)
    return


@app.cell
def _(Fraction, S, mo, formatar):
    # [LLM] Cálculo exato do majorante para os parâmetros do modelo.
    def majorante_analitico(S):
        p = S["parametros"]
        P, rho, d_min, d_max, K = (p[v] for v in ("P", "rho", "d_min", "d_max", "K"))
        if P <= d_max:
            raise ValueError("Esta dedução pressupõe P > d_max.")
        return d_max - d_min + 2 * rho * (K * P + d_max)

    majorante = majorante_analitico(S)
    mo.md(f"**Majorante analítico para os parâmetros originais: {formatar(majorante)}.**")
    return majorante, majorante_analitico


@app.cell(hide_code=True)
def _():
    # [LLM] Fundamentação da pesquisa binária.
    mo.md(r"""
    ### 4.2. Pesquisa binária

    Seja $m_k$ o maior desvio (supremo) com ambos em SINC, em estados
    alcançáveis até $k$ transições. O BMC de $\varphi_\delta$ é
    SAT quando existe um desvio estritamente superior a $\delta$,
    e UNSAT quando $m_k\le\delta$.

    Começamos com limite inferior zero, pois os desvios absolutos são
    não negativos. Testamos o limite superior 1 e duplicamo-lo se
    necessário até obter UNSAT. O limite é finito: até $k$ passos
    temporais decorrem no máximo $kP$, e cada correção introduz um
    erro em $[-D,0]$. Esta escolha não utiliza o majorante analítico.

    Mantemos $l\le m_k\le u$, com $u$ confirmado por BMC.
    Para $m=(l+u)/2$, SAT permite aumentar $l$ para $m$; UNSAT
    permite reduzir $u$ para $m$. Usamos `Fraction` e terminamos
    quando $u-l\le10^{-3}$. UNKNOWN interrompe a pesquisa.

    Para reduzir o custo, na pesquisa excluímos dois passos temporais
    consecutivos. Podem ser fundidos num só com a soma das durações:
    os temporizadores são monótonos, os modos e contadores mantêm-se
    e as desigualdades de deriva somam-se. O estado físico final é
    preservado. Desta forma, qualquer violação de $\varphi_\delta$ até
    $k$ passos continua alcançável em até $k$ passos, e cada traço
    reduzido é também um traço original. A redução é usada na pesquisa
    do desvio e no BMC do contraexemplo da alínea 6; não é aplicada às
    provas indutivas. A relação de transição original não é alterada.

    Devolvemos $u$, o menor limite testado sem violação. O intervalo
    quantifica a incerteza e o extremo superior é comparado diretamente
    com o majorante analítico, sem arredondamento nem truncagem.
    """)
    return


@app.cell
def _(And, Equals, Fraction, Int, Not, rotulos, verificar_limite,
      SolverReturnedUnknownResultError):
    # [LLM] Pesquisa binária reutilizando o BMC e o validador.
    from time import perf_counter as _perf_counter

    def reduzir_tempos(S):
        """Restrição equivalente para alcançabilidade física até k passos."""
        tempo = Int(rotulos["tempo"])

        def sem_tempos_consecutivos(U, Up):
            return Not(And(Equals(U["a"], tempo), Equals(Up["a"], tempo)))

        def passo(k):
            return And(S["passo"](k), sem_tempos_consecutivos(
                S["estado"](k), S["estado"](k + 1)))

        return dict(S, T=And(S["T"], sem_tempos_consecutivos(S["X"], S["Xp"])),
                    passo=passo)

    def maior_desvio(S, k, precisao="0.001", detalhes=False,
                     resultados_anteriores=None):
        """Devolve o extremo superior confirmado por BMC.

        Resultados anteriores, se fornecidos, devem corresponder ao
        mesmo sistema e à mesma profundidade.
        """
        eps = Fraction(precisao)
        if eps <= 0:
            raise ValueError("A precisão deve ser positiva.")
        cache = {Fraction(d): r for d, r in (resultados_anteriores or {}).items()}
        inicio = _perf_counter()
        historico = []
        reduzido = reduzir_tempos(S)

        def consulta(delta):
            reutilizado = delta in cache
            if not reutilizado:
                cache[delta] = verificar_limite(reduzido, delta, k)
            r = cache[delta]
            if r["estado"] == "UNKNOWN":
                raise SolverReturnedUnknownResultError(
                    f"Pesquisa inconclusiva para delta={delta}")
            historico.append((delta, r["estado"], reutilizado))
            return r["estado"]

        l, u = Fraction(0), Fraction(1)
        while consulta(u) == "SAT":
            l, u = u, 2 * u
        iteracoes = 0
        while u - l > eps:
            m = (l + u) / 2
            if consulta(m) == "SAT":
                l = m
            else:
                u = m
            iteracoes += 1
        resultado = dict(inferior=l, superior=u, iteracoes=iteracoes,
                         segundos=_perf_counter() - inicio, historico=historico,
                         precisao=eps)
        return resultado if detalhes else u

    return maior_desvio, reduzir_tempos


@app.cell
def _(S, SolverReturnedUnknownResultError, formatar, maior_desvio,
      majorante, mo, profundidade_r2, resultados_r2):
    # [LLM] Experiência e validação automática de R3.
    try:
        # Os resultados da alínea 3 já foram obtidos para este S e k.
        pesquisa_r3 = maior_desvio(
            S, profundidade_r2, detalhes=True,
            resultados_anteriores=resultados_r2,
        )
    except SolverReturnedUnknownResultError:
        pesquisa_r3 = None

    if pesquisa_r3 is None:
        raise AssertionError(
            "Pesquisa inconclusiva (UNKNOWN): estimativa e comparação "
            "obrigatória com o majorante não validadas."
        )
    else:
        _l, _u = pesquisa_r3["inferior"], pesquisa_r3["superior"]
        assert _u - _l <= pesquisa_r3["precisao"]
        assert _u <= majorante, "O extremo superior excede o majorante analítico."
        _linhas = ["| δ | BMC | Consulta |", "|---:|---|---|"]
        for _d, _r, _cache in pesquisa_r3["historico"]:
            _linhas.append(f"| {formatar(_d)} | {_r} | "
                           f"{'Reutilizada' if _cache else 'Nova'} |")
        _saida = mo.vstack([
            mo.md("\n".join(_linhas)),
            mo.md(
                f"**Intervalo final:** [{formatar(_l)}, {formatar(_u)}]. "
                f"Largura {formatar(_u - _l)}.\n\n"
                f"Iterações de bisseção: {pesquisa_r3['iteracoes']}. "
                f"Tempo adicional de pesquisa: {pesquisa_r3['segundos']:.3f} s "
                "(exclui as consultas reutilizadas da alínea 3).\n\n"
                f"**Estimativa por excesso: {formatar(_u)} ≤ "
                f"{formatar(majorante)} (validação OK).**\n\n"
                f"O intervalo caracteriza apenas o supremo até "
                f"{profundidade_r2} transições. O majorante analítico "
                "é uma garantia deduzida das regras do protocolo, sem "
                "depender dessa profundidade."
            ),
        ])
    _saida
    return (pesquisa_r3,)

@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 5 — construção e justificação do invariante.
    mo.md(r"""
    ## 5. Prova por invariante indutivo (R4)

    Pretendemos provar $\varphi_B$, com o majorante $B$ da alínea 4,
    para qualquer número de transições do FOTS original.

    ### 5.1. Limite do tempo desde a última receção

    Seja $D=d_{max}-d_{min}$. O envio reinicia simultaneamente
    $x$ e $y$; em TRÂNSITO ambos avançam à mesma taxa. Assim,
    precisamos da relação auxiliar

    $$
    q\Rightarrow x=y.
    $$

    Juntamente com o domínio, isto implica $x\le d_{max}$ em TRÂNSITO.

    Para cada sensor definimos a expressão auxiliar (sem acrescentar
    relógios ao FOTS)

    $$
    H_i=
    \begin{cases}
    f_iP+x, & \neg q\quad\text{(LIVRE)},\\
    (f_i+1)P+x, & q\quad\text{(TRÂNSITO)}.
    \end{cases}
    $$

    Se a última receção ocorreu na entrega do envio $n$ com atraso
    $d_0$, o sensor perdeu $f_i$ entregas desde então. Em LIVRE,
    estamos após a entrega do envio $n+f_i$, e em TRÂNSITO
    aguardamos a entrega do envio $n+f_i+1$. A idade real é
    $H_i-d_0$, pelo que $H_i$ a majora. Antes da primeira receção,
    consideramos o instante inicial como referência ($n=0$, $d_0=0$);
    nesse caso $H_i$ coincide com o tempo decorrido desde o início.

    ### 5.2. Condições do invariante

    O domínio $D(\mathsf X)$ da alínea 2 (distinto da constante
    $D$ acima) garante temporizadores admissíveis e
    $s_i\leftrightarrow f_i<K$. Usamos ainda, em ambos os modos
    dos sensores, os limites de erro

    $$
    -D-\rho H_i\le e_i\le \rho H_i.
    $$

    O invariante é a conjunção do domínio, da relação $q\Rightarrow x=y$
    e destes dois pares de desigualdades.

    **Inicialização.** Os desvios, contadores e temporizadores são zero,
    o canal está LIVRE e $H_i=0$. Todas as condições são satisfeitas.

    **Preservação.**

    | Evento | Evolução de $H_i$ e do erro |
    |---|---|
    | tempo | $H_i'=H_i+\tau'$ e $\lvert e_i'-e_i\rvert\le\rho\tau'$ |
    | envia | $x=P$ passa a $x'=0$, $q'=\top$; $H_i'=H_i$ e $e_i'=e_i$ |
    | entrega com perda | $f_i'=f_i+1$, $q'=\bot$; $H_i'=H_i$ e $e_i'=e_i$ |
    | entrega com receção | $H_i'=x\ge0$, $e_i'=d_{min}-y\in[-D,0]$ |

    Logo, os limites de erro são preservados. O domínio é respeitado
    antes e depois de cada passo pela relação de transição original.
    A relação $q\Rightarrow x=y$ é estabelecida no envio, preservada
    pelo tempo em TRÂNSITO e deixa de impor igualdade na entrega.

    **Implicação de segurança.** Em SINC, $f_i\le K-1$.
    Em LIVRE, $H_i\le KP$, pois $x\le P$. Em TRÂNSITO,
    $H_i\le KP+d_{max}$, pois $x=y\le d_{max}$. Assim,
    quando ambos estão em SINC,

    $$
    -D-\rho(KP+d_{max})\le e_i\le\rho(KP+d_{max})
    $$

    e, pela largura do intervalo,

    $$
    |e_1-e_2|\le D+2\rho(KP+d_{max})=B.
    $$

    A condição auxiliar que liga $x$ a $y$ é essencial para passar
    dos limites de erro à propriedade. A propriedade isolada só
    limita a diferença atual e não controla a dívida de deriva
    associada às perdas nem o instante de uma futura correção.
    """)
    return


@app.cell
def _(And, Not, Solver, SolverReturnedUnknownResultError):
    # [LLM] Verificador genérico das três obrigações indutivas.
    def e_invariante(S, inv, prop):
        X, Xp = S["X"], S["Xp"]
        obrigacoes = {
            "Inicialização": (And(S["I"], Not(inv(X))), False),
            "Preservação": (And(inv(X), S["T"], Not(inv(Xp))), True),
            "Segurança": (And(inv(X), Not(prop(X))), False),
        }

        def valores(modelo, U):
            return {v: modelo.get_value(s).constant_value()
                    for v, s in U.items()}

        resultados = {}
        for nome, (formula, dois_estados) in obrigacoes.items():
            with Solver(name="z3", solver_options={"random_seed": 0}) as solver:
                solver.add_assertion(formula)
                try:
                    sat = solver.solve()
                except SolverReturnedUnknownResultError:
                    resultados[nome] = dict(estado="UNKNOWN", origem=None, destino=None)
                    continue
                if sat:
                    modelo = solver.get_model()
                    resultados[nome] = dict(
                        estado="SAT", origem=valores(modelo, X),
                        destino=valores(modelo, Xp) if dois_estados else None,
                    )
                else:
                    resultados[nome] = dict(estado="UNSAT", origem=None, destino=None)
        return resultados

    return (e_invariante,)


@app.cell
def _(And, Equals, Implies, Ite, LE, Minus, Plus, Times, racional):
    # [LLM] Invariante parametrizado e candidato intermédio.
    from pysmt.shortcuts import ToReal

    def invariante_sinc(S, ligar=True):
        p = S["parametros"]
        P = racional(p["P"])
        rho = racional(p["rho"])
        D = racional(p["d_max"] - p["d_min"])
        zero = racional(0)

        def inv(U):
            condicoes = [S["dominio"](U)]
            if ligar:
                condicoes.append(Implies(U["q"], Equals(U["x"], U["y"])))
            for i in (1, 2):
                H = Plus(Times(P, ToReal(U[f"f{i}"])), U["x"],
                         Ite(U["q"], P, zero))
                deriva = Times(rho, H)
                condicoes.extend([
                    LE(Minus(Minus(zero, D), deriva), U[f"e{i}"]),
                    LE(U[f"e{i}"], deriva),
                ])
            return And(condicoes)

        return inv

    return ToReal, invariante_sinc


@app.cell
def _(S, e_invariante, evento, formatar, invariante_sinc,
      majorante_analitico, mo, seguranca):
    # [LLM] Verificação dos candidatos e da demonstração final.
    delta_r4 = majorante_analitico(S)
    prop_r4 = seguranca(delta_r4)
    inv_r4 = invariante_sinc(S)
    resultados_r4 = {
        "Propriedade isolada": e_invariante(S, prop_r4, prop_r4),
        "Limites sem ligação x=y": e_invariante(S, invariante_sinc(S, ligar=False),
                                               prop_r4),
        "Invariante completo": e_invariante(S, inv_r4, prop_r4),
    }
    assert all(r["estado"] == "UNSAT"
               for r in resultados_r4["Invariante completo"].values())

    def apresentar_prova(resultados):
        return mo.md("\n".join([
            "| Candidato | Inicialização | Preservação | Segurança |",
            "|---|---|---|---|",
            *["| " + nome + " | " + " | ".join(
                provas[o]["estado"] for o in ("Inicialização", "Preservação", "Segurança")
            ) + " |" for nome, provas in resultados.items()],
        ]))

    def explicar_falhas(resultados):
        textos = []
        falha = resultados["Propriedade isolada"]["Preservação"]
        if falha["estado"] == "SAT":
            A, B = falha["origem"], falha["destino"]
            textos.append(
                f"**Propriedade isolada.** O solver encontrou um passo "
                f"{evento(B)} com erros antes "
                f"({formatar(A['e1'])}, {formatar(A['e2'])}) e depois "
                f"({formatar(B['e1'])}, {formatar(B['e2'])}). "
                f"A diferença passa de {formatar(abs(A['e1'] - A['e2']))} "
                f"para {formatar(abs(B['e1'] - B['e2']))}; ambos ficam em SINC. "
                + ("Na origem ambos estão em SINC e a diferença respeita o limite. "
                   if A["s1"] and A["s2"] else
                   "Na origem há pelo menos um sensor em DESSINC, pelo que a "
                   "implicação de segurança é verdadeira por vacuidade. ")
                + "É uma falha de indução: o estado de origem não foi "
                  "demonstrado alcançável a partir do estado inicial."
            )
        falha = resultados["Limites sem ligação x=y"]["Segurança"]
        if falha["estado"] == "SAT":
            A = falha["origem"]
            textos.append(
                f"**Sem a ligação entre os temporizadores.** O modelo da "
                f"falha de implicação tem x = {formatar(A['x'])}, "
                f"y = {formatar(A['y'])}, canal "
                f"{'TRÂNSITO' if A['q'] else 'LIVRE'}, "
                f"contadores ({A['f1']}, {A['f2']}) e diferença "
                f"{formatar(abs(A['e1'] - A['e2']))}. "
                "Os limites de erro permitem um estado demasiado permissivo. "
                "A igualdade em TRÂNSITO exclui esta situação."
            )
        return mo.md("\n\n".join(textos))

    mo.vstack([
        mo.md(f"### 5.3. Validação automática ($\\delta={formatar(delta_r4)}$)"),
        mo.md(r"Consultamos, separadamente, $I\land\neg inv$, "
              r"$inv\land T\land\neg inv'$ e $inv\land\neg\varphi$. "
              "UNSAT prova a obrigação, SAT fornece um contraexemplo "
              "à obrigação e UNKNOWN é inconclusivo."),
        apresentar_prova(resultados_r4),
        explicar_falhas(resultados_r4),
        mo.md("**As três obrigações do invariante completo são UNSAT. "
              "A propriedade de segurança para o majorante está demonstrada "
              "para qualquer número de transições do FOTS original.**"),
    ])
    return delta_r4, inv_r4, prop_r4, resultados_r4, apresentar_prova


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 6 — instrumentação e demonstração da recuperação.
    mo.md(r"""
    ## 6. Recuperação quando cessam as perdas (R4, R5)

    Acrescentamos ao FOTS um booleano $b$ (fase sem perdas) e um
    relógio real $w$. Inicialmente $b=\bot$ e $w=0$.
    Um novo evento instantâneo `cessa_perdas` pode ocorrer uma única vez,
    em qualquer estado da fase normal. Preserva as variáveis físicas,
    estabelece $b'=\top$ e $w'=0$. A partir daí, todas as entregas
    são recebidas pelos dois sensores e $w$ mede o tempo desde esse
    evento ($w'=w+\tau'$). Antes dele, o sistema original evolui livremente.
    Assim, é possível alcançar DESSINC antes de cessarem as perdas.

    ### 6.1. Prazo e propriedade de segurança

    Fixamos um sensor $i$ (as duas instâncias são simétricas). Em LIVRE,
    o próximo envio pode demorar até $P-x$ e a entrega até mais
    $d_{max}$. Em TRÂNSITO já existe uma mensagem, que será entregue
    após no máximo $d_{max}-y$.

    Quando cessam as perdas, a próxima entrega faz o sensor regressar
    a SINC, seja qual for o contador anterior. O prazo uniforme é

    $$
    L=P+d_{max}.
    $$

    Este majorante não é ótimo para os parâmetros originais. Se o
    sensor está em DESSINC e o canal está LIVRE quando cessam as perdas,
    já ocorreu pelo menos uma entrega desde o último envio. Como
    $x=y$ em TRÂNSITO e o atraso da entrega é pelo menos $d_{min}$,
    temos $x\ge d_{min}$ nessa situação. A espera restante é então
    limitada por $P-d_{min}+d_{max}=10,4$. Em TRÂNSITO, o limite
    $d_{max}$ é ainda menor para os parâmetros originais.
    Mantemos o majorante uniforme $L$ solicitado no enunciado.

    Formulamos a propriedade como segurança:

    $$
    \psi_L\equiv(b\land\neg s_i)\Rightarrow w\le L.
    $$

    Esta propriedade exclui estados ainda dessincronizados após o prazo.
    A desigualdade não estrita exprime o prazo solicitado, sem pressupor
    que $w=L$ seja alcançável enquanto o sensor está em DESSINC.
    Para os parâmetros originais, o limite mais apertado acima exclui
    essa igualdade nos estados alcançáveis nessa situação.
    Para concluir recuperação efetiva, precisamos de progresso do
    tempo (execuções com tempo divergente; não uma execução de Zenão
    que permaneça antes do prazo). Se o tempo ultrapassar o prazo,
    a propriedade obriga o sensor a estar em SINC. A prova de segurança,
    por si só, não exclui execuções que parem ou acumulem tempo finito.

    ### 6.2. Invariante

    Mantemos o domínio físico, $w\ge0$ e $\neg b\Rightarrow w=0$.
    Enquanto $b\land\neg s_i$, impomos as condições

    $$
    \neg q\Rightarrow w\le x,\qquad
    q\Rightarrow w\le P+y.
    $$

    Em LIVRE isto equivale a $w+P-x+d_{max}\le L$; em TRÂNSITO,
    a $w+d_{max}-y\le L$.

    **Inicialização.** A fase sem perdas ainda não começou.
    Na mudança de fase, $w=0$, e ambos os limites são satisfeitos.

    **Preservação.** Antes da mudança de fase $w=0$.
    Depois dela:

    - No tempo, $w$ e $x$ avançam juntos em LIVRE; em TRÂNSITO,
      $w$ e $y$ avançam juntos.
    - No envio, partimos de LIVRE com $x=P$ e $w\le P$.
      Após reiniciar $y'=0$, obtemos $w'\le P+y'$.
    - Na entrega, ambos recebem e ficam em SINC. A condição sobre
      o sensor DESSINC deixa de se aplicar. Como não há perdas,
      um sensor em SINC permanece nesse modo.

    **Segurança.** Em LIVRE, $w\le x\le P$.
    Em TRÂNSITO, $w\le P+y\le P+d_{max}$.
    Logo, o invariante implica $\psi_L$ para qualquer número de passos.
    """)
    return


@app.cell
def _(And, Equals, Iff, Implies, Int, Ite, Not, Or, Plus,
      preserva, racional, rotulos):
    # [LLM] Extensão conservativa do FOTS para a recuperação.
    from pysmt.shortcuts import Symbol as _Symbol
    from pysmt.typing import BOOL as _BOOL, REAL as _REAL

    def cria_recuperacao(S, i=1):
        if i not in (1, 2):
            raise ValueError("Sensor inválido.")

        def estado(k):
            return S["estado"](k) | {
                "b": _Symbol(f"b_{k}", _BOOL),
                "w": _Symbol(f"w_{k}", _REAL),
            }

        X, Xp = estado(0), estado(1)
        zero = racional(0)
        I = And(S["I"], Not(X["b"]), Equals(X["w"], zero))
        entrega = Equals(Xp["a"], Int(rotulos["entrega"]))
        normal = And(
            S["T"], Iff(Xp["b"], X["b"]),
            Implies(And(X["b"], entrega), And(Xp["r1"], Xp["r2"])),
            Equals(Xp["w"], Ite(X["b"], Plus(X["w"], Xp["tau"]), X["w"])),
        )
        fisicas = ("x", "y", "q", "e1", "e2", "f1", "f2", "s1", "s2")
        cessa = And(
            Not(X["b"]), Xp["b"], Equals(Xp["w"], zero),
            Equals(Xp["a"], Int(rotulos["cessa_perdas"])),
            Equals(Xp["tau"], zero), Not(Xp["r1"]), Not(Xp["r2"]),
            preserva(X, Xp, fisicas), S["dominio"](X), S["dominio"](Xp),
        )
        T = Or(normal, cessa)

        def inicial(k=0):
            U = estado(k)
            return I.substitute({X[v]: U[v] for v in X})

        def passo(k):
            U, Up = estado(k), estado(k + 1)
            sub = {X[v]: U[v] for v in X}
            sub.update({Xp[v]: Up[v] for v in Xp})
            return T.substitute(sub)

        return dict(S, X=X, Xp=Xp, I=I, T=T, estado=estado,
                    inicial=inicial, passo=passo, sensor_recuperacao=i)

    return (cria_recuperacao,)


@app.cell
def _(And, Equals, GE, Implies, LE, Not, Plus, racional):
    # [LLM] Propriedade e invariante de recuperação, parametrizados pelo sensor.
    def recuperacao(S, limite):
        s = f"s{S['sensor_recuperacao']}"

        def prop(U):
            return Implies(And(U["b"], Not(U[s])), LE(U["w"], racional(limite)))

        return prop

    def invariante_recuperacao(S):
        s = f"s{S['sensor_recuperacao']}"
        P = racional(S["parametros"]["P"])
        zero = racional(0)

        def inv(U):
            return And(
                S["dominio"](U), GE(U["w"], zero),
                Implies(Not(U["b"]), Equals(U["w"], zero)),
                Implies(And(U["b"], Not(U[s])),
                        And(Implies(Not(U["q"]), LE(U["w"], U["x"])),
                            Implies(U["q"], LE(U["w"], Plus(P, U["y"]))))),
            )

        return inv

    return invariante_recuperacao, recuperacao


@app.cell
def _(rotulos, validar_traco):
    # [LLM] Validação independente da instrumentação e da projeção física.
    def validar_traco_recuperacao(S, traco):
        def exige(condicao, j, motivo):
            if not condicao:
                raise ValueError(f"Recuperação: passo {j} inválido ({motivo}).")

        exige(bool(traco), 0, "traço vazio")
        exige(not traco[0]["b"] and traco[0]["w"] == 0, 0, "fase inicial")
        fisicas = ("x", "y", "q", "e1", "e2", "f1", "f2", "s1", "s2",
                   "T", "c1", "c2")
        projecao = [traco[0]]
        for j, B in enumerate(traco[1:], 1):
            A = traco[j - 1]
            exige(type(B["b"]) is bool and B["w"] >= 0, j, "monitor")
            if B["a"] == rotulos["cessa_perdas"]:
                exige(not A["b"] and B["b"] and B["w"] == 0, j, "mudança de fase")
                exige(B["tau"] == 0 and not (B["r1"] or B["r2"]),
                       j, "evento instantâneo")
                exige(all(A[v] == B[v] for v in fisicas), j, "estado físico alterado")
            else:
                exige(B["b"] == A["b"], j, "fase alterada indevidamente")
                exige(B["w"] == A["w"] + (B["tau"] if A["b"] else 0),
                       j, "evolução de w")
                if A["b"] and B["a"] == rotulos["entrega"]:
                    exige(B["r1"] and B["r2"], j, "perda após mudança de fase")
                projecao.append(B)
        # Remover apenas o salto de instrumentação deixa um traço original.
        validar_traco(S, projecao)
        return True

    return (validar_traco_recuperacao,)


@app.cell
def _(S, e_invariante, cria_recuperacao, invariante_recuperacao, mo, recuperacao,
      formatar, apresentar_prova):
    # [LLM] Demonstração no sistema estendido sem redução temporal.
    S_rec = cria_recuperacao(S, i=1)
    limite_rec = S_rec["parametros"]["P"] + S_rec["parametros"]["d_max"]
    inv_rec = invariante_recuperacao(S_rec)
    prop_rec = recuperacao(S_rec, limite_rec)
    resultados_rec = e_invariante(S_rec, inv_rec, prop_rec)
    assert all(r["estado"] == "UNSAT" for r in resultados_rec.values())
    mo.vstack([
        mo.md(f"### 6.3. Validação do prazo {formatar(limite_rec)}"),
        apresentar_prova({"Invariante de recuperação": resultados_rec}),
        mo.md("**As três obrigações são UNSAT no FOTS estendido original.**"),
    ])
    return S_rec, limite_rec, inv_rec, prop_rec, resultados_rec


@app.cell
def _(S_rec, SolverReturnedUnknownResultError, bmc, reduzir_tempos, recuperacao,
      validar_traco_recuperacao, evento, formatar, mo, rotulos):
    # [LLM] Contraexemplo ao prazo P e interpretação automática.
    from time import perf_counter as _perf_counter_rec

    P_rec = S_rec["parametros"]["P"]
    # A fusão temporal da alínea 4 preserva também b e a evolução de w.
    # O salto cessa_perdas é discreto e nunca é eliminado pela redução.
    inicio_rec = _perf_counter_rec()
    try:
        contraexemplo_rec = bmc(reduzir_tempos(S_rec), recuperacao(S_rec, P_rec), 16)
        estado_rec = "SAT" if contraexemplo_rec is not None else "UNSAT"
    except SolverReturnedUnknownResultError:
        contraexemplo_rec, estado_rec = None, "UNKNOWN"
    segundos_rec = _perf_counter_rec() - inicio_rec

    if contraexemplo_rec is None:
        raise AssertionError(
            f"Contraexemplo obrigatório para o prazo P não confirmado: "
            f"{estado_rec} até 16 transições."
        )
    else:
        _k, _traco = contraexemplo_rec
        validar_traco_recuperacao(S_rec, _traco)
        _i = S_rec["sensor_recuperacao"]
        _B = _traco[-1]
        _j = next(j for j, A in enumerate(_traco)
                  if A["a"] == rotulos["cessa_perdas"])
        _A = _traco[_j]
        assert not _A[f"s{_i}"] and _B["b"] and not _B[f"s{_i}"]
        assert _B["w"] > P_rec and _B["w"] == _B["T"] - _A["T"]
        _linhas_rec = [
            "| k | Evento | T | x | y | w | Fase | f₁ / modo |",
            "|---|---|---:|---:|---:|---:|---|---|",
        ]
        for _n, _C in enumerate(_traco):
            _val = [formatar(_C[v]) for v in ("T", "x", "y", "w")]
            _fase = "Sem perdas" if _C["b"] else "Normal"
            _modo = "SINC" if _C[f"s{_i}"] else "DESSINC"
            _linhas_rec.append("| " + " | ".join([
                str(_n), evento(_C), *_val, _fase, f"{_C[f'f{_i}']} / {_modo}",
            ]) + " |")
        _saida_rec = mo.vstack([
            mo.md(f"### 6.4. Contraexemplo para P — SAT ({_k} transições)"),
            mo.md("\n".join(_linhas_rec)),
            mo.md(
                f"As perdas cessam em T = {formatar(_A['T'])}, "
                f"com x = {formatar(_A['x'])}, y = {formatar(_A['y'])}, canal "
                f"{'TRÂNSITO' if _A['q'] else 'LIVRE'} e sensor {_i} em DESSINC. "
                f"Em T = {formatar(_B['T'])}, o sensor continua em DESSINC "
                f"e w = {formatar(_B['w'])} > {formatar(P_rec)}. A espera "
                "pelo envio e pelo atraso da entrega explica por que P é "
                "insuficiente. O traço físico e a instrumentação foram "
                f"validados. Tempo de BMC: {segundos_rec:.3f} s."
            ),
        ])
    _saida_rec
    return contraexemplo_rec, estado_rec, segundos_rec

@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 7 — alteração do período de envio.
    mo.md(r"""
    ## 7. Aumento do período de envio para 12 (R2)

    Mantemos $\delta=1$ e os restantes parâmetros originais.
    Reutilizamos o FOTS da alínea 2, sem a instrumentação de recuperação.

    Um período maior permite acumular deriva durante mais tempo entre
    receções, embora o número de perdas consecutivas permitido em
    SINC seja o mesmo. O majorante analítico aumenta de $1,01$ para
    $1,13$, mas esse aumento, por si só, não prova uma violação.
    Procuramos um contraexemplo concreto por BMC até 16 transições.
    """)
    return


@app.cell
def _(S, cria_sistema, profundidade_r2, resultados_r2, verificar_limite,
      apresentar_traco, formatar, mo, rotulos, majorante_analitico):
    # [LLM] Reutilização do modelo, BMC, validador e apresentação dos traços.
    S12 = cria_sistema(**(S["parametros"] | {"P": 12}))
    delta_r7 = "1"
    resultado_r7 = verificar_limite(S12, delta_r7, profundidade_r2)

    assert resultado_r7["estado"] == "SAT", (
        f"Esperava-se um contraexemplo para P=12: {resultado_r7['estado']}"
    )

    _k, _traco = resultado_r7["resultado"]
    _B = _traco[-1]
    _desvio = abs(_B["e1"] - _B["e2"])

    _linhas = [
        "| Sensor | Última receção | Atraso | Tempo sem correção | Erro de referência | Deriva acumulada | Erro final | Perdas |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for _i in (1, 2):
        _j = max(
            (j for j, A in enumerate(_traco)
             if A["a"] == rotulos["entrega"] and A[f"r{_i}"]),
            default=0,
        )
        _A = _traco[_j]
        _e = f"e{_i}"
        _rececao = formatar(_A["T"]) if _j else "Nenhuma (início)"
        _atraso = formatar(_traco[_j - 1]["y"]) if _j else "—"
        _linhas.append("| " + " | ".join([
            str(_i),
            _rececao,
            _atraso,
            formatar(_B["T"] - _A["T"]),
            formatar(_A[_e]),
            formatar(_B[_e] - _A[_e]),
            formatar(_B[_e]),
            str(_B[f"f{_i}"]),
        ]) + " |")

    _estado10 = resultados_r2[delta_r7]["estado"]
    _comparacao = {
        "UNSAT": "Não foi encontrada nenhuma violação dentro do horizonte.",
        "SAT": "Foi encontrado um contraexemplo dentro do horizonte.",
        "UNKNOWN": "A verificação foi inconclusiva.",
    }[_estado10]

    mo.vstack([
        mo.md(
            f"### P = 12, δ = 1 — SAT\n\n"
            f"Contraexemplo mínimo com **{_k} transições**, "
            f"validado independentemente, em T = {formatar(_B['T'])}. "
            f"O desvio é **{formatar(_desvio)} > 1**. "
            f"Tempo de BMC: {resultado_r7['segundos']:.3f} s."
        ),
        apresentar_traco(_traco),
        mo.md("### 7.1. Interpretação do contraexemplo"),
        mo.md("\n".join(_linhas)),
        mo.md(
            f"Os sensores têm {_B['f1']} e {_B['f2']} perdas consecutivas, "
            f"ambos abaixo de K = {S12['parametros']['K']}, e permanecem em SINC. "
            f"Os erros finais são {formatar(_B['e1'])} e {formatar(_B['e2'])}; "
            f"a diferença resulta dos erros de referência e da deriva "
            f"acumulada desde a última receção (ou desde o início). "
            "Um envio não corrige os relógios: a correção só ocorre "
            "quando o sensor recebe efetivamente a mensagem."
        ),
        mo.md(
            "### 7.2. Comparação dos períodos\n\n"
            f"| P | Majorante | BMC até {profundidade_r2} transições |\n"
            "|---:|---:|---|\n"
            f"| 10 | {formatar(majorante_analitico(S))} | {_estado10} |\n"
            f"| 12 | {formatar(majorante_analitico(S12))} | SAT |\n\n"
            f"Para P = 10: {_comparacao} "
            "Um resultado UNSAT limitado não constitui uma prova "
            "de segurança ilimitada. Para P = 12, o contraexemplo "
            "validado demonstra que a propriedade com δ = 1 é falsa."
        ),
    ])
    return S12, delta_r7, resultado_r7

@app.cell(hide_code=True)
def _():
    # [LLM] Experiência de eficiência computacional e escalabilidade.
    mo.md(r"""
    ## 8. Eficiência computacional e escalabilidade

    Fixamos o sistema original ($P=10$) e usamos o majorante analítico
    demonstrado na alínea 5 como tolerância. Assim, esperamos UNSAT em
    todas as profundidades e o BMC não termina antecipadamente por SAT.

    Usamos a variante com redução de passos temporais consecutivos
    justificada na alínea 4. Avaliamos o custo desta variante, não o
    do BMC sem redução. Fazemos um aquecimento a profundidade 4,
    excluído das medições, e três repetições por profundidade, cada
    uma com um novo solver.

    O tempo registado por `verificar_limite` inclui a chamada ao BMC,
    a instanciação das fórmulas, a criação do solver e as consultas.
    Não inclui a construção do FOTS reduzido, a validação concreta do
    traço nem a apresentação dos resultados. A dimensão indicada é
    o número nominal de símbolos das cópias do estado, não o número
    de operações internas do Z3. As medições são exploratórias e não
    estabelecem a complexidade assintótica do algoritmo.
    """)
    return

@app.cell
def _(S, majorante, reduzir_tempos, verificar_limite, formatar, mo):
    # [LLM] Medições e interpretação geradas a partir das execuções.
    from statistics import median as _mediana

    profundidades_escala = (8, 16, 24)
    repeticoes_escala = 3
    _S_reduzido = reduzir_tempos(S)
    _n_variaveis = len(_S_reduzido["estado"](0))

    _aquecimento = verificar_limite(_S_reduzido, majorante, 4)
    assert _aquecimento["estado"] == "UNSAT", (
        f"Aquecimento inconclusivo ou inesperado: {_aquecimento['estado']}"
    )

    resultados_escala = []
    for _k in profundidades_escala:
        _ensaios = [
            verificar_limite(_S_reduzido, majorante, _k)
            for _ in range(repeticoes_escala)
        ]
        _estados = [r["estado"] for r in _ensaios]
        assert all(e == "UNSAT" for e in _estados), (
            f"Resultados inesperados na profundidade {_k}: {_estados}"
        )
        _tempos = [r["segundos"] for r in _ensaios]
        resultados_escala.append(dict(
            profundidade=_k,
            copias=_k + 1,
            simbolos=_n_variaveis * (_k + 1),
            estado="UNSAT",
            tempos=_tempos,
            minimo=min(_tempos),
            maximo=max(_tempos),
            mediana=_mediana(_tempos),
        ))

    _linhas = [
        "| k | Cópias | Símbolos | Estado | Mín. (s) | Máx. (s) | Mediana (s) |",
        "|---:|---:|---:|---|---:|---:|---:|",
    ]
    for _r in resultados_escala:
        _linhas.append(
            f"| {_r['profundidade']} | {_r['copias']} | {_r['simbolos']} | "
            f"{_r['estado']} | {_r['minimo']:.4f} | {_r['maximo']:.4f} | "
            f"{_r['mediana']:.4f} |"
        )

    _primeiro, _ultimo = resultados_escala[0], resultados_escala[-1]
    _medianas = [r["mediana"] for r in resultados_escala]
    _tendencia = (
        "As medianas observadas são não decrescentes."
        if _medianas == sorted(_medianas)
        else "As medianas observadas não são monotonicamente crescentes."
    )

    mo.vstack([
        mo.md(
            f"**Tolerância:** {formatar(majorante)}. "
            f"**Repetições por profundidade:** {repeticoes_escala}."
        ),
        mo.md("\n".join(_linhas)),
        mo.md(
            f"As {len(profundidades_escala) * repeticoes_escala} execuções "
            "medidas devolveram UNSAT. "
            f"Entre k = {_primeiro['profundidade']} e "
            f"k = {_ultimo['profundidade']}, a mediana passou de "
            f"{_primeiro['mediana']:.4f} s para "
            f"{_ultimo['mediana']:.4f} s. "
            f"{_tendencia} A variabilidade e a dimensão limitada do "
            "ensaio impedem inferir uma lei de crescimento geral."
        ),
    ])
    return profundidades_escala, repeticoes_escala, resultados_escala

@app.cell
def _(S, S12, profundidade_r2, pesquisa_r3, profundidades_escala,
      repeticoes_escala, majorante, formatar, mo):
    # [LLM] Reprodutibilidade — versões obtidas do ambiente em execução.
    from platform import python_version as _python_version
    from importlib.metadata import version as _version
    from z3 import get_version_string as _z3_version

    _p = S["parametros"]
    _periodos = ", ".join(formatar(A["parametros"]["P"]) for A in (S, S12))
    _profundidades = ", ".join(map(str, profundidades_escala))

    mo.md(
        "## 9. Reprodutibilidade\n\n"
        "O ficheiro declara Python >= 3.14. Num ambiente Python com essa "
        "versão, as dependências e o comando de execução são:\n\n"
        "```bash\n"
        "python -m pip install marimo pysmt z3-solver\n"
        "python -m marimo run sincronizacao_relogios.py\n"
        "```\n\n"
        "### Ambiente da execução atual\n\n"
        "| Componente | Versão |\n"
        "|---|---|\n"
        f"| Python | {_python_version()} |\n"
        f"| Marimo | {_version('marimo')} |\n"
        f"| pySMT | {_version('PySMT')} |\n"
        f"| Z3 | {_z3_version()} |\n\n"
        "### Configuração das verificações\n\n"
        "| Elemento | Configuração |\n"
        "|---|---|\n"
        f"| Períodos P | {_periodos} |\n"
        f"| ρ; d_min; d_max; K | {formatar(_p['rho'])}; "
        f"{formatar(_p['d_min'])}; {formatar(_p['d_max'])}; {_p['K']} |\n"
        "| Solver | Z3 |\n"
        "| Semente | 0 no BMC e nas provas indutivas; "
        "testes locais com configuração por omissão |\n"
        "| Limite de tempo | Sem timeout explícito |\n"
        f"| Profundidade das alíneas 3, 4 e 7 | {profundidade_r2} |\n"
        "| BMC da recuperação (alínea 6) | 16 |\n"
        f"| Precisão da pesquisa binária | {formatar(pesquisa_r3['precisao'])} |\n"
        f"| Escalabilidade: profundidades | {_profundidades} |\n"
        f"| Escalabilidade: tolerância e repetições | {formatar(majorante)}; "
        f"{repeticoes_escala} por profundidade |\n"
        "| Aquecimento da escalabilidade | Profundidade 4, não medido |\n\n"
        "A aritmética dos parâmetros é racional exata. Os traços SAT "
        "podem variar entre execuções sem deixar de ser válidos; "
        "os tempos dependem do ambiente de execução."
    )
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Síntese da correspondência com o enunciado e das limitações.
    mo.md(r"""
    ## 10. Rastreabilidade e limitações

    | Requisito | Alíneas | Realização e validação |
    |---|---|---|
    | R1 | 1, 2 | Diagramas; `mestre`, `canal`, `sensor`, `compoe`, `cria_sistema` e `testar_fots` |
    | R2 | 3, 7 | `bmc`, `verificar_limite` e `validar_traco`; estados SAT/UNSAT e interpretação dos contraexemplos |
    | R3 | 4 | `maior_desvio` e `majorante_analitico`; validação da precisão e da comparação com o majorante |
    | R4 | 5, 6 | `e_invariante`, `invariante_sinc` e `invariante_recuperacao`; três obrigações indutivas |
    | R5 | 6 | `cria_recuperacao`, `recuperacao` e `validar_traco_recuperacao`; prova do prazo e contraexemplo para $P$ |

    ### Limitações

    - **BMC:** UNSAT exclui violações apenas até à profundidade
      considerada; SAT com um traço válido refuta a propriedade.
    - **Majorante:** a estimativa binária caracteriza o supremo
      limitado, dentro da precisão escolhida. O majorante analítico
      é conservador, não necessariamente ótimo, e a dedução considera
      $P>d_{max}$.
    - **Recuperação:** a passagem da propriedade de segurança para a
      recuperação efetiva pressupõe progresso temporal, excluindo
      execuções de Zenão ou que terminem prematuramente.
    - **Eficiência:** o ensaio mede a variante reduzida do BMC em
      três profundidades; não determina a complexidade assintótica
      nem o comportamento para um número arbitrário de sensores.
    """)
    return


@app.cell
def _(S, S12, resultados_r2, profundidade_r2, pesquisa_r3, majorante,
      limite_rec, contraexemplo_rec, resultado_r7, formatar, mo):
    # [LLM] Conclusão baseada nos resultados efetivos das verificações.
    _P = formatar(S["parametros"]["P"])
    _P12 = formatar(S12["parametros"]["P"])
    _k05 = resultados_r2["0.5"]["resultado"][0]
    _krec = contraexemplo_rec[0]
    _k12 = resultado_r7["resultado"][0]
    _l = formatar(pesquisa_r3["inferior"])
    _u = formatar(pesquisa_r3["superior"])

    mo.md(
        "## 11. Conclusão\n\n"
        "A composição sincronizada dos autómatos híbridos foi "
        "codificada como FOTS, utilizando desvios relativos ao mestre "
        "e aritmética racional exata. Para P = " + _P + ", o BMC "
        f"refutou a segurança com δ = 0,5 em {_k05} transições; "
        f"para δ = 1 não encontrou violações até {profundidade_r2} "
        "transições, sem demonstrar segurança ilimitada para essa "
        f"tolerância. O supremo limitado ficou no intervalo [{_l}, {_u}], "
        f"e o majorante {formatar(majorante)} foi demonstrado por "
        "invariante indutivo para qualquer número de transições.\n\n"
        f"A recuperação no prazo {formatar(limite_rec)} foi estabelecida "
        "por uma propriedade de segurança e, com progresso temporal, "
        f"ocorre efetivamente nesse prazo; o limite P foi refutado "
        f"em {_krec} transições. A parametrização permitiu ainda "
        f"demonstrar, com um contraexemplo de {_k12} transições, "
        f"que P = {_P12} viola a especificação com δ = 1. "
        "Os traços foram validados independentemente e a experiência "
        "de escalabilidade avaliou o custo do BMC reduzido."
    )
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Referências e identificação das contribuições da LLM.
    mo.md(r"""
    ## 12. Referências e utilização de ferramentas LLM

    ### Referências

    1. Lógica Computacional (2026/2027) — TP4, Exercício 2:
       Sincronização de relógios numa rede de sensores.
    2. Materiais teóricos da unidade curricular — Capítulo 5:
       Sistemas Híbridos.
    3. Lógica Computacional 2026/2027 — Trabalhos Práticos
       (regras gerais).
    4. Documento da unidade curricular — Uso de Ferramentas LLM.

    ### Contribuições da LLM

    Foi utilizado o ChatGPT como apoio à elaboração do trabalho.
    As contribuições substanciais estão assinaladas no código
    através de comentários `[LLM]`.

    | Componente | Auxílio prestado pela LLM |
    |---|---|
    | Formulação matemática | Modelação dos autómatos, composição, propriedades, majorantes e invariantes. |
    | Implementação | Geração e revisão do código Python/pySMT, dos diagramas, dos algoritmos e da instrumentação. |
    | Testes e validação | Elaboração das verificações automáticas, do validador independente e da experiência de escalabilidade. |
    | Interpretação | Análise dos traços, das obrigações de prova, dos resultados experimentais e das suas limitações. |
    | Revisão | Confronto com o enunciado, correções de rigor e consolidação da documentação. |

    ### Diálogo utilizado (código complementar)

    - [Diálogo de desenvolvimento no ChatGPT](https://chatgpt.com/share/6b2ff661-6d80-83ed-ba66-567cea91c104)
    """)
    return

if __name__ == "__main__":
    app.run()