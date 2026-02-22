# main.py  # Arquivo principal do sistema (ponto de entrada).

from datetime import date  # Importa date para criar datas.
from models.cliente import Cliente  # Importa classe Cliente.
from models.quarto import QuartoSingle, QuartoDouble, QuartoSuite  # Importa tipos de quartos (polimorfismo).
from services.gerenciador import GerenciadorDeReservas  # Importa o gerenciador.

def ler_data(texto: str) -> date:  # Função auxiliar para ler data no formato AAAA-MM-DD.
    valor = input(texto).strip()  # Lê string do usuário.
    dia, mes, ano = valor.split("-")  # Separa por hífen.
    return date(int(ano), int(mes), int(dia))  # Converte e retorna date.


#outra solução para datas que valida automaticamente
# from datetime import datetime

# def ler_data(texto: str) -> date:
#     valor = input(texto).strip()
#     return datetime.strptime(valor, "%d-%m-%Y").date()


def main() -> None:  # Função principal do programa.
    ger = GerenciadorDeReservas()  # Cria o gerenciador do sistema.

    # --- Pré-cadastro de quartos (para facilitar testes) --- #
    ger.adicionar_quarto(QuartoSingle(numero=101, preco_diaria=150.0))  # Adiciona quarto single.
    ger.adicionar_quarto(QuartoSingle(numero=102, preco_diaria=150.0))  # Adiciona quarto single.
    ger.adicionar_quarto(QuartoSingle(numero=103, preco_diaria=150.0))  # Adiciona quarto single.
    ger.adicionar_quarto(QuartoSingle(numero=104, preco_diaria=150.0))  # Adiciona quarto single.
    ger.adicionar_quarto(QuartoDouble(numero=201, preco_diaria=220.0))  # Adiciona quarto double.
    ger.adicionar_quarto(QuartoDouble(numero=202, preco_diaria=220.0))  # Adiciona quarto double.
    ger.adicionar_quarto(QuartoDouble(numero=203, preco_diaria=220.0))  # Adiciona quarto double.
    ger.adicionar_quarto(QuartoDouble(numero=204, preco_diaria=220.0))  # Adiciona quarto double.
    ger.adicionar_quarto(QuartoSuite(numero=301, preco_diaria=350.0))  # Adiciona suíte.
    ger.adicionar_quarto(QuartoSuite(numero=302, preco_diaria=350.0))  # Adiciona suíte.
    ger.adicionar_quarto(QuartoSuite(numero=303, preco_diaria=350.0))  # Adiciona suíte.
    ger.adicionar_quarto(QuartoSuite(numero=304, preco_diaria=350.0))  # Adiciona suíte.

    #Outra forma definir a quantidade de quartos existentes para cada tipo de forma mais limpo é(automatizar com range()):
    # for numero in range(101, 104):
    #     ger.adicionar_quarto(QuartoSingle(numero=numero, preco_diaria=150.0))
    # for numero in range(201, 204):
    #     ger.adicionar_quarto(QuartoDouble(numero=numero, preco_diaria=220.0))
    # for numero in range(301, 304):
    #     ger.adicionar_quarto(QuartoSuite(numero=numero, preco_diaria=350.0))

    while True:  # Laço do menu.
        print("\n=== HOTEL | GERENCIAMENTO DE RESERVAS ===")  # Título do menu.
        print("1) Cadastrar cliente")  # Opção 1.
        print("2) Listar clientes")  # Opção 2.
        print("3) Listar quartos")  # Opção 3.
        print("4) Ver quartos disponíveis (por período)")  # Opção 4.
        print("5) Criar reserva")  # Opção 5.
        print("6) Listar reservas")  # Opção 6.
        print("7) Modificar reserva")  # Opção 7.
        print("8) Cancelar reserva")  # Opção 8.
        print("9) Sair")  # Opção 9.

        opcao = input("Escolha: ").strip()  # Lê opção do usuário.

        try:  # Inicia bloco para capturar erros e evitar quebrar o programa.
            if opcao == "1":  # Se escolheu cadastrar cliente...
                nome = input("Nome: ").strip()  # Lê nome.
                telefone = input("Telefone: ").strip()  # Lê telefone.
                email = input("E-mail: ").strip()  # Lê email.
                cliente = Cliente(nome=nome, telefone=telefone, email=email)  # Cria cliente.
                ger.cadastrar_cliente(cliente)  # Cadastra no gerenciador.
                print(f"Cliente cadastrado! ID: {cliente.id_unico}")  # Mostra ID.

            elif opcao == "2":  # Listar clientes.
                clientes = ger.listar_clientes()  # Obtém lista.
                if not clientes:  # Se vazia...
                    print("Nenhum cliente cadastrado.")  # Informa.
                for c in clientes:  # Percorre clientes.
                    print(c)  # Exibe cliente.

            elif opcao == "3":  # Listar quartos.
                quartos = ger.listar_quartos()  # Obtém lista.
                for q in quartos:  # Percorre.
                    print(q)  # Exibe.

            elif opcao == "4":  # Ver quartos disponíveis.
                check_in = ler_data("Check-in (AAAA-MM-DD): ")  # Lê check-in.
                check_out = ler_data("Check-out (AAAA-MM-DD): ")  # Lê check-out.
                disponiveis = ger.listar_quartos_disponiveis(check_in, check_out)  # Lista disponíveis.
                if not disponiveis:  # Se nenhum...
                    print("Nenhum quarto disponível para esse período.")  # Informa.
                for q in disponiveis:  # Percorre.
                    print(q)  # Exibe.

            elif opcao == "5":  # Criar reserva.
                cliente_id = input("ID do cliente: ").strip()  # Lê ID do cliente.
                numero_quarto = int(input("Número do quarto: ").strip())  # Lê número do quarto.
                check_in = ler_data("Check-in (AAAA-MM-DD): ")  # Lê check-in.
                check_out = ler_data("Check-out (AAAA-MM-DD): ")  # Lê check-out.
                reserva = ger.criar_reserva(cliente_id, numero_quarto, check_in, check_out)  # Cria reserva.
                print("Reserva criada/confirmada com sucesso!")  # Informa sucesso.
                print(reserva)  # Exibe resumo da reserva.

            elif opcao == "6":  # Listar reservas.
                reservas = ger.listar_reservas()  # Obtém lista.
                if not reservas:  # Se vazia...
                    print("Nenhuma reserva cadastrada.")  # Informa.
                for r in reservas:  # Percorre.
                    print(r)  # Exibe.

            elif opcao == "7":  # Modificar reserva.
                reserva_id = input("ID da reserva: ").strip()  # Lê ID da reserva.
                print("Deixe em branco se não quiser alterar um campo.")  # Ajuda ao usuário.
                novo_quarto_txt = input("Novo número do quarto: ").strip()  # Lê novo quarto (opcional).
                novo_check_in_txt = input("Novo check-in (AAAA-MM-DD): ").strip()  # Lê nova data (opcional).
                novo_check_out_txt = input("Novo check-out (AAAA-MM-DD): ").strip()  # Lê nova data (opcional).

                novo_numero_quarto = int(novo_quarto_txt) if novo_quarto_txt else None  # Converte se houver.
                novo_check_in = None  # Inicializa.
                novo_check_out = None  # Inicializa.

                if novo_check_in_txt:  # Se usuário informou...
                    ano, mes, dia = novo_check_in_txt.split("-")  # Separa.
                    novo_check_in = date(int(ano), int(mes), int(dia))  # Converte.

                if novo_check_out_txt:  # Se usuário informou...
                    ano, mes, dia = novo_check_out_txt.split("-")  # Separa.
                    novo_check_out = date(int(ano), int(mes), int(dia))  # Converte.

                reserva = ger.modificar_reserva(  # Chama modificação.
                    reserva_id=reserva_id,  # Passa ID.
                    novo_numero_quarto=novo_numero_quarto,  # Passa novo quarto (ou None).
                    novo_check_in=novo_check_in,  # Passa novo check-in (ou None).
                    novo_check_out=novo_check_out,  # Passa novo check-out (ou None).
                )  # Finaliza chamada.
                print("Reserva modificada com sucesso!")  # Informa.
                print(reserva)  # Mostra reserva.

            elif opcao == "8":  # Cancelar reserva.
                reserva_id = input("ID da reserva: ").strip()  # Lê ID.
                ger.cancelar_reserva(reserva_id)  # Cancela.
                print("Reserva cancelada com sucesso!")  # Informa.

            elif opcao == "9":  # Sair.
                print("Saindo...")  # Mensagem final.
                break  # Encerra o laço.

            else:  # Opção inválida.
                print("Opção inválida!")  # Informa.

        except Exception as e:  # Captura qualquer erro.
            print(f"Erro: {e}")  # Exibe erro sem encerrar o programa.

if __name__ == "__main__":  # Garante execução apenas quando rodar este arquivo diretamente.
    main()  # Chama função principal.

#try - "Tente executar esse código."
#except - "Se der erro, capture aqui."
#Exception - É a classe base de quase todos os erros em Python. (Exemplos: ValueError; TypeError, KeyError, ZeroDivisionError)
# as e - "Guarde o erro na variável e."
#Utilizar faz que o erro seja mostrado e o sistema continua rodando