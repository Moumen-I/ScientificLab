"""ScientificLab: bilingual classical mechanics simulator."""
import math
import time
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np
import theme
from langues import obtenir_langue
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def verifier(*values):
    if not all(math.isfinite(v) and abs(v) <= 1e12 for v in values):
        raise ValueError('Non-finite or excessive value')


def rectiligne(x0,v0,a,t):
    verifier(x0,v0,a,t)
    if t<0: raise ValueError('Negative duration')
    x=x0+v0*t+0.5*a*t*t
    v=v0+a*t
    turn=-v0/a if a else None
    if turn is not None and 0<turn<t:
        xt=x0+v0*turn+0.5*a*turn**2
        distance=abs(xt-x0)+abs(x-xt)
    else:
        turn=None; distance=abs(x-x0)
    return x,v,x-x0,distance,turn


def projectile(v,angle,g,h):
    verifier(v,angle,g,h)
    if v<0 or not 0<=angle<=90 or g<=0 or h<0: raise ValueError('Invalid projectile parameters')
    vx=0.0 if angle==90 else v*math.cos(math.radians(angle))
    vy=0.0 if angle==0 else v*math.sin(math.radians(angle))
    impact=math.sqrt(vy*vy+2*g*h)
    T=(vy+impact)/g
    H=h+vy*vy/(2*g)
    R=vx*T
    if not all(math.isfinite(z) for z in (T,H,R,impact)): raise ValueError('Overflow')
    return vx,vy,T,H,R,math.hypot(vx,impact)


