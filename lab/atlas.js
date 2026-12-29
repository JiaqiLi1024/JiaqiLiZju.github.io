// Deterministic, schematic illustrations. No experimental data or animation loop.
(() => {
  const canvas = document.querySelector('#atlas')
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  const caption = document.querySelector('#caption')
  // Match each drawing to its research topic, including its localized caption.
  const drawings = { dna: helix, cell: atlas, evolution: tree }
  const slides = [...document.querySelectorAll('#research [data-illustration]')]
    .map(topic => topic.dataset)
  // Older cached homepages supplied only localized captions.
  if (!slides.length && canvas.dataset.names) {
    const captions = JSON.parse(canvas.dataset.names)
    for (const illustration of ['dna', 'cell', 'evolution']) {
      const match = { dna: /DNA/, cell: /cell|细胞/i, evolution: /evolution|演化/i }[illustration]
      const label = captions.find(name => match.test(name))
      if (label) slides.push({ illustration, caption: label })
    }
  }
  if (!slides.length) return
  const TAU = 2 * Math.PI
  let seed, frame = 0
  function rand() {
    seed = (Math.imul(1664525, seed) + 1013904223) >>> 0
    return seed / 4294967296
  }
  const gaussian = () => Math.sqrt(-2 * Math.log(1-rand())) * Math.cos(TAU*rand())
  const palette = ['#1337ad','#1949df','#4776ff','#ff5934','#f04526','#ff8357','#6551d5']
  function dot(x,y,r,c,a) {
    ctx.fillStyle = palette[c]
    ctx.globalAlpha = Math.max(0,Math.min(a,1))
    ctx.beginPath()
    ctx.arc(x,y,r,0,TAU)
    ctx.fill()
  }
  function helix() {
    ctx.save()
    ctx.translate(356,249)
    ctx.rotate(-0.48)
    function particle(x,offset,spread,r,alpha,side) {
      const scale = 1 + x/1700
      const t = x/61 + 0.3 + offset + side*Math.PI
      const depth = Math.cos(t)
      const y = Math.sin(t)*(99*scale+gaussian()*spread) + 18*Math.sin(x/123)
      const fade = Math.min(1,(468-Math.abs(x))/176)
      const tone = side ? (depth<-.3?5:rand()<.35?4:3) : (depth<-.3?2:rand()<.38?0:1)
      dot(x + gaussian()*spread*.6 + depth*9, y + gaussian()*spread*.5,
          r*(1+depth*.25)*scale,tone,alpha*fade*(.83+.28*depth))
    }
    // Dense filaments over a looser cloud of points.
    for(let i=0;i<17500;i++) {
      const side=i%2, x=rand()*930-465
      const spread = 9+Math.pow(rand(),3)*67
      particle(x,gaussian()*.14,spread,.28+rand()**3*1.5,.11+rand()*.5,side)
    }
    for(let j=0;j<38;j++) {
      const side=j%2, phase=gaussian()*.115, drift=rand()*TAU
      for(let x=-460;x<460;x+=1.6+rand()*2.3) {
        particle(x,phase+.085*Math.sin(drift+x/50),1.1+rand()*5,.5+rand()*1.15,.45+rand()*.55,side)
      }
    }
    for(let x=-420;x<420;x+=13) {
      const t=x/61+.3, y=Math.sin(t)*99*(1+x/1700), z=Math.cos(t)
      const fade=Math.min(1,(425-Math.abs(x))/150)
      for(let i=0;i<Math.abs(y)*.88;i++) {
        const p=rand()*2-1
        dot(x+p*z*9+gaussian()*.82, y*p+18*Math.sin(x/123),.35+rand()*.84,p>0?1:3,fade*(.22+rand()*.52))
      }
    }
    ctx.restore()
  }
  function tree() {
    function limb(x,y,angle,length,level,c) {
      const a = angle+gaussian()*.075
      const dx = Math.cos(a)*length, dy = Math.sin(a)*length
      for(let i=0;i<length*2.5;i++) {
        const t=rand()
        dot(x+dx*t+gaussian()*1.4,y+dy*t+gaussian()*1.4,rand()*1.4+.5,c,.58)
      }
      if(!level) {
        for(let i=0;i<55;i++) dot(x+dx+gaussian()*7,y+dy+gaussian()*7,.6+rand()*1.55,c,rand()*.85)
        return
      }
      for(const s of [-1,1]) limb(x+dx,y+dy,a+s*.48,length*(.59+rand()*.15),level-1,c)
    }
    for(let i=0;i<7;i++)limb(345,246,i*TAU/7-.3,91,5,[1,2,0,6,4,5,3][i])
  }
  function atlas() {
    const clusters=[[188,175,78,32,.52,1],[308,224,48,21,-.5,0],[375,131,63,33,-.8,2],
      [490,171,50,21,.74,6],[470,302,76,42,-.7,3],[327,370,45,24,-.1,5],
      [204,325,52,34,1.05,6],[562,368,31,16,-.45,4]]
    for(const [x,y,w,h,a,c] of clusters) {
      ctx.save()
      ctx.translate(x,y)
      ctx.rotate(a)
      for(let i=0;i<w*h*1.15;i++) {
        const t=gaussian()*.64
        dot(w*t,h*(gaussian()*.62+.24*Math.sin(t*4)),.4+rand()*1.85,c,.24+.74*rand())
      }
      ctx.restore()
    }
  }
  function render(i) {
    frame = (i + slides.length) % slides.length
    const { illustration, caption: label } = slides[frame]
    canvas.classList.toggle('helix', illustration === 'dna')
    seed=526
    ctx.setTransform(2,0,0,2,0,0)
    ctx.clearRect(0,0,700,500)
    drawings[illustration]()
    caption.textContent = label
    const number = n => String(n).padStart(2, '0')
    document.querySelector('#counter').textContent = number(frame+1) + ' / ' + number(slides.length)
    canvas.setAttribute('aria-label', label)
  }
  document.querySelectorAll('[data-step]').forEach(btn => {
    btn.addEventListener('click', () => render(frame+Number(btn.dataset.step)))
  })
  render(0)
})()
