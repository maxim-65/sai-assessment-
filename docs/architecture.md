# Architecture

FactoryIQ uses an Angular standalone frontend and FastAPI REST API backed by
SQLAlchemy. Customer scoping is enforced in API query helpers using the
`X-Demo-User` header; the UI is not the security boundary.

Integration seams are intentionally represented by domain models and service
routers. Future adapters can map ERP orders, POs, invoices and items; MES work
orders, machine results, yields and timestamps; PLM BOMs, ECO/ECRs, drawings
and revisions; QMS NCR/CAPA, audits and certifications; and WMS inventory,
movements and shipments.
