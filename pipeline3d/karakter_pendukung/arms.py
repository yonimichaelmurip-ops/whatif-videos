import bpy,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='web/gi.glb')
o=bpy.data.objects['Arm_L'];v=np.array([(p.co.x,p.co.z,-p.co.y) for p in o.data.vertices],np.float32);o.data.calc_loop_triangles();t=np.array([q.vertices[:] for q in o.data.loop_triangles],np.int32);np.savez('arm.npz',v=v,t=t)
o=bpy.data.objects['Ankle_L'];v=np.array([(p.co.x,p.co.z,-p.co.y) for p in o.data.vertices],np.float32);o.data.calc_loop_triangles();t=np.array([q.vertices[:] for q in o.data.loop_triangles],np.int32);np.savez('foot.npz',v=v,t=t)
