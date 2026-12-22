/* Elementos interactivos de la Unidad 4 (Fundamentos de Contabilidad): ajustes, balance constructivo y cierre. */
(function(){
  const U=SB.ui, h=U.h;
  const n2=v=>U.num(v,2);                         /* cifra con miles y hasta 2 decimales */
  const S=v=>'S/&nbsp;'+n2(v);
  const MESES=['ene','feb','mar','abr','may','jun','jul','ago','set','oct','nov','dic'];
  const MES_L=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','setiembre','octubre','noviembre','diciembre'];
  const r2=v=>Math.round(v*100)/100;
  const EL={Act:'act','Act-':'act',Pas:'pas',Pn:'pn',Ing:'ing','Ing-':'ing',Gas:'gas',CCV:'ccv'};
  const el=e=>e?'<span class="el '+EL[e]+'">'+e+'</span>':'';
  /* asiento pequeño: filas [cuenta, elemento, debe, haber] */
  function asi(rows,glosa){
    let s='<div class="ctab-wrap"><table class="ctab asiento"><thead><tr><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead><tbody>';
    rows.forEach(r=>{s+='<tr><td'+(r[2]?'':' class="hc"')+'>'+r[0]+'</td><td>'+el(r[1])+'</td><td class="n">'+(r[2]?n2(r[2]):'')+'</td><td class="n">'+(r[3]?n2(r[3]):'')+'</td></tr>'});
    if(glosa) s+='<tr class="glosa"><td colspan="4">'+glosa+'</td></tr>';
    return s+'</tbody></table></div>';
  }
  const asiTxt=(d,h_)=>d+' / '+h_;

  /* ======================= AJUSTES ======================= */
  SB.widget('aj-linea',body=>{
    const grid=h('div','u4-meses'), out=h('div','iw-out');
    U.controls(body,[
      {k:'t',type:'seg',label:'Caso:',options:[['p','Pagado por adelantado (seguro)'],['c','Cobrado por adelantado (alquiler)']],value:'p'},
      {k:'M',label:'monto',min:1200,max:36000,step:600,value:18000,c:'blue',fmt:v=>S(v)},
      {k:'n',label:'meses del contrato',min:3,max:36,step:1,value:24,c:'orange'},
      {k:'i',label:'empieza la vigencia',min:1,max:12,step:1,value:10,c:'green',fmt:v=>'1 de '+MES_L[v-1]}],v=>{
      const p=v.t==='p', M=v.M, n=v.n, ini=v.i, men=r2(M/n);
      const dev=Math.min(n,13-ini), gasto=r2(men*dev), queda=r2(M-gasto);
      let g='';
      for(let k=0;k<n;k++){
        const mesAbs=ini-1+k, anio=Math.floor(mesAbs/12), m=mesAbs%12, este=anio===0;
        g+='<span class="u4-mes '+(este?(p?'u4-gas':'u4-ing'):(p?'u4-act':'u4-pas'))+'" title="'+MES_L[m]+(anio?' (año '+(anio+1)+')':'')+'"><b>'+MESES[m]+'</b>'+(m===0&&anio?'<i>año '+(anio+1)+'</i>':'')+'</span>';
      }
      grid.innerHTML='<p class="u4-leg"><span class="u4-mes '+(p?'u4-gas':'u4-ing')+'"></span> '+(p?'gasto de este año':'ingreso de este año')+' &nbsp; <span class="u4-mes '+(p?'u4-act':'u4-pas')+'"></span> '+(p?'sigue como activo':'sigue como pasivo')+'</p><div class="u4-mes-row">'+g+'</div>';
      const cta=p?'Seguro pagado por adelantado':'Alquiler cobrado por adelantado';
      out.innerHTML='<div>Monto mensual: '+n2(M)+' ÷ '+n+' = <b>'+n2(men)+'</b>. Meses devengados al 31 de diciembre: de '+MES_L[ini-1]+' a diciembre = <b>'+dev+'</b>'+(dev<13-ini?' (el contrato termina antes)':'')+'.</div>'+
        '<div class="big '+(p?'k-magenta':'k-green')+'">'+(p?'Gasto por seguros':'Ingreso por alquileres')+' = '+n2(men)+' × '+dev+' = '+S(gasto)+'</div>'+
        '<div class="'+(p?'k-blue':'k-orange')+'">'+cta+' al 31 de diciembre: '+S(queda)+' ('+(n-dev)+' meses)</div>'+
        (p?asi([['Gasto por seguros','Gas',gasto,0],[cta,'Act',0,gasto]],'Por el seguro devengado.'):asi([[cta,'Pas',gasto,0],['Ingreso por alquileres','Ing',0,gasto]],'Por el alquiler devengado.'))+
        '<div class="k-muted">Los meses se cuentan desde que empieza la vigencia, no desde el día del pago.</div>';
    });
    body.append(grid,out);
  });

  SB.widget('aj-dep',body=>{
    const g=h('div','iw-plot'), tb=h('div','iw-scroll'), out=h('div','iw-out');
    U.controls(body,[
      {k:'C',label:'costo',min:6000,max:120000,step:2000,value:60000,c:'blue',fmt:v=>S(v)},
      {k:'r',label:'valor residual',min:0,max:30,step:5,value:10,c:'purple',fmt:v=>v+' % del costo'},
      {k:'V',label:'vida útil',min:2,max:10,step:1,value:5,c:'orange',fmt:v=>v+' años'},
      {k:'m',label:'mes de compra (día 1)',min:1,max:12,step:1,value:4,c:'green',fmt:v=>MES_L[v-1]}],v=>{
      const C=v.C, VR=r2(C*v.r/100), V=v.V, base=C-VR, anual=base/V, men=anual/12;
      let rest=V*12, mes1=13-v.m, rows=[], acum=0, y=1;
      while(rest>0){ const ms=y===1?Math.min(mes1,rest):Math.min(12,rest); const dep=r2(men*ms); acum=r2(acum+dep); rest-=ms; rows.push({y,ms,dep,acum,vl:r2(C-acum)}); y++; }
      const last=rows[rows.length-1]; last.dep=r2(last.dep+(base-last.acum)); last.acum=base; last.vl=VR;
      tb.innerHTML='<table class="iw-tbl"><tr><th>Año</th><th>Meses</th><th class="k-magenta">Depreciación</th><th>Acumulada</th><th class="k-blue">Valor en libros</th></tr>'+
        rows.map(r=>'<tr><td>'+r.y+'</td><td>'+r.ms+'</td><td class="k-magenta">'+n2(r.dep)+'</td><td>'+n2(r.acum)+'</td><td class="k-blue">'+n2(r.vl)+'</td></tr>').join('')+'</table>';
      const N=rows.length, ym=C*1.1;
      SB.plot(g,{alt:'Valor en libros por año',x:[0,N+1],y:[0,ym],gx:1,gy:Math.pow(10,Math.floor(Math.log10(ym/4))),lx:'año',ly:'S/',tx:rows.map(r=>r.y),
        rects:rows.map(r=>({x0:r.y-0.35,x1:r.y+0.35,y0:0,y1:r.vl,c:'blue',op:.7,rx:2})).concat(rows.map(r=>({x0:r.y-0.35,x1:r.y+0.35,y0:r.vl,y1:r.vl+r.dep,c:'magenta',op:.75,rx:2}))),
        segs:VR?[{a:[0,VR],b:[N+1,VR],c:'purple',dash:'5 4'}]:[]});
      out.innerHTML='<div>Base depreciable = '+n2(C)+' − '+n2(VR)+' = <b>'+n2(base)+'</b>. Anual = '+n2(base)+' ÷ '+V+' = '+n2(anual)+'; mensual = '+n2(men)+'.</div>'+
        '<div class="big k-magenta">Primer año ('+MES_L[v.m-1]+' a diciembre, '+rows[0].ms+' meses): '+n2(men)+' × '+rows[0].ms+' = '+S(rows[0].dep)+'</div>'+
        asi([['Gasto por depreciación','Gas',rows[0].dep,0],['Depreciación acumulada','Act-',0,rows[0].dep]],'Ajuste del primer año.')+
        '<div class="k-muted">El valor en libros nunca baja del valor residual (línea morada). '+(v.m>1?'Como se compró en '+MES_L[v.m-1]+', el último año solo tiene '+last.ms+' meses.':'')+'</div>';
    });
    body.append(g,tb,out);
  });

  SB.widget('aj-cd',body=>{
    const out=h('div','iw-out');
    U.controls(body,[
      {k:'X',label:'cuentas por cobrar',min:10000,max:200000,step:5000,value:50000,c:'blue',fmt:v=>S(v)},
      {k:'p',label:'porcentaje',min:1,max:20,step:1,value:3,c:'orange',fmt:v=>v+' %'},
      {k:'e',label:'saldo de la estimación',min:-2000,max:8000,step:100,value:-400,c:'purple',fmt:v=>v<0?n2(-v)+' deudor':v===0?'0':n2(v)+' acreedor'}],v=>{
      const req=r2(v.X*v.p/100), aj=r2(req-v.e);
      out.innerHTML='<div>Estimación requerida = '+v.p+' % × '+n2(v.X)+' = <b>'+n2(req)+'</b> (acreedor).</div>'+
        '<div>Saldo actual: '+(v.e<0?n2(-v.e)+' <b>deudor</b> (inusual)':n2(v.e)+' acreedor')+'.</div>'+
        (aj>0?'<div class="big k-magenta">Ajuste = '+n2(req)+(v.e<0?' + '+n2(-v.e):' − '+n2(v.e))+' = '+S(aj)+'</div>'+asi([['Gasto por cobranza dudosa','Gas',aj,0],['Estimación de cuentas de cobranza dudosa','Act-',0,aj]],'Para llegar a la estimación requerida.')
         :aj<0?'<div class="big k-green">Sobra estimación: '+n2(v.e)+' − '+n2(req)+' = '+S(-aj)+'</div>'+asi([['Estimación de cuentas de cobranza dudosa','Act-',-aj,0],['Ingreso por recupero de cuentas incobrables','Ing',0,-aj]],'Por el exceso de estimación.')
         :'<div class="big">La estimación ya es la requerida: no corresponde ajuste.</div>')+
        '<div class="k-muted">El error típico es registrar '+n2(req)+' (el porcentaje entero) sin mirar lo que ya tiene la estimación.</div>';
    });
    body.append(out);
  });

  /* práctica: ¿qué ajuste corresponde? */
  const CASOS=[
    ()=>{const s=U.pick([1200,1500,1800,2400,3000]);return {q:'Los sueldos de diciembre (S/&nbsp;'+n2(s)+') se pagarán el 5 de enero y no están registrados.',a:asiTxt('Gasto por sueldos (Gas)','Sueldos por pagar (Pas)'),x:'Es un gasto acumulado: el trabajo es de diciembre, se paga después. Monto: '+S(s)+'.'}},
    ()=>{const M=U.pick([12000,18000,24000]),n=12,i=U.rnd(4,10),d=13-i;return {q:'El 1 de '+MES_L[i-2]+' se pagó un seguro de 12 meses por S/&nbsp;'+n2(M)+' (Seguro pagado por adelantado), vigente desde el 1 de '+MES_L[i-1]+'.',a:asiTxt('Gasto por seguros (Gas)','Seguro pagado por adelantado (Act)'),x:'La parte usada deja de ser activo: '+n2(M/n)+' × '+d+' meses = '+S(M/n*d)+' (desde que empieza la vigencia).'}},
    ()=>{const M=U.pick([6000,9000,12000]),i=U.rnd(5,11);return {q:'El 1 de '+MES_L[i-1]+' se cobraron S/&nbsp;'+n2(M)+' por 12 meses de alquiler de un local (Alquiler cobrado por adelantado).',a:asiTxt('Alquiler cobrado por adelantado (Pas)','Ingreso por alquileres (Ing)'),x:'La parte ya prestada deja de ser pasivo y pasa a ingreso: '+n2(M/12)+' × '+(13-i)+' = '+S(M/12*(13-i))+'.'}},
    ()=>{const C=U.pick([30000,48000,60000]);return {q:'Una máquina de S/&nbsp;'+n2(C)+', comprada hace dos años, se deprecia 10 % anual. No se registró la depreciación de este año.',a:asiTxt('Gasto por depreciación (Gas)','Depreciación acumulada (Act-)'),x:'Depreciación del año: 10 % × '+n2(C)+' = '+S(C*0.1)+'. Se acumula en una cuenta correctora (Act-).'}},
    ()=>{const X=U.pick([40000,60000,80000]),p=U.pick([3,5]),e=U.pick([500,800,1000]);return {q:'Cuentas por cobrar S/&nbsp;'+n2(X)+'; la estimación tiene S/&nbsp;'+n2(e)+'. La política es estimar el '+p+' %.',a:asiTxt('Gasto por cobranza dudosa (Gas)','Estimación de cuentas de cobranza dudosa (Act-)'),x:'Requerido '+n2(X*p/100)+' − actual '+n2(e)+' = '+S(X*p/100-e)+'.'}},
    ()=>{const m=U.pick([3000,5000,8000]);return {q:'Un cliente paga S/&nbsp;'+n2(m)+' de una factura que se provisionó como cobranza dudosa el año pasado (el cobro ya se registró contra Cuentas por cobrar).',a:asiTxt('Estimación de cuentas de cobranza dudosa (Act-)','Ingreso por recupero de cuentas incobrables (Ing)'),x:'Provisionada en otro período: el gasto de ese año ya se cerró, así que se reconoce un ingreso por recupero de '+S(m)+'.'}},
    ()=>{const m=U.pick([2000,2500,4000]);return {q:'Se decide castigar una factura de S/&nbsp;'+n2(m)+' ya provisionada (el cliente quebró).',a:asiTxt('Estimación de cuentas de cobranza dudosa (Act-)','Cuentas por cobrar comerciales (Act)'),x:'El castigo no es gasto (ya se reconoció al estimar): se dan de baja la cuenta y su estimación.'}},
    ()=>{const m=U.pick([4000,7500,10000]);return {q:'En diciembre los clientes pagaron S/&nbsp;'+n2(m)+' por mercadería que recibirán en enero (registrado en Anticipos de clientes).',a:'No corresponde ajuste',x:'La mercadería no se entregó: el ingreso no se ganó y sigue siendo pasivo.'}},
    ()=>({q:'El balance trae un terreno de S/&nbsp;200&nbsp;000 comprado hace tres años. No se ha registrado depreciación.',a:'No corresponde ajuste',x:'Los terrenos no se deprecian.'}),
    ()=>{const K=U.pick([20000,40000,60000]),i=U.pick([1,1.5,2]);return {q:'El 1 de noviembre la empresa hizo un depósito a plazo de S/&nbsp;'+n2(K)+' al '+i+' % mensual, que paga capital e intereses al vencimiento (abril).',a:asiTxt('Intereses por cobrar (Act)','Ingreso por intereses (Ing)'),x:'Ingreso acumulado: '+i+' % × '+n2(K)+' × 2 meses = '+S(K*i/100*2)+'.'}},
    ()=>{const m=U.pick([1000,1500,2000]);return {q:'Un vendedor rindió S/&nbsp;'+n2(m)+' de pasajes y hospedaje (todo aceptado), que es exactamente lo que se le entregó (Entregas a rendir cuenta).',a:asiTxt('Gasto por viáticos (Gas)','Entregas a rendir cuenta (Act)'),x:'Lo rendido y aceptado es gasto; la entrega (activo) se cancela.'}},
    ()=>{const m=U.pick([9000,12000,15000]);return {q:'El 1 de noviembre se cobraron S/&nbsp;'+n2(m)+' por 6 meses de renta y se registraron como Ingresos por alquiler.',a:asiTxt('Ingresos por alquiler (Ing)','Alquiler cobrado por adelantado (Pas)'),x:'Se registró todo como ingreso: hay que sacar lo no ganado (4 meses = '+S(m/6*4)+') y pasarlo al pasivo.'}}
  ];
  const OPC=[asiTxt('Gasto por sueldos (Gas)','Sueldos por pagar (Pas)'),asiTxt('Gasto por seguros (Gas)','Seguro pagado por adelantado (Act)'),asiTxt('Alquiler cobrado por adelantado (Pas)','Ingreso por alquileres (Ing)'),
    asiTxt('Gasto por depreciación (Gas)','Depreciación acumulada (Act-)'),asiTxt('Gasto por cobranza dudosa (Gas)','Estimación de cuentas de cobranza dudosa (Act-)'),
    asiTxt('Estimación de cuentas de cobranza dudosa (Act-)','Ingreso por recupero de cuentas incobrables (Ing)'),asiTxt('Estimación de cuentas de cobranza dudosa (Act-)','Cuentas por cobrar comerciales (Act)'),
    'No corresponde ajuste',asiTxt('Intereses por cobrar (Act)','Ingreso por intereses (Ing)'),asiTxt('Gasto por viáticos (Gas)','Entregas a rendir cuenta (Act)'),
    asiTxt('Ingresos por alquiler (Ing)','Alquiler cobrado por adelantado (Pas)'),asiTxt('Gasto por cobranza dudosa (Gas)','Cuentas por cobrar comerciales (Act)'),asiTxt('Gasto por seguros (Gas)','Efectivo (Act)')];
  SB.widget('aj-quiz',body=>{
    U.quiz(body,()=>{
      const c=U.pick(CASOS)(); const otras=U.shuffle(OPC.filter(o=>o!==c.a)).slice(0,3); const ops=U.shuffle([c.a].concat(otras));
      return {q:c.q+'<br><b>¿Qué ajuste corresponde al 31 de diciembre?</b>',options:ops,answer:ops.indexOf(c.a),explain:c.x};
    });
  });

  SB.widget('aj-quiz-monto',body=>{
    U.quiz(body,()=>{
      const t=U.pick(['seg','dep','cv','cd']); let q,ok,mal,x;
      if(t==='seg'){ const n=U.pick([12,24]), M=n*U.pick([500,750,1000,1200]), pago=U.rnd(2,8), vig=pago+U.rnd(1,3), d=13-vig, men=M/n;
        q='El 1 de '+MES_L[pago-1]+' se pagaron S/&nbsp;'+n2(M)+' por un seguro de '+n+' meses que entra en vigencia el 1 de '+MES_L[vig-1]+'. ¿Gasto por seguros del año?';
        ok=men*d; mal=[men*(13-pago),M/12*d,M-men*d]; x='Mensual '+n2(men)+' × '+d+' meses (de '+MES_L[vig-1]+' a diciembre) = '+S(ok)+'. Contar desde el pago ('+(13-pago)+' meses) es la trampa.'; }
      else if(t==='dep'){ const C=U.pick([40000,60000,80000,120000]), VR=C*U.pick([0.1,0.2]), V=U.pick([4,5,8,10]), m=U.rnd(2,10), ms=13-m;
        q='Equipo de S/&nbsp;'+n2(C)+', valor residual S/&nbsp;'+n2(VR)+', vida útil '+V+' años, comprado el 1 de '+MES_L[m-1]+'. ¿Depreciación del primer año?';
        ok=(C-VR)/V*ms/12; mal=[C/V*ms/12,(C-VR)/V,(C-VR)/V*(ms-1)/12]; x='('+n2(C)+' − '+n2(VR)+') ÷ '+V+' × '+ms+'/12 = '+S(ok)+'.'; }
      else if(t==='cv'){ const II=U.pick([20000,30000,45000]), Co=U.pick([100000,150000,200000]), F=U.pick([3000,5000,8000]), D=U.pick([2000,4000,6000]), IF=U.pick([18000,25000,40000]);
        q='Inventario inicial '+n2(II)+'; compras '+n2(Co)+'; fletes sobre compras '+n2(F)+'; devoluciones sobre compras '+n2(D)+'; inventario físico final '+n2(IF)+'. ¿Costo de ventas?';
        ok=II+Co+F-D-IF; mal=[II+Co+F+D-IF,Co+F-D,II+Co-D-IF]; x=n2(II)+' + '+n2(Co)+' + '+n2(F)+' − '+n2(D)+' − '+n2(IF)+' = '+S(ok)+'.'; }
      else { const X=U.pick([60000,80000,120000]), p=U.pick([3,4,5]), e=U.pick([-600,-300,800,1200]);
        q='Cuentas por cobrar S/&nbsp;'+n2(X)+'. La estimación tiene saldo '+(e<0?'deudor':'acreedor')+' de S/&nbsp;'+n2(Math.abs(e))+'. Política: '+p+' %. ¿Monto del ajuste (gasto)?';
        ok=X*p/100-e; mal=[X*p/100,X*p/100+e,X*p/100*2]; x='Requerido '+n2(X*p/100)+(e<0?' + '+n2(-e)+' (había saldo deudor)':' − '+n2(e)+' (ya había)')+' = '+S(ok)+'.'; }
      ok=r2(ok); let opts=[ok]; mal.map(r2).forEach(m=>{if(m>0&&opts.every(o=>Math.abs(o-m)>0.5)) opts.push(m)});
      while(opts.length<4){const m=r2(ok*U.pick([0.5,1.25,1.5,0.75])); if(opts.every(o=>Math.abs(o-m)>0.5)) opts.push(m)}
      opts=U.shuffle(opts.slice(0,4));
      return {q,options:opts.map(S),answer:opts.indexOf(ok),explain:x};
    });
  });

  /* ======================= BALANCE CONSTRUCTIVO ======================= */
  SB.widget('bk-final',body=>{
    const out=h('div','iw-out'), tb=h('div','iw-scroll');
    U.controls(body,[
      {k:'I',label:'ingresos',min:50000,max:500000,step:5000,value:121200,c:'green',fmt:v=>S(v)},
      {k:'G',label:'gastos',min:50000,max:500000,step:5000,value:69100,c:'magenta',fmt:v=>S(v)},
      {k:'t',type:'seg',label:'Tasa de IR:',options:[['29.5','29.5 %'],['30','30 %']],value:'30'},
      {k:'K',label:'capital',min:20000,max:400000,step:5000,value:105000,c:'purple',fmt:v=>S(v)},
      {k:'R',label:'reserva previa',min:0,max:80000,step:1000,value:0,c:'purple',fmt:v=>S(v)},
      {k:'d',label:'dividendos',min:0,max:50,step:5,value:10,c:'orange',fmt:v=>v+' %'}],v=>{
      const uai=r2(v.I-v.G), tasa=+v.t/100, ir=uai>0?r2(uai*tasa):0, un=r2(uai-ir);
      const tope=r2(Math.max(0,0.2*v.K-v.R)), res=un>0?r2(Math.min(un*0.1,tope)):0, div=un>0?r2(un*v.d/100):0, ra=r2(un-div-res);
      const c=x=>x?n2(x):'';
      const row=(t,a)=>'<tr><th>'+t+'</th>'+a.map(x=>'<td>'+c(x)+'</td>').join('')+'</tr>';
      tb.innerHTML='<table class="iw-tbl u4-ws"><tr><th></th><th>ER debe</th><th>ER haber</th><th>RA debe</th><th>RA haber</th><th>ESF debe</th><th>ESF haber</th></tr>'+
        row('Sumas',[v.G,v.I,0,0,0,0])+(ir?row('Impuesto a la renta',[ir,0,0,0,0,ir]):'')+
        (un>=0?row('Resultado del ejercicio',[un,0,0,un,0,0]):row('Resultado del ejercicio (pérdida)',[0,-un,-un,0,0,0]))+
        (div?row('Dividendos por pagar',[0,0,div,0,0,div]):'')+(res?row('Reserva legal del año',[0,0,res,0,0,res]):'')+
        (ra>=0?row('Saldo de resultados acumulados',[0,0,ra,0,0,ra]):row('Saldo de resultados acumulados (pérdida)',[0,0,0,-ra,-ra,0]))+'</table>';
      out.innerHTML='<div>Utilidad antes de impuestos = '+n2(v.I)+' − '+n2(v.G)+' = <b>'+n2(uai)+'</b>'+(uai<=0?' (pérdida: no hay IR ni reserva)':'')+'.</div>'+
        (ir?'<div class="k-magenta">IR = '+v.t+' % × '+n2(uai)+' = <b>'+n2(ir)+'</b>; utilidad neta = <b>'+n2(un)+'</b>.</div>':'')+
        (un>0?'<div class="k-purple">Reserva legal: 10 % × '+n2(un)+' = '+n2(un*0.1)+'; tope disponible: 20 % × '+n2(v.K)+' − '+n2(v.R)+' = '+n2(tope)+' → <b>'+n2(res)+'</b>'+(res<r2(un*0.1)?' (llegó al tope)':'')+'.</div>':'')+
        '<div class="big">Resultados acumulados del año: '+S(ra)+'</div><div class="k-muted">Cada fila pone la misma cifra en dos columnas (debe en una, haber en otra): por eso las columnas siguen cuadrando.</div>';
    });
    body.append(tb,out);
  });

  const CTAS=[['Efectivo','Act','d'],['Cuentas por cobrar comerciales','Act','d'],['Depreciación acumulada','Act-','a'],['Estimación de cobranza dudosa','Act-','a'],['Mercadería','Act','d'],
    ['Seguro pagado por adelantado','Act','d'],['Sueldos por pagar','Pas','a'],['Alquiler cobrado por adelantado','Pas','a'],['Capital social','Pn','a'],['Reserva legal (la que ya había)','Pn','a'],
    ['Ventas','Ing','a'],['Ingreso por alquileres','Ing','a'],['Devoluciones y rebajas sobre ventas','Ing-','d'],['Costo de ventas','Gas','d'],['Gasto por depreciación','Gas','d'],
    ['Descuentos por pronto pago concedidos','Gas','d'],['Compras (después del ajuste de costo de ventas)','CCV','0'],['Resultados acumulados (saldo inicial)','Pn','a'],['Intereses por pagar','Pas','a'],['Ingreso por recupero de cuentas incobrables','Ing','a']];
  const COLS=['Estado de resultados · debe','Estado de resultados · haber','ESF · debe','ESF · haber','Resultados acumulados · haber','Ninguna: queda en cero'];
  SB.widget('bk-quiz',body=>{
    U.quiz(body,()=>{
      const [c,e,s]=U.pick(CTAS); const m=U.pick([1500,4200,12000,36000]);
      let ans, x;
      if(s==='0'){ans=5;x='Las cuentas CCV se cierran en el ajuste de costo de ventas: su saldo ajustado es cero y no pasan a ningún estado.'}
      else if(c.startsWith('Resultados acumulados')){ans=4;x='El saldo inicial de resultados acumulados va a su propia columna, donde luego se suma la utilidad y se restan dividendos y reserva.'}
      else if(['Ing','Ing-','Gas'].includes(e)){ans=s==='d'?0:1;x=c+' es '+e+': va al estado de resultados, al '+(s==='d'?'debe (saldo deudor)':'haber (saldo acreedor)')+'.'}
      else {ans=s==='d'?2:3;x=c+' es '+e+': va al estado de situación financiera, al '+(s==='d'?'debe (saldo deudor)':'haber (saldo acreedor)')+'.'+(e==='Act-'?' Aunque es «de activo», su saldo es acreedor.':'')}
      return {q:'Saldo ajustado: <b>'+c+'</b> '+el(e)+' — '+(s==='0'?'0':n2(m)+(s==='d'?' deudor':' acreedor'))+'. ¿A qué columna pasa?',options:COLS,answer:ans,explain:x};
    });
  });

  SB.widget('bk-quiz-ir',body=>{
    U.quiz(body,()=>{
      const I=U.rnd(20,90)*5000, G=r2(I*U.pick([0.55,0.6,0.7,0.8])), t=U.pick([29.5,30]), K=U.pick([50000,100000,200000,500000]), R=Math.max(0,r2(0.2*K-U.pick([0,1000,3000,8000,50000])));
      const uai=I-G, ir=r2(uai*t/100), un=r2(uai-ir), tope=Math.max(0,r2(0.2*K-R)), res=r2(Math.min(un*0.1,tope));
      const ask=U.pick(['ir','un','res']);
      let ok, mal, q, x;
      const base='Estado de resultados: debe '+n2(G)+', haber '+n2(I)+'. IR '+t+' %. Capital '+n2(K)+'; reserva legal acumulada '+n2(R)+'. ';
      if(ask==='ir'){ok=ir;mal=[r2(I*t/100),r2(un*t/100),r2(uai*0.1)];q=base+'¿Impuesto a la renta?';x=t+' % × '+n2(uai)+' = '+S(ir)+' (sobre la utilidad antes de impuestos).'}
      else if(ask==='un'){ok=un;mal=[uai,r2(un-un*0.1),r2(I-ir)];q=base+'¿Utilidad neta?';x=n2(uai)+' − '+n2(ir)+' = '+S(un)+'.'}
      else {ok=res;mal=[r2(un*0.1),r2(uai*0.1),r2(0.2*K)];q=base+'¿Reserva legal del año?';x='10 % × '+n2(un)+' = '+n2(un*0.1)+'; tope disponible 20 % × '+n2(K)+' − '+n2(R)+' = '+n2(tope)+'. Se toma el menor: '+S(res)+'.'}
      let opts=[ok]; mal.forEach(m=>{if(opts.every(o=>Math.abs(o-m)>0.5)) opts.push(m)});
      while(opts.length<4){const m=r2(ok+U.pick([-1,1])*U.rnd(1,9)*1000); if(m>=0&&opts.every(o=>Math.abs(o-m)>0.5)) opts.push(m)}
      opts=U.shuffle(opts);
      return {q,options:opts.map(S),answer:opts.indexOf(ok),explain:x};
    });
  });

  /* ======================= CIERRE ======================= */
  SB.widget('ci-puente',body=>{
    const out=h('div','iw-out'), t=h('div','');
    U.controls(body,[
      {k:'I',label:'ingresos',min:20000,max:300000,step:5000,value:120000,c:'green',fmt:v=>S(v)},
      {k:'G',label:'gastos (sin IR)',min:20000,max:300000,step:5000,value:84000,c:'magenta',fmt:v=>S(v)},
      {k:'t',type:'seg',label:'Tasa de IR:',options:[['29.5','29.5 %'],['30','30 %']],value:'29.5'}],v=>{
      const uai=v.I-v.G, ir=uai>0?r2(uai*v.t/100):0, un=r2(uai-ir);
      const d=['<span><small>(2)</small>'+n2(v.G)+'</span>'], hh=['<span><small>(3)</small>'+n2(v.I)+'</span>'];
      if(ir) d.push('<span><small>(2)</small>'+n2(ir)+'</span>');
      if(un>=0) d.push('<span><small>(4)</small>'+n2(un)+'</span>'); else hh.push('<span><small>(4)</small>'+n2(-un)+'</span>');
      t.innerHTML='<div class="ctas-t"><div class="cta-t"><div class="t-nom">Resultado del ejercicio</div><div class="t-dh"><span>Debe</span><span>Haber</span></div><div class="t-cuerpo"><div class="t-d">'+d.join('')+'</div><div class="t-h">'+hh.join('')+'</div></div><div class="t-saldo"><span>0</span><span></span></div></div>'+
        '<div class="cta-t"><div class="t-nom c-pn">Resultados acumulados</div><div class="t-dh"><span>Debe</span><span>Haber</span></div><div class="t-cuerpo"><div class="t-d">'+(un<0?'<span><small>(4)</small>'+n2(-un)+'</span>':'')+'</div><div class="t-h">'+(un>=0?'<span><small>(4)</small>'+n2(un)+'</span>':'')+'</div></div><div class="t-saldo"><span></span><span></span></div></div></div>';
      out.innerHTML='<div>(1) IR: '+(ir?v.t+' % × '+n2(uai)+' = '+n2(ir):'no hay (pérdida)')+'. (2) Cierre de gastos'+(ir?' con el IR':'')+'. (3) Cierre de ingresos. (4) El saldo pasa a resultados acumulados.</div>'+
        '<div class="big '+(un>=0?'k-green':'k-magenta')+'">'+(un>=0?'Utilidad neta ':'Pérdida ')+S(Math.abs(un))+'</div>'+
        (un>=0?asi([['Resultado del ejercicio','',un,0],['Resultados acumulados','Pn',0,un]],'Por la utilidad del ejercicio.'):asi([['Resultados acumulados','Pn',-un,0],['Resultado del ejercicio','',0,-un]],'Por la pérdida del ejercicio.'))+
        '<div class="k-muted">Después del paso 4, Resultado del ejercicio queda en cero: es una cuenta puente.</div>';
    });
    body.append(t,out);
  });

  SB.widget('ci-orden',body=>{
    const PASOS=[['Impuesto a la renta','Primero se registra el IR: es un gasto más, que hay que cerrar con los demás.'],['Cierre de gastos','Los gastos (con el IR) se cierran contra resultado del ejercicio.'],
      ['Cierre de ingresos','Los ingresos se cierran contra resultado del ejercicio (el curso lo hace después de los gastos).'],['Resultado del ejercicio a resultados acumulados','Recién cuando ingresos y gastos están cerrados se conoce la utilidad neta.'],
      ['Dividendos','Salen de resultados acumulados, que ya tiene la utilidad.'],['Reserva legal','También sale de resultados acumulados (10 % de la utilidad neta, con tope).'],['Cierre de las cuentas de balance','Es el último: necesita los saldos finales de todo, incluidos IR por pagar, dividendos y reserva.']];
    const box=h('div','u4-orden'), fb=h('div','iw-out'), bar=h('div','iw-qbar'), again=h('button','iw-next','Empezar de nuevo');
    again.type='button'; bar.append(again);
    function start(){
      box.textContent=''; let k=0; fb.innerHTML='<div>Toca el paso <b>1</b>.</div>'; const lista=h('ol','u4-orden-ok');
      U.shuffle(PASOS.map((p,i)=>[p,i])).forEach(([p,i])=>{const b=h('button','iw-op',p[0]);b.type='button';
        b.addEventListener('click',()=>{ if(b.disabled) return;
          if(i===k){b.disabled=true;b.classList.add('ok');lista.appendChild(h('li','',p[0]));k++;fb.innerHTML=k<PASOS.length?'<div class="k-green">Bien: '+p[1]+'</div><div>Ahora el paso <b>'+(k+1)+'</b>.</div>':'<div class="big k-green">¡Orden completo!</div><div>'+p[1]+'</div>';}
          else {b.classList.add('no');setTimeout(()=>b.classList.remove('no'),700);fb.innerHTML='<div class="k-magenta">«'+p[0]+'» no va en el paso '+(k+1)+'. '+p[1]+'</div>';}
        });box.appendChild(b)});
      box.appendChild(lista);
    }
    again.addEventListener('click',start); body.append(box,fb,bar); start();
  });

  const CI=[['Ventas','Ing','a'],['Ingreso por alquileres','Ing','a'],['Devoluciones y rebajas sobre ventas','Ing-','d'],['Costo de ventas','Gas','d'],['Gasto por sueldos','Gas','d'],['Gasto por impuesto a la renta','Gas','d'],
    ['Efectivo','Act','d'],['Mercadería','Act','d'],['Depreciación acumulada','Act-','a'],['Estimación de cobranza dudosa','Act-','a'],['Cuentas por pagar comerciales','Pas','a'],['Impuesto a la renta por pagar','Pas','a'],
    ['Capital social','Pn','a'],['Reserva legal','Pn','a'],['Dividendos por pagar','Pas','a']];
  const CIOP=['Debe, en el cierre de ingresos (contra resultado del ejercicio)','Haber, en el cierre de ingresos (contra resultado del ejercicio)','Haber, en el cierre de gastos (contra resultado del ejercicio)','Debe, en el cierre de las cuentas de balance','Haber, en el cierre de las cuentas de balance'];
  SB.widget('ci-quiz',body=>{
    U.quiz(body,()=>{
      const [c,e,s]=U.pick(CI); let ans,x;
      if(e==='Ing'){ans=0;x='Los ingresos tienen saldo acreedor: se cierran cargándolos (debe) contra resultado del ejercicio.'}
      else if(e==='Ing-'){ans=1;x='Las devoluciones sobre ventas tienen saldo deudor (restan a las ventas): en el cierre de ingresos van al haber.'}
      else if(e==='Gas'){ans=2;x='Los gastos tienen saldo deudor: se cierran abonándolos (haber); resultado del ejercicio va al debe.'}
      else if(s==='a'){ans=3;x=c+' tiene saldo acreedor'+(e==='Act-'?' (es correctora de activo)':'')+': en el cierre de balance va al debe.'}
      else {ans=4;x=c+' es activo con saldo deudor: en el cierre de balance va al haber.'}
      return {q:'<b>'+c+'</b> '+el(e)+'. ¿Dónde y de qué lado va en los asientos de cierre?',options:CIOP,answer:ans,explain:x};
    });
  });
})();
