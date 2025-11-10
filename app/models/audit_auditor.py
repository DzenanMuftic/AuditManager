from datetime import datetime
from app import db

class AuditAuditor(db.Model):
    """Junction table for many-to-many relationship between Audits and Auditors"""
    __tablename__ = 'audit_auditors'

    id = db.Column(db.Integer, primary_key=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    auditor_id = db.Column(db.Integer, db.ForeignKey('auditors.id'), nullable=False)

    # Audit fields
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    audit = db.relationship('Audit', back_populates='audit_auditors')
    auditor = db.relationship('Auditor', back_populates='audit_auditors')

    # Ensure unique audit-auditor combinations
    __table_args__ = (db.UniqueConstraint('audit_id', 'auditor_id', name='_audit_auditor_uc'),)

    def __repr__(self):
        return f'<AuditAuditor audit_id={self.audit_id} auditor_id={self.auditor_id}>'
