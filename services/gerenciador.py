# services/gerenciador.py  # Arquivo do gerenciador de reservas.

from __future__ import annotations  # Permite anotações futuras.
from datetime import date  # Importa date.
from typing import Dict, List, Optional  # Tipos úteis. Vai indicar o tipo esperado das variavéis (type hints)
from models.cliente import Cliente  # Importa Cliente.
from models.quarto import Quarto  # Importa Quarto.
from models.reserva import Reserva  # Importa Reserva.

class GerenciadorDeReservas:  # Classe responsável por gerenciar quartos, clientes e reservas.
    def __init__(self) -> None:  # Construtor.
        self._quartos: Dict[int, Quarto] = {}  # Dicionário de quartos (chave = número).
        self._clientes: Dict[str, Cliente] = {}  # Dicionário de clientes (chave = id_unico).
        self._reservas: Dict[str, Reserva] = {}  # Dicionário de reservas (chave = id_reserva).

    # ----------------------- CADASTROS BÁSICOS ----------------------- #

    def adicionar_quarto(self, quarto: Quarto) -> None:  # Adiciona um quarto ao sistema.
        if quarto.numero in self._quartos:  # Verifica duplicidade.
            raise ValueError(f"Já existe quarto com número {quarto.numero}.")  # Erro se já existir.
        self._quartos[quarto.numero] = quarto  # Salva quarto no dicionário.

    def cadastrar_cliente(self, cliente: Cliente) -> None:  # Adiciona cliente ao sistema.
        if cliente.id_unico in self._clientes:  # Verifica duplicidade.
            raise ValueError("Cliente com este ID já está cadastrado.")  # Erro se existir.
        self._clientes[cliente.id_unico] = cliente  # Salva cliente no dicionário.

    def buscar_cliente_por_id(self, cliente_id: str) -> Cliente:  # Busca cliente por ID.
        if cliente_id not in self._clientes:  # Verifica existência.
            raise KeyError("Cliente não encontrado.")  # Erro se não existir.
        return self._clientes[cliente_id]  # Retorna cliente encontrado.

    def buscar_quarto_por_numero(self, numero: int) -> Quarto:  # Busca quarto por número.
        if numero not in self._quartos:  # Verifica existência.
            raise KeyError("Quarto não encontrado.")  # Erro se não existir.
        return self._quartos[numero]  # Retorna quarto.

    # ----------------------- DISPONIBILIDADE ----------------------- #

    def verificar_disponibilidade(self, numero_quarto: int, check_in: date, check_out: date) -> bool:  # Checa disponibilidade.
        quarto = self.buscar_quarto_por_numero(numero_quarto)  # Obtém quarto pelo número.
        if not quarto.disponivel:  # Se o quarto estiver marcado como indisponível...
            return False  # Não está disponível.
        for reserva in self._reservas.values():  # Percorre todas as reservas existentes.
            if reserva.quarto.numero != numero_quarto:  # Se não é desse quarto...
                continue  # Pula.
            if reserva.status in {Reserva.STATUS_CANCELADA}:  # Reserva cancelada não bloqueia.
                continue  # Pula.
            if reserva.conflita_com(check_in, check_out):  # Se conflita com o período solicitado...
                return False  # Não está disponível.
        return True  # Se não houve conflitos, está disponível.

    def listar_quartos_disponiveis(self, check_in: date, check_out: date) -> List[Quarto]:  # Lista quartos livres.
        disponiveis: List[Quarto] = []  # Cria lista vazia.
        for numero, quarto in self._quartos.items():  # Percorre quartos cadastrados.
            if self.verificar_disponibilidade(numero, check_in, check_out):  # Se disponível...
                disponiveis.append(quarto)  # Adiciona na lista.
        return disponiveis  # Retorna lista.

    # ----------------------- RESERVAS ----------------------- #

    def criar_reserva(self, cliente_id: str, numero_quarto: int, check_in: date, check_out: date) -> Reserva:  # Cria reserva.
        cliente = self.buscar_cliente_por_id(cliente_id)  # Busca cliente.
        quarto = self.buscar_quarto_por_numero(numero_quarto)  # Busca quarto.
        if not self.verificar_disponibilidade(numero_quarto, check_in, check_out):  # Checa disponibilidade.
            raise ValueError("Quarto indisponível para o período informado.")  # Erro se não disponível.
        reserva = Reserva(dono=cliente, quarto=quarto, check_in=check_in, check_out=check_out)  # Cria reserva.
        reserva.confirmar()  # Confirma reserva (muda status para CONFIRMADA).
        self._reservas[reserva.id_reserva] = reserva  # Salva reserva no dicionário.
        return reserva  # Retorna reserva criada.

    def cancelar_reserva(self, reserva_id: str) -> None:  # Cancela uma reserva.
        reserva = self.buscar_reserva_por_id(reserva_id)  # Busca reserva.
        reserva.cancelar()  # Chama método de cancelar.
        # Observação: não removemos do sistema, apenas mudamos status (histórico).

    def modificar_reserva(  # Modifica uma reserva (datas e/ou quarto).
        self,
        reserva_id: str,
        novo_numero_quarto: Optional[int] = None,
        novo_check_in: Optional[date] = None,
        novo_check_out: Optional[date] = None,
    ) -> Reserva:  # Retorna a reserva modificada.
        reserva = self.buscar_reserva_por_id(reserva_id)  # Busca reserva.
        if reserva.status == Reserva.STATUS_CANCELADA:  # Se cancelada...
            raise ValueError("Não é possível modificar uma reserva cancelada.")  # Bloqueia.
        if reserva.status == Reserva.STATUS_FINALIZADA:  # Se finalizada...
            raise ValueError("Não é possível modificar uma reserva finalizada.")  # Bloqueia.

        check_in = novo_check_in if novo_check_in is not None else reserva.check_in  # Decide check-in final.
        check_out = novo_check_out if novo_check_out is not None else reserva.check_out  # Decide check-out final.
        numero_quarto = novo_numero_quarto if novo_numero_quarto is not None else reserva.quarto.numero  # Decide quarto.

        if not self.verificar_disponibilidade(numero_quarto, check_in, check_out):  # Checa disponibilidade do novo cenário.
            # Para não bloquear ao modificar a própria reserva, checamos conflito ignorando a própria:
            if not self._disponivel_ignorando_reserva(reserva_id, numero_quarto, check_in, check_out):  # Verifica ignorando.
                raise ValueError("Novo quarto/período indisponível.")  # Erro se não disponível.

        reserva.quarto = self.buscar_quarto_por_numero(numero_quarto)  # Atualiza quarto.
        reserva.check_in = check_in  # Atualiza check-in.
        reserva.check_out = check_out  # Atualiza check-out.
        return reserva  # Retorna reserva atualizada.

    def _disponivel_ignorando_reserva(self, reserva_id: str, numero_quarto: int, check_in: date, check_out: date) -> bool:  # Auxiliar.
        quarto = self.buscar_quarto_por_numero(numero_quarto)  # Busca quarto.
        if not quarto.disponivel:  # Se quarto marcado indisponível...
            return False  # Retorna falso.
        for rid, reserva in self._reservas.items():  # Percorre reservas.
            if rid == reserva_id:  # Se for a mesma reserva...
                continue  # Ignora.
            if reserva.quarto.numero != numero_quarto:  # Se for outro quarto...
                continue  # Ignora.
            if reserva.status in {Reserva.STATUS_CANCELADA}:  # Cancelada não bloqueia.
                continue  # Ignora.
            if reserva.conflita_com(check_in, check_out):  # Conflito?
                return False  # Não disponível.
        return True  # Disponível.

    def buscar_reserva_por_id(self, reserva_id: str) -> Reserva:  # Busca reserva por ID.
        if reserva_id not in self._reservas:  # Verifica existência.
            raise KeyError("Reserva não encontrada.")  # Erro se não existir.
        return self._reservas[reserva_id]  # Retorna reserva.

    def listar_reservas(self) -> List[Reserva]:  # Lista todas as reservas.
        return list(self._reservas.values())  # Converte valores do dict em lista.

    def listar_clientes(self) -> List[Cliente]:  # Lista clientes.
        return list(self._clientes.values())  # Retorna lista.

    def listar_quartos(self) -> List[Quarto]:  # Lista quartos.
        return list(self._quartos.values())  # Retorna lista.

    # ----------------------- ADMIN DO QUARTO ----------------------- #

    def marcar_quarto_indisponivel(self, numero_quarto: int) -> None:  # Marca quarto indisponível.
        quarto = self.buscar_quarto_por_numero(numero_quarto)  # Busca quarto.
        quarto.set_disponibilidade(False)  # Usa método público controlado.

    def marcar_quarto_disponivel(self, numero_quarto: int) -> None:  # Marca quarto disponível.
        quarto = self.buscar_quarto_por_numero(numero_quarto)  # Busca quarto.
        quarto.set_disponibilidade(True)  # Usa método público controlado.


#Dict: Ele apenas descreve o tipo. Dict[TipoDaChave, TipoDoValor]
#List: Essa função retorna uma lista de objetos do tipo , por exemplo Reserva no caso.
#Optional: Ele é equivalente a escrever: Union[int, None]; Isso permite que o usuário: Passe um novo número ou Não passe nada (None)