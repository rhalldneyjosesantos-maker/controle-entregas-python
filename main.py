import csv
import os
from datetime import date

ARQUIVO = "entregas.csv"
CAMPOS = ["codigo", "destinatario", "cidade", "status"]


def carregar():
    entregas = []
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, newline="", encoding="utf-8") as f:
            entregas = list(csv.DictReader(f, fieldnames=CAMPOS))
            entregas = [e for e in entregas if e["codigo"] != "codigo"]
    return entregas


def salvar(entregas):
    with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(entregas)


def listar(entregas):
    if not entregas:
        print("Nenhuma entrega cadastrada.")
        return
    for e in entregas:
        print(f"{e['codigo']} | {e['destinatario']} | {e['cidade']} | {e['status']}")


def cadastrar(entregas):
    codigo = input("Código: ").strip()
    if any(e["codigo"] == codigo for e in entregas):
        print("Já existe uma entrega com esse código.")
        return
    destinatario = input("Destinatário: ").strip()
    cidade = input("Cidade: ").strip()
    entregas.append({
        "codigo": codigo,
        "destinatario": destinatario,
        "cidade": cidade,
        "status": "PENDENTE",
    })
    print("Entrega cadastrada!")


def atualizar_status(entregas):
    codigo = input("Código da entrega: ").strip()
    for e in entregas:
        if e["codigo"] == codigo:
            print("Status: PENDENTE / EM_ROTA / ENTREGUE")
            novo = input("Novo status: ").strip().upper()
            if novo in ("PENDENTE", "EM_ROTA", "ENTREGUE"):
                e["status"] = novo
                print("Status atualizado!")
            else:
                print("Status inválido.")
            return
    print("Entrega não encontrada.")


def resumo(entregas):
    print(f"Data: {date.today()}")
    print(f"Total de entregas: {len(entregas)}")
    for status in ("PENDENTE", "EM_ROTA", "ENTREGUE"):
        qtd = sum(1 for e in entregas if e["status"] == status)
        print(f"{status}: {qtd}")


def main():
    entregas = carregar()
    print(f"Entregas carregadas de {ARQUIVO} ({len(entregas)}).")
    while True:
        print("\n=== CONTROLE DE ENTREGAS ===")
        print("1 - Listar entregas")
        print("2 - Cadastrar entrega")
        print("3 - Atualizar status")
        print("4 - Resumo do dia")
        print("0 - Sair e salvar")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            listar(entregas)
        elif opcao == "2":
            cadastrar(entregas)
        elif opcao == "3":
            atualizar_status(entregas)
        elif opcao == "4":
            resumo(entregas)
        elif opcao == "0":
            salvar(entregas)
            print(f"Entregas salvas em {ARQUIVO}. Até mais!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
