async function load(){
  const res=await fetch('/api/expenses'); const data=await res.json();
  const list=document.getElementById('list'); list.innerHTML='';
  const totals={};
  data.forEach(e=>{ list.innerHTML += `<div>${e.category} - ₹${e.amount} - ${e.note}</div>`; totals[e.category]=(totals[e.category]||0)+e.amount })
  const labels=Object.keys(totals); const values=Object.values(totals);
  const ctx=document.getElementById('chart').getContext('2d');
  if(window.myChart) window.myChart.destroy();
  window.myChart = new Chart(ctx, {type:'pie', data:{labels, datasets:[{data:values}]}});
}
document.getElementById('add').onclick=async ()=>{
  const amount=parseFloat(document.getElementById('amt').value||0); const category=document.getElementById('cat').value; const note=document.getElementById('note').value;
  if(!amount||!category) return alert('Amount and category required');
  await fetch('/api/expenses',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({amount,category,note})});
  document.getElementById('amt').value=''; document.getElementById('cat').value=''; document.getElementById('note').value=''; load();
}
window.onload=load
