#pego o valor antigo e atual como parametro
# se o valor antigo for igua a zero
# retorno None
# faça o calculo
# retorno resultado

def variacao_percentual(preco_antigo, preco_novo):
    
    if preco_antigo == 0:
        return None
    
    resultado = (preco_novo - preco_antigo) / preco_antigo * 100
    return round(resultado, 2)

if __name__ == "__main__":
    assert variacao_percentual(100, 80) == -20.0
    assert variacao_percentual(100, 125) == 25.0
    assert variacao_percentual(379.9, 379.9) == 0.0
    assert variacao_percentual(1899.9, 1700.0) == -10.52
    assert variacao_percentual(0, 50) is None
    print ("todos os testes passaram")