#!/usr/bin/env python3
"""Builds oracle-fusion-finance-agents.en.xlsx and .es.xlsx (Agents Finance template, MIT-0). Needs openpyxl.
Agent list from Oracle's "Enterprise Resource Planning features with AI" page and the 26D Financials
What's New (checked 20 November 2026). AI Unit factors from the Fusion AI Units Actions Table in Oracle's
Fusion Cloud Service Descriptions v110526. Reads workloads.example.csv from the same folder."""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

# (module, Oracle feature name, type, releases listed, 26D action to enable, can it change data: en/es, what it does: en/es, access named by Oracle, our control: en/es)
AGENTS = [
 ("General Ledger", "Ledger Agentic Application", "Fusion Claw (26D) / Agentic app (26C)", "Ledger Agent 26A, 26B; app 26C, 26D", "Setup Required",
  ("Acts on policy", "Actúa según política"),
  ("Delegated 'outcomes': balance and journal analysis, accounting health review, period flux root cause with evidence, and correction of accounting exceptions (missing currency rates, inactive segment values) if the uploaded policy allows it. Outcomes can be scheduled.",
   "«Resultados» delegados: análisis de saldos y asientos, revisión de salud contable, causa raíz de variaciones entre periodos con evidencias y corrección de excepciones contables (tipos de cambio que faltan, segmentos inactivos) si la política subida lo permite. Se pueden programar."),
  "Ledger Agentic Application Assistant role; new users raise a service request for Oracle-managed prerequisites",
  ("Upload the exceptions policy with 'retain for review' first; read the plan of every new outcome before confirming it.",
   "Sube la política de excepciones primero con «retener para revisión»; lee el plan de cada resultado nuevo antes de confirmarlo.")),
 ("Payables", "Payables Agent for invoice ingestion, compliance and control", "AI agent", "26A, 26B, 26C, 26D", "Setup Required",
  ("Acts on policy", "Actúa según política"),
  ("Invoice intake (Document IO endpoint, e-invoicing, uploads), matching controls by business unit, purchasing category, legal entity and currency, automated resolution of three import-exception patterns (60+ rejection codes), and a chat-driven Invoice List.",
   "Entrada de facturas (endpoint Document IO, factura electrónica, subidas), controles de casación por unidad de negocio, categoría de compra, entidad legal y moneda, resolución automática de tres patrones de error de importación (más de 60 códigos de rechazo) y una lista de facturas por chat."),
  "Payables invoice documents, configuration and processing duty roles + Business Unit data access",
  ("Pick 'Reject Invoice' for any exception pattern you have not reviewed on your own rejection history. Every policy upload replaces the previous data.",
   "Elige «Reject Invoice» en los patrones que no hayas revisado con tu histórico de rechazos. Cada subida de política sustituye los datos anteriores.")),
 ("Payables", "Payables Period Close Workspace", "Agentic app", "26D", "Security Adjustment",
  ("Recommends", "Recomienda"),
  ("Close posture for a ledger and period: invoice, payment and period statuses, grouped exceptions, Priority Actions and Ask Oracle, following your SOPs.",
   "Situación del cierre de un libro y periodo: estados de facturas, pagos y periodo, excepciones agrupadas, acciones prioritarias y Ask Oracle, según tus procedimientos."),
  "Payables Period Close Duty + Payables Invoice Inquiry Duty",
  ("Keep the close policy, thresholds and contacts current; review them each quarter.",
   "Mantén al día la política de cierre, umbrales y contactos; revísalos cada trimestre.")),
 ("Payments", "Payments Agent for Payment Options, Offers, and Execution", "AI agent", "26A, 26B, 26C, 26D", "Setup Required",
  ("Acts after review", "Actúa tras revisión"),
  ("Ad hoc virtual card offers, dynamic discounting enrolment and standing offers, supply chain financing evaluation, diagnosis of payment process request and payment file failures, and a Buyer Onboarding assistant.",
   "Ofertas puntuales de tarjeta virtual, alta en pronto pago dinámico y ofertas permanentes, evaluación de financiación de proveedores, diagnóstico de fallos en solicitudes y ficheros de pago, y un asistente de alta del comprador."),
  "Buyer Onboarding needs a customer-defined job role (no seeded role); existing payment security and approvals stay authoritative",
  ("The person who sends a supplier offer must not approve the payment run that applies it.",
   "Quien envía una oferta al proveedor no debe aprobar la remesa que la aplica.")),
 ("Cash Management", "Cash Processing Agent for bank statement reconciliation", "AI agent", "26D", "Setup Required",
  ("Acts after approval", "Actúa tras aprobación"),
  ("Unreconciled statement lines and transactions, exception reasons and suggested matching rules; the user can approve automatic reconciliation (the agent reconciles and creates matching rules for the next run) or a one-time reconciliation.",
   "Líneas de extracto y movimientos sin conciliar, motivos de excepción y reglas de casación sugeridas; el usuario puede aprobar la conciliación automática (el agente concilia y crea reglas para la próxima ejecución) o una conciliación puntual."),
  "Cash Manager (ORA_CE_CASH_MANAGER) with Bank Statement Reconciliation Assistant Duty",
  ("Treat every matching rule the agent creates as a rule change: log it and review it monthly.",
   "Trata cada regla de casación que crea el agente como un cambio de reglas: regístrala y revísala cada mes.")),
 ("Cash Management", "Cash Processing Agent for cash positioning and improved liquidity", "AI agent", "26C, 26D", "Setup Required",
  ("Moves money after acceptance", "Mueve dinero tras aceptación"),
  ("Cash positions, short-term projections, shortfalls and anomalies; recommends bank account transfers and, once a user accepts, generates and submits the transfer, defaulting payment method and profile from earlier transfers.",
   "Posición de caja, previsión a corto plazo, descubiertos y anomalías; recomienda traspasos entre cuentas y, cuando el usuario acepta, genera y envía el traspaso, con el medio y perfil de pago de traspasos anteriores."),
  "Cash Processing Agent access (see 26C What's New)",
  ("Limit who can accept a transfer, cap amounts outside the agent, and reconcile every agent transfer the next day.",
   "Limita quién puede aceptar un traspaso, pon topes fuera del agente y concilia cada traspaso del agente al día siguiente.")),
 ("Receivables", "Cash Processing Agent for receipt processing and cash application", "AI agent", "26C, 26D", "Setup Required",
  ("Acts after confirmation", "Actúa tras confirmación"),
  ("Investigates unidentified and unapplied receipts, identifies customers and invoices, and applies receipts once the user confirms.",
   "Investiga cobros sin identificar o sin aplicar, identifica cliente y facturas y aplica el cobro cuando el usuario confirma."),
  "Receivables assistant duties, e.g. ORA_AR_CASH_APPLICATION_ASSISTANT_DUTY",
  ("Sample agent-suggested applications weekly against remittance advices.",
   "Muestrea cada semana las aplicaciones sugeridas contra los avisos de pago.")),
 ("Collections", "Collector Workspace Agentic Application", "Fusion Claw (26D) / Agentic app (26C)", "26C, 26D", "Setup Required",
  ("Acts on policy", "Actúa según política"),
  ("Prioritised work queue, reasons behind recommended actions, incoming customer emails and actions, driven by a collections policy you upload and approve.",
   "Cola de trabajo priorizada, motivos de cada acción recomendada, correos entrantes de clientes y acciones, guiado por una política de cobros que subes y apruebas."),
  "Collections Workspace Assistant Duty; email account linked in AI Agent Studio",
  ("Approve the collections policy like any credit policy; review outgoing customer messages during the pilot.",
   "Aprueba la política de cobros como cualquier política de crédito; revisa los mensajes a clientes durante el piloto.")),
 ("Billing", "Billing Operations Workspace", "Agentic app", "26D", "Setup Required",
  ("Acts on policy", "Actúa según política"),
  ("Agents find and resolve billing exceptions from feeder systems through invoice consolidation, sending invoices and dispute resolution; exceptions outside policy go to people.",
   "Agentes que detectan y resuelven excepciones de facturación desde los sistemas origen hasta la consolidación, el envío de facturas y las disputas; lo que sale de la política va a personas."),
  "ORA_AR_BILLING_OPERATIONS_WORKSPACE_DUTY in a custom job role",
  ("Decide which exception types may be sent to customers without review.",
   "Decide qué tipos de excepción pueden llegar al cliente sin revisión.")),
 ("Expenses", "Expenses Agent (email completion, itemization and attendees, cash advances, policy questions)", "AI agent", "26A, 26B, 26C, 26D", "Setup Required / Opt In",
  ("Acts after employee input", "Actúa con datos del empleado"),
  ("Completes and submits expenses once employees reply by email with the missing details; answers policy questions.",
   "Completa y envía gastos cuando el empleado responde por correo con lo que falta; responde dudas de la política."),
  "Expenses setup (lookups, itemization rules)",
  ("Audit a sample of agent-completed reports each month.",
   "Audita cada mes una muestra de notas completadas por el agente.")),
 ("Budgetary Control", "Budget Adjustment Assistant with policy and approvals", "AI agent", "26C, 26D", "Service Request Required",
  ("Acts with approval routing", "Actúa con flujo de aprobación"),
  ("Control budget adjustments with policy validation and approval routing (controlled release in 26D).",
   "Ajustes de presupuesto de control con validación de política y flujo de aprobación (liberación controlada en 26D)."),
  "Request access through Oracle Support",
  ("Keep budget transfers above your threshold with a human approver.",
   "Mantén un aprobador humano en los traspasos de presupuesto por encima de tu umbral.")),
 ("Assets", "Asset Additions Assistant", "AI agent", "26D", "Setup Required",
  ("Drafts and submits", "Prepara y envía"),
  ("Adds assets conversationally, saves drafts and submits them for posting; expense account and depreciation rules default from the category.",
   "Alta de activos por conversación, borradores y envío a contabilización; la cuenta de gasto y la amortización salen de la categoría."),
  "ORA_FA_FIXED_ASSET_ADDITION_ASSISTANT_DUTY; asset book data access",
  ("Review drafts before posting; check the category chosen for high-value assets.",
   "Revisa los borradores antes de contabilizar; comprueba la categoría de los activos de importe alto.")),
 ("Assets", "Asset Acquisition Cost Analyst / Capital Expenditure Planning Analyst / Depreciation Expense Projection Assistant", "AI agent", "26D", "Setup Required",
  ("Read and analyse", "Consulta y analiza"),
  ("Analysis of additions by source system, capex history and forecast, and multi-period depreciation projections.",
   "Análisis de altas por sistema origen, histórico y previsión de inversiones y proyección de amortizaciones a varios periodos."),
  "Assets analyst/assistant duties (e.g. ORA_FA_FIXED_ASSET_DEPRECIATION_PROJECTION_ASSISTANT_DUTY)",
  ("Low risk: read-only. Still check that results tie to the asset register.",
   "Riesgo bajo: solo lectura. Aun así, comprueba que cuadra con el registro de activos.")),
 ("Assets", "Fixed Asset Inquiry Assistant / Retirement Assistant / Retirement Request Assistant", "AI agent", "26C", "See 26C What's New",
  ("Varies", "Depende"),
  ("Asset inquiry and asset retirement requests.", "Consulta de activos y solicitudes de baja."),
  "See Oracle's 26C documentation",
  ("Retirements change the books: keep approval outside the agent.", "Las bajas cambian los libros: mantén la aprobación fuera del agente.")),
 ("Joint Venture", "Joint Venture Transactions / Partner Contribution Replenishment / Reversal and Rebilling Assistants", "AI agent", "26D", "Setup Required",
  ("Varies", "Depende"),
  ("Assistants for joint venture transactions, partner contribution replenishment and reversal/rebilling.",
   "Asistentes para operaciones de joint venture, reposición de aportaciones de socios y anulación/refacturación."),
  "See Oracle's 26D documentation",
  ("Rebilling reaches partners: review before sending.", "La refacturación llega a los socios: revisa antes de enviar.")),
]

