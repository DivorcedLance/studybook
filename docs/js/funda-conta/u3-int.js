/* Elementos interactivos de la Unidad 3 (Fundamentos de Contabilidad): asientos y partida doble, compra y venta de
   mercadería (sistema periódico, pronto pago) y libro mayor con balance de comprobación. Criterios del curso 2026-1:
   elemento de cada cuenta (Act, Act-, Pas, Pn, Ing, Ing-, Gas, CCV); pronto pago concedido = gasto, obtenido = CCV;
   la venta al contado pasa primero por cuentas por cobrar y luego por efectivo. */
(function(){
  const U=SB.ui, num=U.num, M=U.MINUS;
  const S=v=>'S/&nbsp;'+num(v,2);
  const r2=v=>Math.round(v*100)/100;

  /* ---------- elementos ---------- */
  const EL={act:'Act','act-':'Act-',pas:'Pas',pn:'Pn',ing:'Ing','ing-':'Ing-',gas:'Gas',ccv:'CCV'};
  const ELC={act:'act','act-':'act',pas:'pas',pn:'pn',ing:'ing','ing-':'ing',gas:'gas',ccv:'ccv'};
  const ELN={act:'activo','act-':'activo que resta (cuenta correctora)',pas:'pasivo',pn:'patrimonio neto',ing:'ingreso','ing-':'ingreso que resta',gas:'gasto',ccv:'cuenta del costo de ventas'};
  /* lado por el que aumenta cada elemento */
  const NAT={act:'d','act-':'h',pas:'h',pn:'h',ing:'h','ing-':'d',gas:'d',ccv:'d'};
  const badge=e=>'<span class="el '+ELC[e]+'">'+EL[e]+'</span>';

  /* cuentas que se usan en los asientos de los widgets: [nombre, elemento, lado por el que aumenta] */
  const A={
    ef:['Efectivo','act'], cxc:['Cuentas por cobrar comerciales','act'], cxcp:['Cuentas por cobrar al personal','act'],
    mer:['Mercadería','act'], mue:['Muebles y enseres','act'], antp:['Anticipo a proveedores','act'], erc:['Entregas a rendir cuenta','act'],
    cxp:['Cuentas por pagar comerciales','pas'], pre:['Préstamo por pagar','pas'], divp:['Dividendos por pagar','pas'], antc:['Anticipo de clientes','pas'],
    cap:['Capital social','pn'],
    ven:['Ventas','ing'], don:['Ingreso por donaciones','ing'], dvv:['Devoluciones y rebajas sobre ventas','ing-'],
    sue:['Gasto por sueldos','gas'], alq:['Gasto por alquileres','gas'], via:['Viáticos','gas'], int:['Gasto por intereses','gas'], dppc:['Descuento por pronto pago concedido','gas'],
    com:['Compras','ccv'], dvc:['Devoluciones y rebajas sobre compras','ccv','h'], dppo:['Descuento por pronto pago obtenido','ccv','h']
  };
  const nat=k=>A[k][2]||NAT[A[k][1]];

  /* asiento(s) del libro diario: list = [{n, rows:[[cuenta,'d'|'h',monto],...], glosa, hl}] */
  function asiento(list){
    let b='<div class="ctab-wrap"><table class="ctab asiento sticky"><thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead><tbody>';
    list.forEach(a=>{
      const rows=a.rows.filter(r=>r[2]>0.004);
      const ord=rows.filter(r=>r[1]==='d').concat(rows.filter(r=>r[1]==='h'));
      ord.forEach((r,i)=>{
        const k=A[r[0]], h=r[1]==='h';
        b+='<tr'+(a.hl?' class="hl"':'')+'><td class="num-a">'+(i?'':a.n)+'</td><td'+(h?' class="hc"':'')+'>'+k[0]+'</td><td>'+badge(k[1])+'</td><td class="d">'+(h?'':num(r[2],2))+'</td><td class="h">'+(h?num(r[2],2):'')+'</td></tr>';
      });
      b+='<tr class="glosa"><td></td><td colspan="4">'+a.glosa+'</td></tr>';
    });
    return b+'</tbody></table></div><p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>';
  }
  /* cuenta T: d y h = [[ref, monto], ...] */
  function cuentaT(name,e,d,h,hide){
    const sd=d.reduce((s,x)=>s+x[1],0), sh=h.reduce((s,x)=>s+x[1],0), s=r2(sd-sh);
    const it=x=>'<span><small>'+x[0]+'</small>'+num(x[1],2)+'</span>';
    return '<div class="cta-t"><div class="t-nom c-'+ELC[e]+'">'+name+'</div><div class="t-dh"><span>Debe</span><span>Haber</span></div>'+
      '<div class="t-cuerpo"><div class="t-d">'+d.map(it).join('')+'</div><div class="t-h">'+h.map(it).join('')+'</div></div>'+
      (hide?'<div class="t-saldo"><span>?</span><span>?</span></div></div>':'<div class="t-saldo"><span>'+(s>0?num(s,2):'')+'</span><span>'+(s<0?num(-s,2):'')+'</span></div></div>');
  }
  const ecuBox=(c,l,v)=>'<span class="ecu-b c-'+c+'"><small>'+l+'</small>'+num(v,2)+'</span>';

  /* ======================= ASIENTOS: explorador de transacciones ======================= */
  SB.widget('as-trans',body=>{
    const INI={ef:25000,mer:8000,mue:12000,cxp:5000,divp:10000,cap:30000};
    const TX={
      aporte:{l:'Aporte de socios',f:m=>[{n:1,rows:[['ef','d',m],['cap','h',m]],glosa:'Por el aporte de los socios en efectivo.'}],
        why:'Entra dinero (activo ↑, al debe) y los dueños tienen más capital (patrimonio ↑, al haber). Si el aporte es en mercadería o en muebles, se carga esa cuenta en vez de Efectivo.'},
      prestamo:{l:'Préstamo recibido',f:m=>[{n:1,rows:[['ef','d',m],['pre','h',m]],glosa:'Por el préstamo bancario recibido.'}],
        why:'Entra dinero (activo ↑) y nace una deuda con el banco (pasivo ↑). No es un ingreso: hay que devolverlo. Si se paga en más de 12 meses, la parte que vence después va como préstamo de largo plazo.'},
      compra:{l:'Compra al crédito',f:m=>[{n:1,rows:[['com','d',m],['cxp','h',m]],glosa:'Por la compra de mercadería al crédito (sistema periódico).'}],
        why:'En el sistema periódico la compra no se carga a Mercadería sino a <b>Compras</b> (CCV). La deuda con el proveedor aumenta (pasivo ↑, al haber). Mercadería solo cambia al cierre, con el inventario final.'},
      venta:{l:'Venta al contado',f:m=>[{n:1,rows:[['cxc','d',m],['ven','h',m]],glosa:'Por la venta de mercadería.'},{n:2,rows:[['ef','d',m],['cxc','h',m]],glosa:'Por el cobro de la venta al contado.'}],
        why:'Criterio del curso: toda venta se registra primero en Cuentas por cobrar comerciales (asiento 1) y el cobro va en un segundo asiento (2). Al final Cuentas por cobrar queda en cero y Efectivo sube. En el sistema periódico no se registra el costo de lo vendido.'},
      sueldos:{l:'Pago de sueldos',f:m=>[{n:1,rows:[['sue','d',m],['ef','h',m]],glosa:'Por el pago de los sueldos del mes.'}],
        why:'El sueldo del mes es un consumo: gasto ↑ (al debe) y sale dinero (activo ↓, al haber). El patrimonio baja por el lado del resultado.'},
      antprov:{l:'Anticipo a proveedor',f:m=>[{n:1,rows:[['antp','d',m],['ef','h',m]],glosa:'Por el adelanto entregado al proveedor por mercadería que llegará después.'}],
        why:'Todavía no hay compra: la mercadería no llegó. Se cambia un activo (Efectivo) por otro (Anticipo a proveedores, el derecho a recibir la mercadería). El total del activo no cambia.'},
      antcli:{l:'Anticipo de cliente',f:m=>[{n:1,rows:[['ef','d',m],['antc','h',m]],glosa:'Por el adelanto recibido de un cliente por mercadería que se entregará después.'}],
        why:'Todavía no hay venta: no se entregó la mercadería. Entra dinero (activo ↑) y la empresa queda obligada a entregar (Anticipo de clientes, pasivo ↑). No va a Ventas.'},
      rendir:{l:'Entrega a rendir',f:m=>{const g=r2(Math.round(m*0.8/10)*10), dev=r2(m-g);return [
        {n:1,rows:[['erc','d',m],['ef','h',m]],glosa:'Por el dinero entregado al gerente para un viaje de negocios.'},
        {n:2,rows:[['via','d',g],['ef','d',dev],['erc','h',m]],glosa:'Por la rendición: gastos sustentados de '+num(g,2)+' y devolución de '+num(dev,2)+' en efectivo.'}]},
        why:'Al entregar el dinero no hay gasto todavía: el trabajador debe sustentarlo (Entregas a rendir cuenta, activo). Al rendir, lo sustentado del negocio va a gasto (Viáticos), lo devuelto vuelve a Efectivo, y lo personal (regalos, paseos) iría a Cuentas por cobrar al personal. Entregas a rendir queda en cero.'},
      donacion:{l:'Donación recibida',f:m=>[{n:1,rows:[['mer','d',m],['don','h',m]],glosa:'Por la mercadería recibida en donación.'}],
        why:'Recibir una donación aumenta el patrimonio sin que nadie lo aporte como socio: es un ingreso (Ingreso por donaciones). La mercadería donada se carga directo a Mercadería (así lo hacen los solucionarios 2025-2 y 2026-1), no a Compras, porque no se compró.'},
      dividendos:{l:'Pago de dividendos',f:m=>[{n:1,rows:[['divp','d',m],['ef','h',m]],glosa:'Por el pago de los dividendos declarados.'}],
        why:'Los dividendos ya se habían declarado (Dividendos por pagar, pasivo). Al pagarlos se cancela la deuda (pasivo ↓, al debe) y sale dinero. No es un gasto: el gasto nunca fue; lo que bajó el patrimonio fue la declaración (Resultados acumulados).'},
      intereses:{l:'Pago de intereses',f:m=>[{n:1,rows:[['int','d',m],['ef','h',m]],glosa:'Por el pago de los intereses del préstamo del mes.'}],
        why:'El interés es el costo de usar dinero prestado: gasto (Gasto por intereses). En el estado de resultados va en partidas financieras y, en el flujo de efectivo (método directo), en financiamiento.'}
    };
    const out=U.h('div','iw-out'), asi=U.h('div','iw-scroll'), ts=U.h('div'), ecu=U.h('div','iw-out');
    U.controls(body,[
      {k:'t',type:'seg',label:'Transacción:',options:Object.keys(TX).map(k=>[k,TX[k].l]),value:'venta'},
      {k:'m',label:'monto (S/)',min:500,max:10000,step:500,value:3000,c:'blue',fmt:v=>num(v)}],v=>{
      const tx=TX[v.t], list=tx.f(v.m);
      asi.innerHTML=asiento(list);
      /* cuentas T: saldo inicial (SI) y movimientos */
      const mov={};
      list.forEach(a=>a.rows.forEach(r=>{ if(r[2]<=0.004) return; (mov[r[0]]=mov[r[0]]||{d:[],h:[]})[r[1]].push(['('+a.n+')',r[2]]) }));
      let th='';
      Object.keys(mov).forEach(k=>{
        const d=mov[k].d.slice(), h=mov[k].h.slice();
        if(INI[k]) (nat(k)==='d'?d:h).unshift(['SI',INI[k]]);
        th+=cuentaT(A[k][0],A[k][1],d,h);
      });
      ts.innerHTML='<p class="k-muted">Cuentas T (SI = saldo inicial; entre paréntesis, el número del asiento):</p><div class="ctas-t">'+th+'</div>';
      /* ecuación contable antes y después */
      const tot=sal=>{const t={a:0,p:0,pn:0,i:0,g:0,c:0};
        Object.keys(sal).forEach(k=>{const e=A[k][1], s=sal[k]; /* s = debe − haber */
          if(e==='act'||e==='act-') t.a+=s; else if(e==='pas') t.p-=s; else if(e==='pn') t.pn-=s; else if(e==='ing'||e==='ing-') t.i-=s; else if(e==='gas') t.g+=s; else t.c+=s });
        return t};
      const s0={}; Object.keys(INI).forEach(k=>s0[k]=nat(k)==='d'?INI[k]:-INI[k]);
      const s1=Object.assign({},s0); list.forEach(a=>a.rows.forEach(r=>{s1[r[0]]=(s1[r[0]]||0)+(r[1]==='d'?r[2]:-r[2])}));
      const row=(lab,t)=>'<div class="lbl">'+lab+'</div><div class="ecu">'+ecuBox('act','Activo',t.a)+'<span>=</span>'+ecuBox('pas','Pasivo',t.p)+'<span>+</span>'+ecuBox('pn','Patrimonio',t.pn)+
        '<span>+ (</span>'+ecuBox('ing','Ingresos',t.i)+'<span>'+M+'</span>'+ecuBox('gas','Gastos',t.g)+'<span>'+M+'</span>'+ecuBox('ccv','CCV',t.c)+'<span>)</span></div>';
      const t0=tot(s0), t1=tot(s1), lado=r2(t1.p+t1.pn+t1.i-t1.g-t1.c);
      ecu.innerHTML=row('Antes',t0)+row('Después',t1)+'<div class="msg ok">'+num(t1.a,2)+' = '+num(lado,2)+': la ecuación sigue cuadrando, porque en cada asiento el debe es igual al haber.</div>';
      const sd=list.map(a=>a.rows.filter(r=>r[1]==='d').reduce((s,r)=>s+r[2],0));
      out.innerHTML='<div class="big">'+list.map((a,i)=>'Asiento '+a.n+': debe '+S(sd[i])+' = haber '+S(sd[i])).join(' · ')+'</div><div>'+tx.why+'</div>';
    });
    body.append(out,asi,ts,ecu);
  });

  /* ======================= ASIENTOS: práctica de elementos y lados ======================= */
  const CTAS=[
    ['Efectivo','act','Es dinero de la empresa (caja y bancos).'],
    ['Cuentas por cobrar comerciales','act','Es el derecho a cobrarles a los clientes por ventas.'],
    ['Entregas a rendir cuenta','act','Es dinero entregado a un trabajador que todavía debe sustentarlo: mientras no rinda, la empresa tiene el derecho a que lo justifique o lo devuelva.'],
    ['Anticipo a proveedores','act','Es el derecho a recibir la mercadería que ya se pagó por adelantado.'],
    ['Cuentas por cobrar al personal','act','Es lo que un trabajador le debe a la empresa (por ejemplo, gastos personales en un viaje o un préstamo al personal).'],
    ['Cuentas por cobrar diversas','act','Es un derecho de cobro que no viene de vender mercadería (por ejemplo, la venta de un activo fijo).'],
    ['Mercadería','act','Son los bienes que la empresa tiene para vender.'],
    ['Mercadería en tránsito','act','Es mercadería ya comprada que todavía no llega a los almacenes (importaciones).'],
    ['Gastos pagados por adelantado','act','Es un servicio pagado que todavía no se consume (alquiler, seguro, publicidad).'],
    ['Muebles y enseres','act','Es un activo fijo que la empresa usa.'],
    ['Depreciación acumulada','act-','Resta del activo fijo: muestra cuánto de su costo ya se consumió.'],
    ['Estimación de cobranza dudosa','act-','Resta de las cuentas por cobrar: lo que se estima que no se cobrará.'],
    ['Cuentas por pagar comerciales','pas','Es la deuda con los proveedores de mercadería.'],
    ['Anticipo de clientes','pas','Es la obligación de entregar mercadería que el cliente ya pagó (o una nota de crédito a favor del cliente).'],
    ['Préstamo por pagar','pas','Es la deuda con el banco.'],
    ['Tributos por pagar','pas','Es la deuda con el Estado.'],
    ['Sueldos por pagar','pas','Es la deuda con los trabajadores.'],
    ['Dividendos por pagar','pas','Es la deuda con los accionistas por dividendos ya declarados.'],
    ['Intereses por pagar','pas','Es la deuda por intereses ya devengados que todavía no se pagan.'],
    ['Ingresos cobrados por adelantado','pas','Es dinero cobrado por algo que todavía no se entrega: la empresa debe el bien o el servicio.'],
    ['Capital social','pn','Es lo que aportaron los socios.'],
    ['Reserva legal','pn','Es utilidad que se separa por ley (10 % de la utilidad neta, con tope de 20 % del capital).'],
    ['Resultados acumulados','pn','Son las utilidades de años anteriores que no se repartieron.'],
    ['Ventas','ing','Es el ingreso por vender mercadería.'],
    ['Ingreso por donaciones','ing','Recibir algo gratis aumenta el patrimonio: es un ingreso.'],
    ['Utilidad en venta de activo fijo','ing','Es la ganancia al vender un activo fijo por más de su valor en libros (costo − depreciación acumulada).'],
    ['Devoluciones y rebajas sobre ventas','ing-','Resta de las ventas: es una venta que se deshace o se rebaja.'],
    ['Gasto por sueldos','gas','Es el consumo del trabajo del personal.'],
    ['Viáticos','gas','Son los gastos de viaje sustentados (hospedaje, movilidad, alimentación).'],
    ['Descuento por pronto pago concedido','gas','Criterio del curso: es un gasto en el asiento; en el estado de resultados resta de las ventas brutas.'],
    ['Fletes sobre ventas','gas','Es el costo de llevar la mercadería al cliente: gasto de ventas, no costo de la mercadería.'],
    ['Gasto por intereses','gas','Es el costo del dinero prestado (partida financiera).'],
    ['Gasto por donaciones','gas','Regalar algo reduce el patrimonio: es un gasto.'],
    ['Compras','ccv','En el sistema periódico la mercadería comprada se registra en Compras, que forma el costo de ventas.'],
    ['Fletes sobre compras','ccv','Es lo que cuesta traer la mercadería comprada: se suma al costo de ventas.'],
    ['Devoluciones y rebajas sobre compras','ccv','Es una cuenta del costo de ventas que resta de Compras.',true],
    ['Descuento por pronto pago obtenido','ccv','Criterio del curso: es una cuenta del costo de ventas que resta de Compras.',true]
  ];
  const natC=c=>c[3]?'h':NAT[c[1]];
  const lado=s=>s==='d'?'debe':'haber';
  SB.widget('as-quiz',body=>{
    U.quiz(body,()=>{
      const c=U.pick(CTAS), n=natC(c);
      if(Math.random()<0.55){
        const otros=U.shuffle(Object.keys(EL).filter(e=>e!==c[1])).slice(0,3);
        const ops=U.shuffle([c[1]].concat(otros));
        return {q:'¿Qué elemento es la cuenta <b>'+c[0]+'</b>?',options:ops.map(e=>EL[e]),answer:ops.indexOf(c[1]),
          explain:'<b>'+c[0]+'</b> es '+badge(c[1])+' ('+ELN[c[1]]+'). '+c[2]+' Aumenta por el <b>'+lado(n)+'</b>.'+(c[3]?' Ojo: aunque es CCV, resta del costo, por eso aumenta por el haber.':'')};
      }
      const sube=Math.random()<0.6, side=sube?n:(n==='d'?'h':'d');
      return {q:'La cuenta <b>'+c[0]+'</b> '+badge(c[1])+' <b>'+(sube?'aumenta':'disminuye')+'</b>. ¿Se registra en el debe o en el haber?',options:['Debe','Haber'],answer:side==='d'?0:1,
        explain:'Regla: activo, gasto, CCV e ingreso que resta aumentan por el debe; pasivo, patrimonio, ingreso y activo que resta aumentan por el haber. Lo que disminuye va al lado contrario. '+c[0]+' aumenta por el '+lado(n)+(c[3]?' (es un CCV que resta de Compras)':'')+', así que '+(sube?'al aumentar':'al disminuir')+' va al <b>'+lado(side)+'</b>.'};
    });
  });

  /* ======================= MERCADERÍA: calculadora de pronto pago ======================= */
  const dias=v=>v+(v===1?' día':' días');
  SB.widget('me-pronto',body=>{
    const out=U.h('div','iw-out'), asi=U.h('div','iw-scroll');
    U.controls(body,[
      {k:'t',type:'seg',label:'Operación:',options:[['c','Compra (pronto pago obtenido)'],['v','Venta (pronto pago concedido)']],value:'c'},
      {k:'F',label:'factura (S/)',min:1000,max:100000,step:500,value:20000,c:'blue',fmt:v=>num(v)},
      {k:'dv',label:'devolución',min:0,max:40,step:5,value:0,c:'orange',fmt:v=>v+' %'},
      {k:'a',label:'descuento <i>a</i>',min:1,max:15,step:1,value:10,c:'green',fmt:v=>v+' %'},
      {k:'b',label:'plazo <i>b</i>',min:5,max:30,step:1,value:15,c:'green',fmt:dias},
      {k:'n',label:'neto <i>n</i>',min:30,max:90,step:15,value:30,c:'purple',fmt:dias},
      {k:'d',label:'se paga en',min:1,max:90,step:1,value:12,c:'magenta',fmt:dias}],v=>{
      const compra=v.t==='c', F=v.F, R=r2(F*v.dv/100), base=r2(F-R), nn=Math.max(v.n,v.b+1);
      const ok=v.d<=v.b, D=ok?r2(base*v.a/100):0, paga=r2(base-D);
      const cond=v.a+'/'+v.b+', n/'+nn;
      const list=[];
      list.push(compra?{n:1,rows:[['com','d',F],['cxp','h',F]],glosa:'Por la compra de mercadería al crédito ('+cond+').'}
                      :{n:1,rows:[['cxc','d',F],['ven','h',F]],glosa:'Por la venta de mercadería al crédito ('+cond+').'});
      if(R>0) list.push(compra?{n:2,rows:[['cxp','d',R],['dvc','h',R]],glosa:'Por la devolución o rebaja obtenida del proveedor: baja la deuda.'}
                             :{n:2,rows:[['dvv','d',R],['cxc','h',R]],glosa:'Por la devolución o rebaja concedida al cliente: baja lo que nos debe.'});
      const k=list.length+1;
      list.push(compra?{n:k,rows:[['cxp','d',base],['ef','h',paga],['dppo','h',D]],glosa:'Por el pago a los '+dias(v.d)+(ok?', con descuento por pronto pago.':', sin descuento (ya pasó el plazo).'),hl:true}
                      :{n:k,rows:[['ef','d',paga],['dppc','d',D],['cxc','h',base]],glosa:'Por el cobro a los '+dias(v.d)+(ok?', con descuento por pronto pago.':', sin descuento (ya pasó el plazo).'),hl:true});
      asi.innerHTML=asiento(list);
      const msg=ok?'<div class="msg ok">Se paga a los '+dias(v.d)+' ≤ '+v.b+' días: el descuento aplica.</div>'
        :'<div class="msg '+(v.d>nn?'bad':'warn')+'">Se paga a los '+dias(v.d)+' &gt; '+v.b+' días: no hay descuento'+(v.d>nn?'; además ya venció el plazo neto de '+nn+' días.':'; se paga el total dentro del plazo neto de '+nn+' días.')+'</div>';
      out.innerHTML='<div class="lbl">Condición '+cond+'</div><div>«'+cond+'» se lee: <b class="k-green">'+v.a+' %</b> de descuento si se paga dentro de <b class="k-green">'+v.b+' días</b>; si no, el total vence a los <b class="k-purple">'+nn+' días</b>.</div>'+
        (v.n<=v.b?'<div class="k-muted">El plazo neto tiene que ser mayor que el del descuento: se usa n/'+nn+'.</div>':'')+msg+
        '<div>Base = factura '+M+' devolución = '+num(F,2)+' '+M+' '+num(R,2)+' = <b>'+num(base,2)+'</b></div>'+
        (ok?'<div class="big">Descuento = '+num(base,2)+' × '+v.a+' % = <b class="'+(compra?'k-orange':'k-magenta')+'">'+num(D,2)+'</b></div>':'')+
        '<div>'+(compra?'Sale de Efectivo':'Entra a Efectivo')+': <b class="k-blue">'+num(paga,2)+'</b></div>'+
        '<div class="k-muted">'+(compra?'Criterio del curso: el descuento obtenido es una cuenta <b>CCV</b> (va al haber y resta en el costo de ventas).':'Criterio del curso: el descuento concedido es un <b>gasto</b> en el asiento (va al debe) y en el estado de resultados resta de las ventas brutas.')+
        ' Trampa de examen: el % se aplica sobre lo que realmente se paga, después de devoluciones y rebajas, no sobre la factura original.</div>';
    });
    body.append(out,asi);
  });

  /* ======================= MERCADERÍA: práctica ======================= */
  const uniq=(ans,traps)=>{const o=[ans];traps.forEach(t=>{if(o.length<4&&t>0&&!o.some(x=>Math.abs(x-t)<0.005))o.push(t)});let k=1;while(o.length<4){const t=r2(ans+k*500);if(!o.includes(t))o.push(t);k++}return o};
  SB.widget('me-quiz',body=>{
    U.quiz(body,()=>{
      const tipo=U.pick(['pago','pago','base','debe','devol','flete','contado','concedido']);
      if(tipo==='pago'||tipo==='concedido'){
        const X=U.rnd(10,60)*1000, a=U.pick([2,3,5,10,15]), b=U.pick([10,15,30]), n=U.pick([30,45,60,90].filter(x=>x>b)), d=Math.random()<0.6?U.rnd(2,b):U.rnd(b+1,n);
        const ok=d<=b, D=r2(X*a/100), ans=ok?r2(X-D):X;
        const ops=uniq(ans,[ok?X:r2(X-D),r2(X+D),r2(X-a),D]), sh=U.shuffle(ops);
        const venta=tipo==='concedido';
        return {q:(venta?'Se vende mercadería al crédito por '+S(X)+' con condición ('+a+'/'+b+', n/'+n+'). El cliente paga a los '+d+' días. ¿Cuánto entra a Efectivo?'
                        :'Se compra mercadería al crédito por '+S(X)+' con condición ('+a+'/'+b+', n/'+n+') y se paga a los '+d+' días. ¿Cuánto sale de Efectivo?'),
          options:sh.map(S),answer:sh.indexOf(ans),
          explain:ok?'Se paga a los '+d+' días ≤ '+b+': aplica el descuento de '+a+' % → '+num(X,2)+' × '+a+' % = '+num(D,2)+'. Efectivo: '+num(X,2)+' '+M+' '+num(D,2)+' = <b>'+num(ans,2)+'</b>. El descuento es '+(venta?'<b>Descuento por pronto pago concedido</b> (Gas, al debe).':'<b>Descuento por pronto pago obtenido</b> (CCV, al haber).')
                    :'Se paga a los '+d+' días &gt; '+b+': ya no hay descuento y se paga el total, <b>'+num(X,2)+'</b>, dentro del plazo neto de '+n+' días.'};
      }
      if(tipo==='base'){
        const X=U.rnd(10,50)*1000, R=U.rnd(1,8)*500, a=U.pick([5,10,15]), b=U.pick([10,15,30]), base=X-R, ans=r2(base*a/100);
        const sh=U.shuffle(uniq(ans,[r2(X*a/100),r2(R*a/100),r2(base*(100-a)/100)]));
        return {q:'Se compra mercadería al crédito por '+S(X)+' ('+a+'/'+b+', n/60). Días después se devuelven '+S(R)+' de esa mercadería y luego se paga dentro del plazo del descuento. ¿Cuánto es el descuento por pronto pago obtenido?',
          options:sh.map(S),answer:sh.indexOf(ans),
          explain:'El descuento se calcula sobre lo que se paga: la deuda ya bajó por la devolución. Base = '+num(X,2)+' '+M+' '+num(R,2)+' = '+num(base,2)+'; descuento = '+num(base,2)+' × '+a+' % = <b>'+num(ans,2)+'</b>. Calcularlo sobre la factura original es la trampa típica.'};
      }
      if(tipo==='debe'){
        const X=U.rnd(5,40)*1000, cred=Math.random()<0.5;
        const ops=U.shuffle(['Compras','Mercadería','Costo de ventas',cred?'Cuentas por pagar comerciales':'Efectivo']);
        return {q:'Sistema periódico. Se compra mercadería '+(cred?'al crédito':'al contado')+' por '+S(X)+'. ¿Qué cuenta va al debe?',options:ops,answer:ops.indexOf('Compras'),
          explain:'En el sistema periódico la compra se carga a <b>Compras</b> '+badge('ccv')+'. Mercadería no se toca hasta el cierre (inventario final) y el costo de ventas se calcula al final del periodo. Al haber va '+(cred?'Cuentas por pagar comerciales (Pas)':'Efectivo (Act)')+'.'};
      }
      if(tipo==='devol'){
        const X=U.rnd(2,15)*500, cobrada=Math.random()<0.5;
        const ops=U.shuffle(['Anticipo de clientes','Cuentas por cobrar comerciales','Efectivo','Ventas']), ans=cobrada?'Anticipo de clientes':'Cuentas por cobrar comerciales';
        return {q:'Un cliente devuelve mercadería por '+S(X)+'. '+(cobrada?'La venta ya estaba cobrada y no se le devuelve el dinero: queda como nota de crédito para una compra futura.':'La venta era al crédito y el cliente todavía no la paga.')+' Al debe va Devoluciones y rebajas sobre ventas (Ing-). ¿Qué cuenta va al haber?',
          options:ops,answer:ops.indexOf(ans),
          explain:cobrada?'El cliente ya pagó y no recibe su dinero: la empresa le debe esa mercadería. Es <b>Anticipo de clientes</b> '+badge('pas')+' (así lo resuelve la PC3 2025-2). Si se le devolviera el dinero, sería Efectivo.'
                         :'El cliente todavía debe la venta: la devolución reduce lo que nos debe, <b>Cuentas por cobrar comerciales</b> '+badge('act')+' al haber.'};
      }
      if(tipo==='flete'){
        const ven=Math.random()<0.5, X=U.rnd(2,12)*100;
        const ops=U.shuffle(['Gas','CCV','Act','Ing-']), ans=ven?'Gas':'CCV';
        return {q:'Se pagan '+S(X)+' de fletes '+(ven?'para llevar la mercadería vendida hasta el almacén del cliente':'para traer la mercadería comprada hasta nuestro almacén')+'. ¿Qué elemento es la cuenta de fletes?',options:ops,answer:ops.indexOf(ans),
          explain:ven?'Llevar la mercadería al cliente es un gasto de ventas: <b>Fletes sobre ventas</b> '+badge('gas')+'.':'Traer la mercadería es parte de lo que cuesta comprarla: <b>Fletes sobre compras</b> '+badge('ccv')+', se suma a Compras en el costo de ventas.'};
      }
      const X=U.rnd(5,60)*1000;
      const A1='Cuentas por cobrar comerciales (debe) / Ventas (haber)', ops=U.shuffle([A1,'Efectivo (debe) / Ventas (haber)','Efectivo (debe) / Cuentas por cobrar comerciales (haber)','Ventas (debe) / Efectivo (haber)']);
      return {q:'Se vende mercadería al contado por '+S(X)+'. Con el criterio del curso, ¿cuál es el <b>primer</b> asiento?',options:ops,answer:ops.indexOf(A1),
        explain:'Criterio de los solucionarios 2025-2 y 2026-1: la venta se registra primero en <b>Cuentas por cobrar comerciales</b> contra Ventas, y el cobro va en un segundo asiento: Efectivo (debe) / Cuentas por cobrar comerciales (haber), ambos por '+num(X,2)+'.'};
    });
  });

  /* ======================= COMPROBACIÓN: ¿qué errores detecta el balance? ======================= */
  SB.widget('bc-errores',body=>{
    const BASE=[
      {n:1,rows:[['ef','d',10000],['cap','h',10000]],glosa:'Aporte de los socios en efectivo.'},
      {n:2,rows:[['com','d',4500],['cxp','h',4500]],glosa:'Compra de mercadería al crédito.'},
      {n:3,rows:[['cxc','d',7200],['ven','h',7200]],glosa:'Venta de mercadería.'},
      {n:4,rows:[['ef','d',7200],['cxc','h',7200]],glosa:'Cobro de la venta.'},
      {n:5,rows:[['sue','d',1800],['ef','h',1800]],glosa:'Pago de sueldos.'},
      {n:6,rows:[['cxp','d',2000],['ef','h',2000]],glosa:'Pago parcial al proveedor.'}];
    const ERR={
      no:{l:'Sin error',f:j=>j,det:null,t:'El diario está bien: cada asiento cuadra y el balance de comprobación también.'},
      omit:{l:'Asiento omitido',f:j=>j.filter(a=>a.n!==5),det:false,t:'No se registró el asiento 5 (sueldos). Faltan 1 800 en el debe y 1 800 en el haber: los totales bajan igual en los dos lados y el balance <b>cuadra</b>. El balance de comprobación no detecta omisiones; se descubren revisando los documentos.'},
      dup:{l:'Asiento repetido',f:j=>{const o=j.slice();o.splice(2,0,Object.assign({},j[1],{n:'2 bis',hl:true}));return o},det:false,t:'El asiento 2 se registró dos veces. Sobran 4 500 en el debe y 4 500 en el haber: el balance <b>cuadra</b> aunque Compras y Cuentas por pagar están infladas.'},
      cta:{l:'Cuenta equivocada',f:j=>j.map(a=>a.n===5?{n:5,rows:[['alq','d',1800],['ef','h',1800]],glosa:'Pago de sueldos (cargado por error a Gasto por alquileres).',hl:true}:a),det:false,t:'El sueldo se cargó a Gasto por alquileres. El monto está en el lado correcto, solo en otra cuenta: el balance <b>cuadra</b>. Este error se ve leyendo los saldos (un alquiler que no existe).'},
      inv:{l:'Debe y haber invertidos',f:j=>j.map(a=>a.n===6?{n:6,rows:[['ef','d',2000],['cxp','h',2000]],glosa:'Pago al proveedor (con el debe y el haber invertidos).',hl:true}:a),det:false,t:'En el asiento 6 se cargó Efectivo y se abonó Cuentas por pagar. Sigue habiendo 2 000 al debe y 2 000 al haber: el balance <b>cuadra</b>, pero Efectivo queda 4 000 más alto y la deuda 4 000 más alta de lo real (el doble del monto).'},
      pase:{l:'Montos distintos',f:j=>j.map(a=>a.n===3?{n:3,rows:[['cxc','d',7200],['ven','h',7000]],glosa:'Venta (al haber se pasó 7 000 en vez de 7 200).',hl:true}:a),det:true,t:'En el asiento 3 el debe dice 7 200 y el haber 7 000. El asiento no cuadra y el balance tampoco: la diferencia es <b>200</b>. Este error sí lo detecta el balance de comprobación.'},
      tra:{l:'Dígitos cambiados',f:j=>j.map(a=>a.n===2?{n:2,rows:[['com','d',5400],['cxp','h',4500]],glosa:'Compra (al debe se escribió 5 400 en vez de 4 500).',hl:true}:a),det:true,t:'En el asiento 2 se escribió 5 400 en vez de 4 500 solo en el debe. El balance <b>no cuadra</b> y la diferencia es 900. Pista: cuando dos dígitos se intercambian, la diferencia siempre es múltiplo de 9 (900 ÷ 9 = 100).'}
    };
    const CORTO={cxc:'Cuentas por cobrar com.',cxp:'Cuentas por pagar com.'};
    const out=U.h('div','iw-out'), dia=U.h('div','iw-scroll'), bc=U.h('div','iw-scroll');
    U.controls(body,[{k:'e',type:'seg',label:'Error:',options:Object.keys(ERR).map(k=>[k,ERR[k].l]),value:'no'}],v=>{
      const E=ERR[v.e], j=E.f(BASE);
      dia.innerHTML='<p class="lbl">Libro diario</p>'+asiento(j);
      const ord=['ef','cxc','cxp','cap','ven','com','sue','alq'], sum={};
      j.forEach(a=>a.rows.forEach(r=>{const s=sum[r[0]]=sum[r[0]]||{d:0,h:0};s[r[1]]+=r[2]}));
      let T={d:0,h:0,sd:0,sa:0}, rows='';
      ord.filter(k=>sum[k]).forEach(k=>{const s=sum[k], x=r2(s.d-s.h);T.d+=s.d;T.h+=s.h;if(x>0)T.sd+=x;else T.sa-=x;
        rows+='<tr><td class="c-'+ELC[A[k][1]]+'">'+(CORTO[k]||A[k][0])+'</td><td class="n">'+(s.d?num(s.d,2):'')+'</td><td class="n">'+(s.h?num(s.h,2):'')+'</td><td class="n">'+(x>0?num(x,2):'')+'</td><td class="n">'+(x<0?num(-x,2):'')+'</td></tr>'});
      bc.innerHTML='<p class="lbl">Balance de comprobación</p><div class="ctab-wrap"><table class="ctab sticky"><thead><tr><th>Cuenta</th><th class="n">Sumas<br>debe</th><th class="n">Sumas<br>haber</th><th class="n">Saldo<br>deudor</th><th class="n">Saldo<br>acreedor</th></tr></thead><tbody>'+rows+
        '<tr class="tot"><td>Total</td><td class="n">'+num(T.d,2)+'</td><td class="n">'+num(T.h,2)+'</td><td class="n">'+num(T.sd,2)+'</td><td class="n">'+num(T.sa,2)+'</td></tr></tbody></table></div><p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>';
      const dif=r2(Math.abs(T.d-T.h)), cuadra=dif<0.005;
      out.innerHTML=(cuadra?'<div class="big k-green">Cuadra: sumas '+num(T.d,2)+' = '+num(T.h,2)+' y saldos '+num(T.sd,2)+' = '+num(T.sa,2)+'</div>'
                          :'<div class="big" style="color:var(--red)">No cuadra: diferencia S/&nbsp;'+num(dif,2)+'</div>')+
        '<div>'+E.t+'</div>'+(E.det===false?'<div class="msg warn">El balance de comprobación cuadra, pero hay un error. Que cuadre no garantiza que todo esté bien.</div>':'')+
        '<div class="k-muted">El balance de comprobación solo detecta los errores que rompen la igualdad debe = haber (montos distintos en los dos lados, un pase al mayor incompleto o una suma mal hecha).</div>';
    });
    body.append(out,dia,bc);
  });

  /* ======================= COMPROBACIÓN: práctica de saldos ======================= */
  const TQ=[['Efectivo','act'],['Cuentas por cobrar comerciales','act'],['Mercadería','act'],['Anticipo a proveedores','act'],['Compras','ccv'],['Gasto por sueldos','gas'],
    ['Cuentas por pagar comerciales','pas'],['Préstamo por pagar','pas'],['Anticipo de clientes','pas'],['Ventas','ing'],['Capital social','pn'],['Depreciación acumulada','act-'],['Descuento por pronto pago obtenido','ccv',true]];
  SB.widget('bc-quiz',body=>{
    U.quiz(body,()=>{
      const c=U.pick(TQ), n=c[2]?'h':NAT[c[1]];
      const nm=U.rnd(2,3), nc=U.rnd(1,2);
      let big=[], small=[];
      for(let i=0;i<nm;i++) big.push(U.rnd(5,60)*100);
      const sb=big.reduce((s,x)=>s+x,0);
      for(let i=0;i<nc;i++) small.push(U.rnd(2,Math.max(3,Math.floor(sb/100/(nc+1))))*100);
      if(c[1]==='ing'||c[1]==='pn'||c[1]==='act-'||c[2]) { if(Math.random()<0.7) small=[] }
      const d=n==='d'?big:small, h=n==='d'?small:big;
      const sd=d.reduce((s,x)=>s+x,0), sh=h.reduce((s,x)=>s+x,0), s=sd-sh, val=Math.abs(s), side=s>=0?'deudor':'acreedor', otro=s>=0?'acreedor':'deudor';
      let k=0; const ref=()=>'('+(++k)+')';
      const cuerpo='<div class="ctas-t">'+cuentaT(c[0],c[1],d.map(x=>[ref(),x]),h.map(x=>[ref(),x]),true)+'</div>';
      const L=(v,sd2)=>S(v)+' '+sd2;
      const cand=[L(val,side),L(val,otro),L(sd+sh,side),L(Math.max(sd,sh),side)];
      const ops=[...new Set(cand)]; while(ops.length<4) ops.push(L(val+100*ops.length,side));
      const sh2=U.shuffle(ops);
      return {q:'¿Cuál es el saldo de esta cuenta y en qué columna del balance de saldos va?'+cuerpo,options:sh2,answer:sh2.indexOf(L(val,side)),
        explain:'Sumas: debe '+num(sd,2)+', haber '+num(sh,2)+'. El saldo es la diferencia ('+num(Math.max(sd,sh),2)+' '+M+' '+num(Math.min(sd,sh),2)+' = '+num(val,2)+') y va en el lado que suma más: saldo <b>'+side+'</b> de <b>'+num(val,2)+'</b>. '+
          c[0]+' es '+badge(c[1])+' y aumenta por el '+lado(n)+', así que lo normal es que tenga saldo '+(n==='d'?'deudor':'acreedor')+'. El saldo no se suma: se resta.'};
    });
  });
})();
