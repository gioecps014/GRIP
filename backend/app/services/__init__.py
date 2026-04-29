"""
Service layer for business logic
"""

from .auth_service import (
    authenticate_user,
    create_user,
    create_access_token,
    create_refresh_token,
    get_current_user,
    get_user_by_email,
    check_role,
    check_organization_access,
    get_user,
)
from .user_service import (
    get_users,
    update_user,
    delete_user,
)
from .file_service import (
    process_file_upload,
    get_organization_files,
)
from .reconciliation_service import (
    create_reconciliation,
    get_reconciliation,
    get_organization_reconciliations,
    update_reconciliation_status,
    update_reconciliation_task_id,
    get_reconciliation_summary,
)
from .mismatch_service import (
    get_mismatches,
    count_mismatches,
    get_mismatch,
    update_mismatch,
    get_reconciliation as get_reconciliation_from_mismatch,
)
from .risk_service import (
    get_vendor_risk_scores,
    count_vendor_risk_scores,
    get_vendor_risk_score,
    get_vendor_risk_score_for_reconciliation,
    get_transaction_risk_scores,
    count_transaction_risk_scores,
    calculate_all_risk_scores,
    get_risk_alerts,
    get_reconciliation as get_reconciliation_from_risk,
)
from .graph_service import (
    find_missing_invoices,
    find_duplicate_invoices,
    detect_circular_trading,
    get_supply_chain,
    get_graph_for_visualization,
    get_node_details,
    find_path_between,
    get_reconciliation as get_reconciliation_from_graph,
)
from .report_service import (
    create_report,
    get_report,
    get_reports,
    count_reports,
    increment_download_count,
    get_reconciliation as get_reconciliation_from_report,
)
from .audit_service import (
    log_audit_event,
    get_audit_events,
    count_audit_events,
    get_audit_events_for_record,
    count_audit_events_for_record,
    get_audit_event,
    verify_event_integrity,
)
from .dashboard_service import (
    get_dashboard_summary,
    get_reconciliation_health,
    get_risk_distribution,
    get_compliance_status,
    get_high_risk_items,
    get_reconciliation_trends,
    get_vendor_risk_summary,
    get_itc_reconciliation_status,
    get_sales_reconciliation_status,
    get_dashboard_alerts,
)

__all__ = [
    # Auth
    "authenticate_user",
    "create_user",
    "create_access_token",
    "create_refresh_token",
    "get_current_user",
    "get_user_by_email",
    "check_role",
    "check_organization_access",
    "get_user",
    # User
    "get_users",
    "update_user",
    "delete_user",
    # File
    "process_file_upload",
    "get_organization_files",
    # Reconciliation
    "create_reconciliation",
    "get_reconciliation",
    "get_organization_reconciliations",
    "update_reconciliation_status",
    "update_reconciliation_task_id",
    "get_reconciliation_summary",
    # Mismatch
    "get_mismatches",
    "count_mismatches",
    "get_mismatch",
    "update_mismatch",
    "get_reconciliation_from_mismatch",
    # Risk
    "get_vendor_risk_scores",
    "count_vendor_risk_scores",
    "get_vendor_risk_score",
    "get_vendor_risk_score_for_reconciliation",
    "get_transaction_risk_scores",
    "count_transaction_risk_scores",
    "calculate_all_risk_scores",
    "get_risk_alerts",
    "get_reconciliation_from_risk",
    # Graph
    "find_missing_invoices",
    "find_duplicate_invoices",
    "detect_circular_trading",
    "get_supply_chain",
    "get_graph_for_visualization",
    "get_node_details",
    "find_path_between",
    "get_reconciliation_from_graph",
    # Report
    "create_report",
    "get_report",
    "get_reports",
    "count_reports",
    "increment_download_count",
    "get_reconciliation_from_report",
    # Audit
    "log_audit_event",
    "get_audit_events",
    "count_audit_events",
    "get_audit_events_for_record",
    "count_audit_events_for_record",
    "get_audit_event",
    "verify_event_integrity",
    # Dashboard
    "get_dashboard_summary",
    "get_reconciliation_health",
    "get_risk_distribution",
    "get_compliance_status",
    "get_high_risk_items",
    "get_reconciliation_trends",
    "get_vendor_risk_summary",
    "get_itc_reconciliation_status",
    "get_sales_reconciliation_status",
    "get_dashboard_alerts",
]
