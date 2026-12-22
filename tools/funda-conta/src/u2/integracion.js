  /* fila de una mini tabla contable */
  const iRow=(t,v,cls,tr)=>'<tr'+(tr?' class="'+tr+'"':'')+'><td'+(cls?' class="i1 '+cls+'"':'')+'>'+t+'</td><td class="n">'+fm(v)+'</td></tr>';
  const iTab=(cap,rows,k)=>'<div class="ctab-wrap"><table class="ctab eeff int-mini"><caption>'+cap+'</caption><tbody>'+rows.join('')+'</tbody></table></div>';

  SB.widget('int-empresa',body=>{
    const grid=U.h('div','int-grid'), out=U.h('div','iw-out');
    U.controls(body,[
      {k:'V',label:'ventas',min:100000,max:400000,step:10000,value:200000,c:'green',fmt:v=>fm(v)},
      {k:'c',label:'% cobrado',min:40,max:100,step:5,value:80,c:'blue',fmt:v=>pct(v)},
      {k:'G',label:'gastos',min:10000,max:80000,step:5000,value:30000,c:'magenta',fmt:v=>fm(v)},
      {k:'P',label:'préstamo',min:0,max:100000,step:10000,value:40000,c:'orange',fmt:v=>fm(v)},
      {k:'D',label:'dividendos',min:0,max:40000,step:5000,value:10000,c:'purple',fmt:v=>fm(v)},
      {k:'pd',type:'seg',label:'Dividendos:',options:[['no','se pagan el próximo año'],['si','ya se pagaron']],value:'no'}],v=>{
      const ef0=50000, merc=60000, cap=110000;
      const V=v.V, cv=Math.round(V*0.6), G=v.G, P=v.P, it=Math.round(P*0.10), D=v.D, pag=v.pd==='si';
      const ub=V-cv, uo=ub-G, uai=uo-it, ir=uai>0?Math.round(uai*0.295):0, un=uai-ir;
      const rl=un>0?Math.min(Math.round(un*0.10),Math.round(cap*0.2)):0;
      const ra=un-rl-D, pn=cap+rl+ra;
      const cob=Math.round(V*v.c/100), cxc=V-cob;
      const op=cob-cv-G, fin=P-(pag?D:0), ef=ef0+op+fin;
      const ta=ef+cxc+merc, tp=it+ir+(pag?0:D)+P;
      grid.innerHTML=
        iTab('Estado de resultados',[iRow('Ventas',V,'c-ing'),iRow('Costo de ventas (60 %)',-cv,'c-ccv'),iRow('Utilidad bruta',ub,'','sub'),iRow('Gastos de operación',-G,'c-gas'),
          iRow('Intereses (10 %)',-it,'c-gas'),iRow('Impuesto (29.5 %)',-ir,'c-gas'),iRow('Utilidad neta ①',un,'','hl')])+
        iTab('Cambios en el patrimonio',[iRow('Capital (sin cambios)',cap,'c-pn'),iRow('Utilidad neta ①',un,'c-pn','hl'),iRow('Reserva legal (10 % de ①)',rl,'c-pn'),
          iRow('Resultados acumulados',ra,'c-pn'),iRow('Patrimonio final ③',pn,'','tot')])+
        iTab('Flujo de efectivo',[iRow('Cobros a clientes',cob),iRow('Pagos a proveedores',-cv),iRow('Pagos de gastos',-G),iRow('Operación',op,'','sub'),iRow('Préstamo recibido',P),
          iRow('Dividendos pagados',pag?-D:0),iRow('Financiamiento',fin,'','sub'),iRow('Saldo inicial',ef0),iRow('Efectivo final ②',ef,'','hl')])+
        iTab('Situación financiera al cierre',[iRow('Efectivo ②',ef,'c-act','hl'),iRow('Cuentas por cobrar',cxc,'c-act'),iRow('Mercadería',merc,'c-act'),iRow('Total activo',ta,'','tot'),
          iRow('Intereses por pagar',it,'c-pas'),iRow('Impuesto por pagar',ir,'c-pas'),iRow('Dividendos por pagar',pag?0:D,'c-pas'),iRow('Préstamo',P,'c-pas'),
          iRow('Patrimonio ③',pn,'c-pn','hl'),iRow('Total pasivo y patrimonio',tp+pn,'','tot')]);
      out.innerHTML='<div class="big">Activo <b class="k-blue">'+fm(ta)+'</b> = pasivo <b class="k-orange">'+fm(tp)+'</b> + patrimonio <b class="k-purple">'+fm(pn)+'</b></div>'+
        '<div>① La utilidad neta del ER (<b>'+fm(un)+'</b>) entra a resultados acumulados. ② El efectivo final del EFE (<b>'+fm(ef)+'</b>) es el efectivo del ESF. ③ El patrimonio final del ECPN es el del ESF.</div>'+
        '<div class="k-muted">Utilidad neta '+fm(un)+' frente a aumento de efectivo '+fm(op+fin)+'. '+((r=>r.length?'No son iguales porque '+r.join('; '):'Aquí coinciden: todo lo devengado se cobró o se pagó')([cxc?'hay '+fm(cxc)+' de ventas sin cobrar':'',(ir&&it)?'el impuesto y los intereses todavía se deben':ir?'el impuesto todavía se debe':it?'los intereses todavía se deben':'',P?'el préstamo es efectivo que entra sin ser ingreso':'',(D&&pag)?'los dividendos pagados salen del efectivo sin ser gasto':''].filter(Boolean)))+'.</div>'+
        (ef<0?'<div class="msg bad">El efectivo final es negativo: en la realidad no se puede pagar más de lo que se tiene. Sube el préstamo o el % cobrado.</div>':'')+
        (un<0?'<div class="msg warn">Hay pérdida: no hay impuesto ni reserva legal, y los resultados acumulados bajan.</div>':'');
    });
    body.append(grid,out);
  });

  SB.widget('int-donde',body=>{
    const OPS={B:'En el ER y en el ESF, pero no en el EFE',C:'En el EFE y en el ESF, pero no en el ER',D:'En el ECPN y en el ESF (como pasivo), pero no en el ER ni en el EFE',
      E:'En el ER, en el EFE y en el ESF',F:'Solo como traspaso en el ECPN: no es gasto ni mueve efectivo',G:'En el ER y en el EFE, sin dejar saldo en el ESF',H:'En el ECPN y en el ESF (activo y capital), pero no en el EFE'};
    const ITEMS=[
      x=>({t:'Depreciación del año de S/ '+fm(x),a:'B',e:'Es un gasto del ER y se acumula en la depreciación acumulada del ESF (resta del activo fijo). No sale efectivo: el activo se pagó cuando se compró.'}),
      x=>({t:'Préstamo bancario recibido de S/ '+fm(x)+' (todavía no se paga ninguna cuota)',a:'C',e:'Entra efectivo (financiamiento) y queda la deuda en el pasivo del ESF. No es ingreso: hay que devolverlo.'}),
      x=>({t:'Dividendos declarados de S/ '+fm(x)+' que se pagarán el próximo año',a:'D',e:'Restan de resultados acumulados en el ECPN y quedan como dividendos por pagar en el ESF. No son gasto y, como no se pagaron, no están en el EFE.'}),
      x=>({t:'Reserva legal de S/ '+fm(x)+' (10 % de la utilidad neta)',a:'F',e:'En el ECPN pasa de resultados acumulados a reserva legal; el total del patrimonio no cambia. No es gasto ni salida de efectivo.'}),
      x=>({t:'Venta al crédito de S/ '+fm(x)+' que no se cobró al cierre',a:'B',e:'Es ingreso del ER (se devengó) y queda como cuenta por cobrar en el ESF. No entró efectivo todavía.'}),
      x=>({t:'Sueldos del año de S/ '+fm(x)+', todos pagados',a:'G',e:'Gasto en el ER y pago en el EFE (operación). Como se pagó todo, no queda saldo por pagar en el ESF.'}),
      x=>({t:'Seguro anual de S/ '+fm(x)+' pagado el 1 de julio (cierre al 31 de diciembre)',a:'E',e:'Seis meses son gasto del ER; el pago completo está en el EFE (operación); los seis meses que faltan quedan como seguro pagado por adelantado (activo) en el ESF.'}),
      x=>({t:'Compra al contado de un terreno de S/ '+fm(x),a:'C',e:'Sale efectivo (inversión) y el terreno entra al activo. El terreno no se deprecia, así que no hay gasto en el ER.'}),
      x=>({t:'Intereses del préstamo de S/ '+fm(x)+', devengados y no pagados',a:'B',e:'Gasto financiero del ER e intereses por pagar en el ESF. Como no se pagaron, no están en el EFE.'}),
      x=>({t:'Aporte de capital en mercadería de S/ '+fm(x),a:'H',e:'Sube el capital en el ECPN y la mercadería en el ESF. No entra efectivo, así que no está en el EFE.'})];
    U.quiz(body,()=>{
      const it=U.pick(ITEMS)(U.rnd(2,60)*1000);
      const others=U.shuffle(Object.keys(OPS).filter(k=>k!==it.a)).slice(0,3);
      const keys=U.shuffle([it.a].concat(others));
      return {q:'<p><b>'+it.t+'</b>. ¿En qué estados aparece?</p>',options:keys.map(k=>OPS[k]),answer:keys.indexOf(it.a),explain:it.e};
    });
  });

  SB.widget('int-efectivo',body=>{
    U.quiz(body,()=>{
      const s0=U.rnd(2,9)*5000, V=U.rnd(10,30)*10000, c=U.pick([60,70,75,80,90]), cob=V*c/100, pag=U.rnd(4,12)*5000, af=U.rnd(1,6)*5000,
        P=U.pick([0,20000,30000,50000]), D=U.rnd(0,4)*2500, dep=U.rnd(1,4)*1000;
      const ok=s0+cob-pag-af+P-D;
      const w1=s0+V-pag-af+P-D, w2=ok-dep, w3=ok-P;
      let vals=[ok,w1,w2,w3]; const seen=new Set(); vals=vals.map((x,i)=>{while(seen.has(x)) x+=i*1000+500; seen.add(x); return x});
      const order=U.shuffle([0,1,2,3]);
      return {q:'<p>Saldo inicial de efectivo S/ '+fm(s0)+'. Ventas del año S/ '+fm(V)+', de las que se cobró el '+pct(c)+'. Pagos a proveedores y de gastos: S/ '+fm(pag)+'. Compra al contado de un equipo: S/ '+fm(af)+
          '. Depreciación del año: S/ '+fm(dep)+'.'+(P?' Préstamo recibido: S/ '+fm(P)+'.':'')+(D?' Dividendos pagados: S/ '+fm(D)+'.':'')+' ¿Cuál es el efectivo final?</p>',
        options:order.map(i=>'S/ '+fm(vals[i])),answer:order.indexOf(0),
        explain:'Solo cuenta lo que movió efectivo: '+fm(s0)+' + '+fm(cob)+' (cobrado, no las ventas totales) − '+fm(pag)+' − '+fm(af)+(P?' + '+fm(P)+' (préstamo)':'')+(D?' − '+fm(D)+' (dividendos)':'')+' = <b>'+fm(ok)+'</b>. La depreciación ('+fm(dep)+') es gasto pero no sale efectivo.'};
    });
  });
