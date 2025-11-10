from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Audit, AuditFinding, FindingAction
from sqlalchemy import func

bp = Blueprint('main', __name__)

@bp.route('/')
@login_required
def index():
    """Home page dashboard"""
    # Get statistics
    total_audits = Audit.query.count()
    total_findings = AuditFinding.query.count()
    my_findings = AuditFinding.query.filter_by(assigned_to_id=current_user.id).count()
    my_actions = FindingAction.query.filter_by(assigned_to_id=current_user.id).count()

    # Get open findings (not closed)
    open_findings = AuditFinding.query.filter(AuditFinding.date_finding_closed.is_(None)).count()

    # Get recent audits
    recent_audits = Audit.query.order_by(Audit.scheduled_date.desc()).limit(5).all()

    return render_template('main/index.html',
                         total_audits=total_audits,
                         total_findings=total_findings,
                         my_findings=my_findings,
                         my_actions=my_actions,
                         open_findings=open_findings,
                         recent_audits=recent_audits)
