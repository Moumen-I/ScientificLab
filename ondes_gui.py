"""ScientificLab — waves, bilingual educational simulations."""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import math
import numpy as np
import theme
from langues import obtenir_langue
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.colors import LinearSegmentedColormap

C = 299792458


def mecanique_valeurs(f, v, A, d, t):
    if not all(math.isfinite(x) for x in (f,v,A,d,t)) or min(f,v,A)<=0 or min(d,t)<0:
        raise ValueError
    T, lam, tau, omega = 1/f, v/f, d/v, 2*math.pi*f
    k = 2*math.pi/lam
    if not all(math.isfinite(x) and x>0 for x in (T,lam,omega,k,4*lam,1.65*A)) or not math.isfinite(tau):
        raise ValueError
    return T,lam,tau,omega,k


def lumiere_valeurs(lam,n):
    if not math.isfinite(lam) or not math.isfinite(n) or lam<=0 or not 1<=n<=100:
        raise ValueError
    f=C/(lam*1e-9)
    T=1/f
    v=C/n
    l=lam/n
    if not all(math.isfinite(x) and x>0 for x in (f,T,v,l,4*lam)):
        raise ValueError
    return f,T,v,l


def refraction_valeurs(n1,n2,i):
    if not all(math.isfinite(x) for x in (n1,n2,i)) or not (1<=n1<=100 and 1<=n2<=100 and 0<=i<90):
        raise ValueError
    s=n1/n2*math.sin(math.radians(i))
    critique=math.degrees(math.asin(n2/n1)) if n1>n2 else None
    return (None if s>1+1e-12 else math.degrees(math.asin(min(1,s)))),critique


