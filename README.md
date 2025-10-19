# Sistema de Gestión de Arriendos

Sistema web profesional para la administración de arriendos de departamentos, bodegas y estacionamientos, desarrollado con Flask y SQLite.

## 🚀 Características Principales

### Dashboard Ejecutivo
- Vista general con estadísticas en tiempo real
- Gráficos interactivos de ingresos mensuales
- Indicadores de ocupación y disponibilidad
- Últimos pagos registrados

### Gestión de Departamentos
- CRUD completo de propiedades
- Tipos: Departamentos, Bodegas, Estacionamientos
- Estados: Disponible, Arrendado, En Mantenimiento
- Filtros y búsqueda avanzada

### Control de Pagos
- Registro detallado de pagos mensuales
- Cálculo automático de:
  - Comisiones (configurable, por defecto 10%)
  - Porcentaje de boleta (13.75% de la comisión)
  - Depósito final
- Estados de pago: Pendiente, Pagado, Parcial, Atrasado
- Historial completo con notas

### Panel de Estadísticas
- Análisis de ingresos anuales y mensuales
- Distribución por tipo de propiedad
- Tasa de ocupación
- Comparativas y tendencias
- Exportación de datos

## 📋 Requisitos Previos

- Python 3.10 o superior
- pip (gestor de paquetes de Python)

## 🔧 Instalación

1. **Navegar a la carpeta del proyecto:**
```bash
cd D:\Mamá\sistema_arriendos
```

2. **Instalar las dependencias:**
```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Ejecutar el Sistema

1. **Iniciar la aplicación:**
```bash
python app.py
```

2. **Abrir el navegador y acceder a:**
```
http://localhost:5000
```

## 📱 Uso del Sistema

### Primer Uso

1. Al iniciar por primera vez, la base de datos se creará automáticamente
2. Comienza agregando departamentos desde el menú "Departamentos"
3. Luego registra los pagos mensuales desde "Pagos"
4. Visualiza las estadísticas en el Dashboard y panel de Estadísticas

### Flujo de Trabajo

1. **Agregar Departamento:**
   - Click en "Departamentos" → "Nuevo Departamento"
   - Completar código, tipo, dirección, propietario, etc.
   - Guardar

2. **Registrar Pago:**
   - Click en "Pagos" → "Registrar Pago"
   - Seleccionar departamento
   - Ingresar mes/año
   - El sistema calcula automáticamente comisiones y depósitos
   - Guardar

3. **Ver Estadísticas:**
   - Dashboard: Vista general rápida
   - Estadísticas: Análisis detallado con gráficos

## 🎨 Diseño Ejecutivo

El sistema cuenta con:
- Interfaz moderna y profesional
- Diseño responsive (adaptable a móviles)
- Gráficos interactivos con Chart.js
- Paleta de colores ejecutiva
- Animaciones suaves
- Iconos intuitivos

## 📊 Base de Datos

- **SQLite:** Base de datos ligera y sin configuración
- **Ubicación:** `sistema_arriendos/instance/arriendos.db`
- **Tablas:**
  - `departamentos`: Información de propiedades
  - `pagos`: Registro de pagos mensuales

## 🔒 Seguridad

- Validación de formularios
- Protección contra inyección SQL (mediante SQLAlchemy)
- Cálculos automáticos para evitar errores manuales

## 📝 Estructura del Proyecto

```
sistema_arriendos/
├── app.py                 # Aplicación principal Flask
├── requirements.txt       # Dependencias del proyecto
├── README.md             # Este archivo
├── instance/             # Base de datos SQLite
│   └── arriendos.db
├── static/               # Archivos estáticos
│   ├── css/
│   │   └── style.css    # Estilos personalizados
│   └── js/
│       └── main.js      # JavaScript principal
└── templates/            # Plantillas HTML
    ├── base.html         # Plantilla base
    ├── dashboard.html    # Dashboard principal
    ├── departamentos.html # Lista de departamentos
    ├── departamento_form.html # Formulario departamentos
    ├── pagos.html        # Lista de pagos
    ├── pago_form.html    # Formulario de pagos
    └── estadisticas.html # Panel de estadísticas
```

## 🛠️ Personalización

### Cambiar puerto
En `app.py`, línea final:
```python
app.run(debug=True, port=5000)  # Cambiar 5000 por el puerto deseado
```

### Modo producción
Cambiar `debug=True` por `debug=False` y configurar una `SECRET_KEY` segura.

## 📌 Notas Importantes

- Los datos del Excel original pueden ser importados manualmente
- El sistema calcula automáticamente todos los valores derivados
- Se recomienda hacer respaldos periódicos de la base de datos

## 🆘 Soporte

Si encuentras algún problema:
1. Verifica que Python esté instalado correctamente
2. Asegúrate de haber instalado todas las dependencias
3. Revisa que el puerto 5000 no esté en uso

## 📄 Licencia

Sistema desarrollado para uso privado de gestión de arriendos.

---

**Desarrollado con ❤️ usando Flask y SQLite**
