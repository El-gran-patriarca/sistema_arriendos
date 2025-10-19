# 📚 MANUAL DE USUARIO - Sistema de Gestión de Arriendos

## 🏁 Cómo Iniciar el Sistema

### Paso 1: Abrir el Sistema
1. Abra la carpeta `D:\Mamá\sistema_arriendos`
2. Haga doble clic en el archivo `iniciar_sistema.bat` (lo vamos a crear)
3. Espere unos segundos hasta que se abra el navegador automáticamente
4. Si el navegador no se abre, vaya a: **http://localhost:5000**

### Paso 2: Pantalla Principal (Dashboard)
Al entrar verá el **Dashboard** con:
- 📊 Tarjetas con resumen de información
- 📈 Gráfico de ingresos mensuales
- 🥧 Gráfico de ocupación
- 📋 Lista de últimos pagos registrados

---

## 🏠 GESTIÓN DE DEPARTAMENTOS

### Ver Lista de Departamentos
1. Haga clic en **"Departamentos"** en el menú superior
2. Verá la lista completa de todas las propiedades

### Buscar un Departamento
En la página de Departamentos puede:
- **Filtrar por tipo**: Seleccione Departamento, Bodega o Estacionamiento
- **Filtrar por estado**: Disponible, Arrendado o En Mantenimiento  
- **Buscar**: Escriba el código del departamento (ej: 206, 216)

### Agregar Nuevo Departamento
1. Clic en el botón **"+ Nuevo Departamento"** (arriba a la derecha)
2. Complete los campos:
   - **Código**: Número o identificador (ej: 206, BODE-1)
   - **Tipo**: Seleccione si es Departamento, Bodega o Estacionamiento
   - **Dirección**: Ubicación de la propiedad (opcional)
   - **Propietario**: Nombre del dueño (opcional)
   - **Inquilino Actual**: Nombre del arrendatario actual
   - **Valor Arriendo**: Monto mensual del arriendo
   - **Estado**: Disponible, Arrendado o En Mantenimiento
3. Clic en **"Guardar"**

### Editar un Departamento
1. En la lista de departamentos, clic en el ícono ✏️ **lápiz** 
2. Modifique los campos necesarios
3. Clic en **"Actualizar"**

### Eliminar un Departamento
1. En la lista, clic en el ícono 🗑️ **basurero**
2. Confirme la eliminación
3. ⚠️ **CUIDADO**: Esto eliminará también todos los pagos asociados

---

## 💰 GESTIÓN DE PAGOS

### Ver Lista de Pagos
1. Haga clic en **"Pagos"** en el menú superior
2. Verá todos los pagos registrados ordenados por fecha

### Buscar Pagos
En la página de Pagos puede:
- **Filtrar por Mes**: Seleccione el mes específico
- **Filtrar por Año**: 2024 o 2025
- **Filtrar por Estado**: Pagado, Pendiente, Atrasado
- **Buscar Departamento**: Escriba el código del departamento

### Registrar Nuevo Pago
1. Clic en el botón **"+ Registrar Pago"** (arriba a la derecha)
2. Complete los campos:

   **Campos Obligatorios:**
   - **Departamento**: Seleccione de la lista desplegable
   - **Mes**: Seleccione el mes del pago
   - **Año**: Ingrese el año (ej: 2025)
   - **Valor Arriendo**: Monto del arriendo

   **Campos Opcionales:**
   - **Gastos Comunes**: Gastos del edificio
   - **% Comisión**: Por defecto es 10%
   - **Estado del Pago**: Pendiente, Pagado, Parcial o Atrasado
   - **Fecha de Pago**: Cuándo se realizó el pago
   - **Notas**: Observaciones adicionales

3. El sistema calculará automáticamente:
   - **Comisión**: 10% del valor menos gastos comunes
   - **% Boleta**: 13.75% de la comisión
   - **Depósito Final**: Lo que queda después de descontar todo

4. Clic en **"Guardar"**

### Editar un Pago
1. En la lista de pagos, clic en el ícono ✏️ **lápiz**
2. Modifique los campos necesarios
3. Los cálculos se actualizarán automáticamente
4. Clic en **"Actualizar"**

---

## 📊 VER ESTADÍSTICAS

### Acceder a Estadísticas
1. Haga clic en **"Estadísticas"** en el menú superior
2. Verá análisis detallados de:
   - 📈 Tasa de ocupación
   - 💵 Ingresos del año
   - ⏳ Pagos pendientes
   - 💼 Comisiones totales

### Información Disponible
- **Gráfico de Evolución**: Muestra ingresos, gastos y comisiones mes a mes
- **Distribución por Tipo**: Cantidad de cada tipo de propiedad
- **Tabla Mensual**: Detalle completo de cada mes con totales
- **Comparativa Anual**: Gráfico de barras comparando meses

---

## 🔍 CASOS DE USO COMUNES

