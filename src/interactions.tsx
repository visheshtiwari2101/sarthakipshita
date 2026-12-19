import { useEffect, useRef, useState } from 'react'
import type { PointerEvent as ReactPointerEvent } from 'react'
import { copy } from './copy'
import { remainingTime } from './logic'
import { handlePlaybackState } from './musicPlayback'

export function GlowTrace() {
  const layer=useRef<HTMLCanvasElement>(null)
  useEffect(()=>{
    const canvas=layer.current
    const ctx=canvas?.getContext('2d')
    if(!canvas || !ctx) return
    const motion=window.matchMedia('(prefers-reduced-motion: reduce)')
    const sprite=document.createElement('canvas')
    sprite.width=sprite.height=48
    const brush=sprite.getContext('2d')
    if(!brush) return
    const halo=brush.createRadialGradient(24,24,0,24,24,23)
    halo.addColorStop(0,'rgba(255,255,235,1)')
    halo.addColorStop(.13,'rgba(255,231,162,.85)')
    halo.addColorStop(.42,'rgba(255,191,89,.3)')
    halo.addColorStop(1,'rgba(255,178,66,0)')
    brush.fillStyle=halo
    brush.fillRect(0,0,48,48)
    brush.fillStyle='#fff8df'
    brush.beginPath()
    brush.moveTo(24,7)
    brush.quadraticCurveTo(25,22,36,24)
    brush.quadraticCurveTo(25,25,24,41)
    brush.quadraticCurveTo(23,26,12,24)
    brush.quadraticCurveTo(23,23,24,7)
    brush.fill()
    type Spark={x:number;y:number;vx:number;vy:number;born:number;life:number;size:number;phase:number}
    let sparks:Spark[]=[]
    let frame=0,scrollY=window.scrollY,lastTouch=-Infinity
    let width=0,height=0
    let anchor={x:window.innerWidth/2,y:window.innerHeight/2}
    let previous:{x:number;y:number;t:number}|null=null
    const resize=()=>{
      width=window.innerWidth;height=window.innerHeight
      const scale=Math.min(window.devicePixelRatio||1,1.5)
      canvas.width=Math.round(width*scale);canvas.height=Math.round(height*scale)
      ctx.setTransform(scale,0,0,scale,0,0)
      sparks=[]
    }
    const draw=()=>{
      frame=0
      const now=performance.now()
      ctx.clearRect(0,0,width,height)
      if(motion.matches) sparks=[]
      sparks=sparks.filter(p=>now-p.born<p.life)
      for(const p of sparks){
        const age=now-p.born,progress=age/p.life
        const twinkle=.65+.35*Math.sin(age*.018+p.phase)
        ctx.globalAlpha=Math.max(0,(1-progress)*twinkle*.85)
        const size=p.size*(1-progress*.4)
        ctx.drawImage(sprite,p.x+p.vx*age/1000-size/2,p.y+p.vy*age/1000-size/2,size,size)
      }
      ctx.globalAlpha=1
      if(sparks.length) frame=requestAnimationFrame(draw)
    }
    const add=(x:number,y:number)=>{
      if(motion.matches) return
      const now=performance.now()
      const prev=previous && now-previous.t<160 &&
        Math.hypot(x-previous.x,y-previous.y)<120 ? previous : null
      const distance=prev?Math.hypot(x-prev.x,y-prev.y):0
      if(prev && distance<4) return
      const count=Math.min(6,Math.max(2,Math.ceil(distance/9)))
      for(let i=0;i<count;i++){
        const f=(i+Math.random())/count
        sparks.push({
          x:(prev?prev.x+(x-prev.x)*f:x)+(Math.random()-.5)*10,
          y:(prev?prev.y+(y-prev.y)*f:y)+(Math.random()-.5)*10,
          vx:(Math.random()-.5)*24,vy:(Math.random()-.5)*24,
          born:now,life:420+Math.random()*380,size:7+Math.random()*13,
          phase:Math.random()*Math.PI*2
        })
      }
      const limit=width<760?55:95
      if(sparks.length>limit) sparks.splice(0,sparks.length-limit)
      previous={x,y,t:now}
      if(!frame) frame=requestAnimationFrame(draw)
    }
    const move=(e:PointerEvent)=>{if(e.pointerType==='mouse') anchor={x:e.clientX,y:e.clientY}}
    const touch=(e:TouchEvent)=>{
      const p=e.touches[0]
      if(!p) return
      lastTouch=performance.now()
      anchor={x:p.clientX,y:p.clientY}
      add(anchor.x,anchor.y)
    }
    const scroll=()=>{
      const y=window.scrollY,delta=y-scrollY
      scrollY=y
      if(!delta || performance.now()-lastTouch<150) return
      const next=anchor.y-delta*.5
      if(next<8 || next>height-8){
        previous=null
        anchor.y=height/2
      } else anchor.y=next
      add(anchor.x,anchor.y)
    }
    resize()
    window.addEventListener('resize',resize)
    window.addEventListener('scroll',scroll,{passive:true})
    window.addEventListener('pointermove',move,{passive:true})
    window.addEventListener('touchstart',touch,{passive:true})
    window.addEventListener('touchmove',touch,{passive:true})
    return ()=>{
      window.removeEventListener('resize',resize)
      window.removeEventListener('scroll',scroll)
      window.removeEventListener('pointermove',move)
      window.removeEventListener('touchstart',touch)
      window.removeEventListener('touchmove',touch)
      cancelAnimationFrame(frame)
    }
  },[])
  return <canvas className="glow-trace" ref={layer} aria-hidden="true"/>
}

