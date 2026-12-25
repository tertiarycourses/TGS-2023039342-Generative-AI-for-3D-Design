"""Labs 07 and 08: build an exploded-view storyboard from explode-table.csv, one move per row.

It adds ONE new storyboard in the Animation workspace. The design itself does not move.
CSV columns: order, component, dx_mm, dy_mm, dz_mm, start_s, end_s, trail, group, service_note

IMPORTANT: Storyboard.topComponent, moveComponent and the video calls arrived in Fusion in November 2026
as PREVIEW functions. Autodesk may change them. If your Fusion does not have them, this script says so and
you explode by hand from the same table (Lab 07, Route B). Use it in class, not inside a product you ship.
"""
import csv, os, traceback
import adsk.core, adsk.fusion

CSV_FILE = ""                       # leave empty to pick the file in a dialog
STORYBOARD = "Service_Explode"
VIDEO_FOLDER = ""                   # type a folder to publish an MP4 as well; empty = no video


def moves(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        table = sorted(csv.DictReader(f), key=lambda r: int(r["order"]))
    for r in table:
        if float(r["end_s"]) <= float(r["start_s"]):
            raise RuntimeError(f"{r['component']}: end_s must be later than start_s")
    return table


def find(top, wanted):
    """The animation component whose name matches, whatever number Fusion added (Arm, Arm:1, Arm (1))."""
    hits = []
    for c in top.subComponents:
        base = c.displayName.split(":")[0].split(" (")[0].split(" v")[0].strip()
        if base == wanted:
            hits.append(c)
    if len(hits) != 1:
        raise RuntimeError(f"{wanted}: found {len(hits)} components with this name. Fix the browser name first.")
    return hits[0]


def explode(app, path, name=STORYBOARD):
    design = adsk.fusion.Design.cast(app.activeProduct)
    if not design:
        raise RuntimeError("Open the assembly in the Design workspace first.")
    manager = getattr(design, "animationManager", None)
    if not manager:
        raise RuntimeError("This Fusion has no animation API. Use Lab 07, Route B (explode by hand).")
    manager.activateAnimationWorkspace()
    board = manager.storyboards.add(True)
    board.name = name
    if not hasattr(board, "moveComponent"):
        raise RuntimeError("This Fusion can add a storyboard but not move parts by script. Use Lab 07, Route B.")
    done = []
    for r in moves(path):
        part = find(board.topComponent, r["component"])
        cm = [float(r[k]) / 10 for k in ("dx_mm", "dy_mm", "dz_mm")]          # the API works in centimetres
        action = board.moveComponent(part, adsk.core.Vector3D.create(*cm), float(r["start_s"]), float(r["end_s"]),
                                     r["trail"].strip().lower() == "yes")
        if not action:
            raise RuntimeError(f"Fusion refused the move for {r['component']}")
        done.append(f"{r['order']}. {r['component']}  {r['start_s']} to {r['end_s']} s")
    return manager, board, done


def publish(manager, folder, name=STORYBOARD):
    job = manager.createVideoInput()
    job.fileName, job.localFolder = name, folder                              # no .mp4 in fileName
    job.setVideoResolution(adsk.fusion.VideoSizeTypes.CustomVideoSizeType, 1920, 1080)
    return manager.publishVideo(job)


def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        path = CSV_FILE
        if not path:
            dlg = ui.createFileDialog()
            dlg.title, dlg.filter = "Choose explode-table.csv", "CSV files (*.csv)"
            if dlg.showOpen() != adsk.core.DialogResults.DialogOK:
                return
            path = dlg.filename
        manager, board, done = explode(app, path)
        note = ""
        if VIDEO_FOLDER:
            note = "\n\nVideo: " + ("published to " + VIDEO_FOLDER if publish(manager, VIDEO_FOLDER) else "Fusion did not publish it")
        ui.messageBox(f"Storyboard '{board.name}'\n" + "\n".join(done) + note)
    except Exception:
        ui.messageBox("Exploded view failed:\n" + traceback.format_exc())
