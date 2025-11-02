from jogos import *
from func_timeout import func_timeout, FunctionTimedOut
import random
import math
from copy import copy, deepcopy

#---------------------------------------------#
# Classes representativas do estado e do jogo #
#---------------------------------------------#

state2048 = namedtuple('state2048', 'to_move, board, last_move, score', defaults=("atacante", [[None for n in range(4)] for j in range(4)], None, 0))
class Estado2048_28(state2048):
    
    def fullBoard(self):
        for row in self.board:
            for elem in row:
                if elem == None:
                    return False
        return True
    
    def next_move(self, move):
        if self.to_move == "atacante":
            
            return self.slide(move)
        elif self.to_move == "defensor":
            
            return self.place(move)
    
    def freeSpaces(self):
        return sum([row.count(None) for row in self.board])
    
    def slide(self, direction):
        
        def spaceToMoveND(lista, index):
            i = 0
            while index+i < 3:
                if lista[index+1+i:][0] != None:
                    break
                i += 1
            return i

        def spaceToMoveRD(lista, index):
            i = index
            while i > 0:
                if lista[:i][-1] != None:
                    break
                i -= 1
            return index-i

        newBoard = [[None for n in range(4)] for i in range(4)]
        score = self.score
        bcopy = [[x for x in row] for row in self.board]
        if direction == "direita":
            r = 0
            for row in bcopy:
                newRow = row
                fixedValue = [False for n in range(4)]
                for i in range(1, 4): 
                    elemIndex = len(row)-1-i
                    elem = row[elemIndex]
                    if elem != None: 
                        spaceToMove = spaceToMoveND(row, elemIndex)
                        landingIndex = elemIndex+spaceToMove
                        if landingIndex < 3:
                            if row[landingIndex+1] == elem and not fixedValue[landingIndex+1]:
                                newSpaceToMove = spaceToMoveND(row, landingIndex+1)
                                if newSpaceToMove > 0:
                                    newLandingIndex = landingIndex+1+newSpaceToMove
                                    fixedValue[newLandingIndex] = True
                                    soma = elem+row[elemIndex+spaceToMove]
                                    newRow[newLandingIndex] = soma
                                    score += soma
                                    newRow[elemIndex+spaceToMove] = None
                                    newRow[elemIndex] = None
                                else:
                                    fixedValue[landingIndex+1] = True
                                    soma = elem+row[landingIndex+1]
                                    newRow[landingIndex+1] = soma
                                    score += soma
                                    newRow[elemIndex] = None
                            else:
                                newRow[landingIndex] = elem
                                if spaceToMove != 0:
                                    newRow[elemIndex] = None
                        else:
                            newRow[landingIndex] = elem
                            if spaceToMove != 0:
                                newRow[elemIndex] = None
                newBoard[r] = newRow
                r += 1
        elif direction == "esquerda":
            r = 0
            for row in bcopy:
                newRow = row
                fixedValue = [False for n in range(4)]
                for i in range(1,4): 
                    elemIndex = i
                    elem = row[elemIndex]
                    if elem != None: 
                        spaceToMove = spaceToMoveRD(row, elemIndex)
                        landingIndex = elemIndex-spaceToMove
                        if landingIndex > 0:
                            if row[landingIndex-1] == elem and not fixedValue[landingIndex-1]:
                                newSpaceToMove = spaceToMoveRD(row, landingIndex-1)
                                newLandingIndex = landingIndex-1-newSpaceToMove
                                if newSpaceToMove > 0:
                                    fixedValue[newLandingIndex-newSpaceToMove] = True
                                    soma = elem+row[newLandingIndex]
                                    newRow[newLandingIndex-newSpaceToMove] = soma
                                    score += soma
                                    newRow[newLandingIndex] = None
                                    newRow[elemIndex] = None
                                else:
                                    fixedValue[landingIndex-1] = True
                                    soma = elem+row[landingIndex-1]
                                    newRow[landingIndex-1] = soma
                                    score += soma
                                    newRow[elemIndex] = None
                            else:
                                newRow[landingIndex] = elem
                                if spaceToMove != 0:
                                    newRow[elemIndex] = None
                        else:
                            newRow[landingIndex] = elem
                            if spaceToMove != 0:
                                newRow[elemIndex] = None
                newBoard[r] = newRow
                r += 1
        elif direction == "baixo":
            r = 0
            
            for rowA in bcopy:
                row = [x[r] for x in self.board]
                newRow = row.copy()
                fixedValue = [False for n in range(4)]
                for i in range(1,4): 
                    elemIndex = len(row)-i-1
                    elem = row[elemIndex]
                    if elem != None: 
                        spaceToMove = spaceToMoveND(newRow, elemIndex)
                        landingIndex = elemIndex+spaceToMove
                        if landingIndex < 3:
                            if newRow[landingIndex+1] == elem and not fixedValue[landingIndex+1]:
                                newSpaceToMove = spaceToMoveND(newRow, landingIndex+1)
                                newLandingIndex = landingIndex+1+newSpaceToMove
                                if newSpaceToMove > 0:
                                    fixedValue[newLandingIndex] = True
                                    soma = elem+newRow[elemIndex+spaceToMove]
                                    newRow[newLandingIndex] = soma
                                    score += soma
                                    newRow[elemIndex+spaceToMove] = None
                                    newRow[elemIndex] = None
                                else:
                                    fixedValue[newLandingIndex] = True
                                    soma = elem+newRow[landingIndex+1]
                                    newRow[newLandingIndex] = soma
                                    score += soma
                                    newRow[elemIndex] = None
                            else:
                                newRow[landingIndex] = elem
                                if spaceToMove > 0:
                                    newRow[elemIndex] = None
                        else:
                            newRow[landingIndex] = elem
                            if spaceToMove > 0:
                                newRow[elemIndex] = None
                for i in range(4):
                    newBoard[i][r] = newRow[i]
                r += 1
        elif direction == "cima":
            r = 0
            for rowA in bcopy:
                row = [x[r] for x in self.board]
                newRow = row.copy()
                fixedValue = [False for n in range(4)]
                for i in range(1,4): 
                    elemIndex = i
                    elem = row[elemIndex]
                    if elem != None: 
                        spaceToMove = spaceToMoveRD(newRow, elemIndex)
                        landingIndex = elemIndex-spaceToMove
                        if landingIndex > 0:
                            if newRow[landingIndex-1] == elem and not fixedValue[landingIndex-1]:
                                newSpaceToMove = spaceToMoveRD(newRow, landingIndex-1)
                                newLandingIndex = landingIndex-1-newSpaceToMove
                                if newSpaceToMove > 0:
                                    fixedValue[newLandingIndex] = True
                                    soma = elem+newRow[elemIndex-spaceToMove]
                                    newRow[newLandingIndex] = soma
                                    score += soma
                                    newRow[elemIndex-spaceToMove] = None
                                    newRow[elemIndex] = None
                                else:
                                    fixedValue[newLandingIndex] = True
                                    soma = elem+newRow[landingIndex-1]
                                    newRow[newLandingIndex] = soma
                                    score += soma
                                    newRow[elemIndex] = None
                            else:
                                newRow[landingIndex] = elem
                                if spaceToMove > 0:
                                    newRow[elemIndex] = None
                        else:
                            newRow[landingIndex] = elem
                            if spaceToMove > 0:
                                newRow[elemIndex] = None
                for i in range(4):
                    newBoard[i][r] = newRow[i]
                r += 1
    
        return Estado2048_28(to_move=self.other(), board=newBoard.copy(), last_move=direction, score=score)
    
    def place(self, position):
        newBoard = []
        for i in range(4):
            row = []
            for y in range(4):
                row.append(self.board[i][y])
            newBoard.append(row)
        if isinstance(position, str):
            position = tuple([int(x) for x in position.split(",")])
        newBoard[position[0]][position[1]] = 2
        return Estado2048_28(to_move=self.other(), board=newBoard.copy(), last_move=position, score=self.score)
    
    def other(self):
        return 'atacante' if self.to_move == 'defensor' else 'defensor'
    
    def actions(self):
        if self.to_move == "defensor":
            legalMoves = []
            for i in range(4):
                for j in range(4):
                    if self.board[i][j] == None:
                        legalMoves.append((i, j))
            return legalMoves
                        
        elif self.to_move == "atacante":
            def checkRight(board):
                for row in board:
                    elemFound = False
                    lastElem = -1
                    for i in range(4):
                        elem = row[i]
                        if not elemFound:
                            if elem != None:
                                elemFound = True
                        else:
                            if elem == None or elem == lastElem:
                                return True
                        lastElem = elem
                return False

            def checkLeft(board):
                for row in board:
                    elemFound = False
                    rowRCopy = row[::-1]
                    
                    lastElem = -1
                    for i in range(4):
                        elem = rowRCopy[i]
                        if not elemFound:
                            if elem:
                                elemFound = True
                        else:
                            if elem == None or elem == lastElem:
                                return True      
                        lastElem = elem
                return False

            def checkUp(board):
                columns = [[board[i][j] for i in range(4)] for j in range(4)]
                for col in columns:
                    colRCopy = col[::-1]
                    lastElem = -1
                    elemFound = False
                    for i in range(4):
                        elem = colRCopy[i]
                        if not elemFound:
                            if elem:
                                elemFound = True
                        else:
                            if elem == None or elem == lastElem:
                                return True    
                        lastElem = elem
                return False


            def checkDown(board):
                columns = [[board[i][j] for i in range(4)] for j in range(4)]
                for col in columns:
                    elemFound = False
                    lastElem = False
                    for i in range(4):
                        elem = col[i]
                        if not elemFound:
                            if elem:
                                elemFound = True
                        else:
                            if elem == None or elem == lastElem:
                                return True 
                        lastElem = elem
                return False

            legalMoves = []

            if checkRight(self.board):
                legalMoves.append("direita")

            if checkLeft(self.board):
                legalMoves.append("esquerda")

            if checkUp(self.board):
                legalMoves.append("cima")

            if checkDown(self.board):
                legalMoves.append("baixo")

            return legalMoves
       
    def display(self):
        st = "-------------------------\n"
        for row in self.board:
            rowStr = "|"
            for i in row:
                if i != None:
                    lenStr = len(str(i))
                    if lenStr == 1:
                        rowStr += "  "+str(i)+"  |"
                    elif lenStr == 2:
                        rowStr += " "+str(i)[0]+" "+str(i)[1]+" |"
                    elif lenStr == 3:
                        rowStr += " "+str(i)+" |"
                    elif lenStr == 4:
                        rowStr += str(i)[:2]+" "+str(i)[2:]+"|"
                else:
                    rowStr += "     |"
            rowStr += "\n-------------------------\n"
            st += rowStr 
        print(st)

