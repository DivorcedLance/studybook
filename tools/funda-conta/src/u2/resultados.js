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
