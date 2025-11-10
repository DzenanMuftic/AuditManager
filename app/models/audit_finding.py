from datetime import datetime
from app import db

class AuditFinding(db.Model):
    __tablename__ = 'audit_findings'

    id = db.Column(db.Integer, primary_key=True)
    finding_reference = db.Column(db.String(50), nullable=False, unique=True, index=True)
    finding_description = db.Column(db.Text, nullable=False)
    finding_date = db.Column(db.Date, nullable=False)
    target_resolution_date = db.Column(db.Date, nullable=False)

    # Impact and actions
    finding_impact_assessment = db.Column(db.Text)
    immediate_action = db.Column(db.Text)
    corrective_and_preventative_action = db.Column(db.Text)
    corrective_and_preventative_action_target_date = db.Column(db.Date)
    date_corrective_and_preventative_action_closed = db.Column(db.Date)
    date_finding_closed = db.Column(db.Date)

    # Notes
    notes = db.Column(db.Text)

    # Foreign keys
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'))
    assigned_to_id = db.Column(db.Integer, db.ForeignKey('employees.id'))

    # Audit fields
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    modified_by = db.Column(db.String(255))
    modified_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    audit = db.relationship('Audit', back_populates='audit_findings')
    assigned_to = db.relationship('Employee', back_populates='audit_findings', foreign_keys=[assigned_to_id])
    finding_actions = db.relationship('FindingAction', back_populates='audit_finding', cascade='all, delete-orphan')

    @property
    def is_closed(self):
        """Check if finding is closed"""
        return self.date_finding_closed is not None

    def __repr__(self):
        return f'<AuditFinding {self.finding_reference}>'
