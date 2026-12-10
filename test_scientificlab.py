"""Tests de régression ScientificLab. Exécuter: python3 test_scientificlab.py -v
Sans écran, les tests Tkinter sont ignorés explicitement.
"""
import importlib
import math
from pathlib import Path
import tkinter as tk
import unittest
from unittest.mock import patch
import sympy as sp
from sympy.calculus.util import continuous_domain
from moteur_math import lire_expression
from radioactivite_gui import calculer_decroissance
from ondes_gui import mecanique_valeurs, lumiere_valeurs, refraction_valeurs
from mecanique_gui import rectiligne, projectile
from langues import changer_langue, obtenir_langue, traduire

class Calculs(unittest.TestCase):
    def test_syntaxe(self):
        for p in Path(__file__).parent.glob('*.py'):
            with self.subTest(fichier=p.name):
                compile(p.read_bytes(), str(p), 'exec')

    def test_math(self):
        x = sp.Symbol('x', real=True)
        R = sp.S.Reals
        cases = [('x**2',2*x,R),('1/x',-1/x**2,R-sp.FiniteSet(0)),
                 ('ln(x)',1/x,sp.Interval.open(0,sp.oo)),
                 ('sqrt(x)',1/(2*sp.sqrt(x)),sp.Interval(0,sp.oo)),
                 ('x**3-3*x+2',3*x*x-3,R),('exp(x)',sp.exp(x),R),
                 ('sin(x)',sp.cos(x),R),('(x**2-1)/(x-1)',1,R-sp.FiniteSet(1))]
        for en in (False,True):
            for source,deriv,domain in cases:
                with self.subTest(source=source,anglais=en):
                    expr=lire_expression(source,x,en)
                    self.assertEqual(continuous_domain(expr,x,R),domain)
                    self.assertEqual(sp.simplify(sp.diff(expr,x)-deriv),0)

    def test_math_invalides(self):
        x=sp.Symbol('x',real=True)
        for en in (False,True):
            for source in ('abc(x)','x+','1/0','1/(2-2)','0**-1','x**1000000','exp(exp(exp(x)))','nan','inf','', 'x.__class__'):
                with self.subTest(source=source,anglais=en):
                    with self.assertRaises(ValueError): lire_expression(source,x,en)

    def test_nucleaire(self):
        for t,expected in [(0,1000),(5,500),(10,250)]:
            with self.subTest(t=t):
                k,_,a0,n,nd,a,f,fd=calculer_decroissance(1000,5,t)
                self.assertAlmostEqual(n,expected)
                self.assertAlmostEqual(n+nd,1000)
                self.assertAlmostEqual(a,k*n)
                self.assertAlmostEqual(f+fd,1)
        for args in [(0,5,1),(1,0,1),(1,5,-1),(math.nan,5,1)]:
            with self.assertRaises(ValueError): calculer_decroissance(*args)

    def test_ondes(self):
        T,L,tau,w,k=mecanique_valeurs(2,4,1,8,3)
        for a,b in zip((T,L,tau,w,k),(.5,2,2,4*math.pi,math.pi)): self.assertAlmostEqual(a,b)
        f,T,v,L=lumiere_valeurs(600,1.5)
        self.assertTrue(math.isclose(f*600e-9,299792458,rel_tol=1e-12))
        self.assertAlmostEqual(T*f,1)
        self.assertAlmostEqual(v/299792458,1/1.5)
        self.assertAlmostEqual(L,400)
        r,c=refraction_valeurs(1.5,1,50)
        self.assertIsNone(r); self.assertAlmostEqual(c,41.8103149)
        r,c=refraction_valeurs(1,1.5,30)
        self.assertAlmostEqual(r,math.degrees(math.asin(1/3))); self.assertIsNone(c)
        with self.assertRaises(ValueError): mecanique_valeurs(0,4,1,8,3)
        with self.assertRaises(ValueError): lumiere_valeurs(0,1)
        with self.assertRaises(ValueError): refraction_valeurs(1,1.5,90)

    def test_mecanique(self):
        self.assertEqual(rectiligne(0,2,0,5),(10,2,10,10,None))
        self.assertEqual(rectiligne(0,6,-2,5),(5,-4,5,13,3))
        vx,vy,t,h,r,impact=projectile(20,90,9.81,0)
        self.assertEqual(vx,0); self.assertEqual(r,0)
        self.assertAlmostEqual(h,400/19.62); self.assertAlmostEqual(t,40/9.81)
        with self.assertRaises(ValueError): rectiligne(0,2,0,-1)
        with self.assertRaises(ValueError): projectile(20,90,0,0)

    def test_langues(self):
        try:
            changer_langue('FR'); fr=traduire('calculer')
            changer_langue('EN'); self.assertEqual(obtenir_langue(),'EN')
            self.assertNotEqual(fr,traduire('calculer'))
            with self.assertRaises(ValueError): changer_langue('XX')
        finally: changer_langue('FR')


def descendants(w):
    for child in w.winfo_children():
        yield child
        yield from descendants(child)

class Interfaces(unittest.TestCase):
    def test_modules(self):
        try: root=tk.Tk()
        except tk.TclError as exc: self.skipTest('Écran indisponible : '+str(exc))
        root.withdraw()
        errors=[]
        root.report_callback_exception=lambda *args: errors.append(str(args[1]))
        modules=('mathematiques','radioactivite','ondes','mecanique','chimie','finance')
        try:
            with patch('tkinter.messagebox.showerror', side_effect=lambda *a,**k: errors.append(str(a))):
                for lang in ('FR','EN'):
                    changer_langue(lang)
                    for name in modules:
                        with self.subTest(module=name,langue=lang):
                            errors.clear()
                            before=set(root.winfo_children())
                            try:
                                mod=importlib.import_module(name+'_gui')
                                getattr(mod,'ouvrir_'+name)(root)
                                root.update()
                                windows=[w for w in root.winfo_children() if w not in before and isinstance(w,tk.Toplevel)]
                                self.assertEqual(len(windows),1)
                                labels='\n'.join(str(w.cget('text')) for w in descendants(windows[0]) if isinstance(w,tk.Label))
                                if name=='finance':
                                    expected=('15 000,00','16 288,95','170 652,11','25,00 %','74 409,39') if lang=='FR' else ('15,000.00','16,288.95','170,652.11','25.00 %','74,409.39')
                                    for s in expected: self.assertIn(s,labels)
                                if name=='chimie':
                                    expected=('pH : 3,0000','pH : 11,0000','0,2 mol/L','0,1 mol/L','63,21 %') if lang=='FR' else ('pH : 3.0000','pH : 11.0000','0.2 mol/L','0.1 mol/L','63.21 %')
                                    for s in expected: self.assertIn(s,labels)
                            finally:
                                for w in root.winfo_children():
                                    if w not in before and isinstance(w,tk.Toplevel):
                                        cmd=w.protocol('WM_DELETE_WINDOW')
                                        if cmd: w.tk.call(cmd)
                                        else: w.destroy()
                                root.update()
                            self.assertEqual(errors,[])
        finally:
            changer_langue('FR'); root.destroy()

if __name__=='__main__':
    unittest.main(verbosity=2)
