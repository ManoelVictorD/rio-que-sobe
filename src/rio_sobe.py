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
