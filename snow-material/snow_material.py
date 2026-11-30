# Snow Material - MartyV3D
# Tested in Blender 5.3
# Select your object. Paste this in the Python Console. Press Enter.
import bpy
ng = bpy.data.node_groups.new("Snow", 'ShaderNodeTree'); I = ng.interface; N = ng.nodes; L = ng.links
I.new_socket(name="Shader", in_out='OUTPUT', socket_type='NodeSocketShader')
s = I.new_socket(name="Snow Color", in_out='INPUT', socket_type='NodeSocketColor'); s.default_value = (0.9, 0.93, 1.0, 1)
s = I.new_socket(name="Roughness", in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = 0.5; s.min_value = 0; s.max_value = 1
s = I.new_socket(name="Bump Scale", in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = 8; s.min_value = 0; s.max_value = 100
s = I.new_socket(name="Bump Strength", in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = 0.8; s.min_value = 0; s.max_value = 1
s = I.new_socket(name="Sparkle Scale", in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = 250; s.min_value = 0; s.max_value = 1000
s = I.new_socket(name="Sparkle Strength", in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = 0.8; s.min_value = 0; s.max_value = 1
gi = N.new("NodeGroupInput"); gi.location = (-1300, 0)
go = N.new("NodeGroupOutput"); go.location = (500, 100)
add = N.new("ShaderNodeAddShader"); add.location = (300, 100)
p = N.new("ShaderNodeBsdfPrincipled"); p.location = (0, 300); p.inputs["Subsurface Weight"].default_value = 1.0; p.inputs["Subsurface Radius"].default_value = (0.6, 0.8, 1.0); p.inputs["Subsurface Scale"].default_value = 0.1
noise = N.new("ShaderNodeTexNoise"); noise.location = (-500, -100); noise.inputs["Detail"].default_value = 10; noise.inputs["Roughness"].default_value = 0.6
bump = N.new("ShaderNodeBump"); bump.location = (-250, -100); bump.inputs["Distance"].default_value = 0.1
vor = N.new("ShaderNodeTexVoronoi"); vor.location = (-1000, -450)
sub = N.new("ShaderNodeVectorMath"); sub.location = (-750, -450); sub.operation = 'SUBTRACT'; sub.inputs[1].default_value = (0.5, 0.5, 0.5)
geo = N.new("ShaderNodeNewGeometry"); geo.location = (-750, -650)
vadd = N.new("ShaderNodeVectorMath"); vadd.location = (-500, -450); vadd.operation = 'ADD'
glo = N.new("ShaderNodeBsdfGlossy"); glo.location = (0, -450); glo.inputs["Roughness"].default_value = 0.05
L.new(gi.outputs["Snow Color"], p.inputs["Base Color"]); L.new(gi.outputs["Roughness"], p.inputs["Roughness"]); L.new(gi.outputs["Bump Scale"], noise.inputs["Scale"]); L.new(gi.outputs["Bump Strength"], bump.inputs["Strength"]); L.new(gi.outputs["Sparkle Scale"], vor.inputs["Scale"]); L.new(gi.outputs["Sparkle Strength"], glo.inputs["Color"])
L.new(noise.outputs["Fac"], bump.inputs["Height"]); L.new(bump.outputs["Normal"], p.inputs["Normal"])
L.new(vor.outputs["Color"], sub.inputs[0]); L.new(sub.outputs["Vector"], vadd.inputs[0]); L.new(geo.outputs["Normal"], vadd.inputs[1]); L.new(vadd.outputs["Vector"], glo.inputs["Normal"])
L.new(p.outputs["BSDF"], add.inputs[0]); L.new(glo.outputs["BSDF"], add.inputs[1]); L.new(add.outputs["Shader"], go.inputs["Shader"])
m = bpy.data.materials.new("Snow Material"); m.use_nodes = True; MN = m.node_tree.nodes; MN.clear()
mo = MN.new("ShaderNodeOutputMaterial"); mo.location = (300, 0)
g = MN.new("ShaderNodeGroup"); g.node_tree = ng; g.location = (0, 0); g.width = 220
m.node_tree.links.new(g.outputs["Shader"], mo.inputs["Surface"])
bpy.context.active_object.active_material = m
