import { useEffect, useRef } from 'react'
import type { CSSProperties } from 'react'

const stars=Array.from({length:26},(_,i)=>{
  const fraction=(n:number)=>((n*73+19)%101)/101
  const duration=15+fraction(i*7)*12
  return {
    left:((i*37+11)%100)+'%',
    '--fall-duration':duration+'s',
    '--fall-delay':(-fraction(i*13+4)*duration)+'s',
    '--star-size':(5+fraction(i*11+3)*7)+'px',
    '--star-drift':(fraction(i*17+2)*64-32)+'px',
    '--star-opacity':(.28+fraction(i*23+5)*.36).toFixed(2),
    '--star-color':['#ffe0a0','#fff2d3','#f4c46f'][i%3]
  } as CSSProperties
})

export function FallingStars() {
  const layer=useRef<HTMLDivElement>(null)
  useEffect(()=>{
    const update=()=>{if(layer.current) layer.current.dataset.paused=String(document.hidden)}
    update()
    document.addEventListener('visibilitychange',update)
    return ()=>document.removeEventListener('visibilitychange',update)
  },[])
  return <div className="falling-stars" ref={layer} aria-hidden="true">
    {stars.map((style,i)=><i key={i} style={style}/>)}
  </div>
}
