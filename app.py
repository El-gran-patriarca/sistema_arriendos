from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date, timedelta
from werkzeug.utils import secure_filename
import os
from sqlalchemy import func, extract

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-cambiar-en-produccion')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///arriendos_v2.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

os.makedirs(os.path.join(app.root_path, 'static', 'uploads'), exist_ok=True)
db = SQLAlchemy(app)

@app.template_filter('clp')
def format_clp(value):
    if value is None: return "$0"
    try:
        return f"${int(value):,}".replace(',', '.')
    except (ValueError, TypeError):
        return "$0"

ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'jpg', 'jpeg', 'png'}
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# --- MODELOS ACTUALIZADOS ---

class Departamento(db.Model):
    __tablename__ = 'departamentos'
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False)
    tipo = db.Column(db.String(50), nullable=False)
    subtipo = db.Column(db.String(50))
    direccion = db.Column(db.String(200))
    comuna = db.Column(db.String(50))
    region = db.Column(db.String(50))
    metros_cuadrados = db.Column(db.Float)
    habitaciones = db.Column(db.Integer)
    banos = db.Column(db.Integer)
    estacionamientos = db.Column(db.Integer, default=0)
    bodegas = db.Column(db.Integer, default=0)
    piso = db.Column(db.Integer)
    orientacion = db.Column(db.String(20))
    amoblado = db.Column(db.Boolean, default=False)
    caracteristicas_adicionales = db.Column(db.Text)
    propietario = db.Column(db.String(100))
    
    # --- CAMPOS NUEVOS PARA EL INQUILINO ---
    inquilino_actual = db.Column(db.String(100))
    inquilino_rut = db.Column(db.String(12))
    inquilino_email = db.Column(db.String(100))
    inquilino_telefono = db.Column(db.String(15))

    valor_arriendo = db.Column(db.Float, default=0)
    estado = db.Column(db.String(20), default='Disponible')
    fecha_inicio_contrato = db.Column(db.Date)
    fecha_fin_contrato = db.Column(db.Date)
    en_venta = db.Column(db.Boolean, default=False)
    valor_venta = db.Column(db.Float)
    estado_venta = db.Column(db.String(50))
    valor_uf = db.Column(db.Float)
    contribuciones = db.Column(db.Float)
    gastos_comunes_aprox = db.Column(db.Float)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    pagos = db.relationship('Pago', backref='departamento', lazy=True, cascade='all, delete-orphan')
    documentos = db.relationship('Documento', backref='departamento', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Departamento {self.codigo}>'

class Pago(db.Model):
    __tablename__ = 'pagos'
    id = db.Column(db.Integer, primary_key=True)
    departamento_id = db.Column(db.Integer, db.ForeignKey('departamentos.id'), nullable=False)
    mes = db.Column(db.Integer, nullable=False)
    anio = db.Column(db.Integer, nullable=False)
    valor_arriendo = db.Column(db.Float, nullable=False)
    gastos_comunes = db.Column(db.Float, default=0)
    
    # --- CAMPOS NUEVOS PARA MULTAS ---
    fecha_vencimiento = db.Column(db.Date)
    multa = db.Column(db.Float, default=0)

    valor_menos_gastos = db.Column(db.Float)
    porcentaje_comision = db.Column(db.Float, default=10)
    comision = db.Column(db.Float)
    porcentaje_boleta = db.Column(db.Float)
    deposito = db.Column(db.Float)
    estado_pago = db.Column(db.String(20), default='Pendiente')
    fecha_pago = db.Column(db.Date)
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)
    notas = db.Column(db.Text)
    
    def calcular_valores(self):
        """Calcula los valores derivados del pago, incluyendo multas."""
        hoy = date.today()
        if self.estado_pago != 'Pagado' and self.fecha_vencimiento and hoy > self.fecha_vencimiento:
            dias_atraso = (hoy - self.fecha_vencimiento).days
            multa_diaria = (self.valor_arriendo or 0) * 0.02
            self.multa = dias_atraso * multa_diaria
            if self.estado_pago == 'Pendiente':
                self.estado_pago = 'Atrasado'
        elif self.estado_pago != 'Pagado':
            self.multa = 0

        total_a_pagar = (self.valor_arriendo or 0) + (self.multa or 0)
        self.valor_menos_gastos = total_a_pagar - (self.gastos_comunes or 0)
        self.comision = self.valor_menos_gastos * ((self.porcentaje_comision or 0) / 100)
        self.porcentaje_boleta = self.comision * 0.1375
        self.deposito = self.valor_menos_gastos - self.comision - self.porcentaje_boleta
    
    def __repr__(self):
        return f'<Pago Depto:{self.departamento_id} {self.mes}/{self.anio}>'

