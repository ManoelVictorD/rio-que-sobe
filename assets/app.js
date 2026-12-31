"use strict";

function calcular(v){
  const nivel=+v.nivel,cota=+v.cota,ant=+v.anterior,chuva=+v.chuva;
  if(!(cota>0)||nivel<0) return {erro:"Confira nível e cota."};
  const fracao=nivel/cota, taxa=nivel-ant;
  let estado="normal";
  if(fracao>=1)estado="alerta";else if(fracao>=0.85)estado="atenção";
  else if(fracao>=0.70)estado="observação";
  const acao=(estado==="alerta"||(estado==="atenção"&&taxa>=0.30))
    ?"Sirene local e mensagem para a comunidade agora."
    :(estado==="normal"?"Seguir medindo no intervalo programado."
    :"Avisar os pontos baixos e encurtar o intervalo de leitura.");
  return {titulo:"Estado do rio: "+estado,selo:Math.round(fracao*100)+" por cento da cota",
    linhas:["Taxa de subida na última hora: "+taxa.toFixed(2)+" m.",
    "Chuva acumulada informada: "+chuva+" mm.",acao,
    "Simulador sem hardware: o firmware ESP32 usa a mesma regra."]};
}

function mostrar(r) {
  const caixa = document.getElementById("resultado");
  caixa.replaceChildren();
  if (r.erro) {
    const p = document.createElement("p");
    p.className = "erro"; p.textContent = r.erro; caixa.append(p); return;
  }
  const h = document.createElement("h3"); h.textContent = r.titulo;
  const selo = document.createElement("p"); selo.className = "selo-tipo";
  selo.textContent = r.selo || "";
  const ul = document.createElement("ul");
  for (const linha of r.linhas) {
    const li = document.createElement("li"); li.textContent = linha; ul.append(li);
  }
  caixa.append(h, selo, ul);
}
document.getElementById("btn-calcular").addEventListener("click", () => {
  mostrar(calcular({
    nivel: document.getElementById("f-nivel").type === "checkbox" ? document.getElementById("f-nivel").checked : document.getElementById("f-nivel").value,
    cota: document.getElementById("f-cota").type === "checkbox" ? document.getElementById("f-cota").checked : document.getElementById("f-cota").value,
    anterior: document.getElementById("f-anterior").type === "checkbox" ? document.getElementById("f-anterior").checked : document.getElementById("f-anterior").value,
    chuva: document.getElementById("f-chuva").type === "checkbox" ? document.getElementById("f-chuva").checked : document.getElementById("f-chuva").value
  }));
});
mostrar(calcular({
    nivel: document.getElementById("f-nivel").type === "checkbox" ? document.getElementById("f-nivel").checked : document.getElementById("f-nivel").value,
    cota: document.getElementById("f-cota").type === "checkbox" ? document.getElementById("f-cota").checked : document.getElementById("f-cota").value,
    anterior: document.getElementById("f-anterior").type === "checkbox" ? document.getElementById("f-anterior").checked : document.getElementById("f-anterior").value,
    chuva: document.getElementById("f-chuva").type === "checkbox" ? document.getElementById("f-chuva").checked : document.getElementById("f-chuva").value
}));
