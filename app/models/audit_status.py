from datetime import datetime
from app import db

class AuditStatus(db.Model):
    __tablename__ = 'audit_statuses'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text)

    # Audit fields
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    modified_by = db.Column(db.String(255))
    modified_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    audits = db.relationship('Audit', back_populates='audit_status')

    def __repr__(self):
        return f'<AuditStatus {self.name}>'
