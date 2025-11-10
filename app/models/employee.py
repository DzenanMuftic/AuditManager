from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db

class Employee(UserMixin, db.Model):
    __tablename__ = 'employees'

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(75), nullable=False)
    last_name = db.Column(db.String(75), nullable=False)
    username = db.Column(db.String(75), unique=True, nullable=False, index=True)
    email = db.Column(db.String(255), nullable=False)
    password_hash = db.Column(db.String(255))
    current = db.Column(db.Boolean, default=True, nullable=False)

    # Audit fields
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    modified_by = db.Column(db.String(255))
    modified_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    auditors = db.relationship('Auditor', back_populates='employee', cascade='all, delete-orphan')
    audit_findings = db.relationship('AuditFinding', back_populates='assigned_to', foreign_keys='AuditFinding.assigned_to_id')
    finding_actions = db.relationship('FindingAction', back_populates='assigned_to', foreign_keys='FindingAction.assigned_to_id')

    def set_password(self, password):
        """Set password hash"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Check password against hash"""
        return check_password_hash(self.password_hash, password)

    @property
    def full_name(self):
        """Return full name"""
        return f"{self.first_name} {self.last_name}"

    def __repr__(self):
        return f'<Employee {self.username}>'
