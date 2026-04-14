from datetime import date
from app.models import Disciplina
from app.crud import DisciplinaCRUD

def executar_sistema():
    print("Iniciando o Sistema de Gestão de Disciplinas...\n")
    
    # 1. Ligando o motor
    sistema = DisciplinaCRUD()

    # 2. CREATE - Criando disciplina regular
    disciplina_python = Disciplina(
        id=1,
        titulo="Python para Iniciantes",
        data_inicio=date(2026, 8, 1),
        data_termino=date(2026, 12, 10),
        numero_vagas=40,
        e_verao=False
    )
    print("-> Criando disciplina...")
    salva = sistema.criar(disciplina_python)
    tipo_curso = " Curso de Verão" if salva.e_verao else " Curso Regular"
    print(f" Sucesso! '{salva.titulo}' criada com {salva.numero_vagas} vagas. [{tipo_curso}]\n")

    # 3. READ - Lendo e verificando status de verão
    print("-> Buscando disciplina no banco de dados...")
    resultado = sistema.ler(1)
    status_verao = "Sim" if resultado.e_verao else "Não"
    print(f" Encontrado: {resultado.titulo} | Início: {resultado.data_inicio} | É de verão? {status_verao}\n")

    # 4. UPDATE - Transformando a disciplina em curso de verão
    print("-> Atualizando vagas para 60 e mudando status para Curso de Verão...")
    atualizada = sistema.atualizar(1, {"numero_vagas": 60, "e_verao": True})
    tipo_atualizado = " Curso de Verão" if atualizada.e_verao else "📚 Curso Regular"
    print(f" Atualizado: '{atualizada.titulo}' agora tem {atualizada.numero_vagas} vagas. [{tipo_atualizado}]\n")

    # 5. DELETE
    print("-> Deletando a disciplina do sistema...")
    sistema.deletar(1)
    print(" Disciplina deletada com sucesso!\n")
    
    # --- TESTE DO ESCUDO DE VERÃO ---
    print("-" * 40)
    print(" TESTE DE SEGURANÇA: OMITINDO O CAMPO DE VERÃO")
    try:
        disciplina_invalida = Disciplina(
            id=2,
            titulo="Algoritmos Avançados",
            data_inicio=date(2026, 1, 10),
            data_termino=date(2026, 2, 20),
            numero_vagas=30,
            e_verao=None  # <- Vazio de propósito para testar a barreira!
        )
        sistema.criar(disciplina_invalida)
        print(" Se você está lendo isso, a validação falhou.")
    except ValueError as erro:
        print(f" O sistema bloqueou com sucesso! Motivo: {erro}\n")

    print("Sistema encerrado.")

if __name__ == "__main__":
    executar_sistema()