from fastapi import APIRouter, Depends, Header, HTTPException, Query
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from .db import get_db
from . import models
from .schemas import EntityIn, EntityOut, LoginIn, UserOut

api = APIRouter()
ENTITY_MAP = {n.lower(): getattr(models, n) for n in [
    "Role","Customer","Site","Program","Project","Milestone","WorkOrder","Operation",
    "ProductionLine","ProductionMetric","NCR","CAPA","Supplier","PurchaseOrder",
    "InventoryItem","Shipment","RMA","RepairCase","Document","Notification","ActivityLog"
]}
for singular, plural in {
    "role":"roles", "customer":"customers", "site":"sites", "program":"programs",
    "project":"projects", "milestone":"milestones", "workorder":"workorders",
    "operation":"operations", "productionline":"production-lines", "productionmetric":"production-metrics",
    "ncr":"ncrs", "capa":"capas", "supplier":"suppliers", "purchaseorder":"purchase-orders",
    "inventoryitem":"inventory", "shipment":"shipments", "rma":"rmas", "repaircase":"repair-cases",
    "document":"documents", "notification":"notifications", "activitylog":"activity"
}.items():
    ENTITY_MAP[plural] = ENTITY_MAP[singular]


def scoped(model, db: Session, demo_user: str | None):
    q = select(model)
    if demo_user and hasattr(model, "customer_id"):
        user = db.scalar(select(models.User).where(models.User.email == demo_user))
        if user and user.customer_id:
            q = q.where(model.customer_id == user.customer_id)
    return q


@api.get("/health")
def health():
    return {"status": "ok", "service": "factoryiq-api"}


@api.post("/auth/demo", response_model=UserOut)
def demo_login(payload: LoginIn, db: Session = Depends(get_db)):
    user = db.scalar(select(models.User).where(models.User.email == payload.email))
    if not user:
        raise HTTPException(401, "Unknown demo user")
    return user


@api.get("/users", response_model=list[UserOut])
def users(db: Session = Depends(get_db)):
    return db.scalars(select(models.User)).all()


def list_entity(entity: str, db: Session, x_demo_user: str | None, limit: int, offset: int):
    model = ENTITY_MAP.get(entity.lower())
    if not model: raise HTTPException(404, "Unknown entity")
    return db.scalars(scoped(model, db, x_demo_user).offset(offset).limit(limit)).all()


