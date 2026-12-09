"use strict";
const $ = id => document.getElementById(id);
const names = {overview:"Genel bakış", charts:"Grafikler", decisions:"Kategori kararları", memory:"Hafıza", files:"Çıktılar"};
const roles = {makine:"Makine kodu", urun:"Ürün kodu", kategori:"Kategori", olcum:"Ölçüm"};
const metrics = {medyan:"Medyan", iqr:"IQR", p90:"P90", istikrar_skoru:"Skor", adet:"Ölçüm adedi"};
const number = new Intl.NumberFormat("tr-TR",{maximumSignificantDigits:6});
const fmt = v => v == null ? "—" : number.format(v);
let decisionType="";
let data, page="memory", metric="medyan", revision=0, busy=false;
function node(tag, text, cls) {
  const e=document.createElement(tag);
  if(text!=null) e.textContent=text;
  if(cls) e.className=cls;
  return e;
}
function options(select, entries) {
  select.replaceChildren(...entries.map(([v,label])=>new Option(label,v)));
}
function values(rows,k) {
  return [...new Set(rows.map(r=>r[k]))].sort((a,b)=>a.localeCompare(b,"tr",{numeric:true}));
}
function fill(id,list,all) {
  const select=$(id), old=select.value;
  options(select,[["",all],...list.map(v=>[v,v])]);
  if(list.includes(old)) select.value=old;
}
function filterRows() {
  const m=$("machine").value,p=$("product").value,c=$("category").value;
  const level=m && p ? "makine_urun" : m ? "makine" : p ? "urun" : "genel";
  const matches=r=>(!m||r.makine===m)&&(!p||r.urun===p)&&(!c||r.kategori===c);
  const rows=data.siralar.filter(r=>r.duzey===level && matches(r) && r.adet>0);
  const pairs=data.siralar.filter(r=>r.duzey==="makine_urun" && matches(r) && r.adet>0);
  const decisions=data.oneriler.filter(r=>(!m||r.Makine===m)&&(!p||r["Ürün"]===p)&&
    (!c||r["Deneme adayı"]===c||r["Önerilen kategori"]===c));
  return {rows,pairs,decisions};
}
function updateFilters() {
  const pairs=data.siralar.filter(r=>r.duzey==="makine_urun"&&r.adet>0);
  fill("machine",values(pairs,"makine"),"Tüm makineler");
  const byM=pairs.filter(r=>!$("machine").value||r.makine===$("machine").value);
  fill("product",values(byM,"urun"),"Tüm ürünler");
  const byP=byM.filter(r=>!$("product").value||r.urun===$("product").value);
  fill("category",values(byP,"kategori"),"Tüm kategoriler");
}
function card(title) {
  const e=node("section",null,"card"), head=node("div",null,"cardhead");
  head.append(node("h2",title)); e.append(head); return e;
}
function changePage(key) {
  page=key; render();
  window.scrollTo({top:0});
}
function table(headers, rows) {
  const wrap=node("div",null,"scroll"), t=node("table"), h=t.createTHead().insertRow();
  headers.forEach(v=>h.append(node("th",v)));
  const body=t.createTBody();
  rows.forEach(row=>{const tr=body.insertRow();row.forEach(v=>tr.append(node("td",v??"—")));});
  wrap.append(t);
  if(!rows.length) wrap.append(node("p","Bu seçimde kayıt bulunamadı.","empty"));
  return wrap;
}
function chart(rows) {
  const e=card("Kategori karşılaştırması"), select=node("select");
  select.setAttribute("aria-label","Grafik ölçütü");options(select,Object.entries(metrics)); select.value=metric;
  select.onchange=()=>{metric=select.value;render();};e.firstChild.append(select);
  const descriptions={
    medyan:"Medyan, sıralı ölçümlerin ortasındaki değerdir. Ölçüm sayısı çiftse ortadaki iki değerin ortalaması alınır.",
    iqr:"IQR = Q75 − Q25. Ölçümlerin ortadaki %50’sinin kapladığı aralığın genişliğidir.",
    p90:"P90, ölçümlerin 90. yüzdelik değeridir.",
    istikrar_skoru:"Skor = medyan + 0,5 × IQR. En düşük skor ilk sırayı alır. Deneme kararı için medyan ve IQR de karşılaştırılır.",
    adet:"Seçtiğin makine ve ürün kapsamındaki ölçüm sayısını kategori başına gösterir."
  };
  e.append(node("p",descriptions[metric]));
  const bars=node("div",null,"bars"), eligible=rows.filter(r=>r[metric]!=null);
  const low=Math.min(0,...eligible.map(r=>r[metric])), high=Math.max(0,...eligible.map(r=>r[metric]));
  const scale=high-low||1;
  for(const r of eligible){
    const row=node("div",null,"barrow"), track=node("div",null,"track"), bar=node("div",null,"fill");
    bar.style.width=Math.abs(r[metric])/scale*100+"%";
    bar.style.marginLeft=(Math.min(r[metric],0)-low)/scale*100+"%";
    track.append(bar);row.append(node("span",r.kategori),track,node("b",fmt(r[metric])));bars.append(row);
  }
  if(!eligible.length) bars.append(node("p","Gösterilecek ölçüm yok."));
  e.append(bars);return e;
}
function decisionCard(rows,full) {
  const visible=full
    ? rows.filter(r=>!decisionType || r.Karar===decisionType)
    : rows.filter(r=>r.Karar==="Kontrollü dene");
  const e=card(full ? "Kategori kararları" : "Kontrollü dene ("+fmt(visible.length)+")");
  if(full) {
    const label=node("label","Karar türü"), select=node("select");
    select.id="decision-type";
    options(select,[["","Tüm kararlar"],...["Kontrollü dene","Karşılaştırmalı ölç","Seçimi ertele"].map(v=>[v,v])]);
    select.value=decisionType;
    select.onchange=()=>{
      decisionType=select.value;
      render();
      $("decision-type").focus();
    };
    label.append(select);
    e.firstChild.append(label);
    e.append(node("p","Kararlar aynı makine ve üründe yeterli ölçümü olan kategorilere dayanır. Kategori seçersen yalnızca o kategorinin deneme adayı olduğu satırları görürsün."));
    e.append(table(["Makine","Ürün","Karar","Deneme adayı","Gerekçe"],visible.map(r=>[r.Makine,r["Ürün"],r.Karar,r["Deneme adayı"]||"—",r["Gerekçe"]])));
  } else {
    for(const r of visible){
      const box=node("div",null,"decision");
      box.append(node("span",r["Önerilen kategori"],"pill"),
        node("strong",r.Makine+" / "+r["Ürün"]),node("p",r["Gerekçe"]));e.append(box);
    }
    if(!visible.length)e.append(node("p","Bu seçimde kontrollü deneme önerisi yok."));
    const more=node("button","Tüm kararları gör →","link");more.onclick=()=>{decisionType="";changePage("decisions");};e.append(more);
  }return e;
}
const graphNames=["Genel ölçüm dağılımı","Kapsam, medyan ve skor","Kategori birincilikleri","Grup medyanları","Skor dağılımı ve farklar","Birikimli ölçüm dağılımı"];
let memoryRequest=0;
function rankHistory(result){
  const panel=card("Arşivin tamamında kategori sıralaması");
  panel.append(node("p","Aynı makine, ürün ve uygun kategori kümesi için her farklı ölçüm grubu bir kez sayılır. Skor = medyan + 0,5 × IQR. İlk sıra en düşük skoru, son sıra en yüksek skoru gösterir. Kontrollü deneme kararı ayrıca medyan ve IQR’a dayanır."));
  const controls=node("div",null,"filters");
  const machine=node("select"), product=node("select");
  for(const [title,select] of [["Makine",machine],["Ürün",product]]){
    const label=node("label",title);label.append(select);controls.append(label);
  }
  options(machine,[["","Tüm makineler"],...values(result.tutarlilik,"makine").map(v=>[v,v])]);
  const body=node("div");panel.append(controls,body);
  function draw(){
    const groups=result.tutarlilik.filter(g=>(!machine.value||machine.value===g.makine)&&(!product.value||product.value===g.urun));
    const counts=groups.flatMap(g=>g.kapsam.map(k=>{
      const c=g.kategoriler[k];
      return [g.makine,g.urun,g.kapsam.join(", "),k,g.dosya,c.ilk||0,c.ilk_korunan||0,c.ilk_ortak||0,c.son||0,c.son_korunan||0,c.son_ortak||0,g.tam_esit,c.deneme||0];
    }));
    body.replaceChildren();
    function enSik(g,alan){
      const adet=Math.max(...g.kapsam.map(k=>g.kategoriler[k][alan]||0));
      if(!adet)return "Tek başına sıralanan yok";
      return g.kapsam.filter(k=>g.kategoriler[k][alan]===adet).join(", ")+" ("+adet+"/"+g.dosya+")";
    }
    if(groups.length){
      body.append(table(["Makine","Ürün","Uygun kategoriler","En sık tek başına ilk","En sık tek başına son"],
        groups.map(g=>[g.makine,g.urun,g.kapsam.join(", "),enSik(g,"ilk"),enSik(g,"son")])));
      body.append(node("h3","Kategoriye göre dosya sayıları"));
      body.append(node("p","“İlk sırayı korudu” ve “Son sırayı korudu” sütunları, IQR ağırlığı 0,25 ile 1 arasında hangi değeri alırsa alsın kategorinin yine tek başına ilk veya son kaldığı dosyaları sayar. Bu sayıları aynı satırdaki tek başına ilk ve son sayılarıyla karşılaştırın."));
    }
    body.append(table(["Makine","Ürün","Uygun kategoriler","Kategori","Dosya","Tek başına ilk","İlk sırayı korudu","Ortak ilk","Tek başına son","Son sırayı korudu","Ortak son","Tümü eşit","Kontrollü dene"],counts));
    const duplicates=groups.reduce((n,g)=>n+g.tekrar,0);
    body.append(node("p","Bu seçimde "+duplicates+" tekrarlanan grup atlandı. Arşivin tamamında ikiden az uygun kategorisi olan "+result.yetersiz+" dosya–grup kaydı sıralama dışında. Tüm skorlar eşitse ilk ve son sıra yerine “Tümü eşit” sayılır."));
  }
  function products(){
    const filtered=result.tutarlilik.filter(g=>!machine.value||machine.value===g.makine);
    options(product,[["","Tüm ürünler"],...values(filtered,"urun").map(v=>[v,v])]);draw();
  }
  machine.onchange=products;product.onchange=draw;products();return panel;
}
async function memoryView(out, id) {
  const request=++memoryRequest;
  out.replaceChildren(node("p","Hafıza okunuyor…","muted"));
  try{
    const response=await fetch("/api/hafiza"+(id?"?id="+encodeURIComponent(id):""));
    if(!response.ok)throw Error("Hafıza okunamadı.");
    const result=await response.json();
    if(page!=="memory" || request!==memoryRequest)return;
    const summary=card("Dosyalar arası karşılaştırma");
    out.replaceChildren(summary);
    if(!result.dosyalar.length){
      summary.append(node("p","Hafıza boş. Bir CSV yükleyip analizi tamamladığında ilk kayıt burada görünür."));
      return;
    }
    out.prepend(rankHistory(result));
    summary.append(node("p","Her makine ve ürün için aynı uygun kategorileri içeren önceki dosyalar karşılaştırılır. En az iki farklı kayıt ve dosyaların yarısından fazlasında aynı kontrollü deneme önerisi varsa geçmiş tercih gösterilir."));
    summary.append(node("p","Farklar seçilen dosyadan hesaplanır: geçmiş tercihin medyanı veya IQR değeri eksi o ölçütteki en düşük rakip değeri. Negatif fark geçmiş tercih lehinedir. Aynı ölçüm birimini kullanan dosyalarla çalışın. Örtüşen örneklemler desteği olduğundan yüksek gösterebilir."));
    const filter=node("label","Makine"), machine=node("select");
    options(machine,[["","Tüm makineler"],...values(result.gruplar,"makine").map(m=>[m,m])]);
    filter.append(machine);summary.append(filter);
    const body=node("div"), detail=card("Seçilen dosyanın ölçümleri");summary.append(body);out.append(detail);
    function draw(){
      const rows=result.gruplar.filter(g=>!machine.value||g.makine===machine.value);
      const predictions=rows.filter(g=>g.tahmin);
      const matches=predictions.filter(g=>g.tahmin===g.kategori).length;
      const coverage=predictions.length
        ? rows.length+" makine–ürün çiftinin "+predictions.length+" tanesi için geçmişten tercih oluştu. Bunların "+matches+" tanesinde aynı kategori bu dosyada da kontrollü deneme koşulunu sağladı."
        : "Bu seçimde geçmişten sınanabilecek bir kategori tercihi oluşmadı.";
      body.replaceChildren(node("p",coverage),table(["Makine","Ürün","Geçmiş dosya","Geçmiş kararları","Geçmiş tercih","Bu dosyadaki karar","Medyan farkı","IQR farkı","Hafızanın yorumu"],rows.map(g=>[
        g.makine,g.urun,g.gecmis,[...Object.entries(g.oylar).map(([k,n])=>k+" ("+n+")"),...(g.kararsiz?["Kontrollü deneme önerisi yok ("+g.kararsiz+")"]:[])].join(", ")||"—",
        g.tahmin||"—",g.kategori?g.karar+" · "+g.kategori:g.karar,fmt(g.medyan_farki),fmt(g.iqr_farki),g.yorum
      ])));
      body.append(node("h3","Geçmiş skorlardan kategori tahmini"));
      const forecasts=rows.flatMap(g=>g.skor_tahminleri.map(t=>[
        g.makine,g.urun,t.yon==="ilk"?"En düşük skor":"En yüksek skor",t.dosya,
        t.aday.join(", "),t.gozlenen.join(", "),t.sinanan,fmt(t.model_farki),fmt(t.siklik_farki)
      ]));
      if(forecasts.length){
        body.append(node("p","Model her CSV’de kategori skorundan o dosyadaki kategorilerin medyan skorunu çıkarır. Geçmişte bu farkın medyanı en düşük ve en yüksek olan kategorileri tahmin eder. Seçilen CSV eğitim dışında kalır."));
        body.append(table(["Makine","Ürün","Hedef","Geçmiş CSV","Model tahmini","Seçilen CSV’de sonuç","Sınanan CSV","Model hatası (puan)","Sıklık yöntemi hatası (puan)"],forecasts));
        body.append(node("p","En az 5 geçmiş CSV varsa her dosya bir kez eğitim dışında sınanır. Hata, seçilen kategorinin o dosyadaki hedef skordan ortalama uzaklığıdır. Küçük değer daha iyidir. Eşit tahminlerin hataları ortalanır. Sıklık yöntemi geçmişte en sık tek başına ilk veya son olan kategoriyi seçer."));
      }else{
        body.append(node("p","Tahmin için aynı makine, ürün ve uygun kategorileri içeren en az 3 farklı geçmiş CSV gerekir."));
      }
      detail.querySelector(".scroll")?.remove();
      detail.append(table(["Makine","Ürün","Kategori","Skor sırası","Skor","Adet","Medyan","IQR","P90"],rows.flatMap(g=>g.hucreler.map(c=>[
        g.makine,g.urun,c.kategori,fmt(c.sira),fmt(c.istikrar_skoru),fmt(c.adet),fmt(c.medyan),fmt(c.iqr),fmt(c.p90)
      ]))));
    }
    machine.onchange=draw;draw();
  }catch(err){if(page==="memory" && request===memoryRequest)out.replaceChildren(node("p",err.message));}
}
function render() {
  $("title").textContent=$("crumb").textContent=names[page];
  document.querySelectorAll("nav button").forEach(b=>b.classList.toggle("active",b.dataset.page===page));
  const out=$("content");out.replaceChildren();
  $("filters").style.display=(!data||page==="files"||page==="memory")?"none":"";
  $("source").hidden=page==="memory";
  if(page==="memory"){memoryView(out,$("batch-result").value);return;}
  if(!data){out.append(node("p",archiveStatus));return;}
  const {rows,pairs,decisions}=filterRows();
  const base="/api/arsiv/"+data.hafiza_id+"/";
  if(page==="overview"){
    const stats=node("div",null,"stats");
    for(const [label,v] of [["Ölçüm sayısı",rows.reduce((n,r)=>n+r.adet,0)],["Makine",values(pairs,"makine").length],["Ürün",values(pairs,"urun").length],["Kategori",rows.length]]){
      const stat=node("div",null,"stat");stat.append(node("small",label),node("strong",fmt(v)));stats.append(stat);
    }
    const g=node("div",null,"grid");
    g.append(chart(rows),decisionCard(decisions,false));out.append(stats,g);
  }else if(page==="decisions")out.append(decisionCard(decisions,true));
  else if(page==="charts"){
    out.append(chart(rows));
    const e=card("Kaynak dosyanın grafikleri");
    e.append(node("p","Bu görseller dosyanın tamamını kapsar. Üstteki karşılaştırma seçtiğin filtreleri kullanır."));
    const gallery=node("div",null,"gallery");
    for(const name of data.grafikler){
      const title=graphNames[Number(name.slice(0,2))-1]||name;
      const a=node("a");a.href=base+"grafikler/"+encodeURIComponent(name);a.target="_blank";a.rel="noopener";
      const img=node("img");img.src=a.href;img.alt=title;img.loading="lazy";a.append(img,node("span",title));gallery.append(a);
    }
    e.append(gallery);out.append(e);
  }else{
    const e=card("Analiz dosyalarını indir");e.append(node("p","İndirilen dosyalar tüm kaynak verinin sonuçlarını içerir."));
    for(const f of data.dosyalar){const a=node("a","↓　"+f,"download");a.href=base+encodeURIComponent(f);a.download=f;e.append(a);}out.append(e);
  }
}
function load(result, redraw=true) {
  data=result;
  decisionType="";
  $("source").textContent="Yüklenen dosya　·　"+data.kaynak;
  ["machine","product","category"].forEach(id=>$(id).value="");
  updateFilters();if(redraw)render();
}
function status(message,error=false) {$("errors").hidden=true;$("errors").replaceChildren();$("status").textContent=message;$("status").classList.toggle("error",error);}
async function post(path,body) {
  const cookie=document.cookie.split("; ").find(c=>c.startsWith("_xsrf="));
  if(cookie)body.set("_xsrf",decodeURIComponent(cookie.slice(6)));
  const res=await fetch(path,{method:"POST",body});
  if(!res.ok){const err=await res.json().catch(()=>({}));throw Object.assign(new Error(err.hata||("İstek tamamlanamadı ("+res.status+").")),{details:err});}
  return res.json();
}
let queue=[], archiveRequest=0, archiveFiles=[];
let archiveStatus="Arşiv okunuyor…";
function showArchiveList(files,selected){
  archiveFiles=files;
  options($("batch-result"),files.map(f=>[String(f.id),f.ad+" · #"+f.id]));
  $("batch-result").value=String(selected);
  $("batch-label").hidden=!files.length;
}
async function openArchive(id){
  const request=++archiveRequest;
  data=null;
  $("source").textContent="";
  archiveStatus="Kayıtlı analiz açılıyor…";
  render();
  try{
    const response=await fetch("/api/arsiv/"+id);
    if(!response.ok){
      const error=await response.json().catch(()=>({}));
      throw Error(error.hata||"Kayıtlı analiz açılamadı.");
    }
    const result=await response.json();
    if(request===archiveRequest)load(result,page!=="memory");
  }catch(err){
    if(request===archiveRequest){
      archiveStatus=err.message;
      if(page==="memory"){++memoryRequest;$("content").replaceChildren(node("p",archiveStatus));}
      else render();
    }
  }
}
async function startArchive(){
  const request=archiveRequest;
  try{
    const response=await fetch("/api/arsiv");
    if(!response.ok)throw Error("Arşiv listesi okunamadı.");
    const result=await response.json();
    if(request!==archiveRequest)return;
    if(result.dosyalar.length){
      const id=result.dosyalar[0].id;
      showArchiveList(result.dosyalar,id);
      await openArchive(id);
    }else{archiveStatus="Analiz görmek için ilk CSV dosyanızı yükleyin.";render();}
  }catch(err){if(request===archiveRequest)$("content").replaceChildren(node("p",err.message));}
}
function showIssue(file,err){
  const box=$("errors");
  box.hidden=false;
  box.append(node("p",file.name+" — "+err.message));
  if(err.details?.ornekler?.length){
    box.append(table(["Kayıt","Sütun","CSV’deki değer","Neden"],err.details.ornekler.map(r=>[
      r.kaynak_kayit_no,r.sutun,JSON.stringify(r.ham_hucre),r.hata])));
    const link=node("a","Hataları indir · "+file.name,"download");
    link.href=err.details.rapor;link.download="okuma_hatalari.csv";box.append(link);
  }
}
async function inspect(){
  const current=++revision, files=Array.from($("csv").files), groups=new Map();
  queue=[];
  $("mapping").replaceChildren();$("run").disabled=true;
  status(files.length?"Başlıklar okunuyor…":"CSV dosyalarını seçin.");
  for(const [index,file] of files.entries()){
    $("status").textContent=(index+1)+" / "+files.length+" · Başlıklar okunuyor: "+file.name;
    const body=new FormData();body.set("csv",file);body.set("ayirac",$("sep").value==="tab"?"\t":$("sep").value);
    try{
      if(file.size>32*1024*1024)throw Error("Dosya 32 MB sınırını aşıyor.");
      const r=await post("/api/basliklar",body);
      if(current!==revision)return;
      const key=JSON.stringify([...r.baslik].sort());
      if(!groups.has(key)){
        const section=node("fieldset"), legend=node("legend",file.name), selects={};
        section.append(legend);
        for(const [role,title] of Object.entries(roles)){
          const label=node("label",title), select=node("select");
          select.id=(groups.size?"map-"+groups.size+"-":"map-")+role;select.required=true;
          options(select,[["","Sütun seçin"],...r.baslik.filter(Boolean).map(h=>[h,h])]);
          select.value=r.baslik.includes(r.varsayilan[role])?r.varsayilan[role]:"";
          label.append(select);section.append(label);selects[role]=select;
        }
        $("mapping").append(section);
        groups.set(key,{selects,legend,files:[]});
      }
      const group=groups.get(key);group.files.push(file.name);
      group.legend.textContent=group.files.join(", ");
      queue.push({file,group,separator:r.ayirac});
    }catch(err){
      if(current!==revision)return;
      queue.push({file,error:err});showIssue(file,err);
    }
  }
  if(current!==revision||!files.length)return;
  const count=queue.filter(item=>item.group).length;
  $("status").textContent=count+" / "+files.length+" dosya analize hazır.";
  $("run").disabled=count===0;
}
$("batch-result").onchange=()=>openArchive($("batch-result").value);
$("form").onsubmit=async e=>{
  e.preventDefault();if(busy)return;
  for(const item of queue.filter(item=>item.group)){
    item.cols=Object.fromEntries(Object.entries(item.group.selects).map(([k,el])=>[k,el.value]));
    if(new Set(Object.values(item.cols)).size!==4){
      $("status").textContent=item.file.name+" için her alana farklı bir sütun seçin.";return;
    }
  }
  busy=true;Array.from($("form").elements).forEach(el=>el.disabled=true);
  status("Analiz başlıyor…");
  const results=[];
  try{
    for(const [index,item] of queue.entries()){
      $("status").textContent=(index+1)+" / "+queue.length+" · "+item.file.name;
      if(item.error){showIssue(item.file,item.error);continue;}
      const body=new FormData();
      body.set("csv",item.file);body.set("ayirac",item.separator);body.set("sutunlar",JSON.stringify(item.cols));
      try{results.push(await post("/api/analiz",body));}
      catch(err){showIssue(item.file,err);}
    }
    const failed=queue.length-results.length;
    $("status").textContent=results.length+" dosya analiz edildi. "+failed+" dosyada hata.";
    if(results.length){
      ++archiveRequest;
      const files=new Map(archiveFiles.map(f=>[f.id,f]));
      for(const r of results)files.set(r.hafiza_id,{id:r.hafiza_id,ad:r.kaynak});
      showArchiveList([...files.values()].sort((a,b)=>b.id-a.id),results[results.length-1].hafiza_id);
      page="overview";
      load(results[results.length-1]);
    }
    if(!failed)$("dialog").close();
  }finally{
    busy=false;Array.from($("form").elements).forEach(el=>el.disabled=false);
  }
};
$("upload").onclick=()=>$("dialog").showModal();$("close").onclick=()=>$("dialog").close();
$("dialog").oncancel=e=>{if(busy)e.preventDefault();};
$("csv").onchange=$("sep").onchange=inspect;
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>changePage(b.dataset.page));
for(const id of ["machine","product","category"])$(id).onchange=()=>{updateFilters();render();};
$("reset").onclick=()=>{decisionType="";for(const id of ["machine","product","category"])$(id).value="";updateFilters();render();};
startArchive();
