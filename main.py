import json
fila = []
Arquivo = "projeto2/fila.json"


def add_person():
    name = input("Informe seu nome: ")
    while True:
        cpf = input("Informe seu cpf: ")  # são dados ficticios !!!!
        if not validar_cpf(cpf):
            print("Cpf Inválido! Seu cpf tem que conter 11 números")
        elif cpf_existe(cpf):
            print("Este cpf já está na lista!")
        else:
            break
    person = {
        "name": name,
        "cpf": cpf
    }

    fila.append(person)
    save_queue()
    print(f"{name} Adicionado(a) a fila na posição {len(fila)}!")


def validar_cpf(cpf):
    return cpf.isdigit() and len(cpf) == 11


def cpf_existe(cpf):
    for person in fila:
        if person["cpf"] == cpf:
            return True
        return False


def call_next():
    if fila:
        person = fila.pop(0)
        save_queue()
        print(f"O cliente {person['name']} foi atendido")
    else:
        print("Não tem ninguém na fila!")


def save_queue():
    with open(Arquivo, "w", encoding="utf-8") as f:
        json.dump(fila, f, indent=4, ensure_ascii=False)


def load_queue():
    global fila
    try:
        with open(Arquivo, "r", encoding="utf-8")as f:
            fila = json.load(f)
    except FileNotFoundError:
        fila = []


def show_screen():
    print("\n"+(20*"-")+"FILA ATUAL"+(20*"-"))
    if fila:
        for posicao, pessoa in enumerate(fila, start=1):
            print(f"{posicao}º - {pessoa['name']} | CPF: {pessoa['cpf']}")
    else:
        print("Não tem ninguém na fila!")


def main():
    while True:
        print("""
              1 - Adicionar pessoa
              2 - Chamar próximo
              3 - Mostrar Fila 
              4 - Sair""")
        op = input("Escolha: ")

        match op:
            case '1':
                add_person()
            case '2':
                call_next()
            case '3':
                show_screen()
            case '4':
                print("Encerrando programa")
                break
            case _:
                print("Opção inválida, tente novamente!")


if __name__ == "__main__":
    load_queue()
    main()