FACTORS = [("general", 0, 3, 5, 20), ("document", 10, 10, 20, 20), ("transcribe", None, 2, 3, None), ("narration", None, 5, 10, None), ("fusion_claw", None, 10, None, 20)]
LLMS = ["basic", "byo", "balanced", "frontier"]

L = {
 "en": {
  "sheets": ["Finance agents 26D", "AI Units estimator", "Factors", "Pilot checklist", "Monthly review"],
  "ag_head": ["Module", "Oracle feature", "Type", "Releases listed", "26D action to enable", "Can it change data?", "What it does (our summary)", "Access named by Oracle", "Our control"],
  "ag_note": "Source: Oracle 'Enterprise Resource Planning features with AI' and Financials 26D What's New, checked 20 Nov 2026. Agents Finance summary, not Oracle's text.",
  "est_head": ["Agent / workload", "Process", "Action type", "LLM type", "Environment", "Actions per run", "Tokens per action (in+out)", "Runs per month", "Factor", "AI Units per action", "AI Units per month"],
  "est_note": "Volumes and tokens are FICTITIOUS assumptions. Replace them with AI Agent Studio > Usage and Value figures after a pilot. Rule: CEILING(tokens/10,000) x factor.",
  "sum": ["Total AI Units per month", "Production environments", "Allocation per production environment / month", "Pooled AI Units per month", "Over allocation", "List price per 100,000 AI Units (USD)", "Overage at list price per month (USD)", "Share of allocation used"],
  "fac_head": ["Action type", "Basic LLM", "BYO LLM", "Balanced LLM", "Frontier LLM", "Typical uses (Oracle)"],
  "fac_uses": ["Answer questions, summarisation, approve transactions, reasoning steps", "Slide presentation, Word document, multi-page PDF report", "Transcribe", "Narration, podcasts", "Deep research, autonomous execution, planning"],
  "fac_note": "Fusion AI Units Actions Table, effective 1 Oct 2026 (Service Descriptions v110526). Blank = n/a. Oracle may change it with 30 days' notice.",
  "chk_head": ["#", "Control", "Owner", "When", "Status"],
  "checks": [
   ("List which agents your environment has and which 'action to enable' each needs (setup, opt-in, service request)", "ERP admin", "Before pilot"),
   ("Create custom job roles for agent access; never give the agent runtime duty to everyone 'to test'", "Security admin", "Before pilot"),
   ("Check segregation of duties: who uploads policies, who accepts agent actions, who approves payments", "Controller", "Before pilot"),
   ("Grant Business Unit and ledger data access only for the pilot scope", "Security admin", "Before pilot"),
   ("Write the SOP and the exceptions policy the agent will follow; start in 'retain for review' mode", "Process owner", "Before pilot"),
   ("Choose the model tier per agent in AI Agent Studio and record it", "ERP admin", "Before pilot"),
   ("Estimate AI Units with this workbook; set a total budget, per-agent allocations, 50/80/95% warnings", "Finance systems", "Before pilot"),
   ("Decide where auto-stop is acceptable (analysis) and where it is not (close-critical work)", "Controller", "Before pilot"),
   ("Run in test first, knowing test usage also consumes AI Units", "ERP admin", "Pilot"),
   ("Compare agent output with what the team did by hand for one full period", "Process owner", "Pilot"),
   ("Log every matching rule, policy upload and model change made by or for the agent", "Finance systems", "Ongoing"),
   ("Check that no external agent or MCP tool reaches Fusion outside Oracle's authorised APIs", "IT security", "Ongoing"),
   ("Review AI Agent Studio Usage and Value (consumption by agent, user, model) every month", "Finance systems", "Monthly"),
   ("Sign the monthly review before widening scope or switching on automatic corrections", "CFO / controller", "Monthly"),
  ],
  "rev_head": ["Indicator", "Value", "Source"],
  "rev": [("AI Units consumed this month", "", "AI Agent Studio > Usage and Value"), ("Estimate for the month (this workbook)", "='AI Units estimator'!K15", "Estimator"),
          ("Difference", "=B2-B3", "Formula"), ("Agents stopped by budget", "", "Alert history"), ("Automatic corrections made", "", "Agent output"),
          ("Corrections reversed by people", "", "Journal review"), ("Matching rules created by the agent", "", "Cash Management"), ("Policy or model changes", "", "Change log")],
  "sign_head": ["Period", "Reviewer", "Reversed corrections (target 0)", "Scope change approved (yes/no)", "Sign-off date", "Comment"],
 },
 "es": {
  "sheets": ["Agentes finanzas 26D", "Estimador AI Units", "Factores", "Checklist del piloto", "Revisión mensual"],
  "ag_head": ["Módulo", "Función de Oracle", "Tipo", "Versiones", "Activación en 26D", "¿Cambia datos?", "Qué hace (resumen nuestro)", "Acceso que indica Oracle", "Nuestro control"],
  "ag_note": "Fuente: Oracle «Enterprise Resource Planning features with AI» y novedades de Financials 26D, consultadas el 20/11/2026. Resumen de Agents Finance, no texto de Oracle.",
  "est_head": ["Agente / carga", "Proceso", "Tipo de acción", "Tipo de LLM", "Entorno", "Acciones por ejecución", "Tokens por acción (entrada+salida)", "Ejecuciones al mes", "Factor", "AI Units por acción", "AI Units al mes"],
  "est_note": "Volúmenes y tokens FICTICIOS. Sustitúyelos por los datos de AI Agent Studio > Usage and Value tras el piloto. Regla: REDONDEAR.MAS(tokens/10.000) x factor.",
  "sum": ["Total AI Units al mes", "Entornos de producción", "Asignación por entorno de producción y mes", "AI Units del pool al mes", "Exceso sobre la asignación", "Precio de lista por 100.000 AI Units (USD)", "Exceso a precio de lista al mes (USD)", "Porcentaje de la asignación"],
  "fac_head": ["Tipo de acción", "LLM Basic", "LLM propio (BYO)", "LLM Balanced", "LLM Frontier", "Usos típicos (Oracle)"],
  "fac_uses": ["Responder preguntas, resumir, aprobar transacciones, pasos de razonamiento", "Presentación, documento Word, informe PDF de varias páginas", "Transcribir", "Narración, pódcasts", "Investigación profunda, ejecución autónoma, planificación"],
  "fac_note": "Fusion AI Units Actions Table, en vigor desde el 1/10/2026 (Service Descriptions v110526). Vacío = n/a. Oracle puede cambiarla con 30 días de aviso.",
  "chk_head": ["#", "Control", "Responsable", "Cuándo", "Estado"],
  "checks": [
   ("Lista qué agentes tiene tu entorno y qué activación pide cada uno (setup, opt-in, solicitud de servicio)", "Admin. del ERP", "Antes del piloto"),
   ("Crea roles de trabajo propios para el acceso a agentes; nunca des el rol de ejecución del agente a todos «para probar»", "Admin. de seguridad", "Antes del piloto"),
   ("Revisa la segregación de funciones: quién sube políticas, quién acepta acciones del agente, quién aprueba pagos", "Controller", "Antes del piloto"),
   ("Da acceso a unidades de negocio y libros solo del alcance del piloto", "Admin. de seguridad", "Antes del piloto"),
   ("Escribe el procedimiento y la política de excepciones que seguirá el agente; empieza en «retener para revisión»", "Responsable del proceso", "Antes del piloto"),
   ("Elige el nivel de modelo de cada agente en AI Agent Studio y anótalo", "Admin. del ERP", "Antes del piloto"),
   ("Estima las AI Units con este Excel; fija presupuesto total, asignaciones por agente y avisos al 50/80/95 %", "Sistemas financieros", "Antes del piloto"),
   ("Decide dónde se acepta la parada automática (análisis) y dónde no (trabajo crítico del cierre)", "Controller", "Antes del piloto"),
   ("Prueba primero en test, sabiendo que el uso en test también consume AI Units", "Admin. del ERP", "Piloto"),
   ("Compara lo que hace el agente con lo que hizo el equipo a mano durante un periodo completo", "Responsable del proceso", "Piloto"),
   ("Registra cada regla de casación, subida de política y cambio de modelo hecho por o para el agente", "Sistemas financieros", "Siempre"),
   ("Comprueba que ningún agente externo ni herramienta MCP entra en Fusion fuera de las API autorizadas por Oracle", "Seguridad TI", "Siempre"),
   ("Revisa cada mes Usage and Value en AI Agent Studio (consumo por agente, usuario y modelo)", "Sistemas financieros", "Mensual"),
   ("Firma la revisión mensual antes de ampliar el alcance o activar correcciones automáticas", "CFO / controller", "Mensual"),
  ],
  "rev_head": ["Indicador", "Valor", "Fuente"],
  "rev": [("AI Units consumidas este mes", "", "AI Agent Studio > Usage and Value"), ("Estimación del mes (este Excel)", "='Estimador AI Units'!K15", "Estimador"),
          ("Diferencia", "=B2-B3", "Fórmula"), ("Agentes parados por presupuesto", "", "Historial de alertas"), ("Correcciones automáticas", "", "Salida del agente"),
          ("Correcciones revertidas por personas", "", "Revisión de asientos"), ("Reglas de casación creadas por el agente", "", "Cash Management"), ("Cambios de política o de modelo", "", "Registro de cambios")],
  "sign_head": ["Periodo", "Revisor", "Correcciones revertidas (objetivo 0)", "Cambio de alcance aprobado (sí/no)", "Fecha de firma", "Comentario"],
 },
}

