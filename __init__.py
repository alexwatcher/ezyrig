bl_info = {
    "name": "EzyRig",
    "author": "AlexWatcher",
    "version": (0, 0, 1),
    "blender": (5, 0, 0),
    "location": "Add > Armature",
    "description": "EzyRig: create armature",
    "category": "Add Mesh",
}

import bpy
from . import logger
from .armature_op import ARMATURE_OT_build_metarig
from .menus import register_menus, unregister_menus

op_classes = [ARMATURE_OT_build_metarig]
ui_classes = []

def register():
    for opc in op_classes:
        bpy.utils.register_class(opc)
    for uic in ui_classes:
        bpy.utils.register_class(uic)
    register_menus()

def unregister():
    unregister_menus()
    for uic in reversed(ui_classes):
        bpy.utils.unregister_class(uic)
    for opc in reversed(op_classes):
        bpy.utils.unregister_class(opc)
