type PlaybackTarget = { playVideo:()=>void; pauseVideo:()=>void }

export function handlePlaybackState(
  state:number, wanted:boolean, player:PlaybackTarget,
  onPlaying:()=>void, onStopped:()=>void
) {
  if(state===1){
    if(wanted) onPlaying()
    else player.pauseVideo()
  } else if(state===0 && wanted){
    player.playVideo()
  } else if(state===2 || state===0){
    onStopped()
  }
}