class Jogo2048_28(Game):

    def __init__(self, startingPosSet):
        board = [[None for n in range(4)] for j in range(4)]
        for startingPos in startingPosSet:
            x, y = startingPos
            board[x][y] = 2
        self.initial = Estado2048_28(board=board)
    
    def actions(self, state):
        return state.actions()

    def result(self, state, move):
        return state.next_move(move)
    
    def utility(self, state, player):
        return state.score if player != state.to_move else -state.score

    def terminal_test(self, state):
        return len(self.actions(state)) == 0 if state.to_move == "atacante" else False

class Jogador:

    def __init__(self, nome, fun):
        self.nome = nome
        self.fun = fun

    def display(self):
        print(self.nome+" ")

def joga2048(jog1, jog2, posIniciais=None, verbose=False):
    if not posIniciais:
        allPos = {(0,0), (0,1), (0,2), (0,3), (1,0), (1,1), (1,2), (1,3), (2,0), (2,1), (2,2), (2,3), (3,0), (3,1), (3,2), (3,3)}
        posIniciais =  set(random.sample(allPos, 2))
    game = Jogo2048_28(posIniciais)
    estado=game.initial
    if verbose:
        estado.display()
    proxjog = jog1
    lista_jogadas=[]
    while not game.terminal_test(estado):
        jogada = proxjog.fun(game, estado)

        if verbose:
            print("\n"+proxjog.nome, "->", jogada,"\n")
        estado=game.result(estado,jogada)
        if verbose:
            estado.display()
        lista_jogadas.append(jogada)
        proxjog = jog2 if proxjog == jog1 else jog1

    if verbose:
        print("\n ! GAME OVER !\n")
        print("Score atacante:", estado.score)
        print("Score defensor:", -estado.score)

    return (lista_jogadas, estado.score)

