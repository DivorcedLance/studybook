/* Elementos interactivos de la Unidad 5 (Fundamentos de Contabilidad): costos, costo-volumen-utilidad y ratios.
   Se genera con tools/funda-conta/src/u5/build.py a partir de costos.js, cvu.js y ratios.js. */
/* ---------- Tema 1: costos de producción ---------- */
(function(){
  const U=SB.ui, num=U.num, M=U.MINUS;
  const S=v=>'S/ '+num(v,0), N0=v=>num(v,0);
  const P=v=>v<0?'('+num(-v,0)+')':num(v,0);
  const nice=span=>{const raw=span/6, p=Math.pow(10,Math.floor(Math.log10(raw))), m=raw/p; return (m<1.5?1:m<3.5?2:m<7.5?5:10)*p};

  SB.widget('co-flujo',body=>{
    const g=U.h('div','iw-plot'), out=U.h('div','iw-out');
    U.controls(body,[
      {k:'iimp',label:'II de MP',min:0,max:60000,step:1000,value:20000,c:'blue',fmt:N0},
      {k:'compras',label:'compras de MP',min:0,max:200000,step:5000,value:120000,c:'blue',fmt:N0},
      {k:'ifmp',label:'IF de MP',min:0,max:60000,step:1000,value:25000,c:'blue',fmt:N0},
      {k:'mod',label:'MOD',min:0,max:120000,step:5000,value:60000,c:'purple',fmt:N0},
      {k:'cif',label:'CIF',min:0,max:120000,step:5000,value:45000,c:'green',fmt:N0},
      {k:'iipp',label:'II de PP',min:0,max:60000,step:1000,value:15000,c:'blue',fmt:N0},
      {k:'ifpp',label:'IF de PP',min:0,max:60000,step:1000,value:18000,c:'blue',fmt:N0},
      {k:'iipt',label:'II de PT',min:0,max:60000,step:1000,value:30000,c:'blue',fmt:N0},
      {k:'ifpt',label:'IF de PT',min:0,max:60000,step:1000,value:22000,c:'blue',fmt:N0}],v=>{
      const disp=v.iimp+v.compras, mpu=disp-v.ifmp, prod=mpu+v.mod+v.cif, proc=v.iipp+prod, cpt=proc-v.ifpp, dv=v.iipt+cpt, cptv=dv-v.ifpt;
      const vals=[mpu,prod,cpt,cptv], top=Math.max(10000,...vals)*1.18, cols=['blue','purple','orange','amber'];
      const rects=vals.map((y,i)=>({x0:i+0.18,x1:i+0.82,y0:0,y1:Math.max(0,y),c:cols[i],op:.8}));
      SB.plot(g,{alt:'Barras: MPD utilizada, costo de producción, CPT y CPTV',x:[0,4.2],y:[0,top],gx:1,gy:nice(top),lx:' ',ly:'S/',
        tx:[[0.5,'MPD utilizada'],[1.5,'Producción'],[2.5,'CPT'],[3.5,'CPTV']],ty:[],rects,
        pts:vals.map((y,i)=>({x:i+0.5,y:Math.max(0,y),r:0.01,c:cols[i],t:num(y,0),anchor:'middle',dx:0,dy:-8}))});
      const bad=[mpu,cpt,cptv].some(x=>x<0);
      out.innerHTML=
        '<div><b class="k-blue">Materia prima</b>: '+num(v.iimp,0)+' + '+num(v.compras,0)+' '+M+' '+num(v.ifmp,0)+' = <b>'+num(mpu,0)+'</b> de MPD utilizada.</div>'+
        '<div><b class="k-purple">Costo de producción</b>: '+num(mpu,0)+' + '+num(v.mod,0)+' + '+num(v.cif,0)+' = <b>'+num(prod,0)+'</b>.</div>'+
        '<div><b class="k-orange">Productos en proceso</b>: '+num(v.iipp,0)+' + '+num(prod,0)+' '+M+' '+num(v.ifpp,0)+' = <b>'+num(cpt,0)+'</b> de costo de productos terminados (CPT).</div>'+
        '<div><b class="k-amber">Productos terminados</b>: '+num(v.iipt,0)+' + '+num(cpt,0)+' '+M+' '+num(v.ifpt,0)+' = <b>'+num(cptv,0)+'</b> de costo de ventas (CPTV).</div>'+
        '<div class="k-muted">Costo primo = MPD + MOD = '+num(mpu+v.mod,0)+' · costo de conversión = MOD + CIF = '+num(v.mod+v.cif,0)+'.</div>'+
        (bad?'<div class="msg warn">Un inventario final no puede ser mayor que lo disponible: algún paso dio negativo. Baja ese inventario final.</div>'
            :'<div class="msg ok">Prueba: si subes un inventario <b>final</b>, el costo de ventas baja en lo mismo (ese costo se queda en el almacén). Si subes uno <b>inicial</b>, el costo de ventas sube.</div>');
    });
    body.append(g,out);
  });

  SB.widget('co-cif',body=>{
    const out=U.h('div','iw-out'), tb=U.h('div','iw-scroll');
    U.controls(body,[
      {k:'t',type:'seg',label:'La diferencia es:',options:[['ns','no significativa (todo al costo de ventas)'],['pr','significativa (prorrateo)']],value:'ns'},
      {k:'tasa',label:'tasa por hora',min:5,max:30,step:1,value:12,c:'green',fmt:v=>'S/ '+num(v)},
      {k:'h',label:'horas reales',min:2000,max:12000,step:200,value:9800,c:'green',fmt:v=>num(v,0)+' h'},
      {k:'real',label:'CIF reales',min:40000,max:200000,step:1000,value:130000,c:'green',fmt:N0},
      {k:'cv',label:'CV sin ajustar',min:100000,max:800000,step:10000,value:526600,c:'amber',fmt:N0}],v=>{
      const ap=v.tasa*v.h, d=v.real-ap, sub=d>0, PP=50000, PT=55000;
      let html='<div class="big">CIF aplicados = '+num(v.tasa)+' × '+num(v.h,0)+' = <b class="k-green">'+num(ap,0)+'</b></div>';
      html+='<div>CIF reales '+M+' aplicados = '+num(v.real,0)+' '+M+' '+num(ap,0)+' = <b>'+num(d,0)+'</b></div>';
      if(Math.abs(d)<0.5){ out.innerHTML=html+'<div class="msg ok">Coinciden: no hay sub ni sobreaplicación. Solo se cierran CIF aplicados contra CIF reales.</div>'; tb.innerHTML=''; return }
      const nm=sub?'CIF subaplicado':'CIF sobreaplicado', a=Math.abs(d);
      html+='<div class="msg '+(sub?'warn':'ok')+'">'+(sub?'<b>Subaplicación</b>: se aplicó de menos. Al costo le faltan S/ '+num(a,0)+' y hay que <b>sumarlos</b>.':'<b>Sobreaplicación</b>: se aplicó de más. Sobran S/ '+num(a,0)+' y hay que <b>restarlos</b>.')+'</div>';
      const row=(c,dd,hh)=>'<tr><td'+(hh?' class="hc"':'')+'>'+c+'</td><td>'+(dd?num(dd,0):'')+'</td><td>'+(hh?num(hh,0):'')+'</td></tr>';
      let t='<table class="iw-tbl"><tr><th>Cierre de los CIF</th><th>Debe</th><th>Haber</th></tr>';
      t+=sub?row('CIF aplicados',ap,0)+row(nm,a,0)+row('CIF reales',0,v.real):row('CIF aplicados',ap,0)+row('CIF reales',0,v.real)+row(nm,0,a);
      t+='</table>';
      let cva;
      if(v.t==='ns'){
        cva=v.cv+d;
        t+='<table class="iw-tbl"><tr><th>Ajuste</th><th>Debe</th><th>Haber</th></tr>'+(sub?row('Costo de ventas',a,0)+row(nm,0,a):row(nm,a,0)+row('Costo de ventas',0,a))+'</table>';
        html+='<div>Costo de ventas ajustado = '+num(v.cv,0)+' '+(sub?'+':M)+' '+num(a,0)+' = <b class="k-amber">'+num(cva,0)+'</b></div>';
      }else{
        const tot=PP+PT+v.cv, pp=Math.round(a*PP/tot*100)/100, pt=Math.round(a*PT/tot*100)/100, cvp=Math.round((a-pp-pt)*100)/100;
        cva=v.cv+(sub?cvp:-cvp);
        t+='<table class="iw-tbl"><tr><th>Prorrateo</th><th>Saldo</th><th>%</th><th>Parte</th></tr>'+
          [['Productos en proceso',PP,pp],['Productos terminados',PT,pt],['Costo de ventas',v.cv,cvp]].map(r=>'<tr><td>'+r[0]+'</td><td>'+num(r[1],0)+'</td><td>'+num(r[1]/tot*100)+' %</td><td>'+num(r[2])+'</td></tr>').join('')+'</table>';
        html+='<div>Con el prorrateo, al costo de ventas solo le toca '+num(cvp)+': queda en <b class="k-amber">'+num(cva)+'</b>. El resto '+(sub?'aumenta':'rebaja')+' los inventarios finales (PP '+num(PP,0)+' y PT '+num(PT,0)+').</div>';
      }
      html+='<div class="k-muted">La utilidad bruta '+(sub?'baja':'sube')+' en lo mismo que '+(sub?'sube':'baja')+' el costo de ventas.</div>';
      out.innerHTML=html; tb.innerHTML=t;
    });
    body.append(out,tb);
  });

  const ITEMS=[['la tela con la que se cosen las camisas','MPD'],['la harina de una panadería','MPD'],['el sueldo de los operarios de la línea de ensamblaje','MOD'],['el sueldo de los pasteleros','MOD'],
    ['el sueldo del supervisor de planta','CIF'],['la depreciación de la maquinaria de la fábrica','CIF'],['la luz de la planta','CIF'],['el pegamento y los clavos de una fábrica de muebles','CIF'],['el alquiler del local de la fábrica','CIF'],['el sueldo del vigilante de la fábrica','CIF'],
    ['el sueldo del gerente general','Gasto'],['la depreciación de los muebles de la oficina','Gasto'],['la comisión de los vendedores','Gasto'],['el alquiler de la tienda','Gasto'],['la publicidad en redes sociales','Gasto']];
  const WHY={MPD:'forma parte del producto y se identifica con cada unidad: es materia prima directa.',MOD:'es el trabajo de quienes transforman la materia prima: mano de obra directa.',
    CIF:'es un costo de la planta que no se identifica con una unidad en particular: costo indirecto de fabricación.',Gasto:'no es de la planta (es de administración o ventas): es un gasto del periodo y va directo al estado de resultados.'};
  function opts(ok,wrong){ const o=U.shuffle([ok,...wrong.filter((x,i,a)=>x!==ok&&a.indexOf(x)===i).slice(0,3)]); return {options:o.map(x=>typeof x==='number'?'S/ '+num(x,0):x),answer:o.indexOf(ok)} }
  SB.widget('co-quiz',body=>{
    U.quiz(body,()=>{
      const k=U.pick(['mp','cpt','cptv','primo','conv','clas','cif']);
      const r=a=>U.rnd(a[0],a[1])*1000;
      if(k==='clas'){
        const [t,a]=U.pick(ITEMS), lab={MPD:'Materia prima directa (MPD)',MOD:'Mano de obra directa (MOD)',CIF:'Costo indirecto de fabricación (CIF)',Gasto:'Gasto del periodo'};
        const o=['MPD','MOD','CIF','Gasto'];
        return {q:'¿Cómo se clasifica <b>'+t+'</b>?',options:o.map(x=>lab[x]),answer:o.indexOf(a),explain:'Es '+lab[a].toLowerCase()+': '+WHY[a]};
      }
      if(k==='mp'){
        const ii=r([10,40]), c=r([60,150]), f=r([20,45]), mpu=ii+c-f, o=opts(mpu,[c,ii+c+f,c-f,ii+c]);
        return {q:'Inventario inicial de MP '+S(ii)+', compras netas '+S(c)+', inventario final de MP '+S(f)+'. ¿Cuánta materia prima directa se utilizó?',...o,
          explain:'MPD utilizada = II + compras − IF = '+num(ii,0)+' + '+num(c,0)+' − '+num(f,0)+' = <b>'+num(mpu,0)+'</b>. El inventario final resta: es lo que no se usó.'};
      }
      if(k==='cpt'){
        const ii=r([10,40]), cp=r([150,300]), f=r([10,45]), cpt=ii+cp-f, o=opts(cpt,[cp-f,ii+cp,ii+cp+f,cp]);
        return {q:'Costo de producción del periodo '+S(cp)+', inventario inicial de productos en proceso '+S(ii)+' y final '+S(f)+'. ¿Cuál es el costo de los productos terminados?',...o,
          explain:'CPT = II PP + costo de producción − IF PP = '+num(ii,0)+' + '+num(cp,0)+' − '+num(f,0)+' = <b>'+num(cpt,0)+'</b>.'};
      }
      if(k==='cptv'){
        const ii=r([20,70]), cpt=r([150,300]), f=r([15,60]), cv=ii+cpt-f, o=opts(cv,[cpt-f,ii+cpt,cpt+f-ii,cpt]);
        return {q:'Costo de productos terminados '+S(cpt)+', inventario inicial de productos terminados '+S(ii)+' y final '+S(f)+'. ¿Cuál es el costo de ventas?',...o,
          explain:'CPTV = II PT + CPT − IF PT = '+num(ii,0)+' + '+num(cpt,0)+' − '+num(f,0)+' = <b>'+num(cv,0)+'</b>.'};
      }
      if(k==='primo'||k==='conv'){
        const md=r([40,120]), mo=r([20,80]), ci=r([15,70]), ok=k==='primo'?md+mo:mo+ci, o=opts(ok,k==='primo'?[md+mo+ci,md+ci,mo+ci]:[md+mo+ci,md+mo,md+ci]);
        return {q:'MPD utilizada '+S(md)+', MOD '+S(mo)+' y CIF '+S(ci)+'. ¿Cuál es el costo '+(k==='primo'?'primo':'de conversión')+'?',...o,
          explain:k==='primo'?'Costo primo = MPD + MOD = '+num(md,0)+' + '+num(mo,0)+' = <b>'+num(ok,0)+'</b>. Los CIF no entran.':'Costo de conversión = MOD + CIF = '+num(mo,0)+' + '+num(ci,0)+' = <b>'+num(ok,0)+'</b>. La MPD no entra.'};
      }
      const re=r([80,160]), ap=re+U.pick([-1,1])*r([3,15]), cv=r([300,600]), d=re-ap, ok=cv+d, o=opts(ok,[cv-d,cv,cv+Math.abs(d)*2]);
      return {q:'CIF reales '+S(re)+' y CIF aplicados '+S(ap)+'. La diferencia no es significativa. Si el costo de ventas antes del ajuste es '+S(cv)+', ¿cuál es el costo de ventas ajustado?',...o,
        explain:(d>0?'Reales &gt; aplicados: <b>subaplicado</b> '+num(d,0)+'; se suma':'Aplicados &gt; reales: <b>sobreaplicado</b> '+num(-d,0)+'; se resta')+'. CV ajustado = '+num(cv,0)+' '+(d>0?'+':'−')+' '+num(Math.abs(d),0)+' = <b>'+num(ok,0)+'</b>.'};
    });
  });
})();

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