type IconName = 'arrow'|'music'|'calendar'|'pin'|'phone'|'chat'|'instagram'|'globe'|'check'
export function Icon({name,size=20,muted=false}:{name:IconName;size?:number;muted?:boolean}) {
  const paths:Record<IconName,React.ReactNode> = {
    arrow:<path d="M4 12h15M13 6l6 6-6 6"/>,
    music:<><path d="M9 18V5l11-2v13M9 8l11-2"/><ellipse cx="6" cy="18" rx="3" ry="2.5"/><ellipse cx="17" cy="16" rx="3" ry="2.5"/></>,
    calendar:<><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v5M17 3v5M3 10h18M8 14h2M14 14h2M8 17h2"/></>,
    pin:<><path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/></>,
    phone:<path d="M7 3l4 4-2 3a15 15 0 0 0 5 5l3-2 4 4-2 4C10 21 3 14 3 5Z"/>,
    chat:<><path d="M21 11a9 9 0 0 1-13 8l-5 2 2-5a9 9 0 1 1 16-5Z"/><path d="M9 8q0 6 7 7l1-2-3-2-1 1-2-2 1-1-2-2Z"/></>,
    instagram:<><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></>,
    globe:<><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M5 7h14M5 17h14"/></>,
    check:<path d="M4 12l5 5L20 6"/>
  }
  return <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{paths[name]}{muted&&<path d="M3 3l18 18" strokeWidth="2"/>}</svg>
}

type Player = {playVideo:()=>void; pauseVideo:()=>void; destroy:()=>void; getIframe:()=>HTMLIFrameElement}
type YTEvent = {data:number; target:Player}
type YTAPI = {Player: new (id:string,options:{videoId:string;width:number;height:number;playerVars:Record<string,number|string>;events:{onReady:(e:YTEvent)=>void;onStateChange:(e:YTEvent)=>void;onError:()=>void;onAutoplayBlocked:()=>void}})=>Player}
declare global { interface Window { YT?:YTAPI; onYouTubeIframeAPIReady?:()=>void } }

export function Music({t,active}:{t:typeof copy.en;active:boolean}) {
  const source=import.meta.env.VITE_WEDDING_AUDIO_URL as string|undefined
  return source ? <NativeMusic t={t} active={active} source={source}/> : <EmbeddedMusic t={t} active={active}/>
}

function NativeMusic({t,active,source}:{t:typeof copy.en;active:boolean;source:string}) {
  const audio=useRef<HTMLAudioElement>(null)
  const [playing,setPlaying]=useState(false)
  const [failed,setFailed]=useState(false)
  const play=()=>{
    const el=audio.current
    if(el) void el.play().catch(()=>{setPlaying(false);setFailed(true)})
  }
  useEffect(()=>{
    const enter=()=>play()
    window.addEventListener('wedding-enter',enter)
    return ()=>window.removeEventListener('wedding-enter',enter)
  },[])
  const toggle=()=>{
    if(audio.current && !audio.current.paused) audio.current.pause()
    else {setFailed(false);play()}
  }
  return <div className="music-control">
    <audio ref={audio} src={source} loop playsInline preload="auto"
      onPlaying={()=>{setPlaying(true);setFailed(false)}} onPause={()=>setPlaying(false)}
      onError={()=>{setPlaying(false);setFailed(true)}}/>
    <button className={'float-button music-button '+(playing?'playing':'')} disabled={!active} onClick={toggle}
      aria-label={t.music+' · '+(playing?t.on:t.off)} aria-pressed={playing}>
      <Icon name="music" size={21} muted={!playing}/>
    </button>
    {failed&&<div className="music-notice" role="status"><p>{t.musicUnavailable}</p>
      <button onClick={()=>setFailed(false)}>{t.close}</button></div>}
  </div>
}

