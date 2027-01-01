# Modelo de ameaças: Rio que Sobe

## Superfícies

Vitrine estática no GitHub Pages, núcleo Python local e arquivos de dados do
recorte. Sem servidor próprio, sem conta, sem coleta de dado pessoal.

| Ameaça | Controle | Teste |
|---|---|---|
| Entrada maliciosa quebra a regra | Validação de tipo e faixa no núcleo, erro declarado | Testes unitários e fuzz de 3000 entradas |
| Dado externo injeta marcação na interface | Sem innerHTML; texto sempre por textContent | Gate de contrato e QA visual |
| Fonte vence e o número apodrece | Validade 2027-03-31 com gate que falha ao vencer | Workflow de frescor |
| Segredo vaza no repositório | Gitleaks, TruffleHog, secret scanning e push protection | Workflows de secret scan |
| Dependência vulnerável | Dependabot, pip-audit, dependency review e SBOM | CI de dependências |
| Cópia silenciosa do repositório | Canário de detecção plantado e conferido sem acesso | Workflow canary-trava |
| Console poluído esconde erro real | Console silencioso como gate | console-check e QA visual |

## N/A justificados

Autenticação, sessão e banco de dados: superfície inexistente nesta entrega
local e estática. HIL físico completo: roteiro de bancada em
docs/BANCADA.md, com watchdog e limiares provados em teste e simulador.

Tripwire de detecção (nunca acessar): https://canarytokens.com/tags/static/y80ykoqc12dow68bxdytdjvto/index.html

## Cobertura por catálogo A57 a A64

- A57 catálogo de ameaças: superfícies são vitrine estática, núcleo
  Python local e firmware ESP32 no ponto de medição. Ameaças
  aplicáveis são leitura falsa, sirene que não toca, sensor travado
  fingindo rio calmo, cópia indevida e dado de fonte vencido.
- A58 ASVS: nível 1 aplicável à vitrine sem autenticação nem dado
  sensível. Níveis 2 e 3 são N/A sem conta, sessão ou API.
- A59 LLM, agente e MCP: N/A, sem modelo ou agente no produto. A
  classificação por limiar é determinística e igual no simulador, no
  núcleo Python e no firmware.
- A60 KEV e inventário: SBOM CycloneDX no CI, pip-audit, Socket
  Firewall sobre as dependências de teste e Dependabot pip, npm da
  ferramenta axe e Actions, todos com cooldown de sete dias.
- A61 SLSA e proveniência: sem binário público assinado; o firmware é
  esboço de bancada versionado e o SBOM fica como artefato do CI.
- A62 nuvem, Kubernetes, IoT, mobile e desktop: IoT é a superfície
  central, com watchdog de hardware de 15 segundos alimentado só com
  saúde provada. Nuvem própria, Kubernetes e aplicativo nativo são
  N/A por superfície inexistente.
- A63 humano: comunidade ribeirinha pode confiar no simulador como se
  fosse medição oficial. A tela declara simulador sem hardware, fonte
  INMET com data e validade, e a ação recomendada nunca substitui a
  Defesa Civil.
- A64 detecção e resposta exercitada: INCIDENT-RESPONSE.md, uptime
  horário da vitrine, canário A49 com trava https, ZAP semanal contra
  o site publicado e drill de rollback com RTO medido.

## Matriz de testes A65

Camadas e evidência em docs/MATRIZ-TESTES.md. Resumo executável: 14
testes com cobertura de 100 por cento sobre src e piso de 95, mutação
dirigida com mutante morto, fuzz de 3000 entradas, axe sem violação
critical ou serious nos três tamanhos, regressão visual com baseline
versionada e watchdog provado em simulação de travamento. Carga de
servidor próprio e conta de usuário são N/A por superfície inexistente.
