# passo  texto como parametro
# tira os R$ do texto
# tiro os espaços das extremidades
# tiro os pontos
# mudo as virgulas por ponto
# tranformo em numero
# retorno o resultado
# se der ValueError eu digo que o valor é None

def limpar_preco(texto):

    sem_simbolo = texto.replace("R$", "")
    sem_espaco = sem_simbolo.strip()
    sem_ponto = sem_espaco.replace(".", "")
    sem_milhar = sem_ponto.replace(",", ".")

    try:
        resultado = float(sem_milhar)
        return resultado
    except ValueError:
        return None

if __name__ == "__main__":
    assert limpar_preco("R$ 1.899,90") == 1899.9
    assert limpar_preco("R$ 379,90") == 379.9
    assert limpar_preco("R$ 49,00") == 49.0
    assert limpar_preco("  R$ 1.149,00 ") == 1149.0
    assert limpar_preco("R$ 12.499,90") == 12499.9
    assert limpar_preco("Indisponível") is None
    print ("passou")