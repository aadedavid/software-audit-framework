# Contribuindo com SAF

Obrigado pelo interesse. Este guia descreve como contribuir.

## Como contribuir

### 1. Reportar problemas

Abra uma issue com:
- **Título claro** ("template `seguranca.md` linha 47 está inconsistente")
- **Contexto:** o que estava tentando fazer
- **Esperado vs. observado**
- **Versão do SAF** (commit hash ou tag)

### 2. Sugerir melhorias

Antes de abrir PR grande, abra uma issue de **discussão** primeiro. Coisas pequenas (typo, ajuste de wording) vão direto pra PR.

### 3. Submeter PR

```bash
git clone https://github.com/<seu-user>/saf.git
git checkout -b feat/minha-melhoria
# ... edita ...
git commit -m "feat: descrição clara"
git push origin feat/minha-melhoria
# abrir PR contra main
```

PRs precisam:
- Mensagem em conventional commits (`feat:`, `fix:`, `docs:`, `refactor:`)
- Referenciar issue se aplicável
- Atualizar `CHANGELOG.md` em "Unreleased"

## Áreas que precisam de ajuda

**Alta prioridade:**

- 🌐 Tradução de templates pra inglês e espanhol
- 🔧 Scripts de auto-coleta de evidências por linguagem
  - `scripts/collect-node.sh` (Next, Express, NestJS, Bun)
  - `scripts/collect-python.sh` (Django, FastAPI, Flask)
  - `scripts/collect-go.sh`, `scripts/collect-rust.sh`, `scripts/collect-java.sh`
- 📚 Casos de uso em outros stacks (Rails, .NET, PHP)
- 🧪 Exemplos de auditorias reais anonimizados
- 📊 Comparações com frameworks similares (CMMI, COBIT, ITIL)

**Média prioridade:**

- Rubricas detalhadas por dimensão de completude
- Calculadora online do Maturity Score
- Plugin VS Code / IntelliJ
- Integração CI (GitHub Action, GitLab CI)

## Estilo de escrita

### Documentação técnica

- **Português brasileiro** (padrão do projeto)
- **Sentence case** em títulos: "Como medir performance" (não "Como Medir Performance")
- **Sem travessão (—)** em frases. Use vírgula ou hífen.
- **Sem emojis** em conteúdo técnico publicável (exceto quando ajuda visualmente, como tabelas de status)
- Termos técnicos em inglês quando padrão de mercado, em itálico se dentro de texto português: *latency budget*, *circuit breaker*

### Templates

- **Evidence-based:** todo achado tem evidência rastreável (arquivo:linha)
- **Pesos declarados:** se mudar peso, justificar
- **Rubrica concreta:** não escreva "boa documentação"; escreva "README executável quickstart funciona em clone limpo"

## Processo de release

1. PRs vão pra branch `main`
2. Tagged releases seguem **semver** (`v3.0.0`, `v3.1.0`)
3. CHANGELOG atualizado em cada PR (seção `## [Unreleased]`)
4. Maintainer faz release manual quando há crítico mass

## Maintainers

- @aadedavid (criador original)

## Código de conduta

Seja respeitoso. Crítica técnica é bem-vinda; ataque pessoal não.

## Licença

Contribuições são licenciadas sob MIT (ver `LICENSE`).
