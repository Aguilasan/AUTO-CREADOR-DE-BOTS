# AUTO-QUANT NT8: Definición de Agentes

Este documento define la arquitectura de responsabilidades del sistema RPA de trading algorítmico.

## 1. Agente BRAIN (Cerebro) - `mod1_brain.py`
- **Responsabilidad**: Interfaz con la API de Gemini.
- **Funciones**: Ideación de estrategias, traducción a NinjaScript y gestión de la Memoria Global.
- **Salida**: Archivos `.cs` (NinjaScript) y heurísticas técnicas.

## 2. Agente VALIDATOR (Validador) - `mod2_validator.py`
- **Responsabilidad**: Control de calidad técnico.
- **Funciones**: Monitorear logs de compilación de NinjaTrader 8 en tiempo real usando `watchdog`.
- **Salida**: Señales de error/éxito de compilación.

## 3. Agente RPA (Automatizador) - `mod3_rpa.py`
- **Responsabilidad**: Interacción con la GUI.
- **Funciones**: Foco de ventana y simulación de comandos de teclado (F5 para compilar) vía `pyautogui`.

## 4. Agente JUDGE (Juez) - `mod4_judge.py`
- **Responsabilidad**: Evaluación cuantitativa.
- **Funciones**: Procesar el archivo `reporte_mnq.json` generado por la estrategia.
- **Salida**: Análisis de métricas (WinRate, Profit Factor) y veredicto de optimización.

## 5. Agente DASHBOARD (Orquestador) - `main_dashboard.py`
- **Responsabilidad**: Control central y UI.
- **Funciones**: Coordinar el flujo entre agentes y presentar telemetría visual al usuario mediante `Rich`.
