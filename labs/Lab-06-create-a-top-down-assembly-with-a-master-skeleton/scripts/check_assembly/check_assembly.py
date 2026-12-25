"""Labs 05, 06, 08 and 11: write three evidence files about the active assembly. Changes nothing in the model.

  components.csv     component, grounded, volume in cm3, mass in g
  joints.csv         joint, type, component one, component two, health
  interference.csv   every overlapping pair and its volume in mm3 (header only when there is none)

Move the joint to the position you want to test, then run it again with another OUTPUT folder.
The Fusion API works in centimetres and kilograms, so this script converts before it writes.
"""
import csv, os, traceback
import adsk.core, adsk.fusion

OUTPUT_FOLDER = ""   # leave empty to pick the folder in a dialog


def write(folder, name, head, body):
    with open(os.path.join(folder, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(body)


def check_assembly(app, folder):
    design = adsk.fusion.Design.cast(app.activeProduct)
    if not design:
        raise RuntimeError("Open the assembly first.")
    root = design.rootComponent
    occs = [root.allOccurrences.item(i) for i in range(root.allOccurrences.count)]
    comps = []
    for o in occs:
        p = o.physicalProperties
        comps.append([o.fullPathName, "yes" if o.isGroundToParent else "no", round(p.volume, 2), round(p.mass * 1000, 1)])
    kinds = {v: k.replace("JointType", "") for k, v in vars(adsk.fusion.JointTypes).items() if k.endswith("JointType")}
    joints = []
    for j in root.allJoints:
        one, two = j.occurrenceOne, j.occurrenceTwo
        joints.append([j.name, kinds.get(j.jointMotion.jointType, "?"), one.name if one else "(root)",
                       two.name if two else "(root)", "ok" if j.healthState == 0 else "check"])
    group = adsk.core.ObjectCollection.create()
    for i in range(root.occurrences.count):
        group.add(root.occurrences.item(i))
    clashes = []
    if group.count > 1:
        found = design.analyzeInterference(design.createInterferenceInput(group))
        for i in range(found.count):
            r = found.item(i)
            clashes.append([r.entityOne.name, r.entityTwo.name, round(r.interferenceBody.volume * 1000, 2)])
    write(folder, "components.csv", ["component", "grounded", "volume_cm3", "mass_g"], comps)
    write(folder, "joints.csv", ["joint", "type", "component_one", "component_two", "health"], joints)
    write(folder, "interference.csv", ["component_one", "component_two", "overlap_mm3"], clashes)
    return len(comps), len(joints), len(clashes)


def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        folder = OUTPUT_FOLDER
        if not folder:
            dlg = ui.createFolderDialog()
            dlg.title = "Choose where to write the evidence files"
            if dlg.showDialog() != adsk.core.DialogResults.DialogOK:
                return
            folder = dlg.folder
        c, j, x = check_assembly(app, folder)
        ui.messageBox(f"{c} components, {j} joints, {x} overlapping pairs.\nFiles written to {folder}")
    except Exception:
        ui.messageBox("Check failed:\n" + traceback.format_exc())
