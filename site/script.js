// script.js — interactions simples pour charger les PDFs et activer focus
document.addEventListener('DOMContentLoaded',()=>{
  const buttons = document.querySelectorAll('button.load');
  const viewer = document.getElementById('viewer');
  const focusBtn = document.getElementById('focus');
  const downloadBtn = document.getElementById('download');
  let current = '';

  buttons.forEach(b=>b.addEventListener('click',()=>{
    const src = b.getAttribute('data-src');
    current = src;
    viewer.src = src;
  }));

  focusBtn.addEventListener('click',()=>{
    document.querySelector('.left').classList.toggle('hidden');
    focusBtn.textContent = document.querySelector('.left').classList.contains('hidden') ? 'Quitter le mode focus' : 'Mode lecture (focus)';
  });

  downloadBtn.addEventListener('click',()=>{
    if(!current){alert('Choisis d\u00e9j\u00e0 un chapitre dans la colonne de gauche.');return}
    window.open(current,'_blank');
  });
});
