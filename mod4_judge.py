import json
import os

def evaluate_performance(report_path="reporte_mnq.json", targets=None):
    """
    Lee el JSON de resultados y compara contra los targets del blueprint.
    """
    if not os.path.exists(report_path):
        return {
            "success": False,
            "message": "Archivo de reporte no encontrado. ¿Se ejecutó el backtest?",
            "data": {}
        }
    
    try:
        with open(report_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # Valores por defecto de targets si no se pasan
        if not targets:
            targets = {"Target_WinRate": 0.55, "Target_ProfitFactor": 1.2}
            
        win_rate = data.get("WinRate", 0)
        profit_factor = data.get("ProfitFactor", 0)
        
        passed = True
        reasons = []
        
        if win_rate < targets.get("Target_WinRate", 0.55):
            passed = False
            reasons.append(f"WinRate {win_rate} bajo el objetivo.")
            
        if profit_factor < targets.get("Target_ProfitFactor", 1.2):
            passed = False
            reasons.append(f"Profit Factor {profit_factor} insuficiente.")
            
        return {
            "success": passed,
            "message": "Targets cumplidos" if passed else " / ".join(reasons),
            "data": data
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Error al procesar reporte: {str(e)}",
            "data": {}
        }

if __name__ == "__main__":
    # Simular un reporte para prueba
    dummy_data = {"WinRate": 0.62, "ProfitFactor": 1.8, "TotalTrades": 45, "NetProfit": 1200}
    with open("reporte_mnq.json", "w") as f:
        json.dump(dummy_data, f)
        
    results = evaluate_performance()
    print(f"Resultado del Juez: {results['message']}")
    print(f"Datos: {results['data']}")
