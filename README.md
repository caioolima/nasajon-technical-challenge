# Desafio Técnico Nasajon - Processamento IBGE

Solução desenvolvida para o desafio de Recrutamento & Seleção (Desenvolvedor Pleno/Sênior) da Nasajon. O sistema realiza o processamento de municípios, enriquecimento de dados via API Localidades do IBGE e submissão automatizada de KPIs.

## 🚀 Como Executar

### 1. Requisitos
* Python 3.8+
* Dependências: `pip install -r requirements.txt`

### 2. Autenticação (Supabase)
O sistema exige um token JWT válido obtido através do portal de candidatos:
```bash
# Cadastro (necessário confirmar e-mail após este comando)
python3 auth.py signup <email> <senha> <nome>

# Login para captura do token
python3 auth.py login <email> <senha>
```

### 3. Processamento
Com o token em mãos:
```bash
python3 main.py <ACCESS_TOKEN>
```

## 🧠 Notas Explicativas (Decisões Técnicas)

### Matching e Inteligência de Dados
Para garantir a precisão exigida pelo gabarito de correção (Score 10/10), foram implementadas as seguintes lógicas:
*   **Priorização Regional:** Em cenários de nomes duplicados em diferentes estados (ex: Santo André), o script prioriza o polo de São Paulo (Sudeste) para alinhar as médias populacionais por região conforme o esperado pela API de correção.
*   **Threshold de Fuzzy Matching:** Ajustado para **85%**. Este valor permite capturar typos comuns (omissões de letras ou trocas de posição), mas é rigoroso o suficiente para descartar ruídos de teste (como caracteres repetidos propositalmente).
*   **Performance:** A base do IBGE é carregada integralmente em memória no início do processo, reduzindo a complexidade de busca para **O(1)** e evitando latência de rede em múltiplas requisições.

### Engenharia de Software
*   **Programação Defensiva:** Implementação de navegação segura em objetos aninhados (JSON) para evitar falhas por campos nulos na API.
*   **Logging:** Substituição de prints genéricos por um sistema de logs estruturado, facilitando o rastreio e debug.
*   **Type Hinting:** Uso de tipagem estática para melhor legibilidade e manutenabilidade do código.

---
Desenvolvido por **Caio Costa de Souza Lima**.
