import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import threading
import keyboard
from pynput.mouse import Controller as MouseController, Button, Listener as MouseListener
from pynput.keyboard import Controller as KeyboardController, Listener as KeyboardListener, Key
import time
import json
import os
import logging
import random
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('autoclicker.log'),
        logging.StreamHandler()
    ]
)

class ModernAutoClicker:
    """Auto Clicker Pro + Macro Recorder - Versão Otimizada"""
    
    COLORS = {
        'bg_primary': '#0F1419',
        'bg_secondary': '#1A1F2E',
        'bg_elevated': '#242B3D',
        'text_primary': '#FFFFFF',
        'text_secondary': '#A0AEC0',
        'text_tertiary': '#64748B',
        'accent_primary': '#0EA5E9',
        'accent_hover': '#38BDF8',
        'success': '#10B981',
        'danger': '#EF4444',
        'purple': '#8B5CF6',
        'orange': '#F97316',
        'yellow': '#F59E0B',
        'border': '#2D3748',
        'divider': '#1E293B'
    }
    
    CONFIG_FILE = 'autoclicker_config.json'
    MACRO_FILE = 'macro_recording.json'
    
    def __init__(self):
        # Auto Clicker vars
        self.mouse = MouseController()
        self.keyboard_ctrl = KeyboardController()
        self.active = False
        self.clicking = False
        self.click_count = 0
        self.start_time = None
        self.elapsed_time = 0
        self.click_speed = 0.1
        self.click_limit = 0
        self.click_type = 'left'
        self.hotkey = 'f3'
        self.random_interval = False
        self.fixed_position = None
        
        # Macro Recorder vars
        self.mode = 'clicker'
        self.recording = False
        self.playing = False
        self.recorded_events = []
        self.recording_start_time = None
        self.max_recording_time = 300
        self.mouse_listener = None
        self.keyboard_listener = None
        
        # Loop e Auto-reprodução
        self.loop_enabled = False
        self.loop_count = 1
        self.auto_play_after_record = False
        self.current_loop_iteration = 0
        self.stop_playback_flag = False
        
        # Minimização
        self.minimize_on_record = False
        self.minimize_on_play = False
        self.was_minimized = False
        
        # Controle de hotkeys (evita duplo trigger)
        self.f3_pressed = False
        self.f4_pressed = False
        
        self.load_config()
        
        # FORÇA MODO AUTO CLICKER APÓS CARREGAR CONFIG
        self.mode = 'clicker'
        
        self.setup_gui()
        self.start_hotkey_listener()
        self.update_timer()
        
        logging.info("Auto Clicker Pro iniciado - Modo: Auto Clicker")
    
    def setup_gui(self):
        """Interface OTIMIZADA"""
        self.root = tk.Tk()
        self.root.title("Auto Clicker Pro + Macro")
        self.root.geometry("480x750")
        self.root.configure(bg=self.COLORS['bg_primary'])
        self.root.resizable(False, False)
        self.root.attributes('-topmost', True)
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        main_container = tk.Frame(
            self.root, 
            bg=self.COLORS['bg_primary'],
            padx=16,
            pady=12
        )
        main_container.pack(fill=tk.BOTH, expand=True)
        
        self.create_header(main_container)
        self.create_mode_selector(main_container)
        self.create_status_card(main_container)
        self.create_metrics_card(main_container)
        
        self.content_container = tk.Frame(main_container, bg=self.COLORS['bg_primary'])
        self.content_container.pack(fill=tk.BOTH, expand=True)
        
        self.create_clicker_panel()
        self.create_macro_panel()
        
        # SEMPRE MOSTRA PAINEL AUTO CLICKER
        self.show_clicker_panel()
    
    def show_about(self):
        """Mostra janela About"""
        about_window = tk.Toplevel(self.root)
        about_window.title("Sobre")
        about_window.geometry("350x260")
        about_window.configure(bg=self.COLORS['bg_secondary'])
        about_window.resizable(False, False)
        about_window.transient(self.root)
        about_window.grab_set()
        
        # Centraliza na tela
        about_window.update_idletasks()
        x = (about_window.winfo_screenwidth() // 2) - (350 // 2)
        y = (about_window.winfo_screenheight() // 2) - (250 // 2)
        about_window.geometry(f"350x360+{x}+{y}")
        
        container = tk.Frame(about_window, bg=self.COLORS['bg_secondary'], padx=30, pady=30)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Ícone
        icon_label = tk.Label(
            container,
            text="🖱️",
            font=("Segoe UI", 48),
            bg=self.COLORS['bg_secondary']
        )
        icon_label.pack(pady=(0, 10))
        
        # Título
        title_label = tk.Label(
            container,
            text="AUTO CLICKER PRO",
            font=("Segoe UI", 16, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_primary']
        )
        title_label.pack()
        
        # Versão
        version_label = tk.Label(
            container,
            text="Versão 2.0 - Macro Edition",
            font=("Segoe UI", 10),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        version_label.pack(pady=(5, 15))
        
        # Desenvolvedor
        dev_label = tk.Label(
            container,
            text="Desenvolvido por",
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        dev_label.pack()
        
        author_label = tk.Label(
            container,
            text="olverclock",
            font=("Segoe UI", 14, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        author_label.pack(pady=(2, 5))
        
        year_label = tk.Label(
            container,
            text="© 2024",
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        year_label.pack()
        
        # Botão fechar
        close_btn = tk.Button(
            container,
            text="Fechar",
            command=about_window.destroy,
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['accent_primary'],
            fg=self.COLORS['text_primary'],
            relief=tk.FLAT,
            cursor="hand2",
            padx=30,
            pady=8
        )
        close_btn.pack(pady=(20, 0))
    
    def create_card(self, parent, **kwargs):
        card = tk.Frame(
            parent,
            bg=self.COLORS['bg_secondary'],
            highlightbackground=self.COLORS['border'],
            highlightthickness=1,
            **kwargs
        )
        return card
    
    def create_header(self, parent):
        header = tk.Frame(parent, bg=self.COLORS['bg_primary'])
        header.pack(fill=tk.X, pady=(0, 10))
        
        # Título CLICÁVEL
        title = tk.Label(
            header,
            text="🖱️ AUTO CLICKER PRO",
            font=("Segoe UI", 16, "bold"),
            bg=self.COLORS['bg_primary'],
            fg=self.COLORS['text_primary'],
            cursor="hand2"
        )
        title.pack(side=tk.LEFT)
        title.bind("<Button-1>", lambda e: self.show_about())
        title.bind("<Enter>", lambda e: title.config(fg=self.COLORS['accent_primary']))
        title.bind("<Leave>", lambda e: title.config(fg=self.COLORS['text_primary']))
        
        self.hotkey_info = tk.Label(
            header,
            text="⌨️ F3 Start | F4 Play/Stop",
            font=("Segoe UI", 9, "bold"),
            bg=self.COLORS['bg_primary'],
            fg=self.COLORS['text_secondary']
        )
        self.hotkey_info.pack(side=tk.RIGHT)
    
    def create_mode_selector(self, parent):
        card = self.create_card(parent)
        card.pack(fill=tk.X, pady=(0, 8))
        
        inner = tk.Frame(card, bg=self.COLORS['bg_secondary'], padx=12, pady=8)
        inner.pack(fill=tk.X)
        
        label = tk.Label(
            inner,
            text="MODO:",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        label.pack(side=tk.LEFT, padx=(0, 10))
        
        self.mode_var = tk.StringVar(value=self.mode)
        
        clicker_radio = tk.Radiobutton(
            inner,
            text="🖱️ Auto Clicker",
            variable=self.mode_var,
            value='clicker',
            command=self.switch_mode,
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_primary'],
            selectcolor=self.COLORS['bg_elevated'],
            activebackground=self.COLORS['bg_secondary'],
            highlightthickness=0,
            bd=0
        )
        clicker_radio.pack(side=tk.LEFT, padx=(0, 15))
        
        macro_radio = tk.Radiobutton(
            inner,
            text="🎬 Macro Recorder",
            variable=self.mode_var,
            value='macro',
            command=self.switch_mode,
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_primary'],
            selectcolor=self.COLORS['bg_elevated'],
            activebackground=self.COLORS['bg_secondary'],
            highlightthickness=0,
            bd=0
        )
        macro_radio.pack(side=tk.LEFT)
    
    def create_status_card(self, parent):
        card = self.create_card(parent)
        card.pack(fill=tk.X, pady=(0, 8))
        
        inner = tk.Frame(card, bg=self.COLORS['bg_secondary'], padx=12, pady=10)
        inner.pack(fill=tk.BOTH)
        
        self.status_badge = tk.Frame(
            inner,
            bg=self.COLORS['danger'],
            highlightbackground=self.COLORS['danger'],
            highlightthickness=2
        )
        self.status_badge.pack()
        
        badge_inner = tk.Frame(self.status_badge, bg=self.COLORS['danger'], padx=14, pady=7)
        badge_inner.pack()
        
        self.status_icon = tk.Label(
            badge_inner,
            text="●",
            font=("Segoe UI", 12, "bold"),
            bg=self.COLORS['danger'],
            fg=self.COLORS['text_primary']
        )
        self.status_icon.pack(side=tk.LEFT, padx=(0, 6))
        
        self.status_label = tk.Label(
            badge_inner,
            text="DESATIVADO",
            font=("Segoe UI", 11, "bold"),
            bg=self.COLORS['danger'],
            fg=self.COLORS['text_primary']
        )
        self.status_label.pack(side=tk.LEFT)
    
    def create_metrics_card(self, parent):
        card = self.create_card(parent)
        card.pack(fill=tk.X, pady=(0, 8))
        
        inner = tk.Frame(card, bg=self.COLORS['bg_secondary'], padx=12, pady=12)
        inner.pack(fill=tk.BOTH)
        
        metrics_container = tk.Frame(inner, bg=self.COLORS['bg_secondary'])
        metrics_container.pack()
        
        # Métrica 1
        metric1_frame = tk.Frame(metrics_container, bg=self.COLORS['bg_elevated'], padx=20, pady=12)
        metric1_frame.pack(side=tk.LEFT, padx=(0, 8))
        
        self.metric1_value = tk.Label(
            metric1_frame,
            text="0",
            font=("Segoe UI", 24, "bold"),
            bg=self.COLORS['bg_elevated'],
            fg=self.COLORS['accent_primary']
        )
        self.metric1_value.pack()
        
        self.metric1_label = tk.Label(
            metric1_frame,
            text="Cliques",
            font=("Segoe UI", 10),
            bg=self.COLORS['bg_elevated'],
            fg=self.COLORS['text_secondary']
        )
        self.metric1_label.pack()
        
        # Métrica 2
        metric2_frame = tk.Frame(metrics_container, bg=self.COLORS['bg_elevated'], padx=20, pady=12)
        metric2_frame.pack(side=tk.LEFT, padx=(8, 0))
        
        self.metric2_value = tk.Label(
            metric2_frame,
            text="0:00:00",
            font=("Segoe UI", 24, "bold"),
            bg=self.COLORS['bg_elevated'],
            fg=self.COLORS['accent_primary']
        )
        self.metric2_value.pack()
        
        self.metric2_label = tk.Label(
            metric2_frame,
            text="Tempo",
            font=("Segoe UI", 10),
            bg=self.COLORS['bg_elevated'],
            fg=self.COLORS['text_secondary']
        )
        self.metric2_label.pack()
    
    def create_clicker_panel(self):
        """Painel Auto Clicker"""
        self.clicker_panel = tk.Frame(self.content_container, bg=self.COLORS['bg_primary'])
        
        card = self.create_card(self.clicker_panel)
        card.pack(fill=tk.BOTH, expand=True, pady=(0, 8))
        
        inner = tk.Frame(card, bg=self.COLORS['bg_secondary'], padx=12, pady=10)
        inner.pack(fill=tk.BOTH, expand=True)
        
        settings_title = tk.Label(
            inner,
            text="CONFIGURAÇÕES",
            font=("Segoe UI", 12, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_primary']
        )
        settings_title.pack(anchor=tk.W, pady=(0, 2))
        
        divider = tk.Frame(inner, bg=self.COLORS['divider'], height=1)
        divider.pack(fill=tk.X, pady=(0, 10))
        
        self.create_interval_control(inner)
        self.create_random_checkbox(inner)
        self.create_click_type_control(inner)
        self.create_limit_control(inner)
        self.create_position_info(inner)
        
        # Botões Auto Clicker
        button_frame = tk.Frame(self.clicker_panel, bg=self.COLORS['bg_primary'])
        button_frame.pack(fill=tk.X, pady=(0, 6))
        
        self.start_btn = self.create_modern_button(
            button_frame,
            text="▶ INICIAR",
            command=self.toggle_clicking,
            bg=self.COLORS['accent_primary']
        )
        self.start_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        reset_btn = self.create_modern_button(
            button_frame,
            text="🔄 RESET",
            command=self.reset_counter,
            bg=self.COLORS['accent_primary']
        )
        reset_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
        
        # Botões posição
        position_frame = tk.Frame(self.clicker_panel, bg=self.COLORS['bg_primary'])
        position_frame.pack(fill=tk.X)
        
        self.set_pos_btn = self.create_modern_button(
            position_frame,
            text="📍 Definir Posição",
            command=self.set_fixed_position,
            bg=self.COLORS['purple']
        )
        self.set_pos_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        clear_pos_btn = self.create_modern_button(
            position_frame,
            text="❌ Limpar Posição",
            command=self.clear_fixed_position,
            bg=self.COLORS['orange']
        )
        clear_pos_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
    
    def create_macro_panel(self):
        """Painel Macro OTIMIZADO - Layout em 2 colunas"""
        self.macro_panel = tk.Frame(self.content_container, bg=self.COLORS['bg_primary'])
        
        card = self.create_card(self.macro_panel)
        card.pack(fill=tk.BOTH, expand=True, pady=(0, 8))
        
        inner = tk.Frame(card, bg=self.COLORS['bg_secondary'], padx=12, pady=10)
        inner.pack(fill=tk.BOTH, expand=True)
        
        title = tk.Label(
            inner,
            text="GRAVAÇÃO DE MACRO",
            font=("Segoe UI", 12, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_primary']
        )
        title.pack(anchor=tk.W, pady=(0, 2))
        
        divider = tk.Frame(inner, bg=self.COLORS['divider'], height=1)
        divider.pack(fill=tk.X, pady=(0, 10))
        
        # === LAYOUT EM 2 COLUNAS ===
        columns_frame = tk.Frame(inner, bg=self.COLORS['bg_secondary'])
        columns_frame.pack(fill=tk.X, pady=(0, 10))
        
        # COLUNA ESQUERDA - Tempo máximo
        left_column = tk.Frame(columns_frame, bg=self.COLORS['bg_secondary'])
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        
        time_label = tk.Label(
            left_column,
            text="Tempo Máximo",
            font=("Segoe UI", 9, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        time_label.pack(anchor=tk.W, pady=(0, 4))
        
        time_input_frame = tk.Frame(left_column, bg=self.COLORS['bg_secondary'])
        time_input_frame.pack(anchor=tk.W)
        
        self.max_time_entry = tk.Entry(
            time_input_frame,
            width=6,
            font=("Segoe UI", 10),
            bg=self.COLORS['bg_elevated'],
            fg=self.COLORS['text_primary'],
            insertbackground=self.COLORS['accent_primary'],
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground=self.COLORS['border'],
            highlightcolor=self.COLORS['accent_primary']
        )
        self.max_time_entry.insert(0, str(self.max_recording_time))
        self.max_time_entry.pack(side=tk.LEFT, ipady=3)
        
        seconds_label = tk.Label(
            time_input_frame,
            text="s (máx 300)",
            font=("Segoe UI", 8),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        seconds_label.pack(side=tk.LEFT, padx=(4, 0))
        
        # COLUNA DIREITA - Opções de Janela
        right_column = tk.Frame(columns_frame, bg=self.COLORS['bg_secondary'])
        right_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(8, 0))
        
        window_label = tk.Label(
            right_column,
            text="Opções de Janela",
            font=("Segoe UI", 9, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        window_label.pack(anchor=tk.W, pady=(0, 4))
        
        # Minimizar gravação
        self.minimize_record_var = tk.BooleanVar(value=self.minimize_on_record)
        minimize_record_check = tk.Checkbutton(
            right_column,
            text="🗕 Na gravação",
            variable=self.minimize_record_var,
            command=self.toggle_minimize_record,
            font=("Segoe UI", 8),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary'],
            selectcolor=self.COLORS['bg_elevated'],
            activebackground=self.COLORS['bg_secondary'],
            highlightthickness=0,
            bd=0
        )
        minimize_record_check.pack(anchor=tk.W)
        
        # Minimizar reprodução
        self.minimize_play_var = tk.BooleanVar(value=self.minimize_on_play)
        minimize_play_check = tk.Checkbutton(
            right_column,
            text="🗕 Na reprodução",
            variable=self.minimize_play_var,
            command=self.toggle_minimize_play,
            font=("Segoe UI", 8),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary'],
            selectcolor=self.COLORS['bg_elevated'],
            activebackground=self.COLORS['bg_secondary'],
            highlightthickness=0,
            bd=0
        )
        minimize_play_check.pack(anchor=tk.W)
        
        # === OPÇÕES DE REPRODUÇÃO (mais compacto) ===
        playback_title = tk.Label(
            inner,
            text="OPÇÕES DE REPRODUÇÃO",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        playback_title.pack(anchor=tk.W, pady=(8, 6))
        
        # Auto-reproduzir
        self.auto_play_var = tk.BooleanVar(value=self.auto_play_after_record)
        auto_play_check = tk.Checkbutton(
            inner,
            text="▶️ Reproduzir automaticamente após gravar",
            variable=self.auto_play_var,
            command=self.toggle_auto_play,
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary'],
            selectcolor=self.COLORS['bg_elevated'],
            activebackground=self.COLORS['bg_secondary'],
            highlightthickness=0,
            bd=0
        )
        auto_play_check.pack(anchor=tk.W, pady=(0, 5))
        
        # Loop
        self.loop_var = tk.BooleanVar(value=self.loop_enabled)
        loop_check = tk.Checkbutton(
            inner,
            text="🔁 Ativar reprodução em LOOP",
            variable=self.loop_var,
            command=self.toggle_loop,
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary'],
            selectcolor=self.COLORS['bg_elevated'],
            activebackground=self.COLORS['bg_secondary'],
            highlightthickness=0,
            bd=0
        )
        loop_check.pack(anchor=tk.W, pady=(0, 5))
        
        # Repetições (inline)
        loop_count_frame = tk.Frame(inner, bg=self.COLORS['bg_secondary'])
        loop_count_frame.pack(anchor=tk.W, pady=(0, 8))
        
        loop_count_label = tk.Label(
            loop_count_frame,
            text="Repetições:",
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        loop_count_label.pack(side=tk.LEFT, padx=(20, 5))
        
        self.loop_count_entry = tk.Entry(
            loop_count_frame,
            width=5,
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_elevated'],
            fg=self.COLORS['text_primary'],
            insertbackground=self.COLORS['accent_primary'],
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground=self.COLORS['border'],
            highlightcolor=self.COLORS['accent_primary']
        )
        self.loop_count_entry.insert(0, str(self.loop_count))
        self.loop_count_entry.bind('<FocusOut>', self.update_loop_count)
        self.loop_count_entry.pack(side=tk.LEFT, ipady=2)
        
        loop_hint = tk.Label(
            loop_count_frame,
            text="(0 = ∞)",
            font=("Segoe UI", 8),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        loop_hint.pack(side=tk.LEFT, padx=(4, 0))
        
        # Divider
        divider2 = tk.Frame(inner, bg=self.COLORS['divider'], height=1)
        divider2.pack(fill=tk.X, pady=(8, 8))
        
        # Status (compacto)
        self.recording_info = tk.Label(
            inner,
            text="⚫ Nenhuma macro gravada",
            font=("Segoe UI", 9, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        self.recording_info.pack(anchor=tk.W, pady=(0, 3))
        
        self.events_info = tk.Label(
            inner,
            text="Eventos: 0 | Duração: 0.0s",
            font=("Segoe UI", 8),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        self.events_info.pack(anchor=tk.W, pady=(0, 3))
        
        self.loop_info = tk.Label(
            inner,
            text="",
            font=("Segoe UI", 8, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['purple']
        )
        self.loop_info.pack(anchor=tk.W)
        
        # Botões Macro (2 linhas)
        button_frame1 = tk.Frame(self.macro_panel, bg=self.COLORS['bg_primary'])
        button_frame1.pack(fill=tk.X, pady=(0, 5))
        
        self.record_btn = self.create_modern_button(
            button_frame1,
            text="🔴 GRAVAR (F3)",
            command=self.toggle_recording,
            bg=self.COLORS['danger']
        )
        self.record_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 4))
        
        self.play_btn = self.create_modern_button(
            button_frame1,
            text="▶️ PLAY/STOP (F4)",
            command=self.toggle_macro_playback,
            bg=self.COLORS['success']
        )
        self.play_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(4, 0))
        
        # Botões extras
        button_frame2 = tk.Frame(self.macro_panel, bg=self.COLORS['bg_primary'])
        button_frame2.pack(fill=tk.X)
        
        save_btn = self.create_modern_button(
            button_frame2,
            text="💾 SALVAR",
            command=self.save_macro,
            bg=self.COLORS['purple']
        )
        save_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 3))
        
        load_btn = self.create_modern_button(
            button_frame2,
            text="📂 CARREGAR",
            command=self.load_macro,
            bg=self.COLORS['orange']
        )
        load_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(3, 0))
    
    def create_interval_control(self, parent):
        container = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        container.pack(fill=tk.X, pady=(0, 10))
        
        header = tk.Frame(container, bg=self.COLORS['bg_secondary'])
        header.pack(fill=tk.X, pady=(0, 4))
        
        label = tk.Label(
            header,
            text="Velocidade",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        label.pack(side=tk.LEFT)
        
        self.interval_value_label = tk.Label(
            header,
            text=f"{self.click_speed:.2f}s",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['accent_primary']
        )
        self.interval_value_label.pack(side=tk.RIGHT)
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Modern.Horizontal.TScale",
            background=self.COLORS['bg_secondary'],
            troughcolor=self.COLORS['bg_elevated'],
            bordercolor=self.COLORS['border'],
            lightcolor=self.COLORS['accent_primary'],
            darkcolor=self.COLORS['accent_primary']
        )
        
        self.interval_slider = ttk.Scale(
            container,
            from_=0.01,
            to=2.0,
            value=self.click_speed,
            orient="horizontal",
            style="Modern.Horizontal.TScale",
            command=self.on_interval_change
        )
        self.interval_slider.pack(fill=tk.X)
    
    def create_random_checkbox(self, parent):
        container = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        container.pack(fill=tk.X, pady=(0, 10))
        
        self.random_var = tk.BooleanVar(value=self.random_interval)
        
        checkbox = tk.Checkbutton(
            container,
            text="☑ Intervalo Aleatório (±30%)",
            variable=self.random_var,
            command=self.toggle_random,
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary'],
            selectcolor=self.COLORS['bg_elevated'],
            activebackground=self.COLORS['bg_secondary'],
            highlightthickness=0,
            bd=0
        )
        checkbox.pack(anchor=tk.W)
    
    def create_click_type_control(self, parent):
        container = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        container.pack(fill=tk.X, pady=(0, 10))
        
        label = tk.Label(
            container,
            text="Tipo de Clique",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        label.pack(anchor=tk.W, pady=(0, 4))
        
        self.click_type_var = tk.StringVar(value=self.click_type)
        
        radio_frame = tk.Frame(container, bg=self.COLORS['bg_secondary'])
        radio_frame.pack(anchor=tk.W)
        
        for text, value in [("Esquerdo", "left"), ("Direito", "right"), ("Duplo", "double")]:
            radio = tk.Radiobutton(
                radio_frame,
                text=text,
                variable=self.click_type_var,
                value=value,
                command=self.set_click_type,
                font=("Segoe UI", 9),
                bg=self.COLORS['bg_secondary'],
                fg=self.COLORS['text_secondary'],
                selectcolor=self.COLORS['bg_elevated'],
                activebackground=self.COLORS['bg_secondary'],
                highlightthickness=0,
                bd=0
            )
            radio.pack(side=tk.LEFT, padx=(0, 10))
    
    def create_limit_control(self, parent):
        container = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        container.pack(fill=tk.X, pady=(0, 10))
        
        label = tk.Label(
            container,
            text="Limite de Cliques",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        label.pack(anchor=tk.W, pady=(0, 4))
        
        entry_frame = tk.Frame(container, bg=self.COLORS['bg_secondary'])
        entry_frame.pack(anchor=tk.W)
        
        self.limit_entry = tk.Entry(
            entry_frame,
            width=10,
            font=("Segoe UI", 10),
            bg=self.COLORS['bg_elevated'],
            fg=self.COLORS['text_primary'],
            insertbackground=self.COLORS['accent_primary'],
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground=self.COLORS['border'],
            highlightcolor=self.COLORS['accent_primary']
        )
        self.limit_entry.insert(0, str(self.click_limit))
        self.limit_entry.bind('<FocusOut>', self.set_click_limit)
        self.limit_entry.pack(side=tk.LEFT, ipady=3)
        
        hint = tk.Label(
            entry_frame,
            text="(0 = ilimitado)",
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        hint.pack(side=tk.LEFT, padx=(6, 0))
    
    def create_position_info(self, parent):
        container = tk.Frame(parent, bg=self.COLORS['bg_secondary'])
        container.pack(fill=tk.X, pady=(0, 0))
        
        label = tk.Label(
            container,
            text="Posição do Clique",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_secondary']
        )
        label.pack(anchor=tk.W, pady=(0, 4))
        
        self.position_label = tk.Label(
            container,
            text="📍 Seguindo cursor",
            font=("Segoe UI", 9),
            bg=self.COLORS['bg_secondary'],
            fg=self.COLORS['text_tertiary']
        )
        self.position_label.pack(anchor=tk.W)
    
    def create_modern_button(self, parent, text, command, bg):
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 9, "bold"),
            bg=bg,
            fg=self.COLORS['text_primary'],
            activebackground=self.lighten_color(bg),
            relief=tk.FLAT,
            cursor="hand2",
            highlightthickness=0,
            bd=0,
            padx=6,
            pady=8
        )
        
        btn.bind('<Enter>', lambda e: btn.config(bg=self.lighten_color(bg)))
        btn.bind('<Leave>', lambda e: btn.config(bg=bg))
        
        return btn
    
    def lighten_color(self, hex_color):
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        r = min(255, int(r * 1.15))
        g = min(255, int(g * 1.15))
        b = min(255, int(b * 1.15))
        return f'#{r:02x}{g:02x}{b:02x}'
    
    # ==================== WINDOW MANAGEMENT ====================
    
    def minimize_window(self):
        try:
            self.root.iconify()
            self.was_minimized = True
            logging.info("Janela minimizada")
        except Exception as e:
            logging.error(f"Erro: {e}")
    
    def restore_window(self):
        try:
            self.root.deiconify()
            self.root.lift()
            self.root.focus_force()
            self.was_minimized = False
            logging.info("Janela restaurada")
        except Exception as e:
            logging.error(f"Erro: {e}")
    
    def toggle_minimize_record(self):
        self.minimize_on_record = self.minimize_record_var.get()
        logging.info(f"Minimizar na gravação: {self.minimize_on_record}")
    
    def toggle_minimize_play(self):
        self.minimize_on_play = self.minimize_play_var.get()
        logging.info(f"Minimizar na reprodução: {self.minimize_on_play}")
    
    # ==================== MODE SWITCHING ====================
    
    def switch_mode(self):
        self.mode = self.mode_var.get()
        
        if self.mode == 'clicker':
            self.show_clicker_panel()
        else:
            self.show_macro_panel()
        
        logging.info(f"Modo: {self.mode}")
    
    def show_clicker_panel(self):
        self.macro_panel.pack_forget()
        self.clicker_panel.pack(fill=tk.BOTH, expand=True)
        
        self.metric1_label.config(text="Cliques")
        self.metric2_label.config(text="Tempo Ativo")
        self.hotkey_info.config(text="⌨️ F3 para Iniciar/Parar")
        
        self.update_status_clicker()
    
    def show_macro_panel(self):
        self.clicker_panel.pack_forget()
        self.macro_panel.pack(fill=tk.BOTH, expand=True)
        
        self.metric1_label.config(text="Eventos")
        self.metric2_label.config(text="Duração")
        self.hotkey_info.config(text="⌨️ F3 Gravar | F4 Play/Stop")
        
        self.update_status_macro()
        self.update_macro_metrics()
    
    # ==================== AUTO CLICKER ====================
    
    def toggle_clicking(self):
        try:
            self.active = not self.active
            
            if self.active:
                self.status_badge.config(bg=self.COLORS['success'])
                self.status_icon.config(bg=self.COLORS['success'])
                self.status_label.config(text="ATIVADO", bg=self.COLORS['success'])
                self.start_btn.config(text="⏸ PAUSAR", bg=self.COLORS['danger'])
                
                if self.start_time is None:
                    self.start_time = time.time()
                else:
                    self.start_time = time.time() - self.elapsed_time
                
                if not self.clicking:
                    self.start_clicking()
            else:
                self.status_badge.config(bg=self.COLORS['danger'])
                self.status_icon.config(bg=self.COLORS['danger'])
                self.status_label.config(text="DESATIVADO", bg=self.COLORS['danger'])
                self.start_btn.config(text="▶ INICIAR", bg=self.COLORS['accent_primary'])
                
                if self.start_time:
                    self.elapsed_time = time.time() - self.start_time
            
            logging.info(f"Auto Clicker {'ativado' if self.active else 'desativado'}")
        except Exception as e:
            logging.error(f"Erro: {e}")
    
    def start_clicking(self):
        self.clicking = True
        
        def click_loop():
            try:
                while self.clicking:
                    if self.active:
                        if self.click_limit > 0 and self.click_count >= self.click_limit:
                            self.root.after(0, self.toggle_clicking)
                            self.root.after(0, lambda: messagebox.showinfo(
                                "Limite", f"✓ {self.click_limit} cliques!"
                            ))
                            break
                        
                        if self.fixed_position:
                            self.mouse.position = self.fixed_position
                        
                        if self.click_type == 'double':
                            self.mouse.click(Button.left, 2)
                        elif self.click_type == 'right':
                            self.mouse.click(Button.right, 1)
                        else:
                            self.mouse.click(Button.left, 1)
                        
                        self.click_count += 1
                        self.root.after(0, self.update_click_display)
                        
                        interval = self.click_speed
                        if self.random_interval:
                            variation = self.click_speed * 0.3
                            interval = random.uniform(
                                self.click_speed - variation,
                                self.click_speed + variation
                            )
                        
                        time.sleep(interval)
                    else:
                        self.clicking = False
            except Exception as e:
                logging.error(f"Erro: {e}")
                self.clicking = False
        
        threading.Thread(target=click_loop, daemon=True).start()
    
    def update_click_display(self):
        self.metric1_value.config(text=str(self.click_count))
    
    def update_status_clicker(self):
        if self.active:
            self.status_badge.config(bg=self.COLORS['success'])
            self.status_icon.config(bg=self.COLORS['success'])
            self.status_label.config(text="ATIVADO", bg=self.COLORS['success'])
        else:
            self.status_badge.config(bg=self.COLORS['danger'])
            self.status_icon.config(bg=self.COLORS['danger'])
            self.status_label.config(text="DESATIVADO", bg=self.COLORS['danger'])
    
    def on_interval_change(self, value):
        self.click_speed = float(value)
        self.interval_value_label.config(text=f"{self.click_speed:.2f}s")
    
    def toggle_random(self):
        self.random_interval = self.random_var.get()
    
    def set_click_type(self):
        self.click_type = self.click_type_var.get()
    
    def set_click_limit(self, event=None):
        try:
            value = self.limit_entry.get()
            self.click_limit = int(value) if value else 0
        except ValueError:
            messagebox.showerror("Erro", "Número inválido")
            self.limit_entry.delete(0, tk.END)
            self.limit_entry.insert(0, str(self.click_limit))
    
    def set_fixed_position(self):
        def countdown():
            for i in range(3, 0, -1):
                self.root.after(0, lambda n=i: self.set_pos_btn.config(text=f"⏱️ {n}..."))
                time.sleep(1)
            
            self.fixed_position = self.mouse.position
            self.root.after(0, lambda: self.set_pos_btn.config(text="📍 Definir Posição"))
            self.root.after(0, lambda: self.position_label.config(
                text=f"📍 Fixa: X={self.fixed_position[0]}, Y={self.fixed_position[1]}"
            ))
        
        threading.Thread(target=countdown, daemon=True).start()
    
    def clear_fixed_position(self):
        self.fixed_position = None
        self.position_label.config(text="📍 Seguindo cursor")
    
    def reset_counter(self):
        self.click_count = 0
        self.start_time = None
        self.elapsed_time = 0
        self.metric1_value.config(text="0")
        self.metric2_value.config(text="0:00:00")
    
    # ==================== MACRO RECORDER ====================
    
    def toggle_auto_play(self):
        self.auto_play_after_record = self.auto_play_var.get()
        logging.info(f"Auto-reprodução: {self.auto_play_after_record}")
    
    def toggle_loop(self):
        self.loop_enabled = self.loop_var.get()
        logging.info(f"Loop: {self.loop_enabled}")
    
    def update_loop_count(self, event=None):
        try:
            value = self.loop_count_entry.get()
            self.loop_count = int(value) if value else 0
            logging.info(f"Loop count: {self.loop_count}")
        except ValueError:
            messagebox.showerror("Erro", "Número inválido")
            self.loop_count_entry.delete(0, tk.END)
            self.loop_count_entry.insert(0, str(self.loop_count))
    
    def toggle_recording(self):
        if self.recording:
            self.stop_recording()
        else:
            self.start_recording()
    
    # === NOVO: TOGGLE MACRO PLAYBACK (F4 para play/stop) ===
    def toggle_macro_playback(self):
        """F4 agora funciona como TOGGLE (play/stop) - GLOBAL"""
        if self.playing:
            # Se está reproduzindo: PARA
            self.stop_macro_playback()
            logging.info("Toggle: Parou reprodução via F4")
        else:
            # Se não está reproduzindo: INICIA
            self.play_macro()
            logging.info("Toggle: Iniciou reprodução via F4")
    
    def start_recording(self):
        try:
            try:
                self.max_recording_time = int(self.max_time_entry.get())
                if self.max_recording_time > 300:
                    self.max_recording_time = 300
                    self.max_time_entry.delete(0, tk.END)
                    self.max_time_entry.insert(0, "300")
            except:
                self.max_recording_time = 300
            
            self.recording = True
            self.recorded_events = []
            self.recording_start_time = time.time()
            
            self.status_badge.config(bg=self.COLORS['danger'])
            self.status_icon.config(bg=self.COLORS['danger'])
            self.status_label.config(text="🔴 GRAVANDO", bg=self.COLORS['danger'])
            self.record_btn.config(text="⏹️ PARAR (F3)", bg=self.COLORS['yellow'])
            self.recording_info.config(text="🔴 Gravando... F3 para parar", fg=self.COLORS['danger'])
            
            self.start_event_listeners()
            threading.Thread(target=self.auto_stop_recording, daemon=True).start()
            
            if self.minimize_on_record:
                self.root.after(500, self.minimize_window)
            
            logging.info("Gravação iniciada")
        except Exception as e:
            logging.error(f"Erro: {e}")
            messagebox.showerror("Erro", str(e))
    
    def stop_recording(self):
        if not self.recording:
            return
        
        self.recording = False
        self.stop_event_listeners()
        
        if self.minimize_on_record and self.was_minimized:
            self.root.after(0, self.restore_window)
        
        duration = time.time() - self.recording_start_time
        
        self.status_badge.config(bg=self.COLORS['success'])
        self.status_icon.config(bg=self.COLORS['success'])
        self.status_label.config(text="✓ MACRO GRAVADA", bg=self.COLORS['success'])
        self.record_btn.config(text="🔴 GRAVAR (F3)", bg=self.COLORS['danger'])
        self.recording_info.config(
            text=f"✓ Macro gravada ({duration:.1f}s)", 
            fg=self.COLORS['success']
        )
        
        self.update_macro_metrics()
        
        logging.info(f"Gravação: {len(self.recorded_events)} eventos em {duration:.1f}s")
        
        if self.auto_play_after_record:
            self.root.after(500, self.play_macro)
        else:
            self.root.after(500, self.ask_to_play_macro)
    
    def auto_stop_recording(self):
        start = time.time()
        while self.recording:
            if time.time() - start >= self.max_recording_time:
                self.root.after(0, self.stop_recording)
                self.root.after(0, lambda: messagebox.showinfo(
                    "Tempo Esgotado",
                    f"Gravação parada após {self.max_recording_time}s"
                ))
                break
            time.sleep(0.5)
    
    def start_event_listeners(self):
        self.mouse_listener = MouseListener(
            on_move=self.on_mouse_move,
            on_click=self.on_mouse_click
        )
        self.mouse_listener.start()
        
        self.keyboard_listener = KeyboardListener(
            on_press=self.on_key_press
        )
        self.keyboard_listener.start()
    
    def stop_event_listeners(self):
        if self.mouse_listener:
            self.mouse_listener.stop()
            self.mouse_listener = None
        
        if self.keyboard_listener:
            self.keyboard_listener.stop()
            self.keyboard_listener = None
    
    def on_mouse_move(self, x, y):
        if not self.recording:
            return
        
        timestamp = time.time() - self.recording_start_time
        self.recorded_events.append({
            'type': 'mouse_move',
            'time': timestamp,
            'x': x,
            'y': y
        })
    
    def on_mouse_click(self, x, y, button, pressed):
        if not self.recording:
            return
        
        timestamp = time.time() - self.recording_start_time
        self.recorded_events.append({
            'type': 'mouse_click',
            'time': timestamp,
            'x': x,
            'y': y,
            'button': str(button),
            'pressed': pressed
        })
    
    def on_key_press(self, key):
        if not self.recording:
            return
        
        try:
            if hasattr(key, 'name'):
                if key.name in ['f3', 'f4']:
                    return
        except:
            pass
        
        timestamp = time.time() - self.recording_start_time
        
        try:
            if hasattr(key, 'char') and key.char:
                key_str = key.char
            elif hasattr(key, 'name'):
                key_str = key.name
            else:
                key_str = str(key)
        except:
            key_str = str(key)
        
        self.recorded_events.append({
            'type': 'key_press',
            'time': timestamp,
            'key': key_str
        })
    
    def play_macro(self):
        if not self.recorded_events:
            if self.mode == 'macro':
                messagebox.showwarning("Aviso", "Nenhuma macro gravada!")
            return
        
        if self.playing:
            # Já está reproduzindo, não faz nada
            logging.info("Play ignorado - já está reproduzindo")
            return
        
        self.update_loop_count()
        
        self.playing = True
        self.stop_playback_flag = False
        self.current_loop_iteration = 0
        
        self.status_badge.config(bg=self.COLORS['purple'])
        self.status_icon.config(bg=self.COLORS['purple'])
        self.status_label.config(text="▶️ REPRODUZINDO", bg=self.COLORS['purple'])
        self.play_btn.config(text="⏹️ PARAR (F4)", bg=self.COLORS['danger'])
        self.record_btn.config(state=tk.DISABLED)
        
        if self.minimize_on_play:
            self.root.after(500, self.minimize_window)
        
        threading.Thread(target=self.replay_with_loop, daemon=True).start()
        
        logging.info(f"Reprodução iniciada - Loop: {self.loop_enabled}, Count: {self.loop_count}")
    
    def replay_with_loop(self):
        try:
            if not self.loop_enabled:
                self.current_loop_iteration = 1
                self.root.after(0, lambda: self.loop_info.config(text="🔄 Reprodução única"))
                self.replay_events_once()
            else:
                if self.loop_count == 0:
                    iteration = 1
                    while self.playing and not self.stop_playback_flag:
                        self.current_loop_iteration = iteration
                        self.root.after(0, lambda i=iteration: self.loop_info.config(
                            text=f"🔄 Loop ∞ - Exec #{i}"
                        ))
                        self.replay_events_once()
                        iteration += 1
                        time.sleep(0.5)
                else:
                    for iteration in range(1, self.loop_count + 1):
                        if not self.playing or self.stop_playback_flag:
                            break
                        
                        self.current_loop_iteration = iteration
                        self.root.after(0, lambda i=iteration, t=self.loop_count: self.loop_info.config(
                            text=f"🔄 Loop {i}/{t}"
                        ))
                        self.replay_events_once()
                        
                        if iteration < self.loop_count:
                            time.sleep(0.5)
            
            self.root.after(0, self.finish_playback)
            
        except Exception as e:
            logging.error(f"Erro: {e}")
            self.root.after(0, self.finish_playback)
    
    def replay_events_once(self):
        try:
            last_time = 0
            
            for event in self.recorded_events:
                if not self.playing or self.stop_playback_flag:
                    break
                
                wait_time = event['time'] - last_time
                if wait_time > 0:
                    time.sleep(wait_time)
                last_time = event['time']
                
                if event['type'] == 'mouse_move':
                    self.mouse.position = (event['x'], event['y'])
                
                elif event['type'] == 'mouse_click':
                    self.mouse.position = (event['x'], event['y'])
                    
                    if 'left' in event['button'].lower():
                        button = Button.left
                    elif 'right' in event['button'].lower():
                        button = Button.right
                    else:
                        button = Button.left
                    
                    if event['pressed']:
                        self.mouse.press(button)
                    else:
                        self.mouse.release(button)
                
                elif event['type'] == 'key_press':
                    try:
                        key_str = event['key']
                        
                        special_keys = {
                            'space': Key.space,
                            'enter': Key.enter,
                            'tab': Key.tab,
                            'backspace': Key.backspace,
                            'shift': Key.shift,
                            'ctrl': Key.ctrl,
                            'alt': Key.alt
                        }
                        
                        if key_str in special_keys:
                            self.keyboard_ctrl.press(special_keys[key_str])
                            self.keyboard_ctrl.release(special_keys[key_str])
                        else:
                            self.keyboard_ctrl.type(key_str)
                    except Exception as e:
                        logging.warning(f"Erro tecla {event['key']}: {e}")
            
        except Exception as e:
            logging.error(f"Erro reprodução: {e}")
    
    def stop_macro_playback(self):
        """Para reprodução e restaura janela se necessário - FUNCIONA GLOBALMENTE"""
        if not self.playing:
            logging.info("Stop ignorado - não está reproduzindo")
            return
        
        self.stop_playback_flag = True
        self.playing = False
        
        # Restaura janela se foi minimizada
        if self.was_minimized:
            self.root.after(0, self.restore_window)
        
        # Atualiza UI imediatamente
        self.root.after(0, self.finish_playback)
        
        logging.info("Reprodução parada pelo usuário (F4) - GLOBAL")
    
    def finish_playback(self):
        """Finaliza reprodução"""
        self.playing = False
        self.stop_playback_flag = False
        
        # Restaura janela se foi minimizada
        if self.minimize_on_play and self.was_minimized:
            self.restore_window()
        
        self.status_badge.config(bg=self.COLORS['success'])
        self.status_icon.config(bg=self.COLORS['success'])
        self.status_label.config(text="✓ CONCLUÍDA", bg=self.COLORS['success'])
        self.play_btn.config(text="▶️ PLAY/STOP (F4)", bg=self.COLORS['success'])
        self.record_btn.config(state=tk.NORMAL)
        self.loop_info.config(text="")
        
        logging.info("Reprodução concluída")
    
    def ask_to_play_macro(self):
        if self.auto_play_after_record:
            return
        
        result = messagebox.askyesno(
            "Macro Gravada",
            f"Macro com {len(self.recorded_events)} eventos!\n\nReproduzir agora?"
        )
        
        if result:
            self.play_macro()
    
    def update_status_macro(self):
        if self.recording:
            self.status_badge.config(bg=self.COLORS['danger'])
            self.status_icon.config(bg=self.COLORS['danger'])
            self.status_label.config(text="🔴 GRAVANDO", bg=self.COLORS['danger'])
        elif self.playing:
            self.status_badge.config(bg=self.COLORS['purple'])
            self.status_icon.config(bg=self.COLORS['purple'])
            self.status_label.config(text="▶️ REPRODUZINDO", bg=self.COLORS['purple'])
        elif self.recorded_events:
            self.status_badge.config(bg=self.COLORS['success'])
            self.status_icon.config(bg=self.COLORS['success'])
            self.status_label.config(text="✓ MACRO PRONTA", bg=self.COLORS['success'])
        else:
            self.status_badge.config(bg=self.COLORS['danger'])
            self.status_icon.config(bg=self.COLORS['danger'])
            self.status_label.config(text="SEM MACRO", bg=self.COLORS['danger'])
    
    def update_macro_metrics(self):
        num_events = len(self.recorded_events)
        
        if self.recorded_events:
            duration = self.recorded_events[-1]['time']
        else:
            duration = 0
        
        self.metric1_value.config(text=str(num_events))
        self.metric2_value.config(text=f"{duration:.1f}s")
        
        self.events_info.config(text=f"Eventos: {num_events} | Duração: {duration:.1f}s")
    
    def save_macro(self):
        if not self.recorded_events:
            messagebox.showwarning("Aviso", "Nenhuma macro para salvar!")
            return
        
        try:
            with open(self.MACRO_FILE, 'w') as f:
                json.dump({
                    'events': self.recorded_events,
                    'timestamp': datetime.now().isoformat(),
                    'loop_enabled': self.loop_enabled,
                    'loop_count': self.loop_count
                }, f, indent=2)
            
            messagebox.showinfo("Sucesso", f"Macro salva em {self.MACRO_FILE}")
            logging.info("Macro salva")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")
            logging.error(f"Erro: {e}")
    
    def load_macro(self):
        if not os.path.exists(self.MACRO_FILE):
            messagebox.showwarning("Aviso", "Nenhuma macro salva!")
            return
        
        try:
            with open(self.MACRO_FILE, 'r') as f:
                data = json.load(f)
                self.recorded_events = data['events']
                
                if 'loop_enabled' in data:
                    self.loop_enabled = data['loop_enabled']
                    self.loop_var.set(self.loop_enabled)
                
                if 'loop_count' in data:
                    self.loop_count = data['loop_count']
                    self.loop_count_entry.delete(0, tk.END)
                    self.loop_count_entry.insert(0, str(self.loop_count))
            
            self.update_macro_metrics()
            self.update_status_macro()
            self.recording_info.config(
                text=f"✓ Macro carregada: {len(self.recorded_events)} eventos",
                fg=self.COLORS['success']
            )
            
            messagebox.showinfo("Sucesso", "Macro carregada!")
            logging.info("Macro carregada")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")
            logging.error(f"Erro: {e}")
    
    # ==================== HOTKEYS GLOBAIS ====================
    
    def start_hotkey_listener(self):
        """Listener GLOBAL usando callbacks - FUNCIONA MESMO MINIMIZADO"""
        
        def on_f3_press(e):
            """Callback para F3 - GLOBAL"""
            if self.f3_pressed:
                return
            
            self.f3_pressed = True
            
            try:
                if self.mode == 'clicker':
                    logging.info("F3 pressionado (global) - Auto Clicker")
                    self.root.after(0, self.toggle_clicking)
                elif self.mode == 'macro':
                    logging.info("F3 pressionado (global) - Macro Record")
                    self.root.after(0, self.toggle_recording)
            except Exception as ex:
                logging.error(f"Erro F3: {ex}")
        
        def on_f3_release(e):
            """Callback para release F3"""
            self.f3_pressed = False
        
        def on_f4_press(e):
            """Callback para F4 - GLOBAL"""
            if self.f4_pressed:
                return
            
            self.f4_pressed = True
            
            try:
                if self.mode == 'macro':
                    logging.info(f"F4 pressionado (global) - Playing={self.playing}")
                    self.root.after(0, self.toggle_macro_playback)
            except Exception as ex:
                logging.error(f"Erro F4: {ex}")
        
        def on_f4_release(e):
            """Callback para release F4"""
            self.f4_pressed = False
        
        # Registra hotkeys GLOBAIS com callbacks
        try:
            keyboard.on_press_key('f3', on_f3_press)
            keyboard.on_release_key('f3', on_f3_release)
            keyboard.on_press_key('f4', on_f4_press)
            keyboard.on_release_key('f4', on_f4_release)
            logging.info("Hotkeys globais F3/F4 registrados com sucesso")
        except Exception as e:
            logging.error(f"Erro ao registrar hotkeys: {e}")
    
    # ==================== TIMER ====================
    
    def update_timer(self):
        if self.mode == 'clicker':
            if self.active and self.start_time:
                elapsed = time.time() - self.start_time
                hours = int(elapsed // 3600)
                minutes = int((elapsed % 3600) // 60)
                seconds = int(elapsed % 60)
                self.metric2_value.config(text=f"{hours}:{minutes:02d}:{seconds:02d}")
        elif self.mode == 'macro':
            if self.recording and self.recording_start_time:
                elapsed = time.time() - self.recording_start_time
                remaining = self.max_recording_time - elapsed
                if remaining < 0:
                    remaining = 0
                self.metric2_value.config(text=f"{remaining:.1f}s")
        
        self.root.after(100, self.update_timer)
    
    # ==================== CONFIG ====================
    
    def save_config(self):
        try:
            config = {
                'click_speed': self.click_speed,
                'click_limit': self.click_limit,
                'click_type': self.click_type,
                'hotkey': self.hotkey,
                'random_interval': self.random_interval,
                'fixed_position': self.fixed_position,
                'max_recording_time': self.max_recording_time,
                'loop_enabled': self.loop_enabled,
                'loop_count': self.loop_count,
                'auto_play_after_record': self.auto_play_after_record,
                'minimize_on_record': self.minimize_on_record,
                'minimize_on_play': self.minimize_on_play
            }
            with open(self.CONFIG_FILE, 'w') as f:
                json.dump(config, f, indent=4)
        except Exception as e:
            logging.error(f"Erro: {e}")
    
    def load_config(self):
        try:
            if os.path.exists(self.CONFIG_FILE):
                with open(self.CONFIG_FILE, 'r') as f:
                    config = json.load(f)
                self.click_speed = config.get('click_speed', 0.1)
                self.click_limit = config.get('click_limit', 0)
                self.click_type = config.get('click_type', 'left')
                self.random_interval = config.get('random_interval', False)
                self.fixed_position = config.get('fixed_position', None)
                self.max_recording_time = config.get('max_recording_time', 300)
                self.loop_enabled = config.get('loop_enabled', False)
                self.loop_count = config.get('loop_count', 1)
                self.auto_play_after_record = config.get('auto_play_after_record', False)
                self.minimize_on_record = config.get('minimize_on_record', False)
                self.minimize_on_play = config.get('minimize_on_play', False)
        except Exception as e:
            logging.error(f"Erro: {e}")
    
    def on_closing(self):
        self.save_config()
        self.active = False
        self.clicking = False
        self.recording = False
        self.playing = False
        self.stop_event_listeners()
        
        # Remove hotkeys globais
        try:
            keyboard.unhook_all()
        except:
            pass
        
        self.root.destroy()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = ModernAutoClicker()
    app.run()