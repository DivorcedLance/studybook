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