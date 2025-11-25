import streamlit as st
import random
import time
import math
import requests
import json
from datetime import datetime
from pathlib import Path

# -------------------------
# Configuração da página
# -------------------------
st.set_page_config(page_title="Portfólio Simples", layout="wide")
st.title("📘 Portfólio de Programação — Alex Pereira")
st.markdown(
    "Portifólio desenvolvido para a disciplina de Construção de Algoritmos. "
    "Para navegar basta utilizar o menu lateral.\n"
    "- OBS: Devido algumas permissões necessárias, alguns projetos podem constar algum tipo de erro."
)

# pasta para arquivos
STORAGE = Path("storage")
STORAGE.mkdir(exist_ok=True)

# exemplo de imagem (arquivo enviado na conversa)
EXAMPLE_IMAGE_PATH = "/mnt/data/ebc931aa-69be-4260-873c-ff2b690cc167.png"

# -------------------------
# Funções utilitárias
# -------------------------
def busca_sequencial(lista, alvo):
    """Procura elemento por elemento (O(n)). Retorna índice ou -1."""
    for i, v in enumerate(lista):
        if v == alvo:
            return i
    return -1

def busca_binaria(lista, alvo):
    """Busca binária em lista ordenada (O(log n)). Retorna índice ou -1."""
    l, r = 0, len(lista) - 1
    while l <= r:
        m = (l + r) // 2
        if lista[m] == alvo:
            return m
        if lista[m] < alvo:
            l = m + 1
        else:
            r = m - 1
    return -1

def fatorial(n):
    """Fatorial recursivo (exemplo educativo)."""
    if n <= 1:
        return 1
    return n * fatorial(n - 1)

def list_storage_files():
    return sorted([p.name for p in STORAGE.iterdir() if p.is_file()])

def save_text(name: str, content: str):
    if not name:
        raise ValueError("Nome inválido")
    path = STORAGE / name
    path.write_text(content, encoding="utf-8")
    return path

def read_text(name: str) -> str:
    path = STORAGE / name
    if not path.exists():
        raise FileNotFoundError("Arquivo não encontrado")
    return path.read_text(encoding="utf-8")

def delete_text(name: str) -> bool:
    path = STORAGE / name
    if path.exists():
        path.unlink()
        return True
    return False

def geocode_city(city: str):
    """Geocoding leve usando Open-Meteo geocoding API."""
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    r = requests.get(url, timeout=6)
    r.raise_for_status()
    data = r.json()
    if "results" in data and data["results"]:
        return data["results"][0]  # contém latitude, longitude, name, country
    return None

def fetch_current_weather(lat: float, lon: float):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    r = requests.get(url, timeout=6)
    r.raise_for_status()
    return r.json().get("current_weather", {})

# -------------------------
# Layout: menu lateral
# -------------------------
section = st.sidebar.selectbox(
    "Selecione a seção",
    [
        "Resumo",
        "Decisão e Repetição",
        "Vetores e Matrizes",
        "Funções e Bibliotecas",
        "Registros (dicionários)",
        "Arquivos em Disco",
        "Recursividade",
        "Busca Sequencial vs Binária (comparação)",
        "API de Clima",
        "Consulta CEP (ViaCEP)"  # <--- NOVA PÁGINA AQUI
    ],
)

# -------------------------
# Resumo
# -------------------------
if section == "Resumo":
    st.header("Resumo do Portfólio")
    st.markdown(
        "- Projetos desenvolvidos de acordo com a matéria em sala de aula.\n"
        "- Cada seção tem um `expander` com explicação sobre o que foi feito no tópico.\n"
        "- Implementações e documentação simples, focando na didática e no entendimento.\n\n")
    st.header("Tópicos abordados:")
    st.markdown(
        "- Decisão e Repetição\n" 
        "- Vetores e Matrizes\n" 
        "- Funções e Bibliotecas\n" 
        "- Registros\n" 
        "- Arquivos em Disco\n" 
        "- Recursividade\n" 
        "- Complexidade de tempo do algoritmo (Big O)\n" 
        "- Uso de APIs externas"
    )
    if Path(EXAMPLE_IMAGE_PATH).exists():
        st.image(EXAMPLE_IMAGE_PATH, caption="Recurso exemplo (incluso)", width=320)

