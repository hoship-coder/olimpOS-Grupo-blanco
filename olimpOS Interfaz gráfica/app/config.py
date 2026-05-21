# =============================================================================
# config.py — Configuración global del sistema OlimpOS
# =============================================================================
# Este archivo centraliza TODAS las constantes del sistema: colores, tipografía,
# rutas de navegación, ítems del menú y dimensiones de ventana.
# Cualquier archivo que necesite una constante la importa desde aquí,
# lo que garantiza consistencia visual y facilita cambios globales.

import flet as ft  # Importa Flet para usar sus íconos en NAV_ITEMS

# Nombre y versión de la aplicación — se usan en la barra de título y el logo
APP_NAME    = "OlimpOS"
APP_VERSION = "1.0.0"


# ── Paleta de colores ────────────────────────────────────────────────────────
# ── Paleta de colores ────────────────────────────────────────────────────────
class Colors:
    """
    Define todos los colores del sistema en formato hexadecimal.
    Agrupados por categoría semántica para facilitar mantenimiento.
    Todos los componentes visuales importan colores exclusivamente de aquí.
    """

    # ── Fondos ───────────────────────────────────────────────────────────────
    BG_DARK       = "#FFFFFF"   # Fondo principal de la ventana (negro azulado oscuro)
    BG_CARD       = "#F2F2F2"   # Fondo de tarjetas y paneles secundarios
    BG_SIDEBAR    = "#F2F2F2"   # Fondo del sidebar (más oscuro que el principal)
    BG_INPUT      = "#F5F5F5"   # Fondo de campos de texto y botones secundarios

    # ── Acento principal ─────────────────────────────────────────────────────
    ACCENT        = "#A6A6A6"   # Naranja eléctrico — color principal de la marca
    ACCENT_LIGHT  = "#D6D6D6"   # Variante más clara del acento (hover de botones)
    ACCENT_GLOW   = "#D6D6D6" # Fondos decorativos

    # ── Texto ────────────────────────────────────────────────────────────────
    TEXT_PRIMARY   = "#545454"  # Texto principal (casi blanco, alto contraste)
    TEXT_SECONDARY = "#6B6B6B"  # Texto secundario y subtítulos (gris azulado)
    TEXT_MUTED     = "#969696"  # Texto desactivado / labels (gris muy apagado)

    # ── Estados ──────────────────────────────────────────────────────────────
    SUCCESS = "#DAFFD1"  # Verde — éxito, activo, positivo
    WARNING = "#FFFBD1"  # Amarillo — advertencia, turno mañana
    DANGER  = "#FF9E9E"  # Rojo — error, vencido, peligro
    INFO    = "#D1D6FF"  # Azul — información, turno tarde

    # ── Bordes ───────────────────────────────────────────────────────────────
    BORDER       = "#A8A8A8"   # Borde estándar entre secciones y tarjetas
    BORDER_FOCUS = "#D6D6D6"   # Borde al enfocar un input (mismo que ACCENT)

    WHITE = "#FFFFFF"           # Blanco puro — texto sobre fondos de acento


# ── Tipografía ────────────────────────────────────────────────────────────────
class Fonts:
    """
    Define las fuentes utilizadas en la aplicación.
    Las fuentes deben estar registradas en page.fonts (main.py) para usarse.
    """
    TITLE = "Poppins Bold"      # Fuente display para títulos y números grandes
    BODY  = "Poppins Light"         # Fuente sans-serif para texto general
    MONO  = "JetBrains Mono"  # Fuente monoespaciada (reservada para código)

# ── Rutas / Secciones ─────────────────────────────────────────────────────────
class Routes:
    """
    Define las rutas de navegación del sistema como constantes de cadena.
    El Router usa estos valores para identificar qué vista mostrar.
    Usar constantes en lugar de strings literales previene errores de tipeo.
    """
    LOGIN     = "login"      # Pantalla de inicio de sesión
    DASHBOARD = "dashboard"  # Vista principal con estadísticas
    SOCIOS    = "socios"     # Gestión de socios del gimnasio
    PERSONAL  = "personal"   # Gestión del personal/empleados
    RUTINAS   = "rutinas"    # Catálogo de rutinas de entrenamiento
    NUTRICION = "nutricion"  # Planes nutricionales
    USUARIOS  = "usuarios"   # Gestión de usuarios del sistema (solo admin)


# ── Menú de navegación ────────────────────────────────────────────────────────
# Lista de diccionarios que describe cada ítem del menú lateral (sidebar).
# Cada ítem tiene:
#   label: texto visible en el sidebar
#   icon:  ícono de Material Design que muestra junto al label
#   route: constante de Routes que el router usa al hacer clic
NAV_ITEMS = [
    {"label": "Dashboard",  "icon": ft.Icons.DASHBOARD,         "route": Routes.DASHBOARD},
    {"label": "Socios",     "icon": ft.Icons.GROUP,             "route": Routes.SOCIOS},
    {"label": "Personal",   "icon": ft.Icons.BADGE,             "route": Routes.PERSONAL},
    {"label": "Rutinas",    "icon": ft.Icons.FITNESS_CENTER,    "route": Routes.RUTINAS},
    {"label": "Nutrición",  "icon": ft.Icons.RESTAURANT_MENU,   "route": Routes.NUTRICION},
    {"label": "Usuarios",   "icon": ft.Icons.MANAGE_ACCOUNTS,   "route": Routes.USUARIOS},
]

# ── Dimensiones ────────────────────────────────────────────────────────────────
# Todas las medidas están en píxeles y se usan en múltiples archivos.
# Centralizar estos valores evita hardcodear números en los componentes.

SIDEBAR_WIDTH  = 240   # Ancho fijo del panel de navegación lateral
TOPBAR_HEIGHT  = 64    # Alto de la barra superior de cada sección
WINDOW_WIDTH   = 1280  # Ancho inicial de la ventana de la aplicación
WINDOW_HEIGHT  = 800   # Alto inicial de la ventana de la aplicación
WINDOW_MIN_W   = 1024  # Ancho mínimo — impide que la UI se rompa al achicar
WINDOW_MIN_H   = 640   # Alto mínimo — impide que la UI se rompa al achicar
