const form=document.getElementById('form');
const result=document.getElementById('result');
form.addEventListener('submit',event=>{
  event.preventDefault();
  try {
    const raw=document.getElementById('qty').value;
    const decision=Inventory.check(document.getElementById('item').value,raw.trim()===''?NaN:Number(raw));
    result.textContent=decision.message+' ['+decision.reason+']';
  } catch { result.textContent='Check failed. Try again. [ERROR]'; }
});