def ouvrir_mecanique(parent):
    en=obtenir_langue()=='EN'
    def tr(fr,eng): return eng if en else fr
    F,C,W,S=theme.FOND,theme.CARTE,theme.TEXTE,theme.SECONDAIRE
    O=theme.COULEURS['mecanique']; B='#60A5FA'; G='#4ADE80'; R='#FB7185'
    def fmt(x):
        s=f'{x:.8g}'; return s if en else s.replace('.',',')
    def read(e): return float(e.get().strip().replace(',','.'))
    def put(e,v): e.delete(0,'end'); e.insert(0,str(v))
    win=tk.Toplevel(parent); win.title(tr('ScientificLab - Mécanique','ScientificLab - Mechanics'))
    win.geometry('1080x720'); win.minsize(850,600); win.configure(bg=F)
    theme.configurer_style(win)
    theme.entete(win,tr('MÉCANIQUE','MECHANICS'),tr('Simulation des mouvements et trajectoires','Motion and trajectory simulation'),O).pack(fill='x',padx=24,pady=(12,8))
    theme.bouton(win,tr('Retour au menu principal','Back to main menu'),lambda:close(),O,principal=False).pack(side='bottom',pady=8)
    tabs=tk.Frame(win,bg=F); tabs.pack(fill='x',padx=20)
    body=tk.Frame(win,bg=F); body.pack(fill='both',expand=True,padx=20,pady=8)
    pages=[tk.Frame(body,bg=F) for _ in range(3)]; buttons=[]; canvases=[]; panels=[]
    # Keep pages mapped to avoid Aqua unmap/remap redraw glitches.
    for page in pages:
        page.place(relx=0,rely=0,relwidth=1,relheight=1)
    active=None; refresh_jobs=[]; closing=False
    def cancel_refresh():
        for job_id in refresh_jobs:
            win.after_cancel(job_id)
        refresh_jobs.clear()
    def refresh(i):
        if closing or active!=i: return
        pages[i].lift()
        sc,item,p=panels[i]
        win.update_idletasks()
        sc.itemconfigure(item,width=max(1,sc.winfo_width()))
        sc.configure(scrollregion=sc.bbox('all'))
        p.update_idletasks()
        canvases[i].draw()
        win.update_idletasks()
    def choose(i):
        nonlocal active
        if closing: return
        if i!=2: pause()
        cancel_refresh(); active=i
        for j,b in enumerate(buttons):
            b.config(bg=C if i==j else F,fg=O if i==j else W)
        pages[i].lift()
        refresh_jobs.append(win.after_idle(lambda:refresh(i)))
        refresh_jobs.append(win.after(80,lambda:refresh(i)))
    for i,n in enumerate([tr('Mouvement uniforme','Uniform motion'),tr('Mouvement uniformément varié','Constant acceleration'),tr('Projectile','Projectile')]):
        b=tk.Label(tabs,text=n,bg=F,fg=W,font=('Helvetica',11,'bold'),padx=12,pady=8,takefocus=True,cursor='hand2'); b.pack(side='left',padx=2)
        for event in ('<Button-1>','<Return>','<space>'): b.bind(event,lambda e,i=i:choose(i))
        buttons.append(b)
    def zone(page,n):
        left=tk.Frame(page,bg=C,width=300); left.pack(side='left',fill='y',padx=(0,10)); left.pack_propagate(False)
        sc=tk.Canvas(left,bg=C,highlightthickness=0,width=280); sb=ttk.Scrollbar(left,orient='vertical',command=sc.yview); sb.pack(side='right',fill='y'); sc.pack(side='left',fill='both',expand=True); sc.configure(yscrollcommand=sb.set)
        p=tk.Frame(sc,bg=C); item=sc.create_window(0,0,anchor='nw',window=p); panels.append((sc,item,p))
        p.bind('<Configure>',lambda e:sc.configure(scrollregion=sc.bbox('all'))); sc.bind('<Configure>',lambda e:sc.itemconfigure(item,width=e.width))
        def wheel(e): sc.yview_scroll(-1 if e.delta>0 else 1,'units'); return 'break'
        def bind(w):
            w.bind('<MouseWheel>',wheel,add='+')
            for ch in w.winfo_children(): bind(ch)
        right=tk.Frame(page,bg=F); right.pack(side='right',fill='both',expand=True)
        fig=Figure(figsize=(7,5),dpi=90,facecolor=F); axes=fig.subplots(n,1,squeeze=False).ravel()
        cv=FigureCanvasTkAgg(fig,master=right); cv.get_tk_widget().configure(bg=F,highlightthickness=0); cv.get_tk_widget().pack(fill='both',expand=True); canvases.append(cv)
        return p,fig,axes,cv,lambda:bind(p)
    def field(p,label,value):
        tk.Label(p,text=label,bg=C,fg=W,anchor='w',wraplength=265).pack(fill='x',padx=12,pady=(6,1))
        e=theme.champ(p,str(value),20); e.pack(fill='x',padx=12,pady=2); return e
    def button(p,fr,eng,fn,primary=False):
        b=theme.bouton(p,tr(fr,eng),fn,O,principal=primary); b.pack(fill='x',padx=12,pady=3); return b
    def result(p):
        r=tk.Label(p,text='',bg=C,fg=G,justify='left',anchor='nw',wraplength=255,font=('Helvetica',11)); r.pack(fill='x',padx=12,pady=10); return r
    def error(msg=None): messagebox.showerror(tr('Erreur','Error'),msg or tr('Valeurs physiques invalides ou hors plage numérique.','Invalid physical values or numerical range.'),parent=win)
    def style(ax):
        ax.clear(); theme.style_graphique(ax)
        for a in (ax.xaxis,ax.yaxis): a.get_offset_text().set_color(W)
    def draw(fig,cv): fig.tight_layout(); cv.draw()
    def export(fig,name):
        pause()
        f=filedialog.asksaveasfilename(parent=win,initialfile=name,defaultextension='.png',filetypes=[('PNG','*.png'),('PDF','*.pdf')])
        if f:
            try: fig.savefig(f,dpi=300,facecolor=F); messagebox.showinfo(tr('Exportation','Export'),tr('Graphique enregistré.','Graph saved.'),parent=win)
            except (OSError,ValueError): error(tr('Exportation impossible.','Export failed.'))
    def setup_linear(i):
        varied=i==1; p,fig,axes,cv,bind=zone(pages[i],3 if varied else 2)
        defaults=[0,10,2,10] if varied else [0,5,10]
        names=[tr('Position initiale (m)','Initial position (m)'),tr('Vitesse initiale (m/s)','Initial velocity (m/s)')]
        if varied: names.append(tr('Accélération (m/s²)','Acceleration (m/s²)'))
        names.append(tr('Durée (s)','Duration (s)'))
        es=[field(p,n,v) for n,v in zip(names,defaults)]
        def calc():
            try:
                vals=list(map(read,es)); x0,v0=vals[:2]; a=vals[2] if varied else 0; t=vals[-1]
                x,v,d,L,turn=rectiligne(x0,v0,a,t)
                ts=np.linspace(0,t,500); xx=x0+v0*ts+.5*a*ts**2; vv=v0+a*ts
                series=[(xx,tr('Position (m)','Position (m)'),B),(vv,tr('Vitesse (m/s)','Velocity (m/s)'),G)]
                if varied: series.append((np.full_like(ts,a),tr('Accélération (m/s²)','Acceleration (m/s²)'),R))
                for ax,(ys,label,color) in zip(axes,series):
                    style(ax); ax.plot(ts,ys,color=color,lw=2); ax.set_ylabel(label); ax.set_xlabel(tr('Temps (s)','Time (s)'))
                    if turn is not None: ax.axvline(turn,color=O,ls='--',lw=1)
                lines=[tr('Position finale','Final position')+' : '+fmt(x)+' m',tr('Vitesse finale','Final velocity')+' : '+fmt(v)+' m/s',tr('Accélération','Acceleration')+' : '+fmt(a)+' m/s²',tr('Déplacement','Displacement')+' : '+fmt(d)+' m',tr('Distance totale','Total distance')+' : '+fmt(L)+' m']
                if turn is not None: lines.append(tr('Changement de sens à t = ','Direction reversal at t = ')+fmt(turn)+' s')
                lines.append(tr('Formules utilisées','Formulas used')+' :\nx(t) = x₀ + v₀t + ½at²\nv(t) = v₀ + at\nΔx = x − x₀')
                out.config(text='\n\n'.join(lines)); draw(fig,cv)
            except (ValueError,OverflowError,ZeroDivisionError): error()
        def reset():
            for e,v in zip(es,defaults): put(e,v)
            calc()
        button(p,'Calculer','Calculate',calc,True); button(p,'Réinitialiser','Reset',reset); button(p,'Exporter le graphique','Export graph',lambda:export(fig,'mruv' if varied else 'mru')); out=result(p); bind(); calc()
    setup_linear(0); setup_linear(1)
    p,fig,axs,cv,bind=zone(pages[2],1); ax=axs[0]
    defaults=[20,45,9.81,0]; es=[field(p,n,v) for n,v in zip([tr('Vitesse initiale (m/s)','Initial speed (m/s)'),tr('Angle (°)','Angle (°)'),tr('Pesanteur (m/s²)','Gravity (m/s²)'),tr('Hauteur initiale (m)','Initial height (m)')],defaults)]
    running=False; job=None; data=None; signature=None; instant=0.; last=0.; dot=None; arrows=[]
    speed=tk.StringVar(value='1×'); vectors=tk.BooleanVar(value=True)
    def pause():
        nonlocal running,job
        running=False
        if job is not None: win.after_cancel(job); job=None
        if data is not None: anim.config(text=tr('Reprendre le projectile','Resume projectile') if 0<instant<data[2] else tr('Animer le projectile','Animate projectile'))
    def update(immediate=False):
        nonlocal arrows
        vx,vy,T,H,range_,vf,h,g=data
        x=vx*instant; y=max(0,h+vy*instant-.5*g*instant**2); vy_t=vy-g*instant
        dot.set_data([x],[y])
        for a in arrows: a.remove()
        arrows=[]
        if vectors.get():
            xl=ax.get_xlim(); yl=ax.get_ylim(); scale=.13/max(abs(vx)/(xl[1]-xl[0]),abs(vy_t)/(yl[1]-yl[0]),1e-30)
            if vx or vy_t: arrows.append(ax.annotate('',xy=(x+vx*scale,y+vy_t*scale),xytext=(x,y),arrowprops={'arrowstyle':'->','color':G,'lw':2}))
            arrows.append(ax.annotate('',xy=(x,y-.13*(yl[1]-yl[0])),xytext=(x,y),arrowprops={'arrowstyle':'->','color':R,'lw':2}))
        live.config(text=f't = {fmt(instant)} s\nx = {fmt(x)} m ; y = {fmt(y)} m\n'+tr('Vitesse','Speed')+f' = {fmt(math.hypot(vx,vy_t))} m/s')
        if immediate: cv.draw()
        else: cv.draw_idle()
    def calc():
        nonlocal data,signature,instant,dot,arrows
        pause()
        try:
            v,angle,g,h=map(read,es); vx,vy,T,H,range_,vf=projectile(v,angle,g,h)
            data=(vx,vy,T,H,range_,vf,h,g); signature=tuple(e.get() for e in es); instant=0
            ts=np.linspace(0,T,500); xs=vx*ts; ys=np.maximum(0,h+vy*ts-.5*g*ts**2)
            style(ax); arrows=[]; ax.plot(xs,ys,'--',color=O,lw=2,label=tr('Trajectoire','Trajectory')); ax.scatter([vx*vy/g],[H],color=R,label=tr('Hauteur maximale','Maximum height')); ax.scatter([range_],[0],color=G,label=tr('Arrivée','Landing')); dot,=ax.plot([0],[h],'o',color=W,ms=7)
            ax.set_xlim(-max(range_*.07, H*.08,1e-6),max(range_*1.12,H*.08,1e-6)); ax.set_ylim(-max(H*.22,1e-6),max(H*1.25,1e-6)); ax.set_xlabel(tr('Distance horizontale (m)','Horizontal distance (m)')); ax.set_ylabel(tr('Hauteur (m)','Height (m)')); ax.set_title(tr('Trajectoire du projectile','Projectile trajectory')); ax.legend(facecolor=C,labelcolor=W,fontsize=9)
            out.config(text='\n\n'.join([tr('Vitesse horizontale initiale','Initial horizontal velocity')+' : '+fmt(vx)+' m/s',tr('Vitesse verticale initiale','Initial vertical velocity')+' : '+fmt(vy)+' m/s',tr('Durée du vol','Flight time')+' : '+fmt(T)+' s',tr('Hauteur maximale','Maximum height')+' : '+fmt(H)+' m',tr('Portée','Range')+' : '+fmt(range_)+' m',tr('Vitesse finale','Final speed')+' : '+fmt(vf)+' m/s',tr('Formules (sans frottements)','Formulas (no drag)')+' :\nx = v₀ cos(α)t\ny = h + v₀ sin(α)t − ½gt²\nvᵧ = v₀ sin(α) − gt',tr('Vecteurs : vert = vitesse ; rouge = accélération. Longueurs indicatives, non à l’échelle.','Vectors: green = velocity; red = acceleration. Illustrative lengths, not to scale.')]))
            anim.config(text=tr('Animer le projectile','Animate projectile')); draw(fig,cv); update(); return True
        except (ValueError,OverflowError,ZeroDivisionError): error(); return False
    def tick():
        nonlocal job,instant,last
        job=None
        if not running: return
        now=time.monotonic(); elapsed=now-last; last=now
        instant=min(data[2],instant+elapsed*float(speed.get().rstrip('×'))*data[2]/4); update(immediate=True)
        if instant>=data[2]: pause()
        else: job=win.after(30,tick)
    def toggle():
        nonlocal running,instant,last,job
        if running: pause(); return
        if data is None or signature!=tuple(e.get() for e in es):
            if not calc(): return
        if data[2]==0: return
        if instant>=data[2]: instant=0; update()
        running=True; last=time.monotonic(); anim.config(text='Pause'); job=win.after(30,tick)
    def reset():
        pause()
        for e,v in zip(es,defaults): put(e,v)
        speed.set('1×'); vectors.set(True); calc()
    button(p,'Calculer','Calculate',calc,True); anim=button(p,'Animer le projectile','Animate projectile',toggle)
    tk.Label(p,text=tr('Vitesse de lecture (1× = 4 s par vol)','Playback speed (1× = 4 s per flight)'),bg=C,fg=W,wraplength=255).pack(fill='x',padx=12,pady=3)
    ttk.Combobox(p,textvariable=speed,values=['0.25×','0.5×','1×','2×','4×'],state='readonly').pack(fill='x',padx=12,pady=3)
    tk.Checkbutton(p,text=tr('Afficher les vecteurs','Show vectors'),variable=vectors,command=lambda:update() if data is not None else None,bg=C,fg=W,selectcolor=C,activebackground=C,activeforeground=W).pack(anchor='w',padx=12)
    button(p,'Réinitialiser','Reset',reset); button(p,'Exporter le graphique','Export graph',lambda:export(fig,'projectile')); live=result(p); out=result(p); bind(); calc()
    def close():
        nonlocal closing
        closing=True; cancel_refresh(); pause(); win.destroy()
    win.protocol('WM_DELETE_WINDOW',close); choose(0)
    return win
