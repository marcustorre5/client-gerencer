"""Validação e normalização dos dados do cliente."""
import re
from dataclasses import dataclass

EMAIL_RE = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")


class ValidationError(Exception):
    """Lista de mensagens de erro de validação."""

    def __init__(self, errors: list[str]):
        super().__init__("; ".join(errors))
        self.errors = errors


@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str
    endereco: str
    id: int | None = None


def formatar_telefone(digitos: str) -> str:
    """(35) 99999-9999 ou (35) 9999-9999."""
    if len(digitos) == 11:
        return f"({digitos[:2]}) {digitos[2:7]}-{digitos[7:]}"
    return f"({digitos[:2]}) {digitos[2:6]}-{digitos[6:]}"


def validar_cliente(nome: str, telefone: str, email: str, endereco: str,
                    id: int | None = None) -> Cliente:
    """Valida os campos e devolve um Cliente normalizado."""
    erros: list[str] = []
    nome, email, endereco = nome.strip(), email.strip().lower(), endereco.strip()
    digitos = re.sub(r"\D", "", telefone)

    if len(nome) < 3:
        erros.append("Nome deve ter pelo menos 3 caracteres.")
    if len(nome) > 120:
        erros.append("Nome deve ter no máximo 120 caracteres.")
    if len(digitos) not in (10, 11):
        erros.append("Telefone deve ter DDD + 8 ou 9 dígitos.")
    if not EMAIL_RE.match(email):
        erros.append("E-mail inválido.")
    if len(endereco) < 5:
        erros.append("Endereço deve ter pelo menos 5 caracteres.")

    if erros:
        raise ValidationError(erros)

    return Cliente(nome=nome, telefone=formatar_telefone(digitos),
                   email=email, endereco=endereco, id=id)
