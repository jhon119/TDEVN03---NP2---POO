from test_zezinho import Zezinho

def test_criar_robo():
    robo = Zezinho()
    assert robo is not None

def test_nome_robo():
    robo = Zezinho()
    assert robo.__class__.__name__ == "Zezinho"