def ouvrir_ondes(parent):
    anglais=obtenir_langue()== 'EN'
    def tr(fr,en): return en if anglais else fr
    FOND,CARTE,TEXTE,SECONDAIRE=theme.FOND,theme.CARTE,theme.TEXTE,theme.SECONDAIRE
    ACCENT=theme.COULEURS['ondes']
    GREEN='#4ADE80'
    BLUE='#60A5FA'
    GOLD='#FACC15'
    def fmt(x):
        if x and (abs(x)<0.001 or abs(x)>=1e6):
            m,e=f'{x:.7e}'.split('e')
            m=m.rstrip('0').rstrip('.')
            return (m if anglais else m.replace('.',','))+' × 10'+str(int(e)).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
        s=f'{x:.8g}'
        return s if anglais else s.replace('.',',')
    def lire(e): return float(e.get().strip().replace(',','.'))
    def mettre(e,x):
        e.delete(0,tk.END); e.insert(0,str(x))
    fenetre=tk.Toplevel(parent)
    fenetre.title(tr('ScientificLab - Ondes','ScientificLab - Waves'))
    fenetre.geometry('1050x700'); fenetre.minsize(850,600); fenetre.configure(bg=FOND)
    theme.configurer_style(fenetre)
    theme.entete(fenetre,tr('MODULE DES ONDES','WAVES MODULE'),tr('Ondes mécaniques, lumière et réfraction','Mechanical waves, light and refraction'),ACCENT).pack(fill='x',padx=24,pady=(12,8))
    theme.bouton(fenetre,tr('Retour au menu principal','Back to main menu'),lambda: fermer(),ACCENT,principal=False).pack(side='bottom',pady=8)
    barre=tk.Frame(fenetre,bg=FOND); barre.pack(fill='x',padx=20)
    contenu=tk.Frame(fenetre,bg=FOND); contenu.pack(fill='both',expand=True,padx=20,pady=8)
    pages=[tk.Frame(contenu,bg=FOND) for _ in range(3)]
    # Keep all pages mapped; avoid unmap/remap glitches on macOS Aqua.
    for page in pages:
        page.place(relx=0, rely=0, relwidth=1, relheight=1)
    onglets=[]
    page_active=None
    refresh_jobs=[]
    fermeture=False

    def annuler_rafraichissements():
        for ident in refresh_jobs:
            fenetre.after_cancel(ident)
        refresh_jobs.clear()

    def rafraichir(i):
        if fermeture or page_active != i:
            return
        # Repaint the selected page after Tk has settled its geometry.
        pages[i].lift()
        fenetre.update_idletasks()
        canvas=(cv1,cv2,cv3)[i]
        canvas.draw()
        canvas.get_tk_widget().update_idletasks()

    def choisir(i):
        nonlocal page_active
        if fermeture:
            return
        if i!=0: pause()
        annuler_rafraichissements()
        page_active=i
        for j,b in enumerate(onglets):
            b.config(fg=ACCENT if i==j else TEXTE,bg=CARTE if i==j else FOND)
        pages[i].lift()
        refresh_jobs.append(fenetre.after_idle(lambda: rafraichir(i)))
        refresh_jobs.append(fenetre.after(80,lambda: rafraichir(i)))

    for i,nom in enumerate([tr('Ondes mécaniques','Mechanical waves'),tr('Ondes lumineuses','Light waves'),tr('Réfraction','Refraction')]):
        b=tk.Label(barre,text=nom,bg=FOND,fg=TEXTE,padx=12,pady=8,cursor='hand2',font=('Helvetica',11,'bold'),takefocus=True)
        b.pack(side='left',padx=2); b.bind('<Button-1>',lambda e,i=i:choisir(i)); b.bind('<Return>',lambda e,i=i:choisir(i)); b.bind('<space>',lambda e,i=i:choisir(i)); onglets.append(b)
    def zone(page, spectrum=False):
        outer=tk.Frame(page,bg=CARTE,width=300); outer.pack(side='left',fill='y',padx=(0,10)); outer.pack_propagate(False)
        sc=tk.Canvas(outer,bg=CARTE,highlightthickness=0,width=280)
        sb=ttk.Scrollbar(outer,orient='vertical',command=sc.yview); sb.pack(side='right',fill='y'); sc.pack(side='left',fill='both',expand=True); sc.configure(yscrollcommand=sb.set)
        panel=tk.Frame(sc,bg=CARTE); wid=sc.create_window((0,0),window=panel,anchor='nw')
        panel.bind('<Configure>',lambda e:sc.configure(scrollregion=sc.bbox('all')))
        sc.bind('<Configure>',lambda e:sc.itemconfigure(wid,width=e.width))
        def wheel(e):
            sc.yview_scroll(-1 if e.delta>0 else 1,'units'); return 'break'
        def bindwheel(w):
            w.bind('<MouseWheel>',wheel,add='+'); w.bind('<Button-4>',lambda e:sc.yview_scroll(-1,'units'),add='+'); w.bind('<Button-5>',lambda e:sc.yview_scroll(1,'units'),add='+')
            for child in w.winfo_children(): bindwheel(child)
        right=tk.Frame(page,bg=FOND); right.pack(side='right',fill='both',expand=True)
        fig=Figure(figsize=(7,5),dpi=90,facecolor=FOND)
        if spectrum:
            ax,sp=fig.subplots(2,1,gridspec_kw={'height_ratios':[4,1]})
        else: ax=fig.add_subplot(111); sp=None
        cv=FigureCanvasTkAgg(fig,master=right); cv.get_tk_widget().configure(bg=FOND,highlightthickness=0); cv.get_tk_widget().pack(fill='both',expand=True)
        return panel,fig,ax,cv,sp,lambda:bindwheel(panel)
    def champ(p,nom,val):
        tk.Label(p,text=nom,bg=CARTE,fg=TEXTE,anchor='w',wraplength=260,font=('Helvetica',11)).pack(fill='x',padx=12,pady=(5,1))
        e=theme.champ(p,largeur=20); e.insert(0,str(val)); e.pack(fill='x',padx=12,pady=2); return e
    def bouton(p,nom,fn,principal=False):
        b=theme.bouton(p,nom,fn,ACCENT,principal=principal); b.pack(fill='x',padx=12,pady=3); return b
    def resultat(p):
        w=tk.Label(p,text='',bg=CARTE,fg=GREEN,justify='left',anchor='nw',wraplength=255,font=('Helvetica',11)); w.pack(fill='x',padx=12,pady=10); return w
    def erreur(msg=None): messagebox.showerror(tr('Erreur','Error'),msg or tr('Veuillez saisir des valeurs physiques valides.','Enter valid physical values.'),parent=fenetre)
    def style(ax):
        ax.clear(); theme.style_graphique(ax)
        for a in (ax.xaxis,ax.yaxis): a.get_offset_text().set_color(TEXTE)
        ax.ticklabel_format(style='sci',scilimits=(-3,5),useMathText=True)
    def dessiner(fig,cv): fig.tight_layout(); cv.draw()
    def exporter(fig,nom):
        pause()
        fichier=filedialog.asksaveasfilename(parent=fenetre,defaultextension='.png',initialfile=nom,filetypes=[('PNG','*.png'),('PDF','*.pdf')])
        if fichier:
            try:
                fig.savefig(fichier,dpi=300,facecolor=fig.get_facecolor()); messagebox.showinfo(tr('Exportation','Export'),tr('Graphique enregistré.','Graph saved.'),parent=fenetre)
            except (OSError,ValueError): erreur(tr('Exportation impossible.','Export failed.'))
    def leg(ax): ax.legend(facecolor=CARTE,labelcolor=TEXTE,fontsize=9,loc='upper right')
    p,fig1,ax1,cv1,_,wheel1=zone(pages[0])
    defaults=['2','4','2','10','0']
    entries=[champ(p,nom,val) for nom,val in zip([tr('Fréquence (Hz)','Frequency (Hz)'),tr('Célérité (m/s)','Wave speed (m/s)'),tr('Amplitude (cm)','Amplitude (cm)'),tr('Distance (m)','Distance (m)'),tr('Instant (s)','Time (s)')],defaults)]
    et=entries[-1]
    active=False; job=None; instant=0.; data=None; ligne=None; signature=None
    vitesse=tk.StringVar(value='1×')
    def pause():
        nonlocal active,job
        active=False
        for e in entries: e.config(state="normal")
        if job is not None:
            fenetre.after_cancel(job); job=None
        if data is not None: b_anim.config(text=tr('Reprendre l’onde','Resume wave'))
    def titre(): ax1.set_title(tr('Propagation de l’onde — t = ','Wave propagation — t = ')+fmt(instant)+' s')
    def calculer_mecanique():
        nonlocal data,instant,ligne,signature
        pause()
        try:
            f,v,A,d,t=map(lire,entries); T,lam,tau,omega,k=mecanique_valeurs(f,v,A,d,t)
            u=np.linspace(0,4,1201); x=u*lam
            data=(u,A,T); instant=t; signature=tuple(e.get() for e in entries)
            style(ax1); ligne,=ax1.plot(x,A*np.sin(2*np.pi*(u-(t%T)/T)),color=ACCENT,lw=2,label=tr('Onde progressive','Travelling wave'))
            ax1.axhline(0,color=SECONDAIRE,lw=.8); ax1.set_ylim(-1.35*A,1.65*A); ax1.set_xlim(0,4*lam)
            ax1.annotate('',xy=(1.25*lam,1.38*A),xytext=(.25*lam,1.38*A),arrowprops=dict(arrowstyle='<->',color=GOLD))
            ax1.text(.75*lam,1.42*A,'λ = '+fmt(lam)+' m',color=GOLD,ha='center',fontsize=9)
            ax1.annotate('',xy=(.12*lam,A),xytext=(.12*lam,0),arrowprops=dict(arrowstyle='<->',color=GREEN))
            ax1.text(.15*lam,.5*A,'A',color=GREEN,fontsize=10)
            titre(); ax1.set_xlabel('Position (m)'); ax1.set_ylabel(tr('Élongation (cm)','Displacement (cm)')); leg(ax1)
            r1.config(text='\n\n'.join([tr('Période','Period')+' T = '+fmt(T)+' s',tr('Longueur d’onde','Wavelength')+' λ = '+fmt(lam)+' m',tr('Retard','Delay')+' τ = '+fmt(tau)+' s',tr('Pulsation','Angular frequency')+' ω = '+fmt(omega)+' rad/s',tr('Nombre d’onde','Wavenumber')+' k = '+fmt(k)+' rad/m',tr('Formules utilisées','Formulas used')+' :\nT = 1/f\nλ = v/f\nτ = d/v\nω = 2πf\nk = 2π/λ\ny = A sin(kx − ωt)',tr('Onde sinusoïdale établie ; animation ralentie (1× : une période en 2,4 s environ).','Established sinusoidal wave; slowed animation (1×: one period in about 2.4 s).')]))
            b_anim.config(text=tr('Animer l’onde','Animate wave')); dessiner(fig1,cv1); return True
        except (ValueError,OverflowError,ZeroDivisionError): erreur(); return False
    def tick():
        nonlocal job,instant,signature
        job=None
        if not active or data is None:return
        u,A,T=data
        step=T/60*float(vitesse.get().rstrip('×'))
        suivant=instant+step
        if not math.isfinite(suivant) or suivant<=instant:
            pause(); erreur(tr('Limite de précision temporelle atteinte.','Time precision limit reached.')); return
        instant=suivant; ligne.set_ydata(A*np.sin(2*np.pi*(u-(instant%T)/T)))
        et.config(state="normal"); mettre(et,repr(instant)); et.config(state="disabled"); signature=tuple(e.get() for e in entries)
        titre(); cv1.draw_idle(); job=fenetre.after(40,tick)
    def animer():
        nonlocal active,job
        if active: pause(); return
        if data is None or tuple(e.get() for e in entries)!=signature:
            if not calculer_mecanique():return
        active=True
        for e in entries: e.config(state='disabled')
        b_anim.config(text=tr('Mettre en pause','Pause')); job=fenetre.after(40,tick)
    def reset_mecanique():
        pause()
        for e,val in zip(entries,defaults): mettre(e,val)
        vitesse.set('1×'); calculer_mecanique()
    bouton(p,tr('Calculer','Calculate'),calculer_mecanique,True)
    b_anim=bouton(p,tr('Animer l’onde','Animate wave'),animer)
    tk.Label(p,text=tr('Vitesse de lecture','Playback speed'),bg=CARTE,fg=TEXTE).pack(anchor='w',padx=12)
    ttk.Combobox(p,textvariable=vitesse,values=['0.25×','0.5×','1×','2×','4×'],state='readonly',width=12).pack(fill='x',padx=12,pady=3)
    bouton(p,tr('Réinitialiser','Reset'),reset_mecanique)
    bouton(p,tr('Exporter le graphique','Export graph'),lambda:exporter(fig1,'ScientificLab_Onde.png'))
    r1=resultat(p); wheel1()
    p2,fig2,ax2,cv2,sp,wheel2=zone(pages[1],True)
    el=champ(p2,tr('Longueur d’onde dans le vide (nm)','Vacuum wavelength (nm)'),600)
    en=champ(p2,tr('Indice de réfraction','Refractive index'),1.5)
    spectre=LinearSegmentedColormap.from_list('visible',[(0,'#6600a0'),(.175,'#403aff'),(.29,'#00aaff'),(.40,'#00cf70'),(.49,'#a5e000'),(.53,'#ffff00'),(.60,'#ff8c00'),(.70,'#ff0000'),(1,'#790000')])
    def couleur(l):
        for lim,fr,eng in [(0.01,'Rayons gamma (classification indicative)','Gamma rays (approximate classification)'),(10,'Rayons X','X-rays'),(380,'Ultraviolet','Ultraviolet'),(450,'Violet','Violet'),(495,'Bleu','Blue'),(570,'Vert','Green'),(590,'Jaune','Yellow'),(620,'Orange','Orange'),(780.0000001,'Rouge','Red'),(1e6,'Infrarouge','Infrared'),(1e9,'Micro-ondes','Microwaves')]:
            if l<lim:return tr(fr,eng)
        return tr('Ondes radio','Radio waves')
    def calculer_lumiere():
        try:
            l,n=lire(el),lire(en); f,T,v,lam=lumiere_valeurs(l,n)
            u=np.linspace(0,4,max(4001,int(4*n*40)+1)); x=u*l
            style(ax2); ax2.plot(x,np.sin(2*np.pi*u),color=BLUE,label=tr('Dans le vide','In vacuum')); ax2.plot(x,np.sin(2*np.pi*u*n),color=GOLD,ls='--',label=tr('Dans le milieu','In medium'))
            ax2.set_ylim(-1.2,1.65); ax2.set_xlim(0,4*l)
            for yy,ll,col,txt in [(1.4,l,BLUE,'λ₀'),(1.15,lam,GOLD,'λ')]:
                ax2.annotate('',xy=(ll,yy),xytext=(0,yy),arrowprops=dict(arrowstyle='<->',color=col)); ax2.text(ll/2,yy+.025,txt,color=col,ha='center',fontsize=9)
            ax2.set_title(tr('Comparaison des ondes lumineuses','Comparison of light waves')); ax2.set_xlabel('Position (nm)'); ax2.set_ylabel(tr('Amplitude normalisée','Normalized amplitude')); leg(ax2)
            style(sp); sp.grid(False); sp.imshow(np.linspace(0,1,400)[None,:],extent=(380,780,0,1),aspect='auto',cmap=spectre); sp.set_xlim(300,850); sp.set_yticks([]); sp.set_xlabel(tr('Spectre visible approximatif (nm)','Approximate visible spectrum (nm)')); sp.set_title(couleur(l)+' — '+fmt(l)+' nm',fontsize=10)
            if 300<=l<=850: sp.axvline(l,color='white',lw=2)
            else: sp.text(.5,.5,tr('Hors de cette échelle','Outside this scale'),transform=sp.transAxes,ha='center',color=TEXTE,bbox=dict(facecolor=FOND,alpha=.8))
            r2.config(text='\n\n'.join([tr('Fréquence','Frequency')+' : '+fmt(f)+' Hz',tr('Période','Period')+' : '+fmt(T)+' s',tr('Célérité dans le milieu','Speed in medium')+' : '+fmt(v)+' m/s',tr('Longueur d’onde dans le milieu','Wavelength in medium')+' : '+fmt(lam)+' nm',tr('Domaine spectral (vide)','Spectral region (vacuum)')+' : '+couleur(l),tr('La fréquence reste constante. Les couleurs des courbes sont des repères, pas les couleurs réelles.','Frequency remains constant. Curve colors are identifiers, not actual colors.'),tr('Formules','Formulas')+' :\nf = c/λ₀\nT = 1/f\nv = c/n\nλ = λ₀/n\nc = 299 792 458 m/s']))
            dessiner(fig2,cv2); return True
        except (ValueError,OverflowError,ZeroDivisionError): erreur(tr('Longueur d’onde positive et indice entre 1 et 100 requis.','Positive wavelength and index between 1 and 100 required.')); return False
    def reset_lumiere(): mettre(el,600); mettre(en,1.5); calculer_lumiere()
    bouton(p2,tr('Calculer','Calculate'),calculer_lumiere,True)
    def slider_changed(val): mettre(el,round(float(val))); calculer_lumiere()
    tk.Label(p2,text=tr('Explorer le visible (nm)','Explore visible light (nm)'),bg=CARTE,fg=TEXTE).pack(anchor='w',padx=12)
    slider=tk.Scale(p2,from_=380,to=780,orient='horizontal',showvalue=False,bg=CARTE,fg=TEXTE,highlightthickness=0); slider.set(600); slider.pack(fill='x',padx=12); slider.config(command=slider_changed)
    bouton(p2,tr('Réinitialiser','Reset'),reset_lumiere); bouton(p2,tr('Exporter le graphique','Export graph'),lambda:exporter(fig2,'ScientificLab_Lumiere.png')); r2=resultat(p2); wheel2()
    p3,fig3,ax3,cv3,_,wheel3=zone(pages[2])
    e1=champ(p3,tr('Indice du milieu 1','Medium 1 index'),1); e2=champ(p3,tr('Indice du milieu 2','Medium 2 index'),1.5); ei=champ(p3,tr('Angle d’incidence (°)','Incidence angle (°)'),30)
    def calculer_refraction():
        try:
            n1,n2,i=map(lire,(e1,e2,ei)); r,crit=refraction_valeurs(n1,n2,i)
            style(ax3); ax3.set_aspect('equal'); ax3.set_xlim(-1.15,1.15); ax3.set_ylim(-1.15,1.15); ax3.set_xticks([]); ax3.set_yticks([]); ax3.grid(False)
            ax3.axhspan(0,1.15,color=BLUE,alpha=.09); ax3.axhspan(-1.15,0,color=GOLD,alpha=.09); ax3.axhline(0,color=TEXTE); ax3.axvline(0,color=SECONDAIRE,ls='--')
            a=math.radians(i)
            def ray(start,end,color): ax3.annotate('',xy=end,xytext=start,arrowprops=dict(arrowstyle='->',color=color,lw=2.5))
            ray((-math.sin(a),math.cos(a)),(0,0),ACCENT); ray((0,0),(math.sin(a),math.cos(a)),BLUE)
            if r is not None:
                b=math.radians(r); ray((0,0),(math.sin(b),-math.cos(b)),GOLD)
            ax3.text(-1.05,.97,'n₁ = '+fmt(n1),color=TEXTE); ax3.text(-1.05,-1.03,'n₂ = '+fmt(n2),color=TEXTE)
            ax3.text(-.98,.62,tr('Incident','Incident')+' : '+fmt(i)+'°',color=ACCENT); ax3.text(.98,.78,tr('Réfléchi','Reflected')+' : '+fmt(i)+'°',color=BLUE,ha='right')
            if r is not None: ax3.text(.98,-.8,tr('Réfracté','Refracted')+' : '+fmt(r)+'°',color=GOLD,ha='right')
            ax3.set_title(tr('Réfraction et réflexion','Refraction and reflection') if r is not None else tr('Réflexion totale interne','Total internal reflection'))
            r3.config(text=tr('Angle réfléchi','Reflected angle')+' : '+fmt(i)+'°\n\n'+(tr('Angle réfracté','Refracted angle')+' : '+fmt(r)+'°' if r is not None else tr('Réflexion totale : aucun rayon transmis propagatif.','Total internal reflection: no propagating transmitted ray.'))+'\n\n'+tr('Angle critique','Critical angle')+' : '+(fmt(crit)+'°' if crit is not None else tr('Non applicable','Not applicable'))+'\n\nn₁ sin(i) = n₂ sin(r)\n\n'+tr('Angles mesurés par rapport à la normale. Schéma de rayons, sans calcul des intensités ; le rayon réfléchi est indicatif.','Angles measured from the normal. Ray diagram, no intensity calculation; reflected ray is illustrative.'))
            dessiner(fig3,cv3); return True
        except (ValueError,OverflowError,ZeroDivisionError): erreur(tr('Indices entre 1 et 100 et angle entre 0° inclus et 90° exclu.','Indices from 1 to 100 and angle from 0° inclusive to 90° exclusive.')); return False
    def reset_refraction():
        for e,val in [(e1,1),(e2,1.5),(ei,30)]: mettre(e,val)
        calculer_refraction()
    bouton(p3,tr('Calculer','Calculate'),calculer_refraction,True); bouton(p3,tr('Réinitialiser','Reset'),reset_refraction); bouton(p3,tr('Exporter le graphique','Export graph'),lambda:exporter(fig3,'ScientificLab_Refraction.png')); r3=resultat(p3); wheel3()
    def fermer():
        nonlocal fermeture
        fermeture=True
        annuler_rafraichissements()
        pause()
        fenetre.destroy()
    fenetre.protocol('WM_DELETE_WINDOW',fermer)
    pages[0].lift()
    calculer_mecanique(); calculer_lumiere(); calculer_refraction()
    choisir(0)
    return fenetre
