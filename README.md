# Explicación de Valores Nulos y Atípicos en el Dataset de Deserción Estudiantil
Este documento describe **cómo se introdujeron los valores nulos y atípicos** en el conjunto de datos sintético de deserción estudiantil.  

---

## Valores nulos
Se añadieron valores nulos (`NaN`) de manera intencional para simular la realidad de un sistema académico, donde la información puede estar incompleta.  
**Columnas afectadas:** `Promedio`, `IngresoFamiliar`, `Asistencia(%)`.  
**Proporción:** aproximadamente un **5% de los registros** en cada una de estas columnas se dejaron vacíos.  
**Razón:** representar situaciones comunes como:  
Estudiantes que no reportan datos financieros.  
Registros incompletos en el sistema académico.  
Errores de captura de datos.  

---

## Valores atípicos
También se agregaron valores **fuera de los rangos esperados** en algunas variables, con el fin de simular errores de digitación, casos extremos o situaciones excepcionales.  
**En `IngresoFamiliar`:**  
Se incluyeron valores extremadamente bajos (ej. `1,000` COP, `50,000` COP).  
Se incluyeron valores extremadamente altos (ej. `10,000,000` COP, `80,000,000` COP).  
Esto refleja posibles inconsistencias al reportar ingresos o casos atípicos reales de familias con recursos muy distintos.  

**En `Promedio`:**  
Se añadieron valores imposibles en el sistema educativo colombiano como `-1`, `0`, `5.5` y `6`.  
Estos casos permiten evaluar la capacidad de los procesos de limpieza de datos para detectar notas fuera del rango válido (0 a 5).  

---

## Propósito
La introducción de **nulos y atípicos** tiene como objetivo:  
Hacer que el dataset sea más **realista**, ya que en datos reales es común encontrar información incompleta o errónea.  
Permitir practicar **técnicas de limpieza y preprocesamiento de datos**, como:  
mputación de valores faltantes.  
Detección y tratamiento de outliers.  
Validación de rangos permitidos.  
