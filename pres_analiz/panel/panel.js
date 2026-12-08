"use strict";
const $ = id => document.getElementById(id);
const names = {overview:"Genel bakış", charts:"Grafikler", decisions:"Kategori kararları", files:"Çıktılar"};
const roles = {makine:"Makine kodu", urun:"Ürün kodu", kategori:"Kategori", olcum:"Ölçüm"};
const metrics = {medyan:"Medyan", iqr:"IQR", p90:"P90", istikrar_skoru:"Skor", adet:"Ölçüm adedi"};
const number = new Intl.NumberFormat("tr-TR",{maximumSignificantDigits:6});
const fmt = v => v == null ? "—" : number.format(v);
let decisionType="";
let data, page="overview", metric="medyan", revision=0, separator=",", busy=false;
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
    istikrar_skoru:"Ölçüm dağılımını tek sayıda özetler. Düşük skor sıralamada avantaj sağlar. Deneme kararı için medyan ve IQR de karşılaştırılır.",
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
function render() {
  $("title").textContent=$("crumb").textContent=names[page];
  document.querySelectorAll("nav button").forEach(b=>b.classList.toggle("active",b.dataset.page===page));
  if(!data)return;
  const out=$("content");out.replaceChildren();
  $("filters").style.display=page==="files"?"none":"";
  const {rows,pairs,decisions}=filterRows();
  const base="/dosya/"+data.kimlik+"/";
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
function load(result) {
  data=result;
  decisionType="";
  $("source").textContent=(data.kimlik==="ornek"?"Örnek veri":"Yüklenen dosya")+"　·　"+data.kaynak;
  ["machine","product","category"].forEach(id=>$(id).value="");
  updateFilters();changePage("overview");
}
function status(message,error=false) {$("errors").hidden=true;$("errors").replaceChildren();$("status").textContent=message;$("status").classList.toggle("error",error);}
async function post(path,body) {
  const cookie=document.cookie.split("; ").find(c=>c.startsWith("_xsrf="));
  if(cookie)body.set("_xsrf",decodeURIComponent(cookie.slice(6)));
  const res=await fetch(path,{method:"POST",body});
  if(!res.ok){const err=await res.json().catch(()=>({}));throw Object.assign(new Error(err.hata||("İstek tamamlanamadı ("+res.status+").")),{details:err});}
  return res.json();
}
async function inspect(){
  const current=++revision, file=$("csv").files[0];
  $("mapping").replaceChildren();$("run").disabled=true;
  if(!file){status("Bir CSV dosyası seçin.");return;}
  if(file.size>32*1024*1024){status("Dosya 32 MB sınırını aşıyor.",true);return;}
  status("Sütunlar okunuyor…");
  const form=new FormData();form.set("csv",file);form.set("ayirac",$("sep").value==="tab"?"\t":$("sep").value);
  try{
    const r=await post("/api/basliklar",form);if(current!==revision)return;separator=r.ayirac;
    for(const [key,title] of Object.entries(roles)){
      const label=node("label",title), select=node("select");select.id="map-"+key;select.required=true;
      options(select,[["","Sütun seçin"],...r.baslik.filter(Boolean).map(h=>[h,h])]);
      select.value=r.baslik.includes(r.varsayilan[key])?r.varsayilan[key]:"";
      label.append(select);$("mapping").append(label);
    }
    $("run").disabled=false;status("Dört alanın CSV’deki karşılığını kontrol edin.");
  }catch(e){if(current===revision)status(e.message,true);}
}
$("form").onsubmit=async e=>{
  e.preventDefault();if(busy)return;
  const cols=Object.fromEntries(Object.keys(roles).map(k=>[k,$("map-"+k).value]));
  if(new Set(Object.values(cols)).size!==4){status("Her alan için ayrı bir sütun seçin.",true);return;}
  const body=new FormData();body.set("csv",$("csv").files[0]);body.set("ayirac",separator);body.set("sutunlar",JSON.stringify(cols));
  busy=true;Array.from($("form").elements).forEach(el=>el.disabled=true);status("Analiz çalışıyor. Tablolar ve grafikler hazırlanıyor…");
  try{load(await post("/api/analiz",body));$("dialog").close();}
  catch(err){
    status(err.message,true);
    if(err.details?.ornekler?.length){
      const box=$("errors"), rows=err.details.ornekler;
      box.append(node("p","İlk "+rows.length+" hata aşağıda. CSV başlığı 1. kayıt sayılır."),
        table(["Kayıt","Sütun","CSV’deki değer","Neden"],rows.map(r=>[
          r.kaynak_kayit_no,r.sutun,JSON.stringify(r.ham_hucre),r.hata])));
      const link=node("a","Tüm hataları CSV olarak indir","download");
      link.href=err.details.rapor;link.download="okuma_hatalari.csv";box.append(link);box.hidden=false;
    }
  }
  finally{busy=false;Array.from($("form").elements).forEach(el=>el.disabled=false);}
};
$("upload").onclick=()=>$("dialog").showModal();$("close").onclick=()=>$("dialog").close();
$("dialog").oncancel=e=>{if(busy)e.preventDefault();};
$("csv").onchange=$("sep").onchange=inspect;
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>changePage(b.dataset.page));
for(const id of ["machine","product","category"])$(id).onchange=()=>{updateFilters();render();};
$("reset").onclick=()=>{decisionType="";for(const id of ["machine","product","category"])$(id).value="";updateFilters();render();};
fetch("/api/ornek").then(r=>{if(!r.ok)throw Error();return r.json();}).then(r=>{if(!data)load(r);}).catch(()=>{$("source").textContent="Örnek veri yüklenemedi. Kendi CSV dosyanızı yükleyebilirsiniz.";});
