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
