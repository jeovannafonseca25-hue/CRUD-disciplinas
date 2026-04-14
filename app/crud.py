from app.models import Disciplina

class DisciplinaCRUD:
    def __init__(self):
        self.db = {}

    def criar(self, disciplina: Disciplina):
        # Validação de campos obrigatórios
        if not disciplina.titulo or not disciplina.data_inicio or not disciplina.data_termino:
            raise ValueError("Título, data de início e data de término são obrigatórios.")
        if disciplina.numero_vagas is None or disciplina.e_verao is None:
            raise ValueError("Número de vagas e indicador de verão são obrigatórios.")
        
        if disciplina.id in self.db:
            raise ValueError("Disciplina com este ID já existe.")
            
        self.db[disciplina.id] = disciplina
        return self.db[disciplina.id]

    def ler(self, id: int):
        if id not in self.db:
            raise KeyError("Disciplina não encontrada.")
        return self.db[id]

    def atualizar(self, id: int, dados_atualizados: dict):
        if id not in self.db:
            raise KeyError("Disciplina não encontrada.")
        
        disciplina = self.db[id]
        for chave, valor in dados_atualizados.items():
            if hasattr(disciplina, chave):
                setattr(disciplina, chave, valor)
        return disciplina

    def deletar(self, id: int):
        if id not in self.db:
            raise KeyError("Disciplina não encontrada.")
        del self.db[id]