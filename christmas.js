/* A bounded, decorative animation; user preferences stay in the existing storage. */
function applyWinter(){document.body.dataset.christmas=state.christmas===false?'off':'on';document.body.dataset.snow=state.snow===false?'off':'on';}
const winterTheme=theme;theme=function(){winterTheme();applyWinter();};
const winterRender=render;render=function(scroll=true){winterRender(scroll);document.body.dataset.reading=current?'yes':'no';};
const snowRoot=document.getElementById('christmasSnow');
for(let i=0;i<36;i++){const flake=document.createElement('span');flake.className='snowflake';flake.style.cssText=`--x:${(i*37+7)%101}%;--size:${2+(i%5)}px;--opacity:${.23+(i%6)*.1};--duration:${11+(i*7)%17}s;--delay:-${(i*13)%29}s;--drift:${(i%2?1:-1)*(12+(i*11)%43)}px`;snowRoot.append(flake);}
function showChristmas(){openModal('BIG UPDATE 12.7 · Winter Edition',`<div class="christmas-greeting"><div class="winter-label">WINTER CHRONICLE · 2026</div><div class="winter-stars" aria-hidden="true">❄ ✧ ❄</div><h3>Chào mùa đông!</h3><p>Chúc bạn một mùa đông ấm áp, bình yên và tràn đầy những câu chuyện đẹp. Cảm ơn bạn đã cùng các thợ săn đi qua những miền đất kỳ diệu của Torejāhantā no Nikki.</p><div class="winter-items"><div>❄ Giao diện mùa đông</div><div>✧ Jinsoku Raijin · Sét đen</div><div>▤ 10 chương mới hoàn chỉnh</div><div>◇ Kho tri thức cập nhật</div></div><p>Chương 87–96 Part 2 đã hoàn thành, khép lại Hai ý chí một cơ thể và mở arc Jinsoku Raijin. Phase 2 chính thức xuất hiện! Bạn có thể tắt hiệu ứng tuyết hoặc trở lại giao diện cũ bất cứ lúc nào trong Cài đặt.</p><div class="hero-buttons"><button class="btn primary" data-action="close-modal">Khám phá ngay</button><button class="btn ghost" id="winterDisableSnow">Tắt hiệu ứng nền</button></div></div>`);}
showAnnouncement=showChristmas;
document.addEventListener('change',e=>{if(e.target.id==='christmasSelect'){state.christmas=e.target.value==='on';applyWinter();persist();}if(e.target.id==='snowSelect'){state.snow=e.target.value==='on';applyWinter();persist();}});
document.addEventListener('click',e=>{if(e.target.closest('#winterDisableSnow')){state.snow=false;applyWinter();persist();closeModal();toast('Đã tắt hiệu ứng nền.');}});
applyWinter();render(false);
let greeted=false;try{greeted=sessionStorage.getItem('chronicle-v127-christmas-welcome')==='1';}catch{}
if(!greeted){try{sessionStorage.setItem('chronicle-v127-christmas-welcome','1');}catch{}showChristmas();}
