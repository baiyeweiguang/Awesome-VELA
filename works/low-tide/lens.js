({w,h,svg})=>{
  function surface(){
    const sheet=document.createElement("canvas")
    sheet.width=w
    sheet.height=h
    return sheet.getContext("2d",{alpha:false,willReadFrequently:true})
  }
  const c=surface(), res=surface()
  const buffer=new Uint32Array(w*h*4), image=res.createImageData(w,h)
  const linear=new Uint32Array(256), display=new Uint8ClampedArray(65536)
  for(let i=0;i<256;i++){
    const s=i/255
    linear[i]=Math.round(65535*(s<.04045?s/12.92:((s+.055)/1.055)**2.4))
  }
  for(let i=0;i<65536;i++){
    const a=i/65535
    display[i]=Math.round(255*(a<.0031308?12.92*a:1.055*a**(1/2.4)-.055))
  }
  const src=svg.replace(/<svg\b[^>]*>/,s=>s.replace(/ (height|width)="[^"]+"/g,'').replace('<svg ', '<svg width="'+w+'" height="'+h+'" '))
  const pieces=src.replace(/<(animateTransform|animateMotion|animate|set)\b[^>]*>/g,s=>{
      const start=s.match(/\bbegin="([^"]+)"/)
      if(start && parseFloat(start[1])!==0) throw Error("unexpected timing "+s.slice(0,110))
      return s.replace(/ begin="[^"]*"/,'').replace(/^<([a-zA-Z]+)/,'<$1 begin="@time@s"')
  }).split('@time@')
  if(pieces.length<2) throw Error("No SMIL")
  window.shoot=async times=>{
    buffer.fill(0)
    for(const t of times){
      const blob=new Blob([pieces.join((-t).toFixed(9))],{type:'image/svg+xml;charset=utf-8'})
      const href=URL.createObjectURL(blob)
      const pic=new Image(w,h)
      pic.src=href
      await pic.decode()
      c.drawImage(pic,0,0,w,h)
      URL.revokeObjectURL(href)
      const px=c.getImageData(0,0,w,h).data
      for(let i=0;i<px.length;i++) buffer[i]+=linear[px[i]]
    }
    const ns=times.length,k=.5*ns
    for(let i=0;i<buffer.length;i++) image.data[i]=display[((buffer[i]+k)/ns)|0]
    res.putImageData(image,0,0)
    return res.canvas.toDataURL('image/png').split(',')[1]
  }
}
