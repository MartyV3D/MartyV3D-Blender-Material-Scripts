# Potato Chip Material - MartyV3D
# Tested in Blender 5.3
# Select your chip. Paste this in the Python Console. Press Enter.
import bpy
ng = bpy.data.node_groups.new("Potato Chip", 'ShaderNodeTree'); I = ng.interface; N = ng.nodes; L = ng.links
I.new_socket(name="Shader", in_out='OUTPUT', socket_type='NodeSocketShader')
pc = I.new_panel("Colors")
s = I.new_socket(name="Chip Color", in_out='INPUT', socket_type='NodeSocketColor', parent=pc); s.default_value = (0.95, 0.36, 0.015, 1)
s = I.new_socket(name="Light Color", in_out='INPUT', socket_type='NodeSocketColor', parent=pc); s.default_value = (1.0, 0.62, 0.08, 1)
s = I.new_socket(name="Toasted Color", in_out='INPUT', socket_type='NodeSocketColor', parent=pc); s.default_value = (0.5, 0.08, 0.003, 1)
pt = I.new_panel("Toasted")
s = I.new_socket(name="Toasted Edge", in_out='INPUT', socket_type='NodeSocketFloat', parent=pt); s.default_value = 0.7; s.min_value = 0; s.max_value = 1
s = I.new_socket(name="Toasted Spots", in_out='INPUT', socket_type='NodeSocketFloat', parent=pt); s.default_value = 0; s.min_value = 0; s.max_value = 1
px = I.new_panel("Texture")
s = I.new_socket(name="Bump Scale", in_out='INPUT', socket_type='NodeSocketFloat', parent=px); s.default_value = 25; s.min_value = 0; s.max_value = 100
s = I.new_socket(name="Bump Strength", in_out='INPUT', socket_type='NodeSocketFloat', parent=px); s.default_value = 0.6; s.min_value = 0; s.max_value = 1
s = I.new_socket(name="Bubbles", in_out='INPUT', socket_type='NodeSocketFloat', parent=px); s.default_value = 0; s.min_value = 0; s.max_value = 1
ps = I.new_panel("Seasoning")
s = I.new_socket(name="Seasoning Amount", in_out='INPUT', socket_type='NodeSocketFloat', parent=ps); s.default_value = 0; s.min_value = 0; s.max_value = 1
s = I.new_socket(name="Seasoning Scale", in_out='INPUT', socket_type='NodeSocketFloat', parent=ps); s.default_value = 45; s.min_value = 0; s.max_value = 150
s = I.new_socket(name="Seasoning Color", in_out='INPUT', socket_type='NodeSocketColor', parent=ps); s.default_value = (0.45, 0.03, 0.005, 1)
po = I.new_panel("Shine")
s = I.new_socket(name="Roughness", in_out='INPUT', socket_type='NodeSocketFloat', parent=po); s.default_value = 0.45; s.min_value = 0; s.max_value = 1
s = I.new_socket(name="Oil", in_out='INPUT', socket_type='NodeSocketFloat', parent=po); s.default_value = 0; s.min_value = 0; s.max_value = 1
gi = N.new("NodeGroupInput"); gi.location = (-1500, 0)
go = N.new("NodeGroupOutput"); go.location = (600, 100)
tc = N.new("ShaderNodeTexCoord"); tc.location = (-1500, -400)
sub = N.new("ShaderNodeVectorMath"); sub.location = (-1300, -400); sub.operation = 'SUBTRACT'; sub.inputs[1].default_value = (0.5, 0.5, 0.5)
flat = N.new("ShaderNodeVectorMath"); flat.location = (-1100, -400); flat.operation = 'MULTIPLY'; flat.inputs[1].default_value = (2.2, 0.0, 2.0)
rad = N.new("ShaderNodeVectorMath"); rad.location = (-1100, 350); rad.operation = 'MULTIPLY'; rad.inputs[1].default_value = (2.0, 0.0, 2.0)
ln = N.new("ShaderNodeVectorMath"); ln.location = (-900, 350); ln.operation = 'LENGTH'
big = N.new("ShaderNodeTexNoise"); big.location = (-900, 100); big.inputs["Scale"].default_value = 3; big.inputs["Detail"].default_value = 6
wob = N.new("ShaderNodeMath"); wob.location = (-700, 350); wob.operation = 'MULTIPLY_ADD'; wob.inputs[1].default_value = 0.6; wob.inputs[2].default_value = -0.3
edg = N.new("ShaderNodeMath"); edg.location = (-520, 350); edg.operation = 'ADD'
mr = N.new("ShaderNodeMapRange"); mr.location = (-340, 350); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs["From Min"].default_value = 0.55; mr.inputs["From Max"].default_value = 1.05
amt = N.new("ShaderNodeMath"); amt.location = (-160, 350); amt.operation = 'MULTIPLY'
crisp = N.new("ShaderNodeTexNoise"); crisp.location = (-700, -250); crisp.inputs["Detail"].default_value = 10; crisp.inputs["Roughness"].default_value = 0.65; crisp.inputs["Distortion"].default_value = 0.3
cr = N.new("ShaderNodeMapRange"); cr.location = (-500, 50); cr.inputs["From Min"].default_value = 0.35; cr.inputs["From Max"].default_value = 0.7
m1 = N.new("ShaderNodeMix"); m1.location = (-160, 150); m1.data_type = 'RGBA'
m2 = N.new("ShaderNodeMix"); m2.location = (50, 250); m2.data_type = 'RGBA'
bump = N.new("ShaderNodeBump"); bump.location = (-160, -250); bump.inputs["Distance"].default_value = 0.08
p = N.new("ShaderNodeBsdfPrincipled"); p.location = (280, 200); p.inputs["Specular IOR Level"].default_value = 0.3
L.new(tc.outputs["Generated"], sub.inputs[0]); L.new(sub.outputs["Vector"], flat.inputs[0]); L.new(sub.outputs["Vector"], rad.inputs[0]); L.new(rad.outputs["Vector"], ln.inputs[0])
L.new(flat.outputs["Vector"], big.inputs["Vector"]); L.new(flat.outputs["Vector"], crisp.inputs["Vector"]); L.new(gi.outputs["Bump Scale"], crisp.inputs["Scale"])
L.new(big.outputs["Fac"], wob.inputs[0]); L.new(ln.outputs["Value"], edg.inputs[0]); L.new(wob.outputs["Value"], edg.inputs[1]); L.new(edg.outputs["Value"], mr.inputs["Value"]); L.new(mr.outputs["Result"], amt.inputs[0]); L.new(gi.outputs["Toasted Edge"], amt.inputs[1])
L.new(crisp.outputs["Fac"], cr.inputs["Value"]); L.new(cr.outputs["Result"], m1.inputs[0]); L.new(gi.outputs["Chip Color"], m1.inputs[6]); L.new(gi.outputs["Light Color"], m1.inputs[7])
L.new(amt.outputs["Value"], m2.inputs[0]); L.new(m1.outputs[2], m2.inputs[6]); L.new(gi.outputs["Toasted Color"], m2.inputs[7]); L.new(m2.outputs[2], p.inputs["Base Color"])
L.new(crisp.outputs["Fac"], bump.inputs["Height"]); L.new(gi.outputs["Bump Strength"], bump.inputs["Strength"]); L.new(bump.outputs["Normal"], p.inputs["Normal"]); L.new(gi.outputs["Roughness"], p.inputs["Roughness"])
sn = N.new("ShaderNodeTexNoise"); sn.location = (-900, 650); sn.inputs["Scale"].default_value = 4.5; sn.inputs["Detail"].default_value = 4; sn.inputs["Distortion"].default_value = 0.5
sr = N.new("ShaderNodeMapRange"); sr.location = (-520, 650); sr.interpolation_type = 'SMOOTHSTEP'; sr.inputs["From Min"].default_value = 0.52; sr.inputs["From Max"].default_value = 0.72
sa = N.new("ShaderNodeMath"); sa.location = (-340, 650); sa.operation = 'MULTIPLY'
tm = N.new("ShaderNodeMath"); tm.location = (-100, 500); tm.operation = 'MAXIMUM'
bv = N.new("ShaderNodeTexVoronoi"); bv.location = (-900, -600); bv.feature = 'SMOOTH_F1'; bv.inputs["Scale"].default_value = 3; bv.inputs["Smoothness"].default_value = 0.3
bh = N.new("ShaderNodeMapRange"); bh.location = (-600, -600); bh.interpolation_type = 'SMOOTHSTEP'; bh.inputs["From Min"].default_value = 0.0; bh.inputs["From Max"].default_value = 0.5; bh.inputs["To Min"].default_value = 1; bh.inputs["To Max"].default_value = 0
bb = N.new("ShaderNodeBump"); bb.location = (-400, -450); bb.inputs["Distance"].default_value = 0.16
gv = N.new("ShaderNodeTexVoronoi"); gv.location = (-900, -950)
gd = N.new("ShaderNodeMath"); gd.location = (-600, -900); gd.operation = 'LESS_THAN'; gd.inputs[1].default_value = 0.42
gs = N.new("ShaderNodeSeparateColor"); gs.location = (-700, -1100)
gr = N.new("ShaderNodeMath"); gr.location = (-500, -1100); gr.operation = 'LESS_THAN'
gm = N.new("ShaderNodeMath"); gm.location = (-300, -950); gm.operation = 'MULTIPLY'
m3 = N.new("ShaderNodeMix"); m3.location = (50, 0); m3.data_type = 'RGBA'
p.inputs["Coat Roughness"].default_value = 0.25
L.new(flat.outputs["Vector"], sn.inputs["Vector"]); L.new(sn.outputs["Fac"], sr.inputs["Value"]); L.new(sr.outputs["Result"], sa.inputs[0]); L.new(gi.outputs["Toasted Spots"], sa.inputs[1]); L.new(amt.outputs["Value"], tm.inputs[0]); L.new(sa.outputs["Value"], tm.inputs[1]); L.new(tm.outputs["Value"], m2.inputs[0])
L.new(flat.outputs["Vector"], bv.inputs["Vector"]); L.new(bv.outputs["Distance"], bh.inputs["Value"]); L.new(bh.outputs["Result"], bb.inputs["Height"]); L.new(gi.outputs["Bubbles"], bb.inputs["Strength"]); L.new(bb.outputs["Normal"], bump.inputs["Normal"])
L.new(flat.outputs["Vector"], gv.inputs["Vector"]); L.new(gi.outputs["Seasoning Scale"], gv.inputs["Scale"]); L.new(gv.outputs["Distance"], gd.inputs[0]); L.new(gv.outputs["Color"], gs.inputs["Color"]); L.new(gs.outputs["Red"], gr.inputs[0]); L.new(gi.outputs["Seasoning Amount"], gr.inputs[1]); L.new(gd.outputs["Value"], gm.inputs[0]); L.new(gr.outputs["Value"], gm.inputs[1])
L.new(gm.outputs["Value"], m3.inputs[0]); L.new(m2.outputs[2], m3.inputs[6]); L.new(gi.outputs["Seasoning Color"], m3.inputs[7]); L.new(m3.outputs[2], p.inputs["Base Color"]); L.new(gi.outputs["Oil"], p.inputs["Coat Weight"]); L.new(bb.outputs["Normal"], p.inputs["Coat Normal"])
L.new(p.outputs["BSDF"], go.inputs["Shader"])
m = bpy.data.materials.new("Potato Chip Material"); _ = m.node_tree or setattr(m, "use_nodes", True); MN = m.node_tree.nodes; MN.clear()
mo = MN.new("ShaderNodeOutputMaterial"); mo.location = (300, 0)
g = MN.new("ShaderNodeGroup"); g.node_tree = ng; g.location = (0, 0); g.width = 220
m.node_tree.links.new(g.outputs["Shader"], mo.inputs["Surface"])
bpy.context.active_object.active_material = m
