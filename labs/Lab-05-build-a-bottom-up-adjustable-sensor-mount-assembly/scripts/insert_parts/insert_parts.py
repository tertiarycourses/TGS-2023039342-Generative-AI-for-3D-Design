"""Lab 05: insert the supplied STEP parts into the active design, name them and ground the Base.

It only ADDS components to the root of the active design. Run it on a new, saved, empty design.
It does not create joints: you decide how the mechanism moves (Lab 05, steps 5 to 8).
"""
import os, traceback
import adsk.core, adsk.fusion

STEP_FOLDER = ""   # leave empty to pick the folder in a dialog, or type the full path to the lab data/step folder
PARTS = ["Base", "Spacer", "Arm", "Cradle", "Cradle_Screw", "Cradle_Nut", "Pivot_Screw", "Clamp_Knob", "Sensor"]


def insert_parts(app, folder):
    design = adsk.fusion.Design.cast(app.activeProduct)
    if not design:
        raise RuntimeError("Open a design first.")
    root, done = design.rootComponent, []
    if root.occurrences.count:
        raise RuntimeError("This design already has components. Start from a new, empty design.")
    for part in PARTS:
        path = os.path.join(folder, part + ".step")
        if not os.path.exists(path):
            raise RuntimeError("Missing file: " + path)
        before = root.occurrences.count
        app.importManager.importToTarget(app.importManager.createSTEPImportOptions(path), root)
        if root.occurrences.count != before + 1:
            raise RuntimeError(f"{part}: expected one new component, got {root.occurrences.count - before}")
        occ = root.occurrences.item(root.occurrences.count - 1)
        occ.component.name = part
        occ.isGroundToParent = part == "Base"
        done.append(occ.name + ("  (grounded)" if part == "Base" else ""))
    return done


def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        folder = STEP_FOLDER
        if not folder:
            dlg = ui.createFolderDialog()
            dlg.title = "Choose the data/step folder of Lab 05"
            if dlg.showDialog() != adsk.core.DialogResults.DialogOK:
                return
            folder = dlg.folder
        ui.messageBox("Inserted:\n" + "\n".join(insert_parts(app, folder)))
    except Exception:
        ui.messageBox("Insert failed:\n" + traceback.format_exc())
