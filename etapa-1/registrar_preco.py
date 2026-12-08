# eu passo o historico, o novo produto e o preço do novo produto como parametro
# preço deve ser maior que zero se não da valuerror
# comparo os produtos dentro do historico com o novo produto
# caso ele já exista
# adiciono o novo valor proposto
# caso não eu crio uma nova chave no dicionario com o nome do produto e adiciono o valor dele dentro de uma lista

def registrar_preco(historico, produto, preco):
    if preco <= 0:
        raise ValueError("preço não pode ser negativo")
    elif produto in historico:
        historico[produto].append(preco)
    else:
        historico[produto] = [preco]
    
    

historico = {"SSD 1TB": [399.9]}
if __name__ == "__main__":
    registrar_preco(historico, "SSD 1TB", 379.9)
    assert historico == {"SSD 1TB": [399.9, 379.9]}

    registrar_preco(historico, "RTX 4060", 1899.9)
    assert historico == {"SSD 1TB": [399.9, 379.9], "RTX 4060": [1899.9]}

    # testando se o ValueError é lançado
    for preco_invalido in [-5, 0]:
        try:
            registrar_preco(historico, "SSD 1TB", preco_invalido)
            assert False, "deveria ter lançado ValueError"
        except ValueError:
            pass

    # o histórico não pode ter mudado com os preços inválidos
    assert historico == {"SSD 1TB": [399.9, 379.9], "RTX 4060": [1899.9]}

    print("Todos os testes passaram!")