"""Read-only Blender audit. Print one JSON line for downstream comparison."""
import json
from collections import Counter
import bpy

data = bpy.data
if not data.filepath:
    raise RuntimeError("Open a saved .blend before running this audit")
bpy.context.view_layer.update()
roles = Counter()
modules = Counter()
flags = {}
clips = {}
for obj in data.objects:
    role = str(obj.get("asset_role", "UNASSIGNED"))
    module = str(obj.get("module_id", "UNASSIGNED"))
    roles[role] += 1
    modules[module] += 1
    issues = []
    if role != "PREVIEW":
        parent = obj.parent
        if parent and parent.get("asset_role") == "PREVIEW":
            issues.append("preview_parent")
        if parent and module != "UNASSIGNED" and parent.get("module_id") not in (module, "SHIP", None):
            issues.append("cross_module_parent")
        if obj.type == "MESH":
            if not obj.data.uv_layers:
                issues.append("no_uv")
            if not obj.material_slots:
                issues.append("no_material")
        if max(abs(value - 1) for value in obj.scale) > 1e-5:
            issues.append("scale:" + str(obj.get("scale_note", "review")))
    anim = obj.animation_data
    if anim:
        if any(not curve.driver.is_valid for curve in anim.drivers):
            issues.append("check_driver")
        strips = [[strip.action.name, strip.frame_start, strip.frame_end]
                  for track in anim.nla_tracks for strip in track.strips if strip.action]
        if strips:
            clips[obj.name] = strips
    for issue in issues:
        flags.setdefault(issue, []).append(obj.name)
report = {
    "source": data.filepath, "objects": len(data.objects), "roles": roles,
    "modules": modules, "actions": sorted(a.name for a in data.actions), "nla": clips,
    "scenes": {sc.name: [sc.frame_start, sc.frame_end, sc.render.fps / sc.render.fps_base]
               for sc in data.scenes},
    "review": {k: {"count": len(v), "examples": sorted(v)[:8]} for k, v in flags.items()}
}
print("GMP_AUDIT " + json.dumps(report, sort_keys=True))
