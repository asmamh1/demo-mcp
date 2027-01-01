import sqlite3


def ventes_par_region(region):
    conn = sqlite3.connect("ventes.db")
    requete = "SELECT montant FROM ventes WHERE region = '" + region + "'"
    return conn.execute(requete).fetchall()


def panier_moyen(montants):
    return sum(montants) / len(montants)
