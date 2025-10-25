import bpy
from . import armature_builder
from . import utils

class ARMATURE_OT_build_metarig(bpy.types.Operator):
    bl_idname = "ezyrig.build_metarig"
    bl_label = "Build EzyRig Meta Rig"
    bl_description = "Build EzyRig Meta Rig"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = bpy.data.armatures.new("meta")
        obj = bpy.data.objects.new("EzyRig", arm)

        bpy.context.collection.objects.link(obj)
        bpy.context.view_layer.objects.active = obj 
        
        obj.select_set(True)
        obj.location = bpy.context.scene.cursor.location

        utils.switch_mode(obj, 'EDIT')
        _, chest = armature_builder.build_meta_spine(arm.edit_bones)
        armature_builder.build_meta_head(arm.edit_bones, chest)
        utils.switch_mode(obj, 'OBJECT')
        
        self.report({'INFO'}, "EzyRig metarig created")
        return {'FINISHED'}