class Documento(db.Model):
    # ... (Sin cambios aquí) ...
    __tablename__ = 'documentos'
    id = db.Column(db.Integer, primary_key=True)
    departamento_id = db.Column(db.Integer, db.ForeignKey('departamentos.id'), nullable=False)
    tipo_documento = db.Column(db.String(50))
    nombre_archivo = db.Column(db.String(255))
    ruta_archivo = db.Column(db.String(500))
    descripcion = db.Column(db.Text)
    fecha_subida = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_documento = db.Column(db.Date)
    def __repr__(self):
        return f'<Documento {self.nombre_archivo}>'

# --- RUTAS ACTUALIZADAS ---

@app.route('/')
def index():
    total_deptos = Departamento.query.count()
    deptos_arrendados = Departamento.query.filter_by(estado='Arrendado').count()
    deptos_disponibles = Departamento.query.filter_by(estado='Disponible').count()
    deptos_en_venta = Departamento.query.filter_by(en_venta=True).count()
    
    fecha_limite = datetime.now().date()
    fecha_futura = fecha_limite + timedelta(days=60)
    
    contratos_por_vencer = Departamento.query.filter(
        Departamento.fecha_fin_contrato != None,
        Departamento.fecha_fin_contrato <= fecha_futura,
        Departamento.fecha_fin_contrato >= fecha_limite
    ).count()
    
    ultimos_pagos = db.session.query(Pago, Departamento).join(
        Departamento
    ).order_by(Pago.fecha_registro.desc()).limit(5).all()
    
    return render_template('dashboard_v2.html',
                         total_deptos=total_deptos,
                         deptos_arrendados=deptos_arrendados,
                         deptos_disponibles=deptos_disponibles,
                         deptos_en_venta=deptos_en_venta,
                         contratos_por_vencer=contratos_por_vencer,
                         ultimos_pagos=ultimos_pagos,
                         now=datetime.now)

@app.route('/departamentos')
def listar_departamentos():
    # ... (Sin cambios aquí) ...
    tipo_filtro = request.args.get('tipo', '')
    estado_filtro = request.args.get('estado', '')
    en_venta_filtro = request.args.get('en_venta', '')
    query = Departamento.query
    if tipo_filtro: query = query.filter_by(tipo=tipo_filtro)
    if estado_filtro: query = query.filter_by(estado=estado_filtro)
    if en_venta_filtro == '1': query = query.filter_by(en_venta=True)
    departamentos = query.order_by(Departamento.codigo).all()
    return render_template('lista_departamentos_v2.html', departamentos=departamentos, now=datetime.now)

