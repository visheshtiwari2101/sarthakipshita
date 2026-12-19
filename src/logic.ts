import { address, copy, hindiTimes, venue } from './copy.ts'
import type { Language } from './copy.ts'

export const weddingStart = Date.parse('2027-02-01T10:00:00+05:30')

export function remainingTime(now: number): number[] | null {
  if (now >= weddingStart) return null
  const seconds = Math.ceil((weddingStart - now) / 1000)
  return [
    Math.floor(seconds / 86400),
    Math.floor(seconds / 3600) % 24,
    Math.floor(seconds / 60) % 60,
    seconds % 60,
  ]
}

export function whatsappLink(lang: Language, name: string, guests: string, attendance: number, message: string): string {
  const t = copy[lang]
  if (!name.trim() || !Number.isInteger(attendance) || attendance < 0 || attendance >= t.attendanceOptions.length) {
    throw new Error('Valid name and attendance are required')
  }
  const body = [
    t.hello, '', t.rsvpMessage, '',
    `${t.name}: ${name.trim()}`,
    `${t.guestLabel}: ${guests}`,
    `${t.attendanceLabel}: ${t.attendanceOptions[attendance]}`,
    '', `${t.messageLabel}:`, message.trim() || '—', '', t.signoff,
  ].join('\n')
  return `https://wa.me/918770443795?text=${encodeURIComponent(body)}`
}

export function googleCalendarLink(lang: Language = 'en'): string {
  const hi = lang === 'hi'
  const params = new URLSearchParams({
    action: 'TEMPLATE',
    text: 'Sarthak & Ipshita Wedding',
    dates: '20270201/20270203',
    ctz: 'Asia/Kolkata',
    location: `${venue}, ${address}`,
    details: 'Wedding celebrations (IST)\n01 Feb: Ganesh Pujan, Mandap and Mamera 10:00 AM · Haldi Carnival 02:00 PM · Sangeet 07:30 PM\n02 Feb: Var Nikaasi 09:30 AM · Shubh Lagn 12:25 PM · Reception 07:00 PM\n#IpshiGotSartified',
  })
  if (hi) {
    params.set('text', 'सार्थक और इप्शिता का विवाह')
    params.set('location', copy.hi.venueName+', '+copy.hi.venueAddress)
    params.set('details', 'सभी समय भारतीय मानक समय के अनुसार हैं।\n01 फरवरी: '+copy.hi.names.slice(0,3).map((n,i)=>n+' '+hindiTimes[i]).join(' · ')+'\n02 फरवरी: '+copy.hi.names.slice(3).map((n,i)=>n+' '+hindiTimes[i+3]).join(' · ')+'\n'+copy.hi.hashtag)
  }
  return `https://calendar.google.com/calendar/render?${params}`
}

export function hindiCalendar(): string {
  const t=copy.hi
  const escape=(s:string)=>s.replace(/\\/g,'\\\\').replace(/\n/g,'\\n').replace(/,/g,'\\,').replace(/;/g,'\\;')
  const description='सभी समय भारतीय मानक समय के अनुसार हैं।\n'+t.names.map((n,i)=>t.dates[i<3?0:1]+' · '+n+' '+hindiTimes[i]).join('\n')+'\n'+t.hashtag
  const lines=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Wedding Invitation//HI','CALSCALE:GREGORIAN','BEGIN:VEVENT',
    'UID:sarthak-ipshita-20270201@wedding-invitation','DTSTAMP:20261219T000000Z','DTSTART;VALUE=DATE:20270201',
    'DTEND;VALUE=DATE:20270203','SUMMARY:'+escape('सार्थक और इप्शिता का विवाह'),
    'LOCATION:'+escape(t.venueName+', '+t.venueAddress),'DESCRIPTION:'+escape(description),'END:VEVENT','END:VCALENDAR']
  const encoder=new TextEncoder()
  return lines.map(line=>{
    const chunks:string[]=[]
    let chunk=''
    for(const char of line){
      if(encoder.encode(chunk+char).length>75){chunks.push(chunk);chunk=' '}
      chunk+=char
    }
    chunks.push(chunk)
    return chunks.join('\r\n')
  }).join('\r\n')+'\r\n'
}
