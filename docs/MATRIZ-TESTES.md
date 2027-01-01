# Matriz de testes do sensor Rio que Sobe

Matriz de camadas A65 deste repositório, com evidência executável por
camada e N/A somente por superfície inexistente. Números medidos na
correção de 31/12/2026 sobre a árvore desta passada.

| Camada | Como é exercitada | Evidência e número |
|---|---|---|
| Unidade do núcleo | tests/test_core.py sobre src/rio_sobe.py | limiares de 70, 85 e 100 por cento da cota, subida rápida e inválidos |
| Watchdog de firmware | tests/test_watchdog.py com simulação de travamento | timeout de 15 segundos, alimento só com saúde provada, reinício no timeout e 120 ciclos saudáveis sem reinício |
| Contrato de conteúdo | tests/test_contract.py e scripts/quality.py | fonte e validade 2027-03-31, pt-BR, viewport, sem marcação montada com dado externo |
| Cobertura com limiar | coverage sobre src com fail_under 95 em pyproject.toml | medido 100 por cento, 43 comandos e 14 branches sem falta |
| Mutação dirigida | mutante do limiar de alerta em cópia temporária | mutante morto pela suíte em scripts/mutation_check.py |
| Fuzz | 3000 entradas estranhas determinísticas no núcleo | scripts/fuzz_check.py verde |
| Lint e tipos | ruff e mypy sobre src, tests e scripts | ruff limpo e mypy sem problema em 2 arquivos de src |
| Acessibilidade | axe-core real de tools-axe no Chromium | 0 violações critical ou serious em desktop 1440, tablet 768 e mobile 390 |
| Regressão visual | screenshot contra baseline em tests/visual-baselines, teto de diff de 5 por cento | diff 0,0000 por cento nos três tamanhos na rodada local |
| QA visual e console | scripts/qa_visual.py e scripts/console_check.py | 3 larguras sem overflow, rótulos ok, console silencioso |
| Estados da interface | carregando no HTML, vazio sem leitura e erro com cota zero exercitados no navegador | scripts/visual_regression.py |
| Performance | orçamento do núcleo e da vitrine | p95 aproximado de 0,001 ms por chamada e vitrine de 11901 bytes |
| Links da vitrine | interno, âncora, imagem e externo com abridor só HTTP e HTTPS | scripts/check-links.py com auto-teste de 3 defeitos em fixture |
| Rollback | drill com RTO medido | scripts/drill_rollback.py, RTO de 0,009 s na rodada local |
| Segurança no CI | CodeQL Python e JavaScript, Semgrep, gitleaks, TruffleHog, pip-audit, Socket, SBOM CycloneDX, Scorecard e ZAP semanal | workflows em .github/workflows |
| HIL físico completo | N/A nesta entrega sem bancada montada: roteiro em docs/BANCADA.md e regra provada em simulador, núcleo e teste de watchdog | superfície física ainda não montada, declarada |
| Carga de servidor | N/A, sem servidor próprio: vitrine estática e medição local | superfície inexistente |
| Conta e sessão | N/A, sem login e sem coleta de dado pessoal | superfície inexistente |

Baseline visual só muda com screenshot olhado e registrado. Limiar de
cobertura sobe quando a medição sustentar, nunca desce para passar.
