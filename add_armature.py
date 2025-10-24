import bpy
from . import logger

class EZYRIG_OT_add_armature(bpy.types.Operator):
    bl_idname = "ezyrig.add_armature"
    bl_label = "Add EzyRig Armature"
    bl_description = "Create a basic EzyRig armature"

    def execute(self, context):
        bpy.ops.object.armature_add(enter_editmode=True)
        arm = context.active_object
        arm.name = "EzyRig_Armature"
        self.report({'INFO'}, "EzyRig Armature created")
        return {'FINISHED'}

def register():
    logger.logger.info("EzyRig: register Armature")
    bpy.utils.register_class(EZYRIG_OT_add_armature)

def unregister():
    logger.logger.info("EzyRig: unregister Armature")
    bpy.utils.unregister_class(EZYRIG_OT_add_armature)
