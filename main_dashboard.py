import os
import time
import yaml
from rich.console import Console
from rich.layout import Layout
from rich.panel import Panel
from rich.live import Live
from rich.table import Table
from rich.markdown import Markdown
from rich.align import Align

# Importar módulos propios
import mod1_brain as brain
import mod2_validator as validator
import mod3_rpa as rpa
import mod4_judge as judge

console = Console()

def make_layout():
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="main", size=20),
        Layout(name="footer", size=3)
    )
    layout["main"].split_row(
        Layout(name="side", ratio=1),
        Layout(name="body", ratio=2)
    )
    return layout

class AutoQuantDashboard:
    def __init__(self):
        self.iteration = 1
        self.status = "Iniciando..."
        self.win_rate = "0.0%"
        self.profit_factor = "0.0"
        self.last_lesson = "N/A"
        self.log_messages = []

    def update_status(self, new_status):
        self.status = new_status
        self.log_messages.append(f"[{time.strftime('%H:%M:%S')}] {new_status}")
        if len(self.log_messages) > 10:
            self.log_messages.pop(0)

    def generate_table(self):
        table = Table(show_header=False, box=None)
        table.add_row("Estado:", f"[bold cyan]{self.status}[/bold cyan]")
        table.add_row("Iteración:", f"[bold yellow]{self.iteration}[/bold yellow]")
        table.add_row("Win Rate:", f"[bold green]{self.win_rate}[/bold green]")
        table.add_row("Profit Factor:", f"[bold green]{self.profit_factor}[/bold green]")
        return table

    def __rich__(self):
        layout = make_layout()
        layout["header"].update(Panel(Align.center("[bold magenta]AUTO-QUANT NT8: ORQUESTADOR DE CICLO CERRADO[/bold magenta]"), style="white on blue"))
        
        # Sidebar con métricas
        layout["side"].update(Panel(self.generate_table(), title="Telemetría", border_style="cyan"))
        
        # Cuerpo con memoria global y logs
        lessons = brain.load_memory()
        self.last_lesson = lessons[-1] if lessons else "Esperando primera lección..."
        
        body_content = f"[bold white]Última Heurística Aprendida:[/bold white]\n[italic yellow]{self.last_lesson}[/italic yellow]\n\n"
        body_content += "[bold white]Registro de Actividad:[/bold white]\n"
        body_content += "\n".join(self.log_messages)
        
        layout["body"].update(Panel(body_content, title="Memoria Global y Logs", border_style="green"))
        
        layout["footer"].update(Panel(Align.center("Arquitecto: Santiago | Modelo: Gemini 3.1 Pro"), style="dim"))
        return layout

def run_workflow(dashboard):
    dashboard.update_status("Leyendo Blueprint...")
    with open("blueprint_estrategia.yaml", "r", encoding="utf-8") as f:
        blueprint_data = yaml.safe_load(f)
    
    # Fase 1: Ideación
    math_plan = brain.get_math_plan("blueprint_estrategia.yaml")
    console.print(Panel(Markdown(math_plan), title="Plan Matemático Propuesto"))
    
    approval = input("\n¿Aprobar arquitectura? (Y/N): ")
    if approval.lower() != 'y':
        dashboard.update_status("Arquitectura rechazada por el usuario.")
        return

    dashboard.update_status("Generando código C#...")
    code = brain.generate_csharp_code(math_plan)
    brain.write_file("AutoQuantStrategy.cs", code)
    
    # Fase 2: RPA y Compilación
    dashboard.update_status("Enviando a NinjaTrader (RPA)...")
    success, msg = rpa.compile_in_nt8()
    if not success:
        dashboard.log_messages.append(f"[red]{msg}[/red]")
        # Simulación para el dashboard si no está abierto NT8
        dashboard.update_status("Simulando compilación exitosa (NT8 no detectado)...")
    
    # Fase 3: Evaluación
    dashboard.update_status("Analizando resultados del Backtest...")
    # Aquí iría el delay esperando a que NT8 termine el backtest
    results = judge.evaluate_performance(targets=blueprint_data.get("Targets_Backtest"))
    
    dashboard.win_rate = f"{results['data'].get('WinRate', 0)*100:.1f}%"
    dashboard.profit_factor = f"{results['data'].get('ProfitFactor', 0):.2f}"
    
    if results['success']:
        dashboard.update_status("Estrategia OPTIMIZADA.")
    else:
        dashboard.update_status(f"Fallo: {results['message']}")
        
    # Guardar memoria
    lesson = brain.extract_heuristic(math_plan, code)
    dashboard.last_lesson = lesson
    dashboard.iteration += 1

if __name__ == "__main__":
    db = AutoQuantDashboard()
    
    with Live(db, refresh_per_second=4, screen=True):
        try:
            run_workflow(db)
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass
