# 1. Cria um tuplo hero que contenha: nome, nível, vida, e experiência. Depois, imprime uma frase no formato: “O herói <nome> está no nível <nível> com <vida> HP e <experiência> XP.”
hero = ("Kirin",5, 100, 70)
name, level, vida,experience = hero
check_id = [name, level, vida,experience]
print("The hero named ", name, "he is level ", level,  "with ", vida, "Hp ", experience, "exp") 

#1 teacher
hero = ("Pedro", 18, 134, 85)
string = "O herói " + hero[0] + " está no nível " + str(hero[1]) + " com " +str(hero[2]) +" HP e "+ str(hero[3])+ "XP."
print(string)

# 2 . Define um tuplo spawn_point com as coordenadas iniciais (0, 0, 0) e imprime cada valor num formato legível.
spawn_point = (0,0,0)
x,y,z = spawn_point
print("Posicao do spawnpoint: " + " x: " +str(x)+ " y: " +str(y) + " z: " +str(z))

#3. Cria um tuplo npc com um nome, uma idade e uma lista de itens que o NPC vende (3 strings). Depois imprime apenas o nome e a lista de itens.
npc = ("Pedro", 57, ["Espada", "escudo", "Arco"])
print(npc[::2])

#4. Cria um tuplo moedas = (5, 10, 2) que representa o número de moedas de ouro, prata e bronze.Cada moeda tem um valor diferente (5, 3, 1), no final imprime: Moedas de cada tipo; total de moedas, valor por moedas e valor total
moedas = (5, 10, 2)
valor = (5, 3, 1)

total = moedas[0] + moedas[1] + moedas[2]

valor_total = 0
print("moedas de cada tipo: " + str(moedas[0])+ " de ouro;" + str(moedas[1]) + " de prata;" + str(moedas[2]) + " de bronze;")
print("total de moedas: " + str(total))
print("valor por tipo: " + str(moedas[0]*valor[0] )+ " de ouro;" + str(moedas[1]*valor[1]) + " de prata;" + str(moedas[2]*valor[2]) + " de bronze;")

for i in range(0, len(moedas)):
    valor_total += moedas[i]*valor[i]
print("Valor toral e: ", valor_total)
#5. Cria um tuplo scores = ("Ana", "Bruno", "Carla", "David", "Eva") Atribui as duas primeiras variáveis a uma lista primeiros e guarda o resto na lista outros. No final imprime as duas listas

scores = ("Ana", "Bruno", "Carla", "David", "Eva")

primeiro = scores[:2]
outros = scores[2:]

print(primeiro)
print(outros)