def joga2048_com_timeout(jog1, jog2, nsec, posIniciais=None, verbose=False):
    if not posIniciais:
        allPos = {(0,0), (0,1), (0,2), (0,3), (1,0), (1,1), (1,2), (1,3), (2,0), (2,1), (2,2), (2,3), (3,0), (3,1), (3,2), (3,3)}
        posIniciais =  set(random.sample(allPos, 2))
    game = Jogo2048_28(posIniciais)
    estado=game.initial
    if verbose:
        estado.display()
    proxjog = jog1
    lista_jogadas=[]
    while not game.terminal_test(estado):

        try:
            ReturnedValue = func_timeout(nsec, proxjog.fun, args=(game, estado))
        except FunctionTimedOut:
            print("pim!", proxjog.nome)
            ReturnedValue = None
        jogada = ReturnedValue
        if jogada == None:
            if verbose:
                print("\n ! GAME OVER !\n")
                print("Score atacante:", estado.score)
                print("Score defensor:", -estado.score)
            return (lista_jogadas, estado.score)

        else:
            if verbose:
                print("\n"+proxjog.nome, "->", jogada,"\n")
            estado=game.result(estado,jogada)
            if verbose:
                estado.display()
            lista_jogadas.append(jogada)
            proxjog = jog2 if proxjog == jog1 else jog1

    if verbose:
        print("\n ! GAME OVER !\n")
        print("Score atacante:", estado.score)
        print("Score defensor:", -estado.score)

    return (lista_jogadas, estado.score)

