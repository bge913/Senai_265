from PySide6.QtWidgets import QApplication, QListWidget, QMainWindow, QWidget
from PySide6.QtWidgets import QVBoxLayout, QLineEdit, QPushButton, QLabel

class TelaCadastro(QMainWindow): # 1. Herança da classe QMainWindow
    def __init__(self):
        super().__init__() # 2. Inicia o motor da classe mãe
        self.setWindowTitle("SENAI POO") 
        self.alunos = [] # 3. Estado salvo no objeto


        # Widget que outros métodos precisam acessar levam "self".
        self.entrada_nome = QLineEdit()
        self.entrada_nome.setPlaceholderText("Digite o nome do aluno")
        self.botao_salvar = QPushButton("Cadastrar Aluno")
        self.rotulo_status = QLabel("Aguardando cadastro...")

        # Novo: widget de lista
        self.lista_alunos = QListWidget()

        # 4. Sinal clicked conectado ao método (slot) da própria instância
        self.botao_salvar.clicked.connect(self.salvar_aluno)

        # Layout é temporário só para montar a tela (não precisa de self)
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.addWidget(self.entrada_nome)
        layout.addWidget(self.botao_salvar)
        layout.addWidget(self.rotulo_status)
        layout.addWidget(self.lista_alunos)
        self.setCentralWidget(container)

    def salvar_aluno(self): # 5. Método que recebe self da janelas
        nome = self.entrada_nome.text().strip()
        if nome:
            self.alunos.append(nome) # Salva no estado do objeto
            self.rotulo_status.setText(f"Aluno {nome} cadastrado! Total: {len(self.alunos)}")
            self.entrada_nome.clear() # Limpa a entrada de texto
            self.lista_alunos.addItem(nome) # Adiciona o aluno à lista

app = QApplication([])
janela = TelaCadastro() 
janela.show() 
app.exec()
