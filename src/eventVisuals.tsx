import { useId } from 'react'

export function ButtonOrnament({kind}:{kind:'diya'|'dhol'}) {
  const id=useId().replace(/:/g,'')
  if(kind==='diya') return <svg className="button-ornament diya-ornament" viewBox="0 0 48 48" aria-hidden="true">
    <defs>
      <linearGradient id={id+'clay'} x2="0" y2="1"><stop stopColor="#ffd28a"/><stop offset=".5" stopColor="#b85e29"/><stop offset="1" stopColor="#73341e"/></linearGradient>
      <radialGradient id={id+'halo'}><stop stopColor="#ffe293" stopOpacity=".9"/><stop offset="1" stopColor="#ffad39" stopOpacity="0"/></radialGradient>
    </defs>
    <circle className="ornament-halo" cx="24" cy="19" r="19" fill={'url(#'+id+'halo)'}/>
    <g className="ornament-flame"><path d="M24 27C14 21 22 13 25 6c0 8 9 13 3 19Z" fill="#ffbc4c"/><path d="M24 26q-4-5 1-12 0 6 3 9Z" fill="#fff0af"/></g>
    <path d="M6 29q18 5 36-2-5 14-18 15T6 29Z" fill={'url(#'+id+'clay)'} stroke="#f0b96c"/>
    <path d="M10 33q14 6 27-1M16 38q8 3 16-1" fill="none" stroke="#ffd38a" strokeWidth="1.2"/>
  </svg>
  return <svg className="button-ornament dhol-ornament" viewBox="0 0 48 48" aria-hidden="true">
    <defs><linearGradient id={id+'wood'} x2="0" y2="1"><stop stopColor="#e2a85a"/><stop offset=".5" stopColor="#a54b29"/><stop offset="1" stopColor="#64311f"/></linearGradient></defs>
    <g transform="rotate(-15 24 24)">
      <path d="M9 13q15 6 30 0v22q-15-5-30 0Z" fill={'url(#'+id+'wood)'} stroke="#f2bd74"/>
      <path d="m10 15 7 18 6-17 7 17 7-18M11 32l6-16 7 17 7-17 6 16" fill="none" stroke="#f8d28a" strokeWidth="1.2"/>
      <ellipse cx="9" cy="24" rx="5" ry="12" fill="#edc995" stroke="#ad743b" strokeWidth="2"/>
      <ellipse cx="39" cy="24" rx="4" ry="11" fill="#c68b53" stroke="#f3bf76" strokeWidth="2"/>
    </g>
  </svg>
}
