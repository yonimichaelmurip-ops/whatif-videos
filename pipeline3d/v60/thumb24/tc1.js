window.CAM=[420,330,600];window.LOOK=[0,300,0];window.FOV=40;
window.THO=function(o){const {camV,GIRL,HIK,TCOL,TRING,SPARK,chV,V3}=o;GIRL.visible=false;HIK.forEach(x=>x.visible=false);TCOL.visible=TRING.visible=SPARK.m.visible=false;
 const c=window.CAM,l=window.LOOK;camV.position.set(...c);camV.up.set(0,1,0);camV.fov=window.FOV||40;camV.updateProjectionMatrix();camV.lookAt(...l);chV.bok.uniforms.focus.value=camV.position.distanceTo(V3(...l));}
