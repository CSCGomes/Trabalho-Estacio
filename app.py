
import tkinter as tela
from tkinter import messagebox as caixaMensagem
import sqlite3 as banco
import random as aleatorio



conexaoBanco = banco.connect("baseProvasEstacio.sqlite")

cursorBanco = conexaoBanco.cursor()

sqlCriacaoQuestoes = """
CREATE TABLE IF NOT EXISTS tabelaQuestoes(
codigo INTEGER PRIMARY KEY AUTOINCREMENT,
textoPergunta TEXT,
opcaoA TEXT,
opcaoB TEXT,
opcaoC TEXT,
opcaoD TEXT,
respostaCorreta TEXT
)
"""

cursorBanco.execute(sqlCriacaoQuestoes)

sqlCriacaoResultados = """
CREATE TABLE IF NOT EXISTS tabelaResultados(
idResultado INTEGER PRIMARY KEY AUTOINCREMENT,
nomeAluno TEXT,
cursoAluno TEXT,
quantidadeAcertos INTEGER
)
"""

cursorBanco.execute(sqlCriacaoResultados)

conexaoBanco.commit()


cursorBanco.execute("SELECT * FROM tabelaQuestoes")

dadosExistentes = cursorBanco.fetchall()

listaTemDados = False

if len(dadosExistentes) > 0:
    listaTemDados = True
else:
    listaTemDados = False

if listaTemDados == False:

    listaPerguntas = []

    pergunta1 = (
    "Qual linguagem normalmente é usada com Tkinter?",
    "Java",
    "Python",
    "PHP",
    "C++",
    "B"
    )

    pergunta2 = (
    "Qual banco de dados está sendo utilizado neste sistema?",
    "MongoDB",
    "SQLite",
    "Oracle",
    "PostgreSQL",
    "B"
    )

    pergunta3 = (
    "Qual função é usada para salvar alterações no SQLite?",
    "save()",
    "insert()",
    "commit()",
    "update()",
    "C"
    )

    pergunta4 = (
    "Tkinter serve para:",
    "Criar interface gráfica",
    "Editar vídeos",
    "Criar jogos 3D",
    "Programar Android",
    "A"
    )

    pergunta5 = (
    "SQLite é considerado:",
    "Editor de texto",
    "Sistema operacional",
    "Banco de dados",
    "Navegador",
    "C"
    )

    listaPerguntas.append(pergunta1)
    listaPerguntas.append(pergunta2)
    listaPerguntas.append(pergunta3)
    listaPerguntas.append(pergunta4)
    listaPerguntas.append(pergunta5)

    contadorInsercao = 0

    while contadorInsercao < len(listaPerguntas):

        perguntaAtual = listaPerguntas[contadorInsercao]

        sqlInsercao = """
        INSERT INTO tabelaQuestoes(
        textoPergunta,
        opcaoA,
        opcaoB,
        opcaoC,
        opcaoD,
        respostaCorreta
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """

        cursorBanco.execute(sqlInsercao, perguntaAtual)

        contadorInsercao = contadorInsercao + 1

    conexaoBanco.commit()



janelaPrincipal = tela.Tk()

janelaPrincipal.title("Sistema de Avaliações")

janelaPrincipal.geometry("850x700")

janelaPrincipal.config(bg="#f0f0f0")



textoTitulo = tela.Label(
    janelaPrincipal,
    text="Sistema de Provas Automáticas - Estácio",
)

textoTitulo.pack(pady=20)


frameNomeAluno = tela.Frame(
    janelaPrincipal,
)

frameNomeAluno.pack()

textoNome = tela.Label(
    frameNomeAluno,
    text="Digite o nome do aluno: ",
)

textoNome.pack(side="left")

campoNome = tela.Entry(
    frameNomeAluno,
    width=40
)

campoNome.pack(side="left")

frameCurso = tela.Frame(janelaPrincipal)
frameCurso.pack(pady=8)

textoCurso = tela.Label(frameCurso, text="Selecione o curso:       ")
textoCurso.pack(side="left")

listaCursos = [
    "Análise e Desenvolvimento de Sistemas",
    "Ciência da Computação",
    "Engenharia de Software",
    "Sistemas de Informação",
    "Redes de Computadores",
]

variaveiCurso = tela.StringVar()
variaveiCurso.set(listaCursos[0])

campoCurso = tela.OptionMenu(frameCurso, variaveiCurso, *listaCursos)
campoCurso.config(width=38)
campoCurso.pack(side="left")

sqlBuscaQuestoes = "SELECT * FROM tabelaQuestoes"

cursorBanco.execute(sqlBuscaQuestoes)

listaCompletaQuestoes = cursorBanco.fetchall()