# -------------------------
# Decisão e Repetição
# -------------------------
elif section == "Decisão e Repetição":
    st.header("Decisão e Repetição")
    with st.expander("O que isto demonstra? (explicação média)"):
        st.write(
            "Mostra como o programa toma decisões usando `if/else` (por exemplo, saber "
            "se um número é par) e como executar a mesma ação várias vezes com loops "
            "(`for` ou `while`). Esses dois conceitos são a base para expressar lógica."
        )

    n = st.number_input("Digite um número inteiro N (p/ exemplos):", value=7, step=1)
    st.subheader("Decisão (par/ímpar)")
    if n % 2 == 0:
        st.success(f"{n} é PAR")
    else:
        st.info(f"{n} é ÍMPAR")

    st.subheader("Repetição (contagem até N)")
    st.write(list(range(1, int(n) + 1)))

# -------------------------
# Vetores e Matrizes
# -------------------------
elif section == "Vetores e Matrizes":
    st.header("Vetores e Matrizes")
    with st.expander("O que isto demonstra? (explicação média)"):
        st.write(
            "Vetor = lista simples de valores. Matriz = lista de listas (tabela). "
            "Aqui você cria vetores/matrizes manualmente ou com valores aleatórios e "
            "veja medidas básicas (soma, média, máximo, mínimo)."
        )

    st.subheader("Vetor")
    v_size = st.number_input("Tamanho do vetor", min_value=1, max_value=200, value=5)
    v_auto = st.checkbox("Preencher vetor com valores aleatórios", value=True, key="v_auto")
    if v_auto:
        vetor = [random.randint(0, 100) for _ in range(v_size)]
    else:
        vetor = [st.number_input(f"V[{i}]", value=0, key=f"v_{i}") for i in range(v_size)]
    st.write("Vetor:", vetor)
    if vetor:
        st.write("Soma:", sum(vetor), "— Média:", sum(vetor)/len(vetor), "— Máx:", max(vetor), "— Mín:", min(vetor))

    st.markdown("---")
    st.subheader("Matriz")
    m_r = st.number_input("Linhas", min_value=1, max_value=50, value=3)
    m_c = st.number_input("Colunas", min_value=1, max_value=50, value=3)
    m_auto = st.checkbox("Preencher matriz aleatoriamente", value=True, key="m_auto")
    if m_auto:
        matriz = [[random.randint(0, 99) for _ in range(m_c)] for _ in range(m_r)]
    else:
        matriz = []
        for r in range(m_r):
            row = []
            for c in range(m_c):
                row.append(st.number_input(f"M[{r}][{c}]", value=0, key=f"m_{r}_{c}"))
            matriz.append(row)
    st.write("Matriz:")
    st.table(matriz)
    flat = [val for row in matriz for val in row]
    if flat:
        st.write("Soma:", sum(flat), "— Média:", sum(flat)/len(flat), "— Máx:", max(flat), "— Mín:", min(flat))

# -------------------------
# Funções e Bibliotecas
# -------------------------
elif section == "Funções e Bibliotecas":
    st.header("Funções e Bibliotecas")
    with st.expander("O que isto demonstra? (explicação média)"):
        st.write(
            "Funções são blocos reutilizáveis de código; bibliotecas (modulos) trazem funcionalidades "
            "prontas (ex.: `requests` para chamadas HTTP). Abaixo, um exemplo simples de função (soma) e uso de datetime."
        )

    a = st.number_input("A", value=3)
    b = st.number_input("B", value=4)
    if st.button("Somar A + B"):
        st.success(f"A + B = {a + b}")
    st.write("Hora do sistema:", datetime.now().strftime("%d/%m/%Y %H:%M:%S"))

