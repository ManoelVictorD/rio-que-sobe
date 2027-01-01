# Especialistas e arsenal aplicado: rio-que-sobe

Arsenal é para aplicar. Cada referência abaixo sustentou uma decisão
deste produto, com a evidência nomeada no repositório. Referências
de 31/12/2026 vêm da fila A108 da varredura do arsenal.

| Referência estudada | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| home-assistant/core | Controle local e privacidade primeiro: sirene local sem depender de nuvem | firmware/rio_que_sobe.ino |
| nanopb/nanopb (A108) | Firmware enxuto para microcontrolador, sem credencial no código | firmware/rio_que_sobe.ino e docs/BANCADA.md |
| prometheus/prometheus | Série temporal de nível como base do alerta por taxa de subida | src/rio_sobe.py |

N/A nomeado: referência de 3D imersivo da varredura A108 não se aplica
a este tipo sem superfície 3D; identidade e acessibilidade dela entram
pelos critérios A92/A100/A101 já aplicados na vitrine.

## Vereditos ESP-01 a ESP-21

Correção de 31/12/2026, cada linha com PASSA ou N/A na própria linha
e evidência específica deste sensor de rio.

| ID | Departamento | Veredito | Referência, decisão e evidência |
|---|---|---|---|
| ESP-01 | Produto e requisitos | PASSA | Chuva de 100 a 300 mm no RS entre 21 e 28/12/2026 e rio Quaraí em risco muito alto, fonte INMET com validade até 2027-03-31, alerta local por nível sem depender de nuvem |
| ESP-02 | Arquitetura de software | PASSA | Mesma regra em três superfícies auditáveis: src/rio_sobe.py, assets/app.js e firmware/rio_que_sobe.ino, sem servidor e sem conta |
| ESP-03 | UX, UI e design system | PASSA | Simulador com quatro campos rotulados, resultado com fundamento, escala do ponto, estados carregando, vazio e erro, identidade verde água própria |
| ESP-04 | Front-end | PASSA | Console silencioso, CSP via meta, texto por textContent, axe 0 critical ou serious e regressão visual nos 3 tamanhos |
| ESP-05 | Back-end e API | N/A | Sem servidor, API ou banco: superfície inexistente, validação local no núcleo Python e no simulador |
| ESP-06 | Dados e BI | PASSA | Série de nível e taxa de subida como base do alerta, fonte e recorte declarados, frescor com gate até 2027-03-31 |
| ESP-07 | Mobile | PASSA | Vitrine responsiva conferida em 390, 768 e 1440 com screenshot olhado e overflow zero, uso em campo pelo navegador do celular |
| ESP-08 | Desktop | N/A | Sem aplicativo desktop empacotado: superfície inexistente |
| ESP-09 | IoT e embarcado | PASSA | ESP32 com watchdog de hardware de 15 segundos, alimento só com leitura válida, sirene aplicada e serial ok, teste de travamento com reinício no timeout |
| ESP-10 | Cloud, DevOps e SRE | PASSA | Pages por workflow, uptime horário com issue, ZAP semanal, runbook do ponto de medição, drill de rollback com RTO medido, custo zero |
| ESP-11 | Segurança ofensiva | PASSA | Fuzz de 3000 entradas, cota zero e leitura não numérica caem em erro declarado, campo vazio cai em estado vazio sem inventar classificação |
| ESP-12 | Segurança defensiva e AppSec | PASSA | CodeQL nas duas linguagens, Semgrep, gitleaks, TruffleHog, pip-audit, Socket, SBOM, Actions por SHA com actions.lock, canário https com trava |
| ESP-13 | Privacidade, LGPD e governança de IA Aplicada | PASSA | Nenhum dado sai da máquina, sem conta, sem credencial no firmware, provisionamento local declarado |
| ESP-14 | QA e testes em todas as camadas | PASSA | Matriz A65 com 14 testes, cobertura 100 sobre src com piso 95, mutação com mutante morto, axe, visual, links, watchdog e rollback |
| ESP-15 | Performance | PASSA | Núcleo com p95 aproximado de 0,001 ms por chamada, vitrine de 11901 bytes, leitura do sensor em intervalo de 60 segundos sem bloquear o watchdog |
| ESP-16 | Acessibilidade | PASSA | Axe 0 critical ou serious, rótulos conferidos no QA visual, foco visível, cores forçadas com cores de sistema, estado nunca só por cor |
| ESP-17 | Código limpo e higiene | PASSA | Ruff limpo, mypy sem problema, arquivos abaixo de 800 linhas, cache e node_modules fora do versionamento |
| ESP-18 | Documentação e DX | PASSA | README, metodologia, bancada, matriz de testes, runbook, incidente, auditoria especializada e arsenal aplicado |
| ESP-19 | Release e supply chain | PASSA | SBOM CycloneDX, Dependabot pip, npm e Actions com cooldown, lockfile da ferramenta axe, pre-commit com gitleaks |
| ESP-20 | Observabilidade e incidente | PASSA | Uptime, security.txt, plano de incidente centrado em alerta errado, runbook por sintoma e escalação para Defesa Civil em evento real |
| ESP-21 | Dados, ML e IA Aplicada | N/A | Sem modelo de ML ou IA própria: limiar determinístico auditável, superfície de modelo inexistente |