listaQuestoesSelecionadas = []

listaTemporaria = listaCompletaQuestoes.copy()

while len(listaQuestoesSelecionadas) < 3:

    numeroAleatorio = aleatorio.randint(
        0,
        len(listaTemporaria) - 1
    )

    questaoEscolhida = listaTemporaria[numeroAleatorio]

    listaQuestoesSelecionadas.append(questaoEscolhida)

    listaTemporaria.pop(numeroAleatorio)


frameQuestoes = tela.Frame(
    janelaPrincipal,
)

frameQuestoes.pack(pady=30)



listaRespostasAluno = []


indiceQuestao = 0

for questaoBanco in listaQuestoesSelecionadas:

    numeroQuestao = indiceQuestao + 1

    textoPerguntaBanco = questaoBanco[1]

    labelPergunta = tela.Label(
        frameQuestoes,
        text=str(numeroQuestao) + ") " + textoPerguntaBanco,
    )

    labelPergunta.pack(anchor="w", pady=10)

    variavelResposta = tela.StringVar()

    respostaCorretaBanco = questaoBanco[6]

    listaRespostasAluno.append(
        (
            variavelResposta,
            respostaCorretaBanco
        )
    )

    listaAlternativas = []

    alternativaA = ("A", questaoBanco[2])
    alternativaB = ("B", questaoBanco[3])
    alternativaC = ("C", questaoBanco[4])
    alternativaD = ("D", questaoBanco[5])

    listaAlternativas.append(alternativaA)
    listaAlternativas.append(alternativaB)
    listaAlternativas.append(alternativaC)
    listaAlternativas.append(alternativaD)

    indiceAlternativa = 0

    while indiceAlternativa < len(listaAlternativas):

        alternativaAtual = listaAlternativas[indiceAlternativa]

        letraAlternativa = alternativaAtual[0]

        textoAlternativa = alternativaAtual[1]

        radioAlternativa = tela.Radiobutton(
            frameQuestoes,
            text=letraAlternativa + ") " + textoAlternativa,
            variable=variavelResposta,
            value=letraAlternativa,
        )

        radioAlternativa.pack(anchor="w")

        indiceAlternativa = indiceAlternativa + 1

    indiceQuestao = indiceQuestao + 1


def funcaoCorrigirProva():

    nomeDigitado = campoNome.get()
    cursoSelecionado = variaveiCurso.get()

    nomeEstaVazio = False

    if nomeDigitado.strip() == "":
        nomeEstaVazio = True

    if nomeEstaVazio == True:

        caixaMensagem.showwarning(
        "Aviso",
        "O nome do aluno precisa ser preenchido."
        )

    else:

        totalAcertos = 0

        indiceResposta = 0

        while indiceResposta < len(listaRespostasAluno):

            conjuntoResposta = listaRespostasAluno[indiceResposta]

            respostaMarcada = conjuntoResposta[0].get()

            respostaOficial = conjuntoResposta[1]

            acertouQuestao = False

            if respostaMarcada == respostaOficial:
                acertouQuestao = True
            else:
                acertouQuestao = False

            if acertouQuestao == True:
                totalAcertos = totalAcertos + 1

            indiceResposta = indiceResposta + 1

        sqlSalvarResultado = """
        INSERT INTO tabelaResultados(
            nomeAluno,
            quantidadeAcertos
        )
        VALUES (?, ?)
        """

        dadosSalvar = (
            nomeDigitado,
            cursoSelecionado,
            totalAcertos
        )

        cursorBanco.execute(
            sqlSalvarResultado,
            dadosSalvar
        )

        conexaoBanco.commit()

        mensagemFinal = (
            "Aluno: "
            + nomeDigitado
            + "\n"
            + "Curso: "
            + cursoSelecionado
            + "\n"
            + "Quantidade de acertos: "
            + str(totalAcertos)
            + " de 3"
        )
        with open("resultado_aluno.txt", "a", encoding="utf-8") as arquivo:
            arquivo.write(mensagemFinal + "\n\n")

        caixaMensagem.showinfo(
            "Resultado Final",
            mensagemFinal
        )
        
    def sair():
    if caixaMensagem.askokcancel("Sair", "Deseja realmente sair?"):
        janelaPrincipal.destroy()

botaoEnviar = tela.Button(
    janelaPrincipal,
    text="Enviar Prova",
    command=funcaoCorrigirProva,
    
)

botaoEnviar.pack(pady=20)

botaoSair = tela.Button(
    janelaPrincipal,
    text="Sair",
    command=sair,
    
)

botaoSair.pack()

ex=opem(r"C:/Users/aluno/Desktop/estacio.db","r").read()


janelaPrincipal.mainloop()


conexaoBanco.close()

