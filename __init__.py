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
from . import add_armature
from . import panel

modules = [add_armature, panel]

def register():
    for mod in modules:
        mod.register()

def unregister():
    for mod in reversed(modules):
        mod.unregister()

if __name__ == "__main__":
    register()
