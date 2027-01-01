# Runbook do ponto de medição Rio que Sobe

Quem opera este produto não opera um site: opera um ponto de rio com
sensor, sirene e uma comunidade que precisa ouvir o alerta antes da
água chegar na casa baixa. A vitrine web é o simulador e o espelho da
regra. Este runbook separa os dois mundos para ninguém diagnosticar
sensor com ferramenta de página, nem página com multímetro.

## Subida do ponto e da vitrine

No ponto físico, conferir alimentação do ESP32, cabo do sensor
ultrassônico, posição sobre a lâmina de água e sirene no pino 25
antes de energizar. Ao ligar, a serial em 115200 precisa mostrar
leituras com nível, fração da cota, taxa e alerta a cada minuto. Se a
serial mostrar leitura inválida repetida, o watchdog de 15 segundos
vai reiniciar o aparelho: isso é o comportamento certo com sensor
desligado ou fora da faixa, e a subida só termina quando a leitura
volta a ser finita e dentro da faixa física. Na vitrine, a publicação
sai do commit na main pelo workflow Deploy Pages, que monta a pasta
_site com index, assets e `.well-known/security.txt`. Depois de subir,
abrir a página, manter nível 3,4 e cota 4, e confirmar estado de
atenção com sirene recomendada pela taxa de subida.

## Saúde observada em três lugares

Na serial do ponto, saúde é leitura válida a cada minuto e nenhum
reinício por watchdog. Reinício repetido com rio calmo significa
sensor, cabo, alimentação ou cota mal configurada, nunca motivo para
desligar o watchdog. No repositório, saúde é CI verde com 14 testes,
cobertura de 100 por cento sobre o núcleo, mutação com mutante morto
e QA visual sem overflow. Na vitrine publicada, o uptime horário
confere título, CSP via meta, botão do simulador e security.txt, e
abre issue quando algo cai. O frescor da fonte INMET vale até
2027-03-31 e o gate de qualidade reprova depois do vencimento, para
número velho não continuar com cara de previsão atual.

## Diagnóstico por sintoma

Sirene tocando sem rio: medir o nível com régua no ponto, comparar
com a serial, conferir se a cota configurada é a do ponto e se o
sensor não está lendo parede, galho ou espuma. Sirene muda com rio
subindo: testar a regra no simulador com os mesmos números, conferir
alimentação da sirene e só depois suspeitar do limiar, que é 70, 85 e
100 por cento da cota com escalonamento por taxa de 0,30 metro por
hora. Vitrine errada com ponto certo: reproduzir no simulador, olhar
`assets/app.js` contra `src/rio_sobe.py` e rodar
`python3 -m unittest discover -s tests` antes de tocar no firmware.
Página fora do ar: olhar a issue do uptime e o workflow Deploy Pages.
Alerta de segredo ou dependência: rotacionar, corrigir e reverificar
na mesma passada. Toda triagem anota horário, nível medido na régua,
leitura da serial e estado da sirene, porque sem esses quatro dados
não há causa raiz, há palpite.

## Rollback do firmware e da vitrine

Rollback de firmware é regravar a versão anterior conhecida boa do
esboço em `firmware/rio_que_sobe.ino`, manter a cota do ponto e
observar três leituras seguidas na serial com a sirene respondendo ao
teste de bancada em docs/BANCADA.md. Nunca fazer rollback desligando
watchdog, limiar ou sirene para o sintoma sumir. Rollback da vitrine
é reverter o commit defeituoso na main com commit novo, deixar o
Pages republicar e conferir o simulador como visitante. O drill em
`scripts/drill_rollback.py` mede o procedimento e precisa continuar
verde. Se a regra publicada estiver errada e a correção demorar, tirar
a vitrine do ar e avisar no README é melhor que manter alerta errado
no ar durante chuva.

## Escalação e contatos

Mantenedor responsável: Manoel Victor Duarte, pelo relato privado de
vulnerabilidade do GitHub e pelo contato do security.txt publicado.
Escalação imediata, sem esperar ciclo semanal: sirene que não toca
com rio na cota, leitura falsa repetida em evento de chuva, segredo
vazado ou cópia indevida detectada pelo canário A49. Em evento real
de enchente, a referência oficial continua sendo a Defesa Civil do
município e o INMET: este sensor é aviso local complementar, nunca
substitui ordem oficial de evacuação. Mudança de cota, limiar ou
fonte entra com registro, data e teste novo, nunca como ajuste
silencioso no ponto.
