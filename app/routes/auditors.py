from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Auditor, Employee, AuditAuditor, Audit
from datetime import datetime

bp = Blueprint('auditors', __name__, url_prefix='/auditors')

@bp.route('/')
@login_required
def list():
    """List all auditors"""
    page = request.args.get('page', 1, type=int)
    auditors = Auditor.query.join(Employee).order_by(Employee.last_name, Employee.first_name)\
        .paginate(page=page, per_page=20, error_out=False)

    return render_template('auditors/list.html', auditors=auditors)

@bp.route('/<int:id>')
@login_required
def view(id):
    """View auditor details"""
    auditor = Auditor.query.get_or_404(id)
    # Get all audits this auditor has been assigned to
    audits = db.session.query(Audit).join(AuditAuditor).filter(AuditAuditor.auditor_id == auditor.id)\
        .order_by(Audit.scheduled_date.desc()).all()

    return render_template('auditors/view.html', auditor=auditor, audits=audits)

@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    """Create new auditor"""
    if request.method == 'POST':
        # Check if this employee is already an auditor
        existing = Auditor.query.filter_by(employee_id=request.form['employee_id']).first()
        if existing:
            flash('This employee is already registered as an auditor!', 'warning')
            return redirect(url_for('auditors.create'))

        auditor = Auditor(
            employee_id=request.form['employee_id'],
            created_by=current_user.username,
            modified_by=current_user.username
        )

        if request.form.get('date_trained'):
            auditor.date_trained = datetime.strptime(request.form['date_trained'], '%Y-%m-%d').date()

        db.session.add(auditor)
        db.session.commit()
        flash('Auditor created successfully!', 'success')
        return redirect(url_for('auditors.view', id=auditor.id))

    employees = Employee.query.filter_by(current=True).order_by(Employee.last_name, Employee.first_name).all()
    return render_template('auditors/create.html', employees=employees)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    """Edit auditor"""
    auditor = Auditor.query.get_or_404(id)

    if request.method == 'POST':
        if request.form.get('date_trained'):
            auditor.date_trained = datetime.strptime(request.form['date_trained'], '%Y-%m-%d').date()
        else:
            auditor.date_trained = None

        auditor.modified_by = current_user.username
        db.session.commit()
        flash('Auditor updated successfully!', 'success')
        return redirect(url_for('auditors.view', id=auditor.id))

    return render_template('auditors/edit.html', auditor=auditor)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    """Delete auditor"""
    auditor = Auditor.query.get_or_404(id)
    db.session.delete(auditor)
    db.session.commit()
    flash('Auditor deleted successfully!', 'success')
    return redirect(url_for('auditors.list'))
