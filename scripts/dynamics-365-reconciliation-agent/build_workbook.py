#!/usr/bin/env python3
"""Builds reconciliation-agent-pilot.en.xlsx and .es.xlsx (Agents Finance template, MIT-0). Needs openpyxl."""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

L = {
 "en": {
  "sheets": ["Setup checklist", "Pilot log", "Policy", "KPIs", "Monthly sign-off"],
  "chk_head": ["#", "Step", "Where (Microsoft Learn)", "Owner", "Done (Y/N)", "Date", "Evidence / note"],
  "steps": [
   ("Dynamics 365 Finance is on version 10.0.46 or later", "Set up and configure the Account reconciliation agent"),
   ("Feature management: Immersive Home, Agent management and (Production ready preview) Account reconciliation agent are on", "Set up and configure the Account reconciliation agent"),
   ("Power Platform admin center: Copilot for finance and operations apps 1.0.3048.2+ and Copilot in Microsoft Dynamics 365 Finance 1.0.3049.1+", "Set up and configure the Account reconciliation agent"),
   ("Copilot Studio: the Account reconciliation agent is published in the environment and shared with the organisation (check DLP policies)", "Set up and configure the Account reconciliation agent"),
   ("Dedicated agent identity created in Dataverse and in Finance, with only the roles Microsoft lists", "Set up and configure the Account reconciliation agent"),
   ("'Move data across regions' reviewed against your data residency rules before enabling it", "Account Reconciliation Agent (production ready preview)"),
   ("Agent deployed (deployment wizard or manual connections + flows) and enabled", "Set up and configure the Account reconciliation agent"),
   ("Start date set after the last period you reconciled by hand", "Account Reconciliation Agent (production ready preview)"),
   ("Modules added and ordered by priority (start with one module and one legal entity)", "Account Reconciliation Agent (production ready preview)"),
   ("Daily or monthly exception limit set, with 50/75/90% alerts and 'run skipped' notification", "Account Reconciliation Agent (production ready preview)"),
   ("Main accounts that are subledger control accounts block manual entry", "Account reconciliation (workspace)"),
   ("Policy sheet agreed with the controller (tolerances, materiality, second reviewer)", "Agents Finance template"),
   ("Pilot log exported weekly and run through recon_shadow_check.py", "Agents Finance template"),
  ],
  "log_head": ["Date", "Legal entity", "Area", "Voucher", "Main account", "Issue type", "Difference", "Agent suggested", "Final action", "Actioned by", "Reviewed by", "Comment", "Group id", "Undone (yes/no)"],
  "pol": [("Rounding tolerance", 1), ("Accept-without-change tolerance", 5), ("Materiality (second reviewer from)", 10000), ("Bulk group materiality", 25000)],
  "pol_head": ["Parameter", "Value", "Note"],
  "pol_note": "Agents Finance example values: set your own with the controller.",
  "kpi_head": ["Indicator", "Value"],
  "kpi": ["Rows in pilot log", "Rows with an agent suggestion", "Agent suggestion kept by the person", "Agreement rate",
          "Accepted without change above tolerance (count)", "Journal entries or reversals at or above materiality without an independent reviewer",
          "Rows without comment (excluding link transactions)", "Undone actions", "Still open (no final action)"],
  "so_head": ["Period", "Legal entity", "Module", "Open exceptions at close", "Addressed in period", "Accepted without change (total amount)", "High flags from script", "Reviewer", "Sign-off date", "Comment"],
  "actions": ["Accept without change", "Create journal entry", "Reverse", "Link transactions"],
 },
 "es": {
  "sheets": ["Checklist de alta", "Registro del piloto", "Política", "Indicadores", "Firma mensual"],
  "chk_head": ["#", "Paso", "Dónde (Microsoft Learn)", "Responsable", "Hecho (S/N)", "Fecha", "Evidencia / nota"],
  "steps": [
   ("Dynamics 365 Finance en la versión 10.0.46 o posterior", "Set up and configure the Account reconciliation agent"),
   ("Feature management: Immersive Home, Agent management y (Production ready preview) Account reconciliation agent activadas", "Set up and configure the Account reconciliation agent"),
   ("Power Platform admin center: Copilot for finance and operations apps 1.0.3048.2+ y Copilot in Microsoft Dynamics 365 Finance 1.0.3049.1+", "Set up and configure the Account reconciliation agent"),
   ("Copilot Studio: el agente Account reconciliation publicado en el entorno y compartido con la organización (revisar directivas DLP)", "Set up and configure the Account reconciliation agent"),
   ("Identidad propia del agente creada en Dataverse y en Finance, solo con los roles que indica Microsoft", "Set up and configure the Account reconciliation agent"),
   ("'Move data across regions' revisado frente a vuestras reglas de residencia de datos antes de activarlo", "Account Reconciliation Agent (production ready preview)"),
   ("Agente desplegado (asistente de despliegue o conexiones y flujos a mano) y habilitado", "Set up and configure the Account reconciliation agent"),
   ("Fecha de inicio posterior al último periodo conciliado a mano", "Account Reconciliation Agent (production ready preview)"),
   ("Módulos añadidos y ordenados por prioridad (empezar con un módulo y una sociedad)", "Account Reconciliation Agent (production ready preview)"),
   ("Límite diario o mensual de excepciones, con avisos al 50/75/90 % y aviso de ejecución omitida", "Account Reconciliation Agent (production ready preview)"),
   ("Las cuentas contables de control de los auxiliares no admiten asientos manuales", "Account reconciliation (workspace)"),
   ("Hoja de política acordada con el controller (tolerancias, importancia relativa, segundo revisor)", "Plantilla de Agents Finance"),
   ("Registro del piloto exportado cada semana y pasado por recon_shadow_check.py", "Plantilla de Agents Finance"),
  ],
  "log_head": ["Fecha", "Sociedad", "Área", "Asiento (voucher)", "Cuenta contable", "Tipo de excepción", "Diferencia", "Propuesta del agente", "Acción final", "Hecho por", "Revisado por", "Comentario", "Id de grupo", "Deshecho (yes/no)"],
  "pol": [("Tolerancia de redondeo", 1), ("Tolerancia para aceptar sin cambios", 5), ("Importancia relativa (segundo revisor desde)", 10000), ("Importancia relativa de un grupo masivo", 25000)],
  "pol_head": ["Parámetro", "Valor", "Nota"],
  "pol_note": "Valores de ejemplo de Agents Finance: fijad los vuestros con el controller.",
  "kpi_head": ["Indicador", "Valor"],
  "kpi": ["Filas en el registro", "Filas con propuesta del agente", "Propuesta mantenida por la persona", "Tasa de acuerdo",
          "Aceptadas sin cambios por encima de la tolerancia (n.º)", "Asientos o reversiones desde la importancia relativa sin revisor independiente",
          "Filas sin comentario (salvo vincular transacciones)", "Acciones deshechas", "Abiertas (sin acción final)"],
  "so_head": ["Periodo", "Sociedad", "Módulo", "Excepciones abiertas al cierre", "Resueltas en el periodo", "Aceptado sin cambios (importe total)", "Avisos altos del script", "Revisor", "Fecha de firma", "Comentario"],
  "actions": ["Accept without change", "Create journal entry", "Reverse", "Link transactions"],
 },
}
BOLD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="0F766E")

def head(ws, cols):
    ws.append(cols)
    for c in ws[1]:
        c.font, c.fill = BOLD, FILL
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"

def build(lang):
    t = L[lang]
    wb = Workbook()
    ws = wb.active; ws.title = t["sheets"][0]
    head(ws, t["chk_head"])
    for i, (s, w) in enumerate(t["steps"], 1):
        ws.append([i, s, w, "", "", "", ""])
    for col, wdt in zip("ABCDEFG", (5, 70, 45, 16, 12, 12, 40)):
        ws.column_dimensions[col].width = wdt
    log = wb.create_sheet(t["sheets"][1]); head(log, t["log_head"])
    with open("agent-actions.example.csv", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            log.append(["2026-10-31", r["legal_entity"], r["area"], r["voucher"], r["main_account"], r["issue_type"],
                        float(r["difference"]), r["suggested_action"], r["final_action"], r["actioned_by"],
                        r["reviewed_by"], r["comment"], r["group_id"], r["undone"]])
    dv = DataValidation(type="list", formula1='"' + ",".join(t["actions"]) + '"', allow_blank=True)
    log.add_data_validation(dv); dv.add("H2:I500")
    for col in "ABCDEFGHIJKLMN":
        log.column_dimensions[col].width = 16
    log.column_dimensions["L"].width = 50
    pol = wb.create_sheet(t["sheets"][2]); head(pol, t["pol_head"])
    for name, v in t["pol"]:
        pol.append([name, v, t["pol_note"]])
    pol.column_dimensions["A"].width = 45; pol.column_dimensions["C"].width = 60
    P = "'" + t["sheets"][2] + "'!"
    G = "'" + t["sheets"][1] + "'!"
    k = wb.create_sheet(t["sheets"][3]); head(k, t["kpi_head"])
    R = "2:500"
    f = [
      f'=COUNTA({G}D2:D500)',
      f'=COUNTA({G}H2:H500)',
      f'=SUMPRODUCT(({G}H2:H500<>"")*({G}H2:H500={G}I2:I500))',
      '=IF(B3=0,"",B4/B3)',
      f'=SUMPRODUCT(({G}I2:I500="Accept without change")*(ABS({G}G2:G500)>{P}B3))',
      f'=SUMPRODUCT((({G}I2:I500="Create journal entry")+({G}I2:I500="Reverse"))*(ABS({G}G2:G500)>={P}B4)*(({G}K2:K500="")+({G}K2:K500={G}J2:J500)>0))',
      f'=SUMPRODUCT(({G}D2:D500<>"")*({G}I2:I500<>"Link transactions")*({G}I2:I500<>"")*({G}L2:L500=""))',
      f'=COUNTIF({G}N2:N500,"yes")',
      f'=SUMPRODUCT(({G}D2:D500<>"")*({G}I2:I500=""))',
    ]
    for name, formula in zip(t["kpi"], f):
        k.append([name, formula])
    k["B5"].number_format = "0.0%"
    k.column_dimensions["A"].width = 80; k.column_dimensions["B"].width = 14
    so = wb.create_sheet(t["sheets"][4]); head(so, t["so_head"])
    for col in "ABCDEFGHIJ":
        so.column_dimensions[col].width = 18
    wb.save(f"reconciliation-agent-pilot.{lang}.xlsx")

for lang in ("en", "es"):
    build(lang)
print("ok")