#-----------------------------------------------#
# Funções de teste para as funções de avaliação #
#-----------------------------------------------#

def compare(jog1ATK, jog1DEF, jog2ATK, jog2DEF, n, fixedStart = None, verbose=False):
    allPos = {(0,0), (0,1), (0,2), (0,3), (1,0), (1,1), (1,2), (1,3), (2,0), (2,1), (2,2), (2,3), (3,0), (3,1), (3,2), (3,3)}
    wins = 0
    losses = 0
    draws = 0
    atkScoreAcc = 0
    defLossAcc = 0
    scoreRondaAcc = 0
    
    for i in range(n):
        if not fixedStart:
            startingPos = set(random.sample(allPos, 2))
        else:
            startingPos = fixedStart
        result1 = joga2048(jog1ATK, jog2DEF, startingPos)[1]
        result2 = joga2048(jog2ATK, jog1DEF, startingPos)[1]
        scoreJ1Atacante = result1
        scoreJ2Atacante = result2
        scoreRonda = result1-result2
        
        if scoreRonda > 0:
            wins += 1
        elif scoreRonda < 0:
            losses += 1
        else:
            draws += 1
        atkScoreAcc += scoreJ1Atacante
        scoreRondaAcc += scoreRonda
        defLossAcc += scoreJ2Atacante
        
    winrate = wins*100/n
    averageAtkScore = atkScoreAcc/n
    averageDefLoss = defLossAcc/n
    averageScoreRonda = scoreRondaAcc/n
    if verbose:
        print(f"({jog1ATK.nome ,jog1DEF.nome} vs {jog2ATK.nome, jog2DEF.nome}) in {n} rounds:")
        print(f"Average winrate for {jog1ATK.nome}:", str(winrate)+"%")
        print(f"Average ATK score for {jog1ATK.nome}:", averageAtkScore)
        print(f"Average DEF loss for {jog1ATK.nome}:", averageDefLoss)
        print(f"Average round score for {jog1ATK.nome}:", averageScoreRonda)
    return (winrate, averageAtkScore, averageDefLoss, averageScoreRonda)
    