function EmbeddedMusic({t,active}:{t:typeof copy.en;active:boolean}) {
  const player=useRef<Player|null>(null)
  const mount=useRef<HTMLDivElement>(null)
  const wanted=useRef(false)
  const ready=useRef(false)
  const initialize=useRef<()=>void>(()=>{})
  const timeout=useRef<ReturnType<typeof setTimeout>|null>(null)
  const [state,setState]=useState<'off'|'loading'|'on'|'blocked'>('off')
  const [notice,setNotice]=useState(false)
  const clear=()=>{if(timeout.current) clearTimeout(timeout.current)}
  useEffect(()=>{
    let disposed=false
    const fail=()=>{
      if(disposed || !wanted.current) return
      clear();wanted.current=false;setState('blocked');setNotice(true)
    }
    const enter=()=>{
      wanted.current=true
      setState('loading')
      if(ready.current) player.current?.playVideo()
      else initialize.current()
      timeout.current=setTimeout(fail,12000)
    }
    const init=()=>{
      if(disposed || !wanted.current || !window.YT || !mount.current || player.current) return
      const target=document.createElement('div')
      target.id='wedding-youtube-player'
      mount.current.replaceChildren(target)
      player.current=new window.YT.Player(target.id,{
          videoId:'5kZAKlUt9G0',width:300,height:200,playerVars:{playsinline:1,controls:0,fs:0,disablekb:1,loop:1,playlist:'5kZAKlUt9G0',origin:window.location.origin},
        events:{
          onReady:e=>{
            const iframe=e.target.getIframe()
            iframe.setAttribute('playsinline','')
            iframe.setAttribute('webkit-playsinline','')
            iframe.removeAttribute('allowfullscreen')
            iframe.setAttribute('allow','autoplay; encrypted-media')
            ready.current=true
            if(wanted.current) e.target.playVideo()
          },
          onStateChange:e=>{
              handlePlaybackState(e.data,wanted.current,e.target,
                ()=>{clear();setState('on')},
                ()=>{clear();wanted.current=false;setState('off')})
          },
          onError:fail,onAutoplayBlocked:fail
        }
      })
    }
    initialize.current=init
    window.addEventListener('wedding-enter',enter)
    if(window.YT?.Player) init()
    else {
      window.onYouTubeIframeAPIReady=init
      const script=document.createElement('script')
      script.src='https://www.youtube.com/iframe_api'
      script.onerror=fail
      document.head.appendChild(script)
    }
    return ()=>{
      disposed=true
      window.removeEventListener('wedding-enter',enter)
      clear()
      player.current?.destroy()
      player.current=null
      ready.current=false
    }
  },[])
  const toggle=()=>{
    if(state==='on' || state==='loading'){
      wanted.current=false;player.current?.pauseVideo();clear();setState('off');setNotice(false)
    } else if(ready.current && player.current){
      wanted.current=true;setState('loading');setNotice(false);player.current.playVideo()
      timeout.current=setTimeout(()=>{wanted.current=false;setState('blocked');setNotice(true)},8000)
    } else {
      wanted.current=true;setState('loading');setNotice(false);initialize.current()
      timeout.current=setTimeout(()=>{wanted.current=false;setState('blocked');setNotice(true)},8000)
    }
  }
  return <div className="music-control">
    <button className={'float-button music-button '+(state==='on'?'playing':'')} onClick={toggle} disabled={!active}
      aria-label={t.music+' · '+(state==='on'?t.on:t.off)} aria-pressed={state==='on'} title={t.music+' · '+(state==='on'?t.on:t.off)}>
      <Icon name="music" size={21} muted={state!=='on'}/>
    </button>
    <div className="hidden-player" aria-hidden="true" inert><div ref={mount}/></div>
    {notice&&<div className="music-notice" role="status">
      <p>{t.musicUnavailable}</p>
      <button onClick={toggle}>{t.listen}</button>
      <button onClick={()=>setNotice(false)}>{t.close}</button>
    </div>}
  </div>
}

