from app.db import Base, engine, SessionLocal
from app import models

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    if db.query(models.Customer).count(): return
    aero = models.Customer(name="AeroTech Industries", status="active")
    beta = models.Customer(name="Northstar Aerospace", status="active")
    db.add_all([aero, beta]); db.flush()
    role = models.Role(name="Program Manager")
    db.add(role); db.flush()
    x200 = models.Program(name="X200 Next-Gen Aircraft", customer_id=aero.id, owner="Maya Chen")
    falcon = models.Program(name="Falcon Retrofit", customer_id=beta.id, owner="Owen Reed")
    db.add_all([
        models.User(name="Demo User", email="demo@aerotech.example", role_id=role.id, customer_id=aero.id),
        models.Site(name="AeroTech Seattle Plant", customer_id=aero.id, location="Seattle, WA"),
        models.Site(name="Northstar Dallas Plant", customer_id=beta.id, location="Dallas, TX"),
        x200, falcon,
        models.Supplier(name="TitaniumWorks"), models.Supplier(name="Precision Circuits"),
        models.ProductionLine(name="X200 Assembly Line 1", status="running"),
        models.InventoryItem(name="Titanium fastener kit", quantity=120, reorder_level=200),
        models.InventoryItem(name="Avionics board P-440", quantity=950, reorder_level=300),
        models.NCR(name="Wing spar surface blemish", status="open", severity="high"),
        models.CAPA(name="Supplier coating corrective action", status="in_progress", owner="Quality Team"),
        models.Document(name="X200 Manufacturing Plan", customer_id=aero.id, document_type="specification", url="/docs/x200-plan.pdf"),
        models.Notification(name="Milestone due", message="X200 prototype gate review is due Friday"),
    ])
    db.flush()
    project = models.Project(name="X200 Prototype Build", program_id=x200.id, customer_id=aero.id, progress=68)
    db.add(project); db.flush()
    db.add_all([
        models.Milestone(name="Prototype gate review", project_id=project.id, due_date="2026-09-04"),
        models.WorkOrder(name="WO-X200-001", project_id=project.id, quantity=4),
    ])
    db.flush()
    work_order = db.query(models.WorkOrder).filter_by(name="WO-X200-001").first()
    db.add(models.Operation(name="Final assembly", work_order_id=work_order.id, sequence=10, status="in_progress"))
    line = db.query(models.ProductionLine).filter_by(name="X200 Assembly Line 1").first()
    db.add(models.ProductionMetric(name="X200 OEE", production_line_id=line.id, value=87.4, metric_type="OEE"))
    supplier = db.query(models.Supplier).filter_by(name="TitaniumWorks").first()
    po = models.PurchaseOrder(name="PO-2026-041", supplier_id=supplier.id, total=48200, status="in_transit")
    db.add(po); db.flush()
    db.add(models.Shipment(name="Titanium shipment", purchase_order_id=po.id, tracking="TW-88421"))
    rma = models.RMA(name="RMA-1007", customer_id=aero.id, reason="Hydraulic actuator inspection", status="open")
    db.add(rma); db.flush()
    db.add(models.RepairCase(name="Actuator bench repair", rma_id=rma.id, resolution="Awaiting teardown", status="open"))
    db.commit(); db.close()

if __name__ == "__main__": seed()
