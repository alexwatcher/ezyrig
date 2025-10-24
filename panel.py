import bpy
from .add_armature import EZYRIG_OT_add_armature
from . import logger

class EZYRIG_PT_panel(bpy.types.Panel):
    bl_label = "EzyRig Panel"
    bl_idname = "EZYRIG_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "EzyRig"

    def draw(self, context):
        layout = self.layout
        layout.operator(EZYRIG_OT_add_armature.bl_idname, icon='ARMATURE_DATA')

def register():
    logger.logger.info("EzyRig: register Panel")
    bpy.utils.register_class(EZYRIG_PT_panel)

def unregister():
    logger.logger.info("EzyRig: unregister Panel")
    bpy.utils.unregister_class(EZYRIG_PT_panel)
