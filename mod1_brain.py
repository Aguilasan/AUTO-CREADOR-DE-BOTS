import os
import json
import yaml
import google.generativeai as genai
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

# Configuración de consola Rich
console = Console()

# Cargar variables de entorno
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    console.print("[bold red]ERROR:[/bold red] GEMINI_API_KEY no encontrada en el archivo .env")

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-pro')

MEMORY_FILE = "base_de_conocimiento.json"

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_memory(lesson):
    memory = load_memory()
    memory.append(lesson)
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory[-10:], f, indent=4) # Guardar las últimas 10 lecciones

def get_math_plan(blueprint_path):
    blueprint = read_file(blueprint_path)
    prompt_template = read_file("prompts/1_investigacion.md")
    
    # Inyectar memoria global para contexto
    memory = load_memory()
    memory_context = "\nLecciones Aprendidas Anteriores:\n" + "\n".join(memory) if memory else ""
    
    full_prompt = f"{prompt_template}\n\nBLUEPRINT DEL USUARIO:\n{blueprint}\n{memory_context}"
    
    console.print("[yellow]Generando Plan Matemático...[/yellow]")
    response = model.generate_content(full_prompt)
    return response.text

def generate_csharp_code(math_plan):
    prompt_template = read_file("prompts/2_traduccion_csharp.md")
    full_prompt = f"{prompt_template}\n\nPLAN MATEMÁTICO:\n{math_plan}"
    
    console.print("[yellow]Traduciendo a NinjaScript (C#)...[/yellow]")
    response = model.generate_content(full_prompt)
    
    # Extraer el bloque de código C#
    content = response.text
    if "```csharp" in content:
        code = content.split("```csharp")[1].split("```")[0].strip()
    elif "```cs" in content:
        code = content.split("```cs")[1].split("```")[0].strip()
    else:
        code = content # Fallback (arriesgado)
    
    return code

def extract_heuristic(math_plan, csharp_code):
    # Pedir a Gemini una lección técnica corta
    prompt = f"Basado en este plan: {math_plan[:500]}... y el código generado, extrae UNA sola lección técnica o heurística corta (máximo 20 palabras) para mejorar futuros bots."
    response = model.generate_content(prompt)
    lesson = response.text.strip()
    save_memory(lesson)
    return lesson

if __name__ == "__main__":
    # Test rápido si se ejecuta solo
    plan = get_math_plan("blueprint_estrategia.yaml")
    console.print(Panel(Markdown(plan), title="Plan Matemático Propuesto"))
    
    approval = input("\n¿Aprobar arquitectura? (Y/N): ")
    if approval.lower() == 'y':
        code = generate_csharp_code(plan)
        write_file("AutoQuantStrategy.cs", code)
        console.print("[bold green]Archivo AutoQuantStrategy.cs generado con éxito.[/bold green]")
        heuristic = extract_heuristic(plan, code)
        console.print(f"[cyan]Heurística guardada:[/cyan] {heuristic}")
