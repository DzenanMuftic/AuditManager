#!/usr/bin/env python3
"""
Load Demo Data - Bank Deposit Process Audit
"""
import os
import sys
from datetime import datetime, timedelta
from app import create_app, db
from app.models import (
    Employee, AuditType, AuditStatus, Auditor, Audit,
    AuditAuditor, AuditFinding, FindingAction
)

def load_demo_data():
    """Load comprehensive demo data for bank deposit process audit"""

    print("=" * 60)
    print("Loading Bank Deposit Process Audit Demo Data")
    print("=" * 60)

    # Create employees
    print("\n1. Creating employees...")
    employees_data = [
        {"username": "john.smith", "email": "john.smith@bank.com", "first_name": "John", "last_name": "Smith", "password": "password123"},
        {"username": "sarah.jones", "email": "sarah.jones@bank.com", "first_name": "Sarah", "last_name": "Jones", "password": "password123"},
        {"username": "michael.brown", "email": "michael.brown@bank.com", "first_name": "Michael", "last_name": "Brown", "password": "password123"},
        {"username": "lisa.wilson", "email": "lisa.wilson@bank.com", "first_name": "Lisa", "last_name": "Wilson", "password": "password123"},
        {"username": "david.taylor", "email": "david.taylor@bank.com", "first_name": "David", "last_name": "Taylor", "password": "password123"},
        {"username": "emma.davis", "email": "emma.davis@bank.com", "first_name": "Emma", "last_name": "Davis", "password": "password123"},
    ]

    employees = {}
    for emp_data in employees_data:
        existing = Employee.query.filter_by(username=emp_data['username']).first()
        if not existing:
            emp = Employee(
                username=emp_data['username'],
                email=emp_data['email'],
                first_name=emp_data['first_name'],
                last_name=emp_data['last_name'],
                current=True,
                created_by='system'
            )
            emp.set_password(emp_data['password'])
            db.session.add(emp)
            db.session.flush()
            employees[emp_data['username']] = emp
            print(f"   ✓ Created employee: {emp.full_name}")
        else:
            employees[emp_data['username']] = existing
            print(f"   - Employee already exists: {existing.full_name}")

    db.session.commit()

    # Create auditors
    print("\n2. Creating auditors...")
    auditors = {}
    auditor_usernames = ["john.smith", "sarah.jones"]
    for username in auditor_usernames:
        existing = Auditor.query.filter_by(employee_id=employees[username].id).first()
        if not existing:
            auditor = Auditor(
                employee_id=employees[username].id,
                date_trained=datetime.now().date() - timedelta(days=180),
                created_by='system'
            )
            db.session.add(auditor)
            db.session.flush()
            auditors[username] = auditor
            print(f"   ✓ Created auditor: {employees[username].full_name}")
        else:
            auditors[username] = existing
            print(f"   - Auditor already exists: {employees[username].full_name}")

    db.session.commit()

    # Get audit types and statuses
    internal_audit = AuditType.query.filter_by(name='Internal Audit').first()
    in_progress = AuditStatus.query.filter_by(name='In Progress').first()
    completed = AuditStatus.query.filter_by(name='Completed').first()

    # Create main audit
    print("\n3. Creating Bank Deposit Process Audit...")
    audit = Audit.query.filter_by(audit_code='AUD-2024-001').first()
    if not audit:
        audit = Audit(
            audit_code='AUD-2024-001',
            audit_description='Comprehensive Audit of Bank Deposit Processing System - Internal Controls and Compliance Review',
            scheduled_date=datetime.now().date() - timedelta(days=30),
            date_started=datetime.now().date() - timedelta(days=25),
            audit_type_id=internal_audit.id if internal_audit else None,
            audit_status_id=in_progress.id if in_progress else None,
            created_by='system',
            modified_by='system'
        )
        db.session.add(audit)
        db.session.flush()
        print(f"   ✓ Created audit: {audit.audit_code}")
    else:
        print(f"   - Audit already exists: {audit.audit_code}")

    # Assign auditors to audit
    for username in auditor_usernames:
        existing = AuditAuditor.query.filter_by(
            audit_id=audit.id,
            auditor_id=auditors[username].id
        ).first()
        if not existing:
            aa = AuditAuditor(
                audit_id=audit.id,
                auditor_id=auditors[username].id,
                created_by='system'
            )
            db.session.add(aa)
            print(f"   ✓ Assigned auditor: {employees[username].full_name}")

    db.session.commit()

    # Create detailed audit findings
    print("\n4. Creating audit findings with control points...")

    findings_data = [
        {
            "reference": "AUD-2024-001-F001",
            "description": "Customer Identity Verification - KYC Documentation Incomplete: During review of 50 deposit accounts opened in Q4 2023, 12 accounts (24%) were missing complete KYC documentation. Specifically: 8 accounts lacked proof of address, 3 accounts had expired ID documents, and 1 account was missing the customer signature on the KYC form. Internal Procedure Reference: IP-CDD-001 'Customer Due Diligence and KYC Requirements'",
            "date": datetime.now().date() - timedelta(days=20),
            "target_date": datetime.now().date() + timedelta(days=10),
            "assigned_to": "michael.brown",
            "impact": "HIGH RISK - Non-compliance with regulatory KYC requirements (Central Bank Regulation CBR-2023-15). Potential regulatory fines up to $50,000 per violation. Risk of account being used for money laundering or fraud. Reputational damage to bank.",
            "immediate_action": "Immediate freeze placed on the 12 non-compliant accounts pending documentation completion. Customer relationship managers contacted all affected customers on Nov 5, 2024. Temporary moratorium on new account openings by the involved branch staff pending retraining.",
            "capa": "1. Implement automated KYC checklist system in core banking platform to prevent account activation without complete documentation. 2. Mandatory retraining for all branch staff on KYC requirements. 3. Monthly KYC compliance audit by Compliance Department. 4. Update account opening procedures to include dual verification.",
            "capa_target": datetime.now().date() + timedelta(days=45),
            "notes": "Control Point: Account Opening Process - Document Verification Stage. Reference Document: Internal Procedure IP-CDD-001, Central Bank Regulation CBR-2023-15",
            "actions": [
                {
                    "action": "Complete KYC documentation for all 12 flagged accounts - Contact customers and obtain missing documents",
                    "assigned_to": "michael.brown",
                    "comment": "Priority: URGENT. Customer contact list provided. Target: 5 accounts per week.",
                    "target_date": datetime.now().date() + timedelta(days=14),
                },
                {
                    "action": "Develop and implement automated KYC verification checklist in core banking system",
                    "assigned_to": "david.taylor",
                    "comment": "IT Department to develop system integration with document management system.",
                    "target_date": datetime.now().date() + timedelta(days=30),
                },
                {
                    "action": "Conduct KYC compliance training for all 45 branch staff members",
                    "assigned_to": "lisa.wilson",
                    "comment": "Training sessions scheduled for Nov 25-27, 2024. Attendance mandatory.",
                    "target_date": datetime.now().date() + timedelta(days=17),
                }
            ]
        },
        {
            "reference": "AUD-2024-001-F002",
            "description": "Deposit Transaction Limits - Override Controls Inadequate: Analysis of transaction monitoring logs revealed 156 instances where deposit transaction limits were overridden without proper dual authorization. Of these, 23 overrides exceeded $100,000 and were approved by single branch manager without secondary approval. Internal Procedure Reference: IP-TXN-003 'Transaction Limit Controls and Override Procedures'",
            "date": datetime.now().date() - timedelta(days=18),
            "target_date": datetime.now().date() + timedelta(days=15),
            "assigned_to": "sarah.jones",
            "impact": "MEDIUM-HIGH RISK - Circumvention of dual control mechanisms increases risk of internal fraud. Single point of failure in approval chain. Potential for collusion between staff and customers. Previous incident in 2022 resulted in $250,000 fraudulent transaction.",
            "immediate_action": "All transaction limit overrides above $50,000 now require dual authorization effective immediately (Nov 1, 2024). System access review conducted for all managers with override authority. Two managers had override privileges suspended pending investigation.",
            "capa": "1. Reconfigure core banking system to enforce mandatory dual authorization for all overrides >$50,000. 2. Implement real-time alert system for Risk Management when overrides occur. 3. Monthly management review of all transaction overrides with risk assessment. 4. Annual recertification of override authorities.",
            "capa_target": datetime.now().date() + timedelta(days=30),
            "notes": "Control Point: Transaction Processing - Authorization and Limit Controls. Reference: IP-TXN-003, Operational Risk Policy ORP-2023-08",
            "actions": [
                {
                    "action": "Review and investigate all 23 high-value overrides ($100,000+) for legitimacy and authorization compliance",
                    "assigned_to": "sarah.jones",
                    "comment": "Internal Audit to review transaction documentation and approval trails.",
                    "target_date": datetime.now().date() + timedelta(days=10),
                },
                {
                    "action": "Reconfigure core banking system authorization matrix to enforce dual control for overrides >$50,000",
                    "assigned_to": "david.taylor",
                    "comment": "IT to implement system changes and conduct UAT before production deployment.",
                    "target_date": datetime.now().date() + timedelta(days=25),
                },
                {
                    "action": "Develop and deploy real-time monitoring dashboard for transaction overrides",
                    "assigned_to": "emma.davis",
                    "comment": "Risk Management dashboard with automated alerts to compliance team.",
                    "target_date": datetime.now().date() + timedelta(days=30),
                }
            ]
        },
        {
            "reference": "AUD-2024-001-F003",
            "description": "Cash Deposit Reconciliation - Daily Variance Exceptions Not Investigated: Review of 60 days of cash deposit reconciliation records identified 18 days where cash variances exceeded the $500 tolerance limit but were not investigated within the required 24-hour timeframe. Maximum variance was $3,200 on Sept 15, 2024. Internal Procedure Reference: IP-CASH-002 'Cash Handling and Reconciliation Procedures'",
            "date": datetime.now().date() - timedelta(days=15),
            "target_date": datetime.now().date() + timedelta(days=20),
            "assigned_to": "michael.brown",
            "impact": "MEDIUM RISK - Cash handling weaknesses increase risk of loss, theft, or misappropriation. Delayed investigation reduces likelihood of recovery and identifying root cause. Regulatory requirement under Cash Management Standards CMS-2024-03. Cumulative unreconciled variance totaled $12,400 over review period.",
            "immediate_action": "Implemented daily automated variance report sent to Branch Operations Manager and Regional Manager at 6 PM daily. All variances >$500 now flagged for immediate investigation. Surprise cash counts conducted at 3 branches with highest variance rates.",
            "capa": "1. Deploy automated variance detection and escalation system with email/SMS alerts. 2. Establish dedicated Cash Reconciliation team to investigate all variances >$200 within 4 hours. 3. Enhanced dual custody procedures for cash handling. 4. Install additional CCTV coverage in cash handling areas. 5. Quarterly cash handling refresher training.",
            "capa_target": datetime.now().date() + timedelta(days=35),
            "notes": "Control Point: Cash Management - Daily Reconciliation and Variance Investigation. Reference: IP-CASH-002, Cash Management Standards CMS-2024-03",
            "actions": [
                {
                    "action": "Investigate all 18 unresolved cash variances, determine root causes, and recover amounts where possible",
                    "assigned_to": "michael.brown",
                    "comment": "Forensic review of CCTV footage, transaction logs, and staff interviews required.",
                    "target_date": datetime.now().date() + timedelta(days=12),
                },
                {
                    "action": "Implement automated cash variance monitoring system with real-time alerts",
                    "assigned_to": "david.taylor",
                    "comment": "Integration with cash management system and mobile alert platform.",
                    "target_date": datetime.now().date() + timedelta(days=28),
                },
                {
                    "action": "Establish Cash Reconciliation team with 24/7 on-call rotation for variance investigations",
                    "assigned_to": "lisa.wilson",
                    "comment": "HR to recruit 2 additional staff, develop SOP and on-call schedule.",
                    "target_date": datetime.now().date() + timedelta(days=35),
                }
            ]
        },
        {
            "reference": "AUD-2024-001-F004",
            "description": "Suspicious Activity Monitoring - SAR Filing Delays: Examination of suspicious activity reporting process revealed 7 cases where Suspicious Activity Reports (SARs) were filed beyond the regulatory 30-day requirement. Average delay was 42 days, with longest delay of 67 days for a $250,000 cash deposit split across multiple accounts. Internal Procedure Reference: IP-AML-001 'Anti-Money Laundering Monitoring and Reporting'",
            "date": datetime.now().date() - timedelta(days=12),
            "target_date": datetime.now().date() + timedelta(days=25),
            "assigned_to": "emma.davis",
            "impact": "HIGH RISK - Regulatory non-compliance with AML/CFT regulations. Potential regulatory sanctions including fines up to $500,000 and increased supervisory oversight. Reputational damage. Increased risk of bank being used for money laundering activities. Previous regulatory warning issued in 2023.",
            "immediate_action": "All 7 delayed SARs have been filed with regulatory explanations. Enhanced monitoring implemented for all high-risk transactions. Daily review of suspicious activity queue by Compliance Manager. Temporary increase in AML staffing with 2 contract analysts.",
            "capa": "1. Upgrade transaction monitoring system to provide automated SAR workflow with countdown timers. 2. Increase AML/Compliance team from 3 to 5 full-time analysts. 3. Implement weekly management review of SAR pipeline and aging report. 4. Enhanced AML training for all customer-facing staff. 5. External AML system audit and optimization.",
            "capa_target": datetime.now().date() + timedelta(days=60),
            "notes": "Control Point: AML/CFT Compliance - Suspicious Activity Detection and Reporting. Reference: IP-AML-001, AML/CFT Regulations AMLR-2023-12, Bank Secrecy Act",
            "actions": [
                {
                    "action": "Complete root cause analysis of all 7 delayed SAR filings and implement process improvements",
                    "assigned_to": "emma.davis",
                    "comment": "Document bottlenecks, resource constraints, and system limitations.",
                    "target_date": datetime.now().date() + timedelta(days=15),
                },
                {
                    "action": "Upgrade AML transaction monitoring system with automated SAR workflow and deadline tracking",
                    "assigned_to": "david.taylor",
                    "comment": "Vendor proposal review and system implementation. Budget approved $150,000.",
                    "target_date": datetime.now().date() + timedelta(days=45),
                },
                {
                    "action": "Recruit and onboard 2 additional AML Compliance Analysts",
                    "assigned_to": "lisa.wilson",
                    "comment": "Job postings active. Target start date for new hires: January 2025.",
                    "target_date": datetime.now().date() + timedelta(days=60),
                },
                {
                    "action": "Conduct bank-wide AML awareness and red flag training for all 250 employees",
                    "assigned_to": "emma.davis",
                    "comment": "Online training modules + in-person sessions for high-risk departments.",
                    "target_date": datetime.now().date() + timedelta(days=40),
                }
            ]
        },
        {
            "reference": "AUD-2024-001-F005",
            "description": "Deposit Slip Verification - Manual Entry Errors: Quality control sampling of 200 manually entered deposit transactions revealed error rate of 6.5% (13 transactions). Errors included: incorrect account numbers (5), wrong deposit amounts (4), misclassified deposit types (3), duplicate entries (1). Internal Procedure Reference: IP-DEP-001 'Deposit Processing and Verification Standards'",
            "date": datetime.now().date() - timedelta(days=10),
            "target_date": datetime.now().date() + timedelta(days=30),
            "assigned_to": "michael.brown",
            "impact": "MEDIUM RISK - Manual entry errors result in customer complaints, incorrect account balances, and potential financial loss. Average cost per error correction: $125 in staff time. Customer satisfaction impact - 9 complaints received in last quarter related to deposit errors. Reputational risk for deposit processing accuracy.",
            "immediate_action": "All 13 error transactions corrected and customers notified. Implemented mandatory dual verification for all manual deposit entries >$5,000. Additional staff training conducted on Oct 28-29, 2024 for tellers with highest error rates.",
            "capa": "1. Deploy optical character recognition (OCR) technology for automated deposit slip scanning and data capture to reduce manual entry. 2. Implement daily quality control sampling (minimum 10 transactions per teller). 3. Enhanced teller training program with monthly proficiency assessments. 4. Real-time data validation at point of entry with field-level error checking.",
            "capa_target": datetime.now().date() + timedelta(days=50),
            "notes": "Control Point: Deposit Processing - Data Entry Accuracy and Verification. Reference: IP-DEP-001, Quality Standards QS-2024-05",
            "actions": [
                {
                    "action": "Conduct refresher training for all 28 teller staff on deposit processing procedures and accuracy",
                    "assigned_to": "lisa.wilson",
                    "comment": "Focus on account number verification, amount validation, and system navigation.",
                    "target_date": datetime.now().date() + timedelta(days=20),
                },
                {
                    "action": "Implement OCR-based deposit slip scanning system at all 12 branch locations",
                    "assigned_to": "david.taylor",
                    "comment": "Vendor selection complete. Hardware installation scheduled for December 2024.",
                    "target_date": datetime.now().date() + timedelta(days=45),
                },
                {
                    "action": "Develop daily quality control dashboard showing teller error rates and trends",
                    "assigned_to": "sarah.jones",
                    "comment": "BI dashboard with drill-down capability by branch, teller, error type.",
                    "target_date": datetime.now().date() + timedelta(days=25),
                }
            ]
        }
    ]

    for finding_data in findings_data:
        existing = AuditFinding.query.filter_by(finding_reference=finding_data['reference']).first()
        if not existing:
            finding = AuditFinding(
                finding_reference=finding_data['reference'],
                finding_description=finding_data['description'],
                finding_date=finding_data['date'],
                target_resolution_date=finding_data['target_date'],
                audit_id=audit.id,
                assigned_to_id=employees[finding_data['assigned_to']].id,
                finding_impact_assessment=finding_data['impact'],
                immediate_action=finding_data['immediate_action'],
                corrective_and_preventative_action=finding_data['capa'],
                corrective_and_preventative_action_target_date=finding_data['capa_target'],
                notes=finding_data['notes'],
                created_by='system',
                modified_by='system'
            )
            db.session.add(finding)
            db.session.flush()
            print(f"   ✓ Created finding: {finding.finding_reference}")

            # Create actions for this finding
            for action_data in finding_data.get('actions', []):
                action = FindingAction(
                    action=action_data['action'],
                    action_comment=action_data['comment'],
                    date_action_assigned=datetime.now().date(),
                    action_target_completion_date=action_data['target_date'],
                    audit_finding_id=finding.id,
                    assigned_to_id=employees[action_data['assigned_to']].id,
                    created_by='system',
                    modified_by='system'
                )
                db.session.add(action)
                print(f"      → Action assigned to: {employees[action_data['assigned_to']].full_name}")
        else:
            print(f"   - Finding already exists: {existing.finding_reference}")

    db.session.commit()

    print("\n" + "=" * 60)
    print("✓ Demo data loaded successfully!")
    print("=" * 60)
    print("\nSummary:")
    print(f"  • Audit: {audit.audit_code}")
    print(f"  • Findings: {len(findings_data)} control point findings")
    print(f"  • Employees: {len(employees_data)}")
    print(f"  • Auditors: {len(auditors)}")
    print(f"  • Actions: {sum(len(f.get('actions', [])) for f in findings_data)}")
    print("\nControl Points Covered:")
    print("  1. KYC/Customer Due Diligence")
    print("  2. Transaction Authorization Controls")
    print("  3. Cash Reconciliation Procedures")
    print("  4. AML/CFT Compliance")
    print("  5. Data Entry Quality Controls")
    print("\n")

if __name__ == '__main__':
    app = create_app('development')
    with app.app_context():
        load_demo_data()
