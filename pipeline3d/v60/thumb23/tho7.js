window.THO=function(o){const {camD,WORM,HARV,MAN,SF,V3,THREE}=o;HARV.visible=false;SF.m.material.opacity=0.35;
 if(!window._thr){const r=WORM.rad;const m=new THREE.MeshBasicMaterial({color:0x160505,side:THREE.DoubleSide,fog:false});
  const c=new THREE.Mesh(new THREE.CylinderGeometry(r*0.97,r*0.5,r*5,48,1,false),m);c.rotation.x=Math.PI/2;c.position.z=r*2.7;WORM.head.add(c);
  const g=new THREE.Mesh(new THREE.CircleGeometry(r*0.6,32),new THREE.MeshBasicMaterial({color:0x5a0c08,fog:false}));g.position.z=r*1.6;WORM.head.add(g);window._thr=1;}
 const sp=s=>{const b=V3(-130,-200,-210),m=V3(-60,120,-170),h=V3(8,66,-5);const a=b.clone().lerp(m,s),c=m.clone().lerp(h,s);return a.lerp(c,s);};
 WORM.set(sp,3,0);WORM.head.visible=true;WORM.mesh.material.map.anisotropy=16;WORM.mesh.material.map.repeat.set(1,9);WORM.mesh.material.bumpMap.repeat.set(1,9);WORM.mesh.material.bumpMap.anisotropy=16;
 WORM.head.traverse(m=>{if(m.isMesh&&m.geometry.type=="ConeGeometry"){m.material.color.set(0xcdbd9c);m.material.roughness=0.55;m.material.clearcoat=0.3;}});
 camD.position.set(34,4,78);camD.up.set(0,1,0);camD.fov=58;camD.updateProjectionMatrix();camD.lookAt(-2,50,-55);}