# -------------------------
# Registros (dicionários)
# -------------------------
elif section == "Registros (dicionários)":
    st.header("Registros (dicionários)")
    with st.expander("O que isto demonstra? (explicação média)"):
        st.write(
            "Um registro agrupa campos relacionados — em Python usamos dicionários. "
            "Ex.: {'nome': 'Ana', 'idade': 20}. A seção permite criar e opcionalmente salvar este registro."
        )

    nome = st.text_input("Nome")
    idade = st.number_input("Idade", min_value=0, value=20)
    curso = st.text_input("Curso")
    if st.button("Criar registro"):
        registro = {"nome": nome or "N/A", "idade": int(idade), "curso": curso or "N/A"}
        st.json(registro)
        if st.checkbox("Salvar registro em storage (registro.json)?", key="save_reg"):
            try:
                save_text("registro.json", json.dumps(registro, ensure_ascii=False, indent=2))
                st.success("Registro salvo em storage/registro.json")
            except Exception as e:
                st.error(f"Erro ao salvar: {e}")

# -------------------------
# Arquivos em disco
# -------------------------
elif section == "Arquivos em Disco":
    st.header("Arquivos em Disco")
    with st.expander("O que isto demonstra? (explicação média)"):
        st.write(
            "Demonstra operações básicas de arquivos: listar, criar, ler e excluir. "
            "Os arquivos ficam na pasta `storage/` do projeto (isolado)."
        )

    op = st.selectbox("Ação", ["Listar", "Criar", "Ler", "Excluir"])
    if op == "Listar":
        files = list_storage_files()
        if not files:
            st.info("Nenhum arquivo salvo ainda.")
        else:
            st.write("Arquivos em storage/:")
            for f in files:
                st.write("- ", f)
    elif op == "Criar":
        fname = st.text_input("Nome do arquivo (ex: nota.txt)")
        content = st.text_area("Conteúdo")
        if st.button("Salvar arquivo"):
            try:
                path = save_text(fname, content)
                st.success(f"Arquivo salvo: {path}")
            except Exception as e:
                st.error(f"Erro: {e}")
    elif op == "Ler":
        files = list_storage_files()
        if not files:
            st.info("Nenhum arquivo para abrir.")
        else:
            choice = st.selectbox("Escolha o arquivo", files)
            if st.button("Abrir arquivo"):
                try:
                    text = read_text(choice)
                    st.code(text, language="text")
                except Exception as e:
                    st.error(f"Erro: {e}")
    elif op == "Excluir":
        files = list_storage_files()
        if not files:
            st.info("Nenhum arquivo para excluir.")
        else:
            choice = st.selectbox("Escolha o arquivo", files)
            if st.button("Excluir arquivo"):
                ok = delete_text(choice)
                if ok:
                    st.success("Arquivo excluído.")
                else:
                    st.error("Falha ao excluir.")

# -------------------------
# Recursividade
# -------------------------
elif section == "Recursividade":
    st.header("Recursividade")
    with st.expander("O que isto demonstra? (explicação média)"):
        st.write(
            "Recursividade é quando uma função chama a si mesma. Útil para problemas que se dividem em subproblemas. "
            "Exemplo clássico: cálculo do fatorial (n!)."
        )

    n = st.number_input("Calcular fatorial de (n):", min_value=0, value=5)
    if st.button("Calcular fatorial"):
        try:
            st.success(f"{n}! = {fatorial(int(n))}")
        except RecursionError:
            st.error("Erro: recursão muito profunda para este n.")

