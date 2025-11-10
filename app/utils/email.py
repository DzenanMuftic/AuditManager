from flask import current_app, render_template
from flask_mail import Message
from app import mail
import logging

logger = logging.getLogger(__name__)

def send_email(subject, recipients, text_body=None, html_body=None):
    """Send email to recipients"""
    try:
        msg = Message(
            subject=subject,
            recipients=recipients if isinstance(recipients, list) else [recipients],
            sender=current_app.config['MAIL_DEFAULT_SENDER']
        )

        if text_body:
            msg.body = text_body
        if html_body:
            msg.html = html_body

        mail.send(msg)
        logger.info(f"Email sent to {recipients}: {subject}")
        return True
    except Exception as e:
        logger.error(f"Failed to send email: {str(e)}")
        return False

def send_finding_assignment_email(finding, employee):
    """Send email when an audit finding is assigned to an employee"""
    subject = f"Audit Finding Assigned: {finding.finding_reference}"

    html_body = f"""
    <html>
    <body>
        <h2>Audit Finding Assignment</h2>
        <p>Dear {employee.full_name},</p>
        <p>You have been assigned to investigate and resolve the following audit finding:</p>

        <table style="border-collapse: collapse; margin: 20px 0;">
            <tr><th style="text-align: left; padding-right: 20px;">Reference:</th><td>{finding.finding_reference}</td></tr>
            <tr><th style="text-align: left; padding-right: 20px;">Description:</th><td>{finding.finding_description}</td></tr>
            <tr><th style="text-align: left; padding-right: 20px;">Finding Date:</th><td>{finding.finding_date}</td></tr>
            <tr><th style="text-align: left; padding-right: 20px;">Target Resolution:</th><td>{finding.target_resolution_date}</td></tr>
        </table>

        <p>Please log in to the Audit Manager to review and take action on this finding.</p>

        <p>Best regards,<br>Audit Management System</p>
    </body>
    </html>
    """

    text_body = f"""
    Audit Finding Assignment

    Dear {employee.full_name},

    You have been assigned to investigate and resolve the following audit finding:

    Reference: {finding.finding_reference}
    Description: {finding.finding_description}
    Finding Date: {finding.finding_date}
    Target Resolution: {finding.target_resolution_date}

    Please log in to the Audit Manager to review and take action on this finding.

    Best regards,
    Audit Management System
    """

    return send_email(subject, employee.email, text_body, html_body)

def send_action_assignment_email(action, employee):
    """Send email when a finding action is assigned to an employee"""
    subject = f"Finding Action Assigned: {action.audit_finding.finding_reference}"

    html_body = f"""
    <html>
    <body>
        <h2>Finding Action Assignment</h2>
        <p>Dear {employee.full_name},</p>
        <p>You have been assigned a corrective action for audit finding {action.audit_finding.finding_reference}:</p>

        <table style="border-collapse: collapse; margin: 20px 0;">
            <tr><th style="text-align: left; padding-right: 20px;">Action:</th><td>{action.action}</td></tr>
            <tr><th style="text-align: left; padding-right: 20px;">Comment:</th><td>{action.action_comment or 'N/A'}</td></tr>
            <tr><th style="text-align: left; padding-right: 20px;">Target Completion:</th><td>{action.action_target_completion_date or 'Not set'}</td></tr>
        </table>

        <p>Please log in to the Audit Manager to review and complete this action.</p>

        <p>Best regards,<br>Audit Management System</p>
    </body>
    </html>
    """

    text_body = f"""
    Finding Action Assignment

    Dear {employee.full_name},

    You have been assigned a corrective action for audit finding {action.audit_finding.finding_reference}:

    Action: {action.action}
    Comment: {action.action_comment or 'N/A'}
    Target Completion: {action.action_target_completion_date or 'Not set'}

    Please log in to the Audit Manager to review and complete this action.

    Best regards,
    Audit Management System
    """

    return send_email(subject, employee.email, text_body, html_body)
