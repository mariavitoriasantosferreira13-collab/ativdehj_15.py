def lin():
   print("-"*40)

#exercício 1
class Animal: 
 
    def __init__(self, nome): 
        self.nome = nome 
 
class Cachorro(Animal): 
 
    def __init__(self, nome, raca):
     self.nome = nome 
     self.raca = raca
 
c = Cachorro("Bolt", "Labrador") 
print(c.nome) 
print(c.raca)

lin()

#exercício 2
class Conta: 
 
    def __init__(self, saldo): 
        self._saldo = saldo 
 
    def sacar(self, valor): 
        if valor <= self._saldo: 
            self._saldo -= valor 
 
conta = Conta(1000) 
print(conta._saldo) 

lin()

#exercício 3
class Pessoa: 
 
    def __init__(self, nome): 
        self.nome = nome 
 
class Professor(Pessoa): 
 
    def __init__(self, nome, disciplina): 
        self.nome = nome
        self.disciplina = disciplina 
 
p = Professor("Ana", "Programação") 
print(p.nome) 
print(p.disciplina)

lin()

#exercício 4
class Animal: 
 
    def falar(self): 
        print("Som") 
 
class Gato(Animal): 
 
    def falar(self): 
        print("Miau") 
 
class Cachorro(Animal): 
 
    def falar(self): 
        print("Au au") 
 
animais = [Gato(), Cachorro()] 
 
for a in animais: 
    Animal.falar() 