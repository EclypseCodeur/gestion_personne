import sqlite3
from reportlab.pdfgen import canvas

connexion = sqlite3.connect("base_donnee_personnes.db")
curseur = connexion.cursor()

curseur.execute('''
CREATE TABLE IF NOT EXISTS client (
    id INTEGER PRIMARY KEY,
    nom TEXT,
    prenom TEXT,
    type_animal TEXT
)
''')

print("Bienvenue sur l'appli de gestion de client de Darwin et Compagnie")

prenom_client = input('Prenom du client : ')
nom_client = input('Nom du client : ')
type_animal_client = input("Type de l'animal : ")

c = canvas.Canvas(nom_client + "_" + prenom_client + '_client.pdf')

texte = c.beginText(50, 800)

texte.setFont("Helvetica-Bold", 20)
texte.textLine("Darwin & Compagnie")

texte.setFont("Helvetica", 18)
texte.textLine("Fiche client")

texte.setFont("Helvetica", 12)
texte.textLine("Nom : " + nom_client)
texte.textLine("Prénom : " + prenom_client)
texte.textLine("Animal : " + type_animal_client)

c.drawText(texte)
c.save()

print('Fiche client enregistrée')

curseur.execute('INSERT INTO client (nom, prenom, type_animal) VALUES (?,?,?)', (nom_client, prenom_client, type_animal_client))

connexion.commit()
connexion.close()
