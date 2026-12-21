// ===== v60 helpers: dynamic camera rig (spline keys + handheld), whip transitions =====
const CR=(p0,p1,p2,p3,u)=>{const u2=u*u,u3=u2*u;return 0.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u2+(-p0+3*p1-3*p2+p3)*u3);};
// keys: [[t,[px,py,pz],[lx,ly,lz],fov,roll]] ; smooth Catmull-Rom through keys with ease in time
function rig(cam,keys,t,shk=0,seedv=0){let i=0;while(i<keys.length-2&&t>keys[i+1][0])i++;const k0=keys[Math.max(0,i-1)],k1=keys[i],k2=keys[Math.min(keys.length-1,i+1)],k3=keys[Math.min(keys.length-1,i+2)];
 let u=clamp((t-k1[0])/Math.max(1e-3,k2[0]-k1[0]));u=u*u*(3-2*u)*0.65+u*0.35;
 const P=[0,1,2].map(j=>CR(k0[1][j],k1[1][j],k2[1][j],k3[1][j],u)),Lk=[0,1,2].map(j=>lerp(k1[2][j],k2[2][j],u));
 const fov=lerp(k1[3]||cam.fov,k2[3]||cam.fov,u),roll=lerp(k1[4]||0,k2[4]||0,u);
 const hx=(Math.sin(t*1.3+seedv)*0.6+Math.sin(t*2.9+seedv*2)*0.3+Math.sin(t*6.1+seedv*3)*0.1)*shk,hy=(Math.sin(t*1.7+seedv*5)*0.6+Math.sin(t*3.7+seedv)*0.3+Math.sin(t*7.3)*0.1)*shk;
 cam.position.set(P[0]+hx,P[1]+hy,P[2]);cam.fov=fov;cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.lookAt(Lk[0]+hx*0.5,Lk[1]+hy*0.5,Lk[2]);cam.updateProjectionMatrix();return {P,L:Lk};}
// whip-pan motion blur around section cuts: returns blur vector (uv units)
function whip(t,cuts,dir=[1,0],w=0.22,amt=0.09){let m=0;for(const c of cuts){const d=Math.abs(t-c);if(d<w)m=Math.max(m,Math.pow(1-d/w,2));}return [dir[0]*m*amt,dir[1]*m*amt];}
function impulse(t,t0,dec=6){const d=t-t0;return d<0?0:Math.exp(-d*dec)*Math.sin(d*38);}
const shadowOn=(o)=>o.traverse(x=>{if(x.isMesh){x.castShadow=true;x.receiveShadow=true;}});
