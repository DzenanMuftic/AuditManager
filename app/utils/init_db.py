from flask import current_app
from app import db
from app.models import Employee, AuditType, AuditStatus
import logging

logger = logging.getLogger(__name__)

def init_database():
    """Initialize database with default data"""
    try:
        # Create admin user if it doesn't exist
        admin = Employee.query.filter_by(username=current_app.config['ADMIN_USERNAME']).first()
        if not admin:
            admin = Employee(
                username=current_app.config['ADMIN_USERNAME'],
                email=current_app.config['ADMIN_EMAIL'],
                first_name=current_app.config['ADMIN_FIRST_NAME'],
                last_name=current_app.config['ADMIN_LAST_NAME'],
                current=True,
                created_by='system'
            )
            admin.set_password(current_app.config['ADMIN_PASSWORD'])
            db.session.add(admin)
            logger.info(f"Created admin user: {admin.username}")

        # Create default audit types if they don't exist
        default_audit_types = [
            {'name': 'Internal Audit', 'description': 'Internal compliance audit'},
            {'name': 'External Audit', 'description': 'Third-party or regulatory audit'},
            {'name': 'ISO Audit', 'description': 'ISO standards compliance audit'},
            {'name': 'Safety Audit', 'description': 'Health and safety audit'},
            {'name': 'Quality Audit', 'description': 'Quality management system audit'},
        ]

        for at in default_audit_types:
            if not AuditType.query.filter_by(name=at['name']).first():
                audit_type = AuditType(**at, created_by='system')
                db.session.add(audit_type)
                logger.info(f"Created audit type: {at['name']}")

        # Create default audit statuses if they don't exist
        default_audit_statuses = [
            {'name': 'Scheduled', 'description': 'Audit scheduled but not started'},
            {'name': 'In Progress', 'description': 'Audit currently in progress'},
            {'name': 'Completed', 'description': 'Audit completed'},
            {'name': 'Cancelled', 'description': 'Audit cancelled'},
        ]

        for ast in default_audit_statuses:
            if not AuditStatus.query.filter_by(name=ast['name']).first():
                audit_status = AuditStatus(**ast, created_by='system')
                db.session.add(audit_status)
                logger.info(f"Created audit status: {ast['name']}")

        db.session.commit()
        logger.info("Database initialized successfully")

    except Exception as e:
        db.session.rollback()
        logger.error(f"Error initializing database: {str(e)}")
        raise
