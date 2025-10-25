import bpy
from .armature_op import ARMATURE_OT_build_metarig

def make_menu_func(bl_idname, icon, text):
    def metarig_menu(self, context):
        self.layout.operator(bl_idname, icon=icon, text=text)
    return metarig_menu

menu_func = make_menu_func(ARMATURE_OT_build_metarig.bl_idname, "OUTLINER_OB_ARMATURE", "EzyArmature")

def register_menus():
    bpy.types.VIEW3D_MT_armature_add.append(menu_func)


def unregister_menus():
    bpy.types.VIEW3D_MT_armature_add.remove(menu_func)
