#!/usr/bin/env python3
"""Builds chatgpt-accounting-pilot.en.xlsx and .es.xlsx (Agents Finance template, MIT-0). Needs openpyxl.
Connector facts from OpenAI's ChatGPT for Accounting page, its Help Center article and release notes
(18 November 2026), OpenAI's plugin listings, and the vendors' own pages (Intuit, Xero, BILL, FreshBooks,
Campfire, Rillet). All checked 25 November 2026. Not affiliated with OpenAI or any vendor listed."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="1F4E79")
WRAP = Alignment(wrap_text=True, vertical="top")

# (connector, can do en/es, writes en/es, controls en/es, availability en/es, source, our control en/es)
CONNECTORS = [
 ("Intuit QuickBooks (QuickBooks Online)",
  ("Reports (P&L, cash flow, balance sheet, AR/AP aging); manage invoices, estimates, payments, customers, products and payroll from chat; skills such as email-to-estimate-invoice.",
   "Informes (PyG, flujo de caja, balance, antigüedad de cobros y pagos); gestionar facturas, presupuestos, cobros, clientes, productos y nóminas desde el chat; skills como email-to-estimate-invoice."),
  ("Yes", "Sí"),
  ("Intuit: drafts are edited and approved by the user; estimates, invoices, payment links and reminders are not sent without approval.",
   "Intuit: el usuario edita y aprueba los borradores; presupuestos, facturas, enlaces de pago y recordatorios no se envían sin aprobación."),
  ("QuickBooks Online customers in the US.", "Clientes de QuickBooks Online en EE. UU."),
  "openai.com/business/plugins/quickbooks; Intuit help 'Connect QuickBooks Online to ChatGPT'; Intuit fall 2026 release guide",
  ("Draft only; open every invoice in QuickBooks before you approve sending.", "Solo borradores; abre cada factura en QuickBooks antes de aprobar el envío.")),
 ("Xero",
  ("P&L, cash position, outstanding invoices, top customers; month-end report drafts from your template; links back to Xero.",
   "PyG, posición de caja, facturas pendientes, mejores clientes; borradores del informe de cierre con tu plantilla; enlaces a Xero."),
  ("No (read-only)", "No (solo lectura)"),
  ("Xero: no creating, editing, approving, reconciling, paying or posting journals; follows your Xero permissions.",
   "Xero: no crea, edita, aprueba, concilia, paga ni contabiliza asientos; respeta tus permisos de Xero."),
  ("ChatGPT for Accounting integration: US (Xero, 19 Nov 2026). Free or paid ChatGPT account plus active Xero subscription.",
   "Integración con ChatGPT for Accounting: EE. UU. (Xero, 19/11/2026). Cuenta de ChatGPT gratuita o de pago y suscripción activa a Xero."),
  "openai.com/business/plugins/xero; xero.com/us/campaign/chatgpt-xero-plugin; Xero blog 19 Nov 2026",
  ("Entries are keyed in Xero by a person; use ChatGPT for the review and the draft.", "Los asientos los mete una persona en Xero; usa ChatGPT para revisar y redactar.")),
 ("BILL",
  ("Search bills, payments, invoices and card transactions; summarise what is due or outstanding.",
   "Buscar facturas recibidas, pagos, facturas emitidas y gastos con tarjeta; resumir vencimientos y pendientes."),
  ("No (read-only)", "No (solo lectura)"),
  ("BILL: creating, editing, approving and paying not yet available; runs as the signed-in user's BILL role; one organisation per connection.",
   "BILL: crear, editar, aprobar y pagar aún no está disponible; funciona con el rol de BILL del usuario; una organización por conexión."),
  ("Active BILL account in a US-based organisation; MCP server in beta.", "Cuenta de BILL activa en una organización de EE. UU.; servidor MCP en beta."),
  "openai.com/business/plugins/bill; developer.bill.com BILL MCP Server",
  ("Use it to plan the payment run; approvals and payments stay in BILL.", "Úsalo para preparar la remesa de pagos; aprobaciones y pagos siguen en BILL.")),
 ("FreshBooks",
  ("Profitability, expenses by category, revenue and cash position, overdue invoices, missing receipts, sales tax tie-out questions.",
   "Rentabilidad, gastos por categoría, ingresos y caja, facturas vencidas, recibos que faltan, cuadre del impuesto sobre ventas."),
  ("No (read-only)", "No (solo lectura)"),
  ("FreshBooks: cannot change anything in the account; answers limited to the user's FreshBooks role.",
   "FreshBooks: no puede cambiar nada en la cuenta; las respuestas se limitan al rol del usuario en FreshBooks."),
  ("Australia, Canada, Europe, Mexico, New Zealand, Singapore, US and UK; free or paid ChatGPT account.",
   "Australia, Canadá, Europa, México, Nueva Zelanda, Singapur, EE. UU. y Reino Unido; cuenta de ChatGPT gratuita o de pago."),
  "openai.com/business/plugins/freshbooks; FreshBooks support 'How does the FreshBooks plugin for ChatGPT work?'; FreshBooks press release",
  ("Read and review only.", "Solo lectura y revisión.")),
 ("Oracle NetSuite (AI Connector Service)",
  ("Access and interact with NetSuite data and functionality through MCP: reports, records, processes.",
   "Acceso e interacción con datos y funciones de NetSuite vía MCP: informes, registros, procesos."),
  ("Depends on role and tools", "Según rol y herramientas"),
  ("OpenAI listing: maintains NetSuite's existing role-based security model.", "Ficha de OpenAI: mantiene el modelo de seguridad por roles de NetSuite."),
  ("Not stated on the listing.", "No lo indica la ficha."),
  "openai.com/business/plugins/netsuite",
  ("Give the integration user a role without posting or approval permissions for the pilot.", "Para el piloto, rol de integración sin permisos de contabilizar ni aprobar.")),
 ("Oracle NetSuite QuickStart",
  ("Accounting, banking, subscriptions, SaaS metrics and reporting for early-stage startups; 'take action' without switching tools; proposed bank matches.",
   "Contabilidad, bancos, suscripciones, métricas SaaS e informes para startups; «actuar» sin cambiar de herramienta; propuestas de casación bancaria."),
  ("Not detailed", "Sin detallar"),
  ("The listing does not say which actions write.", "La ficha no detalla qué acciones escriben."),
  ("Not stated on the listing.", "No lo indica la ficha."),
  "openai.com/business/plugins/oracle-netsuite-quickstart",
  ("Ask the vendor for the tool list before allowing writes.", "Pide al proveedor la lista de herramientas antes de permitir escrituras.")),
 ("Rillet",
  ("Retrieve financial data and manage invoices, bills, customers, vendors, journal entries, bank activity, contracts and reports.",
   "Consultar datos y gestionar facturas, proveedores, clientes, asientos, movimientos bancarios, contratos e informes."),
  ("Yes", "Sí"),
  ("Rillet API: with an approval workflow on, a new invoice is held (202, PENDING) and nothing is booked or sent until approved; idempotency key for retries.",
   "API de Rillet: con un flujo de aprobación activo, la factura queda retenida (202, PENDING) y no se contabiliza ni envía hasta aprobarla; clave de idempotencia para reintentos."),
  ("Not stated on the listing.", "No lo indica la ficha."),
  "openai.com/business/plugins/rillet; docs.api.rillet.com (MCP; Create an invoice)",
  ("Turn on approval workflows for invoices and journal entries before connecting.", "Activa los flujos de aprobación de facturas y asientos antes de conectar.")),
 ("Campfire",
  ("Find bills, invoices, contracts, journal entries; analyse reports and budgets; inspect close tasks; create, update and delete supported records with the necessary access.",
   "Buscar facturas, contratos y asientos; analizar informes y presupuestos; revisar tareas de cierre; crear, modificar y borrar registros admitidos con el acceso necesario."),
  ("Yes, with approvals", "Sí, con aprobaciones"),
  ("Existing permissions, approval requirements and closed-period controls govern changes; every OAuth tool call is in the connection audit history.",
   "Permisos, aprobaciones y bloqueo de periodos cerrados rigen los cambios; cada llamada OAuth queda en el historial de auditoría de la conexión."),
  ("Not stated on the listing.", "No lo indica la ficha."),
  "openai.com/business/plugins/campfire; campfire.ai blog 18 Nov 2026",
  ("Review the audit history weekly during the pilot.", "Revisa el historial de auditoría cada semana durante el piloto.")),
 ("Any other app: computer use",
  ("ChatGPT sees and operates the app's screen on macOS or Windows (desktop app, Work or Codex).",
   "ChatGPT ve y maneja la pantalla de la aplicación en macOS o Windows (app de escritorio, Work o Codex)."),
  ("Whatever your user can do on screen", "Lo que tu usuario pueda hacer en pantalla"),
  ("Asks permission per app; admins can restrict apps; OpenAI says to stay present for sensitive flows and prefer a plugin or MCP when one exists.",
   "Pide permiso por aplicación; el admin puede restringir apps; OpenAI aconseja estar presente en flujos sensibles y preferir plugin o MCP si existe."),
  ("'Supported regions'; EEA, UK and Switzerland since 16 Jun 2026 (OpenAI changelog).", "«Regiones admitidas»; EEE, Reino Unido y Suiza desde el 16/06/2026 (changelog de OpenAI)."),
  "learn.chatgpt.com/docs/computer-use; OpenAI Developer Community 16 Jun 2026",
  ("Use a user with no approval or payment rights and check every record in the app.", "Usa un usuario sin permisos de aprobar ni pagar y revisa cada registro en la app.")),
]

# Spain: not in the launch list
SPAIN = [
 ("Holded", ("Own remote MCP server (OAuth 2.1); profiles analyst (read-only), operational (read and write) or custom.", "Servidor MCP remoto propio (OAuth 2.1); perfiles analista (solo lectura), operativo (lectura y escritura) o personalizado."),
  ("Not a launch partner; add as a custom MCP app if your plan and workspace allow it.", "No es socio del lanzamiento; se añade como app MCP personalizada si tu plan y workspace lo permiten."),
  ("Start with the analyst profile.", "Empieza con el perfil analista.")),
 ("Odoo 20", ("Odoo's own MCP server at <database>/mcp; read tools by default, write tools exposed one by one.", "Servidor MCP propio en <base de datos>/mcp; herramientas de lectura por defecto, las de escritura se exponen una a una."),
  ("Not a launch partner; custom MCP app.", "No es socio del lanzamiento; app MCP personalizada."),
  ("Keep write tools off for the pilot.", "Deja apagadas las herramientas de escritura en el piloto.")),
 ("a3 (Wolters Kluwer)", ("No plugin found.", "Sin plugin."), ("Computer use or file exports only.", "Solo computer use o exportaciones de ficheros."),
  ("Prefer exports plus the entry gate; key entries yourself.", "Mejor exportaciones y el filtro de asientos; los asientos los metes tú.")),
 ("Sage 50 (Spain)", ("No plugin found.", "Sin plugin."), ("Computer use or file exports only.", "Solo computer use o exportaciones de ficheros."),
  ("Same as a3.", "Igual que a3.")),
]

CHECKLIST = [
 ("Decide the scope: one company, one month, one task (bill entry, bank reconciliation or month-end report).", "Decide el alcance: una sociedad, un mes, una tarea (registro de facturas, conciliación bancaria o informe de cierre)."),
 ("Check which connector your ledger has and whether it reads or writes (sheet Connectors).", "Comprueba qué conector tiene tu programa y si lee o escribe (hoja Conectores)."),
 ("In Business, decide who may install Accounting; in Enterprise, the admin approves it and reviews its included apps.", "En Business, decide quién puede instalar Accounting; en Enterprise, el admin lo aprueba y revisa sus apps incluidas."),
 ("Connect with a user whose role cannot approve, pay or post to closed periods.", "Conecta con un usuario cuyo rol no pueda aprobar, pagar ni contabilizar en periodos cerrados."),
 ("Turn on the ledger's own approval workflow and period locks before connecting (Rillet, Campfire, NetSuite roles).", "Activa los flujos de aprobación y el cierre de periodos del propio programa antes de conectar (Rillet, Campfire, roles de NetSuite)."),
 ("Export the chart of accounts and the last 90 days of booked documents for the duplicate check.", "Exporta el plan de cuentas y los documentos contabilizados de los últimos 90 días para el control de duplicados."),
 ("Write the policy file: company, closed-through date, tax rates, restricted accounts, approval threshold.", "Escribe el fichero de política: sociedad, fecha de cierre, tipos de impuesto, cuentas restringidas, umbral de aprobación."),
 ("Ask ChatGPT for proposals as a CSV with the source document for each line (prompt 1); nothing is created yet.", "Pide a ChatGPT las propuestas en CSV con el documento origen de cada línea (prompt 1); aún no se crea nada."),
 ("Run chatgpt_entry_gate.py; only READY lines go forward, NEEDS_APPROVAL lines go to the named approver.", "Ejecuta chatgpt_entry_gate.py; solo pasan las líneas READY y las NEEDS_APPROVAL van al aprobador designado."),
 ("If a write timed out or its status is unclear, look in the ledger before retrying.", "Si una escritura se cortó o su estado no está claro, mira en el programa antes de reintentar."),
 ("Log each proposal as accepted, edited or rejected (sheet Review log).", "Anota cada propuesta como aceptada, editada o rechazada (hoja Registro)."),
 ("At month end, compare ChatGPT's figures with the ledger's own reports and sign the review before widening scope.", "A fin de mes, compara las cifras de ChatGPT con los informes del propio programa y firma la revisión antes de ampliar el alcance."),
]

T = {
 "en": dict(c="Connectors", s="Outside the list", k="Checklist", l="Review log",
            ch=["Connector", "What ChatGPT can do (listing)", "Writes to the ledger?", "Controls documented", "Availability", "Source", "Our control"],
            sh=["Software", "AI access route", "In ChatGPT for Accounting?", "Our control"],
            kh=["#", "Step", "Owner", "Done (Y/N)", "Date"],
            lh=["Proposal", "Counterparty", "Gross", "Gate status", "Decision", "Reviewer", "Date", "Comment"],
            dec=["Accepted", "Edited", "Rejected"], summ="Summary", tot="Proposals logged", acc="Accepted", ed="Edited", rej="Rejected",
            rate="Accepted unchanged (%)", blk="Blocked by the gate", note="Agents Finance template (MIT-0). Facts checked 25 Nov 2026; availability changes, check each listing."),
 "es": dict(c="Conectores", s="Fuera de la lista", k="Checklist", l="Registro",
            ch=["Conector", "Qué puede hacer ChatGPT (ficha)", "¿Escribe en la contabilidad?", "Controles documentados", "Disponibilidad", "Fuente", "Nuestro control"],
            sh=["Programa", "Vía de acceso para la IA", "¿En ChatGPT for Accounting?", "Nuestro control"],
            kh=["#", "Paso", "Responsable", "Hecho (S/N)", "Fecha"],
            lh=["Propuesta", "Tercero", "Total", "Estado del filtro", "Decisión", "Revisor", "Fecha", "Comentario"],
            dec=["Aceptada", "Editada", "Rechazada"], summ="Resumen", tot="Propuestas anotadas", acc="Aceptadas", ed="Editadas", rej="Rechazadas",
            rate="Aceptadas sin cambios (%)", blk="Bloqueadas por el filtro", note="Plantilla de Agents Finance (MIT-0). Datos comprobados el 25/11/2026; la disponibilidad cambia, revisa cada ficha."),
}

EXAMPLE = [("P-01", "Gestoría Medina SLP", 423.50, "READY"), ("P-02", "Ferretería Ruiz SA", 453.75, "BLOCK"),
           ("P-03", "Suministros Delta SL", 1500.40, "NEEDS_REVIEW"), ("P-04", "Maquinaria Iberia SA", 5808.00, "NEEDS_APPROVAL")]


def header(ws, cols, widths):
    ws.append(cols)
    for i, c in enumerate(ws[ws.max_row], start=1):
        c.font, c.fill, c.alignment = HEAD, FILL, WRAP
        ws.column_dimensions[c.column_letter].width = widths[i - 1]


def build(lang: str) -> None:
    t, i = T[lang], 0 if lang == "en" else 1
    wb = Workbook()
    ws = wb.active
    ws.title = t["c"]
    header(ws, t["ch"], [28, 50, 18, 50, 36, 40, 40])
    for name, can, wr, ctl, av, src, ours in CONNECTORS:
        ws.append([name, can[i], wr[i], ctl[i], av[i], src, ours[i]])
    ws.append([])
    ws.append([t["note"]])
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    ws.freeze_panes = "B2"

    ws = wb.create_sheet(t["s"])
    header(ws, t["sh"], [22, 60, 44, 40])
    for name, route, inlist, ours in SPAIN:
        ws.append([name, route[i], inlist[i], ours[i]])
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP

    ws = wb.create_sheet(t["k"])
    header(ws, t["kh"], [5, 80, 16, 12, 12])
    for n, step in enumerate(CHECKLIST, start=1):
        ws.append([n, step[i], "", "", ""])
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    yn = DataValidation(type="list", formula1='"Y,N"' if lang == "en" else '"S,N"', allow_blank=True)
    ws.add_data_validation(yn)
    yn.add(f"D2:D{len(CHECKLIST) + 1}")

    ws = wb.create_sheet(t["l"])
    header(ws, t["lh"], [11, 26, 12, 16, 13, 14, 12, 40])
    for pid, cp, g, st in EXAMPLE:
        ws.append([pid, cp, g, st, "", "", "", ""])
    last = 201
    dv = DataValidation(type="list", formula1='"' + ",".join(t["dec"]) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"E2:E{last}")
    ws["J1"], ws["J1"].font = t["summ"], Font(bold=True)
    rows = [(t["tot"], f"=COUNTA(A2:A{last})"),
            (t["acc"], f'=COUNTIF(E2:E{last},"{t["dec"][0]}")'),
            (t["ed"], f'=COUNTIF(E2:E{last},"{t["dec"][1]}")'),
            (t["rej"], f'=COUNTIF(E2:E{last},"{t["dec"][2]}")'),
            (t["rate"], "=IF(SUM(K3:K5)=0,0,ROUND(K3/SUM(K3:K5)*100,1))"),
            (t["blk"], f'=COUNTIF(D2:D{last},"BLOCK")')]
    for r, (label, f) in enumerate(rows, start=2):
        ws[f"J{r}"], ws[f"K{r}"] = label, f
    ws.column_dimensions["J"].width = 28
    ws.column_dimensions["K"].width = 10
    ws.freeze_panes = "A2"
    wb.save(f"chatgpt-accounting-pilot.{lang}.xlsx")


if __name__ == "__main__":
    for lang in ("en", "es"):
        build(lang)
    print("built chatgpt-accounting-pilot.en.xlsx and chatgpt-accounting-pilot.es.xlsx")
