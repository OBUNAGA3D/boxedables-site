import * as THREE from 'three';
import { shapes, blendShape, formProfile } from 'whorl-hand/baker';
import { solveForm, exportGame } from 'whorl-hand/game';
import { addWhorl } from 'whorl-three';
window.go = async (o) => {
  const shape = { ...shapes.standard, ...(o.shape||{}) }, profile = formProfile(shape), settings = { shape, side:'left', pose:'open', color:o.color, print:'W-0032' };
  const t=performance.now(); const solved = solveForm({ profile, side:'left' }); console.log('solved',performance.now()-t);
  const renderer = new THREE.WebGLRenderer(); const { bytes, metrics } = await exportGame(solved, settings, { level:'close', renderer, addWhorl }); console.log(JSON.stringify(metrics));
  let s=''; const u=new Uint8Array(bytes); for(let i=0;i<u.length;i+=32768) s+=String.fromCharCode.apply(null,u.subarray(i,i+32768)); return btoa(s);
};
window.ready=1; console.log(Object.keys(shapes).join());
