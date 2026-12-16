/* Originale axonometrische Lagerszene. Bodenkoordinaten x, y, Höhe z.
   Ein Transport steht für den jeweiligen Mengenfluss, kein fixer Paletteninhalt. */
function Halle(canvas) {
  const g=canvas.getContext('2d'), W=760,H=414;
  canvas.width=W*1.7;canvas.height=Math.round(H*1.7);
  g.scale(canvas.width/W,canvas.height/H);
  const point=(x,y,z=0)=>[179+42*x-25*y,171+7.7*x+17*y-35*z];
  const light=(color,s)=>'#'+[1,3,5].map(i=>Math.min(255,Math.max(0,Math.round(parseInt(color.slice(i,i+2),16)*s))).toString(16).padStart(2,'0')).join('');
  function shape(coords,fill,stroke=null,lw=.6){
    g.beginPath();coords.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();
    if(fill){g.fillStyle=fill;g.fill()} if(stroke){g.strokeStyle=stroke;g.lineWidth=lw;g.stroke()}
  }
  function line(a,b,col,width=1){
    g.beginPath();g.moveTo(...a);g.lineTo(...b);g.strokeStyle=col;g.lineWidth=width;g.stroke()
  }
  const plane=(x,y,z,w,d,c)=>shape([point(x,y,z),point(x+w,y,z),point(x+w,y+d,z),point(x,y+d,z)],c);
  function box(x,y,z,w,d,h,color,lit=1){
    const a=point(x,y,z),b=point(x+w,y+d,z),c=point(x,y+d,z),e=point(x,y,z+h),
      f=point(x+w,y,z+h),k=point(x+w,y+d,z+h),m=point(x,y+d,z+h);
    shape([a,c,m,e],light(color,.72*lit),'#17324c29');
    const grad=g.createLinearGradient(m[0],m[1],c[0],c[1]);grad.addColorStop(0,light(color,1.02*lit));grad.addColorStop(1,light(color,.91*lit));
    shape([m,k,b,c],grad,'#334e6733');
    shape([e,f,k,m],light(color,1.16*lit),'#fbffff57');
  }
  function word(t,x,y,z,size,c,side=false,align='center'){
    g.save();g.translate(...point(x,y,z));g.transform(1,side?-.68:.183,0,1,0,0);
    g.font='bold '+size+'px Arial, sans-serif';g.textAlign=align;g.textBaseline='middle';g.fillStyle=c;g.fillText(t,0,0);g.restore()
  }
  function shadow(x,y,w,d,alpha=.23){
    const [a,b]=point(x+w/2,y+d/2);g.save();g.translate(a,b);g.transform(1,.183,-.5,.42,0,0);
    g.scale((w+.6)*31,(d+.45)*35);const s=g.createRadialGradient(0,0,0,0,0,1);
    s.addColorStop(0,'rgba(14,38,63,'+alpha+')');s.addColorStop(.58,'rgba(15,40,66,'+(alpha*.65)+')');s.addColorStop(1,'#15335200');g.fillStyle=s;g.fillRect(-1,-1,2,2);g.restore()
  }
  function load(x,y,z,w,d,h,tone=0){
    // Europalette mit Kufen, Kartons, Etikett und Umreifung.
    const tan=['#cb9c6e','#d8af79','#cfa47c','#bf9467'][tone%4];
    box(x,y,z,w,d,.06,'#a87a4c');
    for(let j=0;j<3;j++)box(x+j*(w-.22)/2,y,z+.05,.22,d,.1,'#bc9064');
    box(x,y,z+.14,w,d,.065,'#c9a26d');
    if(h<.01)return;
    box(x+.03,y+.02,z+.21,w-.06,d-.04,h,tan);
    line(point(x+w*.5,y+d,z+.21),point(x+w*.5,y+d,z+.21+h),'#795635',.7);
    for(const f of [.17,.81]){
      line(point(x+w*f,y+d,z+.21),point(x+w*f,y+d,z+.21+h),'#efe3c7',1.7);
      line(point(x+w*f,y+d,z+.21+h),point(x+w*f,y,z+.21+h),'#efe3c7',1.6);
    }
    if(h>.47){
      const p=x+w*.235,q=z+.24+h*.27;
      box(p,y+d,q,.38,.018,.26,'#fafafa');
      for(let i=0;i<7;i++)line(point(p+.05+.04*i,y+d+.025,q+.035),point(p+.05+.04*i,y+d+.025,q+.145),'#152f49',i%3?.55:1);
      line(point(p+.036,y+d+.025,q+.205),point(p+.32,y+d+.025,q+.205),'#235d95',1.6);
    }
  }
  function floor(){
    g.clearRect(0,0,W,H);
    const wash=g.createLinearGradient(0,0,0,H);wash.addColorStop(0,'#f4f9fd');wash.addColorStop(1,'#e7f0f7');g.fillStyle=wash;g.fillRect(0,0,W,H);
    shadow(-.65,0,14,6,.26);
    box(-.7,-.5,-.27,14.05,6.92,.27,'#9eb8cd');
    const sky=g.createLinearGradient(200,120,360,360);sky.addColorStop(0,'#adc1d2');sky.addColorStop(1,'#e1eaf0');
    plane(-.7,-.5,.01,14.05,6.92,sky);
    for(let i=0;i<14;i++)line(point(i,0),point(i,6.4),'#8098ae65',.8);
    for(let i=0;i<=6;i++)line(point(-.7,i),point(13.34,i),'#8098ae65',.8);
    // Rückwand mit Lichtband und Sektionaltor.
    box(-.68,-.5,0,13.99,.18,4.49,'#ecf2f7');
    for(let x=0;x<13;x++)box(x,-.31,0,.037,.04,4.49,'#c8d7e2');
    box(-.68,-.31,3.5,13.98,.055,.82,'#84b3ce');
    for(let x=0;x<13;x++){
      box(x,-.24,3.54,.94,.02,.74,'#d8f2ff');
      line(point(x+.22,-.21,3.6),point(x+.75,-.21,4.24),'#ffffffb0',3);
    }
    box(-.68,-.3,4.4,14.02,.14,.12,'#90aabd');
    box(8.7,-.26,0,3.88,.19,3.42,'#435d77');
    box(8.91,-.05,0,3.45,.035,3.16,'#bccedb');
    for(let n=1;n<=11;n++)line(point(8.94,.01,n*.265),point(12.31,.01,n*.265),'#5f798eb0',1);
    box(9.21,-.04,2.38,2.81,.18,.68,'#004f9c');
    word('TOR  04',10.615,.16,2.73,15,'white');
    for(let x of [8.72,12.41]){
      shadow(x,.06,.16,.3);box(x,.19,0,.16,.18,1.03,'#ffbd26');
      for(let i of [.19,.67])box(x-.01,.18,i,.18,.2,.16,'#233848')
    }
    for(let y of [1.88,3.76])plane(-.5,y,.015,13.6,.064,'#ffba2d');
    for(let x=0;x<13;x+=1.12)plane(x,2.91,.02,.53,.044,'#ffffff');
    for(let x of [3.34,7.97]){
      for(let j=0;j<2;j++){
        const a=x+j*.28;
        line(point(a,2.58),point(a+.23,2.85),'#ffffff',3.3);
        line(point(a+.23,2.85),point(a,3.18),'#ffffff',3.3)
      }
    }
    shadow(-.3,-.25,8.55,2.4,.65);
    plane(-.36,.04,.015,8.59,1.45,'#4e6376');
  }
  function rack(n,cap,accent,closed){
    const occupied=Math.min(12,Math.ceil(n/cap*12-1e-7));
    for(let i=0;i<=4;i++)box(-.34+2.12*i,.05,0,.105,.14,4.20,'#005197');
    for(let r=0;r<3;r++){
      const z=r*1.36;
      box(-.35,.09,z+.03,8.64,1.35,.12,'#52728d');
      for(let i=0;i<4;i++)if(r*4+i<occupied)load(-.106+2.12*i,.22,z+.16,1.79,1.15,.88,(3*r+i)%4);
      box(-.35,1.43,z+.05,8.64,.105,.135,'#ed8519');
      for(let i=0;i<4;i++)box(.15+i*2.12,1.54,z+.067,.36,.012,.094,'#ffffff');
    }
    for(let i=0;i<=4;i++){
      let x=-.34+2.12*i;
      box(x,1.425,0,.11,.13,4.2,'#0064ae');
      for(let j=1;j<23;j++)line(point(x+.03,1.57,j*.177),point(x+.07,1.57,j*.177),'#073a66',.9);
      box(x-.035,1.401,0,.18,.203,.45,'#ffb21e');
    }
    box(-.35,1.45,4.04,8.66,.11,.12,'#255984');
    box(2.23,1.53,3.85,3.21,.09,.56,accent);word(closed?'V1  GESPERRT':'AUFDRUCK  V1',3.835,1.65,4.14,13,'white');
  }
  function conveyor(t){
    shadow(-.68,3.99,3.8,1.58,.44);
    for(const x of [-.35,1.96])for(const y of [4.07,5.3])box(x,y,0,.135,.14,1,'#48657c');
    box(-.65,4.05,.71,3.48,1.53,.27,'#324e65');
    for(let i=0;i<15;i++){
      let x=-.61+i*.232;
      line(point(x,4.12,1.03),point(x,5.50,1.03),'#768da2',6.7);
      line(point(x-.04,4.12,1.06),point(x-.04,5.50,1.06),'#ebf5f9',2.1);
    }
    box(-.65,5.55,.62,3.48,.086,.38,'#6f879a');
    box(-.55,5.64,.32,3.26,.07,.65,'#006962');
    word('PRODUKTION',1.08,5.735,.65,15,'#fff');
  }
  function machine(fill){
    shadow(9.58,4.07,3.06,1.66,.44);
    const x=9.56;
    box(x,4.02,.05,3.17,1.83,.32,'#5c6875');
    box(x,4.02,.33,3.17,.13,1.1,'#d77537');
    box(x,4.11,.35,3.11,1.65,.18,'#6f4a34');
    if(fill>0){
      for(let i=0;i<22*fill;i++){
        const a=x+.155+(i*13%5)*.524,b=4.19+(i*5%3)*.45;
        box(a,b,.69+.84*fill+Math.sin(i*.93)*.15,.53,.4,.20,i%3?'#d8b385':'#eee4cb');
      }
    }
    for(const X of [x,x+3.02])box(X,4.07,.30,.15,1.73,1.14,'#df884c');
    box(x,5.70,.3,3.17,.15,1.15,'#cb5a28');
    box(x-.04,5.69,1.4,3.25,.19,.09,'#f19551');
    for(const a of [x+.18,x+2.89])box(a,5.85,.33,.09,.07,1.04,'#923811');
    word('AUSSCHUSS',11.15,5.89,.89,15,'#fff');
  }
  function cart(x,accent,flash){
    shadow(x-1.2,2,2.42,1.57,.62);
    for(const j of [-.82,.54])box(x+j,2.17,.018,.34,1.26,.34,'#162837');
    box(x-1.13,2.12,.17,2.26,1.43,.5,accent);
    box(x-1.16,2.1,.27,2.32,1.47,.15,'#182e43');
    box(x-1.1,2.14,.67,2.2,1.34,.11,'#355169');
    for(let i=0;i<8;i++)line(point(x-.93+.27*i,2.19,.79),point(x-.93+.27*i,3.41,.79),'#c4d0d7',4);
    box(x-.61,3.555,.24,1.22,.05,.39,'#103955');word('AGV  07',x,3.623,.448,9,'white');
    for(let i of [-1,.72])box(x+i,3.57,.31,.27,.04,.11,flash?'#ffe796':'#bbecf8');
  }
  const ease=x=>{x=Math.min(1,Math.max(x,0));return x*x*(3-2*x)};
  return function render(phase,t,stats,cap,accent){
    const [net,served,backlog,waste]=stats;
    const amount=phase===0?0:phase===1?served:waste;
    const pickup=ease((t-.10)/.24), travel=ease((t-.35)/.35), move=ease((t-.7)/.21);
    const x=phase===0?1.12+4*ease(t):5.12+((phase===1?1.06:11.1)-5.12)*travel;
    const stock=phase===0?Math.max(net,0):phase===1?Math.max(0,net-served*pickup):Math.max(0,waste*(1-pickup));
    floor();rack(stock,cap,accent,phase===2&&t>.9);cart(x,accent,Math.floor(t*13)%2);
    conveyor(t);
    if(phase!==2)machine(0);
    if(amount>.01&&pickup>0){
      const y=2.25+(phase===1?1.91:2.02)*move;
      const z=.8+(phase===1?.27:1.15)*ease((t-.54)/.15)-(phase===2?.89*ease((t-.9)/.1):0);
      if(phase===2)box(x-.86,2.29,.78,1.74,1.15,Math.max(.04,1.14*ease((t-.54)/.15)),'#7896ae');
      if(phase===2)machine(0);
      const drift=phase===1?ease((t-.89)/.11):0;
      const h=.77*pickup*(phase===2?1-ease((t-.9)/.10):1);
      if(h>.02)load(x-.86-drift,y,z,1.72,1.18,h,1);
      if(phase===2&&t>.92)machine(ease((t-.92)/.08)*Math.min(1,waste/cap));
    }else if(phase===2)machine(0);
  }
}