export function Scratch({t,onReveal}:{t:typeof copy.en;onReveal:()=>void}) {
  const canvas=useRef<HTMLCanvasElement>(null)
  const down=useRef(false)
  const last=useRef<{x:number;y:number}|null>(null)
  const cells=useRef(new Set<string>())
  useEffect(()=>{
    const el=canvas.current
    if(!el) return
    const draw=()=>{
      const r=el.getBoundingClientRect()
      if(!r.width || !r.height) return
      const ratio=Math.min(window.devicePixelRatio||1,2)
      el.width=r.width*ratio;el.height=r.height*ratio
      const c=el.getContext('2d')
      if(!c) return
      c.scale(ratio,ratio)
      const w=r.width,h=r.height
      const g=c.createLinearGradient(0,0,w,h)
      g.addColorStop(0,'#9b4d29');g.addColorStop(.28,'#e9ae5f');g.addColorStop(.5,'#ffda89');g.addColorStop(.75,'#c77a3c');g.addColorStop(1,'#884126')
      c.fillStyle=g;c.fillRect(0,0,w,h)
      c.strokeStyle='rgba(107,45,25,.22)';c.lineWidth=1
      for(let y=-12;y<h+20;y+=19) for(let x=-12;x<w+20;x+=19){
        c.beginPath();c.moveTo(x,y-7);c.quadraticCurveTo(x+10,y,x,y+7);c.quadraticCurveTo(x-10,y,x,y-7);c.stroke()
      }
      c.strokeStyle='#733d27';c.lineWidth=2;c.strokeRect(8,8,w-16,h-16)
      c.strokeStyle='#ffe2a3';c.lineWidth=1.5;c.setLineDash([2,4]);c.strokeRect(14,14,w-28,h-28);c.setLineDash([])
      c.textAlign='center';c.fillStyle='#542633';c.font='26px Georgia, serif';c.fillText('✿',w/2,h/2-26)
      c.font='italic 500 25px "Cormorant Garamond", "Noto Serif Devanagari", serif';c.fillText(t.scratchHint,w/2,h/2+8,w-42)
      c.font='600 12px "DM Sans", "Noto Serif Devanagari", sans-serif';c.fillText(t.scratchAction,w/2,h/2+33,w-36)
    }
    draw()
    document.fonts.ready.then(()=>{if(el.isConnected) draw()})
    const observer=new ResizeObserver(()=>{cells.current.clear();draw()})
    observer.observe(el)
    return ()=>observer.disconnect()
  },[t])
  const scratch=(e:ReactPointerEvent<HTMLCanvasElement>)=>{
    const el=e.currentTarget,r=el.getBoundingClientRect(),c=el.getContext('2d')
    if(!c || !r.width || !r.height) return
    const x=e.clientX-r.left,y=e.clientY-r.top,from=last.current??{x,y}
    const steps=Math.max(1,Math.ceil(Math.hypot(x-from.x,y-from.y)/9))
    c.save();c.setTransform(el.width/r.width,0,0,el.height/r.height,0,0);c.globalCompositeOperation='destination-out'
    for(let i=1;i<=steps;i++){
      const px=from.x+(x-from.x)*i/steps,py=from.y+(y-from.y)*i/steps
      c.beginPath();c.arc(px,py,26,0,Math.PI*2);c.fill()
      for(let dx=-20;dx<=20;dx+=10) for(let dy=-20;dy<=20;dy+=10)
        if(dx*dx+dy*dy<=400 && px+dx>=0 && px+dx<r.width && py+dy>=0 && py+dy<r.height)
          cells.current.add(Math.floor((px+dx)/12)+','+Math.floor((py+dy)/12))
    }
    c.restore();last.current={x,y}
    if(cells.current.size*144/(r.width*r.height)>.43) onReveal()
  }
  return <>
    <canvas ref={canvas} className="scratch-canvas" aria-label={t.scratchAction}
      onPointerDown={e=>{down.current=true;last.current=null;e.currentTarget.setPointerCapture(e.pointerId);scratch(e)}}
      onPointerMove={e=>{if(down.current) scratch(e)}}
      onPointerUp={()=>{down.current=false;last.current=null}}
      onPointerCancel={()=>{down.current=false;last.current=null}}/>
    <button className="scratch-access" onClick={onReveal}>{t.reveal} <Icon name="arrow" size={16}/></button>
  </>
}

export function Countdown({t}:{t:typeof copy.en}) {
  const [now,setNow]=useState(Date.now)
  useEffect(()=>{const id=setInterval(()=>setNow(Date.now()),1000);return ()=>clearInterval(id)},[])
  const values=remainingTime(now)
  return <div className="countdown">
    {values===null ? <p>{t.started}</p> : <>
      <p>{t.countdown}</p>
      <div className="count-line" role="timer">{values.map((v,i)=><div key={i}><strong>{String(v).padStart(2,'0')}</strong><span>{t.units[i]}</span></div>)}</div>
    </>}
  </div>
}
