"""helpers y formatos compartidos. Aquí NO van reglas del caso."""
import re


def limpiar_texto(valor: str) -> str:

    return re.sub(r"\s+", " ", valor or "").strip()


def normalizar_email(valor: str) -> str:
    return (valor or "").strip().lower()


def solo_digitos(valor: str) -> str:
    return re.sub(r"\D", "", valor or "")
