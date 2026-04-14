from datetime import date

class Disciplina:
    def __init__(self, id: int, titulo: str, data_inicio: date, data_termino: date, numero_vagas: int, e_verao: bool):
        
        # Validações rigorosas de obrigatoriedade
        if not titulo or not str(titulo).strip():
            raise ValueError("O título da disciplina é obrigatório e não pode estar vazio.")
            
        if data_inicio is None:
            raise ValueError("A data de início é obrigatória.")
            
        if data_termino is None:
            raise ValueError("A data de término é obrigatória.")
            
        if data_inicio and data_termino and data_inicio > data_termino:
            raise ValueError("Regra inválida: A data de início não pode ser depois do término.")
            
        if numero_vagas is None or numero_vagas < 0:
            raise ValueError("O número de vagas é obrigatório e não pode ser negativo.")
            
        if e_verao is None:
            raise ValueError("É obrigatório informar se a disciplina é de verão (True/False).")

        # Se passou pelos escudos, os dados são salvos
        self.id = id
        self.titulo = titulo
        self.data_inicio = data_inicio
        self.data_termino = data_termino
        self.numero_vagas = numero_vagas
        self.e_verao = e_verao