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
