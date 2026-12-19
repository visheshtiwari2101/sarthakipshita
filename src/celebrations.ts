export type CelebrationKind = 'glow'|'haldi'|'colour'|'gold'|'lanterns'
let currentStop:(()=>void)|null=null
export function clearCelebration() { currentStop?.() }
const random=(a:number,b:number)=>a+Math.random()*(b-a)
const pick=<T,>(values:T[])=>values[Math.floor(Math.random()*values.length)]
type Particle={x:number;y:number;vx:number;vy:number;at:number;life:number;size:number;color:string;shape:number;spin:number}

// Textured, reusable palm stamps in a transparent 128 by 160 image.
function handStamp(color:string) {
  const stamp=document.createElement('canvas')
  stamp.width=128;stamp.height=160
  const c=stamp.getContext('2d')!
  const hand=new Path2D('M46 151 C43 136 33 126 26 113 L9 83 Q5 72 12 70 Q19 68 26 80 L39 96 L32 32 Q30 20 38 18 Q46 17 48 30 L54 72 L54 15 Q54 5 62 5 Q70 6 70 18 L72 69 L79 19 Q81 9 89 11 Q97 13 94 26 L89 74 L99 37 Q103 28 110 32 Q116 35 112 47 L103 91 Q111 105 100 124 Q90 138 88 151 Z')
  c.fillStyle=color;c.fill(hand)
  c.save();c.clip(hand)
  c.globalCompositeOperation='destination-out'
  for(let i=0;i<850;i++){
    c.globalAlpha=random(.12,.75);c.beginPath();c.arc(random(0,128),random(0,160),random(.3,1.6),0,Math.PI*2);c.fill()
  }
  c.globalAlpha=.48;c.lineWidth=2;c.lineCap='round';c.beginPath()
  c.moveTo(39,100);c.quadraticCurveTo(67,87,91,100)
  c.moveTo(44,113);c.quadraticCurveTo(65,105,88,111)
  c.moveTo(45,91);c.quadraticCurveTo(60,105,52,124);c.stroke();c.restore()
  return stamp
}

function drawLantern(c:CanvasRenderingContext2D,size:number,color:string) {
  c.save();c.scale(size/40,size/40)
  const halo=c.createRadialGradient(0,0,3,0,0,34)
  halo.addColorStop(0,'#ffd47a88');halo.addColorStop(1,'#ff9a2500')
  c.fillStyle=halo;c.fillRect(-34,-34,68,68)
  const paper=c.createLinearGradient(-16,-22,17,20)
  paper.addColorStop(0,'#b86029');paper.addColorStop(.35,color);paper.addColorStop(.6,'#ffe6a1');paper.addColorStop(1,'#c16d29')
  c.beginPath();c.moveTo(-13,-21);c.quadraticCurveTo(-21,-3,-12,16);c.quadraticCurveTo(0,23,12,16)
  c.quadraticCurveTo(21,-3,13,-21);c.quadraticCurveTo(0,-26,-13,-21);c.fillStyle=paper;c.fill()
  c.strokeStyle='#a9592b88';c.lineWidth=.8
  for(const x of [-8,0,8]){c.beginPath();c.moveTo(x,-21);c.quadraticCurveTo(x*1.5,-2,x,18);c.stroke()}
  c.fillStyle='#a65b25';c.fillRect(-12,15,24,3);c.fillRect(-13,-22,26,2)
  c.fillStyle='#fff2ae';c.beginPath();c.ellipse(0,15,4,3,0,0,Math.PI*2);c.fill()
  c.restore()
}