/* u5 · Análisis de estados financieros (ratios) */
(function(){
  const U=SB.ui, num=U.num, M=U.MINUS;
  const so=v=>'S/ '+num(Math.round(v)), N0=v=>num(Math.round(v));
  const r2=v=>num(v,2);
  const pc=v=>num(v*100,2)+' %';
  function niceStep(span){ const p=Math.pow(10,Math.floor(Math.log10(Math.max(span,1)))); const m=span/p; return (m<=2?0.25:m<=5?0.5:1)*p }
  function tyK(hi,st){ const t=[]; for(let y=0;y<=hi+1e-9;y+=st) t.push([y,num(y/1000)+'k']); return t }

  /* ======================= 1. Liquidez: tres bloques ======================= */
  SB.widget('ra-liquidez',body=>{
    const g=U.h('div','iw-plot'), out=U.h('div','iw-out');
    U.controls(body,[
      {k:'ef',label:'efectivo',min:0,max:100000,step:5000,value:20000,c:'blue',fmt:N0},
      {k:'iv',label:'inversiones CP',min:0,max:60000,step:5000,value:10000,c:'blue',fmt:N0},
      {k:'cx',label:'CxC netas',min:0,max:150000,step:5000,value:70000,c:'green',fmt:N0},
      {k:'in',label:'inventarios',min:0,max:200000,step:5000,value:90000,c:'orange',fmt:N0},
      {k:'pc',label:'PC',min:10000,max:250000,step:5000,value:120000,c:'magenta',fmt:N0}],v=>{
      const a=v.ef+v.iv, b=a+v.cx, c=b+v.in;
      const lb=a/v.pc, la=b/v.pc, lc=c/v.pc;
      const hi=Math.max(c,v.pc)*1.15, st=niceStep(hi);
      SB.plot(g,{alt:'Activo corriente por bloques frente al pasivo corriente',x:[0,3],y:[0,hi],gx:1,gy:st,lx:' ',ly:'S/',ty:tyK(hi,st),
        tx:[[1,'Activo corriente'],[2,'Pasivo corriente']],
        rects:[{x0:0.6,x1:1.4,y0:0,y1:a,c:'blue',op:.8,rx:2},{x0:0.6,x1:1.4,y0:a,y1:b,c:'green',op:.75,rx:2},{x0:0.6,x1:1.4,y0:b,y1:c,c:'orange',op:.7,rx:2},
               {x0:1.6,x1:2.4,y0:0,y1:v.pc,c:'magenta',op:.75,rx:2}],
        segs:[{a:[0.4,v.pc],b:[2.6,v.pc],c:'magenta'}],
        pts:[{x:1.45,y:a,r:0.01,c:'blue',t:'absoluta '+r2(lb),dx:4,dy:4},{x:1.45,y:b,r:0.01,c:'green',t:'ácida '+r2(la),dx:4,dy:4},{x:1.45,y:c,r:0.01,c:'orange',t:'corriente '+r2(lc),dx:4,dy:4}]});
      const dep=la<1&&lc>=1;
      out.innerHTML='<div class="iw-scroll"><table class="iw-tbl"><tr><th>Ratio</th><th>Cálculo</th><th>Resultado</th></tr>'+
        '<tr><td>Liquidez corriente</td><td>'+so(c)+' ÷ '+so(v.pc)+'</td><td><b class="k-orange">'+r2(lc)+'</b></td></tr>'+
        '<tr><td>Liquidez ácida</td><td>('+so(v.ef)+' + '+so(v.iv)+' + '+so(v.cx)+') ÷ '+so(v.pc)+'</td><td><b class="k-green">'+r2(la)+'</b></td></tr>'+
        '<tr><td>Liquidez absoluta</td><td>('+so(v.ef)+' + '+so(v.iv)+') ÷ '+so(v.pc)+'</td><td><b class="k-blue">'+r2(lb)+'</b></td></tr></table></div>'+
        (lc<1?'<div class="msg bad">Ni con todo el activo corriente alcanza para el pasivo corriente: la empresa tiene problemas de liquidez.</div>':
         dep?'<div class="msg warn">Solo llega a cubrir el pasivo corriente si <b>vende el inventario</b>: sin él, cubre el '+num(la*100,0)+' %.</div>':
         lb>=1?'<div class="msg warn">Con la caja sola ya paga todo el pasivo corriente: es muy líquida, pero puede tener dinero ocioso que no rinde.</div>':
         '<div class="msg ok">Sin vender inventario cubre el pasivo corriente, siempre que cobre a sus clientes.</div>')+
        '<div class="k-muted">Cada liquidez agrega un bloque al numerador; el denominador es el mismo. La resta entre dos liquideces dice cuánto aporta cada bloque por cada sol de deuda de corto plazo.</div>';
    });
    body.append(g,out);
  });

  /* ======================= 2. Dupont ======================= */
  SB.widget('ra-dupont',body=>{
    const g=U.h('div','iw-plot'), out=U.h('div','iw-out');
    U.controls(body,[
      {k:'vn',label:'ventas netas',min:200000,max:3000000,step:50000,value:2000000,c:'green',fmt:N0},
      {k:'un',label:'utilidad neta',min:10000,max:300000,step:1000,value:119000,c:'purple',fmt:N0},
      {k:'at',label:'activo total',min:200000,max:3000000,step:50000,value:1500000,c:'blue',fmt:N0},
      {k:'pn',label:'patrimonio',min:100000,max:2000000,step:50000,value:750000,c:'orange',fmt:N0}],v=>{
      const pn=Math.min(v.pn,v.at), mn=v.un/v.vn, rot=v.vn/v.at, mu=v.at/pn, roe=mn*rot*mu;
      const hi=Math.max(roe,0.05)*1.25;
      SB.plot(g,{alt:'ROE = margen neto × rotación × multiplicador: '+pc(roe),x:[0,4],y:[0,Math.max(mu,rot,2)*1.2],gx:1,gy:0.5,lx:' ',ly:'veces',
        tx:[[1,'Rotación'],[2,'Multiplicador'],[3,'Margen ×10']],
        rects:[{x0:0.65,x1:1.35,y0:0,y1:rot,c:'blue',op:.75,rx:2},{x0:1.65,x1:2.35,y0:0,y1:mu,c:'orange',op:.75,rx:2},{x0:2.65,x1:3.35,y0:0,y1:mn*10,c:'green',op:.75,rx:2}],
        pts:[{x:1,y:rot,r:0.01,c:'blue',t:r2(rot),anchor:'middle',dy:-8},{x:2,y:mu,r:0.01,c:'orange',t:r2(mu),anchor:'middle',dy:-8},{x:3,y:mn*10,r:0.01,c:'green',t:pc(mn),anchor:'middle',dy:-8}]});
      out.innerHTML=(v.pn>v.at?'<div class="msg warn">El patrimonio no puede ser mayor que el activo total (el pasivo sería negativo): se usa patrimonio = activo.</div>':'')+
        '<div class="iw-scroll"><table class="iw-tbl"><tr><th>Factor</th><th>Cálculo</th><th>Valor</th></tr>'+
        '<tr><td>Margen neto</td><td>'+so(v.un)+' ÷ '+so(v.vn)+'</td><td class="k-green">'+num(mn*100,4)+' %</td></tr>'+
        '<tr><td>Rotación de activos</td><td>'+so(v.vn)+' ÷ '+so(v.at)+'</td><td class="k-blue">'+num(rot,4)+'</td></tr>'+
        '<tr><td>Multiplicador</td><td>'+so(v.at)+' ÷ '+so(pn)+'</td><td class="k-orange">'+num(mu,4)+'</td></tr>'+
        '<tr><td><b>ROE</b></td><td>producto de los tres</td><td><b>'+pc(roe)+'</b></td></tr>'+
        '<tr><td>ROE directo</td><td>'+so(v.un)+' ÷ '+so(pn)+'</td><td>'+pc(v.un/pn)+'</td></tr></table></div>'+
        '<div class="k-muted">Los valores iniciales son los de Comercial Andina 2025 (PC5 2026-1): ROE 15.87 %. Las ventas se cancelan con las ventas y el activo con el activo: por eso el producto da exactamente UN ÷ patrimonio. Sube el activo sin tocar el patrimonio (más deuda) y mira cómo cambian la rotación y el multiplicador.</div>';
    });
    body.append(g,out);
  });

  /* ======================= 3. Días de cobro y de pago ======================= */
  SB.widget('ra-dias',body=>{
    const g=U.h('div','iw-plot'), out=U.h('div','iw-out');
    U.controls(body,[
      {k:'vc',label:'ventas crédito',min:100000,max:2000000,step:20000,value:1320000,c:'green',fmt:N0},
      {k:'cx',label:'promedio CxC',min:20000,max:600000,step:2500,value:282500,c:'green',fmt:N0},
      {k:'cc',label:'compras crédito',min:100000,max:2000000,step:5000,value:675000,c:'magenta',fmt:N0},
      {k:'cp',label:'promedio CxP',min:20000,max:600000,step:5000,value:310000,c:'magenta',fmt:N0},
      {k:'dd',type:'seg',options:[['360','año (360 días)'],['30','mes (30 días)']],value:'360'}],v=>{
      const D=+v.dd, rc=v.vc/v.cx, rp=v.cc/v.cp, dc=D/rc, dp=D/rp, hi=Math.max(dc,dp)*1.2;
      SB.plot(g,{alt:'Días de cobro '+num(dc,2)+' y de pago '+num(dp,2),x:[0,Math.max(hi,5)],y:[0,3],gx:niceStep(hi),gy:1,lx:'días',ly:' ',
        ty:[[1,'pago'],[2,'cobro']],
        rects:[{x0:0,x1:dc,y0:1.65,y1:2.35,c:'green',op:.75,rx:2},{x0:0,x1:dp,y0:0.65,y1:1.35,c:'magenta',op:.75,rx:2}],
        pts:[{x:dc,y:2,r:0.01,c:'green',t:num(dc,2)+' d',dx:6,dy:4},{x:dp,y:1,r:0.01,c:'magenta',t:num(dp,2)+' d',dx:6,dy:4}]});
      out.innerHTML='<div class="iw-scroll"><table class="iw-tbl"><tr><th></th><th>Rotación</th><th>Días</th><th>Al entero superior</th></tr>'+
        '<tr><td>Cobro</td><td>'+so(v.vc)+' ÷ '+so(v.cx)+' = '+r2(rc)+'</td><td>'+D+' ÷ '+num(rc,4)+' = '+num(dc,2)+'</td><td><b>'+Math.ceil(dc-1e-9)+'</b></td></tr>'+
        '<tr><td>Pago</td><td>'+so(v.cc)+' ÷ '+so(v.cp)+' = '+r2(rp)+'</td><td>'+D+' ÷ '+num(rp,4)+' = '+num(dp,2)+'</td><td><b>'+Math.ceil(dp-1e-9)+'</b></td></tr></table></div>'+
        (dc<dp?'<div class="msg ok">Cobra antes de pagar: durante unos '+num(dp-dc,0)+' días usa el dinero de sus proveedores.</div>':'<div class="msg warn">Paga antes de cobrar: durante unos '+num(dc-dp,0)+' días tiene que financiar a sus clientes con otros recursos.</div>')+
        '<div class="k-muted">Valores iniciales: UP Mining 2024 (PC5 2025-1). Solo cuentan las ventas y compras <b>al crédito</b>. Más rotación = menos días.</div>';
    });
    body.append(g,out);
  });

  /* ======================= 4. Quiz ======================= */
  SB.widget('ra-quiz',body=>{
    const ch=a=>U.shuffle(a);
    function opts(ok,wr,fmt){
      const vals=[ok], seen=new Set([fmt(ok)]);
      const add=w=>{ if(isFinite(w)&&w>0&&!seen.has(fmt(w))){ seen.add(fmt(w)); vals.push(w) } };
      wr.forEach(add); let k=1; while(vals.length<4&&k<20){ add(ok*(1+0.13*k)); k++ }
      const s=ch(vals.slice(0,4)); return {options:s.map(fmt),answer:s.indexOf(ok)}
    }
    const gen=()=>{
      const t=U.pick(['acida','dias','mn','roe','end','corr']);
      if(t==='acida'||t==='corr'){
        const ef=U.rnd(2,8)*5000, iv=U.rnd(0,4)*5000, cx=U.rnd(6,16)*5000, es=U.rnd(1,3)*1000, inv=U.rnd(8,20)*5000, gp=U.rnd(1,4)*2500, pcv=U.rnd(10,24)*5000;
        const ac=ef+iv+cx-es+inv+gp, ok=t==='acida'?(ef+iv+cx-es)/pcv:ac/pcv;
        const dat='Efectivo '+so(ef)+'; inversiones CP '+so(iv)+'; CxC comerciales '+so(cx)+'; estimación de cobranza dudosa ('+num(es)+'); mercaderías '+so(inv)+'; seguros pagados por adelantado '+so(gp)+'; pasivo corriente '+so(pcv)+'.';
        if(t==='acida'){
          const o=opts(Math.round(ok*100)/100,[Math.round((ac-inv)/pcv*100)/100,Math.round((ef+iv+cx)/pcv*100)/100,Math.round(ac/pcv*100)/100],r2);
          return {q:dat+' ¿Cuál es la liquidez ácida según el curso?',options:o.options,answer:o.answer,
            explain:'Ácida = (efectivo + inversiones CP + CxC netas) ÷ PC = ('+num(ef)+' + '+num(iv)+' + '+num(cx-es)+') ÷ '+num(pcv)+' = <b>'+r2(ok)+'</b>. Errores típicos: «AC − inventarios» ('+r2((ac-inv)/pcv)+') deja dentro el seguro prepagado; usar las CxC brutas da '+r2((ef+iv+cx)/pcv)+'.'};
        }
        const o=opts(Math.round(ok*100)/100,[Math.round((ac-inv)/pcv*100)/100,Math.round(pcv/ac*100)/100,Math.round((ac+es)/pcv*100)/100],r2);
        return {q:dat+' ¿Cuál es la liquidez corriente?',options:o.options,answer:o.answer,
          explain:'AC = '+num(ef)+' + '+num(iv)+' + ('+num(cx)+' '+M+' '+num(es)+') + '+num(inv)+' + '+num(gp)+' = '+num(ac)+'. Liquidez corriente = '+num(ac)+' ÷ '+num(pcv)+' = <b>'+r2(ok)+'</b>. La estimación de cobranza dudosa resta; dividir al revés (PC ÷ AC) es otro error típico.'};
      }
      if(t==='dias'){
        const vco=U.rnd(2,8)*50000, vcr=U.rnd(16,40)*50000, ci=U.rnd(20,60)*5000, cf=U.rnd(20,60)*5000, pr=(ci+cf)/2, rot=vcr/pr, d=360/rot, ok=Math.ceil(d-1e-9);
        const tot=Math.ceil(360/((vco+vcr)/pr)-1e-9), fin=Math.ceil(360/(vcr/cf)-1e-9), lo=Math.floor(d+1e-9);
        const o=opts(ok,[tot,fin,lo===ok?ok+3:lo,ok+7],x=>num(x,0)+' días');
        return {q:'Ventas al contado '+so(vco)+'; ventas al crédito '+so(vcr)+'; CxC inicial '+so(ci)+' y final '+so(cf)+'. ¿Periodo promedio de cobro (360 días, redondeado al entero superior)?',options:o.options,answer:o.answer,
          explain:'Promedio CxC = ('+num(ci)+' + '+num(cf)+') ÷ 2 = '+num(pr)+'. Rotación = '+num(vcr)+' ÷ '+num(pr)+' = '+num(rot,4)+'. Días = 360 ÷ '+num(rot,4)+' = '+num(d,2)+' → <b>'+ok+'</b>. Con ventas totales saldría '+tot+'; con solo el saldo final, '+fin+'.'};
      }
      if(t==='mn'||t==='roe'){
        const vn=U.rnd(20,60)*10000, cv=Math.round(vn*U.rnd(45,65)/100/100)*100, go=Math.round(vn*U.rnd(10,20)/100/100)*100, gf=U.rnd(2,8)*1000, uai=vn-cv-go-gf, un=uai*0.705;
        if(uai<=0) return null;
        const pn=U.rnd(15,40)*10000, cap=Math.round(pn*U.rnd(4,8)/10/1000)*1000;
        if(t==='mn'){
          const ok=un/vn, o=opts(ok,[(vn-cv-go)/vn,uai/vn,(vn-cv)/vn],pc);
          return {q:'Ventas netas '+so(vn)+'; costo de ventas '+so(cv)+'; gastos operativos '+so(go)+'; gastos financieros '+so(gf)+'; IR 29.5 %. ¿Margen neto?',options:o.options,answer:o.answer,
            explain:'UAI = '+num(vn)+' '+M+' '+num(cv)+' '+M+' '+num(go)+' '+M+' '+num(gf)+' = '+num(uai)+'; UN = '+num(uai)+' × 0.705 = '+num(un,2)+'. Margen neto = '+num(un,2)+' ÷ '+num(vn)+' = <b>'+pc(ok)+'</b>. Las otras son el margen operativo ('+pc((vn-cv-go)/vn)+'), la UAI sobre ventas y el margen bruto.'};
        }
        const ok=un/pn, o=opts(ok,[un/cap,un/vn,uai/pn],pc);
        return {q:'Utilidad antes de impuestos '+so(uai)+' (IR 29.5 %); ventas '+so(vn)+'; patrimonio '+so(pn)+', del cual capital social '+so(cap)+'. ¿Cuál es el ROE?',options:o.options,answer:o.answer,
          explain:'UN = '+num(uai)+' × 0.705 = '+num(un,2)+'. ROE = UN ÷ patrimonio = '+num(un,2)+' ÷ '+num(pn)+' = <b>'+pc(ok)+'</b>. UN ÷ capital social ('+pc(un/cap)+') es el ROE <b>específico</b>; UN ÷ ventas es el margen neto; usar la UAI olvida el impuesto.'};
      }
      const pcr=U.rnd(5,20)*10000, pnc=U.rnd(0,20)*10000, pn=U.rnd(8,30)*10000, ok=(pcr+pnc)/pn;
      const o=opts(Math.round(ok*100)/100,[Math.round(pcr/pn*100)/100,Math.round(pn/(pcr+pnc)*100)/100,Math.round((pcr+pnc)/(pcr+pnc+pn)*100)/100],r2);
      return {q:'Pasivo corriente '+so(pcr)+'; pasivo no corriente '+so(pnc)+'; patrimonio '+so(pn)+'. ¿Endeudamiento patrimonial?',options:o.options,answer:o.answer,
        explain:'Endeudamiento patrimonial = pasivo total ÷ patrimonio = '+num(pcr+pnc)+' ÷ '+num(pn)+' = <b>'+r2(ok)+'</b>. Solo con el pasivo corriente sale '+r2(pcr/pn)+'; al revés, '+r2(pn/(pcr+pnc))+'; pasivo ÷ activo ('+r2((pcr+pnc)/(pcr+pnc+pn))+') es el endeudamiento total.'};
    };
    U.quiz(body,()=>{ let g=null, n=0; while(!g&&n<50){ g=gen(); n++ } return g });
  });
})();
