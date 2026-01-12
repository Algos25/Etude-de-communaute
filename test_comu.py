#!/usr/bin/env python3

from comu import *





reseau1={
"Alice" : ["Bob","Dan"],
"Bob" : ["Alice","Carl","Dan"],
"Carl" : ["Bob"],
"Dan" : ["Alice","Bob"]
}

reseau2={
"Alice" : ["Bob","Dan"],
"Bob" : ["Alice","Dan"],
"Dan" : ["Alice","Bob"]
}

reseau4={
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


def test_cree_reseau():
    amis = ["Alice", "Bob", "Alice", "Charlie", "Bob", "Denis"]
    assert cree_reseau(amis) == {'Alice': ['Bob', 'Charlie'], 'Bob': ['Alice', 'Denis'], 'Charlie': ['Alice'], 'Denis': ['Bob']}
    assert cree_reseau([]) == {}
    assert cree_reseau(['Alice', 'Bob', 'Carl', 'Dan']) == {'Alice' : ['Bob'], 'Bob' : ['Alice'], 'Carl' : ['Dan'], 'Dan' : ['Carl']}
    print("Test de la fonction cree_reseau : Ok !")

test_cree_reseau()


def test_liste_personnes():
    assert liste_personnes(reseau1) == ["Alice", "Bob", "Carl", "Dan"]
    assert liste_personnes(reseau2) == ["Alice", "Bob", "Dan"]
    assert liste_personnes(reseau4) == ["Yasmine","Muriel","Joel","Thomas","Daria","Carole","Nassim","Ali","Andrea","Valentin","Leo","Thierry","Axel"]
    assert liste_personnes({})==[]
    print("Test de la fonction liste_personnes : Ok !")

test_liste_personnes()


def test_sont_amis():
    assert not sont_amis("Dan", "", reseau1)
    assert not sont_amis("","",reseau1)
    assert not sont_amis("","Alice",reseau1)
    assert not sont_amis("Carl","Alice",reseau1)
    assert not sont_amis("Dan", "Bidule", reseau1)

    assert sont_amis("Alice", "Bob", reseau1)
    assert sont_amis("Yasmine","Joel",reseau4)
    assert sont_amis("Joel","Yasmine",reseau4)

    print("Test de la fonction sont_amis : Ok !")

test_sont_amis()


def test_sont_amis_de():
    assert sont_amis_de("Bob",[],reseau1)
    assert not sont_amis_de("Alice",["Bob","Carl"],reseau1)
    assert not sont_amis_de("Dan", ["Bob", "Dan"], reseau1)
    assert sont_amis_de("Alice",["Dan","Bob"],reseau1)
    assert sont_amis_de('Joel', ['Yasmine', 'Muriel', 'Nassim', 'Ali', 'Andrea'], reseau4)

    print("Test de la fonction sont_amis_de : Ok !")

test_sont_amis_de()

def test_est_comu():
    assert est_comu([],reseau1)
    assert est_comu(["Bob"],reseau1)
    assert est_comu(["Alice", "Dan"], reseau1)
    assert est_comu(["Alice","Bob","Dan"],reseau1)
    assert not est_comu(["Alice","Bob","Carl"],reseau1)
    assert not est_comu(["Dan", "Pas_dans_reseau"], reseau1)
    
    print("Test de la fonction est_comu : Ok ! ")

test_est_comu()

def test_comu() :

    assert comu([],reseau1) == []
    assert comu(["Bob"],reseau1) == ["Bob"]
    assert comu(["Alice","Bob","Carl","Dan"],reseau1) == ["Alice", "Bob", "Dan"]
    assert comu(["Carl", "Alice", "Bob", "Dan"], reseau1) == ["Carl", "Bob"]
    assert comu(["Carl", "Alice", "Dan"], reseau1) == ["Carl"]
    print("Test de la fonction comu : Ok !")

test_comu()

def test_tri_popu() :
    groupe1 = ["Alice", "Bob", "Carl"]
    tri_popu(groupe1, reseau1) 
    assert groupe1 == ["Bob", "Alice", "Carl"]

    groupe2 = ["Bob", "Dan"]
    tri_popu(groupe2, reseau1) 
    assert groupe2 == ["Bob", "Dan"]

    groupe3 = ["Dan", "Bob"]
    tri_popu(groupe3, reseau1) 
    assert groupe3 == ["Bob", "Dan"]

    groupe4 = []
    tri_popu(groupe4,reseau1)
    assert groupe4 == []

    print("Test de la fonction tri_popu : Ok ! ")

test_tri_popu()

def test_comu_dans_reseau():
    assert comu_dans_reseau(reseau1) == ["Bob", "Alice", "Dan"]
    assert comu_dans_reseau({}) == []
    assert comu_dans_reseau(reseau4) == ["Joel","Andrea","Nassim","Ali"]
    print("Test de la fonction comu_dans_reseau : Ok !")

test_comu_dans_reseau()

def test_comu_dans_amis() : 
    assert comu_dans_amis([],reseau1) == []
    assert comu_dans_amis(["Alice"], reseau1) == ["Alice", "Bob", "Dan"]
    assert comu_dans_amis(["Carl"], reseau1) == ["Carl", "Bob"]
    assert comu_dans_amis(["Alice"], reseau1) == ["Alice", "Bob", "Dan"]
    assert comu_dans_amis(["Bob"], reseau1) == ["Bob","Alice","Dan"]
    assert comu_dans_amis(["Yasmine"],reseau4) == ["Yasmine","Joel","Muriel"]
    print("Test de la fonction comu_dans_amis : Ok !")

test_comu_dans_amis()

def test_comu_max():
    assert comu_max({}) == []
    assert comu_max(reseau1) == ["Alice","Bob", "Dan"]
    assert comu_max(reseau4) == ["Joel","Andrea","Nassim","Ali"]
    print("Test de la fonction comu_max : Ok ! ")

test_comu_max()