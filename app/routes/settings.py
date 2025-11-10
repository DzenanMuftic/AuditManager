from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Employee, AuditType, AuditStatus

bp = Blueprint('settings', __name__, url_prefix='/settings')

@bp.route('/')
@login_required
def index():
    """Settings page"""
    return render_template('settings/index.html')

# Employee Management
@bp.route('/employees')
@login_required
def employees():
    """List all employees"""
    page = request.args.get('page', 1, type=int)
    employees = Employee.query.order_by(Employee.last_name, Employee.first_name)\
        .paginate(page=page, per_page=20, error_out=False)

    return render_template('settings/employees.html', employees=employees)

@bp.route('/employees/create', methods=['GET', 'POST'])
@login_required
def create_employee():
    """Create new employee"""
    if request.method == 'POST':
        # Check if username already exists
        existing = Employee.query.filter_by(username=request.form['username']).first()
        if existing:
            flash('Username already exists!', 'danger')
            return redirect(url_for('settings.create_employee'))

        employee = Employee(
            first_name=request.form['first_name'],
            last_name=request.form['last_name'],
            username=request.form['username'],
            email=request.form['email'],
            current=request.form.get('current') == 'on',
            created_by=current_user.username,
            modified_by=current_user.username
        )

        # Set password if provided
        if request.form.get('password'):
            employee.set_password(request.form['password'])

        db.session.add(employee)
        db.session.commit()
        flash('Employee created successfully!', 'success')
        return redirect(url_for('settings.employees'))

    return render_template('settings/employee_create.html')

@bp.route('/employees/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_employee(id):
    """Edit employee"""
    employee = Employee.query.get_or_404(id)

    if request.method == 'POST':
        # Check username uniqueness
        existing = Employee.query.filter(Employee.username == request.form['username'], Employee.id != id).first()
        if existing:
            flash('Username already exists!', 'danger')
            return redirect(url_for('settings.edit_employee', id=id))

        employee.first_name = request.form['first_name']
        employee.last_name = request.form['last_name']
        employee.username = request.form['username']
        employee.email = request.form['email']
        employee.current = request.form.get('current') == 'on'
        employee.modified_by = current_user.username

        # Update password if provided
        if request.form.get('password'):
            employee.set_password(request.form['password'])

        db.session.commit()
        flash('Employee updated successfully!', 'success')
        return redirect(url_for('settings.employees'))

    return render_template('settings/employee_edit.html', employee=employee)

# Audit Type Management
@bp.route('/audit-types')
@login_required
def audit_types():
    """List all audit types"""
    types = AuditType.query.order_by(AuditType.name).all()
    return render_template('settings/audit_types.html', audit_types=types)

@bp.route('/audit-types/create', methods=['POST'])
@login_required
def create_audit_type():
    """Create new audit type"""
    audit_type = AuditType(
        name=request.form['name'],
        description=request.form.get('description'),
        created_by=current_user.username,
        modified_by=current_user.username
    )
    db.session.add(audit_type)
    db.session.commit()
    flash('Audit type created successfully!', 'success')
    return redirect(url_for('settings.audit_types'))

@bp.route('/audit-types/<int:id>/delete', methods=['POST'])
@login_required
def delete_audit_type(id):
    """Delete audit type"""
    audit_type = AuditType.query.get_or_404(id)
    db.session.delete(audit_type)
    db.session.commit()
    flash('Audit type deleted successfully!', 'success')
    return redirect(url_for('settings.audit_types'))

# Audit Status Management
@bp.route('/audit-statuses')
@login_required
def audit_statuses():
    """List all audit statuses"""
    statuses = AuditStatus.query.order_by(AuditStatus.name).all()
    return render_template('settings/audit_statuses.html', audit_statuses=statuses)

@bp.route('/audit-statuses/create', methods=['POST'])
@login_required
def create_audit_status():
    """Create new audit status"""
    audit_status = AuditStatus(
        name=request.form['name'],
        description=request.form.get('description'),
        created_by=current_user.username,
        modified_by=current_user.username
    )
    db.session.add(audit_status)
    db.session.commit()
    flash('Audit status created successfully!', 'success')
    return redirect(url_for('settings.audit_statuses'))

@bp.route('/audit-statuses/<int:id>/delete', methods=['POST'])
@login_required
def delete_audit_status(id):
    """Delete audit status"""
    audit_status = AuditStatus.query.get_or_404(id)
    db.session.delete(audit_status)
    db.session.commit()
    flash('Audit status deleted successfully!', 'success')
    return redirect(url_for('settings.audit_statuses'))