def averageNjogosAtacante(fAtk, fDef, n, fixedStart=None, verbose=False):
    acc = 0
    for i in range(n):
        if fixedStart:
            startingPos = fixedStart
        else:
            allPos = {(0,0), (0,1), (0,2), (0,3), (1,0), (1,1), (1,2), (1,3), (2,0), (2,1), (2,2), (2,3), (3,0), (3,1), (3,2), (3,3)}
            startingPos = set(random.sample(allPos, 2))
        acc += joga2048(fAtk, fDef, startingPos)[1]
    if verbose:
        print(fAtk.nome, "VS", fDef.nome)
        print("Winrate for ATK:", acc/n)
    return acc/n

def averageNjogosDefensor(fDef, fAtk, n, fixedStart=None, verbose=False):
    acc = 0
    for i in range(n):
        if fixedStart:
            startingPos = fixedStart
        else:
            allPos = {(0,0), (0,1), (0,2), (0,3), (1,0), (1,1), (1,2), (1,3), (2,0), (2,1), (2,2), (2,3), (3,0), (3,1), (3,2), (3,3)}
            startingPos = set(random.sample(allPos, 2))
        acc += joga2048(fAtk, fDef, startingPos)[1]
    if verbose:
        print(fDef.nome, "VS", fAtk.nome)
        print("Winrate for DEF:", acc/n)
    return acc/n

def matchups(jogAtk, jogDef, listaParesJogadores, n, fixedStart=None):
    results = []
    for opAtk, opDef in listaParesJogadores:
        wr, avgAtk, avgDef, avScore = compare(jogAtk, jogDef, opAtk, opDef, n, fixedStart)
        results.append([(opAtk.nome, opDef.nome), wr, avgAtk, avgDef, avScore])
    
    sorted(results, key = lambda x: x[1])
    results.reverse()
    print("Matchups for", (jogAtk.nome, jogDef.nome), ":\n")
    acc = 0
    for i in range(len(results)):
        name, wr, avgAtk, avgDef, avScore = results[i]
        print("OPPONENT:", name)
        print("Winrate =", wr)
        print("Average ATK score =", avgAtk)
        print("Average DEF loss =", avgDef)
        print("Average round score =", avScore,"\n")
        acc += avScore
    print("AVERAGE SCORE OVERALL =", acc/len(listaParesJogadores), "\n")
    
def joga2048NN(lista1, lista2, n=1, nsec=1):
    jogos = []
    for jogATK, jogDEF in lista1:
        for advATK, advDEF in lista2:
            if (jogATK, jogDEF) != (advATK, advDEF):
                for i in range(n):
                    r_jogo1 = joga2048_com_timeout(jogATK, advDEF, nsec)[1]
                    r_jogo2 = joga2048_com_timeout(advATK, jogDEF, nsec)[1]
                    resultTotal = r_jogo1-r_jogo2
                    jogos.append(((jogATK, jogDEF), (advATK, advDEF), resultTotal))
    return jogos

def faz_campeonato(listaParesJogadores, n=1, nsec=10):

    resultado_jogos = joga2048NN(listaParesJogadores, listaParesJogadores, n, nsec)
    tabela = dict([(jog, [0, 0]) for jog in listaParesJogadores])
    for jogo in resultado_jogos:
        if jogo[2] > 0:
            tabela[jogo[0]][0] += 1

        elif jogo[2] < 0:
            tabela[jogo[1]][0] += 1
        tabela[jogo[0]][1] += jogo[2]
    classificacao = list(tabela.items())
    classificacao.sort(key=lambda p: -p[1][1])
    print("JOGADOR", "VITÓRIAS", "SCORE")
    for jog, results in classificacao:
        print(tuple([j.nome for j in jog]), "->", results[0], "wins, score =", results[1])

