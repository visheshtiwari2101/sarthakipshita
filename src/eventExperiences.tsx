import { useEffect, useRef, useState } from 'react'
import type { Language } from './copy'
import { clearCelebration, startCelebration } from './celebrations'
import type { CelebrationKind } from './celebrations'
import { ButtonOrnament } from './eventVisuals'

const words = {
  en: {
    actions: ['Light the Deepak','Celebrate Haldi','Feel the Rhythm','Let the Celebration Begin','','Let the Golden Celebration Begin'],
    status: ['The diyas are lit.','Haldi handprints are appearing.','The dhols are dancing.','Colourful celebrations are sparkling.','','Golden confetti is falling.'],
    previous:'Previous vow',next:'Next vow',of:'of'
  },
  hi: {
    actions: ['दीपक जलाएँ','हल्दी का उत्सव मनाएँ','संगीत की लय महसूस करें','उत्सव का शुभारंभ करें','','सुनहरे उत्सव का शुभारंभ करें'],
    status: ['दोनों दीपक जल उठे हैं।','हल्दी की हथेलियाँ खिल उठी हैं।','ढोल लय में थिरक रहे हैं।','रंगीन उल्लास जगमगा रहा है।','','सुनहरी फुहार बरस रही है।'],
    previous:'पिछला वचन',next:'अगला वचन',of:'में से'
  }
}
const vows=['जीवन भर पोषण और सहयोग','हर चुनौती में साथ बढ़ना','मित्रता और साथ सँजोना','सपनों का सम्मान और सहयोग','खुशियाँ और जिम्मेदारियाँ बाँटना','ईमानदारी और निष्ठा निभाना','हर पड़ाव पर साथ निभाना']
const englishVows=['Nourish and support each other for life','Grow through every challenge','Cherish our friendship and companionship','Respect and support our dreams','Share joy and responsibilities','Remain honest and loyal','Stand together through every stage']

export function CompactVows({lang}:{lang:Language}) {
  const [index,setIndex]=useState(0)
  const t=words[lang]
  return <div className="vow-reader">
    <button type="button" aria-label={t.previous} disabled={index===0} onClick={()=>setIndex(i=>i-1)}>‹</button>
    <div className="vow-text" aria-live="polite"><span lang={lang}>{(lang==='hi'?vows:englishVows)[index]}</span><small>{index+1} {t.of} 7</small></div>
    <button type="button" aria-label={t.next} disabled={index===6} onClick={()=>setIndex(i=>i+1)}>›</button>
  </div>
}

export function EventExperience({index,lang}:{index:number;lang:Language}) {
  const t=words[lang]
  const [active,setActive]=useState(false)
  const timer=useRef<ReturnType<typeof setTimeout>|null>(null)
  const stop=useRef<(()=>void)|null>(null)
  useEffect(()=>()=>{if(timer.current) clearTimeout(timer.current);stop.current?.()},[])
  useEffect(()=>{
    const reset=(event:Event)=>{
      if((event as CustomEvent<number>).detail===index) return
      if(index===0){stop.current?.();stop.current=null;return}
      if(timer.current) clearTimeout(timer.current)
      stop.current?.();stop.current=null
      setActive(false)
    }
    window.addEventListener('wedding-interaction',reset)
    return ()=>window.removeEventListener('wedding-interaction',reset)
  },[index])
  useEffect(()=>{
    if(index!==0 || !active) return
    const interrupt=(event:Event)=>{
      if(event.target instanceof Element && event.target.closest('.experience-0 .experience-button') &&
        (event.type==='pointerdown' || (event instanceof KeyboardEvent && (event.key==='Enter'||event.key===' ')))) return
      stop.current?.();stop.current=null
    }
    const scroll=()=>{stop.current?.();stop.current=null}
    document.addEventListener('pointerdown',interrupt,true)
    document.addEventListener('click',interrupt,true)
    document.addEventListener('keydown',interrupt,true)
    document.addEventListener('input',interrupt,true)
    window.addEventListener('scroll',scroll,{passive:true})
    return ()=>{
      document.removeEventListener('pointerdown',interrupt,true)
      document.removeEventListener('click',interrupt,true)
      document.removeEventListener('keydown',interrupt,true)
      document.removeEventListener('input',interrupt,true)
      window.removeEventListener('scroll',scroll)
    }
  },[index,active])
  const activate=()=>{
    clearCelebration()
    window.dispatchEvent(new CustomEvent('wedding-interaction',{detail:index}))
    if(timer.current) clearTimeout(timer.current)
    stop.current?.()
    setActive(true)
    const kind:CelebrationKind|undefined=index===0?'glow':index===1?'haldi':index===3?'colour':index===5?'gold':undefined
    if(kind) stop.current=startCelebration(kind)
    timer.current=setTimeout(()=>{setActive(false);stop.current?.();stop.current=null},index===0?5000:3800)
  }
  const ornament=index===0?'diya':null
  return <div className={'event-experience experience-'+index+(active?' is-active':'')}>
    {index===4?<CompactVows lang={lang}/>:index===2?<div className="experience-action">
      <ButtonOrnament kind="dhol"/><WishLanterns lang={lang}/><ButtonOrnament kind="dhol"/>
    </div>:<div className="experience-action">
      {ornament&&<ButtonOrnament kind={ornament}/>}
      <button className="experience-button" type="button" onClick={activate}>{t.actions[index]}</button>
      {ornament&&<ButtonOrnament kind={ornament}/>}
    </div>}
    <span className="experience-status" role="status">{active?t.status[index]:''}</span>
  </div>
}

export function WishLanterns({lang}:{lang:Language}) {
  const stop=useRef<(()=>void)|null>(null)
  const timer=useRef<ReturnType<typeof setTimeout>|null>(null)
  const [active,setActive]=useState(false)
  useEffect(()=>()=>{stop.current?.();if(timer.current) clearTimeout(timer.current)},[])
  const release=()=>{
    window.dispatchEvent(new CustomEvent('wedding-interaction',{detail:6}))
    if(timer.current) clearTimeout(timer.current)
    stop.current?.()
    stop.current=startCelebration('lanterns')
    setActive(true)
    timer.current=setTimeout(()=>{setActive(false);stop.current?.();stop.current=null},6500)
  }
  return <>
    <button className="experience-button" type="button" onClick={release}>{lang==='hi'?'शुभ कामना की लालटेन छोड़ें':'Release the Wish Lantern'}</button>
    <span className="experience-status" role="status">{active?(lang==='hi'?'लालटेन आकाश में उड़ रही हैं।':'The wish lanterns are rising.'):''}</span>
  </>
}