# -------------------------
# Busca sequencial vs binária (comparação)
# -------------------------
elif section == "Busca Sequencial vs Binária (comparação)":
    st.header("Comparação: Busca Sequencial vs Busca Binária")
    with st.expander("O que isto demonstra? (explicação média)"):
        st.write(
            "A comparação mostra o tempo real para procurar um elemento em uma lista grande "
            "usando dois métodos: sequencial (verifica cada item) e binária (divide a busca ao meio). "
            "A busca binária exige que a lista esteja ordenada e, em geral, é muito mais rápida."
        )

    size = st.slider("Tamanho da lista para teste (ajuste conforme CPU):", 1_000, 2_000_000, 200_000, step=10_000)
    st.write("Dica: quanto maior o tamanho, mais evidente fica a diferença — mas pode demorar mais para a busca sequencial.")
    if st.button("Executar comparação"):
        lst = list(range(size))  # lista ordenada
        target = random.choice(lst)

        t0 = time.perf_counter()
        idx_seq = busca_sequencial(lst, target)
        t_seq = time.perf_counter() - t0

        t0 = time.perf_counter()
        idx_bin = busca_binaria(lst, target)
        t_bin = time.perf_counter() - t0

        st.write(f"Alvo: {target} — idx_seq: {idx_seq}, idx_bin: {idx_bin}")
        st.metric("Tempo - Busca Sequencial", f"{t_seq:.6f} s")
        st.metric("Tempo - Busca Binária", f"{t_bin:.6f} s")
        if t_bin > 0:
            st.write(f"A busca sequencial levou {t_seq / t_bin:.1f}× o tempo da busca binária")

# -------------------------
# API de clima (simples)
# -------------------------
elif section == "API de Clima":
    st.header("API de Clima (Open-Meteo) — Consulta por cidade")
    with st.expander("O que isto demonstra? (explicação média)"):
        st.write(
            "Mostra como chamar uma API pública para obter dados: "
            "fazemos geocoding (nome → coordenadas) e pedimos o clima atual (temperatura e vento). "
            "Open-Meteo não exige chave para este uso básico."
        )

    city = st.text_input("Nome da cidade (ex: São Paulo, London):")
    if st.button("Buscar clima"):
        if not city.strip():
            st.error("Digite uma cidade válida.")
        else:
            try:
                geo = geocode_city(city.strip())
                if not geo:
                    st.error("Cidade não encontrada (verifique ortografia).")
                else:
                    st.write(f"Local: {geo.get('name')}, {geo.get('country')}")
                    weather = fetch_current_weather(geo["latitude"], geo["longitude"])
                    if not weather:
                        st.error("Não foi possível obter o clima.")
                    else:
                        st.success(f"Temperatura atual: {weather.get('temperature')} °C")
                        st.write(f"Velocidade do vento: {weather.get('windspeed')} km/h")
                  
            except requests.HTTPError as he:
                st.error(f"Erro HTTP: {he}")
            except Exception as e:
                st.error(f"Erro: {e}")

# -------------------------
# 🚀 NOVA PÁGINA — Consulta CEP (ViaCEP)
# -------------------------
elif section == "Consulta CEP (ViaCEP)":
    st.header("Consulta de CEP — API ViaCEP")

    with st.expander("O que isto demonstra? (explicação média)"):
        st.write("""
        Esta página demonstra o uso da API pública **ViaCEP**, que retorna dados de endereço a partir de um CEP.

        O processo funciona assim:
        - O programa envia uma requisição HTTP para a API
        - A resposta chega em formato JSON
        - Extraímos o *logradouro* e a *UF*
        - Filtramos apenas os CEPs do estado de SP
        """)

    def consulta_cep(cep):
        url = f"https://viacep.com.br/ws/{cep}/json/"
        res = requests.get(url)
        res = res.json()
        return (res['logradouro'], res['uf'])

    lista_cep = [
        "13186642",
        "13178574",
        "13188020",
        "13184321",
        "20720293"
    ]

    st.subheader("Lista de CEPs consultados")
    st.write(lista_cep)

    if st.button("Consultar CEPs"):
        resultado = []

        for cep in lista_cep:
            logradouro, uf = consulta_cep(cep)
            if uf == "SP":
                resultado.append((cep, logradouro, uf))

        st.subheader("Resultados — Somente CEPs do estado de SP:")
        if resultado:
            for cep, logradouro, uf in resultado:
                st.success(f"CEP: {cep} — Rua: {logradouro} — UF: {uf}")
        else:
            st.info("Nenhum dos CEPs pertence ao estado de SP.")

# -------------------------
# Rodapé
# -------------------------
st.markdown("---")
st.caption("Portifolio - Alex Pereira")
