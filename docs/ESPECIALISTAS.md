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
