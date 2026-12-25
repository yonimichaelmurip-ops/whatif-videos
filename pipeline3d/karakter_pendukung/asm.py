import bpy,pickle,sys,numpy as np,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
name=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else sys.argv[1]
S=pickle.load(open(f'out/{name}.pkl','rb'));J=S['joints']  # bone->(head,tail)
bpy.ops.wm.read_factory_settings(use_empty=True)
b=lambda p:np.stack([p[:,0],-p[:,2],p[:,1]],1)
PAR=dict(Spine='Hips',Chest='Spine',Neck='Chest',Head='Neck')
for s in('Left','Right'):PAR.update({s+'Shoulder':'Chest',s+'UpperArm':s+'Shoulder',s+'LowerArm':s+'UpperArm',s+'Hand':s+'LowerArm',s+'UpperLeg':'Hips',s+'LowerLeg':s+'UpperLeg',s+'Foot':s+'LowerLeg'})
mats={}
def tex(p,nc=False):
    i=bpy.data.images.load('/tmp/k/tex/'+p,check_existing=True)
    if nc:i.colorspace_settings.name='Non-Color'
    return i
def mat(n):
    if n in mats:return mats[n]
    d=S['mats'][n];m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;B=N['Principled BSDF']
    c=[(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in d.get('c',(1,1,1))]
    B.inputs['Base Color'].default_value=(*c,1);B.inputs['Roughness'].default_value=d.get('r',.8);B.inputs['Metallic'].default_value=d.get('m',0)
    if 't' in d:
        t=N.new('ShaderNodeTexImage');t.image=tex(d['t']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1
        L.new(t.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*c,1);L.new(x.outputs[2],B.inputs['Base Color'])
    if 'n' in d:
        t=N.new('ShaderNodeTexImage');t.image=tex(d['n'],True);q=N.new('ShaderNodeNormalMap');q.inputs[0].default_value=d.get('ns',.6);L.new(t.outputs[0],q.inputs[1]);L.new(q.outputs[0],B.inputs['Normal'])
    if 'e' in d:B.inputs['Emission Color'].default_value=(*d['e'],1);B.inputs['Emission Strength'].default_value=d.get('es',1)
    if 'a' in d:B.inputs['Alpha'].default_value=d['a'];m.blend_method='BLEND'
    m.use_backface_culling=False;mats[n]=m;return m
A=bpy.data.armatures.new('Rig');ao=bpy.data.objects.new('Character',A);bpy.context.collection.objects.link(ao);bpy.context.view_layer.objects.active=ao
bpy.ops.object.mode_set(mode='EDIT')
for n,(h,t) in J.items():
    e=A.edit_bones.new(n);e.head=b(np.array([h]))[0];e.tail=b(np.array([t]))[0]
for n,p in PAR.items():
  if n in J and p in J:A.edit_bones[n].parent=A.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT')
def weights(v,bones,k):
    D=[]
    for n in bones:
        h,t=map(np.array,J[n]);d=t-h;q=np.clip(((v-h)@d)/(d@d),0,1);D.append(np.linalg.norm(v-h-q[:,None]*d,axis=1))
    D=np.array(D);W=np.exp(-(D-D.min(0))/k);W[W<.02]=0;return W/W.sum(0)
obs=[]
for p in S['parts']:
    v,t=p['v'],p['t'];q=v[t]-v.mean(0);t=t[:,::-1] if np.einsum('ij,ij->i',q[:,0],np.cross(q[:,1],q[:,2])).sum()<0 and not p.get('noflip') else t;me=bpy.data.meshes.new(p['n']);me.from_pydata(b(v).tolist(),[],t.tolist());me.update();o=bpy.data.objects.new(p['n'],me);bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o;me.materials.append(mat(p['m']))
    if p.get('sh') is not None:
        a=me.color_attributes.new('sh','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([np.repeat(p['sh'][:,None],3,1),np.ones((len(v),1))],1).astype(np.float32).ravel())
    if p.get('uv') is not None:
        u=me.uv_layers.new(name='UVMap');li=np.zeros(len(me.loops),int);me.loops.foreach_get('vertex_index',li);u.data.foreach_set('uv',p['uv'][li].astype(np.float32).ravel())
    if p.get('dec',1)<1:
        m=o.modifiers.new('d','DECIMATE');m.ratio=p['dec'];bpy.ops.object.modifier_apply(modifier='d')
    if p.get('sm'):
        m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=p['sm'];bpy.ops.object.modifier_apply(modifier='s')
    me=o.data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    nl=len(me.loops);li=np.zeros(nl,int);me.loops.foreach_get('vertex_index',li);co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);g=np.stack([co[:,0],co[:,2],-co[:,1]],1)
    if p.get('uv') is None:
        fn=np.zeros(len(me.polygons)*3,np.float32);me.polygons.foreach_get('normal',fn);fn=fn.reshape(-1,3);fn=np.repeat(np.stack([fn[:,0],fn[:,2],-fn[:,1]],1),3,0);q=g[li];u=me.uv_layers.new(name='UVMap')
        if p.get('proj')=='face':
            c=S['headc'];w=q-c;uv=np.stack([.5+w[:,0]/.24/S['hs'],(w[:,1]/S['hs']+.24)/.40],1)
            cen=np.repeat(w.reshape(-1,3,3).mean(1),3,0);bk=(cen[:,2]<-.012*S['hs']);uv[bk]=np.stack([.5+w[bk,2]*.2,.93+w[bk,1]*.1],1)
        else:
            s=p.get('us',8.);a=np.abs(fn);ax=np.argmax(a*[1,.7,1],1);uv=np.where((ax==0)[:,None],q[:,[2,1]],np.where((ax==1)[:,None],q[:,[0,2]],q[:,[0,1]]))*s
        u.data.foreach_set('uv',uv.astype(np.float32).ravel())
    for gi,(bn,w) in enumerate(zip(p['b'],weights(g,p['b'],p.get('wk',.018)*S['hs']))):
        vg=o.vertex_groups.new(name=bn)
        q=np.round(w,2)
        for val in np.unique(q[q>0]):vg.add(np.nonzero(q==val)[0].tolist(),float(val),'REPLACE')
    obs.append((o,p,g))
# AO: rays against everything
V=[];F=[];o_=0
for o,p,g in obs:
    if S['mats'][p['m']].get('a'):continue
    T=np.zeros(len(o.data.polygons)*3,int);o.data.polygons.foreach_get('vertices',T);V.append(g);F.append(T.reshape(-1,3)+o_);o_+=len(g)
import time;t0=time.time()
bpy.context.scene.render.engine='CYCLES';sc=bpy.context.scene;sc.cycles.device='CPU';sc.cycles.samples=24;w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=.22
sc.render.bake.target='VERTEX_COLORS'
for o,p,g in obs:
    a=o.data.color_attributes.new('Color','BYTE_COLOR','POINT') if 0 else o.data.color_attributes.new('Color','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=a
    if '--noao' not in sys.argv and not p.get('noao'):
        bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='AO')
        c=np.zeros(len(g)*4,np.float32);a.data.foreach_get('color',c);c=c.reshape(-1,4)[:,:1]
        E=np.zeros(len(o.data.edges)*2,int);o.data.edges.foreach_get('vertices',E);E=E.reshape(-1,2);dg=np.bincount(E.ravel(),minlength=len(g))[:,None]+1
        for _ in range(2):
            z=c.copy();np.add.at(z,E[:,0],c[E[:,1]]);np.add.at(z,E[:,1],c[E[:,0]]);c=z/dg
        print(p['n'],np.percentile(c,[5,50,95]).round(2));c=np.clip(c*1.15,0,1);tint=np.array(S['mats'][p['m']].get('ao',(.16,.14,.15)));c=tint+(1-tint)*c
    else:c=np.ones((len(g),3))
    if 'sh' in o.data.color_attributes:
        s=np.zeros(len(g)*4,np.float32);o.data.color_attributes['sh'].data.foreach_get('color',s);c=c*s.reshape(-1,4)[:,:3];o.data.color_attributes.remove(o.data.color_attributes['sh'])
    a=o.data.color_attributes['Color'];a.data.foreach_set('color',np.concatenate([c,np.ones((len(g),1))],1).astype(np.float32).ravel())
    o.parent=ao;m=o.modifiers.new('Armature','ARMATURE');m.object=ao
print('ao',time.time()-t0)
# poses: list name->{bone:(axis world vec, deg)}
import math;from mathutils import Matrix,Quaternion
ao.animation_data_create()
for an,po in S.get('poses',{}).items():
    ac=bpy.data.actions.new(an);ao.animation_data.action=ac
    bpy.context.view_layer.objects.active=ao
    for pb in ao.pose.bones:pb.rotation_mode='QUATERNION';pb.rotation_quaternion=(1,0,0,0)
    for bn,rots in po.items():
        pb=ao.pose.bones[bn];R=Quaternion()
        for ax,dg in rots:R=Quaternion((ax[0],-ax[2],ax[1]),math.radians(dg))@R
        M=pb.bone.matrix_local.to_quaternion();pb.rotation_quaternion=M.inverted()@R@M
    for pb in ao.pose.bones:
        for fr in(1,2):pb.keyframe_insert('rotation_quaternion',frame=fr)
    tr=ao.animation_data.nla_tracks.new();tr.name=an;tr.strips.new(an,1,ac)
ao.animation_data.action=None
for pb in ao.pose.bones:pb.rotation_quaternion=(1,0,0,0)
n=sum(len(o.data.polygons) for o,_,_ in obs);print(name,'tris',n)
bpy.ops.export_scene.gltf(filepath=f'web/{name}.glb',export_animations=True,export_animation_mode='NLA_TRACKS',export_vertex_color='ACTIVE',export_image_format='JPEG',export_jpeg_quality=90)
