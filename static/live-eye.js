// Live eye + Nmap menu link. Load just before </body>.
(() => {
  // 1. Nmap link next to "About"
  const links = [...document.querySelectorAll('a')];
  const about = links.find(a => a.textContent.trim() === 'About');
  if (about && !links.some(a => a.textContent.trim() === 'Nmap')) {
    const link = about.cloneNode(false);
    link.removeAttribute('id');
    link.href = 'SudoC4T_Nmap_Academy.html';
    link.textContent = 'Nmap';
    about.after(link);
  }

  // 2. Live eye over the big middle logo
  const img = [...document.images].find(i => i.getBoundingClientRect().width >= 100);
  if (!img) return;
  const css = document.createElement('style');
  css.textContent = `
  .eyewrap{position:relative;display:table;margin:0 auto;line-height:0}
  .eyewrap{mix-blend-mode:screen;transition:transform .15s}
  .eyewrap img{margin:0!important;display:block;width:min(420px,88vw)!important;height:auto!important;max-width:none!important;max-height:none!important;padding:0!important;border:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;filter:none!important;animation:none!important;transform:none!important;-webkit-mask:radial-gradient(circle,#000 60%,transparent 71%);mask:radial-gradient(circle,#000 60%,transparent 71%)}
  .eyesocket{position:absolute;width:12%;aspect-ratio:1;border-radius:50%;background:#050203;transform:translate(-50%,-50%);transition:transform .12s}
  .eyesocket.blink{transform:translate(-50%,-50%) scaleY(.08)}
  .eyeball{position:absolute;inset:8%;border-radius:50%;background:#fff;box-shadow:0 0 8px #fff,0 0 20px #ff3b47;transition:transform .12s}
  .eyeball::after{content:"";position:absolute;width:26%;height:26%;left:56%;top:17%;border-radius:50%;background:#111}`;
  document.head.append(css);

  const wrap = document.createElement('div');
  wrap.className = 'eyewrap';
  img.before(wrap);
  wrap.append(img);
  const socket = document.createElement('div');
  socket.className = 'eyesocket';
  const ball = document.createElement('div');
  ball.className = 'eyeball';
  socket.append(ball);
  wrap.append(socket);

  // keep the eye on the logo's eyeball at any screen size
  const place = () => {
    socket.style.left = img.offsetLeft + img.offsetWidth * 0.515 + 'px';
    socket.style.top = img.offsetTop + img.offsetHeight * 0.499 + 'px';
    socket.style.width = img.offsetWidth * 0.12 + 'px';
  };
  place();
  addEventListener('resize', place);
  img.addEventListener('load', place);

  addEventListener('pointermove', e => {
    const r = socket.getBoundingClientRect();
    const dx = e.clientX - r.left - r.width / 2, dy = e.clientY - r.top - r.height / 2;
    const d = Math.hypot(dx, dy) || 1, k = Math.min(r.width * 0.22, d / 10);
    ball.style.transform = `translate(${dx / d * k}px,${dy / d * k}px)`;
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches)
      wrap.style.transform = `perspective(900px) rotateY(${(e.clientX / innerWidth - .5) * 20}deg) rotateX(${(.5 - e.clientY / innerHeight) * 16}deg)`;
  });

  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    setInterval(() => {
      socket.classList.add('blink');
      setTimeout(() => socket.classList.remove('blink'), 150);
    }, 3800);
  }
})();
