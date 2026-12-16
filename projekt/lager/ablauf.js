function warehouse(root,data){
  const qs=s=>root.querySelector(s), item=k=>qs('[data-wh="'+k+'"]');
  const lanes=[...root.querySelectorAll('.wh-place')], draw=lanes.map(l=>Halle(l.querySelector('canvas')));
  const fmt=x=>Math.round(x).toLocaleString('en-US').replaceAll(',','’');
  const labels={Bisher:'PPO bisher',Kosten:'PPO Kosten',Material:'PPO Material',Fix:'Feste Regel',Forecast:'Prognoseregel',Service:'Regel mit Reserve'};
  function about(k){
    if(k==='Bisher')return '468’000 Schritte';
    if(data.choices[k])return fmt(data.choices[k].steps)+' Schritte';
    return 'Vergleichsregel';
  }
  let frame;
  const halt=()=>cancelAnimationFrame(frame);
  function show(step,animate=true,id=0,l='Bisher',r='Material'){
    halt();
    const ex=data.cases[id], plans=[l,r], pair=plans.map(k=>ex.methods[k]);
    const [a,b]=pair, diff=Math.round(a[3]-b[3]), lower=Math.round(a[0]-b[0]);
    const cap=Math.max(10000,Math.ceil(Math.max(a[0],b[0])/10000)*10000);
    const full=pair.every(m=>Math.abs(m[1]-ex.demand)<.001);
    item('id').textContent='Testjahr '+ex.year+'  /  Woche '+ex.week+'  ·  Bedarf '+fmt(ex.demand)+' Stück';
    item('phase').textContent=['1   /   Lagerbestand','2   /   Verbrauch','3   /   Druckwechsel'][step];
    item('title').textContent=['Was liegt vor dem Druckwechsel im Lager?','Wie viel geht an die Produktion?','Was bleibt vom alten Aufdruck übrig?'][step];
    const desc=[
      lower===0?'Beide Lager starten mit dem gleichen Nettobestand.':
        labels[r]+' startet mit '+fmt(Math.abs(lower))+' Stück '+(lower>0?'weniger':'mehr')+' Nettobestand. Frühere Bestellungen wirken nach.',
      full?'Beide decken den Bedarf vollständig. Die übrigen Schachteln tragen noch den alten Aufdruck.':
        'Nicht jeder Bedarf ist gedeckt. Ein offener Rückstand bleibt auch nach dem Druckwechsel bestehen.',
      diff===0?'Gleicher Ausschuss bei diesem Druckwechsel. Für das Jahresergebnis zählen alle Wochen.':
        labels[r]+' verursacht in diesem Beispiel '+fmt(Math.abs(diff))+' Stück '+(diff>0?'weniger':'mehr')+' Ausschuss als '+labels[l]+'.'
    ];
    item('take').textContent=desc[step];
    const nodes=lanes.map((lane,i)=>{
      lane.querySelector('b').textContent=labels[plans[i]];
      lane.querySelector('.wh-cap span').textContent=about(plans[i]);
      const ledger=lane.querySelector('.wh-ledger');
      ledger.innerHTML=['Im Lager','An Produktion','Ausschuss'].map((k,j)=>'<div class="'+(step===j?(j===2?'loss':'current'):'')+'"><span>'+k+'</span><b></b></div>').join('');
      return [...ledger.children];
    });
    const motion=animate&&!matchMedia('(prefers-reduced-motion: reduce)').matches;
    let first,last=-80;
    function paint(now){
      if(first===undefined) first=now;
      const dt=now-first,t=motion?Math.min(1,dt/[2020,3220,3300][step]):1;
      if(t<1)frame=requestAnimationFrame(paint);
      if(t<1 && dt-last<32)return;
      last=dt;
      pair.forEach((m,i)=>{
        draw[i](step,t,m,cap,i?'#007d78':'#076bc8');
        const left=step===0?m[0]:step===1?(m[0]-m[1]):(-m[2]);
        const ready=step===0||t>.91;
        const balance=ready?left:step===1?m[0]:m[0]-m[1];
        const vals=[Math.abs(balance),step>1||step===1&&ready?m[1]:null,step===2&&ready?m[3]:null];
        const part=Math.min(1,Math.max(0,(phaseUnits()/cap)));
        function phaseUnits(){return step===2?m[3]*(ready?1:Math.min(1,t/.91)):step===1?m[1]*(ready?1:Math.min(1,t/.91)):m[0]}
        nodes[i][step].style.setProperty('--pct',100*part+'%');
        nodes[i][0].firstElementChild.textContent=balance<-.001?'Rückstand':'Im Lager';
        vals.forEach((val,j)=>nodes[i][j].lastElementChild.textContent=val===null?'–':fmt(val));
      });
    }
    paint(performance.now());
  }
  return {show,halt,labels,fmt};
}
