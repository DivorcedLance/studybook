/* Elementos interactivos de la Unidad 2 (Fundamentos de Contabilidad): estado de resultados, cambios en el patrimonio,
   flujo de efectivo y los cuatro estados. Lo arma tools/funda-conta/src/u2/build.py a partir de los fragmentos por tema. */
(function(){
  const U=SB.ui, num=U.num, M=U.MINUS, NB="\u00a0";
  /* cifra contable: miles con espacio duro, sin decimales salvo que se pidan; negativos entre paréntesis */
  const fm=(v,dec)=>{const s=num(Math.abs(v),dec===undefined?0:dec); return v<0&&Math.abs(v)>=0.5?"("+s+")":s};
  const pct=v=>num(v)+NB+"%";
  const so=v=>"S/"+NB+fm(v);

  /* ======================= ESTADO DE RESULTADOS ======================= */
  {
const r2=v=>Math.round(v*100)/100;
    const bar=(v,max,c)=>'<span style="display:block;height:10px;min-width:2px;width:'+Math.max(0,Math.min(100,Math.abs(v)/max*100)).toFixed(1)+'%;background:var(--'+c+');border-radius:3px;opacity:'+(v<0?.55:1)+'"></span>';

    /* 1. Estado de resultados en cascada */
    SB.widget('er-cascada',body=>{
      const out=U.h('div','iw-out'), tb=U.h('div','ctab-wrap');
      U.controls(body,[
        {k:'vb',label:'ventas brutas',min:100000,max:1000000,step:10000,value:500000,c:'green',fmt:v=>so(v)},
        {k:'dev',label:'devoluciones',min:0,max:10,step:0.5,value:2,c:'green',fmt:v=>pct(v)},
        {k:'pp',label:'pronto pago',min:0,max:5,step:0.5,value:1,c:'green',fmt:v=>pct(v)},
        {k:'cv',label:'costo de ventas',min:30,max:95,step:1,value:60,c:'orange',fmt:v=>pct(v)},
        {k:'go',label:'gastos operativos',min:0,max:300000,step:5000,value:90000,c:'magenta',fmt:v=>so(v)},
        {k:'fin',label:'financieras',min:-50000,max:50000,step:1000,value:-6000,c:'purple',fmt:v=>(v<0?M:'')+'S/'+NB+fm(Math.abs(v))},
        {k:'t',type:'seg',label:'Tasa del impuesto:',options:[['29.5','29.5 %'],['30','30 %']],value:'29.5'}],v=>{
        const dev=r2(v.vb*v.dev/100), pp=r2(v.vb*v.pp/100), vn=r2(v.vb-dev-pp), cv=r2(vn*v.cv/100), ub=r2(vn-cv), uo=r2(ub-v.go), uai=r2(uo+v.fin);
        const tasa=+v.t/100, ir=uai>0?r2(uai*tasa):0, un=r2(uai-ir), mx=v.vb;
        const row=(lab,val,cls,c,trc)=>'<tr'+(trc?' class="'+trc+'"':'')+'><td'+(cls?' class="'+cls+'"':'')+'>'+lab+'</td><td class="n">'+fm(val,2)+'</td><td style="width:34%;min-width:90px">'+bar(val,mx,c)+'</td></tr>';
        tb.innerHTML='<table class="ctab eeff"><tbody>'+row('Ventas brutas',v.vb,'c-ing','green')+row('(−) Devoluciones y rebajas',-dev,'i1 c-ing','green')+row('(−) Pronto pago concedido',-pp,'i1 c-ing','green')+
          row('Ventas netas',vn,'','green','sub')+row('(−) Costo de ventas',-cv,'c-ccv','amber')+row('Utilidad bruta',ub,'','blue','sub')+row('(−) Gastos operativos',-v.go,'i1 c-gas','magenta')+
          row('Utilidad operativa',uo,'','blue','sub')+row('Partidas financieras',v.fin,'i1 '+(v.fin<0?'c-gas':'c-ing'),'purple')+row('Utilidad antes de impuesto',uai,'','blue','sub')+
          row('(−) Impuesto a la renta ('+v.t+NB+'%)',-ir,'c-gas','magenta')+row(un<0?'Pérdida neta':'Utilidad neta',un,'','blue','tot')+'</tbody></table>';
        out.innerHTML='<div class="big">'+(un<0?'Pérdida neta':'Utilidad neta')+' = '+(un<0?M:'')+'S/'+NB+fm(Math.abs(un),2)+'</div>'+
          '<div>De cada S/'+NB+'100 de ventas netas quedan '+(vn?num(un/vn*100,1):'0')+' de utilidad neta.</div>'+
          (uai<=0?'<div class="k-magenta">Con utilidad antes de impuesto negativa no hay impuesto a la renta (ni reserva legal).</div>':'<div class="k-muted">El impuesto se calcula sobre la utilidad antes de impuesto: '+v.t+NB+'% × '+fm(uai,2)+' = '+fm(ir,2)+'.</div>')+
          (uo<0&&uai>0?'<div class="k-purple">La empresa pierde en su giro (utilidad operativa negativa) y se salva por las partidas financieras.</div>':'');
      });
      body.append(tb,out);
    });

    /* 2. Reserva legal con su tope */
    SB.widget('er-reserva',body=>{
      const out=U.h('div','iw-out');
      let ctl;
      ctl=U.controls(body,[
        {k:'cap',label:'capital social',min:50000,max:500000,step:10000,value:160000,c:'purple',fmt:v=>so(v)},
        {k:'ri',label:'reserva inicial',min:0,max:100,step:5,value:85,c:'purple',fmt:v=>pct(v)+' del tope'},
        {k:'un',label:'utilidad neta',min:-50000,max:300000,step:1000,value:43000,c:'blue',fmt:v=>(v<0?M:'')+'S/'+NB+fm(Math.abs(v))}],v=>{
        const tope=r2(v.cap*0.2), ri=r2(tope*v.ri/100), diez=v.un>0?r2(v.un*0.1):0, esp=r2(tope-ri), res=Math.min(diez,esp), fin=r2(ri+res);
        const w=x=>(x/tope*100).toFixed(1)+'%';
        out.innerHTML='<div style="position:relative;height:22px;border:1.5px solid var(--purple);border-radius:6px;overflow:hidden;margin:4px 0 8px" aria-hidden="true">'+
          '<span style="position:absolute;left:0;top:0;bottom:0;width:'+w(ri)+';background:var(--purple);opacity:.45"></span>'+
          '<span style="position:absolute;left:'+w(ri)+';top:0;bottom:0;width:'+w(res)+';background:var(--purple)"></span></div>'+
          '<div class="k-muted">Barra: tope de la reserva legal (20'+NB+'% del capital). Claro: lo que ya había; fuerte: lo que se agrega este periodo.</div>'+
          '<div>Tope = 20'+NB+'% × '+fm(v.cap)+' = <b class="k-purple">'+fm(tope)+'</b>. Reserva inicial: '+fm(ri,2)+'. Espacio que queda: '+fm(esp,2)+'.</div>'+
          '<div>10'+NB+'% de la utilidad neta: '+(v.un>0?'10'+NB+'% × '+fm(v.un)+' = '+fm(diez,2):'no hay (hubo pérdida)')+'.</div>'+
          '<div class="big k-purple">Reserva del periodo = '+fm(res,2)+' &nbsp;→&nbsp; reserva final '+fm(fin,2)+'</div>'+
          '<div>'+(v.un<=0?'Con pérdida no se constituye reserva legal.':diez>esp?'<b>El tope manda:</b> el 10'+NB+'% ('+fm(diez,2)+') no cabe; solo se agregan '+fm(esp,2)+'.':'El 10'+NB+'% cabe completo.')+'</div>'+
          '<div class="k-muted">Asiento: Resultados acumulados (Pn) al debe y Reserva legal (Pn) al haber, por '+fm(res,2)+'. No es un gasto.</div>';
      });
      body.append(out);
    });

    /* 3. Devengado: un pago por adelantado repartido en meses */
    SB.widget('er-devengado',body=>{
      const out=U.h('div','iw-out'), cal=U.h('div','iw-scroll');
      const MES=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'];
      U.controls(body,[
        {k:'m',label:'monto pagado',min:6000,max:120000,step:1200,value:24000,c:'magenta',fmt:v=>so(v)},
        {k:'n',label:'contrato',min:3,max:36,step:1,value:12,c:'orange',fmt:v=>v+' meses'},
        {k:'i',label:'empieza en',min:1,max:12,step:1,value:3,c:'green',fmt:v=>MES[v-1]},
        {k:'p',type:'seg',label:'Periodo del estado:',options:[['12','Año completo'],['6','Primer semestre']],value:'12'}],v=>{
        const P=+v.p, cuota=v.m/v.n, ini=v.i, dentro=Math.max(0,Math.min(v.n,P-ini+1)), gasto=r2(cuota*dentro), queda=r2(v.m-gasto);
        const resto=v.n-dentro, cp=r2(cuota*Math.min(12,resto)), lp=r2(queda-cp);
        let h='<table class="iw-tbl"><tr>';
        for(let k=1;k<=12;k++){const inC=k>=ini&&k<ini+v.n, inP=k<=P; h+='<td style="padding:4px 6px;'+(inC&&inP?'background:var(--magenta);color:#fff':inC?'background:var(--amber-soft)':'')+(inP?'':';opacity:.45')+'">'+MES[k-1]+'</td>'}
        cal.innerHTML=h+'</tr></table>';
        out.innerHTML='<div class="k-muted">Magenta: meses del contrato dentro del periodo (van al estado de resultados). Ámbar: meses del contrato fuera del periodo. Atenuado: fuera del periodo.</div>'+
          '<div>Cuota mensual = '+fm(v.m)+' ÷ '+v.n+' = <b>'+fm(cuota,2)+'</b></div>'+
          (ini>P?'<div class="k-magenta">El contrato empieza después del periodo: todavía no hay gasto.</div>':'')+
          '<div class="big k-magenta">Gasto del periodo = '+fm(cuota,2)+' × '+dentro+' = '+fm(gasto,2)+'</div>'+
          '<div>Queda pagado por adelantado (activo): <b class="k-blue">'+fm(queda,2)+'</b>'+(queda>0?' — corto plazo (próximos 12 meses) '+fm(cp,2)+(lp>0.004?'; largo plazo '+fm(lp,2):''):'')+'.</div>'+
          '<div class="k-muted">Si la empresa <b>cobrara</b> por adelantado (por ejemplo, alquila un piso), sería igual pero al revés: ingreso del periodo y un pasivo por lo que falta.</div>';
      });
      body.append(cal,out);
    });

    /* 4. Práctica: ¿dónde va esta partida? */
    SB.widget('er-quiz',body=>{
      const OPS=['Resta de las ventas brutas','Costo de ventas','Partidas operativas','Partidas financieras','No va en el estado de resultados'];
      const ITEMS=[
        ['Devoluciones de clientes por productos fallados',0,'Las devoluciones y rebajas sobre ventas restan de las ventas brutas para llegar a las ventas netas.'],
        ['Descuento por pronto pago <b>concedido</b> a un cliente',0,'Criterio del curso: el descuento concedido resta de las ventas brutas (en el asiento es una cuenta de gasto).'],
        ['Rebaja de precio otorgada a un cliente',0,'Las rebajas sobre ventas restan de las ventas brutas.'],
        ['Fletes pagados para traer la mercadería del proveedor',1,'Los fletes sobre compras son parte del costo de la mercadería: suman en compras netas.'],
        ['Descuento por pronto pago <b>obtenido</b> de un proveedor',1,'Criterio del curso: el descuento obtenido es CCV y resta en compras netas, dentro del costo de ventas.'],
        ['Devolución de mercadería a un proveedor',1,'Las devoluciones sobre compras restan en compras netas.'],
        ['Seguro de la mercadería durante el transporte desde el proveedor',1,'Los seguros sobre compras suman al costo de la mercadería.'],
        ['Fletes pagados para llevar la mercadería a los clientes',2,'Los fletes sobre ventas son gasto de ventas: van en partidas operativas, no en el costo de ventas.'],
        ['Comisiones de los vendedores',2,'Gasto de ventas: partidas operativas.'],
        ['Alquiler cobrado por un piso que la empresa arrienda',2,'Criterio del curso: los alquileres (ganados o pagados) van en la parte operativa.'],
        ['Ganancia por la venta de un vehículo de la empresa',2,'Criterio del curso: la ganancia por venta de activo fijo va en la parte operativa.'],
        ['Depreciación del edificio de oficinas',2,'Gasto de administración: partidas operativas.'],
        ['Gasto por incobrables (estimación de cobranza dudosa)',2,'Es un gasto operativo (de ventas).'],
        ['Parte del año del seguro contra incendios pagado por adelantado',2,'La parte devengada del seguro es gasto operativo; lo que queda es un activo.'],
        ['Intereses de un préstamo bancario',3,'Los intereses (pagados o por pagar) van en partidas financieras.'],
        ['Intereses ganados por depósitos en el banco',3,'Ingreso financiero: partidas financieras.'],
        ['Ganancia por diferencia en cambio',3,'Ingreso financiero: partidas financieras.'],
        ['Recepción de un préstamo bancario',4,'Recibir un préstamo aumenta el efectivo y un pasivo: no es ingreso. Solo sus intereses van al estado de resultados.'],
        ['Pago de la cuota (capital) de un préstamo',4,'Pagar capital baja el efectivo y la deuda: no es gasto.'],
        ['Aporte de capital de los socios',4,'Es patrimonio, no ingreso: se ve en el estado de cambios en el patrimonio.'],
        ['Compra de un terreno al contado',4,'Es un activo (y el terreno ni siquiera se deprecia).'],
        ['Cobro de una factura del año anterior',4,'Cambia cuentas por cobrar por efectivo: el ingreso ya se registró el año pasado.'],
        ['Dividendos declarados a los accionistas',4,'Los dividendos reparten utilidades: salen de resultados acumulados (patrimonio), no son gasto.'],
        ['Reserva legal del periodo',4,'Es un traslado dentro del patrimonio: no es gasto.']];
      let last=-1;
      U.quiz(body,()=>{
        let i; do{i=U.rnd(0,ITEMS.length-1)}while(i===last); last=i;
        const [t,a,ex]=ITEMS[i];
        return {q:'<p>¿Dónde va en el estado de resultados?</p><p class="big">'+t+'</p>',options:OPS,answer:a,explain:ex};
      });
    });

    /* 5. Práctica: costo de ventas con datos que cambian */
    SB.widget('er-quiz-cv',body=>{
      U.quiz(body,()=>{
        const k=1000; let ii,cb,fc,dc,ppo,fv,iF,cv;
        do{ ii=U.rnd(2,12)*5*k; cb=U.rnd(20,60)*5*k; fc=U.rnd(1,8)*k; dc=U.rnd(1,6)*k; ppo=U.rnd(0,3)*k; fv=U.rnd(1,6)*k; iF=U.rnd(2,12)*5*k; cv=ii+cb+fc-dc-ppo-iF }while(cv<=0);
        const cands=[cv, cv+fv, cv+2*ppo+(ppo?0:2*k), ii+cb+fc-dc-ppo+iF, cv+2*dc];
        const uniq=[...new Set(cands)].slice(0,4);
        while(uniq.length<4) uniq.push(cv+uniq.length*3*k);
        const ops=U.shuffle(uniq);
        return {q:'<p>Inventario inicial '+fm(ii)+'; compras '+fm(cb)+'; fletes sobre compras '+fm(fc)+'; devoluciones sobre compras '+fm(dc)+'; descuento por pronto pago obtenido '+fm(ppo)+'; fletes sobre ventas '+fm(fv)+'; inventario final '+fm(iF)+'.</p><p>¿Cuál es el costo de ventas?</p>',
          options:ops.map(x=>'S/'+NB+fm(x)),answer:ops.indexOf(cv),
          explain:'Compras netas = '+fm(cb)+' + '+fm(fc)+' − '+fm(dc)+' − '+fm(ppo)+' = '+fm(cb+fc-dc-ppo)+'. Costo de ventas = '+fm(ii)+' + '+fm(cb+fc-dc-ppo)+' − '+fm(iF)+' = <b>'+fm(cv)+'</b>. Los fletes sobre ventas ('+fm(fv)+') no entran: son gasto de ventas.'};
      });
    });
  }

  /* ======================= CAMBIOS EN EL PATRIMONIO ======================= */
  {
const pnRes=(un,capF,rl0)=>{const diez=un>0?Math.round(un*10)/100:0, tope=Math.round(capF*20)/100, esp=Math.max(0,Math.round((tope-rl0)*100)/100); return {diez,tope,esp,r:Math.min(diez,esp)}};
  const pnBar=(parts,total)=>'<div style="display:flex;height:22px;border:1.5px solid var(--purple);border-radius:6px;overflow:hidden;margin:6px 0;max-width:560px">'+
    parts.map(([v,c,op])=>'<div style="width:'+Math.max(0,Math.min(100,v/total*100))+'%;background:var(--'+c+');opacity:'+(op||1)+'"></div>').join('')+'</div>';

  SB.widget('pn-reserva',body=>{
    const out=U.h('div','iw-out');
    U.controls(body,[
      {k:'un',label:'utilidad neta',min:-60000,max:400000,step:5000,value:120000,c:'green',fmt:v=>v<0?'('+fm(-v)+')':fm(v)},
      {k:'cap',label:'capital inicial',min:100000,max:600000,step:10000,value:300000,c:'purple',fmt:fm},
      {k:'aum',label:'aumentos de capital',min:0,max:200000,step:10000,value:50000,c:'purple',fmt:fm},
      {k:'rl0',label:'reserva inicial',min:0,max:150000,step:1000,value:55000,c:'purple',fmt:fm}],v=>{
      const capF=v.cap+v.aum, R=pnRes(v.un,capF,v.rl0), Ri=pnRes(v.un,v.cap,v.rl0);
      const fin=v.rl0+R.r, tot=Math.max(R.tope,fin);
      let why;
      if(v.un<=0) why='Hay <b>pérdida</b>: no hay utilidad que separar, la reserva del año es cero.';
      else if(R.esp<=0) why='La reserva ya llegó (o pasó) el 20 % del capital: <b>no cabe nada más</b>.';
      else if(R.r<R.diez) why='El 10 % ('+so(R.diez)+') no cabe: solo quedan '+so(R.esp)+' hasta el tope. <b>Manda el tope.</b>';
      else why='El 10 % cabe completo debajo del tope. <b>Manda el 10 %.</b>';
      out.innerHTML='<div>10 % de la utilidad neta: <b>'+so(R.diez)+'</b></div>'+
        '<div>Capital al cierre: '+so(v.cap)+' + '+so(v.aum)+' = <b class="k-purple">'+so(capF)+'</b> → tope (20 %) = <b>'+so(R.tope)+'</b></div>'+
        '<div>Espacio hasta el tope: '+so(R.tope)+' − '+so(v.rl0)+' = <b>'+so(R.esp)+'</b></div>'+
        '<div class="big k-purple">Reserva legal del año = '+so(R.r)+'</div>'+
        pnBar([[v.rl0,'purple',0.55],[R.r,'green',0.9]],tot)+
        '<div class="k-muted">Barra completa = tope de '+so(R.tope)+'. Morado claro: lo que ya había ('+so(v.rl0)+'); verde: lo que se reserva este año. Saldo final: '+so(fin)+'.</div>'+
        '<div>'+why+'</div>'+
        (v.aum&&Ri.r!==R.r?'<div class="k-orange">Trampa: con el capital <b>inicial</b> el tope sería '+so(Ri.tope)+' y saldría '+so(Ri.r)+'. El curso usa el capital al cierre.</div>':'');
    });
    body.appendChild(out);
  });

  SB.widget('pn-ecpn',body=>{
    const C0=300000,RL0=40000,RA0=150000;
    const out=U.h('div','iw-out'), tb=U.h('div');
    U.controls(body,[
      {k:'un',label:'utilidad neta',min:-60000,max:200000,step:5000,value:90000,c:'green',fmt:v=>v<0?'('+fm(-v)+')':fm(v)},
      {k:'ae',label:'aporte efectivo',min:0,max:100000,step:5000,value:20000,c:'blue',fmt:fm},
      {k:'ab',label:'aporte en bienes',min:0,max:100000,step:5000,value:0,c:'blue',fmt:fm},
      {k:'cz',label:'capitalización',min:0,max:100000,step:5000,value:30000,c:'purple',fmt:fm},
      {k:'dv',label:'dividendos efectivo',min:0,max:100000,step:5000,value:25000,c:'orange',fmt:fm},
      {k:'da',label:'dividendos acciones',min:0,max:60000,step:5000,value:0,c:'purple',fmt:fm}],v=>{
      const capF=C0+v.ae+v.ab+v.cz+v.da, R=pnRes(v.un,capF,RL0), rl=R.r;
      const rows=[['Saldo inicial',[C0,RL0,RA0],'sub'],['Utilidad neta del ejercicio',[0,0,v.un]],['Aporte en efectivo',[v.ae,0,0]],['Aporte en bienes',[v.ab,0,0]],
        ['Capitalización de utilidades',[v.cz,0,-v.cz]],['Dividendos en acciones',[v.da,0,-v.da]],['Dividendos en efectivo declarados',[0,0,-v.dv]],['Reserva legal del periodo',[0,rl,-rl]]];
      const fin=[0,1,2].map(i=>rows.reduce((s,r)=>s+r[1][i],0));
      const cell=(x,show)=>'<td class="n">'+(Math.abs(x)<0.005?(show?'—':''):fm(x,Math.abs(x%1)>0.004?2:0))+'</td>';
      let h='<div class="ctab-wrap"><table class="ctab eeff sticky"><caption>Ejemplo S.A.C.<small>Estado de cambios en el patrimonio neto · en soles</small></caption><thead><tr><th>Concepto</th><th class="n">Capital social</th><th class="n">Reserva legal</th><th class="n">Resultados acumulados</th><th class="n">Total</th></tr></thead><tbody>';
      rows.forEach(([l,x,c],i)=>{ if(i>0&&!x.some(y=>Math.abs(y)>0.004)) return; const t=x[0]+x[1]+x[2]; h+='<tr'+(c?' class="'+c+'"':'')+'><td>'+l+'</td>'+x.map(y=>cell(y,i===0)).join('')+cell(t,true)+'</tr>'});
      const T=fin[0]+fin[1]+fin[2];
      h+='<tr class="tot"><td>Saldo final</td>'+fin.map(y=>cell(y,true)).join('')+cell(T,true)+'</tr></tbody></table></div><p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>';
      tb.innerHTML=h;
      const dT=T-(C0+RL0+RA0);
      out.innerHTML='<div>El patrimonio total cambia en <b class="k-purple">'+(dT<0?M:'+')+so(Math.abs(dT))+'</b> = utilidad '+(v.un<0?'('+fm(-v.un)+')':fm(v.un))+' + aportes '+fm(v.ae+v.ab)+' − dividendos en efectivo '+fm(v.dv)+'. La capitalización, los dividendos en acciones y la reserva solo mueven cifras entre columnas.</div>'+
        '<div>Capital al cierre '+so(capF)+' → tope de reserva '+so(R.tope)+'; la reserva del año es <b>'+so(rl)+'</b>'+(v.un<=0?' (hay pérdida)':R.r<R.diez?' (limitada por el tope)':'')+'.</div>'+
        '<div class="k-muted">En el EFE solo aparecería el aporte en efectivo ('+so(v.ae)+', financiamiento) y los dividendos que se <b>paguen</b>. El aporte en bienes no es efectivo.</div>'+
        (fin[2]<0?'<div class="k-orange">Resultados acumulados quedó negativo: en la práctica no se puede capitalizar ni repartir más utilidades de las que hay.</div>':'');
    });
    body.append(tb,out);
  });

  SB.widget('pn-quiz-mov',body=>{
    const MOV=[
      ['Los socios aportan {m} en efectivo.',0,'Entra dinero nuevo de los dueños: sube capital social y el total del patrimonio.'],
      ['Los socios aportan un terreno valorizado en {m}.',0,'Es un aporte en bienes: sube capital y sube el patrimonio. No hay efectivo, así que no va al EFE.'],
      ['La empresa obtiene una utilidad neta de {m}.',0,'La utilidad entra a resultados acumulados y aumenta el patrimonio.'],
      ['La empresa tiene una pérdida neta de {m}.',1,'La pérdida reduce resultados acumulados y el patrimonio total.'],
      ['La junta declara dividendos en efectivo por {m}, a pagar el próximo mes.',1,'Al declararlos, baja resultados acumulados y nace un pasivo (dividendos por pagar). El patrimonio disminuye.'],
      ['Se pagan {m} de dividendos que se declararon el año pasado.',2,'Baja efectivo y baja dividendos por pagar (pasivo). El patrimonio ya había bajado cuando se declararon.'],
      ['Se capitalizan utilidades por {m}.',2,'Resultados acumulados baja y capital sube por lo mismo: es un traspaso dentro del patrimonio.'],
      ['Se constituye la reserva legal del año por {m}.',2,'Pasa de resultados acumulados a reserva legal: traspaso, el total no cambia.'],
      ['Se entregan dividendos en acciones por {m}.',2,'No sale dinero: resultados acumulados baja y capital sube. El total no cambia.'],
      ['Los estatutos obligan a crear una reserva estatutaria de {m}.',2,'Traspaso de resultados acumulados a una reserva: el total no cambia.']];
    U.quiz(body,()=>{
      const [t,a,e]=U.pick(MOV), m=so(U.rnd(2,40)*5000);
      return {q:'<p>'+t.replace('{m}',m)+'</p><p>¿Qué le pasa al <b>patrimonio total</b>?</p>',options:['Aumenta','Disminuye','No cambia'],answer:a,explain:e};
    });
  });

  SB.widget('pn-quiz-rl',body=>{
    U.quiz(body,()=>{
      let un,cap,aum,rl0,R,Ri,wrong;
      for(let k=0;k<50;k++){
        un=U.rnd(4,40)*5000; cap=U.rnd(10,50)*10000; aum=U.pick([0,U.rnd(1,10)*10000]); rl0=U.rnd(0,Math.round(cap*0.2/1000))*1000;
        R=pnRes(un,cap+aum,rl0); Ri=pnRes(un,cap,rl0);
        if(R.r>0||U.rnd(0,4)===0) break;
      }
      const cand=[[R.r,'ok'],[R.diez,'diez'],[Ri.r,'ini'],[Math.min(R.diez,R.tope),'resta'],[Math.round(un*10/0.705)/100,'uai']];
      const seen=new Set(), ops=[];
      cand.forEach(([x,t])=>{const k=x.toFixed(2); if(!seen.has(k)){seen.add(k);ops.push([x,t])}});
      while(ops.length<4){const x=Math.round((R.r+U.rnd(1,40)*500)*100)/100; const k=x.toFixed(2); if(!seen.has(k)){seen.add(k);ops.push([x,'otro'])}}
      const sh=U.shuffle(ops.slice(0,4)), ans=sh.findIndex(o=>o[1]==='ok');
      wrong={diez:'el 10 % completo, sin mirar el tope',ini:'el tope con el capital inicial',resta:'no restar la reserva que ya había',uai:'sacar el 10 % de la utilidad antes de impuestos',otro:'un número cualquiera'};
      const trampas=sh.filter(o=>o[1]!=='ok').map(o=>so(o[0])+' sale de '+wrong[o[1]]).join('; ');
      return {q:'<p>Utilidad neta '+so(un)+'. Capital social inicial '+so(cap)+(aum?' y en el año se aportó o capitalizó '+so(aum):' (sin cambios en el año)')+'. Reserva legal inicial '+so(rl0)+'. Tasa 10 %, tope 20 % del capital.</p><p>¿Cuál es la reserva legal <b>del año</b>?</p>',
        options:sh.map(o=>so(o[0])),answer:ans,
        explain:'10 % de la UN = '+so(R.diez)+'; tope = 20 % × '+so(cap+aum)+' = '+so(R.tope)+'; espacio = '+so(R.tope)+' − '+so(rl0)+' = '+so(R.esp)+'. Reserva = el menor: <b>'+so(R.r)+'</b>. Trampas: '+trampas+'.'};
    });
  });
  }

  /* ======================= FLUJO DE EFECTIVO ======================= */
  {
/* tabla simple de dos o tres columnas para los widgets del flujo */
    const efeRows=(rows)=>rows.map(r=>'<tr'+(r.cls?' class="'+r.cls+'"':'')+'><td'+(r.i?' class="i1"':'')+'>'+r.t+'</td>'+r.v.map(x=>'<td class="n">'+(x===''?'':fm(x))+'</td>').join('')+'</tr>').join('');
    const niceStep=span=>{const raw=span/6, p=Math.pow(10,Math.floor(Math.log10(raw))), m=raw/p; return (m<1.5?1:m<3.5?2:m<7.5?5:10)*p};

    /* 1. Devengado frente a efectivo */
    SB.widget('efe-devengado',body=>{
      const out=U.h('div','iw-out');
      U.controls(body,[
        {k:'v',label:'ventas del año',min:20000,max:200000,step:5000,value:100000,c:'green',fmt:v=>so(v)},
        {k:'c',label:'% al contado',min:0,max:100,step:5,value:60,c:'green',fmt:v=>pct(v)},
        {k:'r',label:'% crédito cobrado',min:0,max:100,step:5,value:50,c:'blue',fmt:v=>pct(v)},
        {k:'s',label:'sueldo mensual',min:1000,max:10000,step:500,value:4000,c:'magenta',fmt:v=>so(v)},
        {k:'p',type:'seg',label:'Los sueldos se pagan:',options:[['0','el mismo mes'],['1','el mes siguiente']],value:'1'},
        {k:'d',label:'depreciación',min:0,max:20000,step:1000,value:6000,c:'purple',fmt:v=>so(v)}],v=>{
        const cont=v.v*v.c/100, cred=v.v-cont, cob=cred*v.r/100, porc=cred-cob;
        const sig=v.p==='1', sp=v.s*(sig?11:12), gs=v.s*12;
        out.innerHTML='<div class="ctab-wrap"><table class="ctab"><thead><tr><th>Concepto</th><th class="n">ER</th><th class="n">EFE</th></tr></thead><tbody>'+
          efeRows([{t:'Ventas / cobro a clientes',v:[v.v,cont+cob]},{t:'Sueldos',v:[gs,sp]},{t:'Depreciación',v:[v.d,0]}])+'</tbody></table></div>'+
          '<div class="k-muted">ER: lo devengado. EFE: lo cobrado o pagado.</div><div>Cobro a clientes = contado <b class="k-green">'+so(cont)+'</b> + crédito cobrado <b class="k-blue">'+so(cob)+'</b> = <b>'+so(cont+cob)+'</b>. Quedan <b class="k-blue">'+so(porc)+'</b> en cuentas por cobrar: son venta del año, pero todavía no son efectivo.</div>'+
          '<div>'+(sig?'Con sueldos que se pagan el mes siguiente, en el año solo salen 11 sueldos: el de diciembre queda como <b class="k-orange">sueldos por pagar ('+so(v.s)+')</b>.':'Si los sueldos se pagan el mismo mes, lo pagado es igual al gasto.')+'</div>'+
          '<div class="k-muted">La depreciación siempre va en el ER y nunca en el EFE: no sale dinero de la caja.</div>';
      });
      body.append(out);
    });

    /* 2. El EFE en cascada */
    SB.widget('efe-cascada',body=>{
      const g=U.h('div','iw-plot'), out=U.h('div','iw-out');
      U.controls(body,[
        {k:'si',label:'saldo inicial',min:0,max:50000,step:1000,value:10000,c:'blue',fmt:v=>so(v)},
        {k:'co',label:'cobros',min:0,max:120000,step:2000,value:80000,c:'green',fmt:v=>so(v)},
        {k:'po',label:'pagos de op.',min:0,max:120000,step:2000,value:60000,c:'magenta',fmt:v=>so(v)},
        {k:'af',label:'compra de AF',min:0,max:60000,step:1000,value:30000,c:'magenta',fmt:v=>so(v)},
        {k:'va',label:'venta de AF',min:0,max:30000,step:1000,value:5000,c:'green',fmt:v=>so(v)},
        {k:'pr',label:'préstamo recibido',min:0,max:60000,step:1000,value:20000,c:'green',fmt:v=>so(v)},
        {k:'dv',label:'dividendos e int.',min:0,max:30000,step:1000,value:8000,c:'magenta',fmt:v=>so(v)}],v=>{
        const op=v.co-v.po, inv=v.va-v.af, fin=v.pr-v.dv, sf=v.si+op+inv+fin;
        const steps=[['Saldo inicial',0,v.si,'blue'],['Operación',v.si,v.si+op,op>=0?'green':'magenta'],['Inversión',v.si+op,v.si+op+inv,inv>=0?'green':'magenta'],['Financiamiento',v.si+op+inv,sf,fin>=0?'green':'magenta'],['Saldo final',0,sf,sf>=0?'purple':'orange']];
        const all=steps.flatMap(s=>[s[1],s[2]]), lo=Math.min(0,...all), hi=Math.max(1000,...all), pad=(hi-lo)*0.15, st=niceStep(hi-lo);
        const ty=[]; for(let y=Math.ceil((lo-pad)/st)*st;y<=hi+pad;y+=st) ty.push([y,num(y/1000)+'k']);
        SB.plot(g,{alt:'Cascada del flujo de efectivo: saldo final '+num(sf),x:[0,5.6],y:[lo-pad,hi+pad],gx:1,gy:st,lx:' ',ly:'S/',ty,
          tx:steps.map((s,i)=>[i+1,['Inicial','Op.','Inv.','Fin.','Final'][i]]),
          rects:steps.map((s,i)=>({x0:i+0.62,x1:i+1.38,y0:s[1],y1:s[2],c:s[3],op:.8,rx:3})),
          pts:steps.map((s,i)=>({x:i+1,y:Math.max(s[1],s[2]),r:0.01,c:s[3],t:(i===0||i===4?'':(s[2]-s[1]>=0?'+':M))+num(Math.abs(i===0||i===4?s[2]:s[2]-s[1])),anchor:'middle',dx:0,dy:-8}))});
        out.innerHTML='<div class="ctab-wrap"><table class="ctab eeff"><tbody>'+efeRows([
          {t:'Actividades de operación',v:[op],cls:'sub'},{t:'Actividades de inversión',v:[inv],cls:'sub'},{t:'Actividades de financiamiento',v:[fin],cls:'sub'},
          {t:(op+inv+fin>=0?'Aumento':'Disminución')+' neta de efectivo',v:[op+inv+fin],cls:'sub'},{t:'Saldo inicial',v:[v.si]},{t:'Saldo final de efectivo',v:[sf],cls:'tot'}])+'</tbody></table></div>'+
          (sf<0?'<div class="k-orange"><b>El saldo final no puede ser negativo:</b> la empresa no puede pagar más efectivo del que tiene. Si te sale negativo en un examen, revisa los datos.</div>':'')+
          '<div class="k-muted">Mira qué pasa al subir la compra de activo fijo: la inversión se vuelve más negativa. Es normal en una empresa que crece; el dinero suele venir de operación o de un préstamo.</div>';
      });
      body.append(g,out);
    });

    /* 3. Práctica: clasificar movimientos */
    const MOVS=[
      ['Cobro a clientes por ventas de mercadería','o','Viene de vender mercadería: es el giro del negocio.'],
      ['Pago a proveedores de mercadería','o','La mercadería se compra para venderla: es operación.'],
      ['Pago de sueldos del personal','o','Es un costo de funcionar.'],
      ['Pago de luz, agua y teléfono','o','Es un gasto de funcionamiento pagado.'],
      ['Pago del alquiler del local por adelantado','o','El alquiler es un costo de operar; se pone todo lo pagado, aunque cubra varios años.'],
      ['Pago del impuesto a la renta del año anterior','o','Criterio del curso: los tributos van en operación.'],
      ['Pago de fletes sobre compras de mercadería','o','Es parte de comprar la mercadería.'],
      ['Pago de un seguro contra incendio por 2 años','o','Es un costo de operar; va completo el día que se paga.'],
      ['Compra al contado de un camión de reparto','i','El camión es activo fijo: se usará varios años.'],
      ['Cobro por la venta de un terreno','i','Sale un activo de largo plazo; entra su precio (no la ganancia).'],
      ['Compra de acciones de otra empresa para mantenerlas varios años','i','Es una inversión de largo plazo.'],
      ['Pago de un software contable (intangible)','i','Los intangibles son activos de largo plazo.'],
      ['Pago de la cuota inicial de un local comercial','i','Es la parte pagada de un activo fijo.'],
      ['Cobro por la venta de acciones de largo plazo','i','Sale una inversión de largo plazo.'],
      ['Préstamo bancario recibido en efectivo','f','El dinero viene de un banco.'],
      ['Pago de cuotas de un préstamo bancario','f','Es devolver dinero al banco.'],
      ['Pago de intereses de un préstamo','f','Criterio del curso: los intereses pagados van en financiamiento.'],
      ['Pago de dividendos a los accionistas','f','Es dinero que vuelve a los socios.'],
      ['Aporte de capital de los socios en efectivo','f','El dinero viene de los socios.'],
      ['Aporte de capital de un socio con un inmueble','n','No entra efectivo: solo cambia el patrimonio y el activo fijo.'],
      ['Depreciación del año de los equipos','n','Es un gasto que no se paga.'],
      ['Declaración de dividendos que se pagarán el próximo año','n','Todavía no sale dinero: es un pasivo (dividendos por pagar).'],
      ['Capitalización de utilidades','n','Es un movimiento dentro del patrimonio.'],
      ['Compra de muebles totalmente al crédito','n','No sale efectivo este periodo; será flujo cuando se pague.'],
      ['Venta de mercadería al crédito (aún no cobrada)','n','Es ingreso en el ER, pero no entra dinero todavía.'],
      ['Estimación de cobranza dudosa del año','n','Es un gasto sin salida de dinero.'],
      ['Costo de ventas del año','n','Es el costo de lo vendido; lo que se paga son las compras.'],
      ['Constitución de la reserva legal','n','Es un traslado dentro del patrimonio.']];
    const ACT=['Operación','Inversión','Financiamiento','No es flujo de efectivo'], IDX={o:0,i:1,f:2,n:3};
    SB.widget('efe-quiz',body=>{
      let last=-1;
      U.quiz(body,()=>{
        let k; do{k=U.rnd(0,MOVS.length-1)}while(k===last); last=k;
        const [t,a,why]=MOVS[k], monto=U.rnd(2,90)*500;
        return {q:'<p>En el estado de flujos de efectivo (criterio del curso), ¿dónde va este dato?</p><p class="big"><b>'+t+'</b>: '+so(monto)+'</p>',
          options:ACT, answer:IDX[a], explain:(a==='n'?'No va en el EFE. ':'Va en <b>'+ACT[IDX[a]].toLowerCase()+'</b> como '+(/^(Cobro|Préstamo|Aporte de capital de los socios en)/.test(t)?'entrada':'salida')+' de '+so(monto)+'. ')+why};
      });
    });

    /* 4. Práctica: cobro a clientes y pago de sueldos */
    SB.widget('efe-cobro',body=>{
      U.quiz(body,()=>{
        if(Math.random()<0.5){
          const v=U.rnd(8,40)*10000, c=U.pick([20,30,40,60,70,80]), r=U.pick([50,60,70,80,90]), ini=U.rnd(2,12)*1000;
          const cont=v*c/100, cred=v-cont, ok=cont+cred*r/100+ini;
          const ops=U.shuffle([ok, cont+cred*r/100, v, cont+ini]);
          const opsU=[...new Set(ops)]; while(opsU.length<4) opsU.push(ok+U.rnd(1,9)*1000);
          return {q:'<p>Ventas del año: '+so(v)+', '+c+' % al contado. Del crédito se cobró el '+r+' %. Además se cobraron completas las cuentas por cobrar iniciales de '+so(ini)+'. ¿Cuánto es el <b>cobro a clientes</b> del EFE?</p>',
            options:opsU.map(so), answer:opsU.indexOf(ok),
            explain:'Contado '+so(cont)+' + '+r+' % del crédito ('+so(cred*r/100)+') + saldo inicial cobrado '+so(ini)+' = <b>'+so(ok)+'</b>. Las ventas ('+so(v)+') son la cifra del ER; lo que queda por cobrar no es efectivo.'};
        }
        const s=U.rnd(4,16)*500, sig=Math.random()<0.6, pi=sig?U.pick([0,s]):0;
        const ok=sig?11*s+pi:12*s;
        const opsU=[...new Set([ok,12*s,11*s,12*s+s])]; while(opsU.length<4) opsU.push(ok+s*U.rnd(1,3));
        const o=U.shuffle(opsU);
        return {q:'<p>Los sueldos son de '+so(s)+' al mes y se pagan '+(sig?'el día 3 del mes siguiente':'el último día de cada mes')+'.'+(pi?' Al 1 de enero había sueldos por pagar de '+so(pi)+' (el de diciembre del año anterior), que se pagaron en enero.':'')+' ¿Cuánto es el <b>pago de sueldos</b> del año en el EFE?</p>',
          options:o.map(so), answer:o.indexOf(ok),
          explain:sig?'Se pagan '+(pi?'el sueldo pendiente del año anterior ('+so(pi)+') y ':'')+'los de enero a noviembre (11 × '+so(s)+'); diciembre se paga el próximo año. Total <b>'+so(ok)+'</b>. El gasto del ER es 12 × '+so(s)+' = '+so(12*s)+'.'
            :'Si se pagan el mismo mes, salen los 12 sueldos del año: 12 × '+so(s)+' = <b>'+so(ok)+'</b>, igual que el gasto del ER.'};
      });
    });
  }

  /* ======================= LOS CUATRO ESTADOS DE UNA EMPRESA ======================= */
  {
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
  }
})();
