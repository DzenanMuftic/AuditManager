from datetime import datetime
from app import db

class Auditor(db.Model):
    __tablename__ = 'auditors'

    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.id'), nullable=False)
    date_trained = db.Column(db.Date)

    # Audit fields
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    modified_by = db.Column(db.String(255))
    modified_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    employee = db.relationship('Employee', back_populates='auditors')
    audit_auditors = db.relationship('AuditAuditor', back_populates='auditor', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Auditor {self.employee.full_name if self.employee else self.id}>'
