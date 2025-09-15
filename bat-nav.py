import random

TAILLE_MER = 6
NB_NAVIRES = 5

flotte_player = [['🌊' for _ in range(TAILLE_MER)] for _ in range(TAILLE_MER)]
flotte_ia = [['🌊' for _ in range(TAILLE_MER)] for _ in range(TAILLE_MER)]
map_ennemi = [['🌊' for _ in range(TAILLE_MER)] for _ in range(TAILLE_MER)]

def navires_ennemis(grille, nombre):
    for _ in range(nombre):
        x, y = random.randint(0, TAILLE_MER - 1), random.randint(0, TAILLE_MER - 1)
        while grille[x][y] == '⛵':
            x, y = random.randint(0, TAILLE_MER - 1), random.randint(0, TAILLE_MER - 1)
        grille[x][y] = '⛵'

navires_ennemis(flotte_ia, NB_NAVIRES)

def afficher_mer(grille, est_joueur = True):
    print("   " + "   ".join(str(i + 1) for i in range(TAILLE_MER)))
    for i, ligne in enumerate(grille):
        if est_joueur:
            # afficher la grille du joueur
            print(f"{i + 1:2} " + "  ".join(ligne))
        else:
            grille_ennemi = ['🌊' if cell == '⛵' else cell for cell in ligne]
            print(f"{i + 1:2} " + "  ".join(grille_ennemi))
    print()

def placement_flotte(grille, nombre):
    for i in range(nombre):
        afficher_mer(grille)
        while True:
            try:
                x = int(input(f"Entrez la ligne pour placer votre navire {i+1} (1-6): ")) - 1
                y = int(input(f"Entrez la colonne pour placer votre navire {i+1} (1-6): "))- 1
                if 0 <= x < TAILLE_MER and 0 <= y < TAILLE_MER:
                    if grille[x][y] == '⛵':
                        print("il y a déjà un navire ici, choisi un autre emplacement")
                    else:
                        grille[x][y] = '⛵'
                        break
                else:
                    print("coordonnées hors limites, entre un chiffre en 1 et 6 inclus")
            except ValueError:
                print("Entre un nombre valide, ça ça ne l'est pas")

placement_flotte(flotte_player, NB_NAVIRES)

def play_game():
    ship_player = NB_NAVIRES
    ship_ia = NB_NAVIRES

    while ship_player > 0 and ship_ia > 0:
        #tour du joueur
        print("ton tour :")
        afficher_mer(flotte_player, est_joueur = True)
        afficher_mer(map_ennemi, est_joueur = False)

        while True:
            try:
                x = int(input("Entrez la ligne pour tirer votre missile (1-6): ")) - 1
                y = int(input("Entrez la colonne pour tirer votre missile (1-6): ")) - 1
                if 0 <= x < TAILLE_MER and 0 <= y < TAILLE_MER:
                    break
                else:
                    print('Tu as tiré sur un innocent bateau de pêche, pas grave recommence')
            except ValueError:
                print("Le tir est parti s'ecraser sur la côte et tu as tué des milliers d'innocent, pas grave recommence.")

        if flotte_ia[x][y] == '⛵':
            print("Ennemi touché !")
            map_ennemi[x][y] = '💥'
            flotte_ia[x][y] = '💥'
            ship_ia -= 1
        
        else:
            print("dans l'eau !")
            map_ennemi[x][y] = '❌'

        #tour de l'ia
        print("tour de l'ia")
        x, y = random.randint(0, TAILLE_MER - 1), random.randint(0, TAILLE_MER - 1)
        print(f"les ennemis tirent en ({x + 1}, {y + 1}):")

        if flotte_player[x][y] == '⛵':
            print('un de tes navires est touché !!!')
            flotte_player[x][y] = '💥'
            ship_player -= 1
        else:
            print("l'ennemi a tiré à l'eau !!!")
            flotte_player[x][y] = '❌'

    if ship_ia == 0:
        print("bravo c'est gagné !")
    else:
        print('dommage ... tu as perdu.')

play_game()