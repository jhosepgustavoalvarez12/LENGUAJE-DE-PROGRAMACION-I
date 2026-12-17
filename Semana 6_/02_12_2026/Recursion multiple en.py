#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SIMULADOR DE RECURSIÓN MÚLTIPLE  ·  esc(n)
==========================================

Pseudocódigo de la pizarra:

    función esc(n)
        si n = 1 retorna 1            <- caso base
        si n = 2 retorna 2            <- caso base
        retorna esc(n-1) + esc(n-2)   <- recursión múltiple (2 llamadas)
    fin esc

El programa construye el árbol de llamadas de esc(n) y lo reproduce paso a paso:

  * Árbol animado: cada nodo es una llamada; las aristas se dibujan al llamar
    y el valor "viaja" de vuelta al padre cuando la llamada retorna.
  * Pseudocódigo con la línea que se está ejecutando.
  * Pila de llamadas (call stack) en tiempo real.
  * Bitácora paso a paso.
  * Prueba de escritorio (tabla) que se llena sola.
  * Salida en texto con el mismo formato del programa en C++.

Uso:  python3 esc_tkinter.py          (solo necesita la librería estándar)

Atajos:  Espacio = reproducir/pausar · → = paso · ← = atrás
         Inicio = reiniciar · Fin = resolver todo
"""

import math
import time
import tkinter as tk
from tkinter import ttk
from tkinter import font as tkfont

# =====================================================================
#  PALETA
# =====================================================================
BG = "#0b1020"
BG_BANDA = "#0e1530"
PANEL = "#131a2e"
PANEL2 = "#1b2440"
TXT = "#e6ebff"
DIM = "#7d88b0"
INK = "#0b1020"
GOLD = "#fbbf24"

ACT_FILL, ACT_LINE = "#f59e0b", "#fde68a"        # en ejecución (tope de la pila)
ESP_FILL, ESP_LINE = "#7a4a0c", "#f59e0b"        # esperando a sus hijos
BASE_FILL, BASE_LINE = "#10b981", "#a7f3d0"      # caso base
LISTO_FILL, LISTO_LINE = "#3b82f6", "#bfdbfe"    # valor calculado / retornó
PEND_FILL, PEND_LINE = "#141c36", "#3a4775"      # aún no se ha llamado

UI = "Helvetica"
MONO = "Courier"

N_MAX = 9   # con n = 9 el árbol tiene 109 llamadas

LINEAS_PSEUDO = [
    "función esc(n)",
    "    si n = 1 retorna 1",
    "    si n = 2 retorna 2",
    "    retorna esc(n-1) + esc(n-2)",
    "fin esc",
]
SUBLLAMADAS = ["esc(n-1)", "esc(n-2)"]


# =====================================================================
#  FUNCIÓN ORIGINAL (la misma de la pizarra)
# =====================================================================
def esc(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    return esc(n - 1) + esc(n - 2)


# =====================================================================
#  MODELO: árbol de llamadas + lista de eventos
# =====================================================================
class Nodo:
    """Una llamada a esc(n) dentro del árbol."""

    def __init__(self, n, padre, lado, nivel, orden):
        self.n = n
        self.padre = padre
        self.lado = lado          # 0 = esc(n-1) · 1 = esc(n-2) · None = raíz
        self.nivel = nivel
        self.orden = orden        # número de llamada (1, 2, 3, ...)
        self.hijos = []
        self.valor = None         # valor definitivo (se conoce al construir)
        self.base = n in (1, 2)
        self.col = 0.0            # posición horizontal en "ranuras"
        self.reset()

    def reset(self):
        """Estado visible durante la simulación."""
        self.estado = "pendiente"   # pendiente | activo | base | listo
        self.val_vis = None
        self.parcial = []           # valores de hijos que ya retornaron
        self.retornado = False


def construir_arbol(n):
    """Ejecuta esc(n) una vez y registra qué pasa, en orden:
       llamar -> (base | hijo1, hijo2, combinar) -> retornar."""
    nodos, eventos = [], []

    def rec(k, padre, lado, nivel):
        nodo = Nodo(k, padre, lado, nivel, len(nodos) + 1)
        nodos.append(nodo)
        if padre is not None:
            padre.hijos.append(nodo)
        eventos.append(("llamar", nodo))
        if k == 1:                                   # caso base
            nodo.valor = 1
            eventos.append(("base", nodo))
        elif k == 2:                                 # caso base
            nodo.valor = 2
            eventos.append(("base", nodo))
        else:                                        # recursión múltiple
            a = rec(k - 1, nodo, 0, nivel + 1)       # 1ª llamada
            b = rec(k - 2, nodo, 1, nivel + 1)       # 2ª llamada
            nodo.valor = a.valor + b.valor
            eventos.append(("combinar", nodo))
        eventos.append(("retornar", nodo))
        return nodo

    raiz = rec(n, None, None, 0)
    assert raiz.valor == esc(n)                      # coincide con la función real
    hojas = asignar_columnas(raiz)
    return raiz, nodos, eventos, hojas


def asignar_columnas(raiz):
    """Cada hoja ocupa una ranura; el padre se centra sobre sus hijos."""
    siguiente = [0]

    def rec(nd):
        if not nd.hijos:
            nd.col = siguiente[0]
            siguiente[0] += 1
        else:
            for h in nd.hijos:
                rec(h)
            nd.col = (nd.hijos[0].col + nd.hijos[-1].col) / 2.0

    rec(raiz)
    return siguiente[0]


class Simulacion:
    """Reproduce los eventos y guarda el estado: pila, bitácora, contadores."""

    def __init__(self, n):
        self.n = n
        self.raiz, self.nodos, self.eventos, self.hojas = construir_arbol(n)
        self.niveles = max(nd.nivel for nd in self.nodos) + 1
        self.reiniciar()

    def reiniciar(self):
        for nd in self.nodos:
            nd.reset()
        self.pos = 0
        self.pila = []
        self.llamadas = 0
        self.prof_max = 0
        self.bitacora = []          # [(texto, etiqueta)]
        self.linea = None           # línea de pseudocódigo en ejecución
        self.caller = None          # 0/1: rama que el padre está esperando
        self.accion = ""
        self.terminado = False

    def avanzar(self):
        ev = self.eventos[self.pos]
        self.aplicar(ev)
        self.pos += 1
        return ev

    def ir_a(self, k):
        self.reiniciar()
        for _ in range(k):
            self.avanzar()

    def _log(self, txt, tag):
        self.bitacora.append((txt, tag))

    def aplicar(self, ev):
        tipo, nd = ev
        p = nd.padre

        if tipo == "llamar":
            nd.estado = "activo"
            self.pila.append(nd)
            self.llamadas += 1
            self.prof_max = max(self.prof_max, len(self.pila))
            self.linea = 0
            self.caller = nd.lado
            txt = "#%d  ▶ Se llama esc(%d)" % (nd.orden, nd.n)
            if p is not None:
                txt += "   ← rama %s de esc(%d)" % (SUBLLAMADAS[nd.lado], p.n)
            self._log(txt, "llamar")
            if nd.base:
                self.accion = ("Se llama esc(%d). Es un caso base: no necesita "
                               "seguir bajando." % nd.n)
            else:
                self.accion = ("Se llama esc(%d). Para conocer su valor necesita "
                               "esc(%d) + esc(%d); empieza por esc(%d)."
                               % (nd.n, nd.n - 1, nd.n - 2, nd.n - 1))

        elif tipo == "base":
            nd.estado = "base"
            nd.val_vis = nd.valor
            self.linea = 1 if nd.n == 1 else 2
            self.caller = nd.lado
            self._log("      n = %d  →  caso base: retorna %d" % (nd.n, nd.valor), "base")
            self.accion = ("n = %d: caso base. esc(%d) retorna %d directamente."
                           % (nd.n, nd.n, nd.valor))

        elif tipo == "combinar":
            a, b = nd.hijos[0].valor, nd.hijos[1].valor
            nd.estado = "listo"
            nd.val_vis = nd.valor
            self.linea = 3
            self.caller = None
            self._log("      esc(%d) = esc(%d) + esc(%d) = %d + %d = %d"
                      % (nd.n, nd.n - 1, nd.n - 2, a, b, nd.valor), "combinar")
            self.accion = ("Volvieron los dos hijos: esc(%d) = %d + %d = %d."
                           % (nd.n, a, b, nd.valor))

        elif tipo == "retornar":
            self.pila.pop()
            nd.retornado = True
            self.linea = 4
            self.caller = None
            if p is not None:
                p.parcial.append(nd.valor)
                self._log("      ◀ esc(%d) retorna %d a esc(%d)" % (nd.n, nd.valor, p.n),
                          "retornar")
                if len(p.parcial) == 1:
                    self.accion = ("esc(%d) devuelve %d a esc(%d). Éste lo guarda y "
                                   "ahora llama a esc(%d)." % (nd.n, nd.valor, p.n, p.n - 2))
                else:
                    self.accion = ("esc(%d) devuelve %d a esc(%d), que ya tiene sus dos "
                                   "valores." % (nd.n, nd.valor, p.n))
            else:
                self.terminado = True
                self._log("★ RESULTADO FINAL: esc(%d) = %d     (%d llamadas)"
                          % (nd.n, nd.valor, self.llamadas), "final")
                self.accion = ("¡Listo! esc(%d) = %d, calculado con %d llamadas."
                               % (nd.n, nd.valor, self.llamadas))


def texto_arbol(sim):
    """Árbol en texto (mismo formato de la salida en C++), solo nodos ya llamados."""
    lineas = []

    def rec(nd, prefijo, ultimo, raiz):
        if nd.estado == "pendiente":
            return
        conector = "" if raiz else ("`-- " if ultimo else "|-- ")
        val = " = %d" % nd.val_vis if nd.val_vis is not None else " = ..."
        nota = ""
        if nd.base and nd.val_vis is not None:
            nota = "   <- caso base"
        elif nd.estado == "listo":
            nota = "   (%d + %d)" % (nd.hijos[0].valor, nd.hijos[1].valor)
        lineas.append("%s%sesc(%d)%s%s" % (prefijo, conector, nd.n, val, nota))
        nuevo = prefijo + ("" if raiz else ("    " if ultimo else "|   "))
        for i, h in enumerate(nd.hijos):
            rec(h, nuevo, i == len(nd.hijos) - 1, False)

    rec(sim.raiz, "", True, True)
    return "\n".join(lineas)


# =====================================================================
#  UTILIDADES DE DIBUJO
# =====================================================================
def rrect(cv, x1, y1, x2, y2, r, **kw):
    """Rectángulo redondeado (polígono suavizado)."""
    r = max(1, min(r, (x2 - x1) / 2.0, (y2 - y1) / 2.0))
    p = [x1 + r, y1, x1 + r, y1, x2 - r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
         x2, y1 + r, x2, y2 - r, x2, y2 - r, x2, y2, x2 - r, y2, x2 - r, y2,
         x1 + r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y2 - r, x1, y1 + r,
         x1, y1 + r, x1, y1]
    return cv.create_polygon(p, smooth=True, **kw)


def ease_out(t):
    return 1 - (1 - t) ** 3


def ease_in_out(t):
    return t * t * (3 - 2 * t)


def elegir_fuente(candidatas, defecto):
    try:
        disponibles = set(tkfont.families())
    except Exception:
        return defecto
    for f in candidatas:
        if f in disponibles:
            return f
    return defecto


# =====================================================================
#  VISTA DEL ÁRBOL (canvas animado)
# =====================================================================
class VistaArbol(tk.Canvas):
    NW, NH = 74, 56          # tamaño del nodo
    SX, SY = 84, 108         # separación horizontal / vertical

    def __init__(self, master, app):
        super().__init__(master, bg=BG, highlightthickness=0)
        self.app = app
        self.sim = None
        self.anim = None
        self._after = None
        self._pendiente = False
        self.s = 1.0
        self.ox = self.oy = 0.0
        self.tw = self.th = 0.0
        self.W2 = self.H2 = 0
        self.mostrar_pend = tk.BooleanVar(value=True)
        self.mostrar_ramas = tk.BooleanVar(value=True)

        self.bind("<Configure>", lambda e: self.pedir_redibujo())
        self.bind("<Motion>", self._hover)
        self.bind("<Enter>", lambda e: self.focus_set())   # la rueda del mouse necesita foco
        self.bind("<Leave>", lambda e: self.app.set_hover(""))
        self.bind("<MouseWheel>", self._rueda)
        self.bind("<Shift-MouseWheel>", self._rueda_h)
        self.bind("<Button-4>", lambda e: self.yview_scroll(-2, "units"))
        self.bind("<Button-5>", lambda e: self.yview_scroll(2, "units"))
        self._pulso()

    # ---------- geometría ----------
    def _calcular(self):
        W = max(self.winfo_width(), 500)
        H = max(self.winfo_height(), 320)
        L, D = self.sim.hojas, self.sim.niveles
        ml, mr, mt, mb = 74, 26, 64, 78
        s = min(1.0, (W - ml - mr) / float(L * self.SX), (H - mt - mb) / float(D * self.SY))
        s = max(s, 0.5)       # por debajo de esto no se lee: aparecen barras de desplazamiento
        self.s = s
        self.tw = L * self.SX * s
        self.th = D * self.SY * s
        self.ox = ml + max(0.0, (W - ml - mr - self.tw) / 2.0)
        self.oy = mt
        self.W2 = max(W, self.ox + self.tw + mr)
        self.H2 = max(H, self.oy + self.th + mb)
        self.configure(scrollregion=(0, 0, self.W2, self.H2))

    def centro(self, nd):
        return (self.ox + (nd.col + 0.5) * self.SX * self.s,
                self.oy + (nd.nivel + 0.5) * self.SY * self.s)

    def _visible(self, nd):
        return nd.estado != "pendiente" or self.mostrar_pend.get()

    def _fs(self, base):
        return max(7, int(round(base * self.s)))

    # ---------- animación ----------
    def animar(self, tipo, nodo, dur_ms):
        self.terminar_anim()
        self.anim = {"tipo": tipo, "nodo": nodo, "t0": time.time(),
                     "dur": max(0.05, dur_ms / 1000.0), "t": 0.0}
        self._tick()

    def _tick(self):
        a = self.anim
        if not a:
            return
        t = (time.time() - a["t0"]) / a["dur"]
        if t >= 1.0:
            self.anim = None
            self._after = None
            self.redraw()
            return
        a["t"] = t
        self.redraw()
        self._after = self.after(20, self._tick)

    def terminar_anim(self):
        if self._after is not None:
            try:
                self.after_cancel(self._after)
            except Exception:
                pass
            self._after = None
        self.anim = None

    def _pulso(self):
        """Hace "respirar" el anillo del nodo que se está ejecutando."""
        try:
            self.itemconfigure("anillo", width=max(1.0, 2.6 + 1.8 * math.sin(time.time() * 7)))
            self.after(60, self._pulso)
        except tk.TclError:
            pass

    # ---------- redibujo ----------
    def pedir_redibujo(self):
        if not self._pendiente:
            self._pendiente = True
            self.after_idle(self._redibujo_diferido)

    def _redibujo_diferido(self):
        self._pendiente = False
        self.redraw()

    def redraw(self):
        self.delete("all")
        sim = self.sim
        if sim is None:
            return
        self._calcular()
        top = sim.pila[-1] if sim.pila else None
        self._fondo()
        for nd in sim.nodos:
            if nd.padre is not None:
                self._arista(nd)
        for nd in sim.nodos:
            self._nodo(nd, top)
        self._vuelo()
        self._banner()

    def _fondo(self):
        sim, s = self.sim, self.s
        # bandas por nivel
        for k in range(sim.niveles):
            y0 = self.oy + k * self.SY * s
            y1 = y0 + self.SY * s
            self.create_rectangle(0, y0, self.W2, y1, fill=(BG_BANDA if k % 2 == 0 else BG),
                                  outline="")
            self.create_text(14, (y0 + y1) / 2.0, text="Nivel %d" % k, anchor="w", fill=DIM,
                             font=(UI, self._fs(9), "bold"))
        self.create_text(18, 12, anchor="nw", fill=TXT, text="Árbol de llamadas · esc(%d)" % sim.n,
                         font=(UI, 15, "bold"))
        self.create_text(18, 36, anchor="nw", fill=DIM,
                         text="Cada nodo es una llamada.  Rama izquierda: esc(n-1)   ·   "
                              "rama derecha: esc(n-2)",
                         font=(UI, 10))
        if sim.pos == 0:
            self.create_text(self.W2 - 18, 18, anchor="ne", fill=ACT_FILL,
                             text="Pulsa  ▶ Reproducir  o  Paso ▶", font=(UI, 11, "bold"))

    def _arista(self, nd):
        sim, s, a = self.sim, self.s, self.anim
        if not self._visible(nd):
            return
        h = self.NH * s
        px, py = self.centro(nd.padre)
        cx, cy = self.centro(nd)
        x1, y1 = px, py + h / 2.0
        x2, y2 = cx, cy - h / 2.0
        if a and a["tipo"] == "llamar" and a["nodo"] is nd:
            e = ease_out(a["t"])
            x2, y2 = x1 + (x2 - x1) * e, y1 + (y2 - y1) * e

        kw = {}
        if nd.estado == "pendiente":
            color, ancho = PEND_LINE, max(1.0, 1.6 * s)
            kw["dash"] = (4, 4)
        elif nd in sim.pila:
            color, ancho = ACT_FILL, max(2.0, 3.4 * s)
        elif nd.retornado:
            color, ancho = (BASE_FILL if nd.base else LISTO_FILL), max(2.0, 2.8 * s)
        else:
            color, ancho = ACT_FILL, max(2.0, 3.0 * s)
        self.create_line(x1, y1, x2, y2, fill=color, width=ancho, capstyle="round", **kw)

        # etiqueta de la rama (n-1 / n-2)
        if self.mostrar_ramas.get() and s >= 0.6 and not (a and a["tipo"] == "llamar" and a["nodo"] is nd):
            mx = (x1 + x2) / 2.0 + (-15 if nd.lado == 0 else 15) * s
            my = (y1 + y2) / 2.0
            t = self.create_text(mx, my, text="n-%d" % (nd.lado + 1),
                                 fill=(DIM if nd.estado == "pendiente" else color),
                                 font=(UI, self._fs(9), "bold"))
            bb = self.bbox(t)
            if bb:
                rrect(self, bb[0] - 4, bb[1] - 1, bb[2] + 4, bb[3] + 1, 6, fill=BG,
                      outline=(PEND_LINE if nd.estado == "pendiente" else color), width=1)
                self.tag_raise(t)

    def _nodo(self, nd, top):
        if not self._visible(nd):
            return
        sim, s, a = self.sim, self.s, self.anim
        x, y = self.centro(nd)
        w, h = self.NW * s, self.NH * s
        if a and a["tipo"] == "llamar" and a["nodo"] is nd:
            f = 0.55 + 0.45 * ease_out(a["t"])
            w, h = w * f, h * f

        borde = 2
        kw = {}
        if nd.estado == "pendiente":
            fill, line, tc, kw = PEND_FILL, PEND_LINE, DIM, {"dash": (3, 3)}
        elif nd.estado == "base":
            fill, line, tc = BASE_FILL, BASE_LINE, INK
        elif nd.estado == "listo":
            fill, line, tc = LISTO_FILL, LISTO_LINE, "#ffffff"
        elif nd is top:
            fill, line, tc, borde = ACT_FILL, ACT_LINE, INK, 3
        else:
            fill, line, tc = ESP_FILL, ESP_LINE, "#ffe9b3"
        if sim.terminado and nd is sim.raiz:
            line, borde = GOLD, 4

        # sombra y anillo
        if nd.estado != "pendiente":
            rrect(self, x - w / 2 + 3 * s, y - h / 2 + 4 * s, x + w / 2 + 3 * s, y + h / 2 + 4 * s,
                  10 * s, fill="#05080f", outline="")
        if nd is top and nd.estado != "pendiente":
            rrect(self, x - w / 2 - 6 * s, y - h / 2 - 6 * s, x + w / 2 + 6 * s, y + h / 2 + 6 * s,
                  14 * s, fill="", outline=ACT_LINE, width=2, tags="anillo")
        rrect(self, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10 * s, fill=fill, outline=line,
              width=borde, **kw)

        f1, f2, f3 = self._fs(11), self._fs(8), self._fs(11)
        if nd.estado == "pendiente":
            self.create_text(x, y, text="esc(%d)" % nd.n, fill=tc, font=(UI, f1, "bold"))
            return

        # modo compacto (árboles grandes): solo "esc(n)" y su valor
        if s < 0.7:
            self.create_text(x, y - 0.2 * h, text="esc(%d)" % nd.n, fill=tc,
                             font=(UI, f1, "bold"))
            self.create_text(x, y + 0.22 * h,
                             text=("= %d" % nd.val_vis) if nd.val_vis is not None else "= ?",
                             fill=tc, font=(UI, f3, "bold"))
            return

        self.create_text(x, y - 0.27 * h, text="esc(%d)" % nd.n, fill=tc, font=(UI, f1, "bold"))

        # fila 2: formula / estado
        parcial = list(nd.parcial)
        if a and a["tipo"] == "retornar" and a["nodo"].padre is nd and parcial:
            parcial = parcial[:-1]                  # el valor aún "viaja" hacia este nodo
        if nd.estado == "base":
            fila2 = "caso base"
        elif nd.estado == "listo":
            fila2 = "%d + %d" % (nd.hijos[0].valor, nd.hijos[1].valor)
        elif parcial:
            fila2 = "%d + ?" % parcial[0]
        elif nd is top:
            fila2 = "ejecutando"
        else:
            fila2 = "esperando…"
        self.create_text(x, y + 0.02 * h, text=fila2, fill=tc, font=(UI, f2))

        # fila 3: valor
        if nd.val_vis is not None:
            self.create_text(x, y + 0.30 * h, text="= %d" % nd.val_vis, fill=tc,
                             font=(UI, f3, "bold"))
        else:
            self.create_text(x, y + 0.30 * h, text="= ?", fill=tc, font=(UI, f3, "bold"))

    def _vuelo(self):
        """Burbuja con el valor que viaja del hijo al padre."""
        a, s = self.anim, self.s
        if not a or a["tipo"] != "retornar":
            return
        nd = a["nodo"]
        t = ease_in_out(a["t"])
        h = self.NH * s
        cx, cy = self.centro(nd)
        x0, y0 = cx, cy - h / 2.0
        if nd.padre is not None:
            px, py = self.centro(nd.padre)
            x1, y1 = px, py + h / 2.0
        else:
            x1, y1 = x0, y0 - 50 * s
        bx, by = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        color = BASE_FILL if nd.base else LISTO_FILL
        self.create_line(x0, y0, bx, by, fill=color, width=max(3.0, 5 * s), capstyle="round")
        r = 16 * s
        self.create_oval(bx - r - 5, by - r - 5, bx + r + 5, by + r + 5, fill="", outline=color,
                         width=2)
        self.create_oval(bx - r, by - r, bx + r, by + r, fill=color, outline="#ffffff", width=2)
        self.create_text(bx, by, text=str(nd.valor), fill=(INK if nd.base else "#ffffff"),
                         font=(UI, self._fs(11), "bold"))

    def _banner(self):
        sim = self.sim
        a = self.anim
        if not sim.terminado or (a and a["tipo"] == "retornar" and a["nodo"] is sim.raiz):
            return
        t = self.create_text(self.ox + self.tw / 2.0, self.oy + self.th + 34, fill=GOLD,
                             text="Resultado:  esc(%d) = %d      ·      %d llamadas"
                                  % (sim.n, sim.raiz.valor, sim.llamadas),
                             font=(UI, 15, "bold"))
        bb = self.bbox(t)
        if bb:
            rrect(self, bb[0] - 20, bb[1] - 9, bb[2] + 20, bb[3] + 9, 14, fill="#2a1f05",
                  outline=GOLD, width=2)
            self.tag_raise(t)

    # ---------- interacción ----------
    def _info(self, nd):
        txt = "esc(%d) · llamada #%d · nivel %d" % (nd.n, nd.orden, nd.nivel)
        if nd.padre is None:
            txt += " · raíz"
        else:
            txt += " · rama %s de esc(%d)" % (SUBLLAMADAS[nd.lado], nd.padre.n)
        if nd.val_vis is not None:
            txt += " · valor = %d" % nd.val_vis
        elif nd.estado == "pendiente":
            txt += " · aún no se ha llamado"
        return txt

    def _hover(self, e):
        if self.sim is None:
            return
        x, y = self.canvasx(e.x), self.canvasy(e.y)
        w, h = self.NW * self.s, self.NH * self.s
        for nd in self.sim.nodos:
            if not self._visible(nd):
                continue
            cx, cy = self.centro(nd)
            if abs(x - cx) <= w / 2 and abs(y - cy) <= h / 2:
                self.app.set_hover(self._info(nd))
                return
        self.app.set_hover("")

    def _rueda(self, e):
        self.yview_scroll(-1 if e.delta > 0 else 1, "units")

    def _rueda_h(self, e):
        self.xview_scroll(-1 if e.delta > 0 else 1, "units")


# =====================================================================
#  VISTA DE LA PILA DE LLAMADAS
# =====================================================================
class PilaView(tk.Canvas):
    def __init__(self, master):
        super().__init__(master, bg=PANEL2, highlightthickness=0, height=200)

    def dibujar(self, sim):
        self.delete("all")
        W = max(self.winfo_width(), 300)
        H = max(self.winfo_height(), 160)
        pila = sim.pila
        if not pila:
            msg = "Pila vacía · fin de la ejecución" if sim.terminado else "(pila vacía)"
            self.create_text(W / 2, H / 2, text=msg, fill=(BASE_FILL if sim.terminado else DIM),
                             font=(UI, 11, "bold"))
            return
        n = len(pila)
        alto = min(30.0, (H - 22) / float(n))
        gap = 3 if alto > 14 else 1
        xi, xf = 84, W - 24
        base = H - 8
        for i, nd in enumerate(pila):
            y1 = base - i * (alto + gap)
            y0 = y1 - alto
            es_tope = (i == n - 1)
            rrect(self, xi, y0, xf, y1, 7, fill=(ACT_FILL if es_tope else ESP_FILL),
                  outline=(ACT_LINE if es_tope else ESP_LINE), width=2)
            fg = INK if es_tope else "#ffe9b3"
            fs = int(max(7, min(11, alto * 0.45)))
            self.create_text(xi + 12, (y0 + y1) / 2, text="esc(%d)" % nd.n, anchor="w", fill=fg,
                             font=(UI, fs, "bold"))
            self.create_text(xf - 10, (y0 + y1) / 2, text="nivel %d" % nd.nivel, anchor="e",
                             fill=fg, font=(UI, max(7, fs - 2)))
            if es_tope:
                self.create_text(xi - 8, (y0 + y1) / 2, text="tope ▶", anchor="e", fill=ACT_LINE,
                                 font=(UI, 9, "bold"))
            if i == 0 and not es_tope:
                self.create_text(xi - 8, (y0 + y1) / 2, text="base", anchor="e", fill=DIM,
                                 font=(UI, 9))


# =====================================================================
#  APLICACIÓN
# =====================================================================
class App:
    def __init__(self, root):
        global UI, MONO
        self.root = root
        UI = elegir_fuente(["Segoe UI", "SF Pro Text", "Helvetica Neue", "Noto Sans",
                            "DejaVu Sans", "Arial"], "Helvetica")
        MONO = elegir_fuente(["Consolas", "Menlo", "DejaVu Sans Mono", "Courier New"], "Courier")

        root.title("Simulador de recursión múltiple · esc(n)")
        root.configure(bg=BG)
        w = min(1380, root.winfo_screenwidth() - 40)
        h = min(840, root.winfo_screenheight() - 80)
        root.geometry("%dx%d+20+20" % (w, h))
        root.minsize(980, 620)

        self.sim = None
        self.reproduciendo = False
        self._job = None
        self.var_n = tk.StringVar(value="6")
        self.var_vel = tk.DoubleVar(value=6.0)
        self.var_hover = tk.StringVar(value="")
        self.var_llamadas = tk.StringVar()
        self.var_pila = tk.StringVar()
        self.var_prof = tk.StringVar()
        self.var_paso = tk.StringVar()

        self._estilos()
        self._construir_ui()
        self._atajos()
        self.cargar()

    # ---------- estilos ----------
    def _estilos(self):
        st = ttk.Style()
        try:
            st.theme_use("clam")
        except tk.TclError:
            pass
        st.configure(".", background=PANEL, foreground=TXT, fieldbackground=PANEL2,
                     font=(UI, 10))
        st.configure("TFrame", background=PANEL)
        st.configure("Top.TFrame", background=BG)
        st.configure("TLabel", background=PANEL, foreground=TXT)
        st.configure("Top.TLabel", background=BG, foreground=TXT)
        st.configure("Dim.TLabel", background=BG, foreground=DIM)
        st.configure("TButton", background="#26325c", foreground=TXT, borderwidth=0,
                     padding=(11, 7), focusthickness=0, focuscolor="#26325c")
        st.map("TButton", background=[("active", "#35457f")])
        st.configure("Accent.TButton", background=ACT_FILL, foreground=INK,
                     font=(UI, 10, "bold"))
        st.map("Accent.TButton", background=[("active", GOLD)])
        st.configure("TCheckbutton", background=BG, foreground=TXT, focuscolor=BG)
        st.map("TCheckbutton", background=[("active", BG)])
        st.configure("TNotebook", background=BG, borderwidth=0)
        st.configure("TNotebook.Tab", background=PANEL2, foreground=DIM, padding=(14, 8),
                     borderwidth=0)
        st.map("TNotebook.Tab", background=[("selected", PANEL)],
               foreground=[("selected", TXT)])
        st.configure("TLabelframe", background=PANEL, bordercolor=PANEL2)
        st.configure("TLabelframe.Label", background=PANEL, foreground=GOLD,
                     font=(UI, 10, "bold"))
        st.configure("Treeview", background=PANEL2, fieldbackground=PANEL2, foreground=TXT,
                     rowheight=24, borderwidth=0)
        st.configure("Treeview.Heading", background="#26325c", foreground=TXT, relief="flat",
                     font=(UI, 10, "bold"))
        st.map("Treeview", background=[("selected", "#35457f")])
        st.configure("Horizontal.TProgressbar", troughcolor=PANEL2, background=ACT_FILL,
                     bordercolor=BG, lightcolor=ACT_FILL, darkcolor=ACT_FILL)
        st.configure("Horizontal.TScale", background=BG, troughcolor=PANEL2)
        st.configure("TSpinbox", fieldbackground=PANEL2, foreground=TXT, background=PANEL2,
                     arrowcolor=TXT, bordercolor=PANEL2)
        st.configure("TPanedwindow", background=BG)
        # arreglo del bug de colores en Treeview (Tk 8.6.9)
        def mapa(opt):
            return [e for e in st.map("Treeview", query_opt=opt)
                    if e[:2] != ("!disabled", "!selected")]
        st.map("Treeview", foreground=mapa("foreground"), background=mapa("background"))

    # ---------- interfaz ----------
    def _texto(self, parent, mono=True, **kw):
        kw.setdefault("wrap", "word")
        t = tk.Text(parent, bg=PANEL2, fg=TXT, insertbackground=TXT, relief="flat", bd=0,
                    padx=10, pady=8, highlightthickness=0, state="disabled",
                    cursor="arrow", font=(MONO if mono else UI, 10), **kw)
        return t

    def _construir_ui(self):
        root = self.root

        # --- barra superior ---
        top = ttk.Frame(root, style="Top.TFrame", padding=(16, 12, 16, 6))
        top.pack(fill="x")
        fila1 = ttk.Frame(top, style="Top.TFrame")
        fila1.pack(fill="x")
        tk.Label(fila1, text="Simulador de recursión múltiple", bg=BG, fg=GOLD,
                 font=(UI, 18, "bold")).pack(side="left")
        tk.Label(fila1, text="   esc(n) = esc(n-1) + esc(n-2)    ·    casos base: esc(1) = 1,  "
                             "esc(2) = 2", bg=BG, fg=DIM, font=(UI, 11)).pack(side="left",
                                                                              pady=(6, 0))

        ctrl = ttk.Frame(top, style="Top.TFrame")
        ctrl.pack(fill="x", pady=(10, 4))
        ttk.Label(ctrl, text="n =", style="Top.TLabel", font=(UI, 11, "bold")).pack(side="left")
        self.spin = ttk.Spinbox(ctrl, from_=1, to=N_MAX, width=4, textvariable=self.var_n,
                                command=self.cargar, justify="center", font=(UI, 12, "bold"))
        self.spin.pack(side="left", padx=(6, 14))
        self.spin.bind("<Return>", lambda e: self.cargar())

        def boton(texto, cmd, estilo="TButton"):
            b = ttk.Button(ctrl, text=texto, command=cmd, style=estilo, takefocus=False)
            b.pack(side="left", padx=3)
            return b

        boton("⟲ Reiniciar", self.reiniciar)
        boton("◀ Atrás", self.atras)
        self.btn_play = boton("▶ Reproducir", self.alternar_play, "Accent.TButton")
        boton("Paso ▶", self.paso)
        boton("⏭ Resolver todo", self.resolver)

        ttk.Label(ctrl, text="   Velocidad", style="Dim.TLabel").pack(side="left", padx=(14, 4))
        ttk.Scale(ctrl, from_=1, to=10, variable=self.var_vel, length=130,
                  orient="horizontal").pack(side="left")
        self.chk1 = ttk.Checkbutton(ctrl, text="Mostrar nodos pendientes", takefocus=False)
        self.chk2 = ttk.Checkbutton(ctrl, text="Etiquetas de rama", takefocus=False)
        self.chk1.pack(side="left", padx=(22, 6))
        self.chk2.pack(side="left", padx=6)

        # --- cuerpo ---
        cuerpo = ttk.PanedWindow(root, orient="horizontal")
        cuerpo.pack(fill="both", expand=True, padx=12, pady=(4, 6))

        izq = ttk.Frame(cuerpo, style="Top.TFrame")
        cuerpo.add(izq, weight=5)
        self.vista = VistaArbol(izq, self)
        self.chk1.configure(variable=self.vista.mostrar_pend, command=self.vista.redraw)
        self.chk2.configure(variable=self.vista.mostrar_ramas, command=self.vista.redraw)
        vs = ttk.Scrollbar(izq, orient="vertical", command=self.vista.yview)
        hs = ttk.Scrollbar(izq, orient="horizontal", command=self.vista.xview)
        self.vista.configure(yscrollcommand=vs.set, xscrollcommand=hs.set)
        izq.rowconfigure(0, weight=1)
        izq.columnconfigure(0, weight=1)
        self.vista.grid(row=0, column=0, sticky="nsew")
        vs.grid(row=0, column=1, sticky="ns")
        hs.grid(row=1, column=0, sticky="ew")

        leyenda = ttk.Frame(izq, style="Top.TFrame", padding=(4, 8, 4, 0))
        leyenda.grid(row=2, column=0, columnspan=2, sticky="ew")
        for fill, line, txt in [(PEND_FILL, PEND_LINE, "Pendiente"),
                                (ACT_FILL, ACT_LINE, "En ejecución (tope de la pila)"),
                                (ESP_FILL, ESP_LINE, "Esperando a sus hijos"),
                                (BASE_FILL, BASE_LINE, "Caso base"),
                                (LISTO_FILL, LISTO_LINE, "Valor calculado / retornó")]:
            tk.Frame(leyenda, width=16, height=16, bg=fill, highlightthickness=2,
                     highlightbackground=line).pack(side="left", padx=(8, 4))
            tk.Label(leyenda, text=txt, bg=BG, fg=DIM, font=(UI, 9)).pack(side="left",
                                                                         padx=(0, 6))

        nb = ttk.Notebook(cuerpo)
        cuerpo.add(nb, weight=2)
        nb.configure(width=470)
        self._tab_simulacion(nb)
        self._tab_tabla(nb)
        self._tab_texto(nb)

        # --- barra inferior ---
        inf = ttk.Frame(root, style="Top.TFrame", padding=(16, 2, 16, 10))
        inf.pack(fill="x")
        for var in (self.var_llamadas, self.var_pila, self.var_prof, self.var_paso):
            tk.Label(inf, textvariable=var, bg=BG, fg=TXT, font=(UI, 10, "bold")).pack(
                side="left", padx=(0, 22))
        self.barra = ttk.Progressbar(inf, orient="horizontal", length=220, mode="determinate")
        self.barra.pack(side="left")
        tk.Label(inf, textvariable=self.var_hover, bg=BG, fg=ACT_LINE, font=(UI, 10)).pack(
            side="right")

    def _tab_simulacion(self, nb):
        f = ttk.Frame(nb, padding=10)
        nb.add(f, text="Simulación")

        lf = ttk.LabelFrame(f, text=" Pseudocódigo ", padding=6)
        lf.pack(fill="x")
        self.txt_pseudo = self._texto(lf, height=5)
        self.txt_pseudo.pack(fill="x")
        self.txt_pseudo.configure(state="normal", font=(MONO, 11))
        self.txt_pseudo.insert("1.0", "\n".join(LINEAS_PSEUDO))
        self.txt_pseudo.configure(state="disabled")
        self.txt_pseudo.tag_configure("linea", background=ACT_FILL, foreground=INK)
        self.txt_pseudo.tag_configure("caller", background="#3a2d0e")
        self.txt_pseudo.tag_configure("caller_sub", background=ESP_FILL, foreground="#ffffff")
        self.txt_pseudo.tag_raise("caller_sub")

        lf2 = ttk.LabelFrame(f, text=" ¿Qué está pasando? ", padding=8)
        lf2.pack(fill="x", pady=(8, 0))
        self.lbl_accion = tk.Label(lf2, text="", bg=PANEL, fg=TXT, justify="left", anchor="w",
                                   wraplength=410, font=(UI, 10))
        self.lbl_accion.pack(fill="x")

        lf3 = ttk.LabelFrame(f, text=" Pila de llamadas (call stack) ", padding=6)
        lf3.pack(fill="x", pady=(8, 0))
        self.pila = PilaView(lf3)
        self.pila.pack(fill="x")

        lf4 = ttk.LabelFrame(f, text=" Bitácora paso a paso ", padding=6)
        lf4.pack(fill="both", expand=True, pady=(8, 0))
        sb = ttk.Scrollbar(lf4, orient="vertical")
        self.txt_log = self._texto(lf4, wrap="none")
        self.txt_log.configure(yscrollcommand=sb.set)
        sb.configure(command=self.txt_log.yview)
        sb.pack(side="right", fill="y")
        self.txt_log.pack(side="left", fill="both", expand=True)
        for tag, color, extra in [("llamar", ACT_LINE, ""), ("base", "#6ee7b7", ""),
                                  ("combinar", "#93c5fd", ""), ("retornar", "#c4b5fd", ""),
                                  ("final", GOLD, "bold"), ("dim", DIM, "")]:
            self.txt_log.tag_configure(tag, foreground=color,
                                       font=(MONO, 10, extra) if extra else (MONO, 10))

    def _tab_tabla(self, nb):
        f = ttk.Frame(nb, padding=10)
        nb.add(f, text="Prueba de escritorio")
        ttk.Label(f, text="Una fila por llamada, en el orden en que se ejecutan.",
                  foreground=DIM).pack(anchor="w", pady=(0, 6))
        cols = ("n", "llamada", "nivel", "tipo", "retorna", "calculo")
        cont = ttk.Frame(f)
        cont.pack(fill="both", expand=True)
        self.tabla = ttk.Treeview(cont, columns=cols, show="headings", selectmode="none")
        for c, t, w, anc in [("n", "#", 38, "center"), ("llamada", "Llamada", 78, "center"),
                             ("nivel", "Nivel", 50, "center"), ("tipo", "Tipo", 84, "center"),
                             ("retorna", "Retorna", 78, "center"),
                             ("calculo", "Cálculo", 230, "w")]:
            self.tabla.heading(c, text=t)
            self.tabla.column(c, width=w, anchor=anc, stretch=(c == "calculo"))
        sb = ttk.Scrollbar(cont, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)
        self.tabla.tag_configure("curso", foreground=ACT_LINE)
        self.tabla.tag_configure("espera", foreground="#fbbf77")
        self.tabla.tag_configure("base", foreground="#6ee7b7")
        self.tabla.tag_configure("listo", foreground="#93c5fd")
        ttk.Label(f, text="ámbar = en curso   ·   verde = caso base   ·   azul = ya retornó",
                  foreground=DIM).pack(anchor="w", pady=(6, 0))

    def _tab_texto(self, nb):
        f = ttk.Frame(nb, padding=10)
        nb.add(f, text="Salida en texto")
        fila = ttk.Frame(f)
        fila.pack(fill="x", pady=(0, 6))
        ttk.Label(fila, text="Igual que la salida del programa en C++.",
                  foreground=DIM).pack(side="left")
        ttk.Button(fila, text="Copiar", command=self.copiar_texto, takefocus=False).pack(
            side="right")
        self.txt_ascii = self._texto(f, wrap="none")
        self.txt_ascii.configure(font=(MONO, 11))
        self.txt_ascii.pack(fill="both", expand=True)

    def _atajos(self):
        r = self.root

        def libre():
            return r.focus_get() is not self.spin

        r.bind("<space>", lambda e: self.alternar_play() if libre() else None)
        r.bind("<Right>", lambda e: self.paso() if libre() else None)
        r.bind("<Left>", lambda e: self.atras() if libre() else None)
        r.bind("<Home>", lambda e: self.reiniciar() if libre() else None)
        r.bind("<End>", lambda e: self.resolver() if libre() else None)

    # ---------- control de la simulación ----------
    def cargar(self):
        try:
            n = int(self.var_n.get())
        except (ValueError, tk.TclError):
            n = 6
        n = max(1, min(N_MAX, n))
        self.var_n.set(str(n))
        self._pausar_ui()
        self.vista.terminar_anim()
        self.sim = Simulacion(n)
        self.vista.sim = self.sim
        self.refrescar()
        self.vista.redraw()

    def reiniciar(self):
        self._pausar_ui()
        self.vista.terminar_anim()
        self.sim.reiniciar()
        self.refrescar()
        self.vista.redraw()

    def alternar_play(self):
        if self.reproduciendo:
            self._pausar_ui()
            return
        if self.sim.pos >= len(self.sim.eventos):
            self.sim.reiniciar()
            self.refrescar()
            self.vista.redraw()
        self.reproduciendo = True
        self.btn_play.configure(text="■ Pausar")
        self._auto()

    def _pausar_ui(self):
        self.reproduciendo = False
        if self._job is not None:
            try:
                self.root.after_cancel(self._job)
            except Exception:
                pass
            self._job = None
        self.btn_play.configure(text="▶ Reproducir")

    def _delay(self):
        return int(1650 - 150 * float(self.var_vel.get()))

    def _dur_anim(self):
        return min(520, max(80, int(self._delay() * 0.75)))

    def _auto(self):
        self._job = None
        if not self.reproduciendo:
            return
        if self.vista.anim is not None:
            self._job = self.root.after(25, self._auto)
            return
        if not self._siguiente():
            return
        self._job = self.root.after(self._delay(), self._auto)

    def paso(self):
        self._pausar_ui()
        self._siguiente()

    def _siguiente(self):
        sim = self.sim
        self.vista.terminar_anim()
        if sim.pos >= len(sim.eventos):
            self._pausar_ui()
            return False
        tipo, nd = sim.avanzar()
        self.refrescar()
        if tipo in ("llamar", "retornar"):
            self.vista.animar(tipo, nd, self._dur_anim())
        else:
            self.vista.redraw()
        if sim.pos >= len(sim.eventos):
            self._pausar_ui()
        return True

    def atras(self):
        self._pausar_ui()
        self.vista.terminar_anim()
        if self.sim.pos > 0:
            self.sim.ir_a(self.sim.pos - 1)
        self.refrescar()
        self.vista.redraw()

    def resolver(self):
        self._pausar_ui()
        self.vista.terminar_anim()
        self.sim.ir_a(len(self.sim.eventos))
        self.refrescar()
        self.vista.redraw()

    def copiar_texto(self):
        txt = self.txt_ascii.get("1.0", "end-1c")
        self.root.clipboard_clear()
        self.root.clipboard_append(txt)
        self.set_hover("Salida copiada al portapapeles")

    def set_hover(self, txt):
        self.var_hover.set(txt)

    # ---------- refresco de paneles ----------
    def refrescar(self):
        sim = self.sim
        self._marcar_pseudo()
        self.lbl_accion.configure(
            text=sim.accion or "Pulsa  ▶ Reproducir  (o  Paso ▶)  para ver cómo se construye "
                               "el árbol de llamadas de esc(%d)." % sim.n)
        self.pila.dibujar(sim)
        self._render_log()
        self._render_tabla()
        self._render_ascii()
        self.var_llamadas.set("Llamadas: %d / %d" % (sim.llamadas, len(sim.nodos)))
        self.var_pila.set("Pila actual: %d" % len(sim.pila))
        self.var_prof.set("Profundidad máx.: %d" % sim.prof_max)
        self.var_paso.set("Paso %d / %d" % (sim.pos, len(sim.eventos)))
        self.barra.configure(maximum=len(sim.eventos), value=sim.pos)

    def _marcar_pseudo(self):
        t, sim = self.txt_pseudo, self.sim
        for tag in ("linea", "caller", "caller_sub"):
            t.tag_remove(tag, "1.0", "end")
        if sim.linea is not None:
            t.tag_add("linea", "%d.0" % (sim.linea + 1), "%d.end" % (sim.linea + 1))
        if sim.caller is not None:
            sub = SUBLLAMADAS[sim.caller]
            col = LINEAS_PSEUDO[3].index(sub)
            t.tag_add("caller", "4.0", "4.end")
            t.tag_add("caller_sub", "4.%d" % col, "4.%d" % (col + len(sub)))

    def _render_log(self):
        t = self.txt_log
        t.configure(state="normal")
        t.delete("1.0", "end")
        if not self.sim.bitacora:
            t.insert("end", "(aquí aparecerá cada llamada y cada retorno)\n", "dim")
        for txt, tag in self.sim.bitacora:
            t.insert("end", txt + "\n", tag)
        t.see("end")
        t.configure(state="disabled")

    def _render_tabla(self):
        sim, tb = self.sim, self.tabla
        tb.delete(*tb.get_children())
        for nd in sim.nodos[:sim.llamadas]:
            if nd.estado == "base":
                tag = "base"
            elif nd in sim.pila:
                tag = "curso" if nd is sim.pila[-1] else "espera"
            else:
                tag = "listo"
            if nd.base:
                calc = "esc(%d) = %d   (caso base)" % (nd.n, nd.valor) if nd.val_vis is not None \
                    else "caso base"
            else:
                formula = "esc(%d) + esc(%d)" % (nd.n - 1, nd.n - 2)
                if nd.estado == "listo":
                    calc = "%s = %d + %d = %d" % (formula, nd.hijos[0].valor,
                                                  nd.hijos[1].valor, nd.valor)
                elif nd.parcial:
                    calc = "%s = %d + ?" % (formula, nd.parcial[0])
                else:
                    calc = formula
            retorna = str(nd.valor) if nd.retornado else "…"
            tb.insert("", "end", values=(nd.orden, "esc(%d)" % nd.n, nd.nivel,
                                         "caso base" if nd.base else "recursivo",
                                         retorna, calc), tags=(tag,))
        hijos = tb.get_children()
        if hijos:
            tb.see(hijos[-1])

    def _render_ascii(self):
        t = self.txt_ascii
        t.configure(state="normal")
        t.delete("1.0", "end")
        t.insert("1.0", texto_arbol(self.sim) if self.sim.llamadas else "(aún no hay llamadas)")
        if self.sim.terminado:
            t.insert("end", "\n\nResultado: %d\nTotal de llamadas: %d"
                     % (self.sim.raiz.valor, self.sim.llamadas))
        t.configure(state="disabled")


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
