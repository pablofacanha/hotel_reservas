# models/reserva.py  # Arquivo que define a classe Reserva.

from __future__ import annotations  # Permite anotações futuras.
from datetime import date  # Importa date para trabalhar com datas.
from uuid import uuid4  # Importa uuid4 para gerar um ID da reserva.
from models.cliente import Cliente  # Importa Cliente.
from models.quarto import Quarto  # Importa Quarto.

class Reserva:  # Classe Reserva (Modela a relação Cliente, Quarto, Periodo). Adotar letra maiúsculas pois serão constantes, é um padrão do sistema e representa um estado fixo. 
    #pode evitar bug de erro de digitação por exemplo. 
    STATUS_CRIADA = "CRIADA"  # Constante: status inicial.
    STATUS_CONFIRMADA = "CONFIRMADA"  # Constante: status confirmada.
    STATUS_CANCELADA = "CANCELADA"  # Constante: status cancelada.
    STATUS_FINALIZADA = "FINALIZADA"  # Constante: status finalizada.

    def __init__(self, dono: Cliente, quarto: Quarto, check_in: date, check_out: date) -> None:  # Construtor. dono so aceita objeto tipo Cliente.
        self.__id_reserva = str(uuid4())  # Cria ID único da reserva (privado).
        self.dono = dono  # Define o cliente dono (validação no setter).
        self.quarto = quarto  # Define o quarto (validação no setter).
        self.check_in = check_in  # Define check-in (validação no setter).
        self.check_out = check_out  # Define check-out (validação no setter).
        self.__status = Reserva.STATUS_CRIADA  # Atributo privado de status.

    @property  # Getter do ID.
    def id_reserva(self) -> str:  # Retorna o ID da reserva.
        return self.__id_reserva  # Retorna o atributo privado.

    @property  # Getter do dono.
    def dono(self) -> Cliente:  # Retorna o cliente dono.
        return self._dono  # Retorna atributo interno.

    @dono.setter  # Setter do dono.
    def dono(self, valor: Cliente) -> None:  # Recebe e valida dono.
        if not isinstance(valor, Cliente):  # Valida o tipo.
            raise TypeError("Dono da reserva deve ser um Cliente.")  # Erro se inválido.
        self._dono = valor  # Salva dono.

    @property  # Getter do quarto.
    def quarto(self) -> Quarto:  # Retorna o quarto reservado.
        return self._quarto  # Retorna atributo interno.

    @quarto.setter  # Setter do quarto.
    def quarto(self, valor: Quarto) -> None:  # Recebe e valida quarto.
        if not isinstance(valor, Quarto):  # Valida tipo.
            raise TypeError("Quarto reservado deve ser um Quarto.")  # Erro se inválido.
        self._quarto = valor  # Salva quarto.

    @property  # Getter do check-in.
    def check_in(self) -> date:  # Retorna a data de check-in.
        return self._check_in  # Retorna atributo interno.

    @check_in.setter  # Setter do check-in.
    def check_in(self, valor: date) -> None:  # Recebe e valida data.
        if not isinstance(valor, date):  # Valida se é date.
            raise TypeError("Check-in deve ser datetime.date.")  # Erro se inválido.
        self._check_in = valor  # Salva check-in.

    @property  # Getter do check-out.
    def check_out(self) -> date:  # Retorna a data de check-out.
        return self._check_out  # Retorna atributo interno.

    @check_out.setter  # Setter do check-out.
    def check_out(self, valor: date) -> None:  # Recebe e valida data.
        if not isinstance(valor, date):  # Valida tipo.
            raise TypeError("Check-out deve ser datetime.date.")  # Erro se inválido.
        self._check_out = valor  # Salva check-out.

    @property  # Getter do status (somente leitura; altera via métodos).
    def status(self) -> str:  # Retorna status.
        return self.__status  # Retorna atributo privado.

    def confirmar(self) -> None:  # Método para confirmar reserva.
        if self.status == Reserva.STATUS_CANCELADA:  # Se já cancelada...
            raise ValueError("Não é possível confirmar uma reserva cancelada.")  # Bloqueia.
        self.__status = Reserva.STATUS_CONFIRMADA  # Atualiza status.

    def cancelar(self) -> None:  # Método para cancelar reserva.
        if self.status == Reserva.STATUS_FINALIZADA:  # Se já finalizada...
            raise ValueError("Não é possível cancelar uma reserva finalizada.")  # Bloqueia.
        self.__status = Reserva.STATUS_CANCELADA  # Atualiza status.

    def finalizar(self) -> None:  # Método para finalizar reserva.
        if self.status == Reserva.STATUS_CANCELADA:  # Se cancelada...
            raise ValueError("Não é possível finalizar uma reserva cancelada.")  # Bloqueia.
        self.__status = Reserva.STATUS_FINALIZADA  # Atualiza status.

    def numero_noites(self) -> int:  # Calcula quantas noites.
        delta = self.check_out - self.check_in  # Diferença entre datas.
        if delta.days <= 0:  # Valida coerência (check-out depois do check-in).
            raise ValueError("Check-out deve ser posterior ao check-in.")  # Erro se inválido.
        return delta.days  # Retorna número de noites.

    def valor_total(self) -> float:  # Calcula valor total (usa polimorfismo do quarto).
        noites = self.numero_noites()  # Obtém número de noites.
        return self.quarto.calcular_preco_total(noites)  # Chama método do quarto (polimórfico).

    def conflita_com(self, check_in: date, check_out: date) -> bool:  # Verifica conflito de datas.
        if check_out <= check_in:  # Garante janela válida.
            raise ValueError("Intervalo inválido: check-out deve ser após check-in.")  # Erro.
        # Regra de sobreposição: [A,B) conflita com [C,D) se A < D e C < B.
        return (self.check_in < check_out) and (check_in < self.check_out)  # Retorna True se conflita.

    def __str__(self) -> str:  # Representação textual da reserva.
        return (  # Retorna string com dados principais.
            f"Reserva(id={self.id_reserva}, dono={self.dono.nome}, quarto={self.quarto.numero}, "
            f"check_in={self.check_in.isoformat()}, check_out={self.check_out.isoformat()}, "
            f"status={self.status}, total=R$ {self.valor_total():.2f})"
        )  # Finaliza retorno.