HEAD = PatternFill("solid", fgColor="0F5132")
WHITE = Font(bold=True, color="FFFFFF")
WRAP = Alignment(wrap_text=True, vertical="top")


def header(ws, row, values):
    for c, v in enumerate(values, start=1):
        cell = ws.cell(row=row, column=c, value=v)
        cell.fill = HEAD; cell.font = WHITE; cell.alignment = WRAP


def widths(ws, ws_widths):
    for i, w in enumerate(ws_widths):
        ws.column_dimensions[chr(65 + i)].width = w


def build(lang):
    t = L[lang]; i = 0 if lang == "en" else 1
    wb = Workbook()
    ws = wb.active; ws.title = t["sheets"][0]
    header(ws, 1, t["ag_head"])
    for r, a in enumerate(AGENTS, start=2):
        vals = [a[0], a[1], a[2], a[3], a[4], a[5][i], a[6][i], a[7], a[8][i]]
        for c, v in enumerate(vals, start=1):
            ws.cell(row=r, column=c, value=v).alignment = WRAP
    ws.cell(row=len(AGENTS) + 3, column=1, value=t["ag_note"]).font = Font(italic=True)
    widths(ws, [16, 34, 18, 18, 18, 18, 60, 36, 44]); ws.freeze_panes = "C2"

    # Factors sheet
    wf = wb.create_sheet(t["sheets"][2])
    header(wf, 1, t["fac_head"])
    for r, (f, *vals) in enumerate(FACTORS, start=2):
        wf.cell(row=r, column=1, value=f)
        for c, v in enumerate(vals, start=2):
            if v is not None:
                wf.cell(row=r, column=c, value=v)
        wf.cell(row=r, column=6, value=t["fac_uses"][r - 2]).alignment = WRAP
    wf.cell(row=8, column=1, value=t["fac_note"]).font = Font(italic=True)
    widths(wf, [16, 12, 14, 14, 14, 60])
    fac_name = t["sheets"][2]

    # Estimator
    we = wb.create_sheet(t["sheets"][1], 1)
    header(we, 1, t["est_head"])
    with open("workloads.example.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    dv_act = DataValidation(type="list", formula1='"general,document,transcribe,narration,fusion_claw"', allow_blank=True)
    dv_llm = DataValidation(type="list", formula1='"basic,byo,balanced,frontier"', allow_blank=True)
    we.add_data_validation(dv_act); we.add_data_validation(dv_llm)
    last = 13  # rows 2..13 available for workloads
    for r in range(2, last + 1):
        if r - 2 < len(rows):
            w = rows[r - 2]
            vals = [w["agent"], w["process"], w["action_type"], w["llm_type"], w["environment"], int(w["actions_per_run"]), int(w["tokens_per_action"]), int(w["runs_per_month"])]
            for c, v in enumerate(vals, start=1):
                we.cell(row=r, column=c, value=v)
        dv_act.add(f"C{r}"); dv_llm.add(f"D{r}")
        # factor: INDEX into Factors!B2:E6 by action row and LLM column; blank (n/a) -> "n/a"
        idx = f"INDEX('{fac_name}'!$B$2:$E$6,MATCH(C{r},'{fac_name}'!$A$2:$A$6,0),MATCH(D{r},{{\"basic\",\"byo\",\"balanced\",\"frontier\"}},0))"
        we.cell(row=r, column=9, value=f'=IF(C{r}="","",IF(ISBLANK({idx}),"n/a",{idx}))')
        we.cell(row=r, column=10, value=f'=IF(OR(I{r}="",I{r}="n/a"),"",CEILING(G{r}/10000,1)*I{r})')
        we.cell(row=r, column=11, value=f'=IF(J{r}="","",J{r}*F{r}*H{r})')
    s = t["sum"]
    summary = [
        (s[0], f"=SUM(K2:K{last})"), (s[1], 1), (s[2], 30000), (s[3], 0),
        (s[4], "=MAX(0,K15-K16*K17-K18)"), (s[5], 1000), (s[6], "=K19/100000*K20"), (s[7], "=K15/(K16*K17+K18)"),
    ]
    for k, (label, val) in enumerate(summary):
        r = 15 + k
        we.cell(row=r, column=10, value=label).font = Font(bold=True)
        we.cell(row=r, column=11, value=val)
    we["K22"].number_format = "0%"; we["K21"].number_format = "#,##0.00"
    we.cell(row=24, column=1, value=t["est_note"]).font = Font(italic=True)
    widths(we, [44, 18, 14, 12, 12, 12, 16, 12, 9, 34, 14]); we.freeze_panes = "A2"

    # Checklist
    wc = wb.create_sheet(t["sheets"][3])
    header(wc, 1, t["chk_head"])
    for r, (ctl, owner, when) in enumerate(t["checks"], start=2):
        for c, v in enumerate([r - 1, ctl, owner, when, ""], start=1):
            wc.cell(row=r, column=c, value=v).alignment = WRAP
    widths(wc, [5, 80, 22, 18, 14])

    # Monthly review
    wr = wb.create_sheet(t["sheets"][4])
    header(wr, 1, t["rev_head"])
    for r, (k, v, src) in enumerate(t["rev"], start=2):
        wr.cell(row=r, column=1, value=k); wr.cell(row=r, column=2, value=v if v else None); wr.cell(row=r, column=3, value=src)
    header(wr, 12, t["sign_head"])
    widths(wr, [42, 18, 34, 30, 16, 30])
    wb.save(f"oracle-fusion-finance-agents.{lang}.xlsx")


if __name__ == "__main__":
    for lang in ("en", "es"):
        build(lang)
    print("ok")
