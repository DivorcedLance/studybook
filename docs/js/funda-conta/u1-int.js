/* Elementos interactivos de la Unidad 1 (Fundamentos de Contabilidad): ecuación contable y estado de situación financiera. */
(function(){
  const U=SB.ui, num=U.num, M=U.MINUS;
  const S=v=>'S/\u00a0'+num(v);
  const S2=v=>'S/\u00a0'+num(v,2);
  const sg=v=>v>0?'+'+S(v):v<0?M+S(-v):'sin cambio';
  const r2=v=>Math.round(v*100)/100;
  const EL={A:['act','Act','k-blue','Activo'],P:['pas','Pas','k-orange','Pasivo'],N:['pn','Pn','k-purple','Patrimonio']};
  const chip=k=>'<span class="el '+EL[k][0]+'">'+EL[k][1]+'</span>';
  const ecu=(a,p,n)=>'<div class="ecu"><span class="ecu-b k-blue"><small>Activo</small>'+S(a)+'</span><span>=</span><span class="ecu-b k-orange"><small>Pasivo</small>'+S(p)+'</span><span>+</span><span class="ecu-b k-purple"><small>Patrimonio</small>'+S(n)+'</span></div>';

  /* ======================= ECUACIÓN CONTABLE ======================= */
  /* cuentas de la plantilla: [clave, nombre, elemento] */
  const CTAS=[['ef','Efectivo','A'],['cxc','Cuentas por cobrar comerciales','A'],['mer','Mercadería','A'],
    ['cxp','Cuentas por pagar comerciales','P'],['pre','Préstamo por pagar','P'],['ocp','Otras cuentas por pagar','P'],
    ['cap','Capital social','N'],['ra','Resultados acumulados','N']];
  const NOM=Object.fromEntries(CTAS.map(c=>[c[0],c[1]]));
  /* transacciones: m = monto del deslizador. Las ventas: m es el costo y se vende con 40 % de ganancia sobre el costo */
  const TX={
    aporte:{t:'Aporte de capital en efectivo',f:m=>[[['ef',m],['cap',m]]],why:'Entra efectivo (activo) y los dueños tienen más derechos sobre la empresa (capital, patrimonio): los dos lados suben lo mismo.'},
    comcont:{t:'Compra de mercadería al contado',f:m=>[[['mer',m],['ef',-m]]],why:'Un activo cambia por otro: sube Mercadería y baja Efectivo. El total del activo no cambia.'},
    comcred:{t:'Compra de mercadería al crédito',f:m=>[[['mer',m],['cxp',m]]],why:'Sube un activo (Mercadería) y nace una deuda con el proveedor (Cuentas por pagar comerciales, pasivo).'},
    prest:{t:'Préstamo bancario recibido',f:m=>[[['ef',m],['pre',m]]],why:'Entra efectivo, pero se le debe al banco: sube el activo y sube el pasivo. Un préstamo no es ingreso.'},
    vcont:{t:'Venta al contado (con su costo)',f:m=>[[['ef',1.4*m],['ra',1.4*m]],[['mer',-m],['ra',-m]]],why:'Son dos filas: la venta (+Efectivo y +Resultados acumulados por el ingreso) y el costo de ventas (−Mercadería y −Resultados acumulados por el gasto). La ganancia queda en el patrimonio.'},
    vcred:{t:'Venta al crédito (con su costo)',f:m=>[[['cxc',1.4*m],['ra',1.4*m]],[['mer',-m],['ra',-m]]],why:'Igual que al contado, pero en vez de efectivo nace un derecho de cobro (Cuentas por cobrar comerciales). El ingreso se reconoce al vender, aunque no se haya cobrado (devengado).'},
    cobro:{t:'Cobro a clientes',f:m=>[[['ef',m],['cxc',-m]]],why:'Un activo cambia por otro: el derecho de cobro se convierte en efectivo. No es un ingreso nuevo: la venta ya se registró.'},
    pago:{t:'Pago a proveedores',f:m=>[[['cxp',-m],['ef',-m]]],why:'Sale efectivo y se cancela la deuda: baja el activo y baja el pasivo. No es un gasto.'},
    sueldo:{t:'Pago de sueldos del mes',f:m=>[[['ef',-m],['ra',-m]]],why:'Sale efectivo y es un gasto del periodo: baja el activo y baja el patrimonio (Resultados acumulados).'},
    deveng:{t:'Gasto del mes pendiente de pago (recibo de luz)',f:m=>[[['ocp',m],['ra',-m]]],why:'El gasto se reconoce cuando se consume (devengado), aunque se pague el mes siguiente: sube una deuda (Otras cuentas por pagar) y baja el patrimonio. El activo no cambia.'}
  };
  SB.widget('ec-ecuacion',body=>{
    const out=U.h('div','iw-out'), tb=U.h('div','iw-scroll'), hist=U.h('div','k-muted');
    let sal={}, last={}, log=[], sel={};
    const reset=()=>{sal=Object.fromEntries(CTAS.map(c=>[c[0],0]));last={};log=[]};
    reset();
    const tot=k=>CTAS.filter(c=>c[2]===k).reduce((s,c)=>s+sal[c[0]],0);
    function draw(msg){
      const col=k=>CTAS.filter(c=>c[2]===k).map(c=>{const d=last[c[0]];
        return '<tr'+(d?' class="hl"':'')+'><td style="text-align:left;white-space:normal">'+c[1]+'</td><td class="'+EL[k][2]+'" style="text-align:right">'+S(sal[c[0]])+(d?' <small>('+sg(d)+')</small>':'')+'</td></tr>'}).join('');
      tb.innerHTML='<table class="iw-tbl" style="min-width:min(100%,420px)"><tr><th colspan="2" class="k-blue">Activo</th></tr>'+col('A')+
        '<tr><th colspan="2" class="k-orange">Pasivo</th></tr>'+col('P')+'<tr><th colspan="2" class="k-purple">Patrimonio</th></tr>'+col('N')+'</table>';
      const a=tot('A'),p=tot('P'),n=tot('N');
      out.innerHTML=ecu(a,p,n)+(msg||'')+'<div class="k-muted">Comprobación: '+S(a)+' = '+S(p)+' + '+S(n)+(Math.abs(a-p-n)<0.005?' ✓':' ✗')+'</div>';
      hist.innerHTML=log.length?'<b>Registradas ('+log.length+'):</b> '+(log.length>6?'… ':'')+log.map((x,i)=>(i+1)+'. '+x).slice(-6).join(' · '):'Aún no hay transacciones: empieza con un aporte de capital.';
    }
    const ctl=U.controls(body,[
      {k:'tx',type:'seg',label:'Transacción:',options:Object.entries(TX).map(([k,v])=>[k,v.t]),value:'aporte'},
      {k:'m',label:'monto',min:1000,max:50000,step:1000,value:10000,c:'blue',fmt:v=>S(v)}],v=>{sel=v;
      const T=TX[v.tx], rows=T.f(v.m);
      const prev='<div><b>Se registraría:</b> '+rows.map(r=>r.map(([k,d])=>NOM[k]+' '+sg(d)).join('; ')).join(' &nbsp;|&nbsp; ')+'</div>'+
        ((v.tx==='vcont'||v.tx==='vcred')?'<div class="k-muted">El monto es el costo de la mercadería; el precio de venta es '+S(1.4*v.m)+' (ganancia de 40 % sobre el costo).</div>':'');
      draw(prev)});
    const bar=U.h('div','iw-qbar');
    const go=U.h('button','iw-next','Registrar transacción'); go.type='button';
    const rs=U.h('button','iw-next','Empezar de nuevo'); rs.type='button';
    bar.append(go,rs);
    go.addEventListener('click',()=>{
      const T=TX[sel.tx], rows=T.f(sel.m), nx={...sal};
      rows.forEach(r=>r.forEach(([k,d])=>nx[k]+=d));
      const neg=CTAS.filter(c=>c[0]!=='ra'&&nx[c[0]]<-0.005);
      if(neg.length){ draw('<div class="msg bad">No se puede: '+neg.map(c=>NOM[c[0]]).join(' y ')+' quedaría en negativo. '+
        (neg.some(c=>c[0]==='ef')?'Primero consigue efectivo (aporte, préstamo, venta o cobro).':neg.some(c=>c[0]==='mer')?'Primero compra mercadería: no se puede vender lo que no se tiene.':'No hay saldo suficiente para eso; baja el monto.')+'</div>'); return }
      last={}; rows.forEach(r=>r.forEach(([k,d])=>last[k]=(last[k]||0)+d));
      sal=nx; log.push(T.t.replace(/ \(.*\)/,'')+' '+S(sel.m));
      const dA=CTAS.filter(c=>c[2]==='A').reduce((s,c)=>s+(last[c[0]]||0),0), dP=CTAS.filter(c=>c[2]==='P').reduce((s,c)=>s+(last[c[0]]||0),0), dN=CTAS.filter(c=>c[2]==='N').reduce((s,c)=>s+(last[c[0]]||0),0);
      draw('<div class="msg ok">'+T.t+': activo '+sg(dA)+', pasivo '+sg(dP)+', patrimonio '+sg(dN)+'.</div><div>'+T.why+'</div><div class="k-muted">Cada transacción mueve al menos dos cuentas (partida doble) y el cambio del activo es igual al cambio del pasivo más el del patrimonio: por eso la ecuación siempre cuadra.</div>');
    });
    rs.addEventListener('click',()=>{reset();ctl.set('tx',sel.tx)});
    body.append(bar,out,tb,hist);
    draw();
  });

  /* práctica: ¿cómo cambia la ecuación? */
  const efx=(d)=>(d[0]===0&&d[1]===0&&d[2]===0)?'Activo, pasivo y patrimonio sin cambio (solo cambia la composición del activo)':
    '<span class="k-blue">Activo '+sg(d[0])+'</span>; <span class="k-orange">Pasivo '+sg(d[1])+'</span>; <span class="k-purple">Patrimonio '+sg(d[2])+'</span>';
  const QX=[
    m=>({t:'Los accionistas aportan '+S(m)+' en efectivo para constituir la empresa.',d:[m,0,m],w:[[m,m,0],[0,0,0],[m,0,-m]],ex:'Sube Efectivo (activo) y sube Capital social (patrimonio). Los aportes de los dueños son patrimonio, no pasivo.'}),
    m=>({t:'Los socios aportan mercadería valorizada en '+S(m)+'.',d:[m,0,m],w:[[0,0,0],[m,m,0],[0,0,m]],ex:'Sube Mercadería (activo) y sube Capital social (patrimonio). El aporte puede ser en efectivo o en bienes.'}),
    m=>({t:'Se compra mercadería por '+S(m)+' al contado.',d:[0,0,0],w:[[m,m,0],[-m,0,-m],[m,0,m]],ex:'Sube Mercadería y baja Efectivo por lo mismo: el total del activo no cambia. Comprar mercadería no es un gasto.'}),
    m=>({t:'Se compra mercadería por '+S(m)+' al crédito.',d:[m,m,0],w:[[0,0,0],[m,0,m],[-m,-m,0]],ex:'Sube Mercadería (activo) y sube Cuentas por pagar comerciales (pasivo).'}),
    m=>({t:'Se compran muebles por '+S(m)+' al crédito.',d:[m,m,0],w:[[0,0,0],[m,0,m],[m,0,-m]],ex:'Sube Muebles y enseres (activo) y sube <b>Otras cuentas por pagar</b> (pasivo): no es comercial porque no es compra de mercadería.'}),
    m=>({t:'El banco otorga un préstamo de '+S(m)+'.',d:[m,m,0],w:[[m,0,m],[0,0,0],[0,m,-m]],ex:'Sube Efectivo y sube Préstamo por pagar. Un préstamo no es ingreso: hay que devolverlo.'}),
    m=>({t:'Se vende al contado en '+S(1.4*m)+' mercadería que costó '+S(m)+'.',d:[0.4*m,0,0.4*m],w:[[1.4*m,0,1.4*m],[1.4*m,1.4*m,0],[0,0,0]],ex:'Venta: Efectivo +'+S(1.4*m)+' y Resultados acumulados +'+S(1.4*m)+'. Costo: Mercadería '+M+S(m)+' y Resultados acumulados '+M+S(m)+'. Neto: activo y patrimonio +'+S(0.4*m)+' (la ganancia). Olvidar el costo es el error típico.'}),
    m=>({t:'Se vende al crédito en '+S(1.4*m)+' mercadería que costó '+S(m)+'.',d:[0.4*m,0,0.4*m],w:[[1.4*m,0,1.4*m],[0,0,0],[1.4*m,1.4*m,0]],ex:'Venta: Cuentas por cobrar +'+S(1.4*m)+' y Resultados acumulados +'+S(1.4*m)+'. Costo: Mercadería '+M+S(m)+' y Resultados acumulados '+M+S(m)+'. Neto: +'+S(0.4*m)+' en activo y patrimonio.'}),
    m=>({t:'Se cobran '+S(m)+' a clientes por ventas al crédito del mes pasado.',d:[0,0,0],w:[[m,0,m],[m,m,0],[-m,0,-m]],ex:'Sube Efectivo y baja Cuentas por cobrar: cambia la composición del activo. El ingreso se reconoció al vender, no al cobrar.'}),
    m=>({t:'Se pagan '+S(m)+' a proveedores.',d:[-m,-m,0],w:[[-m,0,-m],[0,0,0],[0,-m,m]],ex:'Baja Efectivo y baja Cuentas por pagar comerciales. Pagar una deuda no es gasto.'}),
    m=>({t:'Se pagan sueldos del mes por '+S(m)+'.',d:[-m,0,-m],w:[[-m,-m,0],[0,0,0],[0,m,-m]],ex:'Baja Efectivo y es un gasto del periodo: baja Resultados acumulados (patrimonio).'}),
    m=>({t:'Llega el recibo de luz del mes por '+S(m)+'; se pagará el mes siguiente.',d:[0,m,-m],w:[[0,0,0],[-m,0,-m],[m,m,0]],ex:'Principio de devengado: el gasto es de este mes. Sube Otras cuentas por pagar (pasivo) y baja Resultados acumulados (patrimonio).'}),
    m=>({t:'Se entrega '+S(m)+' al gerente para un viaje de negocios; rendirá cuentas a su regreso.',d:[0,0,0],w:[[-m,0,-m],[-m,-m,0],[m,0,m]],ex:'Baja Efectivo y sube Entregas a rendir cuentas (activo): todavía no es gasto, el gasto se reconoce cuando presenta los comprobantes.'}),
    m=>({t:'Se paga por adelantado un seguro anual de '+S(m)+'.',d:[0,0,0],w:[[-m,0,-m],[m,m,0],[-m,-m,0]],ex:'Baja Efectivo y sube Seguro pagado por adelantado (activo). Se vuelve gasto mes a mes, conforme pasa el tiempo.'}),
    m=>({t:'Un cliente adelanta '+S(m)+' por un pedido que se entregará el próximo mes.',d:[m,m,0],w:[[m,0,m],[0,0,0],[m,-m,2*m]],ex:'Sube Efectivo y sube Anticipo de clientes (pasivo): la empresa le debe la mercadería. Todavía no hay venta.'}),
    m=>({t:'Se registra la depreciación del mes: '+S(m)+'.',d:[-m,0,-m],w:[[0,0,0],[-m,-m,0],[m,0,-m]],ex:'Sube la Depreciación acumulada (activo negativo, el activo neto baja) y baja Resultados acumulados por el gasto. No sale efectivo.'}),
    m=>({t:'Se paga una cuota del préstamo bancario por '+S(m)+' (sin intereses).',d:[-m,-m,0],w:[[-m,0,-m],[0,0,0],[0,-m,m]],ex:'Baja Efectivo y baja Préstamo por pagar. La cuota (amortización) no es gasto; solo los intereses serían gasto.'})
  ];
  const key=d=>d.map(x=>r2(x)).join('|');
  SB.widget('ec-quiz',body=>{
    U.quiz(body,()=>{
      const m=U.pick([2,3,4,5,6,8,10,12,15,20,25,30])*1000, g=U.pick(QX)(m);
      const seen=new Set([key(g.d)]), ops=[g.d];
      g.w.forEach(w=>{if(!seen.has(key(w))&&ops.length<4){seen.add(key(w));ops.push(w)}});
      const extra=[[m,m,0],[-m,0,-m],[0,0,0],[m,0,m],[0,m,-m]];
      for(const w of extra){ if(ops.length>=4) break; if(!seen.has(key(w))){seen.add(key(w));ops.push(w)} }
      const sh=U.shuffle(ops.map((d,i)=>({d,ok:i===0})));
      return {q:'<b>'+g.t+'</b><br>¿Cómo cambia la ecuación contable?',options:sh.map(o=>efx(o.d)),answer:sh.findIndex(o=>o.ok),
        explain:g.ex+' Resultado: '+efx(g.d)+'.'};
    });
  });

  /* práctica: elemento de cada cuenta (PD1 y Presentación 1) */
  const ELEM=['Activo','Pasivo','Patrimonio','Ingreso','Gasto'];
  const CEL=[
    ['Ventas netas',3,'Es lo que se gana al vender: ingreso.'],
    ['Maquinaria y equipos',0,'Bien de la empresa que se usa por varios años: activo (no corriente).'],
    ['Depreciación acumulada de vehículos',0,'Es un <b>activo negativo</b>: acompaña al vehículo y resta de su costo. No es gasto ni pasivo.'],
    ['Depreciación de vehículos',4,'Es el gasto del periodo por el desgaste. Ojo: la depreciación <b>acumulada</b> es otra cuenta (activo negativo).'],
    ['Inversiones de corto plazo',0,'Acciones o valores que se venderán pronto: activo corriente.'],
    ['Servicios contratados por anticipado',0,'Se pagó antes de recibir el servicio: es un derecho, activo.'],
    ['Remuneraciones por pagar',1,'Sueldos que se deben a los trabajadores: pasivo.'],
    ['Cuentas por pagar comerciales',1,'Deuda con proveedores de mercadería: pasivo.'],
    ['Cuentas por cobrar diversas',0,'Derecho de cobro que no viene de ventas: activo.'],
    ['Sueldos y salarios',4,'Es el gasto por el trabajo del periodo. Si no se pagó, además hay «Sueldos por pagar» (pasivo).'],
    ['Sueldos por pagar',1,'Lo que se debe a los trabajadores: pasivo.'],
    ['Reserva legal',2,'Parte de las utilidades que la ley obliga a retener: patrimonio.'],
    ['Reserva facultativa',2,'Utilidades retenidas por decisión de los accionistas: patrimonio.'],
    ['Capital social',2,'Aportes de los socios: patrimonio.'],
    ['Cuentas por cobrar comerciales',0,'Lo que deben los clientes por ventas al crédito: activo.'],
    ['Alquiler pagado por adelantado',0,'Se pagó antes de usar el local: derecho a usarlo, activo. Se vuelve gasto mes a mes.'],
    ['Alquileres',4,'Gasto del periodo por usar un local. No confundir con «Alquiler pagado por adelantado» (activo).'],
    ['Anticipo de clientes',1,'El cliente pagó antes de recibir la mercadería: la empresa le debe, pasivo.'],
    ['Anticipo a proveedores',0,'La empresa pagó antes de recibir la mercadería: derecho, activo.'],
    ['Venta de servicios (prestación de servicios)',3,'Ingreso por los servicios prestados.'],
    ['Préstamo por pagar de corto plazo',1,'Deuda con el banco que vence en 12 meses o menos: pasivo corriente.'],
    ['Publicidad pagada por adelantado',0,'Pago anticipado: activo.'],
    ['Publicidad',4,'Gasto de publicidad del periodo.'],
    ['Tributos por pagar',1,'Impuestos que se deben al Estado: pasivo.'],
    ['Terrenos',0,'Activo no corriente; el terreno no se deprecia.'],
    ['Amortización de marca',4,'Gasto del periodo por el uso del intangible (la depreciación de los intangibles se llama amortización).'],
    ['Amortización acumulada de derecho de marca',0,'Activo negativo que resta del intangible.'],
    ['Cuentas por cobrar al personal y accionistas',0,'Préstamos o saldos que deben los trabajadores o socios: activo.'],
    ['Luz, agua y teléfono (LAT)',4,'Gasto de servicios del periodo.'],
    ['Intereses por pagar',1,'Intereses devengados que aún no se pagan: pasivo.'],
    ['Resultados acumulados',2,'Utilidades (o pérdidas) que se han ido acumulando: patrimonio.'],
    ['Mercadería',0,'Lo que se compra para vender: activo corriente (realizable).'],
    ['Derechos de marca',0,'Intangible: activo no corriente.'],
    ['Entregas a rendir cuentas',0,'Dinero entregado a un trabajador que debe sustentarlo: activo hasta que rinda cuentas.'],
    ['Estimación de cuentas de cobranza dudosa',0,'Activo negativo: resta de las cuentas por cobrar lo que probablemente no se cobrará.'],
    ['Sobregiro bancario',1,'Saldo negativo del banco: se le debe al banco, pasivo corriente.'],
    ['Ingresos financieros (intereses ganados)',3,'Ingreso, aunque no venga de vender mercadería.'],
    ['Costo de ventas',4,'Es el costo de la mercadería vendida: un gasto que reduce la utilidad.']
  ];
  SB.widget('ec-elem',body=>{
    let bag=[];
    U.quiz(body,()=>{
      if(!bag.length) bag=U.shuffle(CEL.map((_,i)=>i));
      const [c,e,ex]=CEL[bag.pop()];
      return {q:'¿A qué elemento pertenece la cuenta <b>'+c+'</b>?',options:ELEM,answer:e,explain:'<b>'+ELEM[e]+'.</b> '+ex};
    });
  });

  /* ======================= ESTADO DE SITUACIÓN FINANCIERA ======================= */
  const CLS=['Activo corriente','Activo no corriente','Pasivo corriente','Pasivo no corriente','Patrimonio neto'];
  const CCL=[
    ['Efectivo',0,'Disponible de inmediato.'],
    ['Sobregiro bancario',2,'Si el banco queda en negativo, ese saldo se reclasifica como deuda con el banco: pasivo corriente.'],
    ['Inversiones en valores de corto plazo',0,'Se compraron para venderlas pronto (especular): activo corriente.'],
    ['Inversiones en valores de largo plazo',1,'Acciones que se mantendrán más de 12 meses (por ejemplo, para influir en otra empresa): activo no corriente.'],
    ['Cuentas por cobrar comerciales',0,'Se cobrarán en los próximos 12 meses: activo corriente (exigible).'],
    ['Estimación de cuentas de cobranza dudosa',0,'Activo negativo que va justo debajo de las cuentas por cobrar comerciales, en el activo corriente.'],
    ['Entregas a rendir cuentas',0,'Activo corriente (exigible): el trabajador rendirá cuentas pronto.'],
    ['Cuentas por cobrar al personal',0,'Activo corriente (exigible).'],
    ['Anticipo a proveedores',0,'Activo corriente: se convertirá en mercadería pronto.'],
    ['Mercadería',0,'Activo corriente (realizable).'],
    ['Mercadería en tránsito',0,'Ya es de la empresa aunque no haya llegado: activo corriente (realizable).'],
    ['Alquileres pagados por adelantado de corto plazo',0,'La parte que se usará en los próximos 12 meses: activo corriente.'],
    ['Alquileres pagados por adelantado de largo plazo',1,'La parte que se usará después de 12 meses: activo no corriente.'],
    ['Seguro pagado por adelantado de largo plazo',1,'Parte del seguro que cubre más allá de los próximos 12 meses: activo no corriente.'],
    ['Terrenos',1,'Activo fijo tangible: no corriente.'],
    ['Inmuebles',1,'Activo fijo tangible: no corriente.'],
    ['Depreciación acumulada de inmuebles',1,'Activo negativo que va debajo de Inmuebles, en el activo no corriente.'],
    ['Derecho de marca',1,'Intangible: activo no corriente.'],
    ['Amortización acumulada de derecho de marca',1,'Activo negativo que va debajo del intangible.'],
    ['Vehículos',1,'Activo fijo tangible: no corriente.'],
    ['Tributos por pagar',2,'Se pagan dentro del año (el impuesto a la renta se paga en marzo del año siguiente): pasivo corriente.'],
    ['Sueldos por pagar',2,'Se pagan al mes siguiente: pasivo corriente.'],
    ['Cuentas por pagar comerciales',2,'Deuda con proveedores a menos de 12 meses: pasivo corriente (salvo que el enunciado diga que una parte es de largo plazo).'],
    ['Anticipo de clientes',2,'Se cumplirá entregando mercadería pronto: pasivo corriente.'],
    ['Préstamo por pagar de corto plazo',2,'Vence en los próximos 12 meses: pasivo corriente.'],
    ['Préstamo por pagar de largo plazo',3,'Vence después de 12 meses: pasivo no corriente. Ojo: la parte que vence en los próximos 12 meses se reclasifica al corriente.'],
    ['Bonos por pagar',3,'Deuda de largo plazo: pasivo no corriente.'],
    ['Otras cuentas por pagar (compra de una máquina, a 30 días)',2,'Vence en menos de 12 meses: pasivo corriente.'],
    ['Intereses por pagar de un préstamo que se paga en 2029',3,'Si se pagan junto con el préstamo dentro de más de 12 meses, son pasivo no corriente.'],
    ['Alquileres cobrados por adelantado (próximos 6 meses)',2,'La empresa debe el uso del local: pasivo; como se cumple en menos de 12 meses, corriente.'],
    ['Dividendos por pagar',2,'Se pagan pronto a los accionistas: pasivo corriente.'],
    ['Capital social',4,'Aportes de los socios.'],
    ['Reserva legal',4,'Utilidades retenidas por mandato de la ley.'],
    ['Reserva facultativa',4,'Utilidades retenidas por decisión de los socios.'],
    ['Resultados acumulados (utilidades retenidas)',4,'Utilidades acumuladas de este y de otros ejercicios.']
  ];
  SB.widget('esf-clasif',body=>{
    let bag=[];
    U.quiz(body,()=>{
      if(!bag.length) bag=U.shuffle(CCL.map((_,i)=>i));
      const [c,e,ex]=CCL[bag.pop()];
      return {q:'¿Dónde va <b>'+c+'</b> en el estado de situación financiera?',options:CLS,answer:e,
        explain:'<b>'+CLS[e]+'.</b> '+ex+' <span class="k-muted">Criterio: corriente = se cobra, se usa o se paga en 12 meses o menos; no corriente = más de 12 meses.</span>'};
    });
  });

  /* depreciación acumulada (línea recta, por meses) */
  const MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
  SB.widget('esf-dep',body=>{
    const out=U.h('div','iw-out'), tb=U.h('div','iw-scroll');
    U.controls(body,[
      {k:'modo',type:'seg',label:'Dato de la vida útil:',options:[['n','Vida útil en años'],['t','Tasa anual']],value:'n'},
      {k:'C',label:'costo',min:1000,max:300000,step:1000,value:120000,c:'blue',fmt:v=>S(v)},
      {k:'R',label:'rescate (% del costo)',min:0,max:30,step:5,value:10,c:'blue',fmt:v=>v+' %'},
      {k:'n',label:'años o tasa %',min:2,max:40,step:1,value:25,c:'magenta',fmt:v=>String(v)},
      {k:'mes',label:'mes de compra',min:1,max:12,step:1,value:5,c:'green',fmt:v=>MES[v-1]},
      {k:'ya',label:'año de compra',min:2015,max:2026,step:1,value:2019,c:'green',fmt:v=>String(v)},
      {k:'yc',label:'cierre al 31/12 de',min:2015,max:2027,step:1,value:2024,c:'orange',fmt:v=>String(v)}],v=>{
      const C=v.C, R=C*v.R/100, base=C-R, n=v.modo==='n'?v.n:100/v.n;
      const tasa=v.modo==='n'?'vida útil '+v.n+' años (tasa '+num(100/v.n)+' % anual)':'tasa '+num(v.n)+' % anual (vida útil '+num(100/v.n)+' años)';
      const anual=base/n, mens=anual/12;
      if(v.yc<v.ya){ out.innerHTML='<div class="msg warn">El cierre no puede ser antes de la compra: mueve el año de cierre.</div>'; tb.innerHTML=''; return }
      const meses=(v.yc-v.ya)*12+(12-v.mes+1);
      let acum=0, rows='';
      for(let y=v.ya;y<=v.yc;y++){
        const m=y===v.ya?12-v.mes+1:12, g=Math.min(mens*m,base-acum); acum+=g;
        rows+='<tr'+(y===v.yc?' class="hl"':'')+'><td>'+y+'</td><td>'+m+'</td><td class="k-magenta">'+num(g,2)+'</td><td class="k-blue">'+num(acum,2)+'</td><td>'+num(C-acum,2)+'</td></tr>';
      }
      tb.innerHTML='<table class="iw-tbl"><tr><th>Año</th><th>Meses</th><th class="k-magenta">Gasto del año</th><th class="k-blue">Dep. acumulada</th><th>Valor neto</th></tr>'+rows+'</table>';
      out.innerHTML='<div>Valor de rescate: '+v.R+' % de '+S(C)+' = '+S2(R)+'. Valor depreciable: '+S(C)+' '+M+' '+S2(R)+' = <b>'+S2(base)+'</b> ('+tasa+').</div>'+
        '<div class="big">Gasto anual = '+S2(base)+' ÷ '+num(n,2)+' = <b class="k-magenta">'+S2(anual)+'</b> · mensual = <b class="k-magenta">'+S2(mens)+'</b></div>'+
        '<div>Meses desde el 1 de '+MES[v.mes-1]+' de '+v.ya+' hasta el 31 de diciembre de '+v.yc+': '+(12-v.mes+1)+(v.yc>v.ya?' + 12 × '+(v.yc-v.ya):'')+' = <b>'+meses+'</b>.</div>'+
        '<div class="big">Depreciación acumulada = '+S2(mens)+' × '+meses+(mens*meses>base+0.005?' → tope '+S2(base):'')+' = <b class="k-blue">'+S2(acum)+'</b></div>'+
        '<div>En el ESF: '+S(C)+' y debajo ('+num(acum,2)+') como activo negativo; valor neto en libros '+S2(C-acum)+'.</div>'+
        '<div class="k-muted">Si se compra el día 1, ese mes cuenta completo (así lo hacen los solucionarios). La depreciación acumulada nunca pasa del valor depreciable; el terreno no se deprecia.</div>';
    });
    body.append(out,tb);
  });

  /* práctica: impuesto a la renta y reserva legal */
  SB.widget('esf-irrl',body=>{
    U.quiz(body,()=>{
      const t=U.pick([29.5,30]), UAI=U.rnd(40,400)*1000, cap=U.rnd(4,24)*25000, tope=0.2*cap;
      const ir=r2(UAI*t/100), un=r2(UAI-ir), rl10=r2(un*0.1);
      const cerca=Math.random()<0.45;
      let res0=cerca?Math.max(0,r2(tope-U.rnd(1,9)/10*rl10)):r2(U.rnd(0,Math.floor(tope*0.6/1000))*1000);
      res0=Math.round(res0/100)*100; if(res0>tope) res0=tope;
      const falta=r2(tope-res0), rl=r2(Math.min(rl10,falta)), ra0=U.rnd(10,250)*1000, raf=r2(ra0+un-rl);
      const tipo=U.pick(['ir','rl','rl','ra']);
      const dat='Utilidad antes de impuestos: '+S(UAI)+'. Tasa del impuesto a la renta: '+num(t,1)+' %. Capital social: '+S(cap)+'. Reserva legal al inicio: '+S(res0)+'. Resultados acumulados al inicio: '+S(ra0)+'. La reserva legal es el 10 % de la utilidad neta, hasta que la reserva llegue al 20 % del capital.';
      const pasos='Impuesto = '+S(UAI)+' × '+num(t,1)+' % = '+S2(ir)+' (va a Tributos por pagar). Utilidad neta = '+S(UAI)+' '+M+' '+S2(ir)+' = '+S2(un)+'. 10 % de la utilidad neta = '+S2(rl10)+'. Tope: 20 % × '+S(cap)+' = '+S(tope)+'; ya hay '+S(res0)+', falta '+S2(falta)+'. Reserva del ejercicio = '+(rl<rl10?'<b>el tope recorta</b>: '+S2(rl):S2(rl))+'. Resultados acumulados = '+S(ra0)+' + '+S2(un)+' '+M+' '+S2(rl)+' = '+S2(raf)+'.';
      let q, ans, wr;
      if(tipo==='ir'){ q='¿Cuánto es el impuesto a la renta del ejercicio?'; ans=ir; wr=[r2(UAI*(t===30?29.5:30)/100),r2(UAI*0.1),un] }
      else if(tipo==='rl'){ q='¿Cuánto se destina a la reserva legal en este ejercicio?'; ans=rl; wr=[rl10,r2(UAI*0.1),tope,r2(res0+rl)].filter(x=>Math.abs(x-rl)>0.005) }
      else { q='¿Cuál es el saldo final de Resultados acumulados?'; ans=raf; wr=[r2(ra0+un),r2(ra0+UAI-rl),r2(ra0+un+rl),r2(ra0+UAI)] }
      const ops=[ans]; wr.forEach(w=>{if(ops.length<4&&ops.every(o=>Math.abs(o-w)>0.005)) ops.push(w)});
      let k=1; while(ops.length<4){const w=r2(ans*(1+0.1*k)); if(ops.every(o=>Math.abs(o-w)>0.005)) ops.push(w); k++}
      const sh=U.shuffle(ops);
      return {q:dat+'<br><b>'+q+'</b>',options:sh.map(S2),answer:sh.indexOf(ans),explain:pasos};
    });
  });
})();
