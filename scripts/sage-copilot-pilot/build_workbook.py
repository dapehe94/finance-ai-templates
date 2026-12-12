#!/usr/bin/env python3
"""Builds sage-copilot-pilot.en.xlsx and .es.xlsx (Agents Finance template, MIT-0). Needs openpyxl.
Product, availability and price data from Sage's own pages (sage.com UK and Spain, Sage Intacct release
notes 2026 R1 and R4, Sage press release of 5 Nov 2026, Sage UK knowledge base, Sage X3 support blog),
all checked 27 November 2026. Not affiliated with Sage."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="00594F")
WRAP = Alignment(wrap_text=True, vertical="top")
CHECKED = "2026-11-27"

# (product, market, what Copilot does for finance en/es, how you get it en/es, official price en/es, source)
PRODUCTS = [
 ("Sage Accounting", "UK",
  ("Drafts late-payment reminders in your tone for you to review and send; VAT assistant (deadline nudges, checks for common mistakes, helps file to HMRC); flags pay that looks unusual; insights dashboard; receipt and invoice capture (Standard and Plus).",
   "Redacta recordatorios de cobro con tu tono para que los revises y envíes; asistente de IVA (avisos de plazo, revisa errores comunes, ayuda a presentar a HMRC); avisa de nóminas fuera de lo normal; panel de indicadores; captura de tiques y facturas (Standard y Plus)."),
  ("Included in every plan (Start, Standard, Plus).", "Incluido en todos los planes (Start, Standard, Plus)."),
  ("Start £20, Standard £43, Plus £59 per month excl. VAT (90% off for the first 10 months at the time of checking). Captures: 30 (Standard) or 100 (Plus) included, then £0.20 each.",
   "Start 20 £, Standard 43 £, Plus 59 £ al mes sin IVA (90 % de descuento los 10 primeros meses al comprobarlo). Capturas: 30 (Standard) o 100 (Plus) incluidas; después, 0,20 £ cada una."),
  "https://www.sage.com/en-gb/pricing/ ; https://www.sage.com/en-gb/sage-business-cloud/accounting/pricing/"),
 ("Sage 50 Accounts", "UK",
  ("Insights on profitability, overdue payments and customer and supplier activity; automated payment reminders; P&L and balance sheet commentary; natural-language report building; stock re-order prompts. AI Document Capture pre-fills supplier invoices for approval.",
   "Avisos sobre rentabilidad, impagados y actividad de clientes y proveedores; recordatorios de cobro automáticos; comentario de la cuenta de resultados y el balance; informes pedidos en lenguaje natural; avisos de reposición. AI Document Capture prerrellena facturas de proveedor para aprobarlas."),
  ("Included for the users covered by the subscription; extra users on request with fees. From v35 all eligible users get it (Sage knowledge base, updated 23 Nov 2026). UK only; v31.1 or later, a Sage account and cloud connected services.",
   "Incluido para los usuarios de la suscripción; más usuarios bajo petición, con coste. Desde la v35 lo tienen todos los usuarios con derecho (base de conocimiento de Sage, actualizada el 23/11/2026). Solo Reino Unido; v31.1 o posterior, cuenta Sage y servicios conectados a la nube."),
  ("Accounts Standard from £129/month + VAT (50 captures); Accounts Professional from £262/month + VAT (75 captures); extra captures £0.20.",
   "Accounts Standard desde 129 £/mes + IVA (50 capturas); Accounts Professional desde 262 £/mes + IVA (75 capturas); capturas extra a 0,20 £."),
  "https://www.sage.com/en-gb/products/sage-50-accounts/ ; https://gb-kb.sage.com/portal/app/portlets/results/viewsolution.jsp?solutionid=250603141756020"),
 ("Sage 50", "Spain",
  ("Through the Sage 50 mobile app: questions about your Sage 50 data, summaries, emails, meeting notes, notifications and quotes sent back to Sage 50. Aimed at the owner or manager, not at posting entries.",
   "A través de la app móvil de Sage 50: preguntas sobre tus datos, resúmenes, correos, notas de reuniones, avisos y presupuestos que vuelven a Sage 50. Pensado para el gerente, no para contabilizar."),
  ("Connect the Sage 50 mobile app. Sage's price page does not say which plans include it: ask before renewing.",
   "Conecta la app móvil de Sage 50. La página de precios no dice qué planes la incluyen: pregúntalo antes de renovar."),
  ("Essential €45/month + VAT (up to 2 users); other plans €102 and €154/month + VAT; monthly equivalent of annual billing.",
   "Essential 45 €/mes + IVA (hasta 2 usuarios); otros planes 102 € y 154 €/mes + IVA; precio mensualizado con pago anual."),
  "https://www.sage.com/es-es/productos/sage-50cloud/precios/"),
 ("Sage Active", "Spain",
  ("Flags overdue and soon-due invoices and unanswered quotes and prepares the reminder for you to review and send; explains financial reports. Separate AI capture of purchase invoices and receipts.",
   "Avisa de facturas vencidas o a punto de vencer y de presupuestos sin respuesta, y prepara el recordatorio para que lo revises y envíes; explica los informes financieros. Captura con IA de facturas de compra y tiques aparte."),
  ("Sage says Copilot is included free in Sage Active; the plan comparison marks it as a limited free period in Starter and Essentials. Not available in the Basque Country, Navarre, the Canary Islands, Ceuta or Melilla.",
   "Sage dice que Copilot está incluido gratis en Sage Active; la comparativa de planes lo marca como periodo gratuito limitado en Starter y Essentials. No disponible en País Vasco, Navarra, Canarias, Ceuta ni Melilla."),
  ("See the official page: prices did not render as text when we checked.", "Ver página oficial: los precios no se mostraban como texto al comprobarlo."),
  "https://www.sage.com/es-es/productos/sage-active/ ; https://www.sage.com/es-es/productos/sage-active/comparativa-productos/"),
 ("Sage Intacct", "AU, CA, SG, ZA, UK, US (varies by feature)",
  ("Finance Intelligence Agent: natural-language questions on Intacct data with 'View analysis' and 'How Copilot worked this out'. Close Automation: Close Agent, close workspace, subledger reconciliation assistant and AI variance analysis. Marketplace agents from certified partners (read-only today). AP, Assurance and Time agents; AP AI Workspace in limited rollout (Nov 2026); Cash and AR agents planned.",
   "Finance Intelligence Agent: preguntas en lenguaje natural sobre los datos de Intacct, con «View analysis» y «How Copilot worked this out». Close Automation: Close Agent, espacio de cierre, asistente de conciliación de auxiliares y análisis de desviaciones con IA. Agentes del Marketplace de partners certificados (hoy solo lectura). Agentes de AP, Assurance y Time; AI Workspace de AP en despliegue limitado (nov. 2026); agentes de caja y cobros, previstos."),
  ("FIA is its own subscription, GA in 2026 R4 (6 Nov 2026) in AU, CA, SG, ZA, UK, US. Close Automation: 'Sage Copilot Close Automation' subscription, all regions, via your account manager. Marketplace (CA, UK, US): needs FIA, role-based company and a paid AWS account.",
   "FIA es una suscripción propia, disponible en general desde la 2026 R4 (06/11/2026) en Australia, Canadá, Singapur, Sudáfrica, Reino Unido y EE. UU. Close Automation: suscripción «Sage Copilot Close Automation», todas las regiones, a través de tu gestor de cuenta. Marketplace (Canadá, Reino Unido, EE. UU.): exige FIA, empresa basada en roles y una cuenta de AWS de pago."),
  ("Intacct from £1,200/month excl. VAT (UK, bespoke quote). Sage does not publish the price of FIA or Close Automation.",
   "Intacct desde 1.200 £/mes sin IVA (Reino Unido, presupuesto a medida). Sage no publica el precio de FIA ni de Close Automation."),
  "https://www.intacct.com/ia/docs/en_US/releasenotes/2026/2026_Release_4/2026-R4-home.htm ; https://www.sage.com/en-gb/sage-business-cloud/intacct/pricing/"),
 ("Sage X3", "Global",
  ("Sage Copilot chat and Insights (2025 R2, 12.0.38). The chat answers sales-side questions (open orders, shipments, sales totals, top products, active customers); Insights flag delayed or unvalidated shipments and sales trends. Separate AI AP automation (document capture, classification, vendor matching).",
   "Chat e Insights de Sage Copilot (2025 R2, 12.0.38). El chat responde preguntas de ventas (pedidos abiertos, envíos, ventas del año, productos top, clientes activos); los Insights avisan de envíos retrasados o sin validar y tendencias de venta. Automatización de AP con IA aparte (captura, clasificación, casación con proveedor)."),
  ("Included with the X3 subscription per Sage's X3 support blog; needs 2025 R2 and up-to-date X3 Services (GraphQL). Uses the user's own security profile.",
   "Incluido en la suscripción de X3 según el blog de soporte de Sage X3; exige la 2025 R2 y X3 Services al día (GraphQL). Usa el perfil de seguridad del usuario."),
  ("'Does not currently have a published additional cost' (Sage X3 support blog, Jan 2026).", "«No tiene por ahora un coste adicional publicado» (blog de soporte de Sage X3, ene. 2026)."),
  "https://communityhub.sage.com/sage-global-solutions/sage_x3/b/sageerp_x3_product_support_blog/posts/setup-and-activation-of-sagex3-copilot-in-2025_5f00_r2 ; https://www.sage.com/en-us/news/press-releases/2026/02/sage-x3-brings-real-time-ai-driven-intelligence-to-help-mid-sized-businesses-act-faster/"),
]

CHECKLIST = [
 ("Write down product, edition, version and country: Copilot features differ by all four.", "Anota producto, edición, versión y país: las funciones de Copilot cambian según los cuatro."),
 ("Confirm in writing with Sage or your partner what is included, what is a separate subscription and its price.", "Confirma por escrito con Sage o tu partner qué está incluido, qué es suscripción aparte y su precio."),
 ("Check prerequisites: Sage 50 v31.1+ and a Sage account; X3 2025 R2 and X3 Services; Intacct role-based company for Marketplace agents.", "Revisa requisitos: Sage 50 v31.1+ y cuenta Sage; X3 2025 R2 y X3 Services; en Intacct, empresa basada en roles para el Marketplace."),
 ("Review user permissions first: Copilot answers within what the user can see.", "Revisa antes los permisos de cada usuario: Copilot responde dentro de lo que el usuario puede ver."),
 ("Decide who gets Copilot (Sage 50: users covered by the subscription; extra users cost more).", "Decide quién tiene Copilot (Sage 50: usuarios de la suscripción; los extra cuestan más)."),
 ("Switch it on first in a test company or sandbox where the product allows it.", "Actívalo primero en una empresa de pruebas o sandbox si el producto lo permite."),
 ("Run the test battery: each question checked against the standard report.", "Pasa la batería de pruebas: cada pregunta contrastada con el informe estándar."),
 ("Keep a human 'send' on every customer reminder for the first month.", "Mantén el «enviar» humano en cada recordatorio de cobro el primer mes."),
 ("Intacct: export roles, assignments and agent roles; save this month's agent roles as the baseline.", "Intacct: exporta roles, asignaciones y roles de agentes; guarda los de este mes como línea base."),
 ("Run sage_agent_access_review.py and fix every HIGH and MEDIUM finding.", "Ejecuta sage_agent_access_review.py y corrige cada hallazgo HIGH y MEDIUM."),
 ("Do not assign agent roles to people; keep them separate from user roles.", "No asignes roles de agente a personas; sepáralos de los roles de usuario."),
 ("After any agent update notice, re-run the review against the baseline.", "Tras cualquier aviso de actualización de un agente, repite la revisión contra la línea base."),
 ("Use the API Usage Detail report and audit trail to see which agent and user did what.", "Usa el informe API Usage Detail y la pista de auditoría para ver qué agente y qué usuario hicieron qué."),
 ("After a month, compare Copilot answers, reminders and variance notes with your own; sign off or narrow scope.", "Al mes, compara respuestas, recordatorios y notas de desviación con las tuyas; firma o reduce el alcance."),
]

# (question en/es, product, report to check against en/es)
TESTS = [
 ("List my vendors with overdue bills.", "Lista mis proveedores con facturas vencidas.", "Intacct FIA", "AP aging report", "Informe de antigüedad de AP"),
 ("Show me all bills that have not been paid, by vendor.", "Muéstrame las facturas de proveedor sin pagar, por proveedor.", "Intacct FIA", "AP open bills", "Facturas de AP abiertas"),
 ("Which expense accounts are over budget this month, and by how much?", "¿Qué cuentas de gasto superan el presupuesto este mes y en cuánto?", "Intacct Close Automation", "Budget vs actual (GL)", "Presupuesto frente a real (mayor)"),
 ("Does the AP subledger agree with the GL control account at period end?", "¿Cuadra el auxiliar de AP con la cuenta de control del mayor al cierre?", "Intacct Close Automation", "AP subledger vs trial balance", "Auxiliar de AP frente a balance de sumas y saldos"),
 ("Why did gross margin move versus last month?", "¿Por qué ha cambiado el margen bruto frente al mes pasado?", "Intacct FIA", "P&L by month + your notes", "Cuenta de resultados mensual + tus notas"),
 ("Which customers owe more than 60 days?", "¿Qué clientes deben a más de 60 días?", "Sage 50 / Sage Accounting", "Aged debtors", "Antigüedad de saldos de clientes"),
 ("Draft a reminder for the oldest overdue invoice.", "Redacta un recordatorio para la factura vencida más antigua.", "Sage 50 / Sage Accounting / Sage Active", "Aged debtors + customer file", "Antigüedad de clientes + ficha del cliente"),
 ("Summarise the profit and loss for the quarter.", "Resume la cuenta de resultados del trimestre.", "Sage 50", "P&L report", "Cuenta de resultados"),
 ("What are the strengths and weaknesses of the balance sheet?", "¿Cuáles son los puntos fuertes y débiles del balance?", "Sage 50", "Balance sheet", "Balance"),
 ("Show transactions with supplier X in the last year, grouped by type.", "Muestra los movimientos con el proveedor X del último año, agrupados por tipo.", "Sage 50", "Supplier activity report", "Informe de actividad del proveedor"),
 ("How much VAT do I owe this quarter?", "¿Cuánto IVA debo este trimestre?", "Sage Accounting", "VAT return draft", "Borrador de la declaración de IVA"),
 ("How many open sales orders will ship next week?", "¿Cuántos pedidos de venta abiertos se enviarán la semana que viene?", "Sage X3", "Sales order lines by ship date", "Líneas de pedido por fecha de envío"),
]

T = {
 "en": {"p": "Products", "t": "Test battery", "c": "Pilot checklist", "a": "Agent review",
        "ph": ["Product", "Market", "What Copilot does for finance", "How you get it", f"Official price (checked {CHECKED})", "Sources"],
        "th": ["#", "Question", "Product", "Check against", "Copilot answer (paste)", "Result", "Minutes to verify", "Notes"],
        "ch": ["#", "Step", "Owner", "Done (Y/N)", "Date"],
        "ah": ["Month", "Agents active", "HIGH findings", "MEDIUM findings", "LOW findings", "Fixed", "Open", "Status", "Reviewed by"],
        "res": "Correct,Partly correct,Wrong,No answer", "ok": "Correct",
        "sum": ["Tested", "Correct", "Partly correct", "Wrong or no answer", "% correct"],
        "clean": "Clean", "act": "Action needed",
        "note": "Prices and availability copied from Sage's own pages on 27 Nov 2026 (UK prices exclude VAT; Spain prices exclude VAT). Sage changes plans and promotions often: re-check before buying. The test results and agent review rows are fictitious examples."},
 "es": {"p": "Productos", "t": "Batería de pruebas", "c": "Checklist del piloto", "a": "Revisión de agentes",
        "ph": ["Producto", "Mercado", "Qué hace Copilot en finanzas", "Cómo se obtiene", f"Precio oficial (comprobado el {CHECKED})", "Fuentes"],
        "th": ["N.º", "Pregunta", "Producto", "Contrastar con", "Respuesta de Copilot (pegar)", "Resultado", "Minutos para verificar", "Notas"],
        "ch": ["N.º", "Paso", "Responsable", "Hecho (S/N)", "Fecha"],
        "ah": ["Mes", "Agentes activos", "Hallazgos HIGH", "Hallazgos MEDIUM", "Hallazgos LOW", "Corregidos", "Abiertos", "Estado", "Revisado por"],
        "res": "Correcta,Parcial,Incorrecta,Sin respuesta", "ok": "Correcta",
        "sum": ["Probadas", "Correctas", "Parciales", "Incorrectas o sin respuesta", "% correctas"],
        "clean": "Limpio", "act": "Requiere acción",
        "note": "Precios y disponibilidad copiados de las páginas de Sage el 27/11/2026 (precios del Reino Unido y de España sin IVA). Sage cambia a menudo planes y promociones: compruébalo antes de comprar. Los resultados de la batería y las filas de revisión son ejemplos ficticios."},
}

MARKETS_ES = {"UK": "Reino Unido", "Spain": "España", "Global": "Global",
              "AU, CA, SG, ZA, UK, US (varies by feature)": "AU, CA, SG, ZA, Reino Unido, EE. UU. (según función)"}
EXAMPLE_RESULTS = {"en": ["Correct", "Correct", "Partly correct", "Wrong", "Partly correct"], "es": ["Correcta", "Correcta", "Parcial", "Incorrecta", "Parcial"]}
REVIEW = [("2026-10", 2, 0, 1, 1, 1), ("2026-11", 2, 4, 1, 0, 2)]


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
    ws.title = t["p"]
    header(ws, t["ph"], [18, 16, 70, 55, 45, 50])
    for p in PRODUCTS:
        ws.append([p[0], p[1] if lang == "en" else MARKETS_ES[p[1]], p[2][k], p[3][k], p[4][k], p[5]])
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    ws.append([])
    ws.append([t["note"]])
    r = ws.max_row
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    ws.cell(row=r, column=1).alignment = WRAP
    ws.row_dimensions[r].height = 45

    ws = wb.create_sheet(t["t"])
    header(ws, t["th"], [5, 55, 24, 34, 40, 16, 12, 30])
    dv = DataValidation(type="list", formula1=f'"{t["res"]}"', allow_blank=True)
    ws.add_data_validation(dv)
    for i, q in enumerate(TESTS, start=1):
        res = EXAMPLE_RESULTS[lang][i - 1] if i <= len(EXAMPLE_RESULTS[lang]) else ""
        mins = [4, 3, 9, 12, 6][i - 1] if i <= 5 else None
        ws.append([i, q[k], q[2], q[3 + k], "", res, mins, ""])
        ws.cell(row=i + 1, column=2).alignment = WRAP
        dv.add(f"F{i + 1}")
    n = len(TESTS) + 1
    opts = t["res"].split(",")
    ws.append([])
    base = n + 2
    labels = t["sum"]
    ws.append([labels[0], f'=COUNTA(F2:F{n})'])
    ws.append([labels[1], f'=COUNTIF(F2:F{n},"{opts[0]}")'])
    ws.append([labels[2], f'=COUNTIF(F2:F{n},"{opts[1]}")'])
    ws.append([labels[3], f'=COUNTIF(F2:F{n},"{opts[2]}")+COUNTIF(F2:F{n},"{opts[3]}")'])
    ws.append([labels[4], f'=IF(B{base}=0,"",B{base + 1}/B{base})'])
    ws.cell(row=base + 4, column=2).number_format = "0.0%"
    for rr in range(base, base + 5):
        ws.cell(row=rr, column=1).font = Font(bold=True)

    ws = wb.create_sheet(t["c"])
    header(ws, t["ch"], [5, 95, 18, 12, 12])
    for i, s in enumerate(CHECKLIST, start=1):
        ws.append([i, s[k], "", "", ""])
        ws.cell(row=i + 1, column=2).alignment = WRAP

    ws = wb.create_sheet(t["a"])
    header(ws, t["ah"], [10, 12, 12, 14, 12, 10, 10, 18, 16])
    for i, (m, ag, hi, me, lo, fx) in enumerate(REVIEW, start=2):
        ws.append([m, ag, hi, me, lo, fx, f"=C{i}+D{i}+E{i}-F{i}", f'=IF(C{i}+D{i}-F{i}>0,"{t["act"]}","{t["clean"]}")', ""])
    wb.save(f"sage-copilot-pilot.{lang}.xlsx")


if __name__ == "__main__":
    for lang in ("en", "es"):
        build(lang)
    print("ok")