// A single pointer-transparent surface is shared by all screen effects.
export function startCelebration(kind:CelebrationKind):()=>void {
  currentStop?.()
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches) return ()=>{}
  const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d')
  if(!ctx) return ()=>{}
  canvas.className='celebration-canvas';canvas.setAttribute('aria-hidden','true');document.body.appendChild(canvas)
  let w=0,h=0,frame=0,ended=false
  const resize=()=>{
    w=window.innerWidth;h=window.innerHeight
    const dpr=Math.min(window.devicePixelRatio||1,1.5)
    canvas.width=Math.round(w*dpr);canvas.height=Math.round(h*dpr);ctx.setTransform(dpr,0,0,dpr,0,0)
  }
  resize();window.addEventListener('resize',resize,{passive:true})
  const small=w<700,particles:Particle[]=[]
  const gold=['#ffdf8d','#e9b34d','#c58b32','#fff1bd','#ab722b','#f4c669']
  const colours=['#f9c96d','#ef78a5','#70d6de','#b59aff','#ff9873','#9fe0a4']
  const stamps=kind==='haldi'?['#e9a91c','#ffc933','#f4b323'].map(handStamp):[]
  const duration=kind==='glow'?5000:kind==='lanterns'?6500:3800
  if(kind==='haldi'){
    const count=small?13:23
    for(let i=0;i<count;i++) particles.push({x:random(.05,.95)*w,y:random(.06,.94)*h,vx:0,vy:0,
      at:random(0,1250),life:random(1450,2450),size:random(small?48:75,small?105:155),color:'',shape:i%3,spin:random(-1.3,1.3)})
  } else if(kind==='colour'){
    for(let i=0;i<(small?10:17);i++){
      const x=random(.08,.92)*w,y=random(.12,.82)*h,at=i*120+random(0,100),color=pick(colours)
      const count=small?42:65
      for(let j=0;j<count;j++){
        const a=j/count*Math.PI*2+random(-.04,.04),speed=random(45,115)
        particles.push({x,y,at,life:random(1050,1650),vx:Math.cos(a)*speed,vy:Math.sin(a)*speed,
          size:random(1.2,3),color:j%7===0?'#fff3cb':color,shape:i%3,spin:0})
      }
    }
  } else if(kind==='gold'){
    for(let i=0;i<(small?700:1300);i++) particles.push({x:random(-.1,1.1)*w,y:random(-h*.55,-5),
      vx:random(-75,75),vy:random(300,650),at:random(0,650),life:random(2450,3550),
      size:random(2,12),color:pick(gold),shape:Math.floor(random(0,4)),spin:random(-7,7)})
  } else if(kind==='lanterns'){
    for(let i=0;i<(small?18:30);i++) particles.push({x:random(.04,.96)*w,y:h+random(15,110),
      vx:random(-32,32),vy:random(170,300),at:random(0,1800),life:random(3600,4700),
      size:random(25,57),color:pick(['#f8b64e','#f5a33e','#e88a32']),shape:0,spin:random(0,6)})
  }
  const stop=()=>{
    if(ended) return
    ended=true;cancelAnimationFrame(frame);window.removeEventListener('resize',resize)
    if(kind==='glow'){
      canvas.style.transition='opacity 250ms ease-out'
      canvas.style.opacity='0'
      setTimeout(()=>canvas.remove(),260)
    } else canvas.remove()
    if(currentStop===stop) currentStop=null
  }
  currentStop=stop
  const start=performance.now()
  const draw=(now:number)=>{
    if(ended) return
    const elapsed=now-start
    if(elapsed>=duration){stop();return}
    ctx.clearRect(0,0,w,h)
    if(kind==='glow'){
      const alpha=Math.min(1,elapsed/400,(duration-elapsed)/900)
      ctx.globalAlpha=alpha*(.88+.08*Math.sin(elapsed/260))
      for(const x of [0,w]){
        const g=ctx.createRadialGradient(x,h*.55,0,x,h*.55,Math.max(w*.4,h*.6))
        g.addColorStop(0,'#ffbe4a46');g.addColorStop(.5,'#ffab2820');g.addColorStop(1,'#ffab2800')
        ctx.fillStyle=g;ctx.fillRect(0,0,w,h)
      }
      ctx.globalAlpha=1
    }
    for(const p of particles){
      const ms=elapsed-p.at
      if(ms<0||ms>p.life) continue
      const age=ms/1000,progress=ms/p.life
      ctx.save();ctx.globalAlpha=Math.min(1,ms/180,(1-progress)*2)*Math.min(1,(duration-elapsed)/350)
      if(kind==='haldi'){
        ctx.translate(p.x,p.y);ctx.rotate(p.spin);ctx.scale(p.shape===1?-1:1,1)
        const size=p.size*(.88+.12*Math.min(1,ms/180))
        ctx.globalAlpha*=.65+(p.shape*.12)
        ctx.drawImage(stamps[p.shape],-size*.4,-size*.5,size*.8,size)
      } else if(kind==='colour'){
        const x=p.x+p.vx*age,y=p.y+p.vy*age+19*age*age
        ctx.strokeStyle=p.color;ctx.lineWidth=p.size;ctx.lineCap='round'
        const t=Math.max(0,age-.18)
        ctx.beginPath();ctx.moveTo(p.x+p.vx*t,p.y+p.vy*t+19*t*t);ctx.lineTo(x,y);ctx.stroke()
        ctx.fillStyle='#fff0c4';ctx.beginPath();ctx.arc(x,y,p.size*.65,0,Math.PI*2);ctx.fill()
      } else if(kind==='lanterns'){
        ctx.translate(p.x+p.vx*age+Math.sin(age*2+p.spin)*15,p.y-p.vy*age)
        ctx.rotate(Math.sin(age*1.8+p.spin)*.12);drawLantern(ctx,p.size,p.color)
      } else {
        ctx.translate(p.x+p.vx*age+Math.sin(age*4+p.x)*18,p.y+p.vy*age+42*age*age)
        ctx.rotate(p.spin*age+p.x);ctx.scale(.3+Math.abs(Math.cos(age*5+p.x))*.7,1)
        ctx.fillStyle=p.color
        if(p.shape===0){ctx.beginPath();ctx.arc(0,0,p.size*.3,0,Math.PI*2);ctx.fill()}
        else if(p.shape===1){ctx.beginPath();ctx.moveTo(0,-p.size*.65);ctx.lineTo(p.size*.5,0);ctx.lineTo(0,p.size*.65);ctx.lineTo(-p.size*.5,0);ctx.fill()}
        else {ctx.fillRect(-p.size*.5,-p.size*.32,p.size,p.size*.64);ctx.fillStyle='#fff1ba';ctx.fillRect(-p.size*.5,-p.size*.32,p.size,.85)}
      }
      ctx.restore()
    }
    frame=requestAnimationFrame(draw)
  }
  frame=requestAnimationFrame(draw)
  return stop
}
