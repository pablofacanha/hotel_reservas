# models/cliente.py  # Arquivo que define a classe Cliente.

from __future__ import annotations  # Permite anotações de tipo futuras (boa prática). Trata todas  as anotações de tipo como texto até serem necessária.
from uuid import uuid4  # Importa uuid4 para gerar um ID único. (Não depende de contador; Não depende de Banco de dados)
from models.pessoa import Pessoa  # Importa a classe base Pessoa.

class Cliente(Pessoa):  # Cliente herda de Pessoa (herança).
    def __init__(self, nome: str, telefone: str, email: str) -> None:  # Construtor do cliente.
        super().__init__(nome)  # Chama o construtor da classe mãe (Pessoa) para configurar nome. Ou seja Herda o nome da classe Pessoa e passa para classe Cliente
        self.__telefone = ""  # Cria atributo privado telefone (encapsulamento).
        self.__email = ""  # Cria atributo privado email (encapsulamento).
        self.__id_unico = str(uuid4())  # Gera ID único (string) e salva como privado.
        self.telefone = telefone  # Define telefone via setter (com validação).
        self.email = email  # Define email via setter (com validação).

    @property  # Getter do ID (somente leitura, pois não faz sentido alterar).
    def id_unico(self) -> str:  # Retorna o ID do cliente.
        return self.__id_unico  # Devolve o atributo privado.

    @property  # Getter do telefone.
    def telefone(self) -> str:  # Retorna o telefone.
        return self.__telefone  # Devolve o telefone privado.

    @telefone.setter  # Setter do telefone.
    def telefone(self, valor: str) -> None:  # Recebe o telefone para validar e salvar.
        if not isinstance(valor, str):  # Verifica se é string.
            raise TypeError("Telefone deve ser uma string.")  # Erro se tipo inválido.
        valor = valor.strip()  # Remove espaços extras.
        if len(valor) < 8:  # Validação simples de tamanho mínimo.
            raise ValueError("Telefone deve ter pelo menos 8 caracteres.")  # Erro se inválido.
        self.__telefone = valor  # Salva o telefone validado.

    @property  # Getter do email.
    def email(self) -> str:  # Retorna o email.
        return self.__email  # Devolve o email privado.

    @email.setter  # Setter do email.
    def email(self, valor: str) -> None:  # Recebe email para validar e salvar.
        if not isinstance(valor, str):  # Verifica se é string.
            raise TypeError("E-mail deve ser uma string.")  # Erro se tipo inválido.
        valor = valor.strip().lower()  # Remove espaços e padroniza em minúsculas.
        if "@" not in valor or "." not in valor:  # Validação simples de formato.
            raise ValueError("E-mail inválido (precisa conter '@' e '.').")  # Erro se inválido.
        self.__email = valor  # Salva o email validado.

    def __str__(self) -> str:  # Representação em texto do cliente.
        return (  # Inicia retorno multi-parte.
            f"Cliente(nome='{self.nome}', "  # Mostra nome (da classe Pessoa).
            f"telefone='{self.telefone}', "  # Mostra telefone (via getter).
            f"email='{self.email}', "  # Mostra email (via getter).
            f"id='{self.id_unico}')"  # Mostra ID (somente leitura).
        )  # Finaliza retorno.



#Setter é  a porta de entrada ( controla o que entra) e Getter porta de saida (controla o que sai)