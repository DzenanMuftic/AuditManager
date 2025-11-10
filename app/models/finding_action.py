from datetime import datetime
from app import db

class FindingAction(db.Model):
    __tablename__ = 'finding_actions'

    id = db.Column(db.Integer, primary_key=True)
    action = db.Column(db.Text, nullable=False)
    action_comment = db.Column(db.String(255))
    date_action_assigned = db.Column(db.Date)
    action_target_completion_date = db.Column(db.Date)
    date_action_completed = db.Column(db.Date)

    # Foreign keys
    audit_finding_id = db.Column(db.Integer, db.ForeignKey('audit_findings.id'), nullable=False)
    assigned_to_id = db.Column(db.Integer, db.ForeignKey('employees.id'), nullable=False)

    # Audit fields
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    modified_by = db.Column(db.String(255))
    modified_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    audit_finding = db.relationship('AuditFinding', back_populates='finding_actions')
    assigned_to = db.relationship('Employee', back_populates='finding_actions', foreign_keys=[assigned_to_id])

    @property
    def is_completed(self):
        """Check if action is completed"""
        return self.date_action_completed is not None

    def __repr__(self):
        return f'<FindingAction {self.id}>'
