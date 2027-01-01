"""Limiares de nível do rio, taxa de subida e escalonamento de alerta."""
from __future__ import annotations

NIVEIS = ((0.70, "observação"), (0.85, "atenção"), (1.00, "alerta"))


def avaliar(dados: dict) -> dict:
    """Classifica o nível atual contra a cota e a taxa de subida por hora."""
    try:
        nivel = float(dados.get("nivel_m", 0))
        cota = float(dados.get("cota_m", 0))
        anterior = float(dados.get("nivel_anterior_m", nivel))
        horas = float(dados.get("intervalo_h", 1))
        chuva = float(dados.get("chuva_mm", 0))
    except (TypeError, ValueError):
        return {"ok": False, "erro": "Leituras precisam ser números."}
    if cota <= 0 or nivel < 0 or horas <= 0 or chuva < 0:
        return {"ok": False, "erro": "Cota, nível, intervalo ou chuva inválidos."}
    fracao = nivel / cota
    estado = "normal"
    for limite, nome in NIVEIS:
        if fracao >= limite:
            estado = nome
    taxa = (nivel - anterior) / horas
    if estado == "alerta" or (estado == "atenção" and taxa >= 0.30):
        acao = "Sirene local e mensagem para a comunidade agora."
    elif estado in ("atenção", "observação"):
        acao = "Avisar os pontos baixos e encurtar o intervalo de leitura."
    else:
        acao = "Seguir medindo no intervalo programado."
    return {"ok": True, "estado": estado, "fracao_cota": round(fracao, 3),
            "taxa_subida_m_h": round(taxa, 3), "chuva_mm": chuva, "acao": acao}


WATCHDOG_TIMEOUT_S = 15


def deve_alimentar_watchdog(leitura_valida: bool, sirene_aplicada: bool,
                            serial_ok: bool) -> bool:
    """Politica do watchdog espelhada do firmware (ESP-09).

    Alimentar so com saude provada nos tres sinais. Qualquer sinal
    falso deixa o watchdog do silicio reiniciar o aparelho no timeout
    declarado, em vez de mascarar sensor travado.
    """
    return bool(leitura_valida and sirene_aplicada and serial_ok)


class WatchdogSimulado:
    """Simulacao deterministica do watchdog para teste de travamento."""

    def __init__(self, timeout_s: float = WATCHDOG_TIMEOUT_S) -> None:
        self.timeout_s = timeout_s
        self.desde_alimento_s = 0.0
        self.reinicios = 0

    def avancar(self, segundos: float, saude_provada: bool) -> bool:
        """Avanca o relogio; retorna True se houve reinicio no periodo."""
        if saude_provada:
            self.desde_alimento_s = 0.0
            return False
        self.desde_alimento_s += segundos
        if self.desde_alimento_s >= self.timeout_s:
            self.reinicios += 1
            self.desde_alimento_s = 0.0
            return True
        return False
