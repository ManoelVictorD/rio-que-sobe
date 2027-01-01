# Bancada e HIL

Sem bancada física nesta entrega: o simulador web e o núcleo Python provam a
regra; o firmware compila como esboço ESP32 e o roteiro de bancada é ligar o
sensor, variar o nível em tanque de teste e conferir sirene e série nos
limiares de 70, 85 e 100 por cento da cota. Ressalva registrada no log do lote.


## Watchdog e núcleo alvo

Firmware para Arduino-ESP32 3.x, sobre ESP-IDF 5, usando
esp_task_wdt com timeout declarado de 15 segundos. Roteiro de prova
na bancada: ligar sem sensor e confirmar reinício pelo watchdog em
até 15 segundos com a mensagem de leitura inválida na serial; ligar o
sensor, variar o nível no tanque e confirmar leituras a cada minuto
sem reinício; cruzar 70, 85 e 100 por cento da cota e conferir a
sirene no pino 25. Desligar o watchdog para a bancada passar é
proibido: reinício repetido é o defeito aparecendo, não o gate.
