# Resposta a incidente: Rio que Sobe

Cenario numero um deste produto nao e vazamento: e alerta errado ou
alerta que nao toca quando o rio passa da cota. A resposta trata os
dois como incidente, porque sirene que falha em silencio custa mais
que site fora do ar.

## Detectar

- Uptime horario da vitrine abre issue quando a pagina ou o
  security.txt publicado param de responder.
- Canario A49 avisa copia indevida do repositorio, sem acesso nosso
  a URL plantada.
- No ponto de medicao, watchdog do ESP32 reinicia o aparelho quando a
  leitura do sensor deixa de ser saudavel; reinicio repetido na serial
  e sinal de sensor, cabo ou alimentacao, nao de rio calmo.
- Relato de vulnerabilidade entra pelo relato privado do GitHub,
  nunca por issue publica com detalhe exploravel.

## Conter

1. Se a regra de limiar estiver errada no simulador, tirar a vitrine
   do ar pelo workflow de Pages e avisar no README ate corrigir.
2. Se o firmware estiver acionando a sirene sem rio, desligar a sirene
   no ponto e manter a medicao manual; nunca silenciar o watchdog
   para esconder o defeito.
3. Se houver segredo vazado, rotacionar primeiro e remover do HEAD na
   mesma passada; historico e decisao registrada do mantenedor.

## Corrigir e reverificar

Corrigir na origem, rodar a suite completa, a mutacao dirigida, o QA
visual nos tres tamanhos e o drill de rollback, e so entao republicar.
Registrar no CHANGELOG o que mudou, a causa e a prova de que o alerta
voltou a tocar nos limiares de 70, 85 e 100 por cento da cota.

## Depois

Postmortem sem culpa em ate sete dias: linha do tempo, causa raiz,
tempo sem alerta confiavel e trava nova que impede a repeticao. Toda
trava nova entra no CI ou no firmware, nunca so neste documento.
