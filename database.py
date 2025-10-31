import sqlite3

def creer_base_donnees():
    
    #connexion et creation de la base de données
    conn=sqlite3.connect("Immobilier.db")
    curseur=conn.cursor()
    
    #activer les clés étrangères
    curseur.execute("PRAGMA foreign_keys = ON")
    
    # ---------- TABLE PROPRIETAIRES ----------
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS proprietaires (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prenoms TEXT,
            telephone TEXT,
            email TEXT,
            adresse TEXT
        )
    """)
    
    # ---------- TABLE BIENS ----------
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS biens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            adresse TEXT NOT NULL,
            type TEXT,
            superficie REAL,
            loyer REAL,
            statut TEXT DEFAULT 'Disponible',
            id_proprietaire INTEGER,
            FOREIGN KEY (id_proprietaire) REFERENCES proprietaires(id) ON DELETE SET NULL
        )
    """)
    
    # ---------- TABLE LOCATAIRES ----------
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS locataires (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prenoms TEXT,
            telephone TEXT,
            email TEXT,
            adresse TEXT
        )
    """)

 # ---------- TABLE CONTRATS ----------
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS contrats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_bien INTEGER NOT NULL,
            id_locataire INTEGER NOT NULL,
            date_debut TEXT NOT NULL,
            date_fin TEXT,
            montant REAL NOT NULL,
            statut TEXT DEFAULT 'Actif',
            FOREIGN KEY (id_bien) REFERENCES biens(id) ON DELETE CASCADE,
            FOREIGN KEY (id_locataire) REFERENCES locataires(id) ON DELETE CASCADE
        )
    """)
    
    # ---------- TABLE PAIEMENTS ----------
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS paiements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_contrat INTEGER NOT NULL,
            date_paiement TEXT NOT NULL,
            montant REAL NOT NULL,
            mode TEXT,
            commentaire TEXT,
            FOREIGN KEY (id_contrat) REFERENCES contrats(id) ON DELETE CASCADE
        )
    """)
    
    conn.commit()
    conn.close()
    print("✅ Base de données 'Immobilier.db' créée avec succès !")


if __name__ == "__main__":
    creer_base_donnees()