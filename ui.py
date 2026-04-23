import threading
from collections import deque
import tkinter as tk
from tkinter import ttk

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from network import get_speed

class App:
    def __init__(self, root):
        self.root = root
        root.configure(bg="#121417")
        self.root.title("Monitor de Rede")
        self.root.geometry("760x660")
        self.root.minsize(680, 520)
        self.root.configure(bg="#eef2f6")

        self.style = ttk.Style()
        self.style.theme_use("clam")
        # Fundo geral
        self.style.configure("App.TFrame", background="#121417")

        # Cards
        self.style.configure("Card.TFrame", background="#1e2228")

        # Título principal
        self.style.configure(
            "Title.TLabel",
            background="#121417",
            foreground="#e6edf3",
            font=("Segoe UI", 19, "bold")
        )

        # Subtítulo
        self.style.configure(
            "Subtitle.TLabel",
            background="#121417",
            foreground="#8b949e",
            font=("Segoe UI", 10)
        )

        # Nome da métrica (ex: Ping, IP)
        self.style.configure(
            "MetricName.TLabel",
            background="#1e2228",
            foreground="#9aa4af",
            font=("Segoe UI", 9)
        )

        # Valor da métrica
        self.style.configure(
            "MetricValue.TLabel",
            background="#1e2228",
            foreground="#f0f6fc",
            font=("Segoe UI", 12, "bold")
        )

        # Botão principal
        self.style.configure(
            "Accent.TButton",
            background="#2f81f7",
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=(14, 8)
        )

        # Hover (opcional, mas melhora muito)
        self.style.map(
            "Accent.TButton",
            background=[("active", "#1f6feb"), ("disabled", "#30363d")],
            foreground=[("disabled", "#6e7681")]
        )

        self.ping_history = deque(maxlen=20)
        self.max_ylim = 150

        outer = ttk.Frame(root, style="App.TFrame", padding=20)
        outer.pack(fill="both", expand=True)

        header = ttk.Frame(outer, style="App.TFrame")
        header.pack(fill="x", pady=(0, 14))

        ttk.Label(header, text="Monitor de Rede", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Acompanhe IP, ping e velocidade em uma interface mais limpa.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(4, 0))

        summary_card = ttk.Frame(outer, style="Card.TFrame", padding=16)
        summary_card.pack(fill="x", pady=(0, 14))

        summary_card.columnconfigure(0, weight=1)
        summary_card.columnconfigure(1, weight=1)

        self.ip_label = ttk.Label(summary_card, text="IP: --", style="MetricValue.TLabel")
        self.ip_label.grid(row=0, column=0, sticky="w", padx=(0, 12), pady=(0, 6))

        self.location_label = ttk.Label(summary_card, text="Localização: --", style="MetricValue.TLabel")
        self.location_label.grid(row=1, column=0, sticky="w", padx=(0, 12), pady=(0, 6))

        self.ping_label = ttk.Label(summary_card, text="Ping: --", style="MetricValue.TLabel")
        self.ping_label.grid(row=0, column=1, sticky="w", pady=(0, 6))

        self.status_badge = tk.Label(
            summary_card,
            text="Status: --",
            bg="#e9edf3",
            fg="#142033",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=4,
            relief="flat",
        )
        self.status_badge.grid(row=1, column=1, sticky="w", pady=(0, 6))

        graph_card = ttk.Frame(outer, style="Card.TFrame", padding=12)
        graph_card.pack(fill="both", expand=True, pady=(0, 14))

        self.figure, self.ax = plt.subplots(figsize=(6.8, 2.8), dpi=100)
        self.figure.patch.set_facecolor("#ffffff")
        self.ax.set_facecolor("#f8fafc")
        self.ax.grid(True, alpha=0.18, linewidth=0.8)
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.ax.spines["left"].set_color("#c8d0d9")
        self.ax.spines["bottom"].set_color("#c8d0d9")
        self.ax.tick_params(colors="#5f6b7a")
        self.ax.set_title("Ping (ms)", fontsize=11, color="#142033", pad=10)
        self.ax.set_xlabel("Últimas 20 medições (mais antigo → mais recente)", fontsize=9, color="#5f6b7a", labelpad=8)
        self.ax.set_xlim(0, 19)
        self.ax.set_ylim(0, self.max_ylim)
        self.ax.set_xticks([0, 4, 9, 14, 19])
        self.ax.set_xticklabels(["1", "5", "10", "15", "20"])

        self.line, = self.ax.plot([], [], color="#2f80ed", linewidth=2.2, marker="o", markersize=4)

        self.canvas = FigureCanvasTkAgg(self.figure, master=graph_card)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack(fill="both", expand=True)

        footer = ttk.Frame(outer, style="App.TFrame")
        footer.pack(fill="x")

        self.speed_button = ttk.Button(
            footer,
            text="Testar Velocidade",
            command=self.on_speed,
            style="Accent.TButton",
        )
        self.speed_button.pack(side="left")

        self.speed_label = ttk.Label(footer, text="Velocidade: --", style="Subtitle.TLabel")
        self.speed_label.pack(side="left", padx=12)

    def on_speed(self):
        self.speed_button.config(state="disabled")
        self.speed_label.config(text="Velocidade: Testando...")
        threading.Thread(target=self.run_speed_test, daemon=True).start()

    def run_speed_test(self):
        result = get_speed()
        self.root.after(0, lambda: self.finish_speed_test(result))

    def finish_speed_test(self, result):
        if result:
            text = f"↓ {result['download']} Mbps | ↑ {result['upload']} Mbps"
        else:
            text = "Erro no teste"

        self.speed_label.config(text=f"Velocidade: {text}")
        self.speed_button.config(state="normal")

    def _set_status_badge(self, online):
        if online:
            self.status_badge.config(text="Status: Online", bg="#d9f8e6", fg="#0f7a3a")
        else:
            self.status_badge.config(text="Status: Offline", bg="#ffe2e2", fg="#b42318")

    def update_ui(self, data):
        if not data:
            return
        
        ip = data.get("ip_info") or {}
        ping = data.get("ping") if data.get("ping", -1) > 0 else 0

        self.ip_label.config(text=f"IP: {ip.get('ip', '--')}")
        self.location_label.config(
            text=f"Localização: {ip.get('cidade', '--')} - {ip.get('regiao', '--')}"
        )
        self.ping_label.config(text=f"Ping: {data.get('ping', '--')} ms")

        self._set_status_badge(bool(data.get("online")))

        self.ping_history.append(ping)

        x_values = list(range(len(self.ping_history)))
        self.line.set_xdata(x_values)
        self.line.set_ydata(list(self.ping_history))

        current_max = max(self.ping_history) if self.ping_history else 0

        if current_max > self.max_ylim:
            self.max_ylim = current_max + 10
            self.ax.set_ylim(0, self.max_ylim)
        elif current_max < self.max_ylim - 50:
            self.max_ylim -= 2
            self.ax.set_ylim(0, self.max_ylim)

        self.ax.set_xlim(0, 19)
        self.canvas.draw_idle()