print("o __name__ deste arquivo é:", __name__)
def dobro(n):
    return n * 2

if __name__ == "__main__":
    assert dobro(3) == 6
    print("testes de calculos passaram")