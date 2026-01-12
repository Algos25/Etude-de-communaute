#!/usr/bin/env python3

reseau1 = {
"Alice" : ["Bob","Dan"],
"Bob" : ["Alice","Carl","Dan"],
"Carl" : ["Bob"],
"Dan" : ["Alice","Bob"]
}


reseau2 = {
"Alice" : ["Bob","Dan"],
"Bob" : ["Alice","Dan"],
"Dan" : ["Alice","Bob"]
}

p_amis = ["Yasmine","Muriel",
        "Yasmine","Joel",
        "Yasmine","Thomas",
        "Muriel","Joel",
        "Thomas","Daria",
        "Thomas","Carole",
        "Joel","Nassim",
        "Joel","Ali",
        "Joel","Andrea",
        "Nassim","Ali",
        "Nassim","Andrea",
        "Ali","Andrea",
        "Andrea","Valentin",
        "Leo","Valentin",
        "Thierry","Leo",
        "Leo","Axel",
        "Axel","Thierry"]

reseau3 = {
    'Yasmine': ['Muriel', 'Joel', 'Thomas'],
    'Muriel': ['Yasmine', 'Joel'],
    'Joel': ['Yasmine', 'Muriel', 'Nassim', 'Ali', 'Andrea'], 
    'Thomas': ['Yasmine', 'Daria', 'Carole'],
    'Daria': ['Thomas'],
    'Carole': ['Thomas'], 
    'Nassim': ['Joel', 'Ali', 'Andrea'],
    'Ali': ['Joel', 'Nassim', 'Andrea'], 
    'Andrea': ['Joel', 'Nassim', 'Ali', 'Valentin'], 
    'Valentin': ['Andrea', 'Leo'], 
    'Leo': ['Valentin', 'Thierry', 'Axel'],
    'Thierry': ['Leo', 'Axel'], 
    'Axel': ['Leo', 'Thierry']
    }


#################################################################################   QUESTION 1 ########################################################################################
def cree_reseau(tab) :
    '''
    Crée un dictionnaire représentant un réseau d'amis à partir d'un tableau de personnes.

    Paramètres:
        tab: Un tableau contenant des noms de personnes afin de créer un réseau sous forme de dictionnaire.

    Retourne dictionnaire où les clés sont les éléments de la liste et les valeurs sont 
    des listes contenant les éléments connectés à la clé.
    '''
    i = 0 # Initialisation de la variable d'itération
    dico = {} # Initialisation du dictionnaire qui va contenir le réseau

    while i < len(tab) : # Répétition de la boucle jusqu'as ce que le tableau passé en paramètre soit entièrement traversé
        if tab[i] not in dico:   # Création de la clé correspondant à la personne dans le tableau si pas déja fait
            dico[tab[i]] = []

        if tab[i] in dico:    # Ajout de l'amis de la personne  en tant que valeur dans la clé lui correspondant
            if i%2 == 0 :                 #Ajoute la personne à la position suivante si position actuelle impair
                dico[tab[i]].append(tab[i + 1])
            else:                      #Ajoute la personne à la position précédente si position actuelle pair
                dico[tab[i]].append(tab[i - 1])

        i += 1 # Ajout d'une valeur à l'indice d'ittération
    # Fin de boucle
    return dico # Renvoie du dictionnaire contenant le réseau 



#################################################################################   QUESTION 3 ########################################################################################

def liste_personnes(reseau) :
    """
    Retourne un tableau avec les noms de toutes les personnes figurant dans le réseau.

    Paramètres:
        reseau: Un dictionnaire qui représente le réseau social, 
        où les clés sont les noms des personnes et les valeurs 
        sont ceux de leurs amis.

    Retourne une liste contenant les noms de toutes les personnes du réseau.
    """
    return list(reseau.keys()) # Renvoie la liste des clés car chaque personne correspond à une clé dans le réseau



#################################################################################   QUESTION 4 ########################################################################################

def sont_amis(pers1, pers2, reseau) :
    """
    Vérifie si les deux personnes passés en paramètres sont amis.

    Paramètres :
        pers1, pers2 :
            Des chaines de caractère représentant les personnes, potentiellement amis.
        reseau :
            Un dictionnaire représentant un réseau social dont les clés sont les personnes, et les valeurs sont leurs amis
    
    Retourne un booléen confirmant, ou non si les deux personnes dans ce réseau sont bien amis (Vrai ou Faux)
    """
    if len(pers1) <= 0 : # Retourne le booléen False si le tableau de valeurs correspondant à pers1 dans le réseau est vide 
        return False
    return pers2 in reseau[pers1] # Retourne True si pers2 est dans le tableau d'amis pers1, sinon retourne False


#################################################################################   QUESTION 5 ########################################################################################

def sont_amis_de(pers, groupe, reseau) :
    """
    Vérifie si parmi un réseau, toutes les personnes d'un groupe désigné dans la fonction sont amis de la personne nommée.

    Paramètres :
        pers :
            Chaines de caractères représentant une personne faisant partie d'un réseau.
        groupe :
            Tableau contenant pour valeurs des personnes, représentant un groupe de personnes.
        reseau :
            Dictionnaire modélisant le réseau dont font partie la personne et le groupe désigné, et dont les clés sont les personnes, et les valeurs leurs amis.
    
    Retourne un booléen confirmant, ou non si toutes les personnes faisant partie du groupe sont amis avec la personne désigné. 
    """
    for personne in groupe : # Initialise la boucle afin de traverser le tableau groupe
        if  not sont_amis(pers,personne,reseau) : # Renvoie le booléen False si une des personnes dans groupe ne font pas partie du tableau d'amis de pers 
            return False
    return True # Retourne True (Vrai) si aucune des personnes dans le tableau groupe ne manque dans celui d'amis de pers dans le reseau



#################################################################################   QUESTION 6 ########################################################################################

def est_comu(groupe, reseau) :
    """
    Détermine si un groupe de personnes, est une communauté.

    Paramètres:
        groupe :
            Tableau de personnes formant un groupe d'amis
        reseau :
            Un dictionnaire représentant le réseau, dont les clés et les valeurs représentent des personnes et leurs amis.
    
    Retourne Vrai si ce groupe est une communauté, et Faux si sa ne l'est pas.
    """
    group_temp = [] # Initialisation d'un tableau faisant guise de variable tampon
    i = 0 # Initialisation de la variable d'ittération de la boucle
    while i < len(groupe) : # Ittération de la boucle jusqu'as ce que la boucle aie ittéré sur tout le tableau groupe
        group_temp = groupe.copy() # Copie du tableau dans le tableau tampon
        group_temp.pop(i) # Suppression de la personne à la position correspondante du tableau
        if not(sont_amis_de(groupe[i], group_temp, reseau)) : # Renvoie False (Faux) si le membre du groupe n'est pas amis avec tous les membres
            return False
        i += 1 # Réittération de la boucle à la prochaine position dans le tableau groupe
    return True # Renvoie True si toutes les personnes du groupe sont amis avec tous les autres membres du groupe
    


#################################################################################   QUESTION 7 ########################################################################################
def comu(groupe, reseau) :
    """
    Trouve les personnes qui sont amies avec toutes les personnes du groupe, groupe faisant partie d'un réseau.

    Paramètres :
        groupe :
            Tableau de noms de personnes.
        reseau :
            Dictionnaire dont les clés sont des personnes, et dont les valeurs représentent leurs amis, qui représente un réseau.
    
    Retourne un tableau contenant les noms des personnes amies avec toutes les personnes du groupe passé en paramètres.
    """
    comunaute = [] # Initialisation du tableau qui contiendra les noms des personnes amies avec toutes les personnes du groupe
    for k in groupe : # Initialisation de la boucle qui va traverser le groupe
        if sont_amis_de(k, comunaute, reseau) : # Si la personne correspondante est amie avec toutes les personnes dans la communauté, nous l'ajoutons à communaute
            comunaute.append(k)
    return comunaute # Renvoie communauté

