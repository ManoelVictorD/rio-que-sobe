# Rio que Sobe

Sensor ESP32 de nível e chuva com limiares por ponto, taxa de subida, escalonamento local e simulador completo sem hardware.

**Vitrine:** https://manoelvictord.github.io/rio-que-sobe/
**Tipo:** IoT · **Licença:** MIT · **Custo:** zero

## A dor

Chuva de 100 a 300 mm prevista no RS entre 21 e 28/12/2026 e rio Quaraí com risco muito alto de inundação, sem aviso local por nível.

## Fonte e recorte

INMET e análise de mercado de 26/12/2026: chuva de 100 a 300 mm no RS entre 21 e 28/12/2026 e risco muito alto no rio Quaraí. Dados conferidos em 31/12/2026, com validade de revisão até
2027-03-31; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

14 testes com cobertura de 100 por cento sobre o núcleo e piso de 95,
watchdog de 15 segundos provado em simulação de travamento, mutação
dirigida, fuzz de 3000 entradas, ruff, mypy, axe e regressão visual nos
três tamanhos, links íntegros, CodeQL, Semgrep, Gitleaks, TruffleHog,
SBOM, ZAP semanal e Scorecard no CI. Matriz em `docs/MATRIZ-TESTES.md`,
operação do ponto em `docs/RUNBOOK.md` e auditoria em
`docs/AUDITORIA-ESPECIALIZADA.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção: https://canarytokens.com/tags/static/y80ykoqc12dow68bxdytdjvto/index.html -->