@app.route('/departamento/nuevo', methods=['GET', 'POST'])
def nuevo_departamento():
    if request.method == 'POST':
        try:
            depto = Departamento(
                codigo=request.form['codigo'],
                tipo=request.form['tipo'],
                subtipo=request.form.get('subtipo'),
                direccion=request.form.get('direccion'),
                comuna=request.form.get('comuna'),
                region=request.form.get('region'),
                metros_cuadrados=float(request.form.get('metros_cuadrados', 0) or 0),
                habitaciones=int(request.form.get('habitaciones', 0) or 0),
                banos=int(request.form.get('banos', 0) or 0),
                estacionamientos=int(request.form.get('estacionamientos', 0) or 0),
                bodegas=int(request.form.get('bodegas', 0) or 0),
                piso=int(request.form.get('piso', 0) or 0) if request.form.get('piso') else None,
                orientacion=request.form.get('orientacion'),
                amoblado=request.form.get('amoblado') == 'on',
                caracteristicas_adicionales=request.form.get('caracteristicas_adicionales'),
                propietario=request.form.get('propietario'),
                inquilino_actual=request.form.get('inquilino_actual'),
                inquilino_rut=request.form.get('inquilino_rut'),
                inquilino_email=request.form.get('inquilino_email'),
                inquilino_telefono=request.form.get('inquilino_telefono'),
                valor_arriendo=float(request.form.get('valor_arriendo_contrato', 0) or 0),
                estado=request.form.get('estado', 'Disponible'),
                en_venta=request.form.get('en_venta') == 'on',
                valor_venta=float(request.form.get('valor_venta', 0) or 0) if request.form.get('valor_venta') else None,
                estado_venta=request.form.get('estado_venta'),
                valor_uf=float(request.form.get('valor_uf', 0) or 0) if request.form.get('valor_uf') else None,
                contribuciones=float(request.form.get('contribuciones', 0) or 0) if request.form.get('contribuciones') else None,
                gastos_comunes_aprox=float(request.form.get('gastos_comunes_aprox', 0) or 0) if request.form.get('gastos_comunes_aprox') else None
            )
            
            fecha_inicio = request.form.get('fecha_inicio_contrato')
            depto.fecha_inicio_contrato = datetime.strptime(fecha_inicio, '%Y-%m-%d').date() if fecha_inicio else None
            fecha_fin = request.form.get('fecha_fin_contrato')
            depto.fecha_fin_contrato = datetime.strptime(fecha_fin, '%Y-%m-%d').date() if fecha_fin else None
            
            db.session.add(depto)
            db.session.commit()
            flash('Departamento creado exitosamente', 'success')
            return redirect(url_for('listar_departamentos'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear departamento: {str(e)}', 'danger')
    
    return render_template('departamento_form_v2.html', departamento=None, now=datetime.now)

@app.route('/departamento/<int:id>/editar', methods=['GET', 'POST'])
def editar_departamento(id):
    depto = Departamento.query.get_or_404(id)
    if request.method == 'POST':
        try:
            depto.codigo = request.form['codigo']
            depto.tipo = request.form['tipo']
            depto.subtipo = request.form.get('subtipo')
            depto.direccion = request.form.get('direccion')
            depto.comuna = request.form.get('comuna')
            depto.region = request.form.get('region')
            depto.metros_cuadrados = float(request.form.get('metros_cuadrados', 0) or 0)
            depto.habitaciones = int(request.form.get('habitaciones', 0) or 0)
            depto.banos = int(request.form.get('banos', 0) or 0)
            depto.estacionamientos = int(request.form.get('estacionamientos', 0) or 0)
            depto.bodegas = int(request.form.get('bodegas', 0) or 0)
            depto.piso = int(request.form.get('piso', 0) or 0) if request.form.get('piso') else None
            depto.orientacion = request.form.get('orientacion')
            depto.amoblado = request.form.get('amoblado') == 'on'
            depto.caracteristicas_adicionales = request.form.get('caracteristicas_adicionales')
            depto.propietario = request.form.get('propietario')
            depto.inquilino_actual = request.form.get('inquilino_actual')
            depto.inquilino_rut = request.form.get('inquilino_rut')
            depto.inquilino_email = request.form.get('inquilino_email')
            depto.inquilino_telefono = request.form.get('inquilino_telefono')
            depto.valor_arriendo = float(request.form.get('valor_arriendo_contrato', 0) or 0)
            depto.estado = request.form.get('estado', 'Disponible')
            depto.en_venta = request.form.get('en_venta') == 'on'
            depto.valor_venta = float(request.form.get('valor_venta', 0) or 0) if request.form.get('valor_venta') else None
            depto.estado_venta = request.form.get('estado_venta')
            depto.valor_uf = float(request.form.get('valor_uf', 0) or 0) if request.form.get('valor_uf') else None
            depto.contribuciones = float(request.form.get('contribuciones', 0) or 0) if request.form.get('contribuciones') else None
            depto.gastos_comunes_aprox = float(request.form.get('gastos_comunes_aprox', 0) or 0) if request.form.get('gastos_comunes_aprox') else None
            
            fecha_inicio = request.form.get('fecha_inicio_contrato')
            depto.fecha_inicio_contrato = datetime.strptime(fecha_inicio, '%Y-%m-%d').date() if fecha_inicio else None
            fecha_fin = request.form.get('fecha_fin_contrato')
            depto.fecha_fin_contrato = datetime.strptime(fecha_fin, '%Y-%m-%d').date() if fecha_fin else None
            
            db.session.commit()
            flash('Departamento actualizado exitosamente', 'success')
            return redirect(url_for('listar_departamentos'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar departamento: {str(e)}', 'danger')
    
    return render_template('departamento_form_v2.html', departamento=depto, now=datetime.now)

@app.route('/pago/nuevo', methods=['GET', 'POST'])
def nuevo_pago():
    if request.method == 'POST':
        try:
            anio = int(request.form['anio'])
            mes = int(request.form['mes'])
            
            pago = Pago(
                departamento_id=int(request.form['departamento_id']),
                mes=mes,
                anio=anio,
                valor_arriendo=float(request.form.get('valor_arriendo', 0) or 0),
                gastos_comunes=float(request.form.get('gastos_comunes', 0) or 0),
                porcentaje_comision=float(request.form.get('porcentaje_comision', 10) or 10),
                estado_pago=request.form.get('estado_pago', 'Pendiente'),
                notas=request.form.get('notas'),
                fecha_vencimiento=date(anio, mes, 5) # Vencimiento el día 5 del mes.
            )
            
            pago.calcular_valores()
            
            fecha_pago_str = request.form.get('fecha_pago')
            if fecha_pago_str:
                pago.fecha_pago = datetime.strptime(fecha_pago_str, '%Y-%m-%d').date()
            
            db.session.add(pago)
            db.session.commit()
            flash('Pago registrado exitosamente', 'success')
            return redirect(url_for('listar_pagos'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al registrar pago: {str(e)}', 'danger')
    
    departamentos = Departamento.query.order_by(Departamento.codigo).all()
    return render_template('pago_form.html', pago=None, departamentos=departamentos, now=datetime.now)

# ... (El resto de las rutas como 'editar_pago', 'eliminar_pago', 'estadisticas', etc., no necesitan cambios urgentes, pero puedes revisarlas si quieres)

# El resto de tu app.py...
@app.route('/departamento/<int:id>/documentos')
def ver_documentos(id):
    depto = Departamento.query.get_or_404(id)
    return render_template('documentos.html', departamento=depto, documentos=depto.documentos, now=datetime.now)

@app.route('/documento/<int:id>/descargar')
def descargar_documento(id):
    doc = Documento.query.get_or_404(id)
    return send_file(os.path.join(app.root_path, doc.ruta_archivo), as_attachment=True)

@app.route('/ventas')
def listar_ventas():
    propiedades = Departamento.query.filter_by(en_venta=True).all()
    return render_template('ventas.html', propiedades=propiedades, now=datetime.now)

@app.route('/contratos/vencimientos')
def contratos_por_vencer():
    fecha_limite = datetime.now().date()
    fecha_futura = fecha_limite + timedelta(days=60)
    
    contratos = Departamento.query.filter(
        Departamento.fecha_fin_contrato != None,
        Departamento.fecha_fin_contrato <= fecha_futura,
        Departamento.fecha_fin_contrato >= fecha_limite
    ).order_by(Departamento.fecha_fin_contrato).all()
    
    return render_template('vencimientos.html', contratos=contratos, now=datetime.now)

@app.route('/departamento/<int:id>/eliminar', methods=['POST'])
def eliminar_departamento(id):
    depto = Departamento.query.get_or_404(id)
    
    try:
        for doc in depto.documentos:
            try:
                os.remove(os.path.join(app.root_path, doc.ruta_archivo))
            except OSError:
                pass
        
        db.session.delete(depto)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Departamento eliminado exitosamente'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)})

@app.route('/pagos')
def listar_pagos():
    pagos_query = db.session.query(Pago, Departamento).join(Departamento).order_by(Pago.anio.desc(), Pago.mes.desc()).all()
    
    # Recalcular multas antes de mostrar
    for pago, depto in pagos_query:
        if pago.estado_pago != 'Pagado':
            pago.calcular_valores()
    db.session.commit()

    departamentos = Departamento.query.all()
    return render_template('lista_pagos_v2.html', pagos=pagos_query, departamentos=departamentos, now=datetime.now)

@app.route('/pago/<int:id>/editar', methods=['GET', 'POST'])
def editar_pago(id):
    pago = Pago.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            pago.departamento_id = int(request.form['departamento_id'])
            pago.mes = int(request.form['mes'])
            pago.anio = int(request.form['anio'])
            pago.valor_arriendo = float(request.form.get('valor_arriendo', 0) or 0)
            pago.gastos_comunes = float(request.form.get('gastos_comunes', 0) or 0)
            pago.porcentaje_comision = float(request.form.get('porcentaje_comision', 10) or 10)
            pago.estado_pago = request.form.get('estado_pago', 'Pendiente')
            pago.notas = request.form.get('notas')
            
            # Asignar fecha de vencimiento si no existe
            if not pago.fecha_vencimiento:
                 pago.fecha_vencimiento=date(pago.anio, pago.mes, 5)

            pago.calcular_valores()
            
            fecha_pago_str = request.form.get('fecha_pago')
            pago.fecha_pago = datetime.strptime(fecha_pago_str, '%Y-%m-%d').date() if fecha_pago_str else None
            
            db.session.commit()
            flash('Pago actualizado exitosamente', 'success')
            return redirect(url_for('listar_pagos'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar pago: {str(e)}', 'danger')
    
    departamentos = Departamento.query.order_by(Departamento.codigo).all()
    return render_template('pago_form.html', pago=pago, departamentos=departamentos, now=datetime.now)

@app.route('/pago/<int:id>/eliminar', methods=['POST'])
def eliminar_pago(id):
    pago = Pago.query.get_or_404(id)
    try:
        db.session.delete(pago)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Pago eliminado exitosamente'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)})

@app.route('/pagos/<int:id>/marcar-pagado', methods=['POST'])
def marcar_pago_como_pagado(id):
    pago = Pago.query.get_or_404(id)
    try:
        pago.estado_pago = 'Pagado'
        pago.fecha_pago = datetime.now().date()
        pago.multa = 0 # Al pagar, se puede decidir si la multa se reinicia o no. Aquí la reiniciamos.
        db.session.commit()
        return jsonify({'success': True, 'message': 'Pago marcado como pagado'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)})

@app.route('/estadisticas')
def estadisticas():
    anio_actual = datetime.now().year
    stats_tipo_raw = db.session.query(Departamento.tipo, func.count(Departamento.id).label('cantidad'), func.avg(Departamento.valor_arriendo).label('arriendo_promedio')).group_by(Departamento.tipo).all()
    stats_tipo = [{'tipo': s.tipo, 'cantidad': s.cantidad, 'arriendo_promedio': float(s.arriendo_promedio or 0)} for s in stats_tipo_raw]
    ingresos_anuales_raw = db.session.query(Pago.mes, func.sum(Pago.valor_arriendo).label('total_arriendo'), func.sum(Pago.gastos_comunes).label('total_gastos'), func.sum(Pago.comision).label('total_comision'), func.sum(Pago.deposito).label('total_deposito')).filter(Pago.anio == anio_actual, Pago.estado_pago == 'Pagado').group_by(Pago.mes).order_by(Pago.mes).all()
    ingresos_anuales = [{'mes': i.mes, 'total_arriendo': float(i.total_arriendo or 0), 'total_gastos': float(i.total_gastos or 0), 'total_comision': float(i.total_comision or 0), 'total_deposito': float(i.total_deposito or 0)} for i in ingresos_anuales_raw]
    total_deptos = Departamento.query.filter_by(tipo='Departamento').count()
    deptos_ocupados = Departamento.query.filter_by(tipo='Departamento', estado='Arrendado').count()
    tasa_ocupacion = (deptos_ocupados / total_deptos * 100) if total_deptos > 0 else 0
    pagos_pendientes = db.session.query(func.count(Pago.id).label('cantidad'), func.sum(Pago.valor_arriendo).label('total')).filter_by(estado_pago='Pendiente').first()
    propiedades_venta = Departamento.query.filter_by(en_venta=True).count()
    valor_total_venta = db.session.query(func.sum(Departamento.valor_venta)).filter_by(en_venta=True).scalar() or 0
    return render_template('estadisticas.html', stats_tipo=stats_tipo, ingresos_anuales=ingresos_anuales, tasa_ocupacion=tasa_ocupacion, pagos_pendientes=pagos_pendientes, propiedades_venta=propiedades_venta, valor_total_venta=valor_total_venta, anio_actual=anio_actual, now=datetime.now)

@app.route('/api/ingresos-mensuales')
def api_ingresos_mensuales():
    anio = request.args.get('anio', datetime.now().year, type=int)
    data = db.session.query(Pago.mes, func.sum(Pago.valor_arriendo).label('total')).filter(Pago.anio == anio, Pago.estado_pago == 'Pagado').group_by(Pago.mes).order_by(Pago.mes).all()
    meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
    resultado = {'labels': [meses[d.mes-1] for d in data], 'data': [float(d.total) for d in data]}
    return jsonify(resultado)

@app.route('/api/ocupacion')
def api_ocupacion():
    ocupacion = db.session.query(Departamento.estado, func.count(Departamento.id).label('cantidad')).group_by(Departamento.estado).all()
    resultado = {'labels': [o.estado for o in ocupacion], 'data': [o.cantidad for o in ocupacion]}
    return jsonify(resultado)

def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos inicializada")

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
