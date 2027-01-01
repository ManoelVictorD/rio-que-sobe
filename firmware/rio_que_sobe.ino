// Rio que Sobe: ESP32, sensor ultrassonico de nivel e pluviometro de bascula.
// A regra de limiares e a mesma do nucleo Python e do simulador web.
// Sem credencial no codigo: rede e destino entram por provisionamento local.
//
// Watchdog de hardware (ESP-09): timeout declarado de 15 segundos. O
// watchdog so e alimentado depois de saude provada no ciclo: leitura do
// sensor finita e dentro da faixa fisica, estado da sirene aplicado e
// lido de volta, e serial respondendo. Leitura invalida nao alimenta:
// o silicio reinicia o aparelho em ate 15 segundos em vez de deixar um
// sensor travado fingindo rio calmo. Reinicio repetido e defeito de
// bancada para investigar, nunca motivo para desligar o watchdog.
// Nucleo alvo: Arduino-ESP32 3.x (ESP-IDF 5), ver docs/BANCADA.md.
#include <math.h>
#include "esp_task_wdt.h"

const float COTA_M = 4.0;
const int PINO_SIRENE = 25;
const uint32_t WATCHDOG_TIMEOUT_MS = 15000;
const unsigned long INTERVALO_LEITURA_MS = 60000;
const unsigned long INTERVALO_ALIMENTO_MS = 1000;

float nivelAnterior = 0;
bool temAnterior = false;
unsigned long ultimaLeituraMs = 0;
unsigned long ultimoAlimentoMs = 0;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_SIRENE, OUTPUT);
  digitalWrite(PINO_SIRENE, LOW);

  esp_task_wdt_config_t config = {};
  config.timeout_ms = WATCHDOG_TIMEOUT_MS;
  config.idle_core_mask = 0;
  config.trigger_panic = true;
  esp_task_wdt_init(&config);
  esp_task_wdt_add(NULL);
}

float lerNivelMetros() { return NAN; }  // ligar o sensor do ponto aqui

bool leituraSaudavel(float nivel) {
  return isfinite(nivel) && nivel >= 0.0 && nivel <= 30.0;
}

void loop() {
  unsigned long agora = millis();
  bool saudeProvada = false;

  if (!temAnterior || agora - ultimaLeituraMs >= INTERVALO_LEITURA_MS) {
    ultimaLeituraMs = agora;
    float nivel = lerNivelMetros();
    if (leituraSaudavel(nivel)) {
      float fracao = nivel / COTA_M;
      float taxa = temAnterior ? (nivel - nivelAnterior) : 0.0;
      bool alerta = fracao >= 1.0 || (fracao >= 0.85 && taxa >= 0.30);
      digitalWrite(PINO_SIRENE, alerta ? HIGH : LOW);
      bool sireneAplicada = digitalRead(PINO_SIRENE) == (alerta ? HIGH : LOW);
      Serial.printf("nivel=%.2f fracao=%.2f taxa=%.2f alerta=%d\n",
                    nivel, fracao, taxa, alerta);
      nivelAnterior = nivel;
      temAnterior = true;
      saudeProvada = sireneAplicada && Serial;
    } else {
      // Sem leitura saudavel nao ha alimento: o watchdog reinicia.
      Serial.println("leitura invalida: watchdog nao alimentado");
    }
  } else {
    // Entre leituras, a saude e o ciclo vivo com a ultima leitura valida
    // ainda dentro do intervalo programado.
    saudeProvada = temAnterior && leituraSaudavel(nivelAnterior);
  }

  if (saudeProvada && agora - ultimoAlimentoMs >= INTERVALO_ALIMENTO_MS) {
    ultimoAlimentoMs = agora;
    esp_task_wdt_reset();
  }
  delay(50);
}
