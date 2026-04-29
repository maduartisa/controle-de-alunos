from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional
import uuid


@dataclass
class Aluno:
    """Modelo de dados para representar um aluno"""
    
    nome: str
    email: str
    matricula: str
    data_nascimento: str
    telefone: str
    endereco: str
    cidade: str
    estado: str
    cep: str
    curso: str
    data_inscricao: Optional[str] = None
    id: Optional[str] = None
    
    def __post_init__(self):
        """Inicializa campos padrão se não fornecidos"""
        if not self.id:
            self.id = str(uuid.uuid4())
        if not self.data_inscricao:
            self.data_inscricao = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    def to_dict(self) -> dict:
        """Converte o objeto Aluno para dicionário"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Aluno':
        """Cria um objeto Aluno a partir de um dicionário"""
        return cls(**data)
    
    def __str__(self) -> str:
        """Representação em string do aluno"""
        return f"{self.nome} (Matrícula: {self.matricula})"
