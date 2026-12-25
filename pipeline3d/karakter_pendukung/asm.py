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
    GF=.42;p['dec']=min(1,max(p.get('dec',1)*GF,1500/len(t)))
    def flips():
        q_=o.data;return sum(1 for w in q_.polygons if w.area>0 and sum(q_.vertices[i].normal.dot(w.normal) for i in w.vertices)<.3)
    if p.get('uv') is None and p['dec']<1:
        import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00045);bm.to_mesh(o.data);bm.free()
    if p['dec']<1:
        m=o.modifiers.new('d','DECIMATE');m.ratio=p['dec'];bpy.ops.object.modifier_apply(modifier='d')
    if p['n']=='Head':
        a_=flips()
        import bmesh;bm=bmesh.new();bm.from_mesh(o.data)
        for _ in range(4):
            bm.normal_update();B_=[w for w in bm.faces if sum(v_.normal.dot(w.normal) for v_ in w.verts)<.9]
            if not B_:break
            bmesh.ops.smooth_vert(bm,verts=list({v_ for w in B_ for v_ in w.verts}),factor=.6,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        bm.to_mesh(o.data);bm.free();o.data.update();print('FLIP',name,a_,flips())
    if p.get('sm'):
        m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=p['sm'];bpy.ops.object.modifier_apply(modifier='s')
    me=o.data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    nl=len(me.loops);li=np.zeros(nl,int);me.loops.foreach_get('vertex_index',li);co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);g=np.stack([co[:,0],co[:,2],-co[:,1]],1)
    if p.get('uv') is None:
        fn=np.zeros(len(me.polygons)*3,np.float32);me.polygons.foreach_get('normal',fn);fn=fn.reshape(-1,3);fn=np.repeat(np.stack([fn[:,0],fn[:,2],-fn[:,1]],1),3,0);q=g[li];u=me.uv_layers.new(name='UVMap')
        if p.get('proj')=='face':
            c=S['headc'];w=q-c;uv=np.stack([.5+w[:,0]/.24/S['hs'],(w[:,1]/S['hs']+.24)/.40],1)
            cen=np.repeat(w.reshape(-1,3,3).mean(1),3,0);bk=(cen[:,2]<-.012*S['hs']);uv[bk]=np.stack([.5+w[bk,2]*.2,.93+w[bk,1]*.1],1)
        elif p.get('proj')=='cyl':
            s=p.get('us',8.);cz=p.get('cz',0);A_=np.arctan2(q[:,0],q[:,2]-cz);A3=A_.reshape(-1,3);A3=np.where((A3.max(1)-A3.min(1)>np.pi)[:,None]&(A3<0),A3+2*np.pi,A3)
            uv=np.stack([A3.ravel()*round(s*.16*2*np.pi)/(2*np.pi),q[:,1]*s],1)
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
bpy.context.scene.render.engine='CYCLES';sc=bpy.context.scene;sc.cycles.device='CPU';sc.cycles.samples=16;sc.render.threads_mode='FIXED';sc.render.threads=2;w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=.22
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
# clips retargeted from Gi Putih + procedural walk
import math;from mathutils import Matrix,Quaternion
bpy.ops.import_scene.gltf(filepath='/tmp/k/web/gi.glb');gi=[o for o in bpy.data.objects if o.type=='ARMATURE' and o is not ao][0]
src={a.name.split('.')[0]:a for a in bpy.data.actions};order=['Hips','Spine','Chest','Neck','Head']+[a+b for a in('Left','Right') for b in('Shoulder','UpperArm','LowerArm','Hand','UpperLeg','LowerLeg','Foot')]
rest={n:ao.data.bones[n].matrix_local.to_quaternion() for n in order};gr={n:gi.data.bones[n].matrix_local.to_quaternion() for n in order}
hk=J['Hips'][0][1]/.996;fr={}
for nm in('Idle','Wave'):
    for t in gi.animation_data.nla_tracks:t.mute=True
    ac=src[nm];gi.animation_data.action=ac
    if ac.slots:gi.animation_data.action_slot=ac.slots[0]
    L=[]
    for k in range(int(ac.frame_range[0]),int(ac.frame_range[1])+1,3):
        sc.frame_set(k);bpy.context.view_layer.update()
        L.append((k,{n:(gi.pose.bones[n].matrix.to_quaternion()@gr[n].inverted()) for n in order},(gi.pose.bones['Hips'].matrix.translation-gi.data.bones['Hips'].matrix_local.translation)*hk))
    fr[nm]=L
X=lambda d:Quaternion((1,0,0),math.radians(d));Z=lambda d:Quaternion((0,0,1),math.radians(d));st=S.get('stride',1.);L=[]
for k in range(0,25,2):
    q=2*math.pi*k/24;loc={}
    for s,ph in(('Left',0),('Right',math.pi)):
        a=math.sin(q+ph);loc[s+'UpperLeg']=X(-22*st*a-3);sw=max(0,math.cos(q+ph));loc[s+'LowerLeg']=X((8+48*sw**1.5)*(.35+.65*st));loc[s+'Foot']=X(-10*st*sw+8*st*max(0,-a)-3)
        loc[s+'UpperArm']=X(24*st*a);loc[s+'LowerArm']=X(-16-12*max(0,-a))
    loc['Hips']=Z(4*st*math.sin(q));loc['Chest']=Z(-7*st*math.sin(q));loc['Spine']=X(2.5);loc['Head']=Z(3*st*math.sin(q))
    W={}
    for n in order:p_=PAR.get(n);W[n]=(W[p_] if p_ else Quaternion())@loc.get(n,Quaternion())
    lo=9
    H0=ao.data.bones['Hips'].head_local
    for sd in('Left','Right'):
        B_=ao.data.bones;h=B_[sd+'UpperLeg'].head_local;kn=B_[sd+'LowerLeg'].head_local;an=B_[sd+'Foot'].head_local
        P_=H0+W['Hips']@(h-H0)+W[sd+'UpperLeg']@(kn-h)+W[sd+'LowerLeg']@(an-kn)
        for dy in(.055,-.10,-.19):lo=min(lo,(P_+W[sd+'Foot']@(Vector((an.x,an.y+dy*hk,0))-an)).z)
    L.append((k,W,Vector((0,0,-lo))))
fr['Walk']=L
for o in list(bpy.data.objects):
    if o is not ao and o not in [q[0] for q in obs]:bpy.data.objects.remove(o)
for a in list(bpy.data.actions):bpy.data.actions.remove(a)
sc.render.fps=24;ao.animation_data_create()
for nm,L in fr.items():
    ac=bpy.data.actions.new(nm);ao.animation_data.action=ac
    for k,W,hl in L:
        for n in order:
            pb=ao.pose.bones[n];pb.rotation_mode='QUATERNION';p_=PAR.get(n);D=(W[p_].inverted() if p_ else Quaternion())@W[n]
            pb.rotation_quaternion=rest[n].inverted()@D@rest[n];pb.keyframe_insert('rotation_quaternion',frame=k)
        h=ao.pose.bones['Hips'];h.location=rest['Hips'].inverted()@hl;h.keyframe_insert('location',frame=k)
    tr=ao.animation_data.nla_tracks.new();tr.name=nm;tr.strips.new(nm,0,ac);ao.animation_data.action=None
for pb in ao.pose.bones:pb.rotation_quaternion=(1,0,0,0);pb.location=(0,0,0)
ex=dict(export_animations=True,export_animation_mode='NLA_TRACKS',export_vertex_color='ACTIVE',export_image_format='JPEG',export_jpeg_quality=88)
tri=lambda:sum(len(o.data.polygons) for o,_,_ in obs)
print(name,'tris',tri());bpy.ops.export_scene.gltf(filepath=f'web/{name}.glb',**ex)
if '--nolite' not in sys.argv:
    for im in bpy.data.images:
        if im.size[0]>512:im.scale(512,int(512*im.size[1]/im.size[0]))
    r=26000/tri()
    for o,p,_ in obs:
        n_=len(o.data.polygons);bpy.context.view_layer.objects.active=o;m=o.modifiers.new('l','DECIMATE');m.ratio=min(1,max(r*(1.6 if p['n'] in('Head','Eye') else .95),60/n_));o.modifiers.move(len(o.modifiers)-1,0);bpy.ops.object.modifier_apply(modifier='l')
    bpy.ops.object.select_all(action='DESELECT')
    for o,_,_ in obs:o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0][0];bpy.ops.object.join();o=obs[0][0];print(name,'lite',len(o.data.polygons));bpy.ops.export_scene.gltf(filepath=f'web/{name}_lite.glb',**ex)
