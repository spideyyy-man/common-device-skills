import bpy
module = "blender_mcp"
bpy.ops.preferences.addon_enable(module=module)
enabled = module in {entry.module for entry in bpy.context.preferences.addons}
if not enabled:
    raise RuntimeError("Blender MCP addon did not enable")
bpy.ops.wm.save_userpref()
print("BLENDER_VERSION", bpy.app.version_string)
print("BLENDER_MCP_ADDON_ENABLED", enabled)
print("BLENDER_MCP_ADDON_MODULE", module)
print("USER_PREFS_SAVED", True)
