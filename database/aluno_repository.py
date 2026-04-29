import json
import os
from typing import List, Optional, Dict, Any
from pathlib import Path
from model.aluno import Aluno


class AlunoRepository:
    """Repositório para gerenciar operações CRUD de alunos com armazenamento em JSON"""
    
    def __init__(self, filepath: str = "data/alunos.json"):
        """
        Inicializa o repositório
        
        Args:
            filepath: Caminho do arquivo JSON de armazenamento
        """
        self.filepath = filepath
        self._ensure_file_exists()
    
    def _ensure_file_exists(self) -> None:
        """Cria o arquivo JSON se não existir"""
        Path(self.filepath).parent.mkdir(parents=True, exist_ok=True)
        
        if not os.path.exists(self.filepath):
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=2)
    
    def _load_data(self) -> List[Dict[str, Any]]:
        """Carrega dados do arquivo JSON"""
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _save_data(self, data: List[Dict[str, Any]]) -> None:
        """Salva dados no arquivo JSON"""
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def adicionar(self, aluno: Aluno) -> Dict[str, Any]:
        """
        Adiciona um novo aluno ao banco de dados
        
        Args:
            aluno: Objeto Aluno a ser adicionado
            
        Returns:
            Dicionário com dados do aluno adicionado
        """
        data = self._load_data()
        
        # Verifica se matrícula já existe
        if any(a.get('matricula') == aluno.matricula for a in data):
            raise ValueError(f"Matrícula {aluno.matricula} já existe no sistema")
        
        aluno_dict = aluno.to_dict()
        data.append(aluno_dict)
        self._save_data(data)
        
        return aluno_dict
    
    def consultar_todos(self) -> List[Aluno]:
        """
        Retorna todos os alunos cadastrados
        
        Returns:
            Lista de objetos Aluno
        """
        data = self._load_data()
        return [Aluno.from_dict(aluno_dict) for aluno_dict in data]
    
    def consultar_por_id(self, aluno_id: str) -> Optional[Aluno]:
        """
        Consulta um aluno pelo ID
        
        Args:
            aluno_id: ID do aluno a buscar
            
        Returns:
            Objeto Aluno ou None se não encontrado
        """
        data = self._load_data()
        
        for aluno_dict in data:
            if aluno_dict.get('id') == aluno_id:
                return Aluno.from_dict(aluno_dict)
        
        return None
    
    def consultar_por_matricula(self, matricula: str) -> Optional[Aluno]:
        """
        Consulta um aluno pela matrícula
        
        Args:
            matricula: Matrícula do aluno a buscar
            
        Returns:
            Objeto Aluno ou None se não encontrado
        """
        data = self._load_data()
        
        for aluno_dict in data:
            if aluno_dict.get('matricula') == matricula:
                return Aluno.from_dict(aluno_dict)
        
        return None
    
    def consultar_por_nome(self, nome: str) -> List[Aluno]:
        """
        Consulta alunos pelo nome (busca parcial)
        
        Args:
            nome: Nome ou parte do nome a buscar
            
        Returns:
            Lista de objetos Aluno que correspondem à busca
        """
        data = self._load_data()
        nome_lower = nome.lower()
        
        resultado = [
            Aluno.from_dict(aluno_dict)
            for aluno_dict in data
            if nome_lower in aluno_dict.get('nome', '').lower()
        ]
        
        return resultado
    
    def editar(self, aluno_id: str, aluno_atualizado: Aluno) -> Optional[Dict[str, Any]]:
        """
        Edita as informações de um aluno existente
        
        Args:
            aluno_id: ID do aluno a editar
            aluno_atualizado: Objeto Aluno com dados atualizados
            
        Returns:
            Dicionário com dados do aluno atualizado ou None se não encontrado
        """
        data = self._load_data()
        
        for i, aluno_dict in enumerate(data):
            if aluno_dict.get('id') == aluno_id:
                # Mantém ID e data de inscrição originais
                aluno_atualizado.id = aluno_id
                aluno_atualizado.data_inscricao = aluno_dict.get('data_inscricao')
                
                data[i] = aluno_atualizado.to_dict()
                self._save_data(data)
                
                return data[i]
        
        return None
    
    def deletar(self, aluno_id: str) -> bool:
        """
        Deleta um aluno do banco de dados
        
        Args:
            aluno_id: ID do aluno a deletar
            
        Returns:
            True se deletado com sucesso, False caso contrário
        """
        data = self._load_data()
        
        for i, aluno_dict in enumerate(data):
            if aluno_dict.get('id') == aluno_id:
                del data[i]
                self._save_data(data)
                return True
        
        return False
    
    def deletar_por_matricula(self, matricula: str) -> bool:
        """
        Deleta um aluno pela matrícula
        
        Args:
            matricula: Matrícula do aluno a deletar
            
        Returns:
            True se deletado com sucesso, False caso contrário
        """
        data = self._load_data()
        
        for i, aluno_dict in enumerate(data):
            if aluno_dict.get('matricula') == matricula:
                del data[i]
                self._save_data(data)
                return True
        
        return False
    
    def total_alunos(self) -> int:
        """
        Retorna o número total de alunos cadastrados
        
        Returns:
            Quantidade de alunos
        """
        return len(self._load_data())
    
    def consultar_por_curso(self, curso: str) -> List[Aluno]:
        """
        Consulta alunos por curso
        
        Args:
            curso: Nome do curso a buscar
            
        Returns:
            Lista de alunos do curso especificado
        """
        data = self._load_data()
        
        resultado = [
            Aluno.from_dict(aluno_dict)
            for aluno_dict in data
            if aluno_dict.get('curso', '').lower() == curso.lower()
        ]
        
        return resultado
