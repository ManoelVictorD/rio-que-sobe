// Rio que Sobe: ESP32, sensor ultrassônico de nível e pluviômetro de báscula.
// A regra de limiares é a mesma do núcleo Python e do simulador web.
// Sem credencial no código: rede e destino entram por provisionamento local.
const float COTA_M = 4.0;
const int PINO_SIRENE = 25;
float nivelAnterior = 0;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_SIRENE, OUTPUT);
}

float lerNivelMetros() { return 0.0; }  // ligar o sensor do ponto aqui

void loop() {
  float nivel = lerNivelMetros();
  float fracao = nivel / COTA_M;
  float taxa = nivel - nivelAnterior;
  bool alerta = fracao >= 1.0 || (fracao >= 0.85 && taxa >= 0.30);
  digitalWrite(PINO_SIRENE, alerta ? HIGH : LOW);
  Serial.printf("nivel=%.2f fracao=%.2f taxa=%.2f alerta=%d\n",
                nivel, fracao, taxa, alerta);
  nivelAnterior = nivel;
  delay(60000);
}
