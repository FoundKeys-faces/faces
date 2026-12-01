"""FoundKeys gift confirmation artwork.
Turns an invitation artwork (1179x1762) into the 'An example of a branded ...' version used in
the "your gift is on its way" email.  Usage:
  python3 gift_art.py SRC.jpg DST.jpg k|c "Recipient Name"
Exits non-zero (and writes nothing) if the artwork layout is not the expected one."""
from PIL import Image, ImageDraw, ImageFont
import os, sys
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/'
CFG={'k':dict(blank=[(1395,1505)],band=(430,1350),shift=80,line=(1636,1676),site='foundkeys.co',cap=(1292,1332,1319),what='key'),'c':dict(blank=[(1345,1455)],band=(430,1300),shift=150,line=(1591,1630),site='foundwallet.co',cap=(1236,1276,1263),what='wallet')}
def retext(src,dst,kind,product,who='David Smith'):
    im=Image.open(src).convert('RGB'); W,H=im.size; s=W/1179; c=CFG[kind]; navy=(12,32,82)
    if abs(H/W-1762/1179)>0.01: raise SystemExit('unexpected artwork size %sx%s'%(W,H))
    def bright(y0,y1):
        return sum(1 for y in range(int(y0*s),int(y1*s),2) for x in range(0,W,4) if sum(im.getpixel((x,y)))>500)
    acc=c['blank'][0]
    if bright(134,207)<20 or bright(acc[0],acc[1])<20 or bright(410,500)>2: raise SystemExit('artwork layout not recognised')
    d=ImageDraw.Draw(im)
    for a,b in c['blank']: d.rectangle([0,int(a*s),W,int(b*s)],fill=navy)
    a,b=int(c['band'][0]*s),int(c['band'][1]*s); sh=int(c['shift']*s)
    band=im.crop((0,a,W,b)); d.rectangle([0,a,W,b+sh],fill=navy); im.paste(band,(0,a+sh)); d=ImageDraw.Draw(im)
    d.rectangle([0,int(110*s),W,int(350*s)],fill=navy)
    L=ImageFont.truetype(F+'Poppins-Light.ttf',int(80*s)); B=ImageFont.truetype(F+'Poppins-Bold.ttf',int(80*s))
    t1='An example of a branded'; w=d.textlength(t1,font=L); d.text(((W-w)/2,int(205*s)),t1,font=L,fill='white',anchor='ls')
    t2=product+'.'; w=d.textlength(t2,font=B); d.text(((W-w)/2,int(300*s)),t2,font=B,fill='white',anchor='ls')
    d.rectangle([0,int(360*s),W,int(462*s)],fill=navy)
    SL=ImageFont.truetype(F+'Poppins-Light.ttf',int(34*s))
    SB=ImageFont.truetype(F+'Poppins-Medium.ttf',int(34*s))
    parts=[('A small thought with ',SL),(f"lifetime worldwide {c['what']} retrieval",SB),(',',SL)]
    tw=sum(d.textlength(t,font=f) for t,f in parts); x=(W-tw)/2
    for t,f in parts: d.text((x,int(397*s)),t,font=f,fill=(229,240,255),anchor='ls'); x+=d.textlength(t,font=f)
    t='for less than the cost of a round of coffees.'; w=d.textlength(t,font=SL); d.text(((W-w)/2,int(446*s)),t,font=SL,fill=(229,240,255),anchor='ls')
    ca,cb,cbase=c['cap']; d.rectangle([0,int((ca+c['shift'])*s),W,int((cb+c['shift'])*s)],fill=navy)
    I=ImageFont.truetype(F+'Poppins-LightItalic.ttf',int(30*s)); t='How it could look with your laser engraved logo.'
    w=d.textlength(t,font=I); d.text(((W-w)/2,int((cbase+c['shift'])*s)),t,font=I,fill=(182,197,238),anchor='ls')
    la,lb=c['line']; d.rectangle([0,int(la*s),W,int(lb*s)],fill=navy)
    R=ImageFont.truetype(F+'Poppins-Regular.ttf',int(30*s)); items=[c['site'],'hello@'+c['site'],'01764 363 888']; g=int(30*s)
    ws=[d.textlength(t,font=R) for t in items]; tot=sum(ws)+4*g; x=(W-tot)/2; base=int((lb-7)*s)
    for i,(t,w) in enumerate(zip(items,ws)):
        d.text((x,base),t,font=R,fill=(247,244,255),anchor='ls'); x+=w
        if i<len(items)-1:
            x+=g; d.line([(x,base-int(24*s)),(x,base+int(4*s))],fill=(70,90,140),width=max(1,int(1.5*s))); x+=g
    if kind=='k':
        fa,fb=int(1525*s),int(1680*s); up=int(30*s); blk=im.crop((0,fa,W,fb)); d.rectangle([0,fa-up,W,fb],fill=navy); im.paste(blk,(0,fa-up)); d=ImageDraw.Draw(im)
    d.rectangle([0,int(1690*s),W,H],fill=navy)
    SP=ImageFont.truetype(F+'Poppins-Regular.ttf',int(22*s)); item='keyring' if kind=='k' else 'card'
    t=f'Prepared for {who} only. Please note, your complimentary {item} will arrive unengraved.'
    w=d.textlength(t,font=SP)
    if w>W-60*s: SP=ImageFont.truetype(F+'Poppins-Regular.ttf',int(22*s*(W-60*s)/w)); w=d.textlength(t,font=SP)
    d.text(((W-w)/2,int(1712*s)),t,font=SP,fill=(150,168,214),anchor='ls')
    im.save(dst,quality=85)

if __name__=='__main__':
    src,dst,kind=sys.argv[1],sys.argv[2],sys.argv[3]; who=(sys.argv[4] if len(sys.argv)>4 else '').strip() or 'you'
    tmp=dst+'.full.jpg'
    retext(src,tmp,kind,'FoundKeys keyring' if kind=='k' else 'FoundWallet card',who)
    im=Image.open(tmp); im.resize((800,round(800*im.height/im.width)),Image.LANCZOS).save(dst,quality=82); os.remove(tmp)
    print('ok',dst)
