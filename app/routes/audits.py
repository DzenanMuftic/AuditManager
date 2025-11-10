from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Audit, AuditType, AuditStatus, Auditor, AuditAuditor, AuditFinding
from datetime import datetime

bp = Blueprint('audits', __name__, url_prefix='/audits')

@bp.route('/')
@login_required
def list():
    """List all audits"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')

    query = Audit.query
    if search:
        query = query.filter(
            (Audit.audit_code.ilike(f'%{search}%')) |
            (Audit.audit_description.ilike(f'%{search}%'))
        )

    audits = query.order_by(Audit.scheduled_date.desc()).paginate(
        page=page, per_page=20, error_out=False
    )

    return render_template('audits/list.html', audits=audits, search=search)

@bp.route('/<int:id>')
@login_required
def view(id):
    """View audit details"""
    audit = Audit.query.get_or_404(id)
    return render_template('audits/view.html', audit=audit)

@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    """Create new audit"""
    if request.method == 'POST':
        audit = Audit(
            audit_code=request.form['audit_code'],
            audit_description=request.form['audit_description'],
            scheduled_date=datetime.strptime(request.form['scheduled_date'], '%Y-%m-%d').date(),
            audit_type_id=request.form.get('audit_type_id') or None,
            audit_status_id=request.form.get('audit_status_id') or None,
            created_by=current_user.username,
            modified_by=current_user.username
        )

        # Validate dates if provided
        if request.form.get('date_started'):
            audit.date_started = datetime.strptime(request.form['date_started'], '%Y-%m-%d').date()
        if request.form.get('date_completed'):
            audit.date_completed = datetime.strptime(request.form['date_completed'], '%Y-%m-%d').date()

        errors = audit.validate_dates()
        if errors:
            for error in errors:
                flash(error, 'danger')
        else:
            db.session.add(audit)
            db.session.commit()
            flash('Audit created successfully!', 'success')
            return redirect(url_for('audits.view', id=audit.id))

    audit_types = AuditType.query.all()
    audit_statuses = AuditStatus.query.all()
    return render_template('audits/create.html', audit_types=audit_types, audit_statuses=audit_statuses)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    """Edit audit"""
    audit = Audit.query.get_or_404(id)

    if request.method == 'POST':
        audit.audit_code = request.form['audit_code']
        audit.audit_description = request.form['audit_description']
        audit.scheduled_date = datetime.strptime(request.form['scheduled_date'], '%Y-%m-%d').date()
        audit.audit_type_id = request.form.get('audit_type_id') or None
        audit.audit_status_id = request.form.get('audit_status_id') or None
        audit.modified_by = current_user.username

        if request.form.get('date_started'):
            audit.date_started = datetime.strptime(request.form['date_started'], '%Y-%m-%d').date()
        else:
            audit.date_started = None

        if request.form.get('date_completed'):
            audit.date_completed = datetime.strptime(request.form['date_completed'], '%Y-%m-%d').date()
        else:
            audit.date_completed = None

        errors = audit.validate_dates()
        if errors:
            for error in errors:
                flash(error, 'danger')
        else:
            db.session.commit()
            flash('Audit updated successfully!', 'success')
            return redirect(url_for('audits.view', id=audit.id))

    audit_types = AuditType.query.all()
    audit_statuses = AuditStatus.query.all()
    return render_template('audits/edit.html', audit=audit, audit_types=audit_types, audit_statuses=audit_statuses)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    """Delete audit"""
    audit = Audit.query.get_or_404(id)
    db.session.delete(audit)
    db.session.commit()
    flash('Audit deleted successfully!', 'success')
    return redirect(url_for('audits.list'))
