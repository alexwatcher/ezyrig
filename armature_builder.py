from . import utils
from mathutils import Vector

def build_meta_spine(edit_bones, parent=None):
    pelvis_len = 0.1
    lspine_len = 0.3
    uspine_len = 0.2
    chest_len = 0.2

    loc = Vector((0.0, 0.0, 0.0))
    if parent :
        loc = parent.tail

    pelvis = utils.new_bone(edit_bones, 'meta-pelvis', loc, loc + Vector((0.0, 0.0, pelvis_len)), 0, parent, True)
    lspine = utils.new_bone(edit_bones, 'meta-lower_spine', pelvis.tail, pelvis.tail + Vector((0.0, 0.0, lspine_len)), 0, pelvis, True)
    uspine = utils.new_bone(edit_bones, 'meta-upper_spine', lspine.tail, lspine.tail + Vector((0.0, 0.0, uspine_len)), 0, lspine, True)
    chest = utils.new_bone(edit_bones, 'meta-chest', uspine.tail, uspine.tail + Vector((0.0, 0.0, chest_len)), 0, uspine ,True)
    return pelvis, chest

def build_meta_head(edit_bones, parent):
    neck_len = 0.1
    head_len = 0.3

    loc = Vector((0.0, 0.0, 0.0))
    if parent :
        loc = parent.tail
    
    neck = utils.new_bone(edit_bones, 'meta-neck', loc, loc + Vector((0.0, 0.0, neck_len)), 0, parent, True)
    head = utils.new_bone(edit_bones, 'meta-head', neck.tail, neck.tail + Vector((0.0, 0.0, head_len)), 0, neck, True)
    return neck, head