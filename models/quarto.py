# models/quarto.py  # Arquivo que define Quarto e seus tipos.

from __future__ import annotations  # Permite anotações futuras (boa prática).

class Quarto:  # Classe base Quarto (será herdada por tipos específicos).
    def __init__(self, numero: int, tipo: str, preco_diaria: float) -> None:  # Construtor.
        self.numero = numero  # Define numero via setter/validação.
        self.tipo = tipo  # Define tipo via setter/validação.
        self.preco_diaria = preco_diaria  # Define preço via setter/validação.
        self.__disponivel = True  # Atributo privado: status de disponibilidade (encapsulado).

    @property  # Getter do número.
    def numero(self) -> int:  # Retorna o número do quarto.
        return self._numero  # Retorna o atributo interno.

    @numero.setter  # Setter do número.
    def numero(self, valor: int) -> None:  # Recebe e valida número do quarto.
        if not isinstance(valor, int):  # Verifica tipo.
            raise TypeError("Número do quarto deve ser inteiro.")  # Erro se inválido.
        if valor <= 0:  # Verifica se é positivo.
            raise ValueError("Número do quarto deve ser maior que zero.")  # Erro se inválido.
        self._numero = valor  # Salva valor validado.

    @property  # Getter do tipo.
    def tipo(self) -> str:  # Retorna o tipo.
        return self._tipo  # Retorna atributo interno.

    @tipo.setter  # Setter do tipo.
    def tipo(self, valor: str) -> None:  # Recebe e valida tipo do quarto.
        if not isinstance(valor, str):  # Verifica tipo.
            raise TypeError("Tipo do quarto deve ser string.")  # Erro se inválido.
        valor = valor.strip().lower()  # Normaliza.
        if valor not in {"single", "double", "suíte", "suite"}:  # Tipos aceitos.
            raise ValueError("Tipo deve ser: single, double ou suíte.")  # Erro se inválido.
        if valor == "suite":  # Ajusta grafia.
            valor = "suíte"  # Padroniza.
        self._tipo = valor  # Salva valor validado.

    @property  # Getter do preço.
    def preco_diaria(self) -> float:  # Retorna o preço.
        return self._preco_diaria  # Retorna atributo interno.

    @preco_diaria.setter  # Setter do preço.
    def preco_diaria(self, valor: float) -> None:  # Recebe e valida preço.
        if not isinstance(valor, (int, float)):  # Aceita int ou float.
            raise TypeError("Preço por diária deve ser numérico.")  # Erro se inválido.
        valor = float(valor)  # Converte para float.
        if valor <= 0:  # Preço precisa ser positivo.
            raise ValueError("Preço por diária deve ser maior que zero.")  # Erro se inválido.
        self._preco_diaria = valor  # Salva preço.

    @property  # Getter do status de disponibilidade (público, mas controlado).
    def disponivel(self) -> bool:  # Retorna se está disponível.
        return self.__disponivel  # Retorna atributo privado.

    def set_disponibilidade(self, valor: bool) -> None:  # Método público para mudar disponibilidade.
        if not isinstance(valor, bool):  # Valida tipo booleano.
            raise TypeError("Disponibilidade deve ser True/False.")  # Erro se inválido.
        self.__disponivel = valor  # Define disponibilidade de forma controlada.

    def calcular_preco_total(self, numero_noites: int) -> float:  # Método para preço total.
        if not isinstance(numero_noites, int):  # Valida tipo.
            raise TypeError("Número de noites deve ser inteiro.")  # Erro se inválido.
        if numero_noites <= 0:  # Valida mínimo.
            raise ValueError("Número de noites deve ser maior que zero.")  # Erro se inválido.
        return self.preco_diaria * numero_noites  # Preço simples (pode ser sobrescrito).

    def __str__(self) -> str:  # Representação textual do quarto.
        status = "Disponível" if self.disponivel else "Indisponível"  # Cria texto do status.
        return (  # Retorna string formatada.
            f"Quarto(nº={self.numero}, tipo={self.tipo}, diária=R$ {self.preco_diaria:.2f}, {status})"
        )  # Finaliza string.


class QuartoSingle(Quarto):  # Subclasse: quarto single (polimorfismo) Pois irá receber o mesmo método de Quarto mas retorna formas diferentes (preços por exemplo).
    def __init__(self, numero: int, preco_diaria: float) -> None:  # Construtor.
        super().__init__(numero=numero, tipo="single", preco_diaria=preco_diaria)  # Chama base.

    def calcular_preco_total(self, numero_noites: int) -> float:  # Sobrescrita (polimorfismo).
        return super().calcular_preco_total(numero_noites)  # Mesmo cálculo do base.


class QuartoDouble(Quarto):  # Subclasse: quarto double.
    def __init__(self, numero: int, preco_diaria: float) -> None:  # Construtor.
        super().__init__(numero=numero, tipo="double", preco_diaria=preco_diaria)  # Chama base.

    def calcular_preco_total(self, numero_noites: int) -> float:  # Sobrescrita (polimorfismo).
        total = super().calcular_preco_total(numero_noites)  # Usa cálculo do base.
        return total * 1.05  # Exemplo: double cobra 5% a mais (demonstra polimorfismo).


class QuartoSuite(Quarto):  # Subclasse: suíte.
    def __init__(self, numero: int, preco_diaria: float) -> None:  # Construtor.
        super().__init__(numero=numero, tipo="suíte", preco_diaria=preco_diaria)  # Chama base.

    def calcular_preco_total(self, numero_noites: int) -> float:  # Sobrescrita (polimorfismo).
        total = super().calcular_preco_total(numero_noites)  # Usa cálculo do base.
        return total * 1.12  # Exemplo: suíte cobra 12% a mais.



#A Herança permite reutilizar o código e criar base comum, e o poliformismo permite mudar o comportamento mantendo a mesma interface 