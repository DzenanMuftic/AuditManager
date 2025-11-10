from datetime import datetime
from app import db

class Audit(db.Model):
    __tablename__ = 'audits'

    id = db.Column(db.Integer, primary_key=True)
    audit_code = db.Column(db.String(50), nullable=False, unique=True, index=True)
    audit_description = db.Column(db.String(255), nullable=False)
    scheduled_date = db.Column(db.Date, nullable=False)
    date_started = db.Column(db.Date)
    date_completed = db.Column(db.Date)

    # Foreign keys
    audit_type_id = db.Column(db.Integer, db.ForeignKey('audit_types.id'))
    audit_status_id = db.Column(db.Integer, db.ForeignKey('audit_statuses.id'))

    # Audit fields
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    modified_by = db.Column(db.String(255))
    modified_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    audit_type = db.relationship('AuditType', back_populates='audits')
    audit_status = db.relationship('AuditStatus', back_populates='audits')
    audit_auditors = db.relationship('AuditAuditor', back_populates='audit', cascade='all, delete-orphan')
    audit_findings = db.relationship('AuditFinding', back_populates='audit', cascade='all, delete-orphan')

    def validate_dates(self):
        """Validate that dates are in correct order"""
        errors = []
        if self.date_started and self.date_completed:
            if self.date_completed < self.date_started:
                errors.append("Completion date cannot be before start date")
        return errors

    def __repr__(self):
        return f'<Audit {self.audit_code}>'