### Caso 1: Registrar el Pago Mensual de un Inquilino
1. Vaya a **Pagos** → **"+ Registrar Pago"**
2. Seleccione el departamento (ej: 206)
3. Seleccione el mes y año actual
4. Ingrese el valor del arriendo
5. Ingrese los gastos comunes si los hay
6. Marque como **"Pagado"**
7. Ingrese la fecha en que pagó
8. Guardar

### Caso 2: Ver Quién No Ha Pagado Este Mes
1. Vaya a **Pagos**
2. En los filtros:
   - Mes: Seleccione el mes actual
   - Año: 2025
   - Estado: **"Pendiente"**
3. Verá solo los pagos pendientes

### Caso 3: Cambiar Inquilino de un Departamento
1. Vaya a **Departamentos**
2. Busque el departamento por su código
3. Clic en ✏️ editar
4. Cambie el campo **"Inquilino Actual"**
5. Si cambió el valor del arriendo, actualícelo también
6. Clic en **"Actualizar"**

### Caso 4: Marcar un Departamento como Disponible
1. Vaya a **Departamentos**
2. Busque el departamento
3. Clic en ✏️ editar
4. Cambie el **Estado** a **"Disponible"**
5. Borre el nombre del **"Inquilino Actual"**
6. Clic en **"Actualizar"**

### Caso 5: Ver Resumen del Mes
1. Vaya al **Dashboard** (página principal)
2. Verá en las tarjetas superiores:
   - Total de departamentos
   - Cuántos están arrendados
   - Cuántos están disponibles
   - Ingresos del mes actual
3. El gráfico muestra la evolución de los últimos 6 meses

---

## 💡 CONSEJOS ÚTILES

### Para Facilitar el Uso:
1. **Use los filtros**: No busque manualmente, use los filtros disponibles
2. **Revise los cálculos**: El sistema calcula automáticamente comisiones y depósitos
3. **Agregue notas**: Use el campo de notas para recordar detalles importantes
4. **Mantenga actualizado**: Registre los pagos tan pronto como se reciban

### Atajos de Teclado:
- **Ctrl + F**: Buscar en la página
- **Ctrl + P**: Imprimir la página actual
- **F5**: Actualizar la página

---

## ⚠️ PRECAUCIONES

### NO HACER:
❌ No elimine departamentos con historial de pagos (se perderá todo)
❌ No modifique valores de pagos ya procesados sin razón
❌ No cierre el navegador sin guardar cambios
❌ No apague la computadora mientras el sistema está abierto

### SÍ HACER:
✅ Guarde siempre los cambios antes de salir
✅ Revise los datos antes de guardar
✅ Mantenga respaldos de la base de datos
✅ Cierre el sistema correctamente

---

## 🆘 SOLUCIÓN DE PROBLEMAS

### El sistema no abre
1. Vaya a la carpeta `D:\Mamá\sistema_arriendos`
2. Haga clic derecho en `iniciar_sistema.bat`
3. Seleccione **"Ejecutar como administrador"**

### No puedo ver los datos
1. Actualice la página con **F5**
2. Limpie el caché del navegador con **Ctrl + Shift + R**

### Los cálculos no se actualizan
1. Haga clic fuera del campo de texto
2. Presione **Tab** para cambiar de campo
3. Los cálculos se actualizarán automáticamente

### Error al guardar
1. Verifique que todos los campos obligatorios estén completos
2. Revise que no haya caracteres extraños
3. Intente nuevamente

---

## 📞 INFORMACIÓN DE CONTACTO

Si necesita ayuda adicional:
- **Sistema creado para**: Gestión de Arriendos
- **Ubicación de datos**: `D:\Mamá\sistema_arriendos`
- **Base de datos**: `arriendos.db` (en carpeta instance)

---

## 🔄 COPIAS DE SEGURIDAD

### Cómo hacer un respaldo:
1. Cierre el sistema
2. Vaya a `D:\Mamá\sistema_arriendos\instance`
3. Copie el archivo `arriendos.db`
4. Péguelo en una carpeta segura con la fecha (ej: `respaldo_2025_09_11.db`)

### Recomendación:
Haga respaldos semanales o después de cambios importantes

---

## 🚪 CERRAR EL SISTEMA

### Forma correcta de cerrar:
1. Guarde todos los cambios pendientes
2. Cierre la pestaña del navegador
3. En la ventana negra (consola), presione **Ctrl + C**
4. Espere el mensaje de confirmación
5. Cierre la ventana

---

## 📝 NOTAS FINALES

- El sistema guarda todo automáticamente al hacer clic en "Guardar"
- No necesita instalar nada adicional
- Funciona en cualquier navegador moderno (Chrome, Firefox, Edge)
- Los datos están seguros en su computadora, no en internet

**¡El sistema está listo para usar!**

---

*Manual creado: Septiembre 2025*
*Versión: 1.0*