def faz_eliminatoria(listaParesJogadores, n=1, nsec=10):
    remaining = [x for x in listaParesJogadores]
    eliminated = [[] for n in range(int(math.log2(len(remaining))))]
    random.shuffle(remaining)
    ronda = 0
    while len(remaining) > 1:
        print("\n------- ROUND", str(ronda+1),"-------" )
        paresParaRonda = [(remaining[i], remaining[i+1]) for i in range(0, len(remaining), 2)] 
        for par in paresParaRonda:
            print()
            nome1 = tuple([x.nome for x in par[0]])
            nome2 = tuple([x.nome for x in par[1]])
            print("!!!", nome1, "VS", nome2, "!!!")
            score1 = 0
            score2 = 0
            for i in range(n):
                print("|                    GAME", i, "                   |")
                gameScore1 = joga2048_com_timeout(par[0][0], par[1][1], nsec)[1]
                gameScore2 = joga2048_com_timeout(par[1][0], par[0][1], nsec)[1]
                score1 += gameScore1
                score2 += gameScore2
                print(nome1, "score = ", gameScore1)
                print(nome2, "score = ", gameScore2)
            
            print("\n/ MATCH END! \ ")
            if score1 > score2:
                winner = par[0]
                loser = par[1]
                print(nome1, "won with a total of", score1, "points")
            elif score2 > score1:
                winner = par[1]
                loser = par[0]
                print(nome2, "won with a total of", score2, "points")
            else:
                random.shuffle(par)
                winner, loser = par
                print("A tie happened but", tuple([x.nome for x in winner]), "was randomly chosen to continue")
            eliminated[ronda].append(loser)
            remaining.remove(loser)
        print("\n")
        ronda += 1
        
    print("------- GAME END -------" )
    print("!!! FINAL WINNER:", tuple([x.nome for x in remaining[0]]),"!!!")
    i = 0
    for pastElims in eliminated:
        print(f"-- Eliminated in round {i+1} --")
        for el in pastElims:
            print(tuple([x.nome for x in el]))
        i += 1

#------------------------------------#
# Funções de avaliação dos jogadores #
#------------------------------------#

# -> Random

def f_aval_random_play_28(jogo, estado):
    return random.choice(estado.actions())

# -> Obsessive

def obsessive_atk_28(jogo, estado):
    actions = estado.actions()
    if "cima" in actions:
        return "cima"
    elif "esquerda" in actions:
        return "esquerda"
    elif "direita" in actions:
        return "direita"
    elif "baixo" in actions:
        return "baixo"
    return None

def obsessive_def_28(jogo, estado):

    actions = estado.actions()
    minDistance = 7
    bestPos = None
    for tup in actions:
        distanceToTopLeft = tup[0]+tup[1]
        if distanceToTopLeft < minDistance:
            minDistance = distanceToTopLeft
            bestPos = tup

    return bestPos

# -> Hipólito

def f_aval_atk_pontos_28(estado, jogador):
    return estado.score
def f_aval_def_pontos_28(estado, jogador):
    return -estado.score

# -> FreeSpace

def f_aval_atk_freeSpace_28(estado, jogador):
    return estado.freeSpaces()
def f_aval_def_freeSpace_28(estado, jogador):
    return -estado.freeSpaces()

# -> Vertex

def f_aval_atk_vertex_28(estado, jogador):

    quadrants = [((0,0), (0,1), (1,0), (1,1)), ((0, 3), (0, 2), (1,2), (1,3)), ((3,0), (3,1), (2,0), (2,1)), ((3,3), (3,2), (2,2), (2,3))]
    quadrantValues = {}
    for quadrant in quadrants:
        qAcc = 0
        i = 0
        for pos in quadrant:
            target = estado.board[pos[0]][pos[1]]
            if target != None:
                if i == 0:
                    qAcc += target*2
                else:
                    qAcc += target
            i += 1
        quadrantValues[quadrant] = qAcc
    largestQuadrant = max(quadrantValues, key=quadrantValues.get) 
    
    return quadrantValues[largestQuadrant]*3+estado.score

def f_aval_def_vertex_28(estado, jogador):

    quadrants = [((0,0), (0,1), (1,0), (1,1)), ((0, 3), (0, 2), (1,2), (1,3)), ((3,0), (3,1), (2,0), (2,1)), ((3,3), (3,2), (2,2), (2,3))]
    quadrantValues = {}
    for quadrant in quadrants:
        qAcc = 0
        i = 0
        for pos in quadrant:
            target = estado.board[pos[0]][pos[1]]
            if target != None:
                if i == 0:
                    qAcc += target*2
                else:
                    qAcc += target
            i += 1
        quadrantValues[quadrant] = qAcc
    largestQuadrant = max(quadrantValues, key=quadrantValues.get)     

    return -(quadrantValues[largestQuadrant]*3+estado.score)

# -> Weighter

def f_aval_atk_weighter_28(estado, jogador):
    board = estado.board
    WEIGHT_MATRIX = [
        [2048, 1024, 64, 32],
        [512, 128, 16, 2],
        [256, 8, 2, 1],
        [4, 2, 1, 1]
    ]
    result = 0
    for i in range(len(board)):
        for j in range(len(board)):
            target = board[i][j]
            if target != None:
                result += target * WEIGHT_MATRIX[i][j]
    return result
    
def f_aval_def_weighter_28(estado, jogador):
    board = estado.board
    WEIGHT_MATRIX = [
        [2048, 1024, 64, 32],
        [512, 128, 16, 2],
        [256, 8, 2, 1],
        [4, 2, 1, 1]
    ]
    result = 0
    for i in range(len(board)):
        for j in range(len(board)):
            target = board[i][j]
            if target != None:
                result += target * WEIGHT_MATRIX[i][j]
    return -result


# -> Repeat

def f_aval_atk_repeat_28(estado, jogador):

    board = estado.board
    matches = 0
    foundValues = []
    for i in range(len(board)):
        for j in range(len(board)):
            target = board[i][j]
            if target != None:
                if target in foundValues:
                    matches += 1
                else:
                    foundValues.append(target)          
    return matches

def f_aval_def_repeat_28(estado, jogador):

    board = estado.board
    matches = 0
    foundValues = []
    for i in range(len(board)):
        for j in range(len(board)):
            target = board[i][j]
            if target != None:
                if target in foundValues:
                    matches += 1
                else:
                    foundValues.append(target)
    return -matches


# -> Grad

def f_aval_atk_grad_28(estado, jogador):

    fullBoard = 0
    if estado.fullBoard():
        fullBoard = 200000
    weithedMatrix = [
        [2048, 1024, 64, 32],
        [512, 128, 16, 2],
        [256, 8, 2, 1],
        [4, 2, 1, 1]
    ]
    scalar = 0
    freeTiles = 0
    for y in range(4):
        for m in range(4):
            value = estado.board[y][m]
            if value == None or value == 0:
                freeTiles += 1
                value = 0
            scalar += value * weithedMatrix[y][m]

    return freeTiles ** 2 + scalar - fullBoard


def f_aval_def_grad_28(estado, jogador):

    fullBoard = 0
    if estado.fullBoard():
        fullBoard = 200000
    weithedMatrix = [
        [2048, 1024, 64, 32],
        [512, 128, 16, 2],
        [256, 8, 2, 1],
        [4, 2, 1, 1]
    ]
    scalar = 0
    ocuppiedTiles = 0
    for y in range(4):
        for m in range(4):
            value = estado.board[y][m]
            if value == None or value == 0:
                value = 0
            else:
                ocuppiedTiles += 1
            scalar += value * weithedMatrix[y][m]

    return ocuppiedTiles ** 2 - scalar + fullBoard

# -> AllBot

def func_ataque_28(estado, jogador):

    fullBoardBestValue = 0
    if estado.fullBoard():
        fullBoardBestValue = 200000
    weithedMatrix = [[10, 8, 7, 6.5], [.5, .7, 1, 3], [-.5, -1.5, -1.8,
                     -2], [-3.8, -3.7, -3.5, -3]]
    scalar = 0
    freeTiles = 0
    copies = boardCopy(estado.board)
    newTable = copies[0]
    filteredCol = copies[1]
    for y in range(4):
        for m in range(4):
            value = estado.board[y][m]
            if value == None or value == 0:
                freeTiles += 1
                value = 0
            scalar += value * weithedMatrix[y][m]
    merg = merges(newTable,(filteredCol))

    return freeTiles**2+ scalar -fullBoardBestValue+merg*10-largesTilePosition(newTable)[0]


