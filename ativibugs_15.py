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
        super().__init__(nome)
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
    a.falar() 

lin()

#exercício 5

class Produto: 
 
    def __init__(self, preco): 
        self.__preco = preco 
 
    def get_preco(self, valor): 
        if valor > 0: 
          self.__preco = valor 
 
    def set_preco(self): 
        return self.__preco 
 
p = Produto(50) 
p.get_preco(100) 
print(p.set_preco())

lin()

#exercício 6

class Animal: 
 
    def __init__(self, nome): 
        self.nome = nome 
 
class Vaca(Animal): 
 
    def falar(self): 
        return(self.nome, "faz muuu") 
 
v = Vaca("Mimosa") 
print(v.falar())

lin()

#exercício 7

class Conta: 
 
    def __init__(self, saldo): 
        self._saldo = saldo 
 
    def depositar(self, valor): 
        if valor > 0: 
            self._saldo += valor 

    def get_saldo(self):
        return self._saldo

 
conta = Conta(1000) 
conta.depositar(500) 
print(conta.get_saldo()) 

lin()

#exercício 8

class Animal: 
 
    def falar(self): 
        print("Som") 
 
class Pato(Animal): 
 
    def falar(self): 
        print("Quack") 
 
p = Pato() 
p.falar()

lin()

#exercício 9

class Pessoa: 
 
    def __init__(self, nome): 
        self.nome = nome 
 
class Aluno(Pessoa): 
 
    def estudar(self): 
        print(self.nome, "está estudando") 
 
a = Aluno("Lucas") 
a.estudar()

lin()

#exercício 10

class Animal: 
 
    def __init__(self, nome): 
        self.nome = nome 

    def falar(self): 
        print("faz som") 
 
class Cachorro(Animal): 
 
    def __init__(self, nome): 
        super().__init__(nome) 
        print(f"{self.nome} faz au au ")
 
 
animais = [ 
Cachorro("Bolt"), 
Animal("Bicho") 
] 
 
for a in animais: 
    a.falar() 
    
lin()

#exercício 11

class Produto: 
 
    def __init__(self, preco): 
        self.__preco = preco 


 
p = Produto(100) 
p.__preco = -200 
print(p.__preco) 

lin()

#exercício 12
class Animal: 

    def __init__(self, nome):
        self.nome = nome
 
    def falar(self): 
        print("Som") 
 
class Gato(Animal): 
 
    def falar(self): 
        print(f"{self.nome} faz Miau") 
 
class Cachorro(Animal): 
 
    def falar(self): 
        print(f"{self.nome} faz Au au") 
 
animais = [Gato("Fred"), Cachorro("Nick")] 
 
for a in animais: 
    a.falar() 
 
lin()

#exercício 13
class Conta: 
 
    def __init__(self, saldo): 
        self.__saldo = saldo 
 
    def sacar(self, valor): 
        if valor <= self.__saldo: 
            self.__saldo -= valor 

    def exibir(self):
        return self.__saldo
 
c = Conta(500) 
c.sacar(100) 
print(c.exibir())

lin()

#exercíccio 14
class Animal: 
 
    def __init__(self, nome): 
        self.nome = nome 
 
class Gato(Animal): 
 
    def falar(self): 
        print(self.nome, "mia") 
 
g = Gato("Luna") 
g.falar() 

lin()

#exercício 15

class Pessoa: 
 
    def __init__(self, nome): 
        self.nome = nome 
 
class Professor(Pessoa): 
 
    def ensinar(self): 
        print(self.nome, "ensina") 
 
prof = Professor("Pedro") 
prof.ensinar() 

lin()

#Exercício 16
class Animal: 

    def __init__(self, nome):
        self.nome = nome
 
    def falar(self): 
        print("Som") 
 
class Gato(Animal): 
 
    def miar(self): 
        print(f"{self.nome} faz Miau") 
 
g = Gato("mike") 
g.miar()

lin()

#exercício 17

class Conta: 
 
    def __init__(self, saldo): 
        self._saldo = saldo 
 
    def set_saldo(self, valor): 
        if valor >= 0: 
            self._saldo = valor 
 
c = Conta(100) 
c.set_saldo(-50) 
print(c.set_saldo()) 

 