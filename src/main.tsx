import { createRoot } from 'react-dom/client'
import { useEffect, useRef, useState } from 'react'
import type { FormEvent } from 'react'
import { copy, eventDates, hindiTimes, maps, times } from './copy'
import type { Language } from './copy'
import { googleCalendarLink, hindiCalendar, whatsappLink } from './logic'
import { Countdown, Icon, Music, Scratch, PetalPointer } from './interactions'
import { EventExperience } from './eventExperiences'
import '@fontsource/cormorant-garamond/latin-500.css'
import '@fontsource/cormorant-garamond/latin-600.css'
import '@fontsource/cormorant-garamond/latin-500-italic.css'
import '@fontsource/dm-sans/latin-400.css'
import '@fontsource/dm-sans/latin-600.css'
import '@fontsource/dm-sans/latin-700.css'
import '@fontsource/noto-serif-devanagari/devanagari-400.css'
import '@fontsource/noto-serif-devanagari/devanagari-600.css'
import '@fontsource/allura/latin-400.css'
import './style.css'
import './refinement.css'

const art='/art/'
const contacts=[
  {name:'Sarthak',phone:'8770443795',instagram:'https://www.instagram.com/sarthak.shah07',handle:'sarthak.shah07'},
  {name:'Ipshita',phone:'9111166782',instagram:'https://www.instagram.com/_ip_shi/',handle:'_ip_shi'},
]

function Flora() {
  return <div className="flora" aria-hidden="true">
    <img className="flora-left" src={art+'grove.webp'} srcSet={art+'grove-small.webp 480w, '+art+'grove.webp 1024w'} sizes="(max-width: 759px) 26vw, 22vw" alt="" loading="lazy"/>
    <img className="flora-right" src={art+'grove.webp'} srcSet={art+'grove-small.webp 480w, '+art+'grove.webp 1024w'} sizes="(max-width: 759px) 26vw, 22vw" alt="" loading="lazy"/>
  </div>
}

