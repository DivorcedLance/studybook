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
