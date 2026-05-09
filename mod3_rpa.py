import pyautogui
import time

def compile_in_nt8(window_title="NinjaTrader"):
    """
    Trae NinjaTrader al frente y presiona F5 para compilar.
    """
    try:
        # Intentar encontrar la ventana por título
        all_windows = pyautogui.getAllWindows()
        nt_window = None
        for w in all_windows:
            if window_title.lower() in w.title.lower():
                nt_window = w
                break
        
        if nt_window:
            nt_window.activate()
            time.sleep(0.5) # Breve pausa para asegurar el foco
            pyautogui.press('f5')
            return True, "Comando F5 enviado a NinjaTrader."
        else:
            return False, f"No se encontró la ventana con título: {window_title}"
    except Exception as e:
        return False, f"Error en RPA: {str(e)}"

if __name__ == "__main__":
    print("Ejecutando RPA de compilación...")
    success, msg = compile_in_nt8()
    print(msg)
