from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import AuditFinding, Audit, Employee, FindingAction
from app.utils.email import send_finding_assignment_email, send_action_assignment_email
from datetime import datetime

bp = Blueprint('findings', __name__, url_prefix='/findings')

@bp.route('/')
@login_required
def list():
    """List all audit findings"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')

    query = AuditFinding.query
    if search:
        query = query.filter(
            (AuditFinding.finding_reference.ilike(f'%{search}%')) |
            (AuditFinding.finding_description.ilike(f'%{search}%'))
        )

    findings = query.order_by(AuditFinding.finding_date.desc()).paginate(
        page=page, per_page=20, error_out=False
    )

    return render_template('findings/list.html', findings=findings, search=search)

@bp.route('/my')
@login_required
def my_findings():
    """List findings assigned to current user"""
    page = request.args.get('page', 1, type=int)
    findings = AuditFinding.query.filter_by(assigned_to_id=current_user.id)\
        .order_by(AuditFinding.finding_date.desc())\
        .paginate(page=page, per_page=20, error_out=False)

    return render_template('findings/my_findings.html', findings=findings)

@bp.route('/my-actions')
@login_required
def my_actions():
    """List finding actions assigned to current user"""
    page = request.args.get('page', 1, type=int)
    actions = FindingAction.query.filter_by(assigned_to_id=current_user.id)\
        .order_by(FindingAction.created_at.desc())\
        .paginate(page=page, per_page=20, error_out=False)

    return render_template('findings/my_actions.html', actions=actions)

@bp.route('/<int:id>')
@login_required
def view(id):
    """View finding details"""
    finding = AuditFinding.query.get_or_404(id)
    return render_template('findings/view.html', finding=finding)

@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    """Create new audit finding"""
    if request.method == 'POST':
        finding = AuditFinding(
            finding_reference=request.form['finding_reference'],
            finding_description=request.form['finding_description'],
            finding_date=datetime.strptime(request.form['finding_date'], '%Y-%m-%d').date(),
            target_resolution_date=datetime.strptime(request.form['target_resolution_date'], '%Y-%m-%d').date(),
            audit_id=request.form.get('audit_id') or None,
            assigned_to_id=request.form.get('assigned_to_id') or None,
            finding_impact_assessment=request.form.get('finding_impact_assessment'),
            immediate_action=request.form.get('immediate_action'),
            notes=request.form.get('notes'),
            created_by=current_user.username,
            modified_by=current_user.username
        )

        db.session.add(finding)
        db.session.commit()

        # Send email notification if assigned
        if finding.assigned_to:
            send_finding_assignment_email(finding, finding.assigned_to)

        flash('Audit finding created successfully!', 'success')
        return redirect(url_for('findings.view', id=finding.id))

    audits = Audit.query.order_by(Audit.audit_code).all()
    employees = Employee.query.filter_by(current=True).order_by(Employee.last_name, Employee.first_name).all()
    return render_template('findings/create.html', audits=audits, employees=employees)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    """Edit audit finding"""
    finding = AuditFinding.query.get_or_404(id)
    old_assigned_to_id = finding.assigned_to_id

    if request.method == 'POST':
        finding.finding_reference = request.form['finding_reference']
        finding.finding_description = request.form['finding_description']
        finding.finding_date = datetime.strptime(request.form['finding_date'], '%Y-%m-%d').date()
        finding.target_resolution_date = datetime.strptime(request.form['target_resolution_date'], '%Y-%m-%d').date()
        finding.audit_id = request.form.get('audit_id') or None
        finding.assigned_to_id = request.form.get('assigned_to_id') or None
        finding.finding_impact_assessment = request.form.get('finding_impact_assessment')
        finding.immediate_action = request.form.get('immediate_action')
        finding.corrective_and_preventative_action = request.form.get('corrective_and_preventative_action')
        finding.notes = request.form.get('notes')
        finding.modified_by = current_user.username

        # Handle CAPA date
        if request.form.get('corrective_and_preventative_action_target_date'):
            finding.corrective_and_preventative_action_target_date = datetime.strptime(
                request.form['corrective_and_preventative_action_target_date'], '%Y-%m-%d').date()

        db.session.commit()

        # Send email if assignment changed
        if finding.assigned_to_id and finding.assigned_to_id != old_assigned_to_id:
            send_finding_assignment_email(finding, finding.assigned_to)

        flash('Audit finding updated successfully!', 'success')
        return redirect(url_for('findings.view', id=finding.id))

    audits = Audit.query.order_by(Audit.audit_code).all()
    employees = Employee.query.filter_by(current=True).order_by(Employee.last_name, Employee.first_name).all()
    return render_template('findings/edit.html', finding=finding, audits=audits, employees=employees)

@bp.route('/<int:id>/close', methods=['POST'])
@login_required
def close_finding(id):
    """Close an audit finding"""
    finding = AuditFinding.query.get_or_404(id)
    finding.date_finding_closed = datetime.utcnow().date()
    finding.modified_by = current_user.username
    db.session.commit()
    flash('Audit finding closed successfully!', 'success')
    return redirect(url_for('findings.view', id=finding.id))

@bp.route('/<int:finding_id>/actions/create', methods=['POST'])
@login_required
def create_action(finding_id):
    """Create a finding action"""
    finding = AuditFinding.query.get_or_404(finding_id)

    action = FindingAction(
        action=request.form['action'],
        action_comment=request.form.get('action_comment'),
        date_action_assigned=datetime.utcnow().date(),
        audit_finding_id=finding.id,
        assigned_to_id=request.form['assigned_to_id'],
        created_by=current_user.username,
        modified_by=current_user.username
    )

    if request.form.get('action_target_completion_date'):
        action.action_target_completion_date = datetime.strptime(
            request.form['action_target_completion_date'], '%Y-%m-%d').date()

    db.session.add(action)
    db.session.commit()

    # Send email notification
    send_action_assignment_email(action, action.assigned_to)

    flash('Finding action created successfully!', 'success')
    return redirect(url_for('findings.view', id=finding.id))

@bp.route('/actions/<int:id>/complete', methods=['POST'])
@login_required
def complete_action(id):
    """Mark a finding action as complete"""
    action = FindingAction.query.get_or_404(id)
    action.date_action_completed = datetime.utcnow().date()
    action.modified_by = current_user.username
    db.session.commit()
    flash('Finding action marked as complete!', 'success')
    return redirect(url_for('findings.view', id=action.audit_finding_id))