def func_defesa_28(estado, jogador):

    fullBoardBestValue = 0
    if estado.fullBoard():
        fullBoardBestValue = 200000
    weithedMatrix = [[10, 8, 7, 6.5], [.5, .7, 1, 3], [-.5, -1.5, -1.8,
                     -2], [-3.8, -3.7, -3.5, -3]]
    scalar = 0
    ocuppiedTiles = 0
    copies = boardCopy(estado.board)
    newTable = copies[0]
    filteredCol = copies[1]
    for y in range(4):
        for m in range(4):
            value = estado.board[y][m]
            if value == None or value == 0:
                value = 0
            else:
                ocuppiedTiles += 1
            scalar += value * weithedMatrix[y][m]

    return ocuppiedTiles ** 2 + -scalar  + fullBoardBestValue - merges(newTable, filteredCol) * 10+largesTilePosition(newTable)[0]

#-------------------------------------------------#
# Funções auxiliares dos jogadores e do enunciado #
# ------------------------------------------------#

def execAcoes(acoes, jogo, estadoInicial):
    estadoInicial.display()
    estado = estadoInicial
    for act in acoes:
        if jogo.to_move(estado) == "atacante":
            print("Jogador:",jogo.to_move(estado),"\nDesliza para:",act,"\n")
        else:
            print("Jogador:",jogo.to_move(estado),"\nColoca peça na posição:",act,"\n")
        estado = jogo.result(estado, act)
        estado.display()

def merges(board, filteredCol):
    merges = 0
    mergesVert = 0
    for y in range(4):
        filteredRow = list(filter(lambda x: x != 0, board[y]))
        for m in range(1, len(filteredRow)):
            if filteredRow[m - 1] == filteredRow[m]:
                merges += 1
                filteredRow[m - 1] = 0
                filteredRow[m] = 0
        copy =  filteredCol[y].copy()
        copy = list(filter(lambda x: (x != 0), copy)) 
        for m in range(1, len(copy)):
            if(copy[m-1]== copy[m]):
                mergesVert+=1
                copy[m-1] = 0
                copy[m] = 0
    return max(mergesVert,merges)

def smoothness(board):
    smoothness = 0
    for i in board:
        for j in range(3):
            smoothness += abs(i[j] - i[j + 1])

    for i in range(4):
        for j in range(3):
            smoothness += abs(board[j][i] - board[j + 1][i])
    return smoothness

def largesTilePosition(board):
    values = (0,0)
    for i in range(4):
        for j in range(4):
            if(board[i][j]>board[values[0]][values[1]]):
                values = (i,j)

    return (abs(values[0] - 0) + abs(values[1] - 0),board[values[0]][values[1]])

def monotonocity(board,filteredCol):
    monotonocityLeft = 0
    monotonocityRight = 0
    for i in range(4):
        for j in range(3):
            if(board[i][j-1] > board[i][j]):
                monotonocityLeft += pow(board[j][i-1], 4) - pow(board[j][i], 4)
            else:
                monotonocityRight += pow(board[j][i], 4) - pow(board[j][i-1], 4)

    return min(monotonocityLeft,monotonocityRight)            

def boardCopy(board):
    newTable = []
    filteredCol = []
    for y in range(4):
        newTableRow = []
        collumn = []
        for m in range(4):
            newValue = board[y][m]
            if newValue == None:
                newValue = 0
            newTableRow.append(newValue)
            newValueCol = board[m][y]
            if newValueCol == None:
                newValueCol = 0
            collumn.append(newValueCol)
        newTable.append(newTableRow)
        filteredCol.append(collumn)
    return (newTable, filteredCol)
