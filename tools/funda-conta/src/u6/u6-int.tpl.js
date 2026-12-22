/* Elementos interactivos de la Unidad 6 (Fundamentos de Contabilidad): PCGA y repaso del examen final.
   Generado por tools/funda-conta/src/u6/gen.py: no editar a mano. */
(function(){
  const U=SB.ui, num=U.num;
  const NB='\u00a0';
  const sp=s=>String(s).replace(/(\d) (?=\d{3}\b)/g,'$1'+NB).replace(/S\/ /g,'S/'+NB);
  const S=v=>'S/'+NB+num(v,2);
  const LET='abcde';
  const BANK=/*BANK*/[];
  const CASES=/*CASES*/[];
  const PRIN=/*PRIN*/{};
  const PAIRS=/*PAIRS*/{};
  /* alternativas numéricas distintas: la correcta y las trampas; si dos coinciden, se agrega otra cercana */
  function numOps(ok,traps,fmt){
    fmt=fmt||S; const seen=new Set([fmt(ok)]); const out=[ok];
    traps.forEach(t=>{ if(isFinite(t)&&!seen.has(fmt(t))&&t>0){seen.add(fmt(t));out.push(t)} });
    let k=1; while(out.length<4){ const t=Math.round(ok*(1+0.13*k)); if(!seen.has(fmt(t))){seen.add(fmt(t));out.push(t)} k++ }
    const ops=U.shuffle(out.slice(0,4));
    return {options:ops.map(fmt),answer:ops.indexOf(ok)};
  }

  /* ======================= PCGA ======================= */
  SB.widget('pc-quiz',body=>{
    let last=-1;
    U.quiz(body,()=>{
      let i; do{ i=Math.floor(Math.random()*CASES.length) }while(i===last&&CASES.length>1); last=i;
      const c=CASES[i];
      const no=c.n||[]; /* principios que el propio caso admite como también aplicables: no se ofrecen */
      const pair=(PAIRS[c.a]||[]).filter(k=>!no.includes(k));
      const others=U.shuffle(Object.keys(PRIN).filter(k=>k!==c.a&&!pair.includes(k)&&!no.includes(k)));
      const keys=U.shuffle([c.a,pair[0]||others[2],pair[1]||others[3],others[0]]);
      return {q:sp(c.c),options:keys.map(k=>PRIN[k]),answer:keys.indexOf(c.a),explain:'Es <b>'+PRIN[c.a]+'</b>. '+sp(c.x)};
    },{next:'Otro caso →'});
  });

  SB.widget('pc-utilidad',body=>{
    const G=[
      ()=>{const x=U.rnd(4,30)*500; return {q:'Al 31 de diciembre no se registraron '+S(x)+' de sueldos de diciembre que se pagan en enero.',ok:'sob',x,e:'Falta un <b>gasto</b> devengado: la utilidad quedó más alta. Ajuste: Gasto por sueldos (Gas) a Sueldos por pagar (Pas). Principio: devengado.'}},
      ()=>{const x=U.rnd(2,20)*500; return {q:'No se registraron '+S(x)+' de intereses ganados en diciembre, que se cobrarán en enero.',ok:'sub',x,e:'Falta un <b>ingreso</b> devengado: la utilidad quedó más baja. Ajuste: Intereses por cobrar (Act) a Ingresos financieros (Ing). Principio: devengado.'}},
      ()=>{const m=U.pick([12,24]), u=U.pick([3,4,6]), p=m*U.rnd(2,9)*50, x=p*(m-u)/m; return {q:'El 1 de '+({3:'octubre',4:'setiembre',6:'julio'})[u]+' se pagó un seguro de '+m+' meses por '+S(p)+' y se registró todo como gasto. Al 31 de diciembre no se ajustó.',ok:'sub',x,wrong:p,e:'Solo '+u+' meses son gasto del año; los otros '+(m-u)+' ('+S(x)+') son seguro pagado por adelantado (Act). Se registró gasto de más: utilidad <b>subestimada</b> en '+S(x)+'. Principio: devengado.'}},
      ()=>{const x=U.rnd(5,40)*1000; return {q:'Se cobraron por adelantado '+S(x)+' por un servicio que se prestará el próximo año y se registraron como ventas.',ok:'sob',x,e:'El ingreso no se ha realizado: debía ir a Anticipo de clientes (Pas). La utilidad quedó <b>sobreestimada</b>. Principio: realización.'}},
      ()=>{const x=U.rnd(10,80)*1000; return {q:'Un terreno que costó '+S(x*3)+' se «actualizó» a valor de mercado con un abono a ingresos por '+S(x)+'.',ok:'sob',x,e:'Por costo histórico no se registra esa ganancia: la utilidad quedó <b>sobreestimada</b> en '+S(x)+'.'}},
      ()=>{const x=U.rnd(2,15)*500; return {q:'Se registró como gasto de la empresa un viaje personal del gerente por '+S(x)+'.',ok:'sub',x,e:'No es gasto de la empresa (ente): debía ser cuenta por cobrar al gerente. Gasto de más: utilidad <b>subestimada</b> en '+S(x)+'.'}},
      ()=>{const x=U.rnd(3,30)*1000; return {q:'No se registró la depreciación del año de las máquinas: '+S(x)+'.',ok:'sob',x,e:'Falta un gasto del periodo: la utilidad quedó <b>sobreestimada</b> y el activo también. Ajuste: Gasto por depreciación (Gas) a Depreciación acumulada (Act-).'}},
      ()=>{const x=U.rnd(5,40)*1000; return {q:'Los abogados dicen que es muy probable ganar un juicio de '+S(x)+', pero el contador registró la pérdida completa.',ok:'sub',x,e:'Se aplicó mal la prudencia: la pérdida no es probable. Se registró un gasto de más: utilidad <b>subestimada</b> en '+S(x)+'. Solo debía revelarse en notas.'}},
      ()=>{const x=U.rnd(10,60)*1000; return {q:'Una venta al crédito de '+S(x)+', con la mercadería ya entregada en diciembre, se registrará «cuando se cobre» en marzo.',ok:'sub',x,e:'El ingreso ya está realizado y devengado: falta un ingreso, la utilidad quedó <b>subestimada</b> en '+S(x)+'.'}},
    ];
    U.quiz(body,()=>{
      const g=U.pick(G)(), w=g.wrong||Math.round(g.x/2);
      const raw=[['sob',g.x],['sub',g.x],[g.ok,w],['no',0]];
      const lab=([k,v])=>k==='no'?'No cambia la utilidad':(k==='sob'?'Sobreestimada en ':'Subestimada en ')+S(v);
      const ops=U.shuffle(raw.filter((r,i,a)=>a.findIndex(z=>lab(z)===lab(r))===i));
      const ans=ops.findIndex(r=>r[0]===g.ok&&r[1]===g.x);
      return {q:g.q+' ¿Cómo quedó la utilidad del año?',options:ops.map(lab),answer:ans,explain:g.e};
    },{next:'Otro caso →'});
  });

  /* ======================= FINAL ======================= */
  SB.widget('fin-sim',body=>{
    const PLAN=[['cos',6],['pc',4],['rat',3],['cie',3]];
    const wrap=U.h('div','sim'); body.appendChild(wrap);
    function build(){
      wrap.textContent='';
      const used=new Set(); let qs=[];
      PLAN.forEach(([b,n])=>{ U.shuffle(BANK.filter(q=>q.b===b)).slice(0,n).forEach(q=>{used.add(q.id);qs.push(q)}) });
      U.shuffle(BANK.filter(q=>!used.has(q.id))).slice(0,16-qs.length).forEach(q=>qs.push(q));
      const ord={cos:0,pc:1,rat:2,cie:3}; qs.sort((a,b)=>ord[a.b]-ord[b.b]);
      const sel=qs.map(()=>-1); let graded=false;
      const items=qs.map((q,k)=>{
        const box=U.h('div','sim-q');
        box.appendChild(U.h('p','sim-n','Pregunta '+(k+1)+' <span class="sim-src">'+q.s+'</span>'));
        box.appendChild(U.h('div','iw-q',q.q));
        const ops=U.h('div','iw-ops sim-ops'); box.appendChild(ops);
        const btns=q.o.map((t,i)=>{const b=U.h('button','iw-op','<b>'+LET[i]+')</b> '+t); b.type='button'; b.setAttribute('aria-pressed','false');
          b.addEventListener('click',()=>{ if(graded) return; sel[k]=sel[k]===i?-1:i; btns.forEach((x,j)=>{x.classList.toggle('sel',j===sel[k]);x.setAttribute('aria-pressed',String(j===sel[k]))}); count() });
          ops.appendChild(b); return b});
        const fb=U.h('div','iw-fb'); fb.hidden=true; box.appendChild(fb);
        wrap.appendChild(box); return {q,btns,fb};
      });
      const bar=U.h('div','iw-qbar sim-bar'); const sc=U.h('p','iw-score');
      const go=U.h('button','iw-next','Calificar'); go.type='button';
      const nw=U.h('button','iw-next sim-new','Nuevo simulacro'); nw.type='button';
      const btnBox=U.h('div','sim-btns'); btnBox.append(go,nw); bar.append(sc,btnBox); wrap.appendChild(bar);
      const res=U.h('div','sim-res'); res.hidden=true; wrap.appendChild(res);
      function count(){ const r=sel.filter(x=>x>=0).length; sc.textContent='Respondidas: '+r+' de '+qs.length }
      count();
      go.addEventListener('click',()=>{
        if(graded) return; graded=true; let ok=0,bad=0,blank=0;
        items.forEach(({q,btns,fb},k)=>{
          const s=sel[k]; btns.forEach((b,j)=>{b.disabled=true;if(j===q.a)b.classList.add('ok');else if(j===s)b.classList.add('no')});
          if(s<0){blank++;fb.className='iw-fb no';fb.innerHTML='<b>En blanco (0).</b> La correcta es la '+LET[q.a]+'). '+q.e}
          else if(s===q.a){ok++;fb.className='iw-fb ok';fb.innerHTML='<b>¡Bien! (+1.25)</b> '+q.e}
          else{bad++;fb.className='iw-fb no';fb.innerHTML='<b>No es esa (−0.25).</b> La correcta es la '+LET[q.a]+'). '+q.e}
          fb.hidden=false;
        });
        const pts=1.25*ok-0.25*bad;
        res.innerHTML='<p><b>Puntaje: '+num(pts,2)+' de 20</b></p><p>Correctas: '+ok+' (+'+num(1.25*ok,2)+') · Incorrectas: '+bad+' (−'+num(0.25*bad,2)+') · En blanco: '+blank+'</p><p>'+(pts>=11?'Aprobado. ':'Todavía no llega a 11. ')+'Revisa las explicaciones de las que fallaste y vuelve a la teoría de ese bloque.</p>';
        res.hidden=false; sc.textContent='Calificado'; go.disabled=true; res.scrollIntoView({block:'nearest'});
      });
      nw.addEventListener('click',()=>{ build(); wrap.scrollIntoView({block:'start'}) });
    }
    build();
  });

  SB.widget('fin-calc',body=>{
    const G=[
      ()=>{ let P,CV,CF; do{ P=U.rnd(8,40)*5; CV=Math.round(P*U.rnd(30,65)/100); CF=U.rnd(20,120)*1000 }while(P-CV<5);
        const ok=Math.ceil(CF/(P-CV)), o=numOps(ok,[Math.ceil(CF/P),Math.ceil(CF/CV),Math.ceil(CF/(P-CV)*1.3)],v=>num(v,0)+' unidades');
        return {q:'Precio '+S(P)+', costo variable unitario '+S(CV)+', costos fijos '+S(CF)+'. ¿Cuál es el punto de equilibrio en unidades?',...o,
          explain:'MCu = '+num(P)+' − '+num(CV)+' = '+num(P-CV)+'. PE = '+num(CF)+' ÷ '+num(P-CV)+' = '+num(CF/(P-CV),2)+' → '+num(ok,0)+' unidades (se redondea hacia arriba). Dividir entre el precio o entre el costo variable es el error típico.'} },
      ()=>{ const P=U.rnd(6,20)*5, CV=Math.round(P*0.4), CF=U.rnd(30,90)*1000, t=U.pick([0.3,0.295]), UN=U.rnd(10,50)*700;
        const mc=P-CV, ok=Math.ceil((CF+UN/(1-t))/mc), o=numOps(ok,[Math.ceil((CF+UN)/mc),Math.ceil(CF/mc),Math.ceil((CF+UN*(1+t))/mc)],v=>num(v,0)+' unidades');
        return {q:'Precio '+S(P)+', costo variable '+S(CV)+', costos fijos '+S(CF)+'. Se quiere una utilidad <b>neta</b> de '+S(UN)+' con un impuesto de '+num(t*100,1)+' %. ¿Cuántas unidades se deben vender?',...o,
          explain:'UAI = '+num(UN)+' ÷ (1 − '+num(t,3)+') = '+num(UN/(1-t),2)+'. Unidades = ('+num(CF)+' + '+num(UN/(1-t),2)+') ÷ '+num(mc)+' = '+num((CF+UN/(1-t))/mc,2)+' → '+num(ok,0)+'. Sumar la utilidad neta sin quitarle el impuesto da '+num(Math.ceil((CF+UN)/mc),0)+'.'} },
      ()=>{ const II=U.rnd(10,60)*1000, C=U.rnd(80,300)*1000, F=U.rnd(1,9)*500, D=U.rnd(1,9)*500, PP=U.rnd(1,6)*500, IF=U.rnd(10,60)*1000, DV=U.rnd(2,9)*500;
        const ok=II+C+F-D-PP-IF, o=numOps(ok,[II+C+F-D-PP,ok+PP,ok+DV,ok-F],S);
        return {q:'Sistema periódico. Inventario inicial '+S(II)+'; compras '+S(C)+'; fletes sobre compras '+S(F)+'; devoluciones sobre compras '+S(D)+'; pronto pago <b>recibido</b> '+S(PP)+'; devoluciones sobre ventas '+S(DV)+'; inventario final '+S(IF)+'. ¿Cuál es el costo de ventas?',...o,
          explain:'CV = '+num(II)+' + '+num(C)+' + '+num(F)+' − '+num(D)+' − '+num(PP)+' − '+num(IF)+' = '+num(ok)+'. Las devoluciones sobre <b>ventas</b> no entran al costo: restan las ventas.'} },
      ()=>{ const cap=U.rnd(5,40)*50000, top=cap*0.2, RL=Math.round(top*U.pick([0.3,0.6,0.85,0.95])/1000)*1000, UN=U.rnd(5,60)*10000;
        const ok=Math.max(0,Math.min(UN*0.1,top-RL)), o=numOps(ok,[UN*0.1,top-RL,top,UN*0.1+RL],S);
        return {q:'Capital social '+S(cap)+'; reserva legal acumulada '+S(RL)+'; utilidad neta del año '+S(UN)+'. ¿Cuánto aumenta la reserva legal?',...o,
          explain:'10 % de la utilidad = '+num(UN*0.1)+'. Tope: 20 % × '+num(cap)+' = '+num(top)+'; falta '+num(top-RL)+'. Se registra el menor: '+num(ok)+'.'} },
      ()=>{ const MPD=U.rnd(20,80)*1000, MOD=U.rnd(10,60)*1000, CIF=U.rnd(10,60)*1000, primo=MPD+MOD;
        const ok=MOD+CIF, o=numOps(ok,[MPD+CIF,primo+CIF,MOD],S);
        return {q:'El costo primo es '+S(primo)+', los materiales directos '+S(MPD)+' y los CIF '+S(CIF)+'. ¿Cuál es el costo de conversión?',...o,
          explain:'MOD = '+num(primo)+' − '+num(MPD)+' = '+num(MOD)+'. Conversión = MOD + CIF = '+num(ok)+'.'} },
      ()=>{ const mk=()=>{const pc=U.rnd(5,30)*10000; return {pc,ac:Math.round(pc*U.rnd(80,240)/100/1000)*1000}};
        let A,B; do{A=mk();B=mk()}while(Math.abs(A.ac/A.pc-B.ac/B.pc)<0.05);
        const la=A.ac/A.pc, lb=B.ac/B.pc;
        const opts=['A, con '+num(la,2),'B, con '+num(lb,2),'Las dos tienen la misma liquidez','No se puede saber sin el pasivo total'];
        const ans=la>lb?0:1;
        return {q:'Empresa A: activo corriente '+S(A.ac)+', pasivo corriente '+S(A.pc)+'. Empresa B: activo corriente '+S(B.ac)+', pasivo corriente '+S(B.pc)+'. ¿Cuál tiene mejor liquidez corriente?',options:opts,answer:ans,
          explain:'A: '+num(A.ac)+' ÷ '+num(A.pc)+' = '+num(la,2)+'. B: '+num(B.ac)+' ÷ '+num(B.pc)+' = '+num(lb,2)+'. Se compara el cociente, no el monto del activo.'} },
    ];
    U.quiz(body,()=>U.pick(G)());
  });
})();
