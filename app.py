from flask import Flask, render_template, request
import socket
import random

app = Flask(__name__)

# Control: True para pruebas automáticas, False para usar tu celular real
SIMULACION = False  
HOST = "192.168.1.89"  # <--- RECUERDA: Si Flask es cliente (.connect), esta debe ser la IP del CELULAR
PORT = 12345

# Rangos máximos y mínimos esperados REALMENTE desde el celular
# Si tu APK manda valores entre -10 y 10, cambia estos valores a -10.0 y 10.0
MIN_VALOR = -10.0  
MAX_VALOR = 10.0

def leer_sensor_real():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0)
            s.connect((HOST, PORT))
            data = s.recv(1024).decode().strip()
            
            # IMPRESIÓN DE DIAGNÓSTICO: Ver exactamente qué llega en la consola negra
            print(f"--- 📱 TEXTO RECIBIDO DEL CELULAR: '{data}' ---")
            
            # Procesamos la cadena (asumiendo formato "X:value,Y:value")
            ejeX, ejeY = data.split(',')
            ejeX = float(ejeX.replace('X:', ''))
            ejeY = float(ejeY.replace('Y:', ''))
            return ejeX, ejeY
            
    except Exception as e:
        print(f"❌ Error de Socket en tiempo real: {e}")
        return 0.0, 0.0

def calcular_celda_matriz(valor, min_val, max_val):
    # 1. Limitamos el valor dentro de los rangos permitidos por seguridad
    if valor < min_val: valor = min_val
    if valor > max_val: valor = max_val
    
    # 2. Normalizamos el valor para que vaya de 0.0 a 1.0 (Porcentaje)
    # Ejemplo: si va de -10 a 10, un '0' se convierte en 0.5 (la mitad)
    rango_total = max_val - min_val
    porcentaje = (valor - min_val) / rango_total
    
    # 3. Multiplicamos por 4 cuadrantes (0, 1, 2, 3)
    posicion = int(porcentaje * 4)
    
    # Evitar desbordamiento en el límite superior estricto
    if posicion > 3: posicion = 3
    return posicion

@app.route('/')
def index():
    tab_actual = request.args.get('tab', 'principal')
    
    if SIMULACION:
        # En simulación generamos valores dentro del rango configurado
        ejeX = round(random.uniform(MIN_VALOR, MAX_VALOR), 1)
        ejeY = round(random.uniform(MIN_VALOR, MAX_VALOR), 1)
    else:
        ejeX, ejeY = leer_sensor_real()

    # Calculamos fila y columna con el nuevo mapeo adaptativo
    columna = calcular_celda_matriz(ejeX, MIN_VALOR, MAX_VALOR)
    fila = calcular_celda_matriz(ejeY, MIN_VALOR, MAX_VALOR)
    
    # Imprime el resultado del cálculo para saber si se está moviendo numéricamente
    print(f"📊 Valores actuales -> X: {ejeX} | Y: {ejeY} ===> Matriz[Fila: {fila}][Columna: {columna}]")
    
    return render_template(
        'index.html',
        ejeX=ejeX,
        ejeY=ejeY,
        fila=fila,
        columna=columna,
        tab_actual=tab_actual
    )

if __name__ == '__main__':
    # host='0.0.0.0' permite que otros dispositivos vean tu app Flask en el puerto 5000
    app.run(host='0.0.0.0', port=5000, debug=True)