function App() {
  const [lang,setLang]=useState<Language>(()=>{try{return sessionStorage.getItem('wedding-language')==='hi'?'hi':'en'}catch{return 'en'}})
  const [entered,setEntered]=useState(false)
  const [revealed,setRevealed]=useState(false)
  const [name,setName]=useState('')
  const [guests,setGuests]=useState('1')
  const [attendance,setAttendance]=useState('')
  const [message,setMessage]=useState('')
  const [errors,setErrors]=useState({name:false,attendance:false})
  const [waLink,setWaLink]=useState('')
  const main=useRef<HTMLElement>(null)
  const timeline=useRef<HTMLDivElement>(null)
  const vine=useRef<HTMLDivElement>(null)
  const vineBloom=useRef<HTMLDivElement>(null)
  const petals=useRef<HTMLDivElement>(null)
  const t=copy[lang]
  const reduced=()=>window.matchMedia('(prefers-reduced-motion: reduce)').matches

  useEffect(()=>{
    document.documentElement.lang=lang
    try{sessionStorage.setItem('wedding-language',lang)}catch{/* storage unavailable */}
  },[lang])

  useEffect(()=>{
    if('scrollRestoration' in history) history.scrollRestoration='manual'
    window.scrollTo(0,0)
  },[])

  const shower=(count=10)=>{
    if(reduced() || !petals.current) return
    for(let i=0;i<count;i++){
      const p=document.createElement('i')
      p.className='petal '+(i%3===0?'petal-flower':'')
      p.style.left=(Math.random()*100)+'%'
      p.style.setProperty('--drift',(Math.random()*150-75)+'px')
      p.style.setProperty('--petal-color',['#f2ad42','#e76d83','#f9db99','#d55c72'][Math.floor(Math.random()*4)])
      p.style.setProperty('--duration',(2.8+Math.random()*1.8)+'s')
      p.style.animationDelay=(Math.random()*.4)+'s'
      petals.current.appendChild(p)
      p.addEventListener('animationend',()=>p.remove(),{once:true})
    }
  }
  useEffect(()=>{
    if(!entered) return
    let frame=0,lastY=window.scrollY,travel=0,lastSpawn=0
    const sections=Array.from(document.querySelectorAll<HTMLElement>('.main-content .ornate-section'))
    const reduceMotion=reduced()
    const update=()=>{
      frame=0
      const scrollRange=Math.max(1,document.documentElement.scrollHeight-window.innerHeight)
      const progress=Math.max(0,Math.min(1,window.scrollY/scrollRange))
      if(!reduceMotion) main.current?.style.setProperty('--ambient-hue',String(24+progress*118))
      if(!reduceMotion) sections.forEach(section=>{
        const r=section.getBoundingClientRect()
        if(r.bottom>0 && r.top<window.innerHeight){
          const distance=(r.top+r.height/2-window.innerHeight/2)
          const limit=window.innerWidth<760?10:24
          section.style.setProperty('--depth',Math.max(-limit,Math.min(limit,-distance*.035))+'px')
        }
      })
      if(timeline.current && vine.current){
        const r=timeline.current.getBoundingClientRect()
        const progress=Math.max(0,Math.min(1,(window.innerHeight*.72-r.top)/Math.max(1,r.height)))
        vine.current.style.clipPath='inset(0 0 '+(100-progress*100)+'% 0)'
        if(vineBloom.current){
          vineBloom.current.style.top=(progress*100)+'%'
          vineBloom.current.style.opacity=progress>0 && progress<1?'1':'0'
        }
      }
      if(!reduced()) document.querySelectorAll<HTMLElement>('.parallax-art').forEach(el=>{
        const r=el.getBoundingClientRect()
        if(r.bottom>0 && r.top<window.innerHeight){
          const shift=Math.max(-8,Math.min(8,(r.top+r.height/2-window.innerHeight/2)*.025))
          el.style.setProperty('--art-shift',shift+'px')
        }
      })
    }
    const scroll=()=>{
      const y=window.scrollY
      travel+=Math.abs(y-lastY);lastY=y
      if(travel>480 && Date.now()-lastSpawn>1800){shower(4);travel=0;lastSpawn=Date.now()}
      if(!frame) frame=requestAnimationFrame(update)
    }
    const observer=new IntersectionObserver(entries=>entries.forEach(e=>{
      if(e.isIntersecting){e.target.classList.add('shown');observer.unobserve(e.target)}
    }),{rootMargin:'0px 0px 7% 0px',threshold:.04})
    document.querySelectorAll('.scroll-reveal, .section-heading, .invocation-copy, .venue-panel').forEach(el=>{
      if(!reduced() && el.getBoundingClientRect().top>window.innerHeight){el.classList.add('will-reveal');observer.observe(el)}
    })
    window.addEventListener('scroll',scroll,{passive:true})
    window.addEventListener('resize',scroll)
    update()
    return ()=>{observer.disconnect();window.removeEventListener('scroll',scroll);window.removeEventListener('resize',scroll);cancelAnimationFrame(frame)}
  },[entered])

  const enter=()=>{
    setEntered(true)
    requestAnimationFrame(()=>requestAnimationFrame(()=>{
      window.scrollTo({top:0,behavior:'instant'})
      main.current?.focus({preventScroll:true})
      shower(12)
    }))
  }
  const reveal=()=>{setRevealed(true);shower(18)}
  const submit=(e:FormEvent)=>{
    e.preventDefault()
    const next={name:!name.trim(),attendance:!attendance}
    setErrors(next)
    if(next.name || next.attendance) return
    const link=whatsappLink(lang,name,guests,Number(attendance)-1,message)
    setWaLink(link)
    window.open(link,'_blank','noopener,noreferrer')
  }

  return <>
    <div className="petal-layer" ref={petals} aria-hidden="true"/>
    <PetalPointer/>
    <div className="floating-controls">
      <div className={'language-toggle '+(lang==='hi'?'is-hindi':'')} role="group" aria-label={t.language}>
        <span className="language-indicator" aria-hidden="true"/>
        <button type="button" lang="en" aria-pressed={lang==='en'} onClick={()=>setLang('en')}>English</button>
        <button type="button" lang="hi" aria-pressed={lang==='hi'} onClick={()=>setLang('hi')}>हिंदी</button>
      </div>
      <Music t={t} active={entered}/>
    </div>

    {!entered&&<section className="hero" id="opening">
      <div className="opening-art" aria-hidden="true"><i/><i/><i/><i/></div>
      <div className="hero-content">
        <img className="official-logo hero-medallion" src="/wedding-logo.png" alt={t.heroArt}/>
        <h1>{t.heroTitle1} <i>{t.and}</i> {t.heroTitle2}</h1>
        <p>{t.heroIntro}</p>
        <button className="primary-button" onClick={enter}>{t.enter}<Icon name="arrow"/></button>
      </div>
      <div className="hero-caption" aria-hidden="true"><span>{t.heroFoot}</span></div>
    </section>}

    {entered&&<main ref={main} tabIndex={-1} className="main-content">
      <section className="invocation ornate-section">
        <Flora/>
        <div className="section-inner invocation-layout scroll-reveal">
          <div className="ganesha-frame"><img src={art+'ganesha.png'} alt={t.ganeshaAlt} width="360" height="360"/></div>
          <div className="invocation-copy">
            <div className="eyebrow">{t.blessings}</div><h2>{t.invocation}</h2>
            <p className="shloka" lang="hi">वक्रतुण्ड महाकाय सूर्यकोटि समप्रभ।<br/>निर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा॥</p>
            <div className="flourish" aria-hidden="true">✦</div>
          </div>
        </div>
      </section>

      <section className="invitation ornate-section">
        <Flora/>
        <div className="section-inner invitation-inner scroll-reveal">
          <div className="eyebrow">{t.inviteEyebrow}</div><h2>{t.inviteTitle}</h2>
          <p className="lead">{t.inviteText}</p>
          <img className="official-logo invite-medallion" src="/wedding-logo.png" alt={t.heroArt} loading="lazy"/>
          <div className="family-grid">
            <div className="family-panel"><h3>{t.heroTitle1}</h3>
              <p><small>{t.grandson}</small>{t.familyNames[0]}<br/>{t.familyNames[1]}</p>
              <p><small>{t.son}</small>{t.familyNames[2]}<br/>{t.familyNames[3]}</p>
            </div>
            <div className="family-panel"><h3>{t.heroTitle2}</h3>
              <p><small>{t.granddaughter}</small>{t.familyNames[4]}<br/>{t.familyNames[5]}</p>
              <p><small>{t.daughter}</small>{t.familyNames[6]}<br/>{t.familyNames[7]}</p>
            </div>
          </div>
          <p className="hashtag">{t.hashtag}</p>
        </div>
      </section>

      <section className="date-section ornate-section">
        <img className="date-parrot" src={art+'parrot.webp'} alt="" aria-hidden="true" loading="lazy"/>
        <div className="section-inner date-inner scroll-reveal">
          <div className="eyebrow">{t.dateEyebrow}</div><h2>{t.dateTitle}</h2>
          <div className={'scratch-frame '+(revealed?'revealed':'')}>
            {revealed?<div className="date-reveal" role="status">
              <Icon name="calendar" size={30}/><h3>{t.dateRange}</h3><p>{t.dateDays}</p>
            </div>:<>
              <div className="date-underlay" aria-hidden="true"><Icon name="calendar" size={30}/><h3>{t.dateRange}</h3><p>{t.dateDays}</p></div>
              <Scratch t={t} onReveal={reveal}/>
            </>}
          </div>
          {revealed&&<Countdown t={t}/>}
          <div className="calendar-actions">
            <a className="outline-button" href={googleCalendarLink(lang)} target="_blank" rel="noreferrer"><Icon name="calendar"/>{t.google}</a>
            <a className="outline-button" href={lang==='hi'?'data:text/calendar;charset=utf-8,'+encodeURIComponent(hindiCalendar()):'/wedding.ics'} download="Sarthak-Ipshita-Wedding.ics"><Icon name="calendar"/>{t.apple}</a>
          </div>
        </div>
      </section>

      <section className="events ornate-section" id="events">
        <div className="section-inner events-inner">
          <div className="section-heading scroll-reveal"><div className="eyebrow">{t.timelineEyebrow}</div>
            <h2>{t.timelineTitle}</h2><p className="lead">{t.timelineText}</p>
          </div>
          <div className="timeline" ref={timeline}>
            <div className="vine-track" aria-hidden="true"><div className="vine-progress" ref={vine}/><div className="vine-bloom" ref={vineBloom}>✿</div></div>
            {t.names.map((event,i)=>{
              const day=i<3?0:1
              return <div className={'timeline-row row-'+(i%2)+' event-'+i} key={i}>
                {i%3===0&&<div className="day-marker"><span>{t.day} 0{day+1}</span><strong>{t.dates[day]}</strong></div>}
                <article className="event-card scroll-reveal">
                  <div className="event-art-stage">
                    <img className="parallax-art" src={art+(i===3?'var-nikaasi-fireworks.svg':'event-'+(i+1)+'.svg')} alt="" decoding="async"/>
                  </div>
                  <div className="event-info">
                    <div className="event-badge">
                      <span><Icon name="calendar" size={17}/>{t.dates[day]}</span>
                      <time dateTime={eventDates[i]}>{lang==='hi'?hindiTimes[i]:times[i]}</time>
                    </div>
                    <h3>{event}</h3><p>{t.descriptions[i]}</p>
                    <a className="event-venue" href={maps} target="_blank" rel="noreferrer"><Icon name="pin" size={17}/>{t.venueName}</a>
                    <EventExperience index={i} lang={lang}/>
                  </div>
                </article>
              </div>
            })}
          </div>
        </div>
      </section>

      <section className="venue-section ornate-section" id="venue">
        <div className="venue-landscape" aria-hidden="true"/>
        <div className="section-inner venue-inner scroll-reveal">
          <div className="venue-panel"><div className="eyebrow">{t.venueEyebrow}</div><h2>{t.venueTitle}</h2>
            <h3><a href={maps} target="_blank" rel="noreferrer">{t.venueName}</a></h3>
            <address><a href={maps} target="_blank" rel="noreferrer">{t.venueAddress}</a></address>
            <a className="primary-button" href={maps} target="_blank" rel="noreferrer"><Icon name="pin"/>{t.directions}<Icon name="arrow"/></a>
          </div>
        </div>
      </section>

      <section className="rsvp-section ornate-section" id="rsvp">
        <Flora/>
        <div className="section-inner rsvp-inner scroll-reveal">
          <div className="section-heading"><div className="eyebrow">{t.rsvpEyebrow}</div><h2>{t.rsvpTitle}</h2><p className="lead">{t.rsvpText}</p></div>
          <form className="rsvp-form" onSubmit={submit} noValidate>
            <label>{t.name}<input value={name} onChange={e=>setName(e.target.value)} autoComplete="name" required aria-invalid={errors.name}/>
              {errors.name&&<span className="error">{t.nameError}</span>}</label>
            <label>{t.guests}<select value={guests} onChange={e=>setGuests(e.target.value)}>
              {Array.from({length:20},(_,i)=><option key={i} value={i+1}>{i+1}</option>)}
            </select></label>
            <fieldset className="attendance-field"><legend>{t.attendance}</legend>
              <div className="attendance-options">{t.attendanceOptions.map((v,i)=><label className={'attendance-option '+(attendance===String(i+1)?'selected':'')} key={i}>
                <input type="radio" name="attendance" value={i+1} checked={attendance===String(i+1)} onChange={e=>setAttendance(e.target.value)} required/>
                <span>{v}</span>
              </label>)}</div>
              {errors.attendance&&<span className="error">{t.attendanceError}</span>}
            </fieldset>
            <label>{t.message} <small>({t.optional})</small><textarea value={message} onChange={e=>setMessage(e.target.value)} rows={4}/></label>
            <button className="primary-button" type="submit"><Icon name="chat"/>{t.send}<Icon name="arrow"/></button>
            {waLink&&<div className="notice" role="status">{t.whatsappNotice} <a href={waLink} target="_blank" rel="noreferrer">{t.openWhatsApp} ↗</a></div>}
          </form>
        </div>
      </section>

      <footer className="closing ornate-section">
        <div className="section-inner closing-inner scroll-reveal">
          <div className="eyebrow">{t.contactEyebrow}</div><h2>{t.contactTitle}</h2><p className="lead">{t.contactText}</p>
          <div className="contacts">{contacts.map((person,i)=><div className="contact-card" key={person.name}>
            <small>{i===0?t.groom:t.bride}</small><h3>{t.personNames[i]}</h3>
            <a href={'tel:+91'+person.phone}><Icon name="phone" size={17}/>+91 {person.phone}</a>
            <a href={'https://wa.me/91'+person.phone} target="_blank" rel="noreferrer"><Icon name="chat" size={17}/>{t.whatsapp}</a>
            <a href={person.instagram} target="_blank" rel="noreferrer"><Icon name="instagram" size={17}/>@{person.handle}</a>
          </div>)}</div>
          <img className="official-logo closing-medallion" src="/wedding-logo.png" alt={t.heroArt} loading="lazy"/>
          <p className="closing-message">{t.closing}</p><p className="hashtag">{t.hashtag}</p>
        </div>
      </footer>
    </main>}
  </>
}

createRoot(document.getElementById('root')!).render(<App/>)
