"""
Graph router (Neo4j-based intelligence)
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional, List
import structlog
from uuid import UUID

from app.database import get_db, get_neo4j_session
from app.services import auth_service, graph_service
from app.models.user import User

logger = structlog.get_logger()

router = APIRouter()


@router.get("/missing-invoices")
def get_missing_invoices(
    reconciliation_id: Optional[UUID] = None,
    db: Session = Depends(get_db),
    neo4j = Depends(get_neo4j_session),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Find invoices missing from books or GSTR"""
    if reconciliation_id:
        recon = graph_service.get_reconciliation(db, reconciliation_id)
        if not recon:
            raise HTTPException(status_code=404, detail="Reconciliation not found")
        auth_service.check_organization_access(current_user, recon.created_by, db)
        org_id = recon.organization_id
    else:
        org_id = current_user.organization_id
    
    results = graph_service.find_missing_invoices(neo4j, org_id, reconciliation_id)
    return {"missing_invoices": results, "count": len(results)}


@router.get("/duplicates")
def get_duplicate_invoices(
    reconciliation_id: Optional[UUID] = None,
    db: Session = Depends(get_db),
    neo4j = Depends(get_neo4j_session),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Find duplicate invoices"""
    if reconciliation_id:
        recon = graph_service.get_reconciliation(db, reconciliation_id)
        if not recon:
            raise HTTPException(status_code=404, detail="Reconciliation not found")
        auth_service.check_organization_access(current_user, recon.created_by, db)
        org_id = recon.organization_id
    else:
        org_id = current_user.organization_id
    
    results = graph_service.find_duplicate_invoices(neo4j, org_id, reconciliation_id)
    return {"duplicates": results, "count": len(results)}


@router.get("/circular-trading")
def detect_circular_trading(
    reconciliation_id: Optional[UUID] = None,
    max_depth: int = 5,
    db: Session = Depends(get_db),
    neo4j = Depends(get_neo4j_session),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Detect circular trading patterns"""
    if reconciliation_id:
        recon = graph_service.get_reconciliation(db, reconciliation_id)
        if not recon:
            raise HTTPException(status_code=404, detail="Reconciliation not found")
        auth_service.check_organization_access(current_user, recon.created_by, db)
        org_id = recon.organization_id
    else:
        org_id = current_user.organization_id
    
    results = graph_service.detect_circular_trading(neo4j, org_id, max_depth, reconciliation_id)
    return {"circular_patterns": results, "count": len(results)}


@router.get("/supply-chain/{gstin}")
def get_supply_chain(
    gstin: str,
    max_hops: int = 5,
    reconciliation_id: Optional[UUID] = None,
    db: Session = Depends(get_db),
    neo4j = Depends(get_neo4j_session),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get supply chain for a GSTIN (multi-hop)"""
    if reconciliation_id:
        recon = graph_service.get_reconciliation(db, reconciliation_id)
        if not recon:
            raise HTTPException(status_code=404, detail="Reconciliation not found")
        auth_service.check_organization_access(current_user, recon.created_by, db)
        org_id = recon.organization_id
    else:
        org_id = current_user.organization_id
    
    results = graph_service.get_supply_chain(neo4j, gstin, max_hops, org_id, reconciliation_id)
    return results


@router.get("/graph-data")
def get_graph_data(
    reconciliation_id: UUID,
    max_nodes: int = 500,
    db: Session = Depends(get_db),
    neo4j = Depends(get_neo4j_session),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get graph data for visualization (Cytoscape.js format)"""
    recon = graph_service.get_reconciliation(db, reconciliation_id)
    if not recon:
        raise HTTPException(status_code=404, detail="Reconciliation not found")
    auth_service.check_organization_access(current_user, recon.created_by, db)
    
    graph_data = graph_service.get_graph_for_visualization(
        neo4j, reconciliation_id, max_nodes
    )
    return graph_data


@router.get("/node-details/{node_id}")
def get_node_details(
    node_id: str,
    node_type: str,  # taxpayer, invoice, supplier, etc.
    db: Session = Depends(get_db),
    neo4j = Depends(get_neo4j_session),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Get details for a graph node"""
    details = graph_service.get_node_details(neo4j, node_id, node_type)
    if not details:
        raise HTTPException(status_code=404, detail="Node not found")
    return details


@router.get("/path-between")
def get_path_between(
    source_gstin: str,
    target_gstin: str,
    max_depth: int = 5,
    reconciliation_id: Optional[UUID] = None,
    db: Session = Depends(get_db),
    neo4j = Depends(get_neo4j_session),
    current_user: User = Depends(auth_service.get_current_user)
):
    """Find path between two GSTINs"""
    if reconciliation_id:
        recon = graph_service.get_reconciliation(db, reconciliation_id)
        if not recon:
            raise HTTPException(status_code=404, detail="Reconciliation not found")
        auth_service.check_organization_access(current_user, recon.created_by, db)
        org_id = recon.organization_id
    else:
        org_id = current_user.organization_id
    
    path = graph_service.find_path_between(
        neo4j, source_gstin, target_gstin, max_depth, org_id, reconciliation_id
    )
    if not path:
        raise HTTPException(status_code=404, detail="No path found")
    return path
