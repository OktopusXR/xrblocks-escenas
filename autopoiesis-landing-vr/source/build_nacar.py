"""Build the Cosmo Fungi Nácar study in Blender and export its runtime mesh."""
import math
import sys
from pathlib import Path

import bpy

destination = Path(sys.argv[sys.argv.index("--") + 1])
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

vertices, faces, palette = [], [], []
pearl = (.78, .70, .62, 1)
lavender = (.49, .37, .57, 1)
shadow = (.15, .11, .19, 1)
segments, strips = 28, 12

for layer in range(6):
    offset = len(vertices)
    stride = strips + 1
    side_count = (segments + 1) * stride
    for side in (-1, 1):
        for row in range(segments + 1):
            u = row / segments
            angle = -1.26 + u * (3.8 - layer * .13) + .21 * layer
            length = math.sin(math.pi * u) ** .62
            for column in range(stride):
                v = column / strips
                rib = math.sin(u * 64 + v * 11 + layer * 1.2)
                ridge = .8 + .2 * math.cos(u * 20 - v * 4)
                spread = .26 + (.62 - layer * .047) * v * (.35 + .65 * length)
                spread *= 1 + .075 * math.sin(angle * 5 + layer)
                height = (u - .47) * (1.5 - layer * .06) + .17 * v * v
                height += .08 * math.sin(angle * 1.7) + .023 * rib * v
                thickness = (.007 + .019 * length * (1 - v * .66)) * side
                x = math.cos(angle) * (spread + thickness) - layer * .047
                depth = math.sin(angle) * (spread + thickness) * .72 + layer * .065 + .08 * v
                vertices.append((x, -depth, height + layer * .037))
                blend = max(0, min(1, .37 + .44 * v + .10 * rib))
                rim = v ** 8 * .63
                palette.append(tuple(
                    ((a * (1 - blend) + b * blend) * (1 - rim) + c * rim) * ridge
                    for a, b, c in zip(shadow[:3], pearl[:3], lavender[:3])
                ) + (1,))
    for row in range(segments):
        for column in range(strips):
            a = offset + row * stride + column
            quad = (a, a + 1, a + stride + 1, a + stride)
            faces.append(quad[::-1])
            faces.append(tuple(index + side_count for index in quad))
    perimeter = (
        list(range(stride))
        + [row * stride + strips for row in range(1, segments + 1)]
        + [segments * stride + col for col in range(strips - 1, -1, -1)]
        + [row * stride for row in range(segments - 1, 0, -1)]
    )
    for a, b in zip(perimeter, perimeter[1:] + perimeter[:1]):
        faces.append((offset + a, offset + b, offset + b + side_count, offset + a + side_count))

mesh = bpy.data.meshes.new("Nácar · estratos y cantos")
mesh.from_pydata(vertices, [], faces)
mesh.update()
piece = bpy.data.objects.new("Nácar", mesh)
bpy.context.collection.objects.link(piece)
bpy.context.view_layer.objects.active = piece
piece.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode="OBJECT")
for polygon in mesh.polygons:
    polygon.use_smooth = True
pigment = mesh.color_attributes.new(name="Pigment", type="BYTE_COLOR", domain="POINT")
for slot, value in zip(pigment.data, palette):
    slot.color = value
material = bpy.data.materials.new("Nácar · perla, malva y lavanda")
material.use_nodes = True
nodes = material.node_tree.nodes
shader = nodes.get("Principled BSDF")
shader.inputs["Roughness"].default_value = .34
shader.inputs["Metallic"].default_value = .19
shader.inputs["Coat Weight"].default_value = .25
shader.inputs["Coat Roughness"].default_value = .34
color = nodes.new("ShaderNodeVertexColor")
color.layer_name = pigment.name
material.node_tree.links.new(color.outputs["Color"], shader.inputs["Base Color"])
mesh.materials.append(material)

bpy.ops.export_scene.gltf(filepath=str(destination), export_format="GLB", use_selection=True)
