# Auditoria especializada do sensor Rio que Sobe

Vereditos AUD-01 a AUD-09 da correção de 31/12/2026, sobre a árvore
desta passada. Cada linha traz evidência da própria disciplina, com
número medido, arquivo e comando rodado.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 design e personalidade | PASSA | Identidade de margem de rio em verde água, cartão branco de leitura e selo IoT em assets/style.css, tipografia Verdana de campo, escala do ponto em tabela e simulador como peça central, sem paleta da consultoria e sem molde genérico de dashboard |
| AUD-02 layout visual | PASSA | Screenshot desktop 1440x900, tablet 768x1024 e mobile 390x844 olhados em tests/visual-baselines, rubrica de overflow, sobreposição e corte com overflow zero nas 3 larguras e diff 0,0000 por cento contra a baseline na rodada local |
| AUD-03 UX e navegação | PASSA | Percurso exercitado: preencher nível, cota, anterior e chuva, calcular, ler estado, taxa e ação, limpar campo e ver estado vazio com próxima ação, cota zero e ver erro de leitura, carregando no HTML inicial, rótulos em todos os campos e foco visível |
| AUD-04 acessibilidade e performance | PASSA | Axe-core real com 0 violações critical ou serious nos 3 viewports, cores forçadas com CanvasText, Highlight e ButtonText, performance do núcleo com p95 aproximado de 0,001 ms e vitrine de 11901 bytes |
| AUD-05 front-end e código | PASSA | Console silencioso com escuta de console e pageerror em scripts/console_check.py e no gate visual, texto sempre por textContent, CSP restrita via meta, ruff limpo e estados vazio e erro distintos em assets/app.js |
| AUD-06 back-end, dados e segurança | PASSA | Núcleo Python validando tipo e faixa, firmware ESP32 com watchdog de 15 segundos alimentado só com saúde provada, CodeQL Python e JavaScript, Semgrep, gitleaks, TruffleHog, pip-audit, Socket, SBOM CycloneDX, canário https plantado e conferido sem acesso |
| AUD-07 full-stack e contratos | PASSA | Contrato ponta a ponta entre simulador web, núcleo Python e firmware com a mesma regra de limiares de 70, 85 e 100 por cento e taxa de 0,30 metro por hora, fluxo principal e de erro exercitados no navegador e na suíte de 14 testes |
| AUD-08 arsenal aplicado | PASSA | Cadeia referência, decisão e evidência em docs/ESPECIALISTAS.md: home-assistant para controle local sem nuvem, nanopb para firmware enxuto sem credencial e prometheus para série temporal de nível como base do alerta por taxa |
| AUD-09 cético independente | PASSA | Refutação tentada: canário em http que o detector https reprovava, estado vazio ausente, CSP ausente na vitrine, watchdog inexistente com delay de 60 segundos mascarando travamento e teste de contrato varrendo node_modules foram achados, corrigidos e re-verificados com suíte, axe, screenshot e simulação de travamento, sem supressão de scanner |