#################################################################################   QUESTION 8 ########################################################################################
def tri_popu(groupe, reseau) :
    """
    Trie l'ordre des personnes présentes dans le groupe faisant partie d'un réseau par ordre de popularité (nombre d'amis + élevé à - élevé).

     Cette fonction réorganise une liste de personnes (groupe) en fonction de son nombre d'amis dans le réseau.
    Paramètres :
        groupe :
            Tableau de noms de personnes.
        reseau :
            Dictionnaire dont les clés sont des personnes, et dont les valeurs représentent leurs amis, représentant ainsi un réseau.
    """
    i = 0 # Initialisation de l'ittérateur pour la boucle
    while i < len(groupe) : # N'arrête pas la boucle tant que nous n'avons pas entièrement parcouru groupe
        maxi = groupe[i] # Stock la personne à la position groupe[i] dans maxi
        j = i  # Initialise un second ittérateur à l'indice de i
        maxi_ind = j # Stock l'indice de position de la personne dans groupe dans j
        
        while j < len(groupe) : # Initialisation d'une seconde boucle qui parcours le tableau derrière groupe[i]
            
            if len(reseau[groupe[j]]) > len(reseau[maxi]) : # Remplace la personne a la position groupe[i] par groupe[j] si groupe[j] à un tableau d'amis plus grand que celui de groupe[i]
                
                maxi = groupe[j]
                maxi_ind = j
            j += 1 # Réittération de la boucle à la position suivante si condition pas remplie
        
        groupe[i], groupe[maxi_ind] = maxi, groupe[i] # Echange la position de la personne plus populaire que groupe[i] avec la personne stocké dans maxi
        
        i += 1 # Réittération de la boucle jusqu'as avoir traversé totalement groupe


#################################################################################   QUESTION 9 ########################################################################################


def comu_dans_reseau(reseau) :
    """
    Créé une communauté avec les membres d'un réseau les plus populaire, par ordre décroissant.

    Paramètres :
        reseau:
            Dictionnaire qui représente un réseau, dont les clés sont des personnes, et dont les valeurs représentent leurs amis.
    
    Retourne un tableau contenant les noms des personnes les plus populaires, formant ainsi une communauté.
    """
    membres = liste_personnes(reseau) # Stock la liste des membres de reseau
    tri_popu(membres, reseau) # Trie la liste des membres de reseau par ordre de popularité
    communaute = comu(membres, reseau) # Créé une communauté avec les personnes qui sont amies avec tous les membres du réseau
    return communaute # Renvoie la comunauté créé



#################################################################################   QUESTION 10 ########################################################################################
def comu_dans_amis(communaute, reseau) :
    """
    A partir d'une communauté réduite à une personne, en créé une nouvelle en ajoutant les personnes amies avec tous les membre de la communauté.

    Paramètres :
        communaute :
            tableau de nom d'une personne dans une communauté réduite à une personne.
        reseau :
            Dictionnaire représentant un réseau social où les clés sont des personnes, et les valeurs représentent leurs amis.
    
    Retourne un tableau contenant les personnes amies avec toutes les personnes du groupe passé en paramètres.
    """
    if len(communaute) <= 0 : # Renvoie communaute si il est vide
        return communaute
    amis = reseau[communaute[0]] # Stock les amis de la première personne de communaute dans la variable amis
    tri_popu(amis, reseau) # Trie les personnes dans amis en fonction de leur popularité par ordre décroissant
    for k in amis : # Créé une boucle qui s'arrête quand amis à été parcouru totalement
        if sont_amis_de(k, communaute, reseau) : # Si la personne à la position k dans amis est amis avec toutes les personnes dans communaute, l'ajoute à communaute
            communaute.append(k)
    return communaute # Renvoie communaute quand la boucle s'arrête


#################################################################################   QUESTION 12 ########################################################################################
def comu_max(reseau):
    """
    Retrouve la communauté contenant le plus de personne faisant partie du réseau.

    Paramètres :
        reseau :
            Dictionnaire modélisant un réseau social dont les clés sont des personnes, et dont les valeurs représentent leurs amis.
    
    Retourne un tableau contenant les noms des personnes faisant partie de la communauté du réseau avec le plus de membres.
    """
    if len(reseau) <= 0 : # Renvoie un tableau vide si reseau est vide
        return []
    membres = liste_personnes(reseau) # Stock la liste des membres de reseau
    maxi = comu_dans_amis([membres[0]], reseau) # Stock la communauté construite à partir de la communauté réduite à une personne (ici le premier membre de la liste membres)
    for prenom in membres : # Créé une boucle qui s'arrête quand membres à été totalement parcouru
        passage = comu_dans_amis([prenom], reseau) # Stock la communauté construite à partir de la communauté réduite à la personne situé à l'indice prenom 
        if len(passage) > len(maxi) : # Stock passage dans maxi si la communauté dans passage est plus grande que celle présente actuellement dans maxi
            maxi = passage
    return maxi # Renvoie la communauté avec la plus grande taille trouvée après l'arrêt de la boucle