import customtkinter as ctk
from tkinter import *
from database import creer_base_donnees  # On initialise la BD au lancement

# Initialisation de la BD
creer_base_donnees()

# Configuration du thème général
ctk.set_appearance_mode("system")  # 'light' ou 'dark' ou 'system'
ctk.set_default_color_theme("blue")  # Thème général

# Fenêtre principale
app = ctk.CTk()
app.title("🏠 Gestion Immobilière")
app.geometry("1100x600")
app.resizable(False, False)

# ---------- FONCTIONS DE NAVIGATION ----------

def afficher_page(nom_page):
    """Affiche la page sélectionnée"""
    for widget in frame_contenu.winfo_children():
        widget.destroy()

    if nom_page == "Accueil":
        ctk.CTkLabel(frame_contenu, text="🏠 Bienvenue dans la Gestion Immobilière", font=("Arial", 22, "bold")).pack(pady=50)
        ctk.CTkLabel(frame_contenu, text="Utilisez le menu à gauche pour naviguer entre les modules.", font=("Arial", 14)).pack()

    elif nom_page == "Biens":
        ctk.CTkLabel(frame_contenu, text="📦 Module Biens", font=("Arial", 20, "bold")).pack(pady=50)

    elif nom_page == "Locataires":
        ctk.CTkLabel(frame_contenu, text="👥 Module Locataires", font=("Arial", 20, "bold")).pack(pady=50)

    elif nom_page == "Propriétaires":
        ctk.CTkLabel(frame_contenu, text="👨‍💼 Module Propriétaires", font=("Arial", 20, "bold")).pack(pady=50)

    elif nom_page == "Contrats":
        ctk.CTkLabel(frame_contenu, text="📄 Module Contrats", font=("Arial", 20, "bold")).pack(pady=50)

    elif nom_page == "Paiements":
        ctk.CTkLabel(frame_contenu, text="💰 Module Paiements", font=("Arial", 20, "bold")).pack(pady=50)

# ---------- LAYOUT PRINCIPAL ----------
frame_menu = ctk.CTkFrame(app, width=200, corner_radius=0)
frame_menu.pack(side="left", fill="y")

frame_contenu = ctk.CTkFrame(app, corner_radius=10)
frame_contenu.pack(side="right", fill="both", expand=True)

# ---------- MENU LATÉRAL ----------
ctk.CTkLabel(frame_menu, text="🏠 GESTION IMMO", font=("Arial", 18, "bold")).pack(pady=25)

# Boutons du menu
boutons = [
    ("Accueil", "🏠"),
    ("Biens", "📦"),
    ("Locataires", "👥"),
    ("Propriétaires", "👨‍💼"),
    ("Contrats", "📄"),
    ("Paiements", "💰"),
]

for nom, icone in boutons:
    btn = ctk.CTkButton(
        frame_menu,
        text=f"{icone}  {nom}",
        font=("Arial", 14),
        corner_radius=8,
        height=40,
        fg_color="#1e3a8a",
        hover_color="#3b82f6",
        command=lambda n=nom: afficher_page(n)
    )
    btn.pack(pady=5, padx=10, fill="x")

# Bouton Quitter
ctk.CTkButton(
    frame_menu,
    text="❌ Quitter",
    fg_color="#b91c1c",
    hover_color="#ef4444",
    command=app.quit
).pack(side="bottom", pady=20, padx=10, fill="x")

# ---------- Page d'accueil par défaut ----------
afficher_page("Accueil")

app.mainloop()