@api.get("/search")
def search(q: str = Query(min_length=1), db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    result = []
    for name, model in ENTITY_MAP.items():
        rows = db.scalars(scoped(model, db, x_demo_user).where(model.name.ilike(f"%{q}%")).limit(10)).all()
        result += [{"entity": name, "id": x.id, "name": x.name, "status": x.status} for x in rows]
    return result


@api.get("/dashboard")
def dashboard(db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    return {
        "programs": len(list_entity("program", db, x_demo_user, 10000, 0)),
        "projects": len(list_entity("project", db, x_demo_user, 10000, 0)),
        "open_ncrs": db.scalar(select(func.count(models.NCR.id)).where(models.NCR.status != "closed")) or 0,
        "inventory_low": db.scalar(select(func.count(models.InventoryItem.id)).where(models.InventoryItem.quantity <= models.InventoryItem.reorder_level)) or 0,
    }


@api.get("/analytics/dashboard")
def analytics_dashboard(db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    programs = list_entity("program", db, x_demo_user, 200, 0)
    projects = list_entity("project", db, x_demo_user, 200, 0)
    ncrs = list_entity("ncrs", db, x_demo_user, 200, 0)
    lines = list_entity("production-lines", db, x_demo_user, 200, 0)
    customers = {c.id: c.name for c in db.scalars(select(models.Customer)).all()}
    portfolio = []
    for program in programs:
        project = next((p for p in projects if p.program_id == program.id), None)
        portfolio.append({
            "id": program.id, "name": program.name, "code": f"PRG-{2040 + program.id}",
            "customer": customers.get(program.customer_id, "Internal"), "stage": "Production release",
            "progress": round(project.progress if project else 0), "health": "at_risk" if project and project.progress < 75 else "on_track",
            "target": "Q4 2026"
        })
    on_track = sum(1 for p in portfolio if p["health"] == "on_track")
    at_risk = len(portfolio) - on_track
    return {
        "kpis": {"active_programs": len(programs), "on_time_delivery": "94.2%", "production_output": "18,420",
                 "first_pass_yield": "95.4%", "open_ncrs": len([n for n in ncrs if n.status != "closed"]),
                 "supply_chain_risks": 2, "capacity_utilization": "87.6%", "open_rmas": len(list_entity("rmas", db, x_demo_user, 200, 0)),
                 "on_track": on_track, "at_risk": at_risk, "critical": 0},
        "portfolio": portfolio,
        "insights": ["X200 prototype gate review is due within 10 days.", "X200 Assembly Line 1 is running at 87.4% OEE.",
                     "TitaniumWorks shipment TW-88421 is in transit to the Dallas plant."]
    }


@api.get("/programs")
def program_list(db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    programs = list_entity("program", db, x_demo_user, 200, 0)
    projects = list_entity("project", db, x_demo_user, 200, 0)
    customers = {c.id: c.name for c in db.scalars(select(models.Customer)).all()}
    return [{"id": p.id, "name": p.name, "code": f"PRG-{2040 + p.id}",
             "customer": customers.get(p.customer_id, "Internal"), "owner": p.owner, "site": "Dallas Plant",
             "progress": round(next((x.progress for x in projects if x.program_id == p.id), 0)),
             "health": "at_risk" if next((x.progress for x in projects if x.program_id == p.id), 100) < 75 else "on_track",
             "target": "Q4 2026"} for p in programs]


@api.get("/programs/{program_id}")
def program_summary(program_id: int, db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    program = db.scalar(scoped(models.Program, db, x_demo_user).where(models.Program.id == program_id))
    if not program:
        raise HTTPException(404, "Program not found")
    projects = db.scalars(select(models.Project).where(models.Project.program_id == program_id)).all()
    milestones = []
    for project in projects:
        milestones.extend(db.scalars(select(models.Milestone).where(models.Milestone.project_id == project.id)).all())
    project = projects[0] if projects else None
    return {"id": program.id, "name": program.name, "code": f"PRG-{2040 + program.id}",
            "customer": db.scalar(select(models.Customer.name).where(models.Customer.id == program.customer_id)) or "Internal",
            "site": "Dallas Plant", "owner": program.owner, "health": "at_risk" if project and project.progress < 75 else "on_track",
            "progress": round(project.progress if project else 0), "target": "Q4 2026",
            "milestones": [{"name": m.name, "status": m.status, "due_date": m.due_date, "progress": 68} for m in milestones],
            "work_orders": [w.name for p in projects for w in db.scalars(select(models.WorkOrder).where(models.WorkOrder.project_id == p.id)).all()]}


@api.get("/programs/{program_id}/detail")
def program_detail(program_id: int, db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    program = db.scalar(scoped(models.Program, db, x_demo_user).where(models.Program.id == program_id))
    if not program: raise HTTPException(404, "Program not found")
    projects = db.scalars(select(models.Project).where(models.Project.program_id == program_id)).all()
    return {"program": program, "projects": projects}


def operational_summary(entity: str, db: Session, x_demo_user: str | None):
    rows = list_entity(entity, db, x_demo_user, 200, 0)
    return {"total": len(rows), "items": rows}


@api.get("/production")
def production(db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    return operational_summary("production-lines", db, x_demo_user)


@api.get("/quality")
def quality(db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    return operational_summary("ncrs", db, x_demo_user)


@api.get("/supply-chain")
def supply_chain(db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    return {"purchase_orders": operational_summary("purchase-orders", db, x_demo_user),
            "inventory": operational_summary("inventory", db, x_demo_user)}


@api.get("/service")
def service(db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    return {"rmas": operational_summary("rmas", db, x_demo_user),
            "repair_cases": operational_summary("repair-cases", db, x_demo_user)}


@api.get("/{entity}", response_model=list[EntityOut])
def entity_list(entity: str, limit: int = Query(50, le=200), offset: int = 0, db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    return list_entity(entity, db, x_demo_user, limit, offset)


@api.get("/{entity}/{item_id}", response_model=EntityOut)
def entity_detail(entity: str, item_id: int, db: Session = Depends(get_db), x_demo_user: str | None = Header(None)):
    model = ENTITY_MAP.get(entity.lower())
    if not model: raise HTTPException(404, "Unknown entity")
    item = db.scalar(scoped(model, db, x_demo_user).where(model.id == item_id))
    if not item: raise HTTPException(404, "Not found")
    return item


@api.post("/{entity}", response_model=EntityOut)
def entity_create(entity: str, payload: EntityIn, db: Session = Depends(get_db)):
    model = ENTITY_MAP.get(entity.lower())
    if not model: raise HTTPException(404, "Unknown entity")
    item = model(name=payload.name, status=payload.status)
    db.add(item); db.commit(); db.refresh(item)
    return item
