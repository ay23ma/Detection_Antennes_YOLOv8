const $=id=>document.getElementById(id),cv=$('photo'),ctx=cv.getContext('2d')
const names=['Panneaux sectoriels','Paraboles FH','Antennes OMNI'],short=['Panneau','FH','OMNI'],icons=['panel-top','satellite-dish','antenna'],colors=['#005aff','#fa7400','#9033ed']
const examples=fetch('samples.json').then(r=>r.json())
let k='n',source,ann=true,seq=0,boxes=[],counts=[],ready=false
const gallery=$('gallery'),order=[9,1,3,4,10,5,6,2,7,8]
for(const i of order){
 let b=document.createElement('button'); b.innerHTML='<img alt="Exemple '+i+'" src="test'+i+'.jpg"><span>Test '+i+'</span>'
 b.onclick=()=>load(i);gallery.append(b)
}
for(let [id,dir] of [['prev',-1],['next',1]])$(id).onclick=()=>gallery.scrollBy({left:dir*(gallery.clientWidth*.84),behavior:'smooth'})
function tab(stats){
 $('analysis').hidden=stats;$('perf').hidden=!stats
 $('home').classList.toggle('active',!stats);$('stats').classList.toggle('active',stats)
}
$('home').onclick=()=>tab(false);$('stats').onclick=()=>tab(true)
$('import').onclick=()=>$('file').click()
$('file').onchange=e=>{let f=e.target.files[0];if(f)load(f);e.target.value=''}
document.ondragover=e=>{e.preventDefault();document.body.classList.add('drag')}
document.ondragleave=()=>document.body.classList.remove('drag')
document.ondrop=e=>{e.preventDefault();document.ondragleave();if(e.dataTransfer.files.length){tab(false);load(e.dataTransfer.files[0])}}
function load(item){
 const sample=typeof item==='number'
 if(!sample&&item.type&&!/^image\/(jpeg|png|webp)$/.test(item.type))return alert('Sélectionnez un fichier JPG, PNG ou WebP.')
 const img=new Image(),url=sample?'test'+item+'.jpg':URL.createObjectURL(item)
 img.src=url
 source={img,name:sample?url:item.name,index:sample?item:0,cache:{},decoded:img.decode().finally(()=>{if(!sample)URL.revokeObjectURL(url)})}
 Array.from(gallery.children).forEach((b,i)=>b.classList.toggle('current',order[i]===item))
 ann=true;run()
}
async function run(){
 const s=source,key=k,id=++seq
 $('nano').classList.toggle('chosen',k==='n');$('small').classList.toggle('chosen',k==='s')
 $('filename').textContent=s.name;$('wait').hidden=false;$('wait').textContent=s.index?'Ouverture…':'Analyse locale avec YOLOv8'+key+'…'
 ready=false;boxes=[];ctx.clearRect(0,0,cv.width,cv.height);render()
 try{
  await s.decoded
  if(seq!==id)return
  const img=s.img,ratio=Math.min(1,4096/Math.max(img.naturalWidth,img.naturalHeight))
  cv.width=Math.round(img.naturalWidth*ratio);cv.height=Math.round(img.naturalHeight*ratio)
  $('dimensions').textContent=img.naturalWidth+' × '+img.naturalHeight+' px'
  ctx.drawImage(img,0,0,cv.width,cv.height)
  const results=s.index?(await examples)[s.index+key]:await (s.cache[key]??=infer(img,key))
  if(seq!==id)return
  boxes=results;ready=true;$('wait').hidden=true;render()
 }catch(e){console.error(e);delete s.cache[key];if(id===seq){$('wait').textContent='Analyse impossible. Vérifiez votre connexion et réessayez avec un fichier JPG, PNG ou WebP.'}}
}
function render(){
 const threshold=+$('threshold').value
 $('value').textContent=threshold+' %'
 $('ann').classList.toggle('sel',ann);$('orig').classList.toggle('sel',!ann)
 const list=boxes.filter(a=>a[4]>threshold/100)
 counts=names.map((_,i)=>list.filter(b=>b[5]===i).length)
 $('rows').innerHTML=names.map((n,i)=>'<div class="row"><i style="color:'+colors[i]+';background:'+colors[i]+'16" data-lucide="'+icons[i]+'"></i>'+n+'<b>'+(ready?counts[i]:'–')+'</b></div>').join('')
 $('total').textContent=ready?list.length:'–';$('csv').disabled=$('save').disabled=!ready
 lucide.createIcons()
 if(!ready)return
 const w=cv.width,h=cv.height,r=w/source.img.naturalWidth,scale=Math.max(w,h)/780
 ctx.drawImage(source.img,0,0,w,h)
 if(!ann)return
 ctx.font='bold '+13*scale+'px Arial';ctx.textBaseline='middle'
 for(const a of list.slice().reverse()){
  let [x,y,right,bottom]=a.map(v=>v*r),color=colors[a[5]]
  ctx.strokeStyle=color;ctx.lineWidth=2.6*scale;ctx.strokeRect(x,y,right-x,bottom-y)
  ctx.fillStyle=color+'13';ctx.fillRect(x,y,right-x,bottom-y)
  let label=short[a[5]]+' '+Math.round(a[4]*100)+'%',tw=ctx.measureText(label).width+12*scale,th=21*scale
  let tx=Math.max(0,Math.min(x-1.3*scale,w-tw)),ty=y>th?y-th:y
  ctx.fillStyle=color;ctx.fillRect(tx,ty,tw,th);ctx.fillStyle=a[5]===1?'#151520':'white';ctx.fillText(label,tx+6*scale,ty+th*.53)
 }
}
$('threshold').oninput=render
$('orig').onclick=()=>{ann=false;render()};$('ann').onclick=()=>{ann=true;render()}
$('nano').onclick=()=>{k='n';run()};$('small').onclick=()=>{k='s';run()}
$('wide').onclick=()=>{let big=$('viewer').classList.toggle('big');$('wide').title=big?'Réduire':'Agrandir';$('wide').setAttribute('aria-label',$('wide').title)}
document.onkeydown=e=>{if(e.key==='Escape'&&$('viewer').classList.contains('big'))$('wide').click()}
function download(blob,name){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}
$('save').onclick=()=>{const name='YOLOv8'+k+'-'+source.name.split('.')[0]+(ann?'-annotee':'-originale');cv.toBlob(b=>download(b,name+'.png'))}
$('csv').onclick=()=>{
 const file=source.name.replace(/^[=+@-]/," '$&").replaceAll('"','""')
 const text='Image;Modele;Panneaux;Paraboles FH;OMNI;Total;Confiance (%)\r\n"'+file+'";YOLOv8'+k+';'+counts.join(';')+';'+counts.reduce((a,b)=>a+b,0)+';'+$('threshold').value
 download(new Blob(['\ufeff'+text],{type:'text/csv'}),'comptage-YOLOv8'+k+'.csv')
}
function table(id,head,rows){$(id).innerHTML='<table><thead><tr>'+head.map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table>'}
table(...["metrics", ["Indicateur", "YOLOv8n", "YOLOv8s"], [["Pr\u00e9cision", "77,30 %", "77,43 %"], ["Rappel", "70,43 %", "70,25 %"], ["mAP50", "73,05 %", "74,09 %"], ["mAP50-95", "46,59 %", "49,10 %"], ["Temps CPU (ms/image)", "99,86", "265,53"], ["Poids (Mio)", "6,19", "21,46"]]])
table(...["classes", ["Mod\u00e8le", "Classe", "Pr\u00e9cision", "Rappel", "AP50", "AP50-95"], [["YOLOv8n", "Panneau", "82,59 %", "84,08 %", "87,08 %", "59,58 %"], ["YOLOv8n", "Parabole FH", "87,87 %", "74,07 %", "81,40 %", "58,98 %"], ["YOLOv8n", "OMNI", "61,45 %", "53,15 %", "50,67 %", "21,21 %"], ["YOLOv8s", "Panneau", "85,37 %", "83,88 %", "87,39 %", "60,07 %"], ["YOLOv8s", "Parabole FH", "89,32 %", "79,20 %", "85,82 %", "63,90 %"], ["YOLOv8s", "OMNI", "57,60 %", "47,67 %", "49,05 %", "23,33 %"]]])
load(9)
