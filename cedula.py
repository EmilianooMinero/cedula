import streamlit as st
import pandas as pd

st.set_page_config(page_title="Validador de Cédula", layout="centered")

PROVINCIAS = {
    "01": "Azuay", "02": "Bolívar", "03": "Cañar", "04": "Carchi", "05": "Cotopaxi",
    "06": "Chimborazo", "07": "El Oro", "08": "Esmeraldas", "09": "Guayas", "10": "Imbabura",
    "11": "Loja", "12": "Los Ríos", "13": "Manabí", "14": "Morona Santiago", "15": "Napo",
    "16": "Pastaza", "17": "Pichincha", "18": "Tungurahua", "19": "Zamora Chinchipe",
    "20": "Galápagos", "21": "Sucumbíos", "22": "Orellana", "23": "Santo Domingo de los Tsáchilas",
    "24": "Santa Elena", "30": "Exterior"
}

def calcular_digito_verificador(cedula_9_digitos):
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    for i in range(9):
        val = int(cedula_9_digitos[i]) * coeficientes[i]
        if val >= 10:
            val -= 9
        suma += val
    return (10 - (suma % 10)) % 10

def validar_cedula_real(cedula):
    if not cedula.isdigit() or len(cedula) != 10:
        return False, "Debe contener exactamente 10 números."
    prov = cedula[0:2]
    if prov not in PROVINCIAS:
        return False, "Código de provincia inválido."
    if int(cedula[2]) >= 6:
        return False, "Tercer dígito inválido (No es cédula ciudadana)."
    
    esperado = calcular_digito_verificador(cedula[0:9])
    if int(cedula[9]) == esperado:
        return True, PROVINCIAS[prov]
    return False, "El último número no coincide con el cálculo matemático."

st.title("🪪 Validador de Cédula Ecuatoriana")

input_cedula = st.text_input("Ingrese la Cédula (10 dígitos)", max_chars=10, placeholder="Ej: 1712345678").strip()

if len(input_cedula) >= 2:
    st.markdown("### 📊 Datos detectados:")
    
    prov_codigo = input_cedula[0:2]
    prov_nombre = PROVINCIAS.get(prov_codigo, "❌ No válida / Desconocida")
    
    digito_calculado = "Escribiendo..."
    estado_coincidencia = "Esperando número..."
    
    if len(input_cedula) >= 9 and input_cedula[0:9].isdigit():
        digito_calculado = str(calcular_digito_verificador(input_cedula[0:9]))
        
    if len(input_cedula) == 10:
        if input_cedula[9] == digito_calculado:
            estado_coincidencia = "✅ Correcto"
        else:
            estado_coincidencia = "❌ Incorrecto"

    detalles = {
        "Dato": [
            "Región / Provincia", 
            "Número que debería tener al final", 
            "¿Los números coinciden?"
        ],
        "Detalle": [
            prov_nombre, 
            digito_calculado, 
            estado_coincidencia
        ]
    }
    st.table(pd.DataFrame(detalles))

st.markdown("---")

if st.button("Validar Cédula", type="primary", use_container_width=True):
    if not input_cedula:
        st.error("Por favor, ingrese un número de cédula.")
    else:
        es_valida, mensaje = validar_cedula_real(input_cedula)
        if es_valida:
            st.success(f"✅ **Cédula Válida:** Provincia de {mensaje}")
        else:
            st.error(f"❌ **Cédula Inválida:** {mensaje}")