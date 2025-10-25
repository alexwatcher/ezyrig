import bpy

def switch_mode(obj, mode):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode=mode)

def new_bone(edit_bones, name, head, tail, roll = 0, parent = None, connect = False):
    bone = edit_bones.new(name)
    bone.head = head
    bone.tail = tail
    bone.roll = roll
    bone.parent = parent
    bone.use_connect = connect
    return (bone)
