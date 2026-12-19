import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { googleCalendarLink, hindiCalendar, remainingTime, weddingStart, whatsappLink } from '../src/logic.ts'

test('countdown uses 10 AM IST and ends at the start', () => {
  assert.equal(new Date(weddingStart).toISOString(), '2027-02-01T04:30:00.000Z')
  assert.deepEqual(remainingTime(weddingStart - 90061000), [1, 1, 1, 1])
  assert.deepEqual(remainingTime(weddingStart - 1), [0, 0, 0, 1])
  assert.equal(remainingTime(weddingStart), null)
  assert.equal(remainingTime(weddingStart + 1000), null)
})

test('calendar links cover both days in IST', () => {
  const url = new URL(googleCalendarLink())
  assert.equal(url.hostname, 'calendar.google.com')
  assert.equal(url.searchParams.get('dates'), '20270201/20270203')
  assert.equal(url.searchParams.get('ctz'), 'Asia/Kolkata')
  assert.match(url.searchParams.get('details')!, /Shubh Lagn 12:25 PM/)
  const ics = readFileSync(new URL('../public/wedding.ics', import.meta.url), 'utf8').replace(/\r\n /g, '')
  assert.match(ics, /DTSTART;VALUE=DATE:20270201/)
  assert.match(ics, /DTEND;VALUE=DATE:20270203/)
  assert.match(ics, /Asia\/Kolkata/)
  assert.match(ics, /Reception 07:00 PM/)
  assert.ok(ics.endsWith('END:VCALENDAR\r\n'))
})

test('WhatsApp encodes guest details and translates labels', () => {
  const url = new URL(whatsappLink('en', 'Asha & Dev', '2', 2, 'Love!'))
  assert.equal(url.pathname, '/918770443795')
  const message = url.searchParams.get('text')!
  assert.match(message, /Asha & Dev/)
  assert.match(message, /Attendance: Both days/)
  assert.match(message, /Number of guests: 2/)
  assert.match(message, /Love!/)
  assert.match(new URL(whatsappLink('hi', 'आशा', '1', 3, '')).searchParams.get('text')!, /नहीं आ सकेंगे/)
  assert.throws(() => whatsappLink('en', ' ', '1', 0, ''))
  assert.throws(() => whatsappLink('en', 'Asha', '1', -1, ''))
})

test('Hindi calendar exports retain dates, times and UTF-8 folding', () => {
  const url = new URL(googleCalendarLink('hi'))
  assert.equal(url.searchParams.get('dates'), '20270201/20270203')
  assert.match(url.searchParams.get('location')!, /453441/)
  assert.match(url.searchParams.get('details')!, /12:25/)
  const calendar = hindiCalendar()
  assert.match(calendar.replace(/\r\n /g, ''), /शुभ लग्न दोपहर 12:25/)
  assert.match(calendar, /DTSTART;VALUE=DATE:20270201/)
  for (const line of calendar.split('\r\n')) assert.ok(Buffer.byteLength(line, 'utf8') <= 75)
})

test('all six ceremonies retain their IST dates and times', async () => {
  const { eventDates, times } = await import('../src/copy.ts')
  assert.deepEqual(eventDates.map((date: string) => new Date(date).toISOString()), [
    '2027-02-01T04:30:00.000Z', '2027-02-01T08:30:00.000Z',
    '2027-02-01T14:00:00.000Z', '2027-02-02T04:00:00.000Z',
    '2027-02-02T06:55:00.000Z', '2027-02-02T13:30:00.000Z',
  ])
  assert.deepEqual(times, ['10:00 AM','02:00 PM','07:30 PM','09:30 AM','12:25 PM','07:00 PM'])
  const weekday = new Intl.DateTimeFormat('en-GB', { weekday: 'long', timeZone: 'Asia/Kolkata' })
  assert.deepEqual(eventDates.map((date: string) => weekday.format(new Date(date))), [
    'Monday','Monday','Monday','Tuesday','Tuesday','Tuesday',
  ])
})

test('music loops on completion only while playback is requested', async () => {
  const { handlePlaybackState } = await import('../src/musicPlayback.ts')
  const calls:string[] = []
  const player = { playVideo:()=>calls.push('play'), pauseVideo:()=>calls.push('pause') }
  const playing = ()=>calls.push('playing')
  const stopped = ()=>calls.push('stopped')
  handlePlaybackState(0,true,player,playing,stopped)
  handlePlaybackState(1,true,player,playing,stopped)
  handlePlaybackState(2,false,player,playing,stopped)
  handlePlaybackState(0,false,player,playing,stopped)
  assert.deepEqual(calls,['play','playing','stopped','stopped'])
})
