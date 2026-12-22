/* ======================= COSTO-VOLUMEN-UTILIDAD ======================= */
(function(){
  const U=SB.ui, num=U.num, M=U.MINUS;
  const S=(v,d)=>'S/ '+num(v,d===undefined?2:d);
  const pc=v=>num(v*100)+' %';
  const nice=span=>{const raw=span/6, p=Math.pow(10,Math.floor(Math.log10(raw))), m=raw/p; return (m<1.5?1:m<3.5?2:m<7.5?5:10)*p};
  const kfmt=v=>v>=1e6?num(v/1e6,2)+' M':v>=1e3?num(v/1e3,1)+' mil':num(v);
  const ticks=(hi,step,f)=>{const a=[];for(let v=step;v<=hi+1e-9;v+=step)a.push([v,f(v)]);return a};
  const sgnS=v=>v<0?M+'S/ '+num(-v,2):'S/ '+num(v,2);

  /* ---------- 1. gráfico CVU ---------- */
  SB.widget('cvu-grafico',body=>{
    const g=U.h('div','iw-plot'), out=U.h('div','iw-out');
    U.controls(body,[
      {k:'P',label:'precio <i>P</i>',min:10,max:100,step:1,value:50,c:'green',fmt:v=>'S/ '+num(v)},
      {k:'V',label:'costo variable <i>CV<sub>u</sub></i>',min:0,max:90,step:1,value:30,c:'magenta',fmt:v=>'S/ '+num(v)},
      {k:'F',label:'costo fijo <i>CF</i>',min:10000,max:200000,step:5000,value:120000,c:'magenta',fmt:v=>'S/ '+kfmt(v)},
      {k:'E',label:'ventas esperadas',min:0,max:15000,step:250,value:9000,c:'purple',fmt:v=>num(v)}],v=>{
      const {P,V,F,E}=v, MC=P-V;
      if(MC<=0){
        const xm=15000, ym=Math.max(P,V)*xm*1.05+F;
        SB.plot(g,{alt:'Sin punto de equilibrio',x:[0,xm],y:[0,ym],gx:nice(xm),gy:nice(ym),lx:'unidades',ly:'S/',padL:58,
          tx:ticks(xm,nice(xm)*2,kfmt),ty:ticks(ym,nice(ym)*2,kfmt),
          fns:[{f:x=>P*x,c:'green',t:'ventas'},{f:x=>F+V*x,c:'magenta',t:'costo total'},{f:()=>F,c:'magenta',dash:'5 5',wd:1.4}]});
        out.innerHTML='<div class="msg bad">El costo variable ('+S(V,0)+') es igual o mayor que el precio ('+S(P,0)+'): el margen de contribución es '+(MC<0?'negativo':'cero')+'. Cada unidad vendida no aporta nada para el costo fijo: no hay punto de equilibrio. Vender más solo aumenta la pérdida.</div>';
        return;
      }
      const pe=F/MC, peS=pe*P, raz=MC/P;
      const xm0=Math.max(E*1.25,pe*1.6,1000), xs=nice(xm0), xm=Math.ceil(xm0/xs)*xs, ym0=Math.max(P*xm,F+V*xm)*1.05, ys=nice(ym0), ym=Math.ceil(ym0/ys)*ys;
      const pts=[{x:pe,y:peS,c:'blue',r:6,t:'PE',dx:-24,dy:-10}];
      if(E>0) pts.push({x:E,y:P*E,c:'purple',r:5,t:'esperado',anchor:'start',dx:8,dy:18});
      const polys=[];
      if(pe<xm){
        polys.push({pts:[[0,0],[0,F],[pe,peS]],c:'magenta',op:.16});
        polys.push({pts:[[pe,peS],[xm,P*xm],[xm,F+V*xm]],c:'green',op:.18});
      } else polys.push({pts:[[0,0],[0,F],[xm,F+V*xm],[xm,P*xm]],c:'magenta',op:.16});
      const segs=[{a:[pe,0],b:[pe,peS],c:'blue'}];
      if(E>0) segs.push({a:[E,0],b:[E,Math.max(P*E,F+V*E)],c:'purple'});
      SB.plot(g,{alt:'Gráfico costo-volumen-utilidad: punto de equilibrio en '+num(pe,2)+' unidades',x:[0,xm],y:[0,ym],gx:xs,gy:ys,lx:'unidades',ly:'S/',padL:58,
        tx:ticks(xm,xs*2,v=>num(v)),ty:ticks(ym,ys*2,kfmt),polys,segs,
        fns:[{f:x=>F,c:'magenta',dash:'5 5',wd:1.4},{f:x=>F+V*x,c:'magenta',t:'costo total',dy:16},{f:x=>P*x,c:'green',t:'ventas'}],pts});
      const pu=Math.ceil(pe-1e-9), UO=MC*E-F, ms=E-pe;
      out.innerHTML=
        '<div class="big"><i>MC<sub>u</sub></i> = '+num(P)+' '+M+' '+num(V)+' = <b class="k-green">S/ '+num(MC)+'</b> &nbsp; razón = '+num(MC)+' ÷ '+num(P)+' = <b>'+pc(raz)+'</b></div>'+
        '<div class="k-blue"><b>PE</b> = '+num(F)+' ÷ '+num(MC)+' = <b>'+num(pe,2)+'</b> unidades'+(Math.abs(pe-pu)>1e-9?' (para no perder: <b>'+num(pu)+'</b>)':'')+' &nbsp;·&nbsp; en soles: '+num(F)+' ÷ '+num(raz,4)+' = <b>'+S(peS)+'</b></div>'+
        (E>0?('<div class="k-purple">Con <b>'+num(E)+'</b> unidades: ventas '+S(P*E,0)+' '+M+' costo variable '+S(V*E,0)+' '+M+' costo fijo '+S(F,0)+' = utilidad operativa <b>'+sgnS(UO)+'</b></div>'+
          (ms>=0?'<div class="msg ok">Margen de seguridad: '+num(E)+' '+M+' '+num(pe,2)+' = '+num(ms,2)+' unidades ('+pc(ms/E)+' de las ventas esperadas). Las ventas pueden caer ese porcentaje antes de empezar a perder.</div>'
               :'<div class="msg bad">Las ventas esperadas están por debajo del punto de equilibrio: faltan '+num(-ms,2)+' unidades. Se espera una pérdida.</div>')):'')+
        '<div class="k-muted">Zona magenta: pérdida (el costo total está por encima de las ventas). Zona verde: ganancia. Sube el costo fijo y el PE se corre a la derecha en la misma proporción; sube el precio o baja el costo variable y se corre a la izquierda.</div>';
    });
    body.append(g,out);
  });

  /* ---------- 2. mezcla de ventas ---------- */
  SB.widget('cvu-mezcla',body=>{
    const g=U.h('div','iw-plot'), out=U.h('div','iw-out');
    const A={P:2000,V:800}, B={P:3500,V:1500};
    out.innerHTML='';
    U.controls(body,[
      {k:'w',label:'mezcla (% de A)',min:0,max:100,step:5,value:40,c:'blue',fmt:v=>num(v)+' / '+num(100-v)},
      {k:'F',label:'costo fijo',min:50000,max:400000,step:10000,value:200000,c:'magenta',fmt:v=>'$ '+kfmt(v)},
      {k:'U',label:'utilidad meta',min:0,max:200000,step:10000,value:100000,c:'purple',fmt:v=>'$ '+kfmt(v)}],v=>{
      const w=v.w/100, MA=A.P-A.V, MB=B.P-B.V, MCp=w*MA+(1-w)*MB, q=(v.F+v.U)/MCp, qA=w*q, qB=(1-w)*q;
      const fq=x=>(v.F+v.U)/((x/100)*MA+(1-x/100)*MB), ymax=fq(0)*1.15, ys=nice(ymax);
      SB.plot(g,{alt:'Unidades necesarias según la mezcla',x:[0,100],y:[0,Math.ceil(ymax/ys)*ys],gx:10,gy:ys,lx:'% de A',ly:'unidades',tx:[[20,'20 %'],[40,'40 %'],[60,'60 %'],[80,'80 %'],[100,'100 %']],ty:ticks(ymax,ys*2,v=>num(v)),
        fns:[{f:fq,c:'green'}],pts:[{x:v.w,y:q,c:'blue',r:6,t:num(q,2),dx:8,dy:-8}]});
      out.innerHTML='<div>Auditoría (A): precio $ 2 000, CV $ 800, <b>MC $ '+num(MA)+'</b>. Asesoría (B): precio $ 3 500, CV $ 1 500, <b>MC $ '+num(MB)+'</b>.</div>'+
        '<div class="big">MC ponderado = '+num(w,2)+' · '+num(MA)+' + '+num(1-w,2)+' · '+num(MB)+' = <b class="k-green">$ '+num(MCp,2)+'</b></div>'+
        '<div class="k-blue">Unidades totales = ('+num(v.F)+' + '+num(v.U)+') ÷ '+num(MCp,2)+' = <b>'+num(q,2)+'</b> → A: <b>'+num(qA,2)+'</b> &nbsp; B: <b>'+num(qB,2)+'</b></div>'+
        '<div class="k-muted">Comprobación: '+num(qA,2)+' · '+num(MA)+' + '+num(qB,2)+' · '+num(MB)+' '+M+' '+num(v.F)+' = $ '+num(qA*MA+qB*MB-v.F,2)+'. Con la mezcla 40 % / 60 % y estos datos sale la EF 2026-1 (Preg. 1): 107 servicios de Asesoría.</div>';
    });
    body.append(g,out);
  });

  /* ---------- 3. práctica ---------- */
  function opts(right,wrong,fmt){
    const seen=new Set([fmt(right)]), list=[right];
    for(const w of wrong){ const s=fmt(w); if(!seen.has(s)&&isFinite(w)&&w>0){seen.add(s);list.push(w)} if(list.length===4)break }
    let k=1.1; while(list.length<4){ const w=right*k; const s=fmt(w); if(!seen.has(s)){seen.add(s);list.push(w)} k+=0.15 }
    const sh=U.shuffle(list); return {options:sh.map(fmt),answer:sh.indexOf(right)};
  }
  SB.widget('cvu-quiz',body=>{
    const fu=v=>num(v)+' unidades', fs=v=>'S/ '+num(v,2);
    const gens=[
      ()=>{ // PE unidades
        const MC=U.pick([5,8,10,12,15,20,25,30,40,50]), q=U.rnd(5,90)*100, F=MC*q, V=U.rnd(2,12)*5, P=V+MC;
        const o=opts(q,[Math.round(F/P),Math.round(F/V),q*2,Math.round(q*1.25)],fu);
        return {q:'Precio S/ '+num(P)+', costo variable unitario S/ '+num(V)+', costos fijos S/ '+num(F)+'. ¿Cuál es el punto de equilibrio en unidades?',...o,
          explain:'<i>MC<sub>u</sub></i> = '+num(P)+' '+M+' '+num(V)+' = '+num(MC)+'. PE = '+num(F)+' ÷ '+num(MC)+' = <b>'+num(q)+'</b> unidades. Dividir el costo fijo entre el precio ('+num(F/P,2)+') es el error típico.'};
      },
      ()=>{ // PE soles
        const P=U.pick([20,25,40,50,80,100]), r=U.pick([0.2,0.25,0.4,0.5,0.6,0.75]), V=P*(1-r), F=U.rnd(2,40)*5000, peS=F/r;
        const o=opts(peS,[F/r/P,F/(1-r),F*r,peS*1.2],fs);
        return {q:'Precio S/ '+num(P)+', costo variable unitario S/ '+num(V,2)+', costos fijos S/ '+num(F)+'. ¿Cuál es el punto de equilibrio en soles?',...o,
          explain:'Razón de MC = ('+num(P)+' '+M+' '+num(V,2)+') ÷ '+num(P)+' = '+pc(r)+'. PE en soles = '+num(F)+' ÷ '+num(r,2)+' = <b>S/ '+num(peS,2)+'</b> (o PE en unidades × precio = '+num(F/(P-V),2)+' × '+num(P)+'). Dividir entre (1 '+M+' razón) usa la razón de los costos variables, no la del margen.'};
      },
      ()=>{ // utilidad antes de impuestos
        const MC=U.pick([10,12,15,20,25,30,40]), F=MC*U.rnd(20,80)*100, Ut=MC*U.rnd(5,40)*100, t=0.3, V=U.rnd(2,10)*5, P=V+MC, q=(F+Ut)/MC;
        const o=opts(q,[(F+Ut/(1-t))/MC,F/MC,(F-Ut)/MC].map(x=>Math.ceil(x-1e-9)),fu);
        return {q:'Precio S/ '+num(P)+', CV<sub>u</sub> S/ '+num(V)+', costos fijos S/ '+num(F)+', IR 30 %. ¿Cuántas unidades hay que vender para una utilidad <b>operativa (antes de impuestos)</b> de S/ '+num(Ut)+'?',...o,
          explain:'La meta ya está antes de impuestos: el 30 % no se usa. <i>q</i> = ('+num(F)+' + '+num(Ut)+') ÷ '+num(MC)+' = <b>'+num(q)+'</b>. Si la dividías entre 0.70 salía '+num(Math.ceil((F+Ut/(1-t))/MC-1e-9))+' (trampa de la PC5 2026-1).'};
      },
      ()=>{ // utilidad neta
        const t=U.pick([0.3,0.295]), MC=U.pick([10,20,25,30,40,50]), F=MC*U.rnd(20,80)*100, k=U.rnd(2,20)*1000, UAI=t===0.3?k*10:k*20, UN=UAI*(1-t), V=U.rnd(2,10)*5, P=V+MC, q=Math.ceil((F+UAI)/MC-1e-9);
        const o=opts(q,[Math.ceil((F+UN)/MC-1e-9),Math.ceil((F+UAI+UN)/MC-1e-9),Math.ceil(F/MC-1e-9)],fu);
        return {q:'Precio S/ '+num(P)+', CV<sub>u</sub> S/ '+num(V)+', costos fijos S/ '+num(F)+'. La tasa del IR es '+num(t*100,1)+' %. ¿Cuántas unidades hay que vender para una <b>utilidad neta</b> de S/ '+num(UN,2)+'?',...o,
          explain:'Primero UAI = '+num(UN,2)+' ÷ (1 '+M+' '+num(t,3)+') = '+num(UAI)+'. Luego <i>q</i> = ('+num(F)+' + '+num(UAI)+') ÷ '+num(MC)+' = <b>'+num((F+UAI)/MC,2)+'</b>'+((F+UAI)%MC?' → '+num(q):'')+'. Sumar la UN sin convertirla da '+num(Math.ceil((F+UN)/MC-1e-9))+'.'};
      },
      ()=>{ // cambio
        const kind=U.pick(['cf','p','v']), MC=U.pick([20,25,40,50]), V=U.pick([20,30,50,60]), P=V+MC, pe=U.rnd(10,60)*100, F=MC*pe;
        if(kind==='cf'){ const pct=U.pick([10,20,25,50]), pe2=pe*(1+pct/100);
          const o=opts(pe2,[pe,pe*(1-pct/100),pe*(1+2*pct/100)],fu);
          return {q:'Precio S/ '+num(P)+', CV<sub>u</sub> S/ '+num(V)+', costos fijos S/ '+num(F)+' (PE = '+num(pe)+' u). Si el costo fijo sube '+pct+' % y lo demás no cambia, ¿cuál es el nuevo PE?',...o,
            explain:'El MCu no cambia ('+num(MC)+'), así que el PE sube en la misma proporción que el costo fijo: '+num(F*(1+pct/100))+' ÷ '+num(MC)+' = <b>'+num(pe2)+'</b> (+'+pct+' %).'};}
        if(kind==='p'){ const d=U.pick([5,10]), MC2=MC-d, pe2=F/MC2, r=Math.ceil(pe2-1e-9);
          const o=opts(r,[Math.ceil(pe*(1+d/P)-1e-9),pe,Math.ceil(F/(MC+d)-1e-9)],fu);
          return {q:'Precio S/ '+num(P)+', CV<sub>u</sub> S/ '+num(V)+', costos fijos S/ '+num(F)+' (PE = '+num(pe)+' u). Si el precio baja S/ '+d+', ¿cuántas unidades hacen falta para no perder?',...o,
            explain:'Nuevo MCu = '+num(P-d)+' '+M+' '+num(V)+' = '+num(MC2)+'. PE = '+num(F)+' ÷ '+num(MC2)+' = '+num(pe2,2)+' → <b>'+num(r)+'</b>. El MCu baja más (en %) que el precio, por eso el PE sube más.'};}
        const d=U.pick([5,10]), MC2=MC+d, pe2=F/MC2, r=Math.ceil(pe2-1e-9);
        const o=opts(r,[pe,Math.ceil(F/(MC-d)-1e-9),Math.ceil(pe*0.9-1e-9)],fu);
        return {q:'Precio S/ '+num(P)+', CV<sub>u</sub> S/ '+num(V)+', costos fijos S/ '+num(F)+' (PE = '+num(pe)+' u). Si el costo variable unitario baja S/ '+d+', ¿cuántas unidades hacen falta para no perder?',...o,
          explain:'Nuevo MCu = '+num(P)+' '+M+' '+num(V-d)+' = '+num(MC2)+' (sube). PE = '+num(F)+' ÷ '+num(MC2)+' = '+num(pe2,2)+' → <b>'+num(r)+'</b>. Bajar el CVu sube el MCu y baja el PE.'};
      }];
    U.quiz(body,()=>U.pick(gens)());
  });
})();
