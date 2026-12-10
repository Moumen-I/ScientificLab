"""Shared visual components for ScientificLab (Tkinter)."""
import tkinter as tk
from tkinter import ttk
from pathlib import Path

FOND = '#0B1120'
CARTE = '#131F32'
TEXTE = '#FFFFFF'
SECONDAIRE = '#94A3B8'
BORDURE = '#475569'
ACCENT = '#38BDF8'
SUCCES = '#4ADE80'
COULEURS = {
    'mathematiques': '#60A5FA', 'radioactivite': '#C084FC',
    'ondes': '#22D3EE', 'mecanique': '#FB923C',
    'chimie': '#4ADE80', 'finance': '#FACC15',
}


def configurer_style(parent):
    style = ttk.Style(parent)
    # Named styles: do not change the global theme of the application.
    style.configure('ScientificLab.TNotebook', background=FOND, borderwidth=0)
    style.configure('ScientificLab.TNotebook.Tab', padding=(12, 8))
    return style


def champ(parent, valeur='', largeur=24):
    entree = tk.Entry(parent, width=largeur, font=('Helvetica', 12),
                      bg=FOND, fg=TEXTE, insertbackground=TEXTE,
                      selectbackground=ACCENT, selectforeground=FOND,
                      relief='flat', highlightthickness=1,
                      highlightbackground=BORDURE, highlightcolor=ACCENT)
    entree.insert(0, valeur)
    return entree


def bouton(parent, texte, action, couleur=ACCENT, principal=True):
    # Aqua uses a light native button even when bg is specified.
    aqua = parent.tk.call('tk', 'windowingsystem') == 'aqua'
    fond = couleur if principal else '#334155'
    premier = FOND if principal else TEXTE
    if aqua:
        fond = '#F1F5F9'
        premier = FOND
    return tk.Button(parent, text=texte, command=action,
                     font=('Helvetica', 11, 'bold'), bg=fond, fg=premier,
                     activebackground=TEXTE, activeforeground=FOND,
                     highlightbackground=CARTE, highlightcolor=couleur,
                     highlightthickness=2, padx=10, pady=5,
                     takefocus=True)


def entete(parent, titre, sous_titre, couleur=ACCENT):
    cadre = tk.Frame(parent, bg=FOND)
    logo_path = Path(__file__).resolve().parent / 'logo_small.png'
    try:
        image = tk.PhotoImage(master=parent, file=str(logo_path)).subsample(3, 3)
        logo = tk.Label(cadre, image=image, bg=FOND)
        logo.image = image
        logo.pack(side='left', padx=(0, 12))
    except tk.TclError:
        tk.Label(cadre, text='SL', bg=CARTE, fg=ACCENT,
                 font=('Helvetica', 20, 'bold'), padx=10, pady=8).pack(side='left', padx=(0, 12))
    textes = tk.Frame(cadre, bg=FOND)
    textes.pack(side='left', fill='x', expand=True)
    tk.Label(textes, text=titre, bg=FOND, fg=couleur,
             font=('Helvetica', 22, 'bold')).pack(anchor='w')
    tk.Label(textes, text=sous_titre, bg=FOND, fg=SECONDAIRE,
             font=('Helvetica', 11)).pack(anchor='w')
    return cadre


def style_graphique(ax):
    ax.set_facecolor(CARTE)
    ax.tick_params(colors=TEXTE)
    ax.xaxis.label.set_color(TEXTE)
    ax.yaxis.label.set_color(TEXTE)
    ax.title.set_color(TEXTE)
    for bordure in ax.spines.values():
        bordure.set_color(BORDURE)
    ax.grid(True, color=BORDURE, alpha=0.35)


def demo():
    root = tk.Tk()
    root.title('ScientificLab - Theme test')
    root.geometry('640x420')
    root.configure(bg=FOND)
    configurer_style(root)
    entete(root, 'ScientificLab', 'Test du thème / Theme test').pack(fill='x', padx=24, pady=20)
    panneau = tk.Frame(root, bg=CARTE, padx=20, pady=16)
    panneau.pack(fill='both', expand=True, padx=24, pady=(0, 24))
    tk.Label(panneau, text='Valeur / Value', bg=CARTE, fg=TEXTE).pack(anchor='w')
    entree = champ(panneau, '10')
    entree.pack(fill='x', pady=8)
    resultat = tk.Label(panneau, text='Prêt / Ready', fg=SUCCES, bg=CARTE)
    def calculer():
        try:
            resultat.config(text=f'Result = {float(entree.get().replace(",", ".")) ** 2:g}')
        except (ValueError, OverflowError):
            resultat.config(text='Valeur invalide / Invalid value')
    bouton(panneau, 'Calculer / Calculate', calculer).pack(fill='x', pady=4)
    bouton(panneau, 'Fermer / Close', root.destroy, principal=False).pack(fill='x', pady=4)
    resultat.pack(pady=12)
    root.mainloop()


if __name__ == '__main__':
    demo()
