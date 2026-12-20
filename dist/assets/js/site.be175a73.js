(function(){
var d=document,b=d.body,$=function(s){return d.querySelector(s)};
var mb=$('.menu-toggle'),nav=$('.main-nav');
if(mb&&nav){mb.addEventListener('click',function(){var o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',String(o))});
nav.addEventListener('click',function(e){if(e.target.closest('a')){nav.classList.remove('open');mb.setAttribute('aria-expanded','false')}})}
var tt=$('.theme-toggle');
if(tt){tt.textContent=b.classList.contains('light')?'\u263e':'\u263c';
tt.addEventListener('click',function(){var l=b.classList.toggle('light');tt.textContent=l?'\u263e':'\u263c';try{localStorage.setItem('mt-theme',l?'light':'dark')}catch(e){}})}
var y=$('#year');if(y)y.textContent=new Date().getFullYear();
d.querySelectorAll('a[href^="#"]').forEach(function(a){a.addEventListener('click',function(e){var t=a.getAttribute('href').length>1&&$(a.getAttribute('href'));if(t){e.preventDefault();t.scrollIntoView({behavior:'smooth'})}})});
var f=$('#lead-form');
if(f){f.addEventListener('submit',function(e){e.preventDefault();var v=function(n){return(f.elements[n].value||'').trim()};
var t='Hello Mairaj Tech, my name is '+v('name')+'.\nService: '+v('service')+'\n'+v('message');
window.open('https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(t),'_blank','noopener')})}
})();
