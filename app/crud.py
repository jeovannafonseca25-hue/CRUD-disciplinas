from app.models import Disciplina

class DisciplinaCRUD:
    def __init__(self):
        # Nosso banco de dados simulado
        self.db = {}

    def criar(self, disciplina: Disciplina) -> Disciplina:
        """CREATE: Adiciona uma nova disciplina ao sistema."""
        if disciplina.id in self.db:
            raise KeyError(f"Erro: A disciplina com ID {disciplina.id} já existe.")
        
        self.db[disciplina.id] = disciplina
        return disciplina

    def ler(self, id: int) -> Disciplina:
        """READ: Busca e retorna uma disciplina pelo ID."""
        if id not in self.db:
            raise KeyError(f"Erro: Disciplina com ID {id} não encontrada.")
        
        return self.db[id]

    def atualizar(self, id: int, dados_atualizados: dict) -> Disciplina:
        """UPDATE: Atualiza campos específicos de uma disciplina existente."""
        disciplina = self.ler(id)
        
        if 'titulo' in dados_atualizados:
            if not dados_atualizados['titulo'] or not str(dados_atualizados['titulo']).strip():
                raise ValueError("O título não pode ficar em branco na atualização.")
            disciplina.titulo = dados_atualizados['titulo']
            
        if 'numero_vagas' in dados_atualizados:
            if dados_atualizados['numero_vagas'] < 0:
                raise ValueError("O número de vagas não pode ser negativo.")
            disciplina.numero_vagas = dados_atualizados['numero_vagas']
            
        if 'e_verao' in dados_atualizados:
            disciplina.e_verao = dados_atualizados['e_verao']

        return disciplina

    def deletar(self, id: int) -> None:
        """DELETE: Remove permanentemente uma disciplina do sistema."""
        if id not in self.db:
            raise KeyError(f"Erro: Disciplina com ID {id} não encontrada para exclusão.")
        
        del self.db[id]