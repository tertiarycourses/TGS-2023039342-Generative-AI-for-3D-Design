"""Labs 02, 03, 04 and 06: read a CSV of named dimensions and create or update Fusion user parameters.

Read it before you run it. It changes user parameters in the ACTIVE design and nothing else.
CSV columns: name, expression, unit, comment  (expression carries its own unit, for example "120 mm").
Run it from Fusion (Scripts and Add-Ins) or ask Claude Code to run it through the Fusion MCP server.
"""
import csv, os, traceback
import adsk.core, adsk.fusion

CSV_FILE = ""   # leave empty to pick the file in a dialog, or type the full path


def import_parameters(app, path):
    design = adsk.fusion.Design.cast(app.activeProduct)
    if not design:
        raise RuntimeError("Open a design and switch to the Design workspace first.")
    made, changed = [], []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            name, expr = row["name"].strip(), row["expression"].strip()
            found = design.userParameters.itemByName(name)
            if found:
                if found.expression != expr:
                    changed.append(f"{name}: {found.expression} -> {expr}")
                    found.expression = expr
            else:
                value = adsk.core.ValueInput.createByString(expr)
                if not design.userParameters.add(name, value, row["unit"].strip(), row.get("comment", "")):
                    raise RuntimeError(f"Fusion refused the parameter {name} = {expr}")
                made.append(f"{name} = {expr}")
    return made, changed


def pick_csv(ui):
    if CSV_FILE:
        return CSV_FILE
    dlg = ui.createFileDialog()
    dlg.title, dlg.filter = "Choose the parameter CSV", "CSV files (*.csv)"
    return dlg.filename if dlg.showOpen() == adsk.core.DialogResults.DialogOK else None


def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        path = pick_csv(ui)
        if path:
            made, changed = import_parameters(app, path)
            ui.messageBox(f"Created {len(made)}\n" + "\n".join(made) + f"\n\nChanged {len(changed)}\n" + "\n".join(changed))
    except Exception:
        ui.messageBox("Import failed:\n" + traceback.format_exc())
