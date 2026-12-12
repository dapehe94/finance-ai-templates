#!/usr/bin/env python3
"""Builds sap-joule-treasury-pilot.en.xlsx and .es.xlsx (Agents Finance template, MIT-0). Needs openpyxl.
Agent list and status from SAP's Cash and Treasury Assistant page, SAP News Center release highlights
(Q4 2025 to Q3 2026), the Cash Positioning Agent Feature Scope Description (14 May 2026) and an SAP Community
post on activation (20 October 2026). AI Unit rates from SAP's AI pricing page. All checked 24 November 2026.
Not affiliated with SAP."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="1F4E79")
WRAP = Alignment(wrap_text=True, vertical="top")

# (agent, what SAP says en/es, status 24 Nov 2026 en/es, source, our control en/es)
AGENTS = [
 ("Cash and Treasury Assistant (orchestrates the agents below)",
  ("Role-facing layer for the cash manager: monitors funding positions, proposes transfers between bank accounts, bank wallet share and fees.",
   "Capa para el gestor de caja: vigila posiciones de financiación, propone traspasos entre cuentas, reparto de negocio entre bancos y comisiones."),
  ("Early Adopter Care planned for Q2 2026; on 26 Oct 2026 SAP said general availability is 'underway in a phased approach'.",
   "Early Adopter Care previsto para el 2.º trimestre de 2026; el 26/10/2026 SAP dijo que la disponibilidad general «está en marcha por fases»."),
  "SAP Sapphire Innovation News Guide 2026; SAP News Center, AI Release Highlights Q3 2026",
  ("Ask SAP which agents your tenant gets and in which phase, in writing, before planning.",
   "Pide a SAP por escrito qué agentes tendrá tu sistema y en qué fase antes de planificar.")),
 ("Cash Management Agent (beta, Q4 2025)",
  ("Gathers opening balances and projected cash flows to forecast closing positions, flags shortages or surpluses against treasury policies, proposes bank transfers; in Private Edition also bank reconciliations.",
   "Reúne saldos de apertura y flujos previstos para prever el cierre, señala déficits o excedentes según la política de tesorería y propone traspasos; en Private Edition, también conciliación bancaria."),
  ("Beta release for S/4HANA Cloud Public and Private Edition (14 Jan 2026). SAP estimate: up to 70%* less cash management effort.",
   "Beta para S/4HANA Cloud Public y Private Edition (14/01/2026). Estimación de SAP: hasta un 70 %* menos de esfuerzo."),
  "SAP News Center, SAP Business AI Release Highlights Q4 2025",
  ("Likely the earlier name of the Cash Positioning Agent (our inference): confirm with SAP.",
   "Probablemente el nombre anterior del Cash Positioning Agent (deducción nuestra): confírmalo con SAP.")),
 ("Cash Positioning Agent",
  ("Bank statement monitoring, cash position monitoring, deficit/surplus insights, transfer proposals based on the uploaded treasury policies, for the cash manager to review and select.",
   "Seguimiento de extractos, posición de caja, avisos de déficit y excedente, y propuestas de traspaso según la política de tesorería subida, que el gestor revisa y elige."),
  ("Released Q3 2026. On 20 Oct 2026 an SAP expert wrote it is available only to customers in a designated Early Adoption Care programme; buying AI Units does not confer eligibility.",
   "Lanzado en el 3.er trimestre de 2026. El 20/10/2026 un experto de SAP escribió que solo está disponible para clientes de un programa Early Adoption Care; comprar AI Units no da acceso."),
  "Feature Scope Description for Cash Positioning Agent (14 May 2026); SAP Community, Activation Constraints (20 Oct 2026)",
  ("Write the treasury policy you upload as a controlled document; re-check every proposal outside the agent during the pilot.",
   "Redacta la política que subes como documento controlado; revisa cada propuesta fuera del agente durante el piloto.")),
 ("Bank Relationship Agent",
  ("View of banking partners: liquidity, credit, costs, dependencies.",
   "Visión de los bancos: liquidez, crédito, costes y dependencias."),
  ("Released Q3 2026 (phased).", "Lanzado en el 3.er trimestre de 2026 (por fases)."),
  "SAP News Center, AI Release Highlights Q3 2026",
  ("Compare its fee view with your bank fee analysis (camt.086 or invoices) before using it in a bank review.",
   "Compara su visión de comisiones con tu análisis de comisiones bancarias (camt.086 o facturas) antes de usarla con los bancos.")),
 ("Cash and Treasury Orchestration Agent",
  ("Coordinates the specialised agents of the assistant.", "Coordina los agentes especializados del asistente."),
  ("Released Q3 2026 (phased).", "Lanzado en el 3.er trimestre de 2026 (por fases)."),
  "SAP News Center, AI Release Highlights Q3 2026",
  ("Each delegated step is an agent action that consumes AI Units: count actions in the pilot.",
   "Cada paso delegado es una acción de agente que consume AI Units: cuenta las acciones en el piloto.")),
 ("Cash Forecasting Agent",
  ("Projects liquidity by currency and entity, short to long term.", "Proyecta la liquidez por moneda y sociedad, del corto al largo plazo."),
  ("Listed on SAP's assistant page; not in the Q4 2025 to Q3 2026 release highlights we read.",
   "Aparece en la página del asistente; no figura en las notas de versión del 4.º trim. de 2025 al 3.er trim. de 2026 que leímos."),
  "SAP, Cash and Treasury Assistant page",
  ("Track forecast accuracy by horizon against actuals before trusting it.", "Mide el acierto de la previsión por horizonte frente a los reales antes de fiarte.")),
 ("FX Risk Hedging Agent",
  ("Handles over-hedge situations and reduces manual steps.", "Gestiona situaciones de sobrecobertura y reduce pasos manuales."),
  ("Listed on SAP's assistant page; not in the release highlights we read.", "En la página del asistente; no figura en las notas de versión que leímos."),
  "SAP, Cash and Treasury Assistant page",
  ("Hedge accounting documentation stays with the team.", "La documentación de coberturas sigue siendo del equipo.")),
 ("Market Data Validation Agent",
  ("Checks market data for availability and consistency before processing.", "Comprueba que los datos de mercado estén disponibles y sean coherentes antes de procesar."),
  ("Listed on SAP's assistant page; not in the release highlights we read.", "En la página del asistente; no figura en las notas de versión que leímos."),
  "SAP, Cash and Treasury Assistant page",
  ("Keep your own tolerance checks on rates used for valuation.", "Mantén tus propias tolerancias sobre los tipos usados en valoraciones.")),
 ("Treasury Financing Agent",
  ("Visibility and control over financing positions and funding needs.", "Visibilidad y control de posiciones de financiación y necesidades de fondos."),
  ("Listed on SAP's assistant page; not in the release highlights we read.", "En la página del asistente; no figura en las notas de versión que leímos."),
  "SAP, Cash and Treasury Assistant page",
  ("Drawdowns and covenants stay under the existing signatory rules.", "Disposiciones y covenants siguen con las firmas autorizadas de siempre.")),
 ("Treasury Operations Agent",
  ("Monitors treasury processes end to end, detects exceptions and guides resolution.", "Vigila los procesos de tesorería de punta a punta, detecta excepciones y guía su resolución."),
  ("Listed on SAP's assistant page; not in the release highlights we read.", "En la página del asistente; no figura en las notas de versión que leímos."),
  "SAP, Cash and Treasury Assistant page",
  ("Log each exception it raises and who closed it.", "Registra cada excepción que levante y quién la cerró.")),
]

CHECKLIST = [
 ("Confirm with SAP, in writing, which treasury agents your edition and release include and whether you need Early Adoption Care (KBA 2441021).",
  "Confirma con SAP por escrito qué agentes de tesorería incluye tu edición y versión y si necesitas Early Adoption Care (KBA 2441021)."),
 ("Check the base: bank statements imported daily, bank account master data clean, cash flow sources (AP, AR, payment runs) feeding Cash Management.",
  "Revisa la base: extractos importados cada día, maestro de cuentas bancarias limpio y orígenes de flujos (proveedores, clientes, remesas) en Cash Management."),
 ("Request activation of the premium AI feature (KBA 3651017, component BC-CTS-EXM-CNT) and check AI Units in SAP for Me.",
  "Solicita la activación de la función de IA premium (KBA 3651017, componente BC-CTS-EXM-CNT) y revisa las AI Units en SAP for Me."),
 ("Scope the pilot: company codes, bank accounts and currencies; exclude tax, payroll and restricted accounts.",
  "Acota el piloto: sociedades, cuentas y monedas; excluye cuentas de impuestos, nóminas y restringidas."),
 ("Write the treasury policy you will upload (minimums, maximums, allowed routes, caps, approvals) and version it.",
  "Redacta la política de tesorería que subirás (mínimos, máximos, rutas permitidas, topes, aprobaciones) y versiónala."),
 ("Map roles: who may ask the agent, who may accept a proposal, who releases the payment; nobody does two.",
  "Asigna roles: quién consulta al agente, quién acepta una propuesta y quién libera el pago; nadie hace dos."),
 ("Keep payment release in the existing approval workflow (bank transfer approval, bank signatories).",
  "Mantén la liberación del pago en el flujo de aprobación actual (aprobación de traspasos, firmas bancarias)."),
 ("Export positions and proposals daily and run joule_cash_transfer_check.py (shadow check).",
  "Exporta posiciones y propuestas cada día y pasa joule_cash_transfer_check.py (control en sombra)."),
 ("Log every proposal in the Shadow log: accepted, edited or rejected, and why.",
  "Anota cada propuesta en el registro en sombra: aceptada, editada o rechazada, y por qué."),
 ("Compare the agent's projected closing balances with next-day bank statements.",
  "Compara los saldos de cierre previstos por el agente con los extractos del día siguiente."),
 ("Count agent actions and AI Units consumed in SAP for Me each week; update the estimator.",
  "Cuenta cada semana las acciones del agente y las AI Units consumidas en SAP for Me; actualiza el estimador."),
 ("Run at least one full month in parallel with the manual cash position.",
  "Trabaja al menos un mes completo en paralelo con la posición de caja manual."),
 ("Monthly review: blocked proposals, edits, policy changes, AI Units; treasurer signs off.",
  "Revisión mensual: propuestas bloqueadas, ediciones, cambios de política y AI Units; firma el tesorero."),
 ("Widen scope (more company codes, currencies) only after a signed month with no unexplained differences.",
  "Amplía el alcance (más sociedades o monedas) solo tras un mes firmado sin diferencias sin explicar."),
]

POLICY = [
 ("as_of", "Business date of the check", "Fecha de negocio del control", "2026-11-24"),
 ("max_statement_age_days", "Max age of the last bank statement (days)", "Antigüedad máxima del último extracto (días)", 1),
 ("min_balance", "Minimum balance per account (in positions file)", "Saldo mínimo por cuenta (en el fichero de posiciones)", "per account / por cuenta"),
 ("max_balance", "Maximum balance per account (idle cash above it)", "Saldo máximo por cuenta (por encima, caja ociosa)", "per account / por cuenta"),
 ("allowed_intercompany_routes", "Company-code pairs allowed to send cash (from, to)", "Pares de sociedades que pueden enviarse caja (origen, destino)", "DE01>PT01; DE01>ES01"),
 ("hard_cap_per_transfer", "Hard cap per transfer, by currency", "Tope por traspaso, por moneda", "EUR 500,000; USD 250,000"),
 ("second_approver_above", "Second approver above, by currency", "Segundo aprobador por encima de, por moneda", "EUR 250,000; USD 100,000"),
 ("max_share_per_bank_pct", "Max share of cash per bank and currency (%)", "Cuota máxima de caja por banco y moneda (%)", 60),
 ("blocked_accounts", "Accounts the agent may never use", "Cuentas que el agente nunca puede usar", "tax, payroll, escrow / impuestos, nóminas, garantías"),
]

T = {
 "en": {"agents": "Agents", "check": "Pilot checklist", "policy": "Policy", "log": "Shadow log", "ai": "AI Units",
        "ah": ["Agent", "What SAP says it does", "Status (checked 24 Nov 2026)", "Source", "Our control"],
        "ch": ["#", "Step", "Owner", "Done (Y/N)", "Date"],
        "ph": ["Key (policy.json)", "Meaning", "Example (fictitious)", "Your value"],
        "lh": ["Date", "Proposals", "Accepted unchanged", "Edited", "Rejected", "Blocked by shadow check", "Acceptance rate", "Notes"],
        "uh": ["Use", "Runs per day", "Actions per run (your assumption)", "Working days per month", "Agent tier", "AI Units per action", "AI Units per month"],
        "uses": ["Morning cash position and proposals", "Midday re-run after statements", "Ad hoc questions from treasury"],
        "total": "Total AI Units per month", "price": "Your contract price per AI Unit (SAP does not publish it)", "cost": "Monthly cost at your price",
        "note": "Rates from SAP's AI pricing page (checked 24 Nov 2026): Standard agent 0.02, Advanced agent 0.05 AI Units per agent action. SAP does not publish which tier each treasury agent is, nor actions per run: both are assumptions to replace with SAP for Me data.",
        "tiers": "Standard,Advanced", "std": "Standard", "adv": "Advanced"},
 "es": {"agents": "Agentes", "check": "Checklist del piloto", "policy": "Política", "log": "Registro en sombra", "ai": "AI Units",
        "ah": ["Agente", "Qué dice SAP que hace", "Estado (comprobado el 24/11/2026)", "Fuente", "Nuestro control"],
        "ch": ["N.º", "Paso", "Responsable", "Hecho (S/N)", "Fecha"],
        "ph": ["Clave (policy.json)", "Significado", "Ejemplo (ficticio)", "Tu valor"],
        "lh": ["Fecha", "Propuestas", "Aceptadas sin cambios", "Editadas", "Rechazadas", "Bloqueadas por el control", "Tasa de aceptación", "Notas"],
        "uh": ["Uso", "Ejecuciones al día", "Acciones por ejecución (tu supuesto)", "Días laborables al mes", "Tipo de agente", "AI Units por acción", "AI Units al mes"],
        "uses": ["Posición de caja y propuestas de la mañana", "Nueva ejecución a mediodía tras extractos", "Preguntas puntuales de tesorería"],
        "total": "Total de AI Units al mes", "price": "Tu precio contractual por AI Unit (SAP no lo publica)", "cost": "Coste mensual a tu precio",
        "note": "Tarifas de la página de precios de IA de SAP (comprobada el 24/11/2026): agente Standard 0,02 y agente Advanced 0,05 AI Units por acción. SAP no publica qué tipo es cada agente de tesorería ni las acciones por ejecución: ambos son supuestos que debes sustituir con los datos de SAP for Me.",
        "tiers": "Standard,Advanced", "std": "Standard", "adv": "Advanced"},
}

LOG = [("2026-11-24", 8, 1, 1, 1, 5), ("2026-11-25", 6, 3, 1, 0, 2), ("2026-11-26", 5, 3, 1, 1, 0)]


def header(ws, cols, widths):
    ws.append(cols)
    for i, c in enumerate(ws[1], start=1):
        c.font, c.fill, c.alignment = HEAD, FILL, WRAP
        ws.column_dimensions[c.column_letter].width = widths[i - 1]
    ws.freeze_panes = "A2"


def build(lang):
    t, k = T[lang], (0 if lang == "en" else 1)
    wb = Workbook()
    ws = wb.active
    ws.title = t["agents"]
    header(ws, t["ah"], [34, 60, 55, 45, 50])
    for a in AGENTS:
        ws.append([a[0], a[1][k], a[2][k], a[3], a[4][k]])
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP

    ws = wb.create_sheet(t["check"])
    header(ws, t["ch"], [5, 90, 18, 12, 12])
    for i, s in enumerate(CHECKLIST, start=1):
        ws.append([i, s[k], "", "", ""])
        ws.cell(row=i + 1, column=2).alignment = WRAP

    ws = wb.create_sheet(t["policy"])
    header(ws, t["ph"], [30, 55, 40, 25])
    for key, en, es, ex in POLICY:
        ws.append([key, en if lang == "en" else es, ex, ""])

    ws = wb.create_sheet(t["log"])
    header(ws, t["lh"], [12, 11, 14, 10, 11, 16, 14, 40])
    for i, (dt, n, acc, ed, rej, blk) in enumerate(LOG, start=2):
        ws.append([dt, n, acc, ed, rej, blk, f"=IF(B{i}=0,\"\",C{i}/B{i})", ""])
        ws.cell(row=i, column=7).number_format = "0.0%"
    r = len(LOG) + 2
    ws.append(["Total", f"=SUM(B2:B{r-1})", f"=SUM(C2:C{r-1})", f"=SUM(D2:D{r-1})", f"=SUM(E2:E{r-1})",
               f"=SUM(F2:F{r-1})", f"=IF(B{r}=0,\"\",C{r}/B{r})", ""])
    ws.cell(row=r, column=7).number_format = "0.0%"
    for c in ws[r]:
        c.font = Font(bold=True)

    ws = wb.create_sheet(t["ai"])
    header(ws, t["uh"], [40, 12, 18, 14, 14, 14, 16])
    dv = DataValidation(type="list", formula1=f'"{t["tiers"]}"', allow_blank=False)
    ws.add_data_validation(dv)
    rows = [(t["uses"][0], 1, 12, 21, t["std"]), (t["uses"][1], 1, 12, 21, t["std"]), (t["uses"][2], 3, 6, 21, t["adv"])]
    for i, (use, runs, acts, days, tier) in enumerate(rows, start=2):
        ws.append([use, runs, acts, days, tier, f"=IF(E{i}=\"{t['adv']}\",0.05,0.02)", f"=B{i}*C{i}*D{i}*F{i}"])
        dv.add(f"E{i}")
    n = len(rows) + 1
    ws.append([])
    ws.append([t["total"], "", "", "", "", "", f"=SUM(G2:G{n})"])
    tot = n + 2
    ws.append([t["price"], "", "", "", "", "", None])
    ws.append([t["cost"], "", "", "", "", "", f"=IF(G{tot+1}=\"\",\"\",G{tot}*G{tot+1})"])
    for rr in (tot, tot + 1, tot + 2):
        ws.cell(row=rr, column=1).font = Font(bold=True)
    ws.append([])
    ws.append([t["note"]])
    ws.cell(row=tot + 4, column=1).alignment = WRAP
    ws.merge_cells(start_row=tot + 4, start_column=1, end_row=tot + 4, end_column=7)
    ws.row_dimensions[tot + 4].height = 60
    wb.save(f"sap-joule-treasury-pilot.{lang}.xlsx")


if __name__ == "__main__":
    for lang in ("en", "es"):
        build(lang)
    print("ok")
