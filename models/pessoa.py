# models/pessoa.py  # Arquivo que define a classe base Pessoa.

class Pessoa:  # Declara a classe genérica Pessoa (será herdada por Cliente).
    def __init__(self, nome: str) -> None:  # Construtor recebendo o nome. Type Hinting. O "None" mostra que a função não retorna nada. (O método construtor recebe uma string chamada nome e não retona nada)
        self.nome = nome  # Atribui o nome usando o setter (validação).

    @property  # Define um "getter" no estilo Python para o atributo nome. (Controla acesso, validar, calcular algo antes de retornar, Proteger atributo interno)
    def nome(self) -> str:  # Getter: retorna o nome. Usando o @property não precisa usar o "p.get_nome()" . permiti acessar o atributo
        return self._nome  # Retorna o atributo "protegido" (convenção) _nome.


#Encapsulamento: Usuario faz o nome, o setter é acionado, ver se é string, remove os espaço, valida o tamanho, salva e se falhar usar raise(interrompe)

    @nome.setter  # Define o "setter" do atributo nome. 
    def nome(self, valor: str) -> None:  # Setter: recebe o novo nome. (Permite validar antes de salvar, bloquear valores inválidos, padronizar dados)
        if not isinstance(valor, str):  # Valida se é string. ou seja, Esse objeto é desse tipo? (validação)
            raise TypeError("Nome deve ser uma string.")  # Erro se não for string. Dessa forma garantir que seja apenas nomes. o "raise" interrompe tudo e lança o erro.
        valor = valor.strip()  # Remove espaços extras no início/fim.
        if len(valor) < 2:  # Valida tamanho mínimo do nome.
            raise ValueError("Nome deve ter pelo menos 2 caracteres.")  # Erro se inválido.
        self._nome = valor  # Salva o nome validado no atributo interno.

        

#Tipos de erros: (TypeErro - Tipo errado) ; (ValueError - Valor inválido) ; (KeyError - Chave não encontrada) ; (Exception - Genérico)

    def __str__(self) -> str:  # Método especial para representação em texto.
        return f"Pessoa(nome='{self.nome}')"  # Retorna uma string amigável.


#Setter é  a porta de entrada ( controla o que entra) e Getter porta de saida (controla o que sai)