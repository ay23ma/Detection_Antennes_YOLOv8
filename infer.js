const models={}
async function init(k){
 ort.env.wasm.numThreads=1
 const parts=await Promise.all(Array.from({length:k==='n'?2:6},async(_,j)=>{
  const r=await fetch(k+j+'.bin')
  if(!r.ok)throw Error('Modèle indisponible')
  return r.arrayBuffer()
 }))
 return ort.InferenceSession.create(await new Blob(parts).arrayBuffer(),{executionProviders:['wasm']})
}
function iou(a,b){
 let intersection=Math.max(0,Math.min(a[2],b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[3],b[3])-Math.max(a[1],b[1]))
 return intersection/((a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-intersection)
}
async function infer(img,k){
 const model=await (models[k]??=init(k).catch(e=>{delete models[k];throw e}))
 const w=img.naturalWidth,h=img.naturalHeight,r=640/Math.max(w,h)
 const rw=Math.max(1,Math.round(w*r)),rh=Math.max(1,Math.round(h*r)),W=32*Math.ceil(rw/32),H=32*Math.ceil(rh/32)
 const left=Math.floor((W-rw)/2),top=Math.floor((H-rh)/2),n=W*H
 const cv=document.createElement('canvas');cv.width=W;cv.height=H
 const ctx=cv.getContext('2d');ctx.fillStyle='#727272';ctx.fillRect(0,0,W,H);ctx.drawImage(img,left,top,rw,rh)
 const src=ctx.getImageData(0,0,W,H).data,x=new Float32Array(n*3)
 for(let j=0;j<n;j++)for(let c=0;c<3;c++)x[c*n+j]=src[4*j+c]/255
 const outputs=await model.run({[model.inputNames[0]]:new ort.Tensor('float32',x,[1,3,H,W])})
 const y=outputs[model.outputNames[0]],b=y.data,count=y.dims[2],all=[],keep=[]
 for(let j=0;j<count;j++){
  let cls=0
  for(let c=1;c<3;c++) if(b[(4+c)*count+j]>b[(4+cls)*count+j])cls=c
  const score=b[(4+cls)*count+j]
  if(score<=.01)continue
  const cx=b[j]-left,cy=b[j+count]-top,dx=b[j+count*2]/2,dy=b[j+count*3]/2
  all.push([(cx-dx)/r,(cy-dy)/r,(cx+dx)/r,(cy+dy)/r,score,cls])
 }
 for(let a of all.sort((a,b)=>b[4]-a[4])){
  if(!keep.some(p=>p[5]===a[5]&&iou(a,p)>.7))keep.push(a)
  if(keep.length>=300)break
 }
 return keep.map(a=>a.map((v,i)=>i<4?Math.min(i%2?h:w,Math.max(0,v)):v))
}
