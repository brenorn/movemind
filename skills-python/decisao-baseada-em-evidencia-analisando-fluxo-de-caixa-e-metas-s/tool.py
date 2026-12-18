"""Ferramenta pratica gerada para o canal MoveMind: Decisão Baseada em Evidência: analisando fluxo de caixa e metas semanais com segurança LGPD."""
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class RegistroAnonimizado:
    conteudo_limpo: str

class HigienizadorDados:
    """Remove PII basica (CPF e e-mail) antes de enviar contexto para IA."""
    _RX_CPF = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")
    _RX_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")

    def limpar(self, texto: str) -> RegistroAnonimizado:
        t = self._RX_CPF.sub("[CPF_ANON]", str(texto or ""))
        t = self._RX_EMAIL.sub("[EMAIL_ANON]", t)
        return RegistroAnonimizado(conteudo_limpo=t.strip())
