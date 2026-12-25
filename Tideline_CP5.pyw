# -*- coding: utf-8 -*-
"""回潮 · 深圳湾 / TIDELINE  /  CP5.1     1979 → 2026
Offline local model for 64-bit Windows with Python 3.11+ and Direct3D 11.
No network, third-party packages or external assets are needed.
Run normally, --small for economy mode, --large for 1440p or --preview for stills.

GEOMETRY / DATA LICENCE
Map data © OpenStreetMap contributors, https://www.openstreetmap.org/copyright
© OSM contributors. The derived map database ATLAS is included in this file
as base64-encoded zlib-compressed JSON, made available under ODbL 1.0.
https://opendatacommons.org/licenses/odbl/1-0/
For reuse, import this file via runpy.run_path and serialize its ATLAS variable
to UTF-8 JSON, or just decode DATA_B64 with base64 and zlib. No connection needed.
OSM export bbox W113.92303 S22.50090 E113.96294 N22.52508, retrieved 2026-12-25.
Local metres from WGS84. x=(lat-22.5115)*110744; z=(113.946-lon)*102889.
pieces = way IDs with local vertices. build = [way ID, scenario index, height provenance
(0 guessed / 1 levels / 2 height tag), profile, H, base height, levels, polygon].
roads = [ID, index, type, bridge, width, lanes, points]. greens = [ID,index,points].
plants is simulated habitat infill. All dates assigned to ordinary blocks and all
individual vegetation, lighting, traffic and race details are illustrative.
Non-landmarks use simplified outlines. Water level, road profiles, materials, offshore
relief and tower envelopes are artistic approximations. No orthophoto textures.

HISTORICAL INTERPRETATION
OSM maps 68 tower levels. We use 66 above ground per the Shenzhen gazetteer.
1979/1998/2004 shore control points were approximately read from small published
images in Wei et al., table 5. Positions uncertain by tens to hundreds of metres.
https://www.rddl.com.cn/CN/abstract/article/1001-5221/54035
https://doi.org/10.3389/fmars.2025.1695029
2007 race and contemporary description of the artificial basin
https://gdxk.southcn.com/sz/dsj/content/post_767011.html
https://news.sohu.com/20070424/n249642975.shtml
2007/2013 waterlines use today's profile as a proxy. No historical GIS layer.
2011 sports centre, 2017 topping out, Dec 2018 tower opening
https://pnr.sz.gov.cn/attachment/1/1285/1285348/10537364.pdf
https://www.kpf.com/project/china-resources-tower
Park opening / bridge / track / 2025 cultural plaza
https://www.szns.gov.cn/mlns/stns/lc/csgy/content/post_12595660.html
https://www.szdesigncenter.com/tgspy
https://swj.sz.gov.cn/ztzl/swhjs/bdfc/content/post_11740850.html
https://www.sz.gov.cn/ztfw/gysy/wyk_183958/content/post_12475652.html
ARCHITECTURE AND MILESTONES / 12 STOP WALK
Cultural Plaza, Bay stones and design museum
https://www.i-mad.com/zh/projects/shenzhen-bay-culture-park
https://sznews.com/news/content/2025-10/21/content_31720786.htm
https://www.sz.gov.cn/cn/xxgk/zfxxgj/bmdt/content/post_12510081.html
https://www.sz.gov.cn/cn/xxgk/zfxxgj/bmdt/content/post_13122618.html
https://hk.on.cc/hk/bkn/cnt/entertainment/20260127/bkn-20260127190001368-0127_00862_001_cn.html
China Steel Structure Museum, Poly Theatre, Universiade opening
https://www.cscec.com.cn/ztzl_new/dsjy/xxzl/yszgxds/jyjd/202108/3378308.html
https://m.bendibao.com/show822425.html
https://www.sznews.com/news/content/2018-11/03/content_21189527.htm
https://wtl.sz.gov.cn/ggfw/whl/bwgylb/content/post_11719299.html
https://travel.shenchuang.com/20210119/1574417.shtml
https://news.sina.com.cn/c/2007-12-18/045513097213s.shtml
https://www.sz.gov.cn/szstory/202301/content/post_10391839.html
Park, wind sail, bridges, venues and events
https://www.sz.gov.cn/szzt2010/gysz/csgy/content/post_10826592.html
https://www.sohu.com/a/202156935_355785
https://www.sohu.com/a/204862158_99894376
https://www.sz.gov.cn/cn/xxgk/zfxxgj/gqdt/content/post_11882236.html
https://www.sz.gov.cn/cn/xxgk/zfxxgj/gqdt/content/mpost_11404526.html
https://www.szns.gov.cn/ztzl/slh/jryw/content/post_12421518.html
https://www.szns.gov.cn/mlns/whns/whcg/content/post_12605761.html
https://sstr.cscec.com/xwzx/gskx/202611/3967442.html
https://cn.getoglobal.com/service/shenzhen-bay-cultural-plaza-project-large-scale-free-form-thin-shell-fair-faced-concrete-geto.html
https://www.sohu.com/a/828209147_121123888
https://news.sina.cn/2017-11-16/detail-ifynwhww5394882.d.html?vt=4
The published height of the north stone is from a site report. Individual
halls, gardens, skylights, glass, paths, railings and entrances are approximate
interpretations, not measured surveys. Interiors are not reconstructed.
The two OSM outlines at the steel museum share one interpreted entry dome.
Dates in the guide are milestones; historical building visibility is approximate.
The geometry around the race course shows an illustrative setting for 2007.
CP5 / V loops through the bridge, promenade and gallery walk.
Hold W/S on the third stop to follow the slope. The route, visitors,
lighting, garden surfaces, basin and approach slopes are interpretive.
Reference images for the public realm and stone cladding
https://www.szns.gov.cn/xxgk/qzfxxgkml/jryw/content/post_12421014.html
https://www.architecturalrecord.com/articles/18290-at-mad-architects-shenzhen-bay-culture-square-enigmatic-forms-dot-a-waterfront-landscape
H lakeside story, right-drag orbit, Ctrl + wheel zoom, R reset, B height sources.
Guide keys G gallery, L labels, 6 both halls, 7/8/9 north/south/steel, Esc back.

Years label interpretive snapshots, not measurements of every footprint in each year.
"""
import ctypes as C
from ctypes import byref as ref, c_void_p as P, c_uint as U, c_int as I, c_float as F
import os, sys, time, math, struct, random, uuid, json
from math import sin, cos, pi, sqrt, exp, atan2
from functools import partial

if os.name != 'nt' or C.sizeof(P) != 8:
    raise RuntimeError('This preview requires 64-bit Python on Windows.')
def dll(name):
    return C.WinDLL(os.path.join(os.environ['SystemRoot'],'System32',name))
def check(r):
    if r < 0:
        raise OSError(f'Direct3D call failed (0x{r & 0xffffffff:08X}).')
    return r
def call(obj,n,restype,*types):
    if not obj or not obj.value: raise RuntimeError('Null interface')
    addr=C.cast(obj,C.POINTER(C.POINTER(P)))[0][n]
    return partial(C.WINFUNCTYPE(restype,P,*types)(addr),obj)
def release(obj): call(obj,2,U)()
def guid(id): return C.create_string_buffer(uuid.UUID(id).bytes_le)
def uints(*v): return (U*len(v))(*v)
def floats(*v): return (F*len(v))(*v)
def make_shader(src,entry,profile):
    blob,err=P(),P()
    comp=dll('d3dcompiler_47.dll').D3DCompile
    comp.argtypes=[C.c_char_p,C.c_size_t,P,P,P,C.c_char_p,C.c_char_p,U,U,P,P]
    code=src.encode('ascii')
    hr=comp(code,len(code),None,None,None,entry,profile,0,0,ref(blob),ref(err))
    if err:
        msg=C.string_at(call(err,3,P)()).decode('utf8','replace')
        release(err)
        if hr<0: raise RuntimeError(msg)
    check(hr)
    data=C.string_at(call(blob,3,P)(),call(blob,4,C.c_size_t)())
    release(blob)
    return data

# A small offline character atlas is rasterized once. Pins are composited
# after scene scaling, so moving through the city cannot soften the lettering.
PIN_SHADER="""
Texture2D<float> fontSheet:register(t0);
SamplerState linearClamp:register(s0);
struct VPin {float4 pos:SV_Position; float4 col:COLOR; float4 uv:TEXCOORD0; float shape:TEXCOORD1;};
VPin pinVS(float3 p:POSITION,float4 rgba:COLOR,float4 info:TEXCOORD0){
    VPin o;o.pos=float4(p.xy,0.,1.);o.col=rgba;o.uv=info;o.shape=p.z;return o;
}
float4 pinPS(VPin a):SV_Target{
    float4 c=a.col;
    if(a.shape<-.5){
        float2 x=ddx(a.uv.xy)*.232;
        float2 y=ddy(a.uv.xy)*.232;
        c.a*=saturate(.317*(fontSheet.SampleLevel(linearClamp,a.uv.xy+x+y,0)
                           +fontSheet.SampleLevel(linearClamp,a.uv.xy+x-y,0)
                           +fontSheet.SampleLevel(linearClamp,a.uv.xy-x+y,0)
                           +fontSheet.SampleLevel(linearClamp,a.uv.xy-x-y,0)));
    }else{
        float2 v=abs(a.uv.xy)-a.uv.zw+a.shape;
        float d=min(max(v.x,v.y),0.)+length(max(v,0.))-a.shape;
        c.a*=saturate(.5-d/max(.62,fwidth(d)));
    }
    return c;
}
"""
def make_typesheet():
    lib=dll('gdi32.dll')
    def fn(name,ret,*args):
        f=getattr(lib,name);f.restype=ret;f.argtypes=args;return f
    select=fn('SelectObject',P,P,P)
    destroy=fn('DeleteObject',I,P)
    dc=fn('CreateCompatibleDC',P,P)(None)
    w,h=768,84*len(FEATURES)
    buf=P()
    bi=struct.pack('<IiiHHIIiiII',40,w,-h,1,32,0,0,0,0,0,0)
    bmp=fn('CreateDIBSection',P,P,P,U,P,P,U)(dc,bi,0,ref(buf),None,0)
    font=fn('CreateFontW',P,*([I]*5+[U]*8+[C.c_wchar_p]))(-49,0,0,0,600,0,0,0,1,0,0,4,0,'Microsoft YaHei UI')
    if not (dc and bmp and buf.value and font):raise RuntimeError('GDI font initialization')
    saved=select(dc,bmp);oldfont=select(dc,font)
    try:
        C.memset(buf,0,w*h*4)
        fn('SetTextColor',U,P,U)(dc,0xffffff)
        fn('SetBkColor',U,P,U)(dc,0)
        extent=fn('GetTextExtentPoint32W',I,P,C.c_wchar_p,I,P)
        put=fn('TextOutW',I,P,I,I,C.c_wchar_p,I)
        metrics=[]
        for i,p in enumerate(FEATURES):
            s=p.tag;v=(I*2)()
            if not extent(dc,s,len(s),v) or not put(dc,3,84*i+4,s,len(s)):raise RuntimeError('GDI text')
            metrics.append(((v[0]+6)/3.,(v[1]+7)/3.,0.,(84*i+1)/h,(v[0]+6)/w,(84*i+8+v[1])/h))
        fn('GdiFlush',I)()
        return w,h,metrics,C.create_string_buffer(C.string_at(buf,w*h*4)[::4])
    finally:
        select(dc,oldfont);select(dc,saved);destroy(font);destroy(bmp)
        fn('DeleteDC',I,P)(dc)

PIN_V=struct.Struct('<fffBBBBffff').pack
def pin_init(self,c,vshader,vb):
    make=self.make
    self.names=True;self.hits=[];self.hot=None;self.lastPins=None;self.pinCount=0
    self.vset=call(c,11,None,P,P,U)
    self.vbset=call(c,18,None,U,U,P,P,P)
    self.blendset=call(c,35,None,P,P,U)
    self.vmain=vshader;self.vbuffer=vb
    vs=make_shader(PIN_SHADER,b'pinVS',b'vs_5_0')
    ps=make_shader(PIN_SHADER,b'pinPS',b'ps_5_0')
    self.vpin=make(12,vs,len(vs),None);self.ppin=make(15,ps,len(ps),None)
    self.pinVB=make(3,uints(32768,0,1,0,0,0),None)
    self.pinBlend=make(20,uints(0,0,*([1,5,6,1,2,6,1,15]*8)))
    w,h,self.metrics,pixels=make_typesheet()
    tex=make(5,uints(w,h,1,1,61,1,0,1,8,0,0),(C.c_uint64*2)(C.addressof(pixels),w))
    self.pinFont=make(7,tex,None)
def pin_pick(self,x,y):
    for i,l,t,r,b,ax,ay in self.hits:
        if (l-3<x<r+3 and t-3<y<b+3) or (x-ax)**2+(y-ay)**2<12**2:return i
    return None
def pin_layout(self,cam,era):
    slots=[];eye=cam[1];candidates=[]
    for i,p in enumerate(FEATURES):
        if not p.first-.038<=era<p.last+.19:continue
        proj=projected(cam,p.point)
        if not proj:continue
        x,y,z=proj
        if x<10 or x>1270 or y<10 or y>708:continue
        if i==12 and not (cam[0]<442 and cam[2]<573 and eye<70 and z<186):continue
        if i==13 and not (cam[0]>341 and cam[2]<605 and eye<80 and z<172):continue
        if eye<128 and z>(881 if i==4 else 700):continue
        if eye<55 and z>314 and i in [2,3,7,8,9]:continue
        if eye<144 and i==11:continue
        if i in (2,3) and z>845:continue
        if eye>280 and i not in (0,4,5,7,9,11,10) and (x<36 or x>1244):continue
        if i in (0,1) and eye<83 and 300<cam[0]<580 and z>175:continue
        if eye<64 and z>502 and i==5:continue
        if 165<cam[0]<211 and 431<cam[2]<463 and eye<7.8 and i in (0,1):continue
        if 215<cam[0]<585 and 315<cam[2]<690 and eye<146 and i not in (0,1,12,13):continue
        if eye<100 and cam[2]>1000 and i not in (2,3):continue
        # Prioritize the skyline and the two separate cultural buildings.
        rank=(0 if i in [0,1,4,10] else (1 if i in [5,6,7,11] else 2))
        if z<245 or i==0:rank=-1
        if i>11:rank=3
        candidates.append((rank,z,i,x,y))
    for _,z,i,ax,ay in sorted(candidates):
        tw=self.metrics[i][0]+40;th=35
        # A short fine leader keeps the tag off the object itself. Try longer
        # and offset placements if two roofs project to the same area.
        size=44 if z<440 else 31
        if i in (5,11):size=26
        for rx,ry in [(0,-size),(0,-size-46),(-64,-size-14),(64,-size-14),(-tw*.63,12 if ay<72 else -size),(tw*.63,12 if ay<72 else -size),(0,28),(-64,37),(64,37)]:
            l=min(1265-tw,max(15,ax+rx-tw/2))
            t=ay+ry-(th if ry<0 else 0)
            r=l+tw;b=t+th
            if t<12 or b>707:continue
            if any(not (r+10<X or l>R+10 or b+9<Y or t>B+9) or
                 (l-5<X0<r+5 and t-5<Y0<b+5) or (X-6<ax<R+6 and Y-6<ay<B+6)
                 for j,X,Y,R,B,X0,Y0 in slots):continue
            slots.append((i,l,t,r,b,ax,ay));break
        if len(slots)>=7:break
    return slots
def pins(self,cam,era):
    sig=(tuple(cam),round(era,3),self.hot,self.audit,self.names)
    if self.lastPins!=sig:
        self.lastPins=sig;self.pinCount=0
        self.hits=pin_layout(self,cam,era) if self.names and not self.audit else []
        buf=bytearray()
        def quad(cx,cy,w,h,rounding,color,tex=None,cs=1.,sn=0.):
            r=w*.5;s=h*.5
            if tex:
                x0,y0,x1,y1=tex
            else:
                x1=r+1.;y1=s+1.;x0=-x1;y0=-y1
            a=r if tex else r+1.;b=s if tex else s+1.
            def pt(x,y,u,v):
                return PIN_V((cx+x*cs-y*sn)/640-1,1-(cy+x*sn+y*cs)/360,rounding,*color,u,v,r,s)
            p,q,o,t=pt(-a,-b,x0,y0),pt(a,-b,x1,y0),pt(a,b,x1,y1),pt(-a,b,x0,y1)
            buf.extend(p+q+o+p+o+t)
        def stem(ax,ay,bx,by,w,c):
            d=max(.1,math.hypot(bx-ax,by-ay))
            quad((ax+bx)/2,(ay+by)/2,d,w,w*.5,c,None,(bx-ax)/d,(by-ay)/d)
        ink=(10,34,45,245);paper=(250,253,246,255);gold=(255,207,132,255)
        for i,l,t,r,b,x,y in self.hits:
            ax=max(l+16,min(r-16,x));ay=t+2 if y<t else b-2
            stem(x,y,ax,ay,3.3,(6,25,37,163))
            stem(x,y,ax,ay,1.45,paper)
            quad(x,y,14,14,7,(4,19,36,144))
            quad(x,y,10.3,10.3,5.15,paper)
            quad(x,y,6,6,3,ink)
        for i,l,t,r,b,x,y in self.hits:
            hot=i==self.hot
            cx=(l+r)*.5;cy=(t+b)*.5
            quad(cx,cy+2,r-l+3,b-t+3,11,(7,24,34,76))
            quad(cx,cy,r-l+1.6,b-t+1.6,9.9,(245,255,248,198))
            quad(cx,cy,r-l,b-t,9,gold if hot else ink)
            col=ink if hot else (gold if i in (0,1,2,3,12,13) else (155,233,212,255))
            quad(l+15,cy,10,10,5,col)
            quad(l+15,cy,4.4,4.4,2.2,gold if hot else ink)
            w,h,*uv=self.metrics[i]
            quad(l+25+w/2,cy,w,h,-1,ink if hot else paper,uv)
        if buf:
            assert len(buf)<=32768
            self.setcb(self.pinVB,0,None,C.create_string_buffer(bytes(buf),32768),0,0)
            self.pinCount=len(buf)//32
    if not self.pinCount:return
    self.srv(0,1,ref(self.pinFont));self.vset(self.vpin,None,0);self.pset(self.ppin,None,0)
    self.vbset(0,1,ref(self.pinVB),ref(U(32)),ref(U(0)))
    self.blendset(self.pinBlend,None,0xffffffff)
    self.draw(self.pinCount,0)
    self.blendset(None,None,0xffffffff)
    self.vbset(0,1,ref(self.vbuffer),ref(U(32)),ref(U(0)))
    self.vset(self.vmain,None,0);self.pset(self.ps,None,0)


class DX:
    """One immutable vertex buffer, one constant buffer, hardware renderer only."""
    def __init__(self,w,h,vertices,hwnd=None):
        self.width,self.height=w,h
        self.resources=[]
        self.device,self.ctx,self.chain,level=P(),P(),P(),U()
        create=dll('d3d11.dll').D3D11CreateDeviceAndSwapChain
        create.argtypes=[P,U,P,U,P,U,U,P,P,P,P,P]
        sc=chain=None
        if hwnd:
            sc=C.create_string_buffer(struct.pack('<11I4xQ3I4x',w,h,0,1,28,0,0,1,0,32,2,hwnd,1,0,0))
            chain=ref(self.chain)
        check(create(None,1,None,0,uints(0xb000),1,7,sc,chain,ref(self.device),ref(level),ref(self.ctx)))
        self.level=hex(level.value)
        d,c=self.device,self.ctx
        dxgi,adapter=P(),P()
        check(call(d,0,I,P,P)(guid('54ec77fa-1377-44e6-8c32-88fd5f44c84c'),ref(dxgi)))
        check(call(dxgi,7,I,P)(ref(adapter)))
        desc=C.create_string_buffer(512)
        check(call(adapter,8,I,P)(desc))
        self.adapter=desc.raw[:256].decode('utf-16-le').split('\0')[0]
        release(adapter); release(dxgi)
        def make(n,*args):
            res=P()
            check(call(d,n,I,*([P]*len(args)),P)(*args,ref(res)))
            self.resources.append(res)
            return res
        self.make=make
        tex=uints(w,h,1,1,28,1,0,0,32,0,0)
        if self.chain:
            self.rt=P()
            check(call(self.chain,9,I,U,P,P)(0,guid('6f15aaf2-d208-4e89-9ab4-489535d34f9c'),ref(self.rt)))
            self.resources.append(self.rt)
            self._present=call(self.chain,8,I,U,U)
        else:
            self.rt=make(5,tex,None)
        self.target=make(9,self.rt,None)
        depth=make(5,uints(w,h,1,1,40,1,0,0,64,0,0),None)
        self.depth=make(10,depth,None)
        call(c,33,None,U,P,P)(1,ref(self.target),self.depth)
        call(c,44,None,U,P)(1,floats(0,0,w,h,0,1))
        state=make(22,uints(3,1,0,0,0,0,1,0,0,0))
        call(c,43,None,P)(state)
        vs=make_shader(HLSL,b'vert',b'vs_5_0')
        ps=make_shader(HLSL,b'frag',b'ps_5_0')
        vshader=make(12,vs,len(vs),None)
        pshader=make(15,ps,len(ps),None)
        def pixel_pass(name):
            bytecode=make_shader(HLSL,name,b'ps_5_0')
            return make(15,bytecode,len(bytecode),None)
        self.skyPS=pixel_pass(b'ocean')
        self.landPS=pixel_pass(b'ground')
        self.reflectedPS=pixel_pass(b'silhouette')
        call(c,11,None,P,P,U)(vshader,None,0)
        call(c,9,None,P,P,U)(pshader,None,0)
        class Element(C.Structure):
            _fields_=[('name',C.c_char_p), ('info',U*6)]
        ia=(Element*3)(Element(b'POSITION',uints(0,6,0,0,0,0)),
                       Element(b'COLOR',uints(0,28,0,12,0,0)),
                       Element(b'TEXCOORD',uints(0,2,0,16,0,0)))
        layout=make(11,ia,3,vs,len(vs))
        call(c,17,None,P)(layout)
        call(c,24,None,U)(4)
        self.batches=vertices.batches
        self.n=len(vertices)//32
        vbdata=(C.c_ubyte*len(vertices)).from_buffer(vertices)
        vb=make(3,uints(len(vertices),1,1,0,0,0),uints_ptr(C.addressof(vbdata)))
        call(c,18,None,U,U,P,P,P)(0,1,ref(vb),ref(U(32)),ref(U(0)))
        self.cb=make(3,uints(80,0,4,0,0,0),None)
        for ix in (7,16): call(c,ix,None,U,U,P)(0,1,ref(self.cb))
        self.event=make(24,uints(0,0))
        self.setcb=call(c,48,None,P,U,P,P,U,U)
        self.clearz=call(c,53,None,P,U,F,C.c_ubyte)
        self.draw=call(c,13,None,U,U)
        self.end=call(c,28,None,P)
        self.get=call(c,29,I,P,P,U,U)
        self.flush=call(c,111,None)
        self.readtex=None
        self.done=I()

        # The same camera sees mirrored geometry in a one-third-size planar reflection.
        rw,rh=w//3,h//3
        rt=make(5,uints(rw,rh,1,1,28,1,0,0,40,0,0),None)
        self.mirror=make(9,rt,None)
        self.refl=make(7,rt,None)
        dep=make(5,uints(rw,rh,1,1,40,1,0,0,64,0,0),None)
        self.mdep=make(10,dep,None)
        self.sampler=make(23,uints(0x15,3,3,3,0,1,1,0,0,0,0,0,0))
        call(c,10,None,U,U,P)(0,1,ref(self.sampler))
        self.bind=call(c,33,None,U,P,P)
        self.view=call(c,44,None,U,P)
        self.srv=call(c,8,None,U,U,P)
        self.clear=call(c,50,None,P,P)
        self.vp=floats(0,0,w,h,0,1)
        self.vsmall=floats(0,0,rw,rh,0,1)
        self.empty=P()
        self.black=floats(0,0,0,0)
        # Reversed depth keeps the narrow paths stable from the aerial camera.
        zstate=make(21,uints(1,1,7,0,65535,1,1,1,8,1,1,1,8))
        call(c,36,None,P,U)(zstate,0)
        # One stable light frustum, refreshed only while the city is changing.
        post=make_shader(HLSL,b'finish',b'ps_5_0')
        leaves=make_shader(HLSL,b'foliage',b'ps_5_0')
        self.foliage=make(15,leaves,len(leaves),None)
        self.finish=make(15,post,len(post),None)
        main_tex=make(5,uints(w,h,1,1,28,1,0,0,40,0,0),None)
        self.maintex=make(9,main_tex,None)
        self.color=make(7,main_tex,None)
        self.ps=pshader
        self.lastView=None;self.quick=False
        self.actual=(w,h)
        self.pset=call(c,9,None,P,P,U)
        self.shadowEra=None
        size=2048
        self.svp=floats(0,0,size,size,0,1)
        depthTex=make(5,uints(size,size,1,1,39,1,0,0,72,0,0),None)
        self.shadowDS=make(10,depthTex,uints(40,3,0,0,0,0))
        self.shadowSR=make(7,depthTex,uints(41,4,0,1,0,0))
        self.comparison=make(23,uints(0x94,3,3,3,0,1,7,0,0,0,0,0,0))
        call(c,10,None,U,U,P)(1,1,ref(self.comparison))
        self.reflect=True;self.audit=False
        self.mirrorKey=None;self.mirrorTime=-1.
        self.drawCache={}
        pin_init(self,c,vshader,vb)
    def batch(self,era,mode):
        # Cull first, then merge only adjacent visible vertex ranges sharing
        # the same shader. Reuse the resulting commands for a stationary lens.
        planes=self.planes if mode!=1 else None
        key=(self.origin,planes,era,self.quick) if planes else (era,)
        cached=self.drawCache.get(mode)
        if cached and cached[0]==key:
            commands=cached[1]
        else:
            commands=[]
            X,Y,Z=self.origin
            for layer,first,last,count,index,bounds in self.batches:
                if era<=first or era>=last:continue
                if mode==1 and layer in (1,2,4):continue
                if mode==2 and (layer in (2,4) or self.quick and layer==3):continue
                if mode==0 and self.quick and layer==4:continue
                if planes and bounds:
                    x,y,z,w,h,d=bounds
                    x-=X;y=(-y if mode==2 else y)-Y;z-=Z
                    for a,b,c,u,v,j in planes:
                        if a*x+b*y+c*z+u*w+v*h+j*d < -.02:break
                    else:a=None
                    if a is not None:continue
                shader=0 if mode==1 or layer<2 else min(3,layer)
                if commands and commands[-1][0]==shader and commands[-1][2]==index:
                    commands[-1][2]+=count
                else:commands.append([shader,index,index+count])
            self.drawCache[mode]=(key,commands)
        if mode==2:self.pset(self.reflectedPS,None,0)
        active=0
        for shader,start,stop in commands:
            if shader!=active:
                self.pset(self.foliage if shader==3 else self.landPS,None,0)
                active=shader
            self.draw(stop-start,start)
        if mode==2:self.pset(self.ps,None,0)
    def render(self,cam,era,t,night=0,part=None):
        x,y,z,yaw,pitch,k=cam
        self.origin=x,y,z
        sy,cy,sp,cp=sin(yaw),cos(yaw),sin(pitch),cos(pitch)
        def halfspace(i,j):
            a=sy*(cp-sp*j)+cy*i;b=sp+cp*j;c=cy*(cp-sp*j)-sy*i
            return a,b,c,abs(a),abs(b),abs(c)
        v=k*self.width/self.height
        self.planes=(halfspace(k,0),halfspace(-k,0),halfspace(0,v),halfspace(0,-v))
        movement=(*cam,era)
        self.quick=movement!=self.lastView and self.lastView is not None and not part
        self.lastView=movement
        if part:rw,rh=part
        elif self.quick:
            rw=min(self.width,1216 if y>370 else 1376);rh=rw*9//16
        else:rw,rh=self.width,self.height
        self.actual=(rw,rh)
        view=floats(0,0,rw,rh,0,1)
        # Only these exact views at the final epoch have passed a byte-wise
        # comparison with and without the water pass. Restore it as soon as
        # the user moves, zooms out, or turns the clock back.
        sheltered=(era==7 and tuple(cam[:5]) in DRY and k>=DRY[tuple(cam[:5])])
        inland=(era==7. and 298.<x<492. and 472.<z<654. and y<78. and
                -.80<yaw<.80 and k>=1.10 and pitch>-.39)
        reflection=self.reflect and pitch>-.435 and not (sheltered or inland)
        val=floats(x,y,z,t,sin(yaw),cos(yaw),sin(pitch),cos(pitch),
            rw,rh,k,era,night,0,float(reflection),0, float(self.audit),0,0,0)
        if self.shadowEra!=round(era*13) or (not self.quick and self.shadowEra!=era*13):
            self.srv(1,1,ref(self.empty))
            self.bind(0,None,self.shadowDS)
            self.view(1,self.svp)
            self.clearz(self.shadowDS,1,0.,0)
            val[15]=1.
            self.setcb(self.cb,0,None,val,0,0)
            self.pset(None,None,0)
            self.batch(era,1)
            self.pset(self.ps,None,0)
            self.bind(0,None,None)
            self.srv(1,1,ref(self.shadowSR))
            val[15]=0.
            self.shadowEra=round(era*13) if self.quick else era*13
        # Update ripples every frame. Reuse the planar image only for a fixed
        # pose and light; on motion, zoom or time travel it is always current.
        mirrorKey=(movement,night,self.quick,self.audit)
        if reflection and (mirrorKey!=self.mirrorKey or abs(t-self.mirrorTime)>.072):
            self.mirrorKey=mirrorKey;self.mirrorTime=t
            self.srv(0,1,ref(self.empty))
            self.bind(1,ref(self.mirror),self.mdep)
            self.view(1,self.vsmall)
            self.clear(self.mirror,self.black)
            self.clearz(self.mdep,1,0.,0)
            val[13]=1.
            self.setcb(self.cb,0,None,val,0,0)
            self.batch(era,2)
            val[13]=0.
        self.srv(0,1,ref(self.empty))
        self.bind(1,ref(self.target if part else self.maintex),self.depth)
        self.view(1,view)
        self.srv(0,1,ref(self.refl))
        self.setcb(self.cb,0,None,val,0,0)
        self.clearz(self.depth,1,0.,0)
        self.batch(era,0)
        self.pset(self.skyPS,None,0)
        self.draw(3,0)
        self.pset(self.ps,None,0)
        if not part:
            self.bind(1,ref(self.target),None)
            self.srv(0,1,ref(self.color))
            self.view(1,self.vp)
            val[17]=self.width;val[18]=self.height
            self.setcb(self.cb,0,None,val,0,0)
            self.pset(self.finish,None,0)
            self.draw(3,0)
            self.pset(self.ps,None,0)
            pins(self,cam,era)
    def wait(self):
        self.end(self.event)
        self.flush()
        deadline=time.perf_counter()+5
        while check(self.get(self.event,ref(self.done),4,1))!=0:
            if time.perf_counter()>deadline: raise TimeoutError('GPU sync timeout')
            time.sleep(0)
    def present(self):
        return check(self._present(1,0))
    def capture(self,filename,part=None):
        # Readback is used only for a single diagnostic frame outside the timing loop.
        w,h=self.width,self.height
        if not self.readtex: self.readtex=self.make(5,uints(w,h,1,1,28,1,0,3,0,131072,0),None)
        call(self.ctx,47,None,P,P)(self.readtex,self.rt)
        if part:w,h=part
        mapped=(C.c_uint64*2)()
        check(call(self.ctx,14,I,P,U,U,U,P)(self.readtex,0,1,0,ref(mapped)))
        try:
            stride=mapped[1]&0xffffffff
            data=b''.join(C.string_at(mapped[0]+y*stride,w*4) for y in range(h))
        finally: call(self.ctx,15,None,P,U)(self.readtex,0)
        if filename is None:
            pixels=bytearray(w*h*3)
            pixels[0::3]=data[0::4];pixels[1::3]=data[1::4];pixels[2::3]=data[2::4]
            return f'P6\n{w} {h}\n255\n'.encode()+pixels
        import zlib
        def chunk(k,b):
            return struct.pack('>I',len(b))+k+b+struct.pack('>I',zlib.crc32(k+b))
        raw=b''.join(b'\0'+data[y*w*4:(y+1)*w*4] for y in range(h))
        with open(filename,'wb') as f:
            f.write(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))
                    +chunk(b'IDAT',zlib.compress(raw,2))+chunk(b'IEND',b''))
    def close(self):
        call(self.ctx,110,None)()
        for r in self.resources[::-1]: release(r)
        if self.chain: release(self.chain)
        release(self.ctx); release(self.device)
def uints_ptr(ptr):
    return (C.c_uint64*2)(ptr,0)




HLSL = r"""
cbuffer camera : register(b0) {
    float3 eye; float seconds;
    float sy,cy,sp,cp;
    float2 sz; float k,era;
    float dusk,mirror,hasRef,spare;
    float4 extra;
};
Texture2D refl : register(t0);
SamplerState smp : register(s0);
Texture2D<float> sunDepth:register(t1);
SamplerComparisonState pcf:register(s1);
float3 sunPos(float3 p){
   return float3((p.x+.69*p.y)/1860., (p.z-1.37*p.y-85.)/1860.,(p.y+2.)*.002);
}
float shadeOf(float3 world){
   float3 p=sunPos(world);
   float2 uv=p.xy*float2(.5,-.5)+.5;
   float border=1-smoothstep(.82,1.,max(abs(p.x),abs(p.y)));
   return border*(1-sunDepth.SampleCmpLevelZero(pcf,uv,p.z+.0034));
}
struct Vary {
    float4 p:SV_Position;
    float3 c:COLOR;
    float3 w:TEXCOORD0;
    nointerpolation uint kind:TEXCOORD1;
    float2 uv:TEXCOORD2;
    float clipY:SV_ClipDistance0;
};
Vary vert(float3 p:POSITION,float4 rgba:COLOR,float4 info:TEXCOORD0){
    Vary o;
    uint m=(uint)(rgba.a*255+.5);
    o.c=rgba.rgb;o.kind=m;o.uv=info.zw;m=m&31;
    float f=smoothstep(info.x-.82,info.x-.035,era)*(1-smoothstep(info.y-.86,info.y-.06,era));
    if(f<.00001 || (mirror>.5 && (m==24 || m==25 || m==26 || m==30 || m==2))){o.p=float4(2,2,0,1);o.w=p;o.clipY=-1.;return o;}
    if(m==21){
        float2 q=info.zw;
        o.uv=sign(q);
        float growth=lerp(.71,1.,smoothstep(4.87,6.98,era));
        p.y=2. + growth*(p.y-2.);
        q*=growth;
        float wind=.095*sin(1.63*seconds+p.x*.15+p.z*.08);
        p.xz+=float2(wind,.45*wind)*saturate((p.y-2)*.14)*max(0.,.77+.20*q.y);
        if(spare>.5){
            p.x+=.52*q.x+.43*q.y;
            p.z+=.48*q.y-.39*q.x;
        }else{
            p.xz+=float2(cy,-sy)*q.x-float2(sy,cy)*sp*q.y;
            p.y+=cp*q.y;
        }
    }
    if (m==17) {
       float t=seconds+info.z;
       p.y+=.23*sin(t*1.14);
       p.x+=.62*sin(t*.44);
       if (m==17) p.x+=147*sin(t*.025);
    }
    if (m==11) {
       float t=seconds*.124+info.z;
       p.x+=128*sin(t);
       p.y+=4.3*cos(t*1.6)+abs(info.w)*sin(5*seconds+info.z*31)*.95;
       p.z+=59*cos(t);
    }
    if(m==16){
        float advance=336*(frac(seconds*info.w+info.z)-.5);
        p.xz+=float2(advance,-.248*advance);
    }
    if(m==18){
        // A single rigid path transform for each visitor, plus limb-weighted
        // counter-swing. Gait is a function of metres, independent of FPS.
        float id=abs(info.z);
        float direction=sign(info.z);
        float speed=id>660.?4.2:(id>330.?2.56:1.21);
        float start=id>660.?id-660.:(id>330.?id-330.:id);
        float d=230.5347*frac((start+direction*seconds*speed)/230.5347);
        float phase=seconds*(speed>3?5.79:(speed>2?9.28:5.72))+start*4.197;
        float stride=sin(phase);
        float hop=cos(phase);
        float weight=info.w;
        p.xz+=float2(.98033,-.19737)*(d+weight*stride);
        p.y+=3.1*smoothstep(0.,32.,min(d,230.5347-d));
        if(p.y>2.403){
            p.y+=abs(weight)*max(0.,sign(weight)*hop)*(speed>3?1.04:.524);
            p.y+=.022*stride*stride;
        }
    }
    if(m==24){
        float t=clamp(.17-p.z*.000115,-.11,.23);
        float a=smoothstep(info.x-.91+t,info.x-.48+t,era);
        float b=1.-smoothstep(info.y-.37,info.y-.07,era);
        p.y=lerp(-.24,p.y,a*b);
    }
    else if(m==2||m==3||m==14||m==25||m==26||m==27||m==30)p.y=lerp(-.42,p.y,saturate(1.23*f));
    else p.y=lerp(-4.,p.y,f);
    o.w=p;
    o.clipY=p.y+.008;
    p.y*=1-2*mirror;
    float3 a=p-eye;
    float3 v=float3(a.x*cy-a.z*sy,a.y,a.x*sy+a.z*cy);
    float z=sp*v.y+cp*v.z;
    o.p=float4(v.x*k,(cp*v.y-sp*v.z)*k*sz.x/sz.y,.23,z);
    if(m==1){o.p=float4(p.xy,0.,1);o.clipY=1;}
    if (spare>0){o.p=float4(sunPos(p),1.);if(m==11 || m==16 || m==17 || m==18)o.clipY=-1.;}
    return o;
}
float hash(float2 p){
    float3 q=frac(p.xyx*float3(.1031,.1030,.0973));
    q+=dot(q,q.yzx+33.33);
    return frac((q.x+q.y)*q.z);
}
float ns(float2 p){
    float2 i=floor(p),u=frac(p);u=u*u*(3-2*u);
    return lerp(lerp(hash(i),hash(i+float2(1,0)),u.x),lerp(hash(i+float2(0,1)),hash(i+1),u.x),u.y);
}
float3 horizon(){return lerp(float3(.934,.913,.847),float3(.941,.444,.35),dusk);}
float3 sunVec(){return normalize(float3(.278,lerp(.253,.032,dusk),1.));}
float3 air(float3 ray) {
    float h=max(0,ray.y), dotS=dot(ray,sunVec());
    float3 hi=lerp(float3(.09,.325,.55),float3(.023,.063,.172),dusk);
    float3 mid=lerp(float3(.398,.652,.793),float3(.182,.244,.464),dusk);
    float3 sky=lerp(lerp(horizon(),mid,smoothstep(-.05,.366,h)),hi,smoothstep(.224,.92,h));
    float2 q=ray.xz/(h+.043);
    q.x+=seconds*.0019;
    q=mul(q,float2x2(.72,-.45,.38,1.13));
    float a=ns(q*1.36)*.50+ns(q*3.21+.44)*.28+ns(q*8.8+.025*seconds)*.14+ns(q*24.1)*.08;
    float cl=smoothstep(.483,.79,a)*smoothstep(.023,.178,h);
    sky=lerp(sky,lerp(float3(.995,.974,.918),float3(.969,.57,.503),dusk),cl*(.88-.47*dusk));
    float d=sqrt(max(0,2-2*dotS));
    sky=lerp(sky,float3(1,.826,.636),.43*exp2(-3.1*d));
    float3 amber=float3(1,.784,.462);
    sky+=amber*(.155*exp2(-5*d)+.18*exp2(-17*d)+.56*exp2(-50*d));
    sky=lerp(sky,float3(1,1,.977),1-smoothstep(.011,.013,d));
    if(dusk>.4){
        float2 stars=ray.xz/(ray.y+.18)*320;
        sky+=smoothstep(.9985,1,hash(floor(stars)))*.9*smoothstep(.13,.38,h)*dusk;
    }
    float2 zone=ray.xz*4.53;
    float ridges=ns(zone*4.7)*.019+ns(zone*15.9)*.007+ns(zone*46.)*.0025;
    float skyline=.012+.095*ns(zone+6.11)+ridges;
    float nearhill=.002+.048*ns(zone*1.52+27.1)+.008*ns(9*zone)+.003*ns(zone*28);
    if(h<skyline) sky=lerp(lerp(float3(.476,.642,.722),float3(.155,.194,.347),dusk),horizon(),.32+.09*exp2(-3*d)+ridges*4);
    if(h<nearhill) sky=lerp(float3(.463,.606,.627),float3(.109,.15,.254),dusk)+.13*exp2(-3*d)+ridges*1.4+.048*ns(zone*31.+h*129.)+.065*exp2(-33*h);
    return sky;
}
float3 background(float2 pos) {
    float2 pix=pos/sz;
    float2 ss=(pos*2-sz)*float2(1,-1)/(sz.x*k);
    float3 v=float3(ss.x,cp*ss.y+sp,cp-ss.y*sp);
    float3 ray=normalize(float3(v.x*cy+v.z*sy,v.y,v.z*cy-v.x*sy));
    if(ray.y>=0)return air(ray);
    float d=-eye.y/min(ray.y,-.00019);
    float2 w=eye.xz+ray.xz*d;
    float scale=rcp(.85+.011*sqrt(d));
    float t=seconds;
    float2 uv=float2(w.x-.23*w.y,w.y+.26*w.x)*float2(.21,1.02)*scale;
    float a=ns(uv+float2(.47*t,.34*t));
    float b=ns(uv*2.67+float2(-t*.38,t*.82));
    float wave=lerp(.7*a+.3*b,.479,.6*smoothstep(.13,.76,-ray.y));
    float2 diff=float2(b-.5,wave-.5)*float2(.0055,.034)*smoothstep(.001,.06,-ray.y);
    float4 reflected=refl.SampleLevel(smp,pix+diff*scale,0);
    float sd=length(normalize(ray.xz)-normalize(sunVec().xz));
    float gleam=exp2(-sd*12.1);
    float fres=pow(saturate(1+ray.y),3.35);
    float3 surface=lerp(lerp(float3(.213,.446,.486),float3(.235,.412,.389),smoothstep(2.5,5.,era)),float3(.626,.746,.746),fres);
    surface=lerp(surface,lerp(float3(.029,.115,.182),float3(.448,.389,.518),fres),dusk);
    float haze=smoothstep(.0,.075,-ray.y);
    surface=lerp(horizon()*.865,surface,.54+.46*haze);
    surface=lerp(surface,float3(.648,.735,.774)*lerp(1.,.41,dusk),smoothstep(2400.,5600.,d));
    surface+=float3(.165,.162,.147)*(wave-.49)*haze;
    float3 gold=lerp(float3(1,.878,.69),float3(1,.496,.254),dusk);
    surface=lerp(surface,gold,gleam*(.45+.31*smoothstep(.52,.81,wave)));
    float sunray=saturate(1-sd*5.6+wave*.83);
    float twinkle=smoothstep(.88-.23*sunray,1.04-.26*sunray,wave);
    surface+=twinkle*float3(1,.948,.732)*(.16+1.46*gleam)*haze;
    float fine=hash(floor(w*float2(1.21,6.4)+t*.79))-.5;
    surface+=float3(.92,.87,.71)*(.022*fine+.29*smoothstep(.73,.91,wave+.19*fine)*gleam)*haze;
    float weight=saturate(.24+.59*fres+.15*(wave-.56));
    if (reflected.a>0 && hasRef>0)
        surface=lerp(surface,reflected.rgb/max(.035,reflected.a)*float3(.82,.955,1.02),reflected.a*weight);
    if (abs(w.x)<1800 && abs(w.y)<1800)
        surface*=lerp(1.,.754,shadeOf(float3(w.x,0,w.y))*(1-dusk));
    return surface;
}
float gapline(float v,float width,float footprint){
   float a=abs(frac(v+.5)-.5);
   float f=max(.004,.55*footprint);
   return lerp(1-smoothstep(width-f,width+f,a),width*2,smoothstep(.35,1.,footprint));
}
float4 foliage(Vary a) : SV_Target {
    uint m=a.kind&31;
    float3 c=a.c,w=a.w;
    float dist=length(w-eye);
    float2 q=a.uv;
    if(m==30){
        float r2=dot(q,q);
        clip(.77+.24*hash(floor(w.xz*3.))-r2);
        c*=.76+.55*r2;
    }else{
        float edge=dot(q,q);
        clip(1.09-edge);
        float2 j=float2(dot(w.xz,float2(cy,-sy))+.18*w.y,w.y*.85+.13*dot(w.xz,float2(sy,cy)));
        float coarse=ns(j*.95);
        float leaves=hash(floor(j*10.6));
        if(dist<47.)leaves=lerp(hash(floor(j*43.1)),leaves,smoothstep(9.,47.,dist));
        float clusters=ns(j*3.41);
        float f=.51*coarse+.35*clusters+.14*leaves;
        if(dist<76.)f+=(ns(j*9.66)-.5)*.225*(1.-smoothstep(9.,76.,dist));
        clip(.417+.86*f+.098*leaves-edge);
        float high=saturate(.42+.65*q.y+.36*q.x);
        float leaflight=.505+.22*high+.47*f+.18*leaves-.086*edge;
        c*=leaflight;
        c+=float3(.165,.121,.024)*saturate((f-.41)*4.1)*high;
        c+=float3(.012,.028,.042)*(1.-high);
    }
    c=lerp(c,c*float3(.224,.328,.531)+float3(.012,.027,.066),dusk);
    c*=lerp(float3(1,1,1),float3(.615,.697,.788),shadeOf(w)*(1-dusk)*.83);
    float fog=1-exp2(-max(0,dist-62.)*.00071);
    float3 haze=lerp(float3(.789,.838,.846),float3(.284,.261,.389),dusk);
    if(extra.x>.5)c=lerp(c,dot(c,float3(.25,.6,.15))*.72,.72);
    c=lerp(c,haze,.621*fog);
    c=lerp(c,float3(.633,.716,.739)*lerp(1.,.41,dusk),smoothstep(1840,4010,dist)*.97);
    return float4(c,1.);
}

[earlydepthstencil]
float4 ocean(Vary a):SV_Target{
    return float4(background(a.p.xy),1);
}
// A reflection samples only the broad facade tones and the larger window rows.
// Metal and dressed-stone microdetails are well below a water ripple in size.
[earlydepthstencil]
float4 silhouette(Vary a):SV_Target{
    uint m=a.kind&31;
    float3 c=a.c;
    if(m==4||m==5||m==6||m==15){
        float n=hash(floor(a.uv+17));
        c*=m==6?.662:.842;
        c+=.083*n;
        c=lerp(c,.28*c+float3(.909,.655,.322)*smoothstep(.713,.934,n),dusk);
    } else if(m==8||m==19||m==22)c=lerp(c,float3(1.,.711,.399),dusk);
    else if(m==29)c=lerp(c,float3(.441,.692,.871),dusk);
    else c=lerp(c,c*float3(.271,.364,.515)+float3(.012,.027,.066),dusk);
    float fog=1.-exp2(-max(0.,length(a.w-eye)-63.)*.00081);
    c=lerp(c,lerp(float3(.82,.848,.837),float3(.284,.261,.389),dusk),.69*fog);
    return float4(c,1);
}
[earlydepthstencil]
float4 ground(Vary a) : SV_Target {
    uint m=a.kind&31;
    uint source=a.kind>>5;

    float3 c=a.c,w=a.w;
    float3 rel=w-eye;float dist=length(rel);
    float2 uv=a.uv;
    float glow=0;
    float3 view=rel/max(1.,dist);
    if(m==2||m==3||m==14||m==24){
        float f=ns(w.xz*.059)+.33*ns(w.xz*.53);
        if(m==24){
            c*=.83+.18*f+.079*ns(w.xz*.006);
            if(era<3.8){
                c=lerp(c,c*float3(.64,.82,.56),smoothstep(1300,2100,w.z)*.8);
                float2 field=mul(w.xz,float2x2(.98,.185,-.185,.98))/float2(206.,144.);
                float2 edge=abs(frac(field)-.5);
                float drainage=max(smoothstep(.46,.493,edge.x),smoothstep(.467,.496,edge.y));
                c*=.87+.19*hash(floor(field))+.055*ns(w.xz*.24)-.067*drainage;
            }
        }
        if(m==2){
            float s=ns(w.xz*3.1);
            float blades=hash(floor(w.xz*float2(31.,19.)));
            float summer=saturate(.52*f+.42*ns(w.xz*.024));
            c*=float3(.92,.971,1.042)*(.79+.174*f+.106*s);
            c+=float3(.094,.045,.004)*(summer-.53);
            c+=float3(.105,.084,.061)*(blades-.51)*(1.-smoothstep(18.,88.,dist));
            if(era>6.3 && w.x>200 && w.x<563 && w.z>470 && w.z<683){
                // Lower, cooler grass where the shells meet the roof.
                float2 delta=(w.xz-float2(418.,584.))*float2(.042,.092);
                c*=.81+.19*smoothstep(.7,1.54,dot(delta,delta));
            }
        }
        if(m==3){
            c*=.926+.104*f;
            if(dist<200.){
                float2 tile=float2(w.x*.93+w.z*.37,w.z*.93-w.x*.37)*float2(1.15,2.05);
                float2 fw=fwidth(tile);
                tile.x+=.5*floor(tile.y);
                float groove=max(gapline(tile.x,.008,fw.x),gapline(tile.y,.012,fw.y));
                c*=1.+(.088*hash(floor(tile))-.046-groove*.21+.048*(hash(floor(w.xz*61.))-.5))*(1.-smoothstep(72.,200.,dist));
            }
        }
        if(m==14){
            if(w.y>2.38 && w.z>488 && w.z<538 && w.x>342 && w.x<390){
                float2 p=w.xz-float2(366,513);
                float a=ns(w.xz*float2(.5,2.1)+seconds*.31);
                float b=ns(w.xz*float2(.27,1.14)-seconds*.25);
                float q=.6*a+.4*b;
                float3 ray=normalize(float3(view.x,-view.y,view.z)+float3(.021*(b-.5),.056*(q-.45),.01*(a-.5)));
                float fres=pow(1.-saturate(-view.y),2.76);
                float3 sky=lerp(float3(.725,.797,.832),float3(.438,.663,.787),saturate(ray.y));
                float3 stone=float3(.923,.908,.82);
                float3 A=(w-float3(453,28,580))/float3(18,26,35);
                float3 dir=normalize(ray/float3(18,26,35));
                float d1=length(A-dir*min(0.,dot(A,dir)));
                A=(w-float3(322,18,629))/float3(40,11,32);
                dir=normalize(ray/float3(40,11,32));
                float d2=length(A-dir*min(0.,dot(A,dir)));
                sky=lerp(sky,stone,1.-smoothstep(.91,1.09,min(d1,d2)));
                sky*=.58+.42*smoothstep(.046,.195,ray.y-.12*ns(ray.xz*34.));
                float sides=smoothstep(.942,1.,length(p/float2(22.6,23.68)));
                c=lerp(float3(.271,.494,.472)+.075*f,sky,.26+.72*fres);
                c+=.185*(q-.5)+.61*pow(saturate(dot(ray,sunVec())),400.);
                c*=1.-.29*sides;
                c+=dusk*float3(1,.604,.17)*sides;
            }else c*=.73+.24*f+.12*ns(w.xz*3.62);
        }

    }
    if(m==25||m==26||m==27){
        float2 fw=fwidth(uv);
        float lines=gapline(uv.x,m==25?.025:.031,fw.x);
        if(m==25){
            float g=smoothstep(.47,.51,frac(uv.y/8.));
            float dash=lerp(g,.44,saturate(fw.y/6.));
            c=lerp(c,float3(.91,.884,.75),lines*dash*.95);
        } else if(m==27){
            c=lerp(c,float3(.95,.952,.916),lines);
            c=lerp(c,float3(.952,.819,.548),gapline(uv.x-.49,.009,fw.x)*.83);
        }else c*=1.-.11*gapline(uv.y*.68,.02,fw.y*.68);
    }

    c=lerp(c,c*float3(.271,.364,.515)+float3(.012,.027,.066),dusk);
    float shadow=shadeOf(w)*(1-dusk);
    c*=lerp(float3(1,1,1),float3(.567,.666,.755),shadow);
    if(extra.x>.5){
        if(source>0)c=(source==3?float3(.138,.94,.757):source==2?float3(1.,.712,.29):float3(.819,.485,.842))*(.46+.88*dot(c,float3(.25,.6,.15)));
        else c=lerp(c,dot(c,float3(.25,.6,.15))*.7,.79);
    }
    float fog=1-exp2(-max(0,dist-62.)*.000846);
    float3 haze=lerp(float3(.838,.852,.812),float3(.69,.793,.83),smoothstep(0,320,w.y));
    haze=lerp(haze,float3(.284,.261,.389),dusk);
    c=lerp(c,haze,.675*fog*(1-.66*glow));
    c=lerp(c,float3(.633,.716,.739)*lerp(1.,.41,dusk),smoothstep(1840,4180,dist)*.988);
    if(m==24 || m==25 || m==26 || m==2){
        float outskirt=smoothstep(1150.,1800.,abs(w.x-85.));
        c=lerp(c,float3(.69,.76,.793)*lerp(1.,.41,dusk),outskirt*.58);
    }
    return float4(c,1.);
}
[earlydepthstencil]
float4 frag(Vary a) : SV_Target {
    uint m=a.kind&31;
    uint source=a.kind>>5;

    float3 c=a.c,w=a.w;
    float3 rel=w-eye;float dist=length(rel);
    float2 uv=a.uv;
    float glow=0;
    float3 view=rel/max(1.,dist);
    if(m==28||m==31||m==9||m==23||m==7){
        float cu=cos(uv.x),su=sin(uv.x),cf=cos(uv.y),sf=sin(uv.y);
        float3 ball=float3(cu*cf,sf,su*cf);
        float3 normal=normalize(cross(ddx(w),ddy(w))+1.e-9);
        if(dot(normal,view)>0)normal=-normal;
        float pane=0, rim=0, cut=0, slit=0;
        float2 glassuv=float2(.0,.0);
        if(m!=7 && dist<415.){
            // Fine continuous horizontal courses follow the contours. The joints
            // fall below a pixel in the distance and fade to the mean stone tone.
            float level=w.y*5.92;
            float width=fwidth(level);
            float course=gapline(level,.037,width);
            float2 panel=float2(uv.x*(m==31?21.326:15.916)+.618*floor(level),level);
            float seam=gapline(panel.x,.005,min(.85,abs(ddx(uv.x))*20+abs(ddy(uv.x))*20));
            float grain=hash(floor(float2((w.x+w.z)*29.,w.y*33.)));
            float v=hash(floor(panel));
            float shade=.022*(v-.50)+.038*(grain-.48)-.097*course-.036*seam;
            c*=float3(1.016,1.001,.973)*(.978+.024*ns((w.xz+w.y*.41)*.43)
                  +shade*(1.-smoothstep(62.,248.,dist)));
            c+=float3(.019,.024,.033)*pow(saturate(1+dot(view,normal)),3.);
        }
        if(m==28){
            // Elliptical oculus on the tilted upper face. Map a tangent disc
            // onto the shell, so the opening reads correctly at grazing angles.
            float3 center=normalize(float3(.233,.813,-.554));
            float3 R=normalize(float3(-center.z,0,center.x));
            float3 U=cross(R,center);
            float2 g=float2(dot(ball,R),dot(ball,U));
            float d=length(g/float2(.371,.427));
            if(dot(ball,center)>.0){
                pane=1.-smoothstep(.967,1.,d);
                rim=1.-smoothstep(.009,.036,abs(d-1.));
            }
            glassuv=g*float2(13.5,18.);
            float2 d2=float2((uv.x+1.37)*.85,uv.y+.28+.055*cos(uv.x+.13));
            slit=1.-smoothstep(.033,.046,length(float2(max(0,abs(d2.x)-.98),d2.y)));
            cut=1.-smoothstep(.0012,.0061,min(abs(ball.y+.57*ball.x-.51),abs(ball.z+ball.x*.85-.56)));
        }
        if(m==31){
            float2 g=float2(ball.x+.20,ball.z+.477);
            float d=length(g*float2(2.28,3.42));
            if(ball.y>.1){
                pane=1.-smoothstep(.954,1.,d);
                rim=1.-smoothstep(.009,.036,abs(d-1.));
            }
            glassuv=g*float2(27.,22.);
            float a=abs(uv.y-.02-.19*ball.x+.05*ball.z);
            slit=(1.-smoothstep(.047,.071,a))*(1.-smoothstep(.54,.59,ball.x))*smoothstep(-.93,-.87,ball.x);
            float s=abs(dot(ball.xz,float2(.7,-1.))-.045);
            cut=(1.-smoothstep(.004,.012,min(min(abs(s-.34),abs(s-.55)),abs(s-.76))))*smoothstep(.59,.75,ball.y);
        }
        if(m==23){
            float2 g=ball.xz-float2(.21,-.21);
            float d=length(g)*4.45;
            if(ball.y>.20){
                pane=1.-smoothstep(.96,1.,d);
                rim=1.-smoothstep(.016,.048,abs(d-1.));
            }
            glassuv=g*12.;
            cut=1.-smoothstep(.007,.021,abs(ball.y-.078*ball.x-.05));
        }
        if(m==9)cut=1.-smoothstep(.008,.018,abs(ball.y*.31+ball.z+.71*ball.x));
        float3 reflected=reflect(view,normal);
        float3 glass=lerp(float3(.083,.171,.208),float3(.475,.626,.713),smoothstep(-.21,.77,reflected.y));
        glass+=.122*ns(reflected.xz*9.);
        float grid=max(gapline(glassuv.x,.026,fwidth(glassuv.x)),gapline(glassuv.y,.033,fwidth(glassuv.y)));
        glass=lerp(glass,glass*.41,grid*.91);
        float highlight=pow(saturate(dot(reflected,sunVec())),41.);
        glass+=highlight*.43;
        float3 nightGlass=float3(1.,.716,.368)*(.91-grid*.47);
        if(m==7){
            float2 net=uv*float2(6.,9.);
            float lines=max(gapline(net.x+net.y,.022,fwidth(net.x+net.y)),gapline(net.x-net.y,.022,fwidth(net.x-net.y)));
            float points=1.-smoothstep(.044,.14,length(frac(net)-.5));
            c=c*(.79+.19*abs(normal.x)+.05*ns(w.xz*.5));
            c=lerp(c,float3(.154,.228,.314),lines*.44);
            float d=length(float2((uv.x+2.39)*1.35,(uv.y-.395)*3.45));
            pane=1.-smoothstep(.92,.982,d);
            rim=1.-smoothstep(.019,.043,abs(d-1.));
            c+=points*(.23+dusk*.95);
            nightGlass*=.78+.21*sin(w.z*3.5);
        }
        c*=1.-.46*cut;
        c=lerp(c,c*float3(.255,.364,.555)+float3(.061,.083,.127)+.107*pow(saturate(1.-abs(normal.y)),6),dusk);
        c=lerp(c,lerp(glass,nightGlass,dusk),pane);
        c=lerp(c,float3(.074,.134,.157),rim);
        float lightband=(uv.x+3.14159265)*(m==31?22.9183:15.27887);
        float mullion=gapline(lightband,.028,fwidth(lightband));
        float scatter=hash(float2(floor(lightband),7.));
        float3 ribbon=float3(.053,.115,.135)+.112*ns(reflected.xz*19.)+.091*scatter+.09*smoothstep(-.2,.2,reflected.y);
        ribbon=lerp(ribbon,float3(1,.754,.41)*(.69+.31*scatter),dusk);
        c=lerp(c,ribbon*(1.-mullion*.62),slit);
        glow=max(pane,slit)*dusk;
    }else if(m==10){
        float3 n=normalize(cross(ddx(w),ddy(w))+1.e-9);
        float3 reflRay=reflect(view,n);
        c*=.74+.57*saturate(.41+reflRay.y)+.22*ns(reflRay.xz*8.);
        c=lerp(c,float3(.246,.73,.90)+.19*ns(reflRay.xy*4.),dusk);
        glow=dusk*.55;
    }else if(m==4||m==5||m==6||m==15){
        float2 coord=uv;
        if(m==15)coord=float2(w.x+w.z*.875,w.y)*float2(.316,.248);
        float2 id=floor(coord),pp=frac(coord);
        float key=hash(id+17);
        float n=hash(float2(floor(coord.x),1.7));
        float2 fw=fwidth(coord);
        float3 N=normalize(cross(ddx(w),ddy(w))+1.e-9);
        if(m!=5){
            float3 along=abs(ddx(coord.x))>abs(ddy(coord.x))?ddx(w):ddy(w);
            N=normalize(float3(along.z,0,-along.x)+1.e-8);
        }
        float3 reflected=reflect(view,N);
        float facing=abs(dot(N,view));
        float d=abs(N.x*.6+N.z*.8);
        float thin=gapline(coord.x,.04,fw.x);
        float floorline=gapline(coord.y,.092,fw.y);
        float glassmask=(1-thin)*(1-floorline);
        float3 glass=c*(.79+.16*n+.093*key)*float3(.86,.96,1.03);
        float smoothn=saturate(.15+fw.x*.84);
        glass*=.78+.27*d+.25*pow(1-facing,2.);
        if(m==5){
            float2 dir=normalize(w.xz-float2(696.05,451.6));
            float3 radial=normalize(float3(dir.x,.057+pow(saturate(w.y/395.),4)*.56,dir.y));
            reflected=reflect(view,radial);
            glass=lerp(float3(.061,.174,.212),float3(.557,.709,.731),.39-.55*dir.x);
            glass*=.78+.21*n+.105*key;
        }
        float alt=reflected.y+(n-.5)*.061;
        float3 sky=lerp(float3(.94,.865,.76),float3(.269,.528,.767),smoothstep(.06,.73,alt));
        float back=ns(reflected.xz*5.9+float2(2.15,3.3));
        float cut=.119*back+hash(floor(reflected.xz*39.))*.091;
        sky*=.58+.42*smoothstep(cut-.024,cut+.021,alt);
        sky+=.176*ns(reflected.xz*8.5+alt*2.8);
        float spec=pow(saturate(dot(reflected,sunVec())),56.);
        glass=lerp(glass,sky,.254+.27*(1.-facing)+.071*d);
        if(m==4||m==15){
            float curtain=smoothstep(.818,.974,key)*(1.-smoothstep(.32,.84,pp.y));
            float corner=gapline(coord.x*.2,.034,fw.x*.2);
            glass+=float3(.101,.091,.058)*curtain*(1.-smoothstep(370.,820.,dist));
            glass*=.83+.17*smoothstep(0.,78.,w.y);
            if(m==4)glass*=.947+.105*corner+.079*smoothstep(.19,.91,n);
        }
        glass+=float3(.79,.591,.349)*spec*.79;
        glass*=.98-.075*step(.74,pp.y);
        float lit=smoothstep(.674,.78,key)*(.27+.75*hash(id*.71));
        float3 light=lerp(float3(1,.741,.38),float3(.604,.912,1),step(.77,n));
        glass=lerp(glass,glass*.316+light*lit,dusk);
        float3 frame=lerp(c*.70,c*.235,dusk);
        if(m==6){
            frame=lerp(c*(.83+.18*d),c*.286,dusk);
            glass=lerp(c*float3(.363,.459,.531)*(.65+.51*key),c*.135+light*lit,dusk);
            float bar=gapline(coord.x,.21,fw.x);
            float sill=gapline(coord.y,.163,fw.y);
            glassmask=(1.-bar)*(1.-sill);
            frame*=1.-.12*gapline(coord.y-.73,.061,fw.y);
        }
        if(m==5){
            frame=glass*.74;
            glass+=.034*smoothstep(270,385,w.y);
            glass+=.063*gapline(coord.x/3.,.054,fw.x/3.);
        }
        c=lerp(frame,glass,glassmask);
    }else if(m==12){
        float2 coord=float2(uv.x+.43*uv.y,uv.y-.46*uv.x);
        float2 fw=fwidth(coord);
        float lines=max(gapline(coord.x,.049,fw.x),gapline(coord.y,.04,fw.y));
        float hole=smoothstep(.044,.28,length(frac(coord)-.5));
        c=lerp(c*(.66+.23*hole),float3(.98,.972,.941),lines)+.073;
        c=lerp(c,c*float3(.48,.61,.86)+.175*lines,dusk);
    }else if(m==19){
        float2 dots=uv*float2(3.,53.);
        float jitter=hash(floor(dots));
        float3 metal=lerp(float3(.343,.286,.187),float3(.08,.102,.135),dusk);
        float3 lights=lerp(float3(.979,.753,.34),float3(1,.97,.718),jitter);
        c=lerp(metal,lights,(.23+.77*smoothstep(.36,.62,jitter))*(1-smoothstep(.28,.51,length(frac(dots)-.5))));
        glow=dusk;
    }else if(m==8||m==13||m==29){
        c=lerp(c,m==8?float3(1,.772,.435):(m==29?float3(.47,.699,.875):float3(.438,.936,1.)),dusk);
        glow=dusk;
    }else{
        if(m==16 && c.r>.89 && c.g>.74)c+=float3(.931,.69,.312)*dusk;
        if(m==22){
            float3 N=normalize(cross(ddx(w),ddy(w))+1.e-9);
            float shine=pow(abs(dot(N,normalize(float3(-.57,.08,.82)))),9.);
            c*=.776+.11*hash(float2(floor(w.y*176.),4.))*(1.-smoothstep(5.,23.,dist));
            float az=atan2(N.x,N.z);
            float stars=hash(floor(float2((w.x+w.z)*29.,w.y*32.)));
            float dots=smoothstep(.837,.972,stars);
            c+=dots*float3(.186,.138,.064);
            c+=float3(.305,.252,.182)*shine+.074*abs(dot(N,view));
            float rings=gapline(w.y*1.92,.012,fwidth(w.y)*1.92);
            c*=1.-.14*rings;
        }
        if(m==20){
            float2 fw=fwidth(uv);
            float plank=gapline(uv.y*6.,.039,fw.y*6.);
            c*=.89+.13*hash(float2(floor(uv.y*6.),2.))-plank*.27;
            c+=.055*ns(uv*float2(.86,82.));
            float offset=hash(float2(floor(uv.y*6.),11.));
            float seam=gapline(uv.x*.376+offset,.0038,fw.x*.376);
            c*=float3(.887,.865,.846)*(1.-.27*seam-.055*plank);
            c+=.037*ns(uv*float2(1.13,89.1));
            if(uv.x<-.86&&uv.x>-4.02){
                c=float3(.252,.514,.605);
                float ed=min(abs(uv.x+.96),abs(uv.x+3.91));
                c=lerp(c,float3(.965,.968,.922),1-smoothstep(.026,.066,ed));
                c=lerp(c,float3(1,.85,.46),(1-smoothstep(.015,.038,abs(uv.x+2.42)))*step(.47,frac(uv.y*.4)));
            }
        }
        c=lerp(c,c*float3(.271,.364,.515)+float3(.012,.027,.066),dusk);
        if(m==22){
            float pattern=hash(floor(float2((w.x+w.z)*68.,w.y*44.)));
            pattern=.654*pattern+.346*hash(floor(float2((w.x-w.z)*139.,w.y*93.)));
            c+=float3(1.,.692,.252)*dusk*(.276+1.05*smoothstep(.486,.782,pattern));
            glow=dusk;
        }
        if(m==20){
            // The lamp-pitch is tied to the mesh. Project slender shadows onto
            // planks analytically; a city-wide sun map cannot resolve a 5 cm rail.
            float pitch=(230.5347-20.)/32.;
            float along=uv.y-10.-(uv.x<0?.5*pitch:0.);
            float across=4.82-uv.x;
            float wd=abs(frac((along-.779*across)/pitch+.5)-.5)*pitch;
            float contact=length(float2(abs(abs(uv.x)-4.82),(frac(along/pitch+.5)-.5)*pitch));
            float penumbra=(1.-smoothstep(.19,.38,wd))*smoothstep(-.27,0.,across)*(1.-smoothstep(4.41,4.76,across));
            penumbra+=.43*(1-smoothstep(.04,.121,abs(uv.x-4.05)));
            penumbra+=.29*(1-smoothstep(.03,.084,abs(uv.x-4.54)));
            c*=1.-.31*(1.-smoothstep(.2,.81,contact));
            c*=lerp(float3(1.,1.,1.),float3(.61,.701,.811),saturate(penumbra)*(1.-dusk));
            float dx=abs(abs(uv.x)-4.82);
            float dz=abs(frac(along/pitch+.5)-.5)*pitch;
            c+=float3(1,.614,.16)*exp2(-1.6*dx-1.34*dz)*dusk;
        }
    }
    if(m!=8&&m!=13&&m!=19&&m!=11){
        float shadow=shadeOf(w)*(1-dusk)*(1-.58*mirror);
        if(m==28||m==31||m==9||m==23||m==7)shadow*=.32;
        c*=lerp(float3(1,1,1),float3(.567,.666,.755),shadow);
    }
    if(extra.x>.5){
        if(source>0)c=(source==3?float3(.138,.94,.757):source==2?float3(1.,.712,.29):float3(.819,.485,.842))*(.46+.88*dot(c,float3(.25,.6,.15)));
        else c=lerp(c,dot(c,float3(.25,.6,.15))*.7,.79);
    }
    float fog=1-exp2(-max(0,dist-62.)*.000846);
    float3 haze=lerp(float3(.838,.852,.812),float3(.69,.793,.83),smoothstep(0,320,w.y));
    haze=lerp(haze,float3(.284,.261,.389),dusk);
    c=lerp(c,haze,.675*fog*(1-.66*glow));
    c=lerp(c,float3(.633,.716,.739)*lerp(1.,.41,dusk),smoothstep(1840,4180,dist)*.988);
    if(m==24 || m==25 || m==26 || m==2){
        float outskirt=smoothstep(1150.,1800.,abs(w.x-85.));
        c=lerp(c,float3(.69,.76,.793)*lerp(1.,.41,dusk),outskirt*.58);
    }
    return float4(c,1.);
}
// Directional edge smoothing and a modest shoulder for midday highlights.
// Only the primary display uses this pass. The four-up view is read at 1:1.
float4 finish(Vary a) : SV_Target {
    float2 inv=rcp(extra.yz);
    float2 norm=a.p.xy*inv;
    float2 p=clamp(norm*sz,float2(.5,.5),sz-.5)*inv;
    float3 c=refl.SampleLevel(smp,p,0).rgb;
    float3 l=refl.SampleLevel(smp,p-float2(inv.x,0),0).rgb;
    float3 r=refl.SampleLevel(smp,min(p+float2(inv.x,0),(sz-.5)*inv),0).rgb;
    float3 u=refl.SampleLevel(smp,p-float2(0,inv.y),0).rgb;
    float3 d=refl.SampleLevel(smp,min(p+float2(0,inv.y),(sz-.5)*inv),0).rgb;
    float3 L=float3(.255,.616,.129);
    float2 e=abs(float2(dot(l-r,L),dot(u-d,L)));
    float3 avg=.25*(u+d+l+r);
    float jagged=abs(dot(c-avg,L));
    float3 nearc=e.x>e.y?(u+d)*.5:(l+r)*.5;
    c=lerp(c,lerp(nearc,avg,.60),.64*smoothstep(.044,.22,jagged));
    c+=(c-avg)*.12*(1-smoothstep(.02,.12,jagged));
    // Preserve green shadows and the granite highlights without clipping.
    float luma=dot(c,L);
    c=lerp(luma,c,.934+.086*dusk);
    c=(c-.45)*1.052+.458;
    c+=float3(.009,.018,.026)*saturate(1.-2.55*luma);
    c+=float3(.018,.007,-.009)*smoothstep(.43,.92,luma)*(1.-dusk);
    c-=.092*max(c-.77,0.);
    c=saturate(c);
    float2 center=norm-.5;
    c*=1.-.142*dot(center,center);
    return float4(c,1.);
}
"""

def tone(col,a):
    return tuple(min(255,max(0,int(v*a))) for v in col)
def add(p,v,f=1):
    return (p[0]+v[0]*f,p[1]+v[1]*f,p[2]+v[2]*f)
def unit(v):
    l=sqrt(sum(x*x for x in v)) or 1
    return tuple(x/l for x in v)
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


TAU=2*pi
import zlib,base64
DATA_B64=(
    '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'
    'qzM5RGqT3Pkt+754ytWnJgNgzppeLVv/4OC1/LFPLpGXL8mBlcn55lxCOTGRx/sf2c/LlNWbnn/elmZSGzxIwv+R4h8bH83x0Sjlqtf+Xa+N1OtJgT17'
    'F9WK1USuNPtHuf6hyAO3QEDukiu+OPXFKOGsUsnfF8NuXbAiT7Szim811+f4P7spcwihuDEzA2q2/PEc8nx/LUfnVP96PqbEfsvRm54We61ourNwLhL3'
    '2RSwq/taSeX5NW/N6HxnA110nXnt359TEnhrW/63SKV1NfXqlfLVK8v5PhePVc/G3rwaTL5ue8ui7eMteqNI78LU7Is2ZP81/VvMvfS+iNoxuujdey3P'
    'ErYIML/KvapYfxo/X6btvsua3JmmM0ktxRJNJ4daxIm9RZs2ltkcv06vCTlr3r+aFmNk5vzVR4aMuO9fzdK9CAe8yr3q2X7Xc7r5aOkUmk5ztxR5NJ0u'
    'bE0V7batxRRKr+mnyKK2/P61eeezx6arjzbk/NWuKItscle5Vz3773oON+hvheANx/hv2qlfSOm2i2KzfCvYRfGxDSeM3vVZsYkifA2PxdraWIYj13bi'
    'TjSMlOM9NRu/bFeqt1j1K6afHvbY0TX15aPOVxvn7zZ2Z/rbpC56dc8Gu/W1Pv0cHbqDWvCJqwsdolujiCN5i3bZsnXlTe7Oi26p2BGJ60l0NokPXx1b'
    'CzleXx1bS2WTe8fhwK7uztUUnXnW+Wrj/mMcnXNwMS7p1T3h7yKa7IVsNIvGhbfoC5a4zHej7AyYDHd6IY3QJFO098Bb1OTsnndr0sT86k7XM2n1fIv+'
    'KSYV8ibXf5OwvFd3pPhkaNdV57ONNf8xju4Rli3whSzGmziBV3NORktjD+uBMxOY2uAd0jxYYtON/f7VFRpyjr2QPngrTLU5IHYzlOTVHMe6GaPzajiW'
    '6XB5tYF5LtE0iWdin3W+2vjH/mapit9rn5d5lrVoJpNYIp7RN7RTfG8UJA/Vw4/om2FvirCeFIvEd7UVMdz8gF3M//BCIpdFe867ksM3baqxZ52vNv6x'
    '5zSHcJuhAoGpDlSZXVPXg7kmXckujmf6NetYF7sGPfmnsj6lL181+bzSvsbyc5XRVK+BBib2xjCDiS8BhMU7NmrRW3u9e5Uyv0rxtPSLuZZeSC04t7ZE'
    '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'
    'zwvj7tOLfxnn+uPnz/8A8xvt0Q=='
)
ATLAS=json.loads(zlib.decompress(base64.b64decode(DATA_B64)))
YEARS=(1979,1998,2004,2007,2013,2017,2019,2026)
# Register the public opening of the steel museum separately from the block.
# The height classes retain the OSM/level/assumption classes with a separate
# class for a height from an external publication.
for building in ATLAS["build"]:
    key=building[0]
    if key in (586623958,736645110):building[1]=5;building[4]=10.35
    if key==1441599156:building[4]=52.3
    if key==1441599154:building[4]=32
    if key==1441599155:building[4]=17.25
    if key==1441599157:building[4]=30.3
    if key==1441599158:building[4]=16.9
    if key==571169618:building[4]=10.1
    if key==1441599157:building[4]=29.2
ATLAS['names'].update({'736645110':'中国钢结构博物馆 · 入口','1441599154':'深圳湾文化广场 · 南馆','1441599155':'深圳湾文化广场 · 北馆','1441599156':'摄云石 · 北馆','1441599157':'北馆 · 倚虹石','1441599158':'深圳湾文化广场 · 南馆'})
# One set of centre lines binds visitors and the walking camera to the model.
PROMENADE=[]
def mesh():
    PROMENADE.clear()
    # Local scene frame. Screen-right looking inland is roughly north.
    buf=bytearray()
    pack=struct.Struct('<fffBBBBffff').pack
    rng=random.Random(1468); r=rng.uniform; pick=rng.choice
    born,until=-2.,9.
    def life(first=0,last=9):
        nonlocal born,until
        born,until=first,int(last)
    def tri(a,b,c,col,m=0,uv=None):
        if uv is None:
            vals=(*col,m,born,until,0,0)
            buf.extend(pack(*a,*vals)+pack(*b,*vals)+pack(*c,*vals))
        else:
            vals=(*col,m,born,until)
            buf.extend(b''.join(pack(*p,*vals,*v) for p,v in zip((a,b,c),uv)))
    def quad(a,b,c,d,col,m=0,uv=None):
        vals=(*col,m,born,until)
        if uv is None:
            s=(*vals,0,0)
            j,l,h,i=pack(*a,*s),pack(*b,*s),pack(*c,*s),pack(*d,*s)
        else: j,l,h,i=(pack(*p,*vals,*q) for p,q in zip((a,b,c,d),uv))
        buf.extend(j+l+h+j+h+i)
    def plane(x,z,w,d,y,c,m=0):
        quad((x-w/2,y,z-d/2),(x+w/2,y,z-d/2),(x+w/2,y,z+d/2),(x-w/2,y,z+d/2),c,m)
    def block(x,z,w,d,y,h,c,m=0,top=None,vary=None):
        a,b=x-w*.5,x+w*.5
        j,k=z-d*.5,z+d*.5
        u=y+h
        pts=((a,y,j),(b,y,j),(b,y,k),(a,y,k),(a,u,j),(b,u,j),(b,u,k),(a,u,k))
        uv=None if not vary else (vary,)*4
        for i,l in enumerate((1.03,.81,.72,1.19)):
            t=(i+1)%4
            quad(pts[i],pts[t],pts[t+4],pts[i+4],tone(c,l),m,uv)
        quad(*pts[4:],top or tone(c,1.21),m if m in (8,10,13,16,17) else 0,uv)
    def rod(a,b,thick,col,m=0,n=4,end=None):
        u=unit(add(b,a,-1))
        v=unit(cross(u,(1,0,0) if abs(u[0])<.8 else (0,0,1)))
        t=cross(u,v)
        lower=[];upper=[]
        for i in range(n):
            ang=i*TAU/n
            norm=add(tuple(sin(ang)*k for k in v),t,cos(ang))
            lower.append(add(a,norm,thick));upper.append(add(b,norm,thick if end is None else end))
        for i in range(n):
            quad(lower[i-1],lower[i],upper[i],upper[i-1],tone(col,.934+.224*cos(i*TAU/n)),m)
        if n>4:
            for i in range(2,n): tri(upper[0],upper[i-1],upper[i],col,m)
    def band(a,b,width,c,m=0):
        x,y,z=a;dx,dy,dz=add(b,a,-1)
        f=width*.5/max(.001,sqrt(dx*dx+dz*dz))
        v=(f*dz,0,-f*dx)
        quad(add(a,v,-1),add(a,v),add(b,v),add(b,v,-1),c,m)
    def disk(x,z,rx,rz,y,c,m=0,n=11):
        pts=[(x+rx*cos(i*TAU/n),y,z+rz*sin(i*TAU/n)) for i in range(n)]
        for i in range(2,n):tri(pts[0],pts[i-1],pts[i],c,m)
    # A single fullscreen triangle shades the moving water and sky.
    tri((-1,-1,0),(-1,3,0),(3,-1,0),(255,255,255),1)
    def crane(x,z,h,scale=1,sgn=1):
        orange=(235,137,43);light=(247,186,75);dark=(132,89,52)
        u=scale
        block(x,z,2.43*u,2.66*u,1,h,(224,125,37))
        for s in (-1,1):block(x+s*1.84*u,z,.6*u,.67*u,1,h-1,light)
        block(x+sgn*14*u,z,65*u,3*u,h-1,2.62*u,orange)
        block(x-14*sgn*u,z,7*u,5*u,h-3.1*u,5*u,(158,148,125))
        block(x+sgn*3*u,z,4.6*u,4*u,h,3*u,(236,223,175))
        rod((x,h,z),(x,h+9*u,z),1.61*u,light,end=.33*u)
        for side,offset in ((1,38),(-1,16)):
            rod((x,h+8.91*u,z),(x+side*sgn*offset*u,h+1.36*u,z),.19*u,dark,n=3)
        block(x+sgn*33*u,z,.33*u,.37*u,h*.57,h*.43,dark)
        block(x+sgn*33*u,z,2.65*u,1.35*u,h*.57,2.26*u,orange)

    W={int(key):poly for key,poly in ATLAS['pieces'].items()}
    dist=math.dist
    def centre(p):
        x,z=zip(*p)
        return (max(x)+min(x))*.5,(max(z)+min(z))*.5
    def around(p,x,z,s):
        return [(x+s*(i-x),z+s*(j-z))for i,j in p]
    def edges(p):
        return zip(p,p[1:] if p[0]==p[-1] else p[1:]+p[:1])
    # Vertical trapezoids. Keep outer ring minus the union of all holes. A shared
    # edge by the tidal gate must not become a double-filled water polygon.
    def shape(p,y,col,m=0,holes=()):
        events={}
        for group,ring in enumerate([p,*holes]):
            for (i,j),(a,b) in edges(ring):
                if a==i:continue
                if i>a:i,j,a,b=a,b,i,j
                slope=(b-j)/(a-i)
                edge=(slope,j-i*slope,group)
                events.setdefault(i,[]).append(edge)
                events.setdefault(a,[]).append(edge)
        cuts=sorted(events);active=set()
        for x,t in zip(cuts,cuts[1:]):
            for e in events[x]:active.symmetric_difference_update((e,))
            mid=(x+t)*.5
            opened=set()
            for k,b,g in sorted(active,key=lambda e:e[0]*mid+e[1]):
                if opened=={0}:
                    a=(x,y,ka*x+ba);d=(t,y,ka*t+ba)
                    u=(x,y,k*x+b);v=(t,y,k*t+b)
                    if abs(u[2]-a[2])<.0001:tri(a,d,v,col,m)
                    elif abs(v[2]-d[2])<.0001:tri(a,d,u,col,m)
                    else:quad(a,d,v,u,col,m)
                opened.symmetric_difference_update((g,));ka,ba=k,b
    def wall(p,lo,hi,col,m=0,closed=True):
        for (x,z),(u,v) in (edges(p) if closed else zip(p,p[1:])):
            dx=u-x;dz=v-z
            shade=.84+.16*(.6*dx+.8*dz)/max(1.,math.hypot(dx,dz))
            quad((x,lo,z),(u,lo,v),(u,hi,v),(x,hi,z),tone(col,shade),m)
    def ribbon(p,width,y,col,m=0,lanes=1,depth=0):
        path=[]
        for pt in p:
            if not path or dist(path[-1],pt)>.12:path.append(pt)
        if len(path)<2:return
        N=[]
        for (x,z),(u,v) in zip(path,path[1:]):
            f=1/math.hypot(u-x,v-z)
            N.append(((v-z)*f,(x-u)*f))
        L=0
        for i,(x,z) in enumerate(path):
            a,b=N[max(i-1,0)];c,d=N[min(i,len(N)-1)]
            s=.5*width/max(.79,1+a*c+b*d)
            g=(a+c)*s;j=(b+d)*s
            A=(x-g,y,z-j);B=(x+g,y,z+j)
            if i:
                H=L+dist(path[i-1],path[i])
                quad(A0,B0,B,A,col,m,[(0,L),(lanes,L),(lanes,H),(0,H)])
                if depth:
                    for v,u in [(A0,A),(B0,B)]:quad(v,u,add(u,(0,-depth,0)),add(v,(0,-depth,0)),(124,132,130))
                L=H
            A0,B0=A,B
    water=[W[i] for i in ATLAS['water']]
    lake=water[0];park=W[325009433]+W[1345691407][::-1]
    coast=W[78389987]+W[1302209870][1:]+W[730965554][1:]+W[1172645417][1:]+W[1172645442][1:]
    def extend(p):
        return p+[[2700,-5300],[5700,-5000],[5900,6800],[-4400,6800],[-4400,1500]]
    # Three small-format historical photographs, Wei et al. table 5. Approximate
    # image-to-local registration near Houhai. No surveyed pre-2017 coastlines.
    def trace(points,ox,oy,scale):
        return [[(oy-v)*scale,(ox-u)*scale]for u,v in points]
    older=trace([(44,146),(40,113),(39,89),(41,60),(44,43),(52,25),(63,11),(74,9),(89,5),(99,8),(105,25),(133,20),(150,6),(180,18),(220,22)],111,65,37)
    old=trace([(80,142),(73,128),(62,112),(62,82),(68,73),(61,67),(63,56),(67,49),(73,51),(84,28),(109,29),(120,32),(150,32),(220,32)],109,64,37)
    levee=trace([(98,145),(106,129),(106,77),(111,30),(220,30)],107,64,34)
    basin=trace([(65,73),(66,63),(69,52),(76,53),(84,35),(97,34),(104,36),(104,55),(102,74),(89,74),(85,66),(81,72)],107,64,34)
    life(0,1.42);shape(extend(older),1.45,(90,123,87),24)
    ribbon(older,39,1.49,(187,172,132),24)
    life(1,2.42);shape(extend(old),1.65,(146,151,124),24)
    ribbon(old,24,1.7,(177,159,119),24)
    for paths in [[(64,76),(108,76),(108,108),(65,108)],[(69,77),(69,107)],[(89,76),(89,108)],[(62,91),(108,91)],[(85,28),(79,48),(66,64)]]:
        ribbon(trace(paths,109,64,37),19,1.78,(157,138,99),24,1,2)
    life(2,3.42);shape(extend(levee),1.83,(184,164,130),24,[basin])
    ribbon(levee,29,1.86,(177,148,103),24);wall(basin,-.1,1.82,(143,123,93))
    for z in (90,356,645,928,1256,1515):
        ribbon([(-1570,z+38),(-417,z-5)],14,1.85,(204,187,154),24)
    for x in (-1276,-830,-487):
        ribbon([(x,56),(x+31,1580)],19,1.87,(170,145,106),24)
    # The 2007 basin predates the landscaped shore. Its rough loop is scaled
    # from the modern basin; size is constrained by the contemporary report.
    loop=around(lake[::5],190,194,1.043)
    life(3,4.42);shape(extend(coast),1.91,(181,167,138),24,[loop]+water[1:])
    ribbon(loop+[loop[0]],11,1.94,(201,179,137),24);wall(loop,-.07,1.91,(134,118,87))
    life(4);shape(extend(coast),2.,(172,171,158),24,water)
    for p in water:wall(p,-.15,2.,(152,144,122),14)
    life(3);wall(coast,-.08,1.91,(133,132,114),14,False)
    life(4);ribbon(coast,4.85,2.02,(211,197,166),3)
    for k,yr,p in ATLAS['greens']:
        if k in (325009433,1345691407,325009438):continue
        life(yr)
        x,z=centre(p)
        # Include only water bodies that could lie in this green space.
        def box(q):
            a,b=zip(*q);return min(a),min(b),max(a),max(b)
        xa,za,xb,zb=box(p)
        holes=[q for q in water if (lambda a,b,c,e:(a<xb and b<zb and c>xa and e>za))(*box(q))]
        shape(p,2.042+(k%7)*.003,tone((119,149,93),r(.86,1.1)),2,holes)
    life(4,5.4);shape(park,2.035,(168,162,117),24,water[:2]+[water[4]])
    life(5);shape(park,2.08,(130,158,89),2,water[:2]+[water[4]])
    for k in ATLAS['isles']:
        p=W[k];x,z=centre(p)
        shape(p,.73,(205,184,150),14)
        wall(p,-.12,.73,(169,150,115),14)
        shape(around(p,x,z,.84),.75,(139,156,93),2)
    for p in (lake,water[1]):
        ribbon(p,2.26,2.13,(190,178,147),14)
        ribbon(p,1.,2.16,(215,208,183),3)
    life(4)
    shape(W[542049855],2.091,(177,186,165),3,[water[2]])
    life(7);shape(W[1441599159],2.15,(126,151,77),2)
    # Separate surveyed paths and carriageways. Most widths are inferred from
    # class or number of lanes. Short bridges retain their deck and supports.
    for key,yr,kind,bridge,width,lanes,p in ATLAS['roads']:
        if yr<3 and min(z for x,z in p)<1520:yr=3
        if yr==1 and min(z for x,z in p)<1850:yr=2
        life(yr)
        h=[2.199,2.27,2.173,2.26][kind]+.00032*(key%39)
        if bridge:h+=.29 if kind<2 else .16
        col=[(103,108,106),(93,99,102),(206,202,186),(58,163,196)][kind]
        if kind==1 and width>6:ribbon(p,width+2.6,h-.048,(182,181,162),3)
        ribbon(p,width,h,col,[25,25,26,27][kind],lanes if kind<2 else 1,1.14 if bridge else 0)
        if bridge:
            for (x,z),(u,v) in zip(p,p[1:]):
                L=math.hypot(u-x,v-z)
                for i in range(round(L/25)):
                    f=(i+.5)/round(L/25)
                    block(x+f*(u-x),z+f*(v-z),1.75,width*.56,-.2,h-.74,(129,137,135))
    life(5)
    ribbon(W[570468707],5.24,2.79,(191,166,120),26,1,.56)
    for i,(x,z) in enumerate(W[570468707]):
        if i%2==0:rod((x,-.1,z),(x,2.4,z),.52,(152,158,150),n=5)
        for side in (-1,1):
            a=atan2(z-221,x+165)
            pt=(x+2.46*side*cos(a),3.95,z+2.46*side*sin(a))
            rod(add(pt,(0,-1.2,0)),pt,.065,(214,203,177))
            if i:rod(lastpi[side],pt,.075,(235,227,214))
            else:
                if side==-1:lastpi={}
            lastpi[side]=pt
    # Running track and timber pedestrian deck on the surveyed axis. 222 m
    # between abutments within the mapped alignment including approaches.
    A,B=W[562534109][::-1]
    span=dist(A,B);tx=(B[0]-A[0])/span;tz=(B[1]-A[1])/span
    def bridgept(d,s=0,rise=0):
        u=min(1,max(0,min(d,span-d)/32))
        return (A[0]+d*tx-s*tz,2.37+3.1*u*u*(3-2*u)+rise,A[1]+d*tz+s*tx)
    light=(222,223,209);metal=(127,125,109);bronze=(160,139,106)
    for j in range(64):
        a=j*span/64;b=(j+1)*span/64
        quad(bridgept(a,-5.7),bridgept(a,5.7),bridgept(b,5.7),bridgept(b,-5.7),(188,155,111),20,[(-5.7,a),(5.7,a),(5.7,b),(-5.7,b)])
        for s in (-1,1):
            p=s*5.53
            quad(bridgept(a,s*5.7,-1.1),bridgept(b,s*5.7,-1.1),bridgept(b,s*5.7),bridgept(a,s*5.7),metal)
            for y,v,col,k in ((-.14,.062,light,8),(.19,.065,metal,0),(1.23,.079,light,0),(.82,.022,metal,0),(.53,.023,metal,0)):
                rod(bridgept(a,p,y),bridgept(b,p,y),v,col,k,3)
            for off in (a,(a+b)*.5):rod(bridgept(off,p),bridgept(off,p,1.22),.044,metal)
    for i in range(1,11):
        for s in [-1,1]:
            a=bridgept(i*span/11,3.31*s,-.97)
            rod((a[0],-.17,a[2]),a,.85,(171,170,152),n=7,end=1.15)
    for s,N in ((1,33),(-1,32)):
        for i in range(N):
            d=10+(span-20)*(i+.5*(33-N))/32
            q=bridgept(d,4.82*s);x,h,z=q
            rod(q,(x,h+.32,z),.358,(118,111,93),n=9)
            rod((x,h+.32,z),(x,h+3.73,z),.239,bronze,22,n=16,end=.204)
            rod((x,h+3.73,z),(x,h+3.87,z),.212,(255,226,151),8,9)
            rod((x,h+3.87,z),(x,h+4.02,z),.215,(170,136,79),n=9)
            a=bridgept(d,4.82*s-s*.233,1.08);b=bridgept(d,4.82*s-s*.233,2.48)
            quad(add(a,(tx,0,tz),-.11),add(a,(tx,0,tz),.11),add(b,(tx,0,tz),.11),add(b,(tx,0,tz),-.11),light,19,[(0,0),(1,0),(1,1),(0,1)])

    def striprings(p,q,c,m=0):
        for a,b,u,v in zip(p,p[1:],q,q[1:]):
            quad(a,b,v,u,c,m)
    def ellipse(x,y,z,rx,rz,n=64):
        return [(x+rx*cos(TAU*i/n),y,z+rz*sin(TAU*i/n)) for i in range(n+1)]
    # Building material high bits are the data lineage, switchable with B.
    offices=[(98,134,153),(100,143,159),(128,142,149),(157,160,153),(87,121,136),(134,154,168),(101,133,147),(138,160,165),(115,130,149)]
    homes=[(222,214,193),(184,183,174),(207,203,191),(224,209,182),(203,193,169),(189,199,195)]
    # Public facing envelopes are interpretive meshes registered to the
    # footprints. Local metre dimensions refer to the ground plane.
    def smoothshell(fn,mat,n=60,nv=30,first=-pi/2,last=pi/2,tint=(231,234,230)):
        # Interpolate vertex irradiance across a parameterised double-curved shell.
        oldrow=None
        for j in range(nv+1):
            v=first+(last-first)*j/nv
            row=[]
            for i in range(n+1):
                a=i*TAU/n-pi
                pt=fn(a,v)
                t=min(pi*.5-.001,max(-pi*.5+.001,v))
                da=add(fn(a+.002,t),fn(a-.002,t),-1)
                dv=add(fn(a,t+.002),fn(a,t-.002),-1)
                nx,ny,nz=unit(cross(dv,da))
                d=max(-.44,ny*.72-.45*nx-.48*nz)
                g=.787+.222*d+.054*ny-.048*max(0.,1.-pt[1]/17.)
                rgb=tone(tint,g)
                rgb=(max(0,rgb[0]-int(16*max(0,-d))),rgb[1],min(255,rgb[2]+int(11*max(0,-d))))
                row.append(pack(*pt,*rgb,mat,born,until,a,v))
                if i and j:
                    u,o,w,l=oldrow[i-1],oldrow[i],row[i],row[i-1]
                    buf.extend(u+o+w+u+w+l)
            oldrow=row
    def peb(x,y,z,a,h,b,mat,ax=0,az=0,tilt=0,lean=0,n=40,nv=18,tint=(234,234,231)):
        def fn(u,v):
            p=cos(u)*cos(v);q=sin(u)*cos(v);r=sin(v)
            dx=a*p*(1-.16*q+.04*r)+ax*r
            dz=b*q+az*r
            return x+dx*cos(tilt)-dz*sin(tilt),y+h*r+lean*p,z+dx*sin(tilt)+dz*cos(tilt)
        smoothshell(fn,mat,n,nv,tint=tint)
    def plate(x,z,rx,rz,y,breadth,col,mat=0,n=64):
        striprings(ellipse(x,y,z,rx,rz,n),ellipse(x,y,z,rx-breadth,rz-breadth,n),col,mat)
    def drum(x,z,rx,rz,y0,y1,col,mat=0,n=64):
        striprings(ellipse(x,y0,z,rx,rz,n),ellipse(x,y1,z,rx,rz,n),col,mat)
    courts=[(470,571,35,33,10.4),(313,611,34.3,30,9.16),(447,522,13.1,12.5,7.6),(385,627,14,12,7.41)]
    def blend(t):
        t=min(1.,max(0.,t));return t*t*(3.-2.*t)
    def levelAt(x,z,soil=False):
        h=2.16
        for X,Z,rx,rz,s in mounds:
            d=((x-X)/rx)**2+((z-Z)/rz)**2
            if d<1:
                q=2.16+s*(1-d)**1.52
                h=max(h,q)+.34*max(0.,1-abs(h-q)/1.36)**2*min(1.,(q-2.16)*.71)
        h+=min(1.,(h-2.16)*.55)*(.17*sin(x*.21+z*.094)+.19*cos(z*.166-x*.027))
        for X,Z,R,S,Y in courts:
            margin=(sqrt(((x-X)/R)**2+((z-Z)/S)**2)-1)*R
            if margin<25.:
                if soil and margin<.68:return 1.95
                h+=blend((24-max(0,margin-2))/24)*max(0.,Y+.125-h)
        # At the bay end the pool is a little below the perimeter paving.
        pool=((x-366.)/23.3)**2+((z-513.)/24.)**2
        if pool<1.84:h+=blend((1.84-pool)/.6)*(2.256-h)
        return h
    sweep=[];paths=[]
    def walk(path,w,col=(210,209,197),mat=3,*,route=False):
        # Build one continuous cross section with a narrow dressed kerb.
        steps=[path[0]]+path+[path[-1]]
        coords=[]
        for a,b,c,d in zip(steps,steps[1:],steps[2:],steps[3:]):
            for i in range(15):
                t=i/15
                pt=tuple(.5*(2*k+(-j+l)*t+(2*j-5*k+4*l-m)*t*t+(-j+3*k-3*l+m)*t*t*t) for j,k,l,m in zip(a,b,c,d))
                coords.append(pt)
        coords.append(path[-1]);sides=[];course=[]
        sweep.extend((x,z,(w*.5+.69)**2) for x,y,z in coords)
        bias=len(paths)*.004
        for i,(x,y,z) in enumerate(coords):
            u=coords[max(0,i-1)];v=coords[min(i+1,len(coords)-1)]
            dx,dz=v[0]-u[0],v[2]-u[2];r=.5*w/max(.01,math.hypot(dx,dz))
            rim=[]
            for s in (-1,0,1):
                X=x+s*dz*r;Z=z-s*dx*r
                H=max(2.34,levelAt(X,Z)+.194)+bias
                rim.append((X,H,Z))
            if sides:
                for i0 in (0,1):
                    quad(sides[i0],sides[i0+1],rim[i0+1],rim[i0],col,mat)
                for s in (0,2):
                    a,b=sides[s],rim[s]
                    quad(a,b,(b[0],2.15,b[2]),(a[0],2.15,a[2]),(165,158,140),0)
                    band(add(a,(0,.019,0)),add(b,(0,.019,0)),.21,(233,231,213),3)
            course.append(rim[1]);sides=rim
        paths.append(course)
        if route:
            for j,p in enumerate(course):
                length=0 if not j else length+dist(p,course[j-1])
                PROMENADE.append((length,*p))

    # North hall. The tall rock has a high shoulder to the west, a tapered
    # prow to the east, and a glazed eye looking out toward the bay.
    life(7)
    def mainstone(u,v):
        p=cos(u)*cos(v);q=sin(u)*cos(v);t=sin(v)
        dx=(17.42+2.92*q)*p+1.8*q-1.92*t
        dz=35.31*q+7.7*t+1.7*p-1.9*t*t
        return 453.4+dx,28.5+26.15*t,580.1+dz
    def brace(u,v):
        p=cos(u)*cos(v);q=sin(u)*cos(v);t=sin(v)
        return (420.8+24.3*p-4.5*t,16.48+12.42*p+7.9*t,583.1+9.78*q-2.3*p)
    def southstone(u,v):
        p=cos(u)*cos(v);q=sin(u)*cos(v);r=sin(v)
        return (322+40.1*p+3.7*q+1.9*r,18.7+11.32*r-1.6*p+1.55*q,628.9+31.87*q+9.5*p+.93*r)
    stone=(232,235,235);lip=(217,217,205);grass=(123,151,82);ash=(191,192,183)
    mounds=[]
    def garden(x,z,rx,rz,h,col):
        mounds.append((x,z,rx,rz,h))
    # Grass roofs, white walkways and public courtyards. Heights of the
    # public realm are approximated, without any concealed interior rooms.
    for v in [(456,568,80,64,7.7,(125,153,76)),(503,563,43,65,5.4,(138,159,77)),
              (464,524,67,33,3.9,grass),(407,606,44,49,6.5,(131,151,67)),
              (311,630,76,53,6.0,(126,148,71)),(261,634,46,47,4.7,grass),
              (304,596,43,31,5.,grass),(376,594,36,43,5.3,(133,153,71)),
              (526,592,33,27,3.7,(119,141,74)),(344,560,80,50,4.55,(127,152,79)),
              (446,526,82,45,4.45,(128,148,79)),(308,583,72,42,3.55,(116,150,73)),
              (376,523,45,47,3.15,(126,147,72)),(467,504,61,33,2.93,(123,143,72)),
              (396,570,49,81,4.55,(119,144,68))]:garden(*v)
    # A single smooth lawn replaces the overlapping conical patches. Shade each
    # vertex from its tangent and interpolate so distant grazing light stays soft.
    ground=[]
    for iz in range(99):
        z=469+iz*2.25
        ground.append([levelAt(201+ix*2.25,z,True) for ix in range(161)])
    prev=[]
    for j in range(1,len(ground)-1):
        z=469+j*2.25;row=[]
        for i in range(1,160):
            x=201+i*2.25;y=ground[j][i]
            a=ground[j][i+1]-ground[j][i-1];b=ground[j+1][i]-ground[j-1][i]
            shade=.945+max(-.24,min(.15,.057*a+.075*b))+.036*sin(.081*z+.129*x)
            row.append(pack(x,y,z,*tone((135,158,87),shade),2,born,until,0,0))
            if j>1 and i>1 and max(y,ground[j][i-1],ground[j-1][i-1],ground[j-1][i])>2.165:
                a,b,c,d=prev[-1+i-1],prev[i-1],row[-1],row[-2]
                buf.extend(a+b+c+a+c+d)
        prev=row

    # Sunken courts. Stone steps join the lower planting beds, the recessed
    # curtain wall is deliberately behind the lip of the public roof.
    for x,z,rx,rz,y in courts:
        disk(x,z,rx,rz,2.36,(188,185,165),3,72)
        for t in range(5):
            rr=rx-2.86-t*.43;ss=rz-2.86-t*.43
            plate(x,z,rr,ss,3.16-t*.165,.47,(204,202,191),3,72)
            drum(x,z,rr-.43,ss-.43,2.95-t*.165,3.16-t*.165,(147,147,139),0,72)
        drum(x,z,rx-1.49,rz-1.49,2.32,y-.49,(74,103,112),15,72)
        plate(x,z,rx+2,rz+2,y+.23,4.1,lip,3,72)
        drum(x,z,rx+2,rz+2,2.18,y+.22,(202,198,178),0,72)
        plate(x,z,rx+1.88,rz+1.88,y+.258,.29,(238,235,225),8,72)
        plate(x,z,rx-1.91,rz-1.91,y+.29,.18,(110,119,112),0,72)
        drum(x,z,rx-2.09,rz-2.09,y-.55,y+.22,(211,211,199),0,72)
        plate(x,z,rx-.87,rz-.87,y-.55,1.25,(130,130,116),0,72)
        plate(x,z,rx-1.57,rz-1.57,y-.59,.12,(235,216,167),8,72)
        if rx<18:
            for u,v,r in [(-.24,-.12,.36),(.14,.26,.26),(.34,-.26,.17)]:
                disk(x+u*rx,z+v*rz,r*rx,r*rz,2.43,(91,127,66),2,32)
                drum(x+u*rx,z+v*rz,r*rx,r*rz,2.34,2.45,(145,141,124),0,32)
        else:
            # Changing heights follow the actual terrain instead of closing
            # the courtyard with a flat disc at roof height.
            disk(x,z,rx-5,rz-5,2.397,(198,192,171),3,72)
        for t in range(0,72,2 if rx<18 else 1):
            u=t*TAU/72
            a=x+(rx-1.64)*cos(u);b=z+(rz-1.64)*sin(u)
            rod((a,2.42,b),(a,y-.58,b),.087,(155,158,145),0,4)
        for k in range(72):
            a=k*TAU/72;t=(k+1)*TAU/72
            def R(u,h,d):return (x+(rx+d)*cos(u),y+h,z+(rz+d)*sin(u))
            if k%8 not in (2,3) or rx<18:
                rod(R(a,.25,-1.9),R(a,1.21,-1.9),.043,(136,147,137),0,3)
                rod(R(a,1.21,-1.9),R(t,1.21,-1.9),.054,(233,227,220),0,3)
            rod(R(a,-.64,-1.89),R(a,.22,-1.89),.066,(170,164,146),0,3)

    walk([(223,2,677),(253,4,654),(271,6,639),(280,8,614),(302,9,582),(336,9,589),(350,9,617),(370,8,627),(400,7,618),(433,10,588)],3.65)
    walk([(536,2,573),(505,10,571),(492,10,544),(470,10,538),(457,6,535),(444,6,535),(434,6,528),(424,5,550),(399,5,562),(374,3,551)],3.34)
    walk([(555,2,601),(523,5,615),(491,10,598),(472,10,604),(442,10,594),(412,6,608)],3.5)
    walk([(278,9,622),(269,5,590),(272,4,563),(296,2,535),(321,4,578),(348,6,597),(363,7,600),(392,7,596),(435,10,570)],3.2)
    walk([(365,2,476),(341,2,501),(341,3,527),(362,4,544),(375,7,590),(366,7,621),(370,7,637),(386,2,662)],5.4)
    walk([(299,2,528),(316,2,545),(334,2,553),(352,2,557),(378,2,544),(397,3,521)],3.39)
    disk(367,422,42,40,2.31,(188,183,168),3,72)
    disk(367,422,29,27.2,2.38,(127,156,74),2,60)
    plate(367,422,36,34,2.4,.4,lip)
    walk([(367,2,454),(365,2,466),(365,2,484)],10.9)
    walk([(365,2,476),(349,2,488),(324,2,511),(300,2,526),(284,4,581),(278,9,607),(280,9,622)],3.14)
    walk([(536,2,568),(530,2,536),(515,3,508),(482,3,495),(463,3,506),(448,7,509)],3.39)
    # Wide curved route from the bay to the terrace. Keep to the outside
    # of the small light well, then reach the space between the galleries.
    walk([(367,2,454),(365,2,476),(384,2,489),(393,2,504),(397,2,520),(402,2,534),(415,4,544),(426,7,548),(435,9,545.4)],4.65,route=True)
    # Shallow reflecting basin, stone coping and seating. Surface is procedural,
    # independent from the deep water and its separate, true planar reflection.
    for j in range(4):
        R=25.5-j*.76;S=26.6-j*.76;H=2.552-j*.043
        plate(366,513,R,S,H,.81,(213-j*7,209-j*6,192-j*4),3,88)
        drum(366,513,R,S,2.22,H,(173,165,149),0,88)
    disk(366,513,22.57,23.66,2.393,(96,146,142),14,88)
    r=rng.uniform
    # Two gently lit entries at the city side, with an inset glass front.
    for X,Z,d in [(358,633,-1),(407,629,1)]:
        for j in range(14):
            t=(j-6.5)*1.38;x=X+t;z=Z-abs(t)*.115
            y=levelAt(x,z)
            if y<4.45:continue
            block(x,z,1.43,1.6,2.2,y-2.22,(75,104,111),15)
            block(x,z+.69,1.44,.35,y-.22,.24,(225,213,169),8)
    # White granite and three linked roof volumes in the north group.
    smoothshell(mainstone,124,112,62)
    def skylight(fn,north):
        centre=unit((.233,.813,-.554))
        across=unit((-centre[2],0,centre[0]));up=cross(across,centre)
        def pt(angle,rise,radius):
            if north:
                h=.371*cos(angle)*radius;k=.427*sin(angle)*radius
                x,y,z=add(add(tuple(i*sqrt(1-h*h-k*k) for i in centre),across,h),up,k)
            else:
                x=cos(angle)*radius/2.28-.20;z=sin(angle)*radius/3.42-.477
                y=sqrt(max(.0001,1-x*x-z*z))
            a=atan2(z,x);b=atan2(y,math.hypot(x,z))
            return add(fn(a,b),(x,y,z),rise)
        # Raised metal frame and outer stone reveal. Profiles are illustrative.
        for s,t,r,u,c,mat in [(-.11,.22,1.008,1.008,(152,167,169),0),
                             (.22,.25,1.008,.987,(218,224,220),0),
                             (.25,-.08,.987,.987,(44,64,70),0),
                             (.15,.16,1.010,1.017,(225,216,194),8)]:
            l=[pt(a*TAU/96,s,r) for a in range(97)]
            h=[pt(a*TAU/96,t,u) for a in range(97)]
            striprings(l,h,c,mat)
    skylight(mainstone,True)
    skylight(southstone,False)
    smoothshell(brace,41,46,22)
    peb(496.8,9.1,536,18.9,10.3,16.68,55,1.32,1.02,.41,-2.34,44,20)
    # South complex, above the entrance court, with a supporting stone and
    # a smaller perforated viewing volume perched on the broad shell.
    smoothshell(southstone,63,104,50)
    peb(246.9,8.41,630.3,18.7,10.6,17.3,55,1.39,1.73,-.3,1.23,48,21)
    peb(294.6,9.15,608.1,7.1,10.4,7.6,41,-.79,-.2,0,-.6,32,16)
    peb(301.8,29.5,610.6,11.25,4.56,9.55,55,1.4,-.45,-.06,.18,48,18)
    peb(345.4,9.55,647.6,13.5,9.55,11.7,41,0,0,.5,0,30,15)
    # Entry canopy and the recessed curtain wall at plaza level.
    for i in range(37):
        t=i/36;u=pi*(.2+.57*t)
        p=(319+33*cos(u),3.2,623-26*sin(u));q=(p[0],10.8,p[2])
        if i:quad(last0,last1,q,p,(76,101,112),15)
        rod(p,q,.111,lip,0,4)
        last0,last1=p,q
    # Clusters between the curved paths and the surrounding streets.
    orchard=random.Random(30923)
    def plazaTree(x,z,height=5.5):
        if any((x-i)**2+(z-k)**2<r2 for i,k,r2 in sweep):return
        floor=levelAt(x,z)
        if any((x-X)**2/(R+5)**2+(z-Z)**2/(S+5)**2<1 for X,Z,R,S in
               [(470,571,35,33),(313,611,34.3,30),(447,522,13.1,12.5),(385,627,14,12)]):return
        h=height*orchard.uniform(.71,1.23);s=h*orchard.uniform(.295,.447)
        green=orchard.choice([(86,130,82),(99,143,70),(103,137,82),(79,118,66),(127,146,72),(90,134,77),(97,128,66)])
        rod((x,2.15,z),(x,floor+.78*h,z),.095,(99,75,54),0,4,.067)
        shadow=s*.84
        quad((x-shadow,floor+.053,z-shadow),(x+shadow,floor+.053,z-shadow),(x+shadow,floor+.053,z+shadow),(x-shadow,floor+.053,z+shadow),(71,97,58),30,[(-1,-1),(1,-1),(1,1),(-1,1)])
        for u,y,v,k in [(0,.67*h,0,1.),(.52*s,.61*h,-.21*s,.83)]:
            pt=x+u,y+floor,z+v
            a=s*k;b=h*.41*k
            quad(pt,pt,pt,pt,green,21,[(-a,-b),(a,-b),(a,b),(-a,b)])
    for A,B,n in [((252,557),(311,497),15),((334,481),(302,495),9),((396,471),(462,471),15),((479,476),(530,495),11),((548,525),(547,589),10),((493,634),(406,659),17),((329,684),(246,684),16)]:
        for j in range(n):
            t=(j+orchard.random()*.52)/n
            x=A[0]+t*(B[0]-A[0])+orchard.uniform(-3.4,3.4);z=A[1]+t*(B[1]-A[1])+orchard.uniform(-3.4,3.4)
            plazaTree(x,z,6.2)
    for u,v in [(447,486),(467,490),(394,524),(330,572),(273,565),(510,516),(302,526),(410,534),(317,513),(275,577)]:
        for j in range(4):plazaTree(u+orchard.uniform(-4.2,4.2),v+orchard.uniform(-3.1,3.1),orchard.uniform(2.,4.8))

    # Low light posts and timber seating around the public decks. A scale cue,
    # not a surveyed inventory of the furnishings.
    for X,Z,A,B,Y in [(470,571,35,33,10.67),(313,611,34.3,30,9.43),
                       (367,422,36.85,34.85,2.43),(447,522,13,12.5,7.87)]:
        for j in range(28 if A>25 else 14):
            ang=TAU*(j+.5)/(28 if A>25 else 14)
            u=X+(A+1.12)*cos(ang);v=Z+(B+1.12)*sin(ang)
            rod((u,Y-.14,v),(u,Y+.68,v),.084,(53,70,71),0,5)
            rod((u,Y+.60,v),(u,Y+.735,v),.089,(245,229,178),8,5)
            if j%4!=1:continue
            for side in (-.67,.67):
                xx=u+side*cos(ang)-1.71*sin(ang)
                zz=v+side*sin(ang)+1.71*cos(ang)
                rod((xx,Y-.06,zz),(xx,Y+.391,zz),.098,(77,84,79),0,4)
            for side in (-.16,0.,.16):
                xx=u-1.71*sin(ang)+side*cos(ang)
                zz=v+1.71*cos(ang)+side*sin(ang)
                rod((xx+.95*cos(ang),Y+.435,zz+.95*sin(ang)),
                    (xx-.95*cos(ang),Y+.435,zz-.95*sin(ang)),.089,(177,121,83),0,4)
    # A few scale figures on known open paths. Positions are illustrative.
    rr=random.Random(3516)
    for x,z,rx,rz,y in [(470,571,35,33,10.74),(313,611,34.3,30,9.51),(367,422,34,32,2.45),(447,522,13,12.5,7.88)]:
        for j in range(12):
            a=rr.uniform(0,TAU);u=x+(rx+rr.uniform(-.94,.92))*cos(a);v=z+rz*sin(a)
            h=rr.uniform(1.54,1.87);c=rr.choice([(58,85,104),(238,219,178),(198,88,59),(44,61,71),(227,233,216)])
            for s in (-1,1):rod((u+s*.105,y,v+s*.09),(u+s*.06,y+h*.48,v),.069,(54,63,70),n=3)
            rod((u,y+h*.44,v),(u,y+h*.88,v),.165,c,0,5,.202)
            rod((u,y+h*.87,v),(u,y+h,v),.123,(87,68,54),0,5,.104)
    # Shenzhen China Steel Structure Museum. A triangulated glass hemisphere
    # marks the entrance to the underground exhibitions.
    life(5)
    x,z=61.4,1147.6
    disk(x,z,20.3,20.,2.38,(117,131,130),3,64)
    disk(x,z,16.4,16.3,2.44,(50,101,120),3,64)
    plate(x,z,20.4,20.1,2.49,.23,lip,8)
    plate(x,z,17,17,2.48,.55,(201,209,204))
    for i in range(16):
        a=i*TAU/16
        band((x+16*cos(a),2.51,z+16*sin(a)),(x+20*cos(a),2.51,z+20*sin(a)),.065,(103,111,102))
    def dome(i,j):
        a=(i+.5*j)*TAU/26;b=j*pi/18
        return (x+10.35*cos(b)*cos(a),2.42+10.35*sin(b),z+10.35*cos(b)*sin(a))
    for j in range(9):
        for i in range(26):
            a,b,c,d=dome(i,j),dome(i+1,j),dome(i,j+1),dome(i+1,j+1)
            col=tone((90,149,183),.89+.1*j/8+.21*sin(i*.28)+rr.uniform(-.064,.064))
            tri(a,b,c,col,42);tri(b,c,d,tone(col,1.08),42)
            for l,o in [(a,b),(c,a),(c,b)]:
                if dist(l,o)>.001:rod(l,o,.078,(44,66,75),0,3)
    block(x,1136.2,6.54,4.1,2.51,3.06,(51,77,91),15)
    block(x,1135.8,6.86,4.9,5.6,.3,(140,152,159))
    plane(x,1130.5,6.74,9.4,2.55,(179,177,162),3)
    # Silver wrapping and glass oculus of Shenzhen Poly Theatre.
    life(3)
    def theater(u,v):
        p=cos(u)*cos(v);q=sin(u)*cos(v);t=sin(v)
        return (875.5+37.85*p+5.3*q+2*t,3.5+34.43*t-1.34*q,1237.7+61.1*q+4.*t-4.3*p)
    smoothshell(theater,103,72,28,-.049,pi/2,(189,199,210))
    for i in range(32):
        u=i*TAU/32
        a=theater(u,-.01);b=theater(u,.16)
        rod(a,b,.149,(158,172,171),0,3)

    # Lakeside reading pavilion. The horizontal bands and covered walk wrap
    # the mapped perimeter. Two levels, overhang and roof garden are inferred.
    life(5)
    pavilion=next(t[-1] for t in ATLAS['build'] if t[0]==571169618)
    mid=centre(pavilion)
    qforms=lambda s:around(pavilion,*mid,s)
    base=qforms(.85);upper=qforms(.897)
    for outline,y,h in [(base,2.32,4.42),(upper,7.03,4.47)]:
        for (ax,az),(bx,bz) in edges(outline):
            length=math.hypot(bx-ax,bz-az)
            if length<.01:continue
            ux=(bx-ax)/length;uz=(bz-az)/length
            qu=((0.,0.),(length/1.8,0.),(length/1.8,1.),(0.,1.))
            quad((ax,y,az),(bx,y,bz),(bx,y+h,bz),(ax,y+h,az),(77,107,117),36,qu)
            n=max(1,round(length/4.6))
            for k in range(n):
                x=ax+(bx-ax)*k/n;z=az+(bz-az)*k/n
                rod((x,y,z),(x,y+h,z),.127,(213,217,203),32,4)
    wall(qforms(1.015),2.11,2.44,(159,156,148),32)
    shape(qforms(1.015),2.45,(201,196,174),35)
    for y,s,h in [(6.73,.97,.44),(11.3,1.04,.78)]:
        wall(qforms(s),y-.23,y,(104,90,78),32)
        wall(qforms(s),y,y+h,(244,241,232),32)
        shape(qforms(s),y+h,(228,228,214),35)
    shape(qforms(.72),12.13,(101,141,74),34)
    for a,b in edges(qforms(.955)):
        for f in (.17,.5,.83):
            x=a[0]+(b[0]-a[0])*f;z=a[1]+(b[1]-a[1])*f
            rod((x,2.35,z),(x,11.52,z),.24,(233,227,212),32,6)

    for key,yr,src,kind,H,H0,floors,p in ATLAS['build']:
        x,z=centre(p);life(yr)
        lineage=(src+1)*32
        if kind==3 or key in [586623958,736645110,235150407,571169618]:continue
        y0=2.02+H0;y1=2.11+H
        if y1<=y0:continue
        glass=kind!=1
        mat=4 if glass else 6
        col=pick(offices if glass else homes)
        if H<20 and kind!=2:col=pick(homes)
        if kind==2:col=(133,158,162)
        n=max(1,floors or round(H/(4.25 if glass else 3.18)))
        if H0<1. and H>27:
            wall(around(p,x,z,1.022),2.12,3.86,(83,99,103),lineage)
        for (i,j),(u,v) in edges(p):
            dx=u-i;dz=v-j;L=math.hypot(dx,dz)
            if L<.01:continue
            f=.945+.12*(dx*.63+dz*.77)/L
            panels=max(1,round(L/(1.68 if glass else 3.43)))
            uv=[(0,n*H0/H),(panels,n*H0/H),(panels,n),(0,n)]
            quad((i,y0,j),(u,y0,v),(u,y1,v),(i,y1,j),tone(col,f),lineage+mat,uv)
            if H>75 or kind==2:
                quad((i,y1,j),(u,y1,v),(u,y1+.68,v),(i,y1+.68,j),tone((177,189,186),f),lineage+(8 if key%4==1 else 0))
        shape(p,y1,tone((173,181,180)if glass else (195,182,162),r(.82,1.13)),lineage+3)
        if H>72 and not H0 and key not in (529272469,571169591):
            # Irregular volumes use a low central plant enclosure, inside the roof.
            if sum((b>z)!=(d>z) and x<a+(z-b)/(d-b)*(c-a)for (a,b),(c,d) in edges(p))%2:
                block(x,z,8.3,7.1,y1,2.65,(134,147,149),lineage)
                for q in (-2,2):block(x+q,z,2.8,4,y1+2.64,.49,(111,121,122),lineage)
        if kind==2:
            cap=around(p,x,z,1.085);shape(cap,y1+.87,(215,204,175),32)
            wall(cap,y1-.25,y1+.86,(170,143,111),32)
        if key==571169591:
            life(5,6.35);wall(p,2.25,H*.88,(116,137,144),32+15)
            crane(x+11,z-13,H*.89+12,.73)
    # Landscaped plaza and cultural venues. Five mapped roof footprints.
    life(7)
    for a,b in zip(W[1441599159],W[1441599159][1:]):
        if dist(a,b)>5:band((a[0],2.19,a[1]),(b[0],2.19,b[1]),1.9,(219,211,186))
    # Shenzhen Bay Sports Center. Stadium and the north-south row of halls
    # determine the ends and aperture of a continuous triangulated skin.
    life(4)
    cx,cz=centre(W[665408867])
    cz-=12.
    disk(cx,cz,110,87,2.41,(165,87,69),0,60)
    disk(cx,cz,88,63,2.49,(82,132,78),0,60)
    for i in range(12):plane(cx+(i-5.5)*8.8,cz,8.8,68,2.6,(79,139,76)if i%2 else (94,149,86))
    chalk=(228,230,209)
    for i in (-1,1):
        plane(cx+i*52.8,cz,.45,68,2.68,chalk)
        plane(cx,cz+i*34,105.6,.45,2.68,chalk)
    plane(cx,cz,.39,68,2.68,chalk)
    for j in range(12):
        a=ellipse(cx,2.66+1.64*j,cz,80+2.62*j,53+j*2.68)
        b=ellipse(cx,4.3+1.64*j,cz,82.62+2.62*j,55.68+j*2.68)
        striprings(a,b,(122,172,182) if j%4 else (209,218,209))
    for bld in [665408865,665408866]:
        p=W[bld];x,z=centre(p)
        wall(around(p,x,z,.88),2.1,17,(108,144,157),47)
    def roof(u,f):
        a=TAU*u
        x=1011+142*cos(a)+18*sin(a);z=115+268*sin(a)
        d=(.5-.5*sin(a))
        h=8.9+3.1*cos(3*a)+f*(25+11*d)+sin(pi*f)*(18.-6*d)
        return (x+(cx+87*cos(a)-x)*f,h,z+(cz+64*sin(a)-z)*f)
    for j in range(16):
        for i in range(96):
            uv=((i,j),(i+1,j),(i+1,j+1),(i,j+1))
            a,b,c,d=[roof(l/96,h/16)for l,h in uv]
            nrm=unit(cross(add(a,b,-1),add(d,a,-1)))
            f=.89+.13*nrm[0]-.13*nrm[2]+.042*sin(pi*j/16)
            quad(a,b,c,d,tone((220,227,225),f),12,[(l*1.53,h*1.83)for l,h in uv])
            if j==0:
                rod((a[0],2.04,a[2]),a,.48,(199,199,183),n=3)
                quad(a,b,(b[0],2.1,b[2]),(a[0],2.1,a[2]),(72,104,113),15)
            if j==15:rod(c,d,.84,(233,231,215),8,3)
    # China Resources Tower centre and 73 m base from way 529272473.
    # 392.5 m architectural height, 56 meridians, diagrid crown converging to 28.
    cx,cz=centre(W[529272473]);height=392.5
    life(4,5.38)
    disk(cx,cz,47,47,2.29,(128,114,96),3,40)
    block(cx,cz,29,31,2.3,10,(156,153,143))
    crane(cx-24,cz,63,1.18);crane(cx+23,cz-23,46,.9,-1)
    def bamboo(i,f,off=0):
        a=i*TAU/56.
        # Convex base polynomials, explicit stations at the tapered crown.
        R=36.58+11.5*f-13.8*f*f-23.7*f**4.4
        if f>.965:R=(36.58+11.5*.965-13.8*.965**2-23.7*.965**4.4)*(1-f)/.035+1.22*max(0,(f-.965)/.035)
        return (cx+cos(a)*(R+off),2.16+height*f,cz+sin(a)*(R+off))
    life(5);disk(cx,cz,47,47,2.3,(189,192,178),3,56)
    stages=[0,.04,.11,.24,.38,.52,.64,.73,.80,.85,.885,.92,.947,.965,.98,.991,1.]
    for j,(fl,fh) in enumerate(zip(stages,stages[1:])):
        for i in range(56):
            pts=[bamboo(i,fl),bamboo(i+1,fl),bamboo(i+1,fh),bamboo(i,fh)]
            uv=[(i*3,fl*66),((i+1)*3,fl*66),((i+1)*3,fh*66),(i*3,fh*66)]
            life(5 if fh<.73 else 6)
            quad(*pts,(114,158,176),101,uv)
            if fh>=.73:
                life(5,6.18);quad(*pts,(144,154,151),111,uv)
            life(5)
            if fh<=.885 or i%2==0:
                a=.078 if fl<.8 else .112
                quad(bamboo(i-a,fl,.31),bamboo(i+a,fl,.31),bamboo(i+a,fh,.31),bamboo(i-a,fh,.31),(176,193,196),96+29)
            if fl>=.85 and i%2==0:
                for s in (-1,1):
                    d0=i+s*(fl-.85)*17;d1=i+s*(fh-.85)*17
                    quad(bamboo(d0-.11,fl,.47),bamboo(d0+.11,fl,.47),bamboo(d1+.11,fh,.47),bamboo(d1-.11,fh,.47),(201,211,213),96+29)
    for i in range(0,56,2):
        for s in (-1,1):rod(bamboo(i,0,.68),bamboo(i+2*s,.113,.52),.73,(211,207,187),96,4,.34)
    life(6);rod((cx,392.1,cz),(cx,394.66,cz),1.45,(242,231,213),104,10,1.26)
    life(5,6.32)
    crane(cx+5,cz-4,405,.62,-1)
    crane(cx-9,cz+2,398,.53,1)
    def sailTower():
        # Sail Tower. The tapering cage surrounds the exterior stair and
        # terminates in an oblique hoop, rising past the viewing platform.
        life(3)
        x,z=centre(W[562534106])
        disk(x,z,8.8,8.73,2.36,(196,192,174),3,44)
        disk(x,z,4.1,4.06,2.41,(221,220,206),3,44)
        white=(238,236,229);steel=(136,154,166)
        rod((x,2.39,z),(x,21.52,z),1.12,white,32,24,1.22)
        def spiral(t,r,h):
            return x+r*cos(t),h,z+r*sin(t)
        def hoop(t,offset=0):
            a=cos(t+.085)
            return spiral(t,4.52+.58*a+offset,21.9+3.54*a)
        for i in range(34):
            u,v=i*TAU/34,(i+1)*TAU/34
            a,b=hoop(u),hoop(v)
            rod(spiral(u,2.59,2.4),a,.078,steel,32,4)
            rod(a,b,.119,(93,110,117),32,4)
            if i%2==0:rod(spiral(u,2.24,2.4),spiral(u,3.73,20.92),.065,white,32,4)
        for j in range(98):
            a=-1.74+TAU*3.59*j/98;b=-1.74+TAU*3.59*(j+1)/98
            y=2.42+18.15*j/98;r=2.41+j/96*.94
            quad(spiral(a,1.1,y),spiral(b,1.1,y),spiral(b,r,y),spiral(a,r,y),white,32)
            quad(spiral(a,1.12,y-.182),spiral(a,r,y-.182),spiral(a,r,y),spiral(a,1.12,y),white,32)
            quad(spiral(a,r,y-.33),spiral(b,r+.01,y-.146),spiral(b,r+.01,y+.20),spiral(a,r,y+.016),white,32)
            rod(spiral(a,r,y+.02),spiral(a,r,y+1.05),.027,(94,120,134),32,3)
            rod(spiral(a,r,y+1.05),spiral(b,r+.01,y+1.235),.054,white,32,4)
        for j,y in enumerate((2.63,6.8,11.4,15.84)):
            r=2.68+j*.398
            plate(x,z,r,r,y,.143,steel,32,40)
            drum(x,z,r,r,y-.062,y+.075,(115,133,141),32,40)
        disk(x,z,3.72,3.72,20.71,(224,218,197),35,48)
        drum(x,z,3.74,3.74,19.82,20.76,white,32,48)
        plate(x,z,3.75,3.75,19.8,2.57,(164,164,153),32,48)
        for i in range(36):
            a,b=TAU*i/36,TAU*(i+1)/36
            rod(spiral(a,3.7,20.73),spiral(a,3.7,21.94),.048,(89,125,143),32,3)
            for h in [20.86,21.91]:
                rod(spiral(a,3.7,h),spiral(b,3.7,h),.048,(193,208,210),8 if h>21 else 32,3)

    # Lift the original steelwork and set it on a slightly raised fan of steps.
    startTower=len(buf);sailTower()
    scalar=struct.Struct('<f')
    for j in range(startTower+4,len(buf),32):
        scalar.pack_into(buf,j,scalar.unpack_from(buf,j)[0]+.913)
    life(3)
    x,z=centre(W[562534106])
    for j in range(7):
        R=8.75+j*.96;H=3.28-j*.154
        plate(x,z,R+.96,R+.96,H,1.02,(210,207,193),3,52)
        drum(x,z,R+.96,R+.96,H-.166,H,(141,139,127),0,52)
        if j%3==0:plate(x,z,R+.96,R+.96,H+.012,.064,(240,227,191),8,52)
    life(2,3.4)
    for i in range(5):
        x=100+198*i;z=-22-.09*x
        crane(x,z,19+r(0,12),.61,pick((-1,1)))
        for j in range(4):block(x+r(-35,35),z+r(-18,0),9.,3.3,1.93,2.86,pick([(161,97,49),(98,133,138),(216,199,151)]))
    # Period illustrations, not observed vehicle positions.
    life(3,4)
    for i in range(19):
        x=223+248*cos(i*TAU/19);z=222+117*sin(i*TAU/19)
        rod((x,.04,z),(x,1.5,z),1.4,(243,133,45),0,6,.2)
    for x,z,s,col in [(79,171,1,(220,71,39)),(145,210,1,(245,190,42)),(368,253,-1,(30,108,151))]:
        for q in (-1,1):
            band((x-1.5*s,.076,z+1.*q),(x-19*s,.077,z+4.53*q),.65,(207,227,220))
            block(x,z+q*1.1,5.7,.55,.12,.43,col)
            tri((x+2.82*s,.17,z+q*1.35),(x+2.82*s,.65,z+q*.67),(x+s*4.01,.28,z+q*1.),col)
        block(x-.21*s,z,4.83,1.9,.43,.39,(245,236,219))
        block(x+.04,z,1.78,.88,.8,.59,(52,76,88))
        block(x-2.46*s,z,1.,.79,.38,1.14,col)
    # Coast and park trees are habitat infill restricted by OSM water, paths,
    # building footprints and squares. Individual locations are illustrative.
    palette=[(80,121,73),(82,123,82),(119,145,73),(95,131,64),(51,102,72),(117,145,83),(52,94,67),(69,110,74),(87,133,93),(105,136,74)]
    for x,z,h,yr,islet in ATLAS['plants']:
        life(yr)
        if yr>=5 and 215<x<543 and 475<z<677 and (z>511 or abs(x-366)<23):continue
        if yr>=5 and 321<x<408 and 383<z<468:continue
        if 179<x<219 and 438<z<455:continue
        if 42<x<84 and 1123<z<1169:continue
        if not islet and yr==5 and sin(x*.031+z*.022)>.812 and int(x*77+z*51)%5!=0:continue
        y=.76 if islet else 2.1
        s=r(.30,.49)*h
        col=tone(pick(palette),r(.90,1.2))
        if yr>=5 and sin(x*.06+z*.035)>.88 and r(0,1)<.105:col=pick([(208,111,108),(227,144,149),(184,77,92)])
        # Horizontally camera-facing cutouts, real independent trunks and contact shadows.
        if h>4. and abs(x-170)<628 and abs(z-223)<660:
            quad((x-.21,y,z-.13),(x+.21,y,z+.13),(x+.09,y+.64*h,z+.06),(x-.09,y+.64*h,z-.06),(91,78,54))
            v=s*.96
            quad((x-v,y+.023,z-v),(x+v,y+.023,z-v),(x+v,y+.023,z+v),(x-v,y+.023,z+v),(75,101,63),30,[(-1,-1),(1,-1),(1,1),(-1,1)])
        def leaf(x,y,z,s,h,col):
            quad((x,y,z),(x,y,z),(x,y,z),(x,y,z),col,21,[(-s,-h),(s,-h),(s,h),(-s,h)])
        factor=.89+.18*sin(x*.43+z*.117)
        leaf(x,y+.70*h,z,s*1.07,.36*h*factor,col)
        if h>6.5 and -130<x<580 and -200<z<713:
            leaf(x-.67*s,y+.593*h,z+.39*s,s*.75,.221*h,tone(col,.89))
            if x<391:leaf(x+s*.41,y+.84*h,z-.03*s,s*.68,.245*h,tone(col,1.09))
        if yr>=5 and not islet and r(0,1)<.44:leaf(x+s*.62,y+.54*h,z-s*.4,s*.8,.27*h,tone(col,.92))
    life(5)
    for k in [537564665,537568300,571169638]:
        p=next((p for key,_,_,_,_,_,p in ATLAS['roads']if key==k),[])
        for x,z in p[1::5]:
            rod((x+5,2.21,z),(x+5,6.48,z),.085,(95,104,102))
            rod((x+5,6.31,z),(x+5,6.65,z),.245,(241,231,191),8,6)

    # District planting and low park furniture. This is illustrative infill;
    # it changes no mapped building geometry, dates or height classifications.
    grove=random.Random(3671)
    def canopy(x,y,z,width,height,col):
        p=(x,y,z)
        quad(p,p,p,p,col,21,[(-width,-height),(width,-height),(width,height),(-width,height)])
    def tree5(x,y,z,h,species=0):
        t=grove.uniform(-.48,.48)
        wood=(111,91,69)
        if species==1:
            # Ringed palm trunk and two staggered fans of drooping leaflets.
            mid=(x+t*.37,y+h*.58,z+.24)
            top=(x+t,y+h,z-.16)
            rod((x,y-.19,z),mid,.194,wood,0,5,.127)
            rod(mid,top,.127,(119,120,76),0,5,.165)
            for k in range(13):
                a=k*2.399+1.8*t
                length=h*grove.uniform(.27,.41)
                tilt=.5+.58*(k%4)/3
                col=grove.choice([(54,97,49),(88,119,53),(89,133,72),(100,135,50),(120,143,65)])
                def tip(u,d=0):
                    l=length*u
                    return top[0]+cos(a)*l-sin(a)*d,top[1]+l*(tilt-1.03*u)-abs(d)*.62,top[2]+sin(a)*l+cos(a)*d
                for j in range(5):
                    a0=j*.2;a1=(j+1)*.2
                    for s in (-1,1):
                        W=length*(.057 if k%3==0 else .095)*s
                        quad(tip(a0),tip(a1),tip(a1-.015,W*sin(pi*a1)),tip(a0,W*sin(pi*a0)),tone(col,1.+.123*s))
            return
        col=grove.choice([(65,111,60),(74,122,73),(109,133,63),(54,98,62),(85,126,69)])
        fork=(x+.13*t,y+.33*h,z+.07)
        rod((x,y-.26,z),fork,h*.037,wood,0,6,h*.022)
        for j in range(5):
            a=j*2.39+t
            w=h*grove.uniform(.19,.34)
            elbow=(x+.52*w*cos(a),y+.47*h,z+.59*w*sin(a))
            end=(x+w*cos(a),y+grove.uniform(.57,.73)*h,z+w*sin(a))
            rod(fork,elbow,h*.018,wood,0,4,h*.012)
            rod(elbow,end,h*.012,wood,0,3,h*.006)
            canopy(end[0],end[1],end[2],h*.311,h*.214,tone(col,grove.uniform(.88,1.15)))
        canopy(x,y+.82*h,z,h*.43,h*.23,tone(col,1.12))
    def hedge(a,b,w,flowers=False):
        x,y,z=a;X,Y,Z=b;distH=dist(a,b)
        n=max(3,int(distH/(.53*w)))
        for k in range(n):
            u=k/n;h=w*grove.uniform(.72,1.18)
            px=x+(X-x)*u+grove.uniform(-.21,.21);pz=z+(Z-z)*u+grove.uniform(-.21,.21)
            py=y+(Y-y)*u
            green=grove.choice([(97,133,57),(72,111,62),(124,147,63),(104,136,72),(93,122,52),(87,125,65)])
            canopy(px,py+.37*h,pz,h*.72,h*.55,green)
            if flowers and grove.random()<.41:
                canopy(px,py+.76*h,pz-.18*h,h*.36,h*.21,grove.choice([(225,131,132),(229,179,129),(188,72,83),(216,113,139)]))

    # A pocket of tree canopy in the large blocks beyond the museum.
    life(6)
    for x,z in [(261,792),(481,744),(544,731)]:
        for j in range(3):
            X=x+(j-1)*34;Z=z-(j-1)*8.4
            disk(X,Z,16.1,27.,2.076,(107,134,75),2,21)
            for k in range(15):
                t=k*2.399
                L=12.5*grove.random()**.55
                canopy(X+cos(t)*L,5.61+grove.uniform(-.6,3.),Z+sin(t)*L*1.71,
                       grove.uniform(3.6,5.6),grove.uniform(3.14,5.4),grove.choice(palette))
            hedge((X-15,2.08,Z-7),(X+14,2.08,Z-17),1.68)
    # Ficus crowns, palms and mixed low planted borders around the halls.
    life(7)
    for x,z,h,p in [(328,492,8,1),(333,488,10,1),(342,481,9,1),(310,507,7,0),(304,511,6,0),
            (318,514,7.6,1),(309,518,6,1),(285,560,7.4,0),(289,556,8,1),(316,535,8.4,0),
            (261,589,7,1),(247,572,8,0),(262,558,6.7,0),(320,569,6.8,0),(355,570,7.5,0),
            (372,477,7.4,1),(382,475,8.9,1),(391,478,8,1),(399,486,8.1,0),(411,481,6,0),
            (422,487,9,1),(435,485,10,1),(461,480,9,1),(472,482,11,1),(403,503,7,1),
            (406,507,5.1,1),(417,521,7.9,0),(414,526,6.2,0),(390,539,6.1,0),
            (382,564,6.5,0),(388,571,7.1,1),(391,574,6,1),(470,503,6.5,0),
            (484,496,9,1),(498,502,7.7,1),(516,533,7.5,0),(518,529,6.1,0),
            (514,601,7.7,0),(520,614,8,1),(422,612,7.9,0),(415,617,6.8,0),
            (296,659,6.6,0),(376,605,7,0),(342,510,5.5,1)]:
        if any((x-i)**2+(z-k)**2<r2*.81 for i,k,r2 in sweep):continue
        tree5(x,levelAt(x,z,True)-.04,z,h,p)
    for x,z,h in [(444,521,6.6),(451,526,4.6),(382,624,6.9),(389,630,5.2),(488,577,8.5),(478,591,5.6)]:
        tree5(x,2.41,z,h)
    for x,z,X,Z in [(278,548,298,524),(303,505,334,477),(317,544,330,554),
                    (406,483,428,482),(401,491,407,502),(403,509,412,523),
                    (398,530,391,538),(378,556,387,559),(413,515,421,525),
                    (421,554,417,561),(483,505,502,514),(538,550,540,576),
                    (306,664,375,658),(500,627,426,650),(315,560,326,571)]:
        hedge((x,levelAt(x,z)-.06,z),(X,levelAt(X,Z)-.06,Z),1.07,True)
    for pathidx in (4,6,9):
        path=paths[pathidx]
        for i in range(3,len(path)-1,6):
            x,y,z=path[i];u,v,b=path[i+1]
            d=math.hypot(u-x,b-z) or 1.
            off=(2.68 if pathidx==9 else 2.99 if pathidx==4 else 5.74)
            X=x+off*(b-z)/d;Z=z-off*(u-x)/d
            if min((X-h)**2+(Z-k)**2-r for h,k,r in sweep)<-5.65:continue
            H=levelAt(X,Z)
            rod((X,H-.16,Z),(X,H+.62,Z),.073,(65,73,69),0,6)
            rod((X,H+.59,Z),(X,H+.705,Z),.081,(239,226,177),8,7)
    # A restrained waterside barrier, promenades, benches and low hedges.
    life(5)
    def walkRail(poly):
        for (x,z),(u,v) in zip(poly,poly[1:]):
            length=math.hypot(x-u,z-v)
            n=max(1,round(length/2.05))
            for j in range(n+1):
                X=x+j/n*(u-x);Z=z+j/n*(v-z)
                rod((X,2.01,Z),(X,3.27,Z),.041,(98,105,98),0,4)
            for h,r0,color,mat in [(3.29,.056,(197,163,110),0),(3.19,.031,(108,121,117),0),
                                    (2.99,.014,(118,129,126),0),(2.79,.014,(113,126,112),0),
                                    (2.59,.014,(125,133,127),0),(2.4,.019,(125,133,127),0),
                                    (2.217,.032,(223,213,174),8)]:
                rod((x,h,z),(u,h,v),r0,color,mat,4)
    p=next(i for i,(x,z) in enumerate(lake) if abs(x-140.5)<.05 and abs(z-484.6)<.05)
    walkRail(lake[p:p+42])
    for a,b in [(p+2,p+4),(p+5,p+7),(p+10,p+11),(p+20,p+24),(p+24,p+28)]:
        left=lake[a:b+1]
        path=[(x+1.15,z+3.29) for x,z in left]
        ribbon(path,5.83,2.215,(187,178,156),3)
    for x,z,h,palm in [(177,464,9,0),(187,457,8.8,0),(199,454,7,1),(204,456,8.5,1),
                       (194,462,10.1,1),(214,450,5.5,0),(222,446,7,1),(225,444,8.8,1),
                       (231,443,8.1,1),(250,460,10,1),(265,462,11,1),(275,458,10,1),
                       (281,446,7.6,0),(295,419,7,1),(301,415,9.1,1),(294,408,8.3,1),
                       (363,389,8.4,1),(375,397,9.1,1),(345,451,8,0),(340,446,7.2,0),
                       (322,432,7.8,1),(328,440,8.2,1),(394,443,7.6,1),(402,436,9.5,1)]:
        tree5(x,2.11,z,h,palm)
    for x,z,X,Z in [(170,460,200,452.5),(174,462,199,455.8),(206,447,229,440),
                    (204,451,226,446),(215,438,223,436),(243,463,277,458),(277,432,284,417),
                    (194,467,245,454),(287,416,309,392),(335,401,326,426),(346,453,358,458),
                    (383,453,401,437),(136,497,165,490),(300,437,323,457)]:
        hedge((x,2.055,z),(X,2.055,Z),.97,True)
    for x,z in [(190,455.52),(208,443.68),(231,438.85),(269,450.9),(291,423.6)]:
        for s in (-.84,.84):
            X=x+s;Z=z-.255*s
            rod((X,2.01,Z),(X,2.65,Z),.079,(65,74,76),0,5)
            rod((X,2.46,Z+.24),(X,3.12,Z+.41),.052,(75,81,79),0,4)
        for v in range(6):
            h=2.617 if v<4 else 2.823+(v-4)*.176
            Z=z-.204+v*.127 if v<4 else z+.34
            rod((x-1.25,h,Z+.32),(x+1.25,h,Z-.32),.087,(166,117,76),0,4)
    r=rng.uniform
    # City traffic follows the two opposing mapped carriageways west of the park.
    # Neither people nor traffic are archival records.
    people=random.Random(29721)
    life(5)
    for j in range(22):
        v=(j/11)%1;sgn=1 if j<11 else -1
        Z=(693.75 if sgn>0 else 681.3)+people.choice([-3.3,0,3.3])
        t=(v,sgn*people.uniform(.024,.042))
        color=people.choice([(209,218,210),(61,79,86),(169,168,158),(184,76,55),(60,109,134),(230,222,209)])
        for length,depth,y,h,c0,o in [(4.55,1.86,2.51,.69,color,0),(2.68,1.78,3.19,.52,(58,82,95),-.16),
                (2.41,1.79,3.7,.091,color,-.23),(.21,1.57,2.85,.19,(255,236,193),2.19*sgn),
                (.22,1.64,2.92,.22,(213,73,53),-2.2*sgn)]:
            block(410+o,Z,length,depth,y,h,c0,16,vary=t)

    # Low polygon characters built in an anatomical local frame. Weights are
    # assigned per joint so sleeves, wrists and shoes remain attached in motion.
    life(5)
    def person(x,y,z,dx,dz,style=0,phase=0,scale=1.,dog=False):
        moving=bool(phase);mat=18 if moving else 0
        x0,y0,z0=x,y,z
        def pt(v):
            a,b,c=v
            return (x0+scale*(a*dx-c*dz),y0+scale*b,z0+scale*(a*dz+c*dx))
        def limb(p,q,r1,r2,col,a=0,b=0,n=5):
            A=pt(p);B=pt(q)
            D=unit(add(B,A,-1));E=unit(cross(D,(1,0,0) if abs(D[0])<.7 else (0,0,1)));F=cross(D,E)
            for j in range(n+1):
                phi=TAU*j/n
                v=add(tuple(cos(phi)*k for k in E),F,sin(phi))
                u=add(A,v,r1*scale);w=add(B,v,r2*scale)
                if j:quad(last0,u,w,last1,tone(col,.91+.154*cos(phi)+.085*v[1]),mat,
                     [(phase,a),(phase,a),(phase,b),(phase,b)] if moving else None)
                last0,last1=u,w
        def head(u,h,z,s,c):
            limb((u,h-s,z),(u,h,z),s*.57,s,c,n=7)
            limb((u,h,z),(u-.011,h+s*.73,z),s,.74*s,c,n=7)
            limb((u-.011,h+s*.73,z),(u-.016,h+s*.96,z),s*.74,.018,c,n=6)
        gear=people.choice([(213,102,58),(215,206,168),(64,143,135),(52,77,102),(243,234,214),
            (188,79,59),(95,131,156),(222,168,85),(211,134,127),(80,96,114)])
        trousers=people.choice([(43,64,78),(55,59,65),(97,102,102),(47,64,67),(66,87,112)])
        skin=people.choice([(212,160,117),(222,175,135),(186,128,85),(231,181,136)])
        hair=(52,39,34);shoes=(225,216,200);metal=(47,59,67)
        cycle=style==2;lean=.224 if cycle else .111 if style else .012
        # Contact beneath moving characters remains attached to their feet.
        if not moving and y<3.45:
            for j in range(9):
                def shadow(t):
                    return (x-.43+.64*cos(t)-.09*sin(t),y+.008,z+.817-1.21*cos(t)-.19*sin(t))
                tri((x-.43,y+.008,z+.817),shadow(j*TAU/9),shadow((j+1)*TAU/9),(116,116,99))
        if moving:
            poly=[pt((.44*cos(i*TAU/10),.017,.213*sin(i*TAU/10))) for i in range(10)]
            for i in range(2,len(poly)):tri(poly[0],poly[i-1],poly[i],(97,86,73),18,[(phase,0)]*3)
            poly=[(x-.39+.51*cos(i*TAU/10)+.2*sin(i*TAU/10),y+.019,z+.77-1.11*cos(i*TAU/10)+.1*sin(i*TAU/10)) for i in range(10)]
            for i in range(2,len(poly)):tri(poly[0],poly[i-1],poly[i],(125,110,94) if not style else (60,105,130),18,[(phase,0)]*3)
        hip=.915 if not cycle else .932
        limb((0,hip-.124,0),(0,hip+.12,0),.16,.139,trousers)
        limb((0,hip+.016,0),(lean,hip+.467,0),.157,.196,gear,n=7)
        limb((lean,hip+.467,0),(lean+.03,hip+.566,0),.196,.074,gear,n=7)
        limb((lean+.017,hip+.47,0),(lean+.044,hip+.655,0),.074,.066,skin)
        head(lean+.067,hip+.71,0,.111,skin)
        head(lean+.012,hip+.762,0,.121,hair if not cycle else gear)
        limb((lean+.16,hip+.705,0),(lean+.187,hip+.68,0),.018,.015,skin,n=4)
        if not style and people.random()<.36:limb((lean-.07,hip+.78,0),(lean-.193,hip+.515,0),.064,.037,hair)
        if style==1:
            limb((lean+.067,hip+.796,0),(lean+.083,hip+.838,0),.149,.13,gear)
            limb((lean+.11,hip+.778,0),(lean+.112,hip+.798,0),.144,.15,gear)
        for s in (-1,1):
            bend=.06 if not style else .122
            angle=(.235 if style else .173)*s if not moving else 0.
            leg=.296*s if style else .212*s
            knee=(.22 if cycle else bend+angle*.46, .635 if cycle else .472,s*.102)
            foot=(.037 if cycle else angle,.357 if cycle else .083,s*.11)
            limb((0,hip,.087*s),knee,.098,.068,trousers,0,leg*.49)
            limb(knee,foot,.07,.037,skin if style else trousers,leg*.49,leg)
            limb((foot[0]-.047,foot[1]-.02,foot[2]),(foot[0]+.164,foot[1]-.033,foot[2]),.06,.04,shoes,leg,leg)
            elbow=(lean+.095 if cycle else lean-.065-angle*.43,hip+.19,s*.231)
            wrist=(.504 if cycle else lean+(.207 if style else .041)-angle*.82,hip+(.14 if style else -.081),s*.231)
            limb((lean,hip+.436,.153*s),elbow,.078,.052,gear,0,-leg*.49)
            limb(elbow,wrist,.049,.033,skin,-leg*.49,-leg)
            limb(wrist,(wrist[0]+.048,wrist[1]-.071,wrist[2]),.042,.029,skin,-leg,-leg)
        if cycle:
            bike=(222,147,51)
            for u in (-.49,.613):
                for j in range(15):
                    A=(u+.331*cos(j*TAU/15),.346+.331*sin(j*TAU/15),0)
                    B=(u+.331*cos((j+1)*TAU/15),.346+.331*sin((j+1)*TAU/15),0)
                    limb(A,B,.022,.024,metal,n=3)
                    if j%3==0:limb((u,.346,0),A,.008,.006,metal,n=3)
            for p,q in [((-.49,.346,0),(.024,.351,0)),((-.49,.346,0),(0,.82,0)),((.03,.344,0),(0,.97,0)),
                ((.03,.346,0),(.462,.761,0)),((0,.767,0),(.44,.786,0)),((.613,.346,0),(.466,1.09,0)),
                ((.466,1.095,-.226),(.466,1.095,.226))]:
                limb(p,q,.025,.022,bike,n=4)
        if dog:
            c0=(188,131,74)
            limb((.57,.31,.75),(1.05,.337,.75),.146,.129,c0)
            limb((.6,.34,.75),(.396,.55,.75),.06,.033,c0)
            limb((1.015,.322,.75),(1.09,.52,.75),.11,.089,c0)
            head(1.1,.511,.75,.128,c0)
            limb((1.165,.49,.75),(1.294,.475,.75),.076,.047,(234,205,158))
            for side in (-1,1):
                limb((1.062,.59,.75+.071*side),(1.064,.71,.75+.112*side),.053,.007,hair)
                for j in (0,1):
                    shift=.12*(1-2*j)*side
                    limb((.633+.374*j,.289,.75+.062*side),(.633+.374*j,.036,.75+.069*side),.043,.024,c0,0,shift)
            limb((.035,.821,.23),(1.041,.467,.748),.013,.014,(151,79,55),n=3)
    # Deck tangent, in metres. The vertex shader performs the longitudinal step.
    for j,(d,lane,style) in enumerate([(52,2.9,0),(51.3,1.83,0),(-84,-1.8,1),(86,2.97,0),(-88,.88,0),
            (113,-3.41,1),(125,2.86,0),(-133,-1.69,1),(153,3.07,0),(154,1.89,0),(-176,1.06,0),
            (205,-3.2,1),(-207,-1.78,1),(11,3.7,0),(-24,1.07,0),(-196,1.77,0)]):
        A,B=W[562534109][::-1];span=dist(A,B);tx=(B[0]-A[0])/span;tz=(B[1]-A[1])/span
        X,Y,Z=bridgept(0,lane,.008);sign=1 if d>0 else -1
        person(X,Y,Z,tx*sign,tz*sign,style,d+sign*330*style,people.uniform(.895,1.05),j==0)
    # A rider on the separate cycle path next to the park.
    person(345,2.298,477.38,.96,-.28,2,scale=.98)
    for j,(X,Y,Z,a) in enumerate([(192,2.23,449.3,-.28),(192.8,2.24,450.1,-.16),(205,2.19,440.55,.7),
        (232,2.25,432.7,-.8),(260,3.32,441,.64),(248,3.3,438,.21),(195,2.23,446.46,-1.74),
        (223,2.23,424.9,-1.46),(245,2.24,418.9,-1.09),(296,2.21,390.,-.35)]):
        person(X,Y,Z,cos(a),sin(a),1 if j in (3,7) else 0,scale=people.uniform(.886,1.01),dog=j==0)
    life(7)
    for j,path in enumerate(paths):
        for k in range(7+j%3,len(path)-3,26):
            x,y,z=path[k];u,v,w=path[k+1]
            a=atan2(w-z,u-x)+(pi if k%2 else 0)
            if ((x-366)/24)**2+((z-513)/25)**2<1:continue
            if j==9:x+=1.31*cos(a+1.57);z+=1.31*sin(a+1.57);y=levelAt(x,z)+.225
            if j==9 and z<493:continue
            if j!=9 and min((x-x1)**2+(z-z1)**2 for _,x1,_,z1 in PROMENADE)<3.6:continue
            person(x,y,z,cos(a),sin(a),int(j==2),scale=people.uniform(.876,1.02))
    # Egrets trace long arcs above the water at all times.
    life()
    flock=random.Random(715)
    for cx,cz,h,phase,scale in [(55,87,60,1.2,1.43),(-185,136,92,3.03,1.5),(-125,60,9,.626,.70),(217,-695,42,.7,1.2)]:
        for i in range(-6,7):
            x=cx+4.48*i;z=cz+abs(i)*3.48+flock.uniform(-3,3);y=h+flock.uniform(-2.1,2.2)+.68*abs(i)
            f=phase+i*.027
            for s in (-1,1):
                a=(x,y,z);b=(x+s*scale*1.19,y+.35*scale,z+.25*scale)
                c=(x+s*scale*1.85,y+.18*scale,z+.81*scale)
                v=(x+s*scale*.88,y+.13*scale,z+1.01*scale)
                m=(67,92,104) if h>40 else (253,244,215)
                tri(a,b,v,m,11,[(f,0),(f,.5),(f,.3)])
                tri(v,b,c,m,11,[(f,.3),(f,.5),(f,1)])

    # Tile immutable geometry at load time. Bounds include every vertex of a tile,
    # not just its centroid. Animated objects keep a separate, always-visible batch.
    groups={};readmeta=struct.Struct('<Bff').unpack_from
    point=struct.Struct('<fff').unpack_from
    class Scene(bytearray):pass
    out=Scene(buf[:96]);out.batches=[]
    for i in range(96,len(buf),96):
        m,first,last=readmeta(buf,i+15);m=m&31
        kind=3 if m==21 else 4 if m==30 else 2 if m in (2,3,14,24,25,26,27) else 1 if m in (11,16,17,18) else 0
        if first>=4 and kind in (0,3,4):
            x,y,z=point(buf,i)
            # Finer tiles at the two galleries and the lake. Distant buildings
            # retain larger blocks to keep CPU draw submission costs low.
            if -300<x<950 and -250<z<1050:
                cell=(1,int((x+332)//270),int((z+250)//240))
            else:cell=(2,int(x//1300),int(z//1300))
        else:cell=()
        # Draw paths and stone before lawns and infill to get early depth rejection.
        key=(kind,0 if kind!=2 else (2 if m==24 else 1 if m==2 else 0),first,last,cell)
        if key not in groups:groups[key]=bytearray()
        groups[key].extend(buf[i:i+96])
    for (kind,_,first,last,cell),chunk in sorted(groups.items()):
        bounds=None
        if cell:
            x0=z0=1e6;x1=z1=-1e6;top=0.
            for j in range(0,len(chunk),32):
                x,y,z=point(chunk,j)
                if x<x0:x0=x
                if x>x1:x1=x
                if z<z0:z0=z
                if z>z1:z1=z
                if y>top:top=y
            margin=32 if kind==3 else 3
            bounds=((x0+x1)*.5,top*.5,(z0+z1)*.5,(x1-x0)*.5+margin,top*.5+margin,(z1-z0)*.5+margin)
        out.batches.append((kind,first-.82,last-.055,len(chunk)//32,len(out)//32,bounds))
        out.extend(chunk)
    CAM[23]=trail_frame(23.)
    return out

CAM=[(40,10,57,.793,.167,1.22),(-701,663,-594,.812,-.498,1.34),(125.2,7.22,-31.14,1.317,.123,1.03),(-215,1210,180,1.571,-1.273,1.41)]
SHOTS=['湖面','斜俯瞰','星光桥','看岸线']
NOTES=[
('脚下是海','从今天的湖面望向西边，旧海岸还在远处。'),
('围垦与堤岸','早期围堤把水面分隔开。位置按历史图像估读。'),
('正在围填的后海','堤内仍有大片水面。施工布置为情景示意。'),
('内湖赛场','10 月，世界一级方程式摩托艇锦标赛来到后海。'),
('春茧落成之后','体育中心已经启用，春笋地块进入建设阶段。'),
('人才公园开园','11 月 1 日开放。春笋已经封顶，尚未启用。'),
('春笋亮灯','中国华润大厦已于 2018 年底启用。'),
('深圳湾文化广场','按 H 看湖的往事，按 G 浏览全部 12 站。')]
COMPARE=(0,3,5,7)
def look(pos,target,lens):
    x,y,z=pos
    a,b,c=target
    return (x,y,z,atan2(a-x,c-z),atan2(b-y,math.hypot(a-x,c-z)),lens)
CAM += [
    look((394,96,335),(382,15,586),1.376),
    look((501,42,489),(451,25,578),1.39),
    look((251,51,534),(314,18,622),1.49),
    look((40,9.4,1119),(62,6,1147),1.65),
    look((382,16,483),(448,25,578),1.57),
    look((510,88,462),(435,12,571),1.28),
    look((775,66,1103),(877,18,1236),1.61)
]

# Place catalogue in local metres. A date in a card is a documented milestone,
# while 'first' and 'last' refer to the eight available time slices.
from collections import namedtuple
Stop=namedtuple('Stop','tag title kind when point first last shot ids lead story credit')
CAM += [
    look((565,295,-331),(1010,18,110),1.43),
    look((212,14,391),(251,13,440),1.59),
    look((21,64,58),(196,4,-46),1.46),
    look((54,35,525),(13,8,644),1.54),
    look((36,64,227),(-104,3,230),1.43),
    look((23,15,94),(143,3,203),1.51),
    look((388,37,477),(440,25,574),1.46),
    look((360,36,499),(316,18,622),1.64),
    look((131,26,1077),(61.4,6,1147.6),1.46),
    look((42,24,79),(311,71,429),1.21)
]
# Three low viewpoints, preserving the original 12 stops and historic angles.
CAM.extend([
    look((127.25,7.16,-32.26),(279,43,33),1.234),
    look((181,4.19,450.64),(277,29,427),1.105),
    look((391,4.4,500),(439,22,572),1.21)
])
def trail_frame(s):
    # Follow sampled terrain on the exact centreline used by the mesh.
    def point(t):
        t=max(0,min(t,PROMENADE[-1][0]))
        for i in range(1,len(PROMENADE)):
            v=PROMENADE[i]
            if v[0]>=t:
                u=PROMENADE[i-1];k=(t-u[0])/max(.0001,v[0]-u[0])
                return tuple(a+(b-a)*k for a,b in zip(u[1:],v[1:]))
        return PROMENADE[-1][1:]
    x,y,z=point(s)
    u,b,v=point(s+9)
    a,_,c=point(s-4.)
    # Ease the direction through turns and gradually raise the gaze to the
    # sloping stone. Keep a generous field of view for the immediate foreground.
    k=min(1.,max(0.,(s-30.)/94.))
    d=max(.1,math.hypot(u-a,v-c))
    nx,nz=(u-a)/d,(v-c)/d
    weight=.23+.54*k
    pos=(x,max(y,(point(s-1)[1]+point(s+1)[1])*.5)+1.68,z)
    cam=look(pos,(x+(1-weight)*nx*44+weight*(453-x),y+7.8+k*9.3,
                  z+(1-weight)*nz*44+weight*(580-z)),1.21)
    # The path ends alongside the shell. Turn out across the garden at the
    # crest, rather than filling the frame with a wall at arm's length.
    t=min(1.,max(0.,(s-96.)/35.));t=t*t*(3.-2.*t)
    skyline=look(pos,(697,157,427),.92)
    return tuple(a+(b-a)*t for a,b in zip(cam,skyline))
DRY={CAM[i][:5]:CAM[i][5] for i in (4,5,6,7,18)}
PLACES=[
 Stop('文化广场北馆 · 摄云石','深圳湾文化广场北馆','展览空间','2025.11', (452,54.6,586),7,7,5,(1441599156,1441599157,1441599155),
      '马岩松团队把北馆设计成一组海边的原石。最高的这块叫摄云石，高 52.3 米，外形像一只 AirPod。',
      '四层的展厅挑高约 27 米，透过顶部的椭圆天窗可以看见云飘过。换个角度，找找斜靠在侧面的那块“耳机柄”。',
      'MAD 建筑事务所 · 深圳特区报'),
 Stop('设计博物馆 · 南馆','深圳湾文化广场南馆','设计展览','2026.12', (304,34.1,611),7,7,6,(1441599154,1441599158),
      '南馆像几块叠起来的扁石。最上面的小石头探出屋顶，底下的大石头则悬在玻璃入口上方。',
      '2026 年 12 月 18 日，深圳设计博物馆在文化广场挂牌。次日南馆开放五个展览，其中《我心归处》的灵感就来自深圳湾的候鸟。',
      '深圳市政府 · MAD 建筑事务所'),
 Stop('中国钢结构博物馆','中国钢结构博物馆','建筑博物馆','2018.11', (61.4,12.77,1147.6),5,7,7,(736645110,586623958),
      '玻璃半球只是入口。站在下沉广场看过去，三角形钢网把玻璃撑起来，本身就是第一件展品。',
      '展厅藏在地下，讲述钢结构如何走进桥梁与高楼。博物馆于 2017 年 5 月对外试运营，2018 年 11 月 2 日正式开馆。',
      '中国建筑 · 深圳新闻网'),
 Stop('深圳保利剧院','深圳保利剧院','表演艺术','2007.12', (877,38,1240),3,7,10,(235150407,),
      '后海有两种完全不同的圆润轮廓。文化广场取意于石头，保利剧院的银色外壳则像一滴水。',
      '2007 年 12 月 18 日，剧院以音乐剧《金沙》揭幕。那时今天的人才公园还是摩托艇赛场，春笋也还没有出现。',
      '南方都市报 · 2007 年开幕报道'),
 Stop('春笋 · 中国华润大厦','中国华润大厦','总部办公','2018.12', (696,394,452),5,7,0,(529272473,),
      '湖边这根 392.5 米高的“春笋”是华润总部。沿立面向上看，56 根竖向构件在塔冠处合并为 28 根。',
      '2017 年，塔尖已经合龙。人才公园开园时，楼还没有正式启用。切到 2019 年，就能看到 2018 年底启用后的完整塔冠。',
      '深圳市地名志 · KPF 建筑事务所'),
 Stop('春茧 · 体育中心','深圳湾体育中心','体育场馆','2011.08',(1011,43,111),4,7,11,(665408865,665408866,665408867),
      '“春茧”是贴着地面展开的银白色场馆群。体育场、体育馆和游泳馆由一片连续的弧形屋盖连在一起。',
      '2011 年 8 月 12 日，深圳大运会在这里开幕。从空中找屋盖上最大的洞口，透过去就是体育场的跑道和草坪。',
      '深圳市政府 · 深圳故事'),
 Stop('风帆塔','风帆塔','湖岸地标','2007 → 2017',(255.7,26.26,438.9),3,7,12,(562534106,),
      '留意湖边那座上宽下窄的塔。钢架像一面张开的帆，里面的楼梯绕着塔芯向上盘旋。它是过去摩托艇比赛的地标。',
      '把时间退到 2007 年，再回到公园开园的 2017 年。水面从竞速赛道变成日常散步的风景，帆形轮廓还留在岸上。',
      '深圳本地宝 · 塔身按照片推演'),
 Stop('星光桥','星光桥','步行桥','2017.11',(194,9.3,-45.25),5,7,13,(562534109,),
      '内湖东侧这座长约 222 米的桥，既是看天际线的观景台，也是跑步和散步的通道。',
      '桥两侧排着 65 根人才星光柱，记录参与深圳建设的人物。按 3 站到桥上，再按 T 看夜色里的灯柱。',
      '深圳市设计促进中心 · 人才公园项目'),
 Stop('求贤阁','求贤阁','公共文化空间','2017.11',(14,12.3,643),5,7,14,(571169618,),
      '看看临湖的长屋檐。设计师祝捷特意为求贤阁选了平直的横向线条，让它与后面高楼的城市轮廓相呼应。',
      '这里会举办展览、科普活动和公共艺术活动。2024 年，深圳市科普讲解大赛的决赛就设在求贤阁二楼。',
      '设计师祝捷访谈 · 深圳市政府'),
 Stop('π 桥','π 桥','景观步桥','2017.11',(-80,3.86,222),5,7,15,(570468707,),
      '沿着南边的弧形桥走，名字的线索藏在栏杆上。现实中的桥把圆周率写到了小数点后第 2017 位。',
      '2017 也是人才公园开园的年份。把视角拉高看，一边是弧形的 π 桥，一边是笔直的星光桥。这里保留了桥线和栏杆。',
      '人才公园开园报道 · OSM 桥线'),
 Stop('后海摩托艇赛场','后海摩托艇赛场','历史场景','2007.10',(145,1.85,210),3,3,16,(),
      '今天你绕湖散步的地方，曾经有摩托艇高速绕标。2007 年 10 月，世界一级方程式摩托艇锦标赛在后海举行。',
      '橙色浮标和艇只用来示意当年的比赛。岸线借用了今天的湖形，船只位置和比赛路线没有逐一考证。',
      '南方网 · 广东大事记及当年报道'),
 Stop('深圳人才公园','深圳人才公园','城市公园','2017.11',(205,.6,191),5,7,1,(),
      '这片公园在 2017 年 11 月 1 日开放。占地约 77 公顷，其中约 30 公顷是水面。',
      '先记住湖心的位置，再把时间拨回 2007 年看比赛，最后退到 1979 年。越往前，图中海岸线的位置越适合看大致趋势。',
      '深圳市政府 · 深圳人才公园')
]
# Detail pins share their parent guide stop and have a second camera.
FEATURES=PLACES+[
    PLACES[0]._replace(tag='倚虹石',point=(416.3,22.8,583.5)),
    PLACES[1]._replace(tag='悬云石',point=(345.,28.,635.))
]
BY_WAY={key:i for i,p in enumerate(PLACES) for key in p.ids}
ALT={0:17,1:18,2:19,4:2,5:1,7:2,11:3}
def projected(cam,point):
    x,y,z,yaw,pitch,k=cam
    a,b,c=point
    a-=x;b-=y;c-=z
    u=a*cos(yaw)-c*sin(yaw)
    f=a*sin(yaw)+c*cos(yaw)
    v=b*cos(pitch)-f*sin(pitch)
    d=f*cos(pitch)+b*sin(pitch)
    if d<=2:return None
    return 640+640*k*u/d,360-640*k*v/d,d

def locate(cam,year,s,t):
    """Pick the nearest facade or roof in a normalized 16:9 viewport.
    Only the ground footprint and extruded heights are authoritative to the
    picker. For the tapered tower, intersect a stack of narrowing sections.
    """
    x,y,z,a,b,k=cam
    u=(2*s-1)/k;v=(1-2*t)*.5625/k
    fx=sin(a)*(cos(b)-sin(b)*v)+cos(a)*u
    fy=sin(b)+cos(b)*v
    fz=cos(a)*(cos(b)-sin(b)*v)-sin(a)*u
    best=10000;hit=None
    if year>=5:
        X=696.05;Z=451.6
        A=fx**2+fz**2
        B=(x-X)*fx+(z-Z)*fz
        for i in range(42):
            r=i/42
            radius=36.58+11.5*r-13.8*r**2-23.7*r**4.4
            if r>.965:radius=1.2+11*(1-r)/.035
            C0=(x-X)**2+(z-Z)**2-radius**2
            disc=B*B-A*C0
            if disc<0 or A<1.e-8:continue
            near=(-B-sqrt(disc))/A;far=(-B+sqrt(disc))/A
            lo=2.16+r*392.5;hi=lo+392.5/42
            if abs(fy)>1.e-7:
                q,b0=sorted(((lo-y)/fy,(hi-y)/fy))
                near=max(near,q);far=min(far,b0)
            elif not lo<=y<=hi:continue
            if .23<near<=far and near<best:
                best=near;hit=(529272473,'中国华润大厦  ·  春笋',392.5,2,66)
    for ID,start,evidence,kind,H,H0,lv,p in ATLAS['build']:
        if year<start or ID==586623958:continue
        low=2.02+H0;high=2.11+H
        if fy>=0 and y>high or fy<=0 and y<low:continue
        D=best
        if abs(fy)>1.e-8:
            dist=(high-y)/fy
            if .23<dist<D:
                px=x+fx*dist;pz=z+fz*dist
                if sum((d>pz)!=(h>pz) and px<c+(pz-d)/(h-d)*(g-c)for (c,d),(g,h) in zip(p,p[1:]))%2:
                    D=dist
        for (c,d),(g,h) in zip(p,p[1:]):
            du=g-c;dv=h-d
            cross=fx*dv-fz*du
            if abs(cross)<1.e-6:continue
            distance=((c-x)*dv-(d-z)*du)/cross
            if .23<distance<D and low<=y+distance*fy<=high:
                r=((c-x)*fz-(d-z)*fx)/cross
                if 0<=r<=1:D=distance
        if D<best:
            best=D
            name=ATLAS['names'].get(str(ID),'文化广场建筑'if kind==3 else '未标名建筑')
            hit=(ID,name,H,evidence,lv)
    return hit


# Focus distances in metres, including the first four free viewpoints.
FOCUS=(385,1150,196,1253,264,103,114,36,118,155,174,652,63,211,129,178,161,112,132,101,442,160,85,61)
STORY=(3,5,7)
LAKE={
  3:('湖面曾是赛道','看橙色浮标，再找岸边的风帆塔。按 H 去 2017 年。'),
  5:('赛道变成公园','塔还在，湖岸有了步道。按 H 看文化广场出现。'),
  7:('沿湖看双馆','白色展馆出现在岸边。按 6 走近，按 H 回到赛场。')
}

class Motion:
    def __init__(self):
        self.pos=7.;self.target=7;self.t=6.0
        self.play=False;self.direction=-1;self.pause=0
        self.night=0.;self.light=0;self.preset=4
        self.cam=list(CAM[4]);self.keys=set()
        self.wheelstock=0;self.lastWheel=0;self.flying=False
        self.flight=None
        self.zoomTo=self.cam[5]
        self.pivot=None
    def go(self,n,manual=True):
        if manual:self.play=False
        self.target=max(0,min(7,int(n)))
        self.pause=0
    def wheel(self,delta):
        now=time.perf_counter()
        if now-self.lastWheel>.32 or self.wheelstock*delta<0:self.wheelstock=0
        self.lastWheel=now
        if abs(delta)>=120:
            self.go(self.target+int(delta/120))
            self.wheelstock=0
            return
        self.wheelstock+=delta
        if abs(self.wheelstock)>=80:
            self.go(self.target+(1 if self.wheelstock>0 else -1));self.wheelstock=0
    def loop(self):
        self.play=not self.play
        if self.play:
            self.direction=1 if self.target==0 else -1
            self.go(self.target+self.direction,False)
    def view(self,i):
        # Fly between actual viewpoints. Bring long paths up over the roofs.
        self.keys.clear()
        self.preset=i;self.flying=False;self.pivot=None
        if i==23:self.trail=23.
        start=tuple(self.cam);end=CAM[i]
        self.zoomTo=end[5]
        self.flight=None
        if start==end:return
        span=math.hypot(end[0]-start[0],end[2]-start[2])
        turn=(end[3]-start[3]+pi)%(2*pi)-pi
        duration=min(1.68,.56+math.sqrt(span)*.023+abs(turn)*.13)
        # Keep a short walk between neighbouring galleries near the ground.
        roof=min(370.,max(0.,span-104)*.47)
        lift=max(0.,roof-min(start[1],end[1])*.35)
        self.flight=(start,end,turn,duration,0.,lift)
    def manual(self):
        if self.flight:self.zoomTo=self.cam[5]
        self.flight=None;self.flying=True;self.pivot=None
    def zoom(self,delta):
        self.manual()
        self.zoomTo=max(.80,min(4.6,self.zoomTo*exp(max(-1,min(1,delta*.00145)))))
    def orbit(self,dx,dy):
        x,y,z,a,b,k=self.cam
        if self.pivot is None:
            self.manual()
            d=min(FOCUS[self.preset],max(18,(y-2)/max(.0001,-sin(b))))
            self.pivot=(x+sin(a)*cos(b)*d,y+sin(b)*d,z+cos(a)*cos(b)*d,d)
        X,Y,Z,d=self.pivot
        a-=dx*.005
        b=min(1.28,max(-1.46,b+dy*.004))
        b=min(b,math.asin(max(-1,min(1,(Y-4.2)/d))))
        b=max(b,math.asin(max(-1,min(1,(Y-1500)/d))))
        self.cam=[X-d*sin(a)*cos(b),Y-d*sin(b),Z-d*cos(a)*cos(b),a,b,k]
    def move_camera(self,dt):
        if self.flight is None:
            delta=self.zoomTo-self.cam[5]
            if abs(delta)<.0005:self.cam[5]=self.zoomTo
            else:self.cam[5]+=delta*(1-exp(-dt*15))
            return
        p,q,turn,seconds,wall,lift=self.flight
        wall+=dt
        if wall>=seconds:
            self.cam=list(q);self.flight=None
            return
        self.flight=(p,q,turn,seconds,wall,lift)
        u=wall/seconds
        a=u*u*(3.-2.*u)
        self.cam=[x+(y-x)*a for x,y in zip(p,q)]
        self.cam[3]=p[3]+turn*a
        arc=4*a*(1-a)
        self.cam[1]+=lift*arc
        self.cam[4]=max(-1.43,self.cam[4]-min(.66,lift/328)*arc)
    def drag(self,dx,dy):
        self.manual()
        self.cam[3]+=dx*.0039
        self.cam[4]=min(1.29,max(-1.46,self.cam[4]-dy*.0039))
        self.flying=True
    def advance(self,dt):
        dt=min(max(0,dt),.067);self.t+=dt
        self.move_camera(dt)
        diff=self.target-self.pos
        if abs(diff)>.000001:
            step=dt*min(3.48,1.12+abs(diff)*.85)
            self.pos+=min(step,abs(diff))*(1 if diff>0 else -1)
        else:
            self.pos=float(self.target)
            if self.play:
                self.pause+=dt
                if self.pause>1.95:
                    if self.target==7:self.direction=-1
                    if self.target==0:self.direction=1
                    self.go(self.target+self.direction,False)
        self.night+=max(-dt*1.04,min(dt*1.04,self.light-self.night))
        if self.keys:
            x,y,z,ang,pit,k=self.cam
            def axis(a,b):return int(a in self.keys)-int(b in self.keys)
            f=axis('w','s');h=axis('d','a');v=axis('e','q')
            if self.preset==23 and f and not h and not v and not self.flying and self.pos>6.98:
                if not self.flight:
                    self.trail=min(PROMENADE[-1][0],max(0.,self.trail+dt*f*(10. if self.keys&{'shift_l','shift_r'} else 3.7)))
                    self.cam=list(trail_frame(self.trail))
                return
            if f or h or v:
                self.manual()
                speed=(21.+min(305.,max(0,y-6)*.59))*dt
                if self.keys&{'shift_l','shift_r'}:speed*=3.8
                speed/=max(1.,sqrt(f*f+h*h+v*v))
                x+=speed*(sin(ang)*f+cos(ang)*h)
                z+=speed*(cos(ang)*f-sin(ang)*h)
                y+=speed*v
                self.cam=[max(-1440,min(1440,x)),max(4.15,min(1290.,y)),max(-1880,min(1450,z)),ang,pit,k]
    def render(self,dx):
        names=dx.names
        if self.flight:dx.names=False
        try:dx.render(self.cam,self.pos,self.t,self.night*self.night*(3.-2.*self.night))
        finally:dx.names=names

def gui(data):
    import tkinter as tk
    try:dll('user32.dll').SetProcessDPIAware()
    except OSError:pass
    root=tk.Tk();root.withdraw()
    root.title('回潮   /   深圳湾人才公园  ·  1979 — 2026    |    TIDELINE  /  CP5.1')
    root.resizable(False,False)
    sw,sh=root.winfo_screenwidth(),root.winfo_screenheight()
    small='--small' in sys.argv
    w,h=(960,540) if small else (1792,1008)
    if '--large' in sys.argv:w,h=2560,1440
    scale=min(2.0 if not small else 1.,(sw-50)/1280.,(sh-120)/878.)
    W,H=int(scale*1280),int(scale*720)
    uiH=int(156*scale)
    root.geometry(f'{W}x{H+uiH}+{max(0,(sw-W)//2)}+{max(0,(sh-H-uiH-70)//2)}')
    bg='#0c1c29';ivory='#f4faf4';gold='#ffd38b';aqua='#97e0d0';muted='#a1b7be'
    root.configure(bg=bg)
    # DXGI owns this rectangle. Do not allow Tk to erase a presented
    # frame when it receives a configuration or exposure event.
    surface=tk.Frame(root,bg='',borderwidth=0,highlightthickness=0,cursor='fleur')
    surface.place(x=0,y=0,width=W,height=H)
    panel=tk.Canvas(root,bg=bg,highlightthickness=0,borderwidth=0)
    # Changing -cursor through Widget.configure also schedules a repaint of
    # the widget. Use the application's shared cursor handles directly during
    # pointer motion. No window invalidation, mouse movement or system setting.
    pointerAPI=dll('user32.dll')
    loadShape=pointerAPI.LoadCursorW
    loadShape.argtypes=[P,P];loadShape.restype=P
    useShape=pointerAPI.SetCursor
    useShape.argtypes=[P];useShape.restype=P
    cursors={name:loadShape(None,num) for name,num in
             [('hand',32649),('cross',32515),('move',32646),('arrow',32512)]}
    def show_cursor(style):
        handle=cursors[style]
        if handle:useShape(handle)
    panel.place(x=0,y=H,width=W,height=uiH)
    root.update_idletasks()
    dx=DX(w,h,data,surface.winfo_id())
    dx.reflect='--eco' not in sys.argv
    state=Motion()
    running=True;drag=[];hits=[];tracking=False;dirty=True;stat=False
    # Static comparison reuses the same native scene, light, yaw, focal length
    # and time. Only the date varies. No network, cache files or second device.
    overlay=tk.Canvas(root,bg=bg,highlightthickness=0,borderwidth=0,cursor='hand2')
    overlay.images=[]
    overlay.mode=0;overlay.hovered=None
    info=tk.Canvas(root,bg=bg,borderwidth=0,highlightthickness=0,cursor='hand2')
    # Non-modal building notes. Hide the card when the time or the
    # camera changes, without obstructing the canvas or intercepting the wheel.
    active=[None]
    actions=[]
    gallery=[];thumbs=[]
    def clear_note():
        active[0]=None;actions.clear();info.place_forget()
    def toggle_labels():
        nonlocal dirty
        hide()
        dx.names=True if dx.audit else not dx.names
        dx.audit=False;dirty=True;dx.hot=None
    def plaza():
        nonlocal dirty
        hide();state.go(7);state.view(4)
        dx.names=True;dx.hot=None;dx.audit=False;dirty=True
    def scenery():
        nonlocal dirty
        hide()
        n=state.preset+1 if state.preset in (21,22) else 21
        state.view(n);state.go(7)
        dx.audit=False;dx.hot=None;dirty=True
    def lake():
        nonlocal dirty
        hide()
        if state.preset==20:
            nxt=next((v for v in STORY if v>state.target),STORY[0])
        else:
            state.view(20);nxt=STORY[0]
        state.go(nxt)
        dx.names=True;dx.audit=False;dirty=True
    def visit(i,alt=False):
        nonlocal dirty
        hide();p=PLACES[i]
        era=round(state.pos)
        if not p.first<=era<=p.last:era=p.last
        state.go(era)
        state.view(ALT[i] if alt and i in ALT else p.shot)
        dx.names=True;dx.audit=False;dirty=True;dx.hot=None
        note(i)
    def note(i):
        nonlocal dirty
        clear_note()
        p=PLACES[i]
        state.play=False;dirty=True
        active[0]=i
        info.delete('all')
        detail=not state.flying and state.preset==ALT.get(i) and i in (0,1)
        if detail and i==0:
            p=p._replace(title='倚虹石与摄云石',kind='北馆细部',point=FEATURES[12].point,
                lead='换到侧面，就能看见靠在摄云石上的倚虹石。看似一截“耳机柄”，其实是一条进入展厅的路。',
                story='一部 35 米长的扶梯沿倚虹石上升，把人从首层送到四层。走出倾斜的通道，眼前就是挑高约 27 米的展厅和头顶的天空。',
                credit='南山区政府 · 南山观察现场采访')
        if detail and i==1:
            p=p._replace(title='望云石与悬云石',kind='南馆细部',point=FEATURES[13].point,
                lead='认准南馆高低相叠的两块石头。横向铺开的大石叫悬云石，上面的小石叫望云石。玻璃天窗嵌入屋顶。',
                story='两块石头的轮廓都没有标准的直角。施工时，人们为这些自由曲面制作异形模板，让浇筑出来的混凝土呈现圆润的弧度。',
                credit='志特新材 · 项目施工资料及幕墙报道')
        inside=not state.flying and state.preset in (p.shot,ALT.get(i))
        q=projected(CAM[state.preset] if state.flight else state.cam,p.point)
        right=bool(q and q[0]<640)
        cw=348
        def block(x,y,x1,y1,fill):
            info.create_rectangle(x*scale,y*scale,x1*scale,y1*scale,fill=fill,outline='')
        def say(x,y,s,px=14,col=ivory,strong=False,anchor='w'):
            return info.create_text(round(x*scale),round(y*scale),anchor=anchor,text=s,fill=col,
                font=('Microsoft YaHei UI',-max(9,round(px*scale)),'bold'if strong else 'normal'))
        def paragraph(y,s,col):
            # Measure the actual system typeface at the current DPI. Avoid
            # starting a line with a closing quote, unit or punctuation.
            from tkinter.font import Font
            face=Font(root=root,family='Microsoft YaHei UI',size=-max(10,round(14.3*scale)))
            while s:
                a=1
                while a<len(s) and face.measure(s[:a+1])<=scale*(cw-50):a+=1
                if a<len(s) and s[a] in '，、）》”。！；？：%':a+=1
                if a<len(s) and s[a-1] in '《（「“':a-=1
                if a<len(s) and s[a-1] in '0123456789.' and s[a] in '0123456789.':
                    while a>1 and s[a-1] in '0123456789.':a-=1
                say(21,y,s[:a],14.3,col)
                s=s[a:].lstrip();y+=23
            return y
        block(0,0,cw,3,aqua)
        say(20,26,f'{i+1:02d}   /   12     {p.kind}',13,aqua,True)
        say(cw-21,25,'×',22,muted,False,'center')
        actions.append((cw-53,0,cw,54,hide))
        say(20,62,p.title,21.5,ivory,True)
        stamp=['试开放','设计博物馆挂牌','正式开馆','剧院揭幕','大厦启用','大运会开幕','赛场到公园','公园开园','公园开园','公园开园','锦标赛','正式开园'][i]
        say(21,95,p.when+'    ·    '+stamp,13.5,gold,True)
        block(21,116,cw-21,117,'#31505b')
        y=paragraph(139,p.lead,ivory)
        y=paragraph(y+9,p.story,'#c2d4d9')
        say(21,y+9,'据  '+p.credit,11.7,muted)
        y+=33
        def button(x,w,s,mode,command):
            block(x,y,x+w,y+36,('#254553',aqua,'#193844')[mode])
            say(x+w/2,y+17,s,13,('#edf7ef',bg,aqua)[mode],True,'center')
            actions.append((x,y,x+w,y+36,command))
        if inside and i in ALT:
            button(20,112,('返回正面' if detail else '看倚虹石' if i==0 else '看悬云石' if i==1 else '换个角度'),1,lambda:visit(i,state.preset==p.shot))
        elif inside:
            button(20,112,'回到全景',1,lambda:(hide(),state.view(1)))
        else:
            button(20,112,'走近看   ↗',1,lambda:visit(i))
        button(139,88,'导览',2,lambda:sheet(3))
        button(234,94,'下一站  ›',0,lambda:visit((i+1)%len(PLACES)))
        ch=y+55
        placeX=1280-cw-20 if right else 20
        placeY=20 if (not q or q[0]<247 or q[0]>1033) else 720-20-ch
        info.place(x=round(placeX*scale),y=round(placeY*scale),width=round(cw*scale),height=round(ch*scale))
        root.tk.call('raise',info._w)
    def card_press(e):
        if active[0] is None:hide();return
        for l,t,r,b,fn in actions:
            if l<=e.x/scale<=r and t<=e.y/scale<=b:
                fn();return
    def card_hover(e):
        on=active[0] is None or any(l<=e.x/scale<=r and t<=e.y/scale<=b for l,t,r,b,a in actions)
        show_cursor('hand' if on else 'arrow')
    info.bind('<Motion>',card_hover)
    info.bind('<ButtonPress-1>',card_press)
    def hover(e):
        i=pin_pick(dx,e.x*1280/W,e.y*720/H)
        if dx.hot!=i:dx.hot=i
        show_cursor('hand' if i is not None else ('cross' if dx.audit else 'move'))
    def click_place(rx,ry):
        i=pin_pick(dx,rx*1280,ry*720)
        if i in (12,13):visit(i-12,True);return
        if i is None:
            candidate=locate(state.cam,round(state.pos),rx,ry)
            if candidate:
                if candidate[0]==1441599157:visit(0,True);return
                i=BY_WAY.get(candidate[0])
                if i is None and candidate[1]!='未标名建筑':
                    clear_note();identify(rx,ry);return
        if i is None or active[0]==i:
            hide();return
        p=PLACES[i]
        if not p.first<=round(state.pos)<=p.last:hide();return
        note(i)
    def guide():
        gallery.clear()
        bar(0,0,1280,720,'#0b1d29')
        annotation(32,38,'深圳湾建筑导览',26,ivory,True)
        annotation(267,41,'12 站    /    点一张图走近看，旧址会自动回到对应年代。',14,aqua)
        annotation(1242,37,'Esc  返回      ×',15,ivory,False,'e')
        ww=round(292*scale);hh=round(ww*9/16)
        if len(thumbs)!=len(PLACES):
            thumbs.clear()
            before=dx.audit;dx.audit=False
            try:
                for i,p in enumerate(PLACES):
                    dx.render(CAM[p.shot],p.last,6.,0.,(ww,hh))
                    thumbs.append(tk.PhotoImage(data=dx.capture(None,(ww,hh)),format='PPM'))
            finally:dx.audit=before
        for i,p in enumerate(PLACES):
            x=32+308*(i%4);y=77+213*(i//4)
            gallery.append((x,y,x+292,y+198,i))
            overlay.images.append(thumbs[i])
            bar(x,y,x+292,y+198,'#193443')
            overlay.create_image(round(x*scale),round(y*scale),anchor='nw',image=thumbs[i])
            bar(x,y,x+36,y+25,'#0a2330')
            annotation(x+18,y+12,f'{i+1:02}',13,aqua,True,'center','Segoe UI')
            annotation(x+11,y+181,p.tag,14.3,ivory,True)
            annotation(x+279,y+181,p.when,12.5,gold,True,'e','Segoe UI')
    def gallery_hover(e):
        if overlay.mode!=3:return
        u,v=e.x/scale,e.y/scale
        target=next((q for q in gallery if q[0]<=u<=q[2] and q[1]<=v<=q[3]),None)
        if target==overlay.hovered:return
        overlay.hovered=target
        overlay.delete('rim')
        if target:
            l,t,r,b,i=target
            overlay.create_rectangle(l*scale,t*scale,r*scale,b*scale,outline=aqua,width=max(2,round(2*scale)),tags='rim')
    overlay.bind('<Motion>',gallery_hover)
    pointer=[]
    def identify(rx,ry):
        clear_note()
        item=locate(state.cam,int(state.pos+.001),rx,ry)
        info.delete('all')
        if item is None:
            info.place_forget();return
        ID,name,h,kind,floors=item
        clr=['#dda5e3','#ffc477','#6ee3ca'][kind]
        if len(name)>18:name=name[:17]+'…'
        provenance=['按类型与尺度估算',f'按 {floors:g} 层估算','OSM 高度字段'][kind]
        if ID==529272473:provenance='OSM 与地名志一致'
        if ID==1441599156:provenance='深圳特区报 · 现场报道';clr='#6ee3ca';kind=2
        if ID==736645110:provenance='半球入口造型估高'
        if ID==235150407:provenance='OSM 高度字段'
        if ID in (571169618,1441599154,1441599155,1441599157,1441599158):provenance='按外观近似建模' 
        def txt(x,y,text,size,color,strong=False,anchor='w'):
            info.create_text(x*scale,y*scale,text=text,font=('Microsoft YaHei UI',-max(9,round(size*scale)),'bold'if strong else 'normal'),fill=color,anchor=anchor)
        info.create_rectangle(0,0,4*scale,175*scale,fill=clr,outline='')
        txt(21,26,name,16,ivory,True)
        txt(331,25,'×',19,muted,False,'e')
        txt(20,66,f'{h:g} m' if kind==2 else f'约 {h:g} m',27,clr,True)
        txt(330,67,provenance,14,clr,False,'e')
        txt(21,104,'OpenStreetMap   /   way '+str(ID),13,muted)
        txt(21,133,'地上层数采用地名志 66 层，OSM 标为 68 层。' if ID==529272473 else '采用现状轮廓，出现年代按场景推演。',13,ivory)
        info.place(x=round((910 if rx<.5 else 20)*scale),y=round(20*scale),width=round(350*scale),height=round(156*scale))
        root.tk.call('raise',info._w)
    def hide():
        clear_note();dx.hot=None
        if overlay.mode:
            overlay.place_forget();overlay.images.clear();overlay.mode=0;overlay.delete('all')
            surface.focus_set()
    def annotation(x,y,text,px,fill=ivory,bold=False,anchor='w',face='Microsoft YaHei UI'):
        overlay.create_text(round(x*scale),round(y*scale),text=text,fill=fill,anchor=anchor,
                            font=(face,-max(9,round(scale*px)),'bold'if bold else 'normal'))
    def bar(x,y,r,b,color):
        overlay.create_rectangle(x*scale,y*scale,r*scale,b*scale,fill=color,outline='')
    def sheet(mode):
        nonlocal dirty
        if overlay.mode==mode:hide();return
        hide();overlay.hovered=None;overlay.mode=mode
        drag.clear();state.keys.clear();state.play=False;dirty=True
        if mode==1:
            if state.flight:state.manual()
            ww,hh=W//2,H//2
            for j,epoch in enumerate(COMPARE):
                dx.render(state.cam,epoch,state.t,state.night,(ww,hh))
                image=tk.PhotoImage(data=dx.capture(None,(ww,hh)),format='PPM')
                overlay.images.append(image)
                x,y=(j%2)*640,(j//2)*360
                overlay.create_image(round(x*scale),round(y*scale),anchor='nw',image=image)
                bar(x,y+318,x+640,y+360,'#0d202b')
                annotation(x+17,y+338,str(YEARS[epoch]),23,gold,True,face='Segoe UI')
                annotation(x+96,y+338,NOTES[epoch][0],15,ivory,True)
                annotation(x+619,y+338,'历史示意'if epoch==0 else '形态推演' if epoch==3 else '开园节点'if epoch==5 else '现状近似',12.8,muted,False,'e')
            bar(639,0,641,720,bg)
            bar(1040,10,1267,39,bg)
            annotation(1153,24,'点选画面进入该年    ·    Esc 返回',12.5,ivory,False,'center')
        elif mode==3:guide()
        else:
            bar(0,0,1280,720,'#102430');bar(0,0,11,720,aqua)
            annotation(60,55,'潮 线 档 案    /    深 圳 湾     01',15,aqua,True)
            annotation(1219,55,'点击任意位置返回   ×',15,muted,False,'e')
            annotation(60,112,'我们能确定什么？',34,ivory,True)
            annotation(60,161,'把每个年代分开看。地图能告诉我们今天的形状，早年的岸线、建筑和植被只能逐步推测。',18,muted)
            rows=[
            ('01   地理底图','现状轮廓     ·     OpenStreetMap', '以经纬度投影到本地米制坐标。采用内湖、7 座小岛、岸线和 1,215 段道路与步道。宽度、坡度有估算。'),
            ('02   建筑高度','991 个轮廓     ·     按 B 后点选楼体','底图有 99 个高度字段、591 个楼层数据，其余估高。春笋 392.5 米，摄云石 52.3 米。'),
            ('03   历史岸线','1979   /   1998   /   2004     ·     约略位置','依据《热带地理》论文表 5 小幅历史影像判读。误差可能达数十至数百米，适合比较大范围围填变化。'),
            ('04   赛事与地标','2007   /   2013   /   2017   /   2019   /   2026','日期参考赛事档案、深圳市地名志及公园资料。2007、2013 内湖借用现状轮廓推演，普通楼宇按片区分期。'),
            ('05   场景细节','G  建筑导览    ·    6  双馆    /    7  北馆    /    8  南馆    /    9  钢构馆','展馆按设计与照片近似建模。坡道、水池、行人、车辆及植物为示意。按 V 漫步，WASD 移动，R 复位。')]
            for i,(a,b,c) in enumerate(rows):
                y=209+88*i
                bar(60,y,1220,y+.83,'#36515a')
                annotation(60,y+32,a,17,gold,True);annotation(277,y+29,b,17,ivory,True)
                annotation(277,y+58,c,15.1,'#c2d2d7')
            annotation(60,679,'© OpenStreetMap contributors    /    ODbL 1.0    ·    openstreetmap.org/copyright      /      资料链接收录于程序文件开头',14,muted)
        overlay.place(x=0,y=0,width=W,height=H)
        root.tk.call('raise',overlay._w)
    def choose(e):
        if overlay.mode==3:
            for l,t,r,b,i in gallery:
                if l<=e.x/scale<=r and t<=e.y/scale<=b:
                    visit(i);return
            if e.y/scale<71:hide()
            return
        if overlay.mode==1:
            epoch=COMPARE[(1 if e.x>=W/2 else 0)+(2 if e.y>=H/2 else 0)]
            state.go(epoch);state.pos=float(epoch);state.flight=None;state.zoomTo=state.cam[5]
        hide()
    def audit():
        nonlocal dirty
        hide();dx.audit=not dx.audit;dirty=True
    overlay.bind('<ButtonPress-1>',choose)

    def stop(*args):
        nonlocal running
        running=False
    def press(e):
        nonlocal stat,dirty
        key=e.keysym.lower()
        if key in state.keys:return
        if key=='escape':
            if overlay.mode or info.winfo_ismapped():hide()
            else:stop()
            return
        if key in ('c','5'):sheet(1);return
        if key=='m':sheet(2);return
        if key=='g':sheet(3);return
        if key=='l':toggle_labels();return
        if key=='6':plaza();return
        if key in ('7','8','9'):visit(int(key)-7);return
        if key=='b':audit();return
        if key=='h':lake();return
        if key=='v':scenery();return
        if key in ('control_l','control_r'):return
        if key in ('shift_l','shift_r'):
            state.keys.add(key);return
        if overlay.mode or info.winfo_ismapped():hide()
        if key in ('left','down','prior'):state.go(state.target-1)
        if key in ('right','up','next'):state.go(state.target+1)
        if key=='home':state.go(0)
        if key=='end':state.go(7)
        if key=='r':state.view(state.preset)
        if key=='t':state.light=1-state.light
        if key=='space':state.loop()
        if key in ['1','2','3','4']:state.view(int(key)-1)
        if key=='f':stat=not stat;dirty=True
        if key=='p':dx.reflect=not dx.reflect;dirty=True
        state.keys.add(key)
    def wheel(e):
        if e.delta:
            hide()
            if e.state&4:state.zoom(e.delta)
            else:state.wheel(e.delta)
        return 'break'
    def dragmove(e):
        if drag:
            if pointer and math.hypot(e.x-pointer[0],e.y-pointer[1])<3*scale:return
            pointer.clear();clear_note();dx.hot=None
            state.drag((e.x-drag[0])/scale,(e.y-drag[1])/scale)
            drag[:]=[e.x,e.y]
    def btn_down(e):
        drag[:]=[e.x,e.y];pointer[:]=drag;surface.focus_set()
    def btn_up(e):
        drag.clear()
        if dx.audit and pointer and math.hypot(e.x-pointer[0],e.y-pointer[1])<4*scale:
            state.play=False
            identify(e.x/W,e.y/H)
        elif pointer and math.hypot(e.x-pointer[0],e.y-pointer[1])<4*scale:
            click_place(e.x/W,e.y/H)
        pointer.clear()
    orbit_drag=[]
    def begin_orbit(e):
        hide();drag.clear();pointer.clear();surface.focus_set()
        state.pivot=None;orbit_drag[:]=[e.x,e.y]
    def move_orbit(e):
        if not orbit_drag:return
        state.orbit((e.x-orbit_drag[0])/scale,(e.y-orbit_drag[1])/scale)
        orbit_drag[:]=[e.x,e.y]
    def defocus(e):
        orbit_drag.clear()
        nonlocal tracking
        drag.clear();state.keys.clear();tracking=False
    def label(x,y,txt,size,col=ivory,bold=False,anchor='w',face='Microsoft YaHei UI'):
        return panel.create_text(x*scale,y*scale,anchor=anchor,text=txt,fill=col,
                    font=(face,-max(9,round(scale*size)),'bold' if bold else 'normal'))
    def line(x,y,u,v,c,th=1):
        return panel.create_line(x*scale,y*scale,u*scale,v*scale,fill=c,width=max(1,round(scale*th)))
    def rect(x,y,u,v,c):
        return panel.create_rectangle(x*scale,y*scale,u*scale,v*scale,fill=c,outline='')
    def dot(x,y,r,c):return panel.create_oval((x-r)*scale,(y-r)*scale,(x+r)*scale,(y+r)*scale,fill=c,outline='')
    def boxbutton(x,width,txt,active,action):
        c='#244653' if active else '#162f3c'
        rect(x,102,x+width,138,c)
        if active:rect(x,135.6,x+width,138,aqua)
        label(x+width/2,119,txt,14.2,(aqua if active else '#dbe6e6'),active,'center')
        hits.append((x,99,x+width,142,action))
    lo=513.;hi=1233.;gap=(hi-lo)/7.
    rail=None;pin=None;badge=None;fps='';lastDraw=None
    def draw_hud():
        nonlocal dirty,pin,rail,badge,lastDraw
        current=max(0,min(7,int(state.pos+.50)))
        sig=(current,state.target,state.preset,state.flying,state.light,state.play,stat,dx.reflect,dx.audit,dx.names,overlay.mode)
        changed=dirty or sig!=lastDraw
        if changed:
            dirty=False;lastDraw=sig;panel.delete('all');hits.clear()
            rect(0,0,1280,1,'#52726e')
            label(24,20,'回 潮   /   深 圳 湾',14,aqua,True)
            label(25,56,str(YEARS[current]),44,gold,True,face='Segoe UI')
            line(147,21,147,74,'#364c52')
            heading,desc=NOTES[current]
            if current==7 and state.preset not in (4,5,6,8,9,17,18):
                heading,desc='今日后海','按 H 看湖的往事，按 6 回到文化广场。'
            if current<3 and state.preset not in (0,1,2,3):desc='按 4 看当年的岸线，按 G 探索后来的地标。'
            if state.preset==20 and current in LAKE and not state.flying:heading,desc=LAKE[current]
            if current==7 and not state.flying and state.preset in (21,22,23):
                heading,desc={
                 21:('星光桥上  ·  1 / 3','按 T 看桥灯亮起，按 V 到风帆塔。'),
                 22:('湖岸风帆  ·  2 / 3','滚轮倒回赛场年代，按 V 走进文化广场。'),
                 23:('双馆坡道  ·  3 / 3','按住 W 上坡看春笋，S 返回，V 回星光桥。')
                }[state.preset]
            label(166,28,heading,19,ivory,True)
            label(166,60,desc,12.9,muted)
            if dx.audit:
                label(lo-17,22,'●  标注高度',13,'#51e8c8',True)
                label(lo+94,22,'●  按楼层估高',13,'#ffc169',True)
                label(lo+219,22,'●  其他估算',13,'#da9ce0',True)
                label(lo+329,22,'点击楼体查看原始编号',12.5,muted)
            else:
                label(lo-17,22,'历史场景推演    /    © OpenStreetMap contributors',12.8,muted)
            badge=label(1252,22,fps if stat and not dx.audit else ('© OpenStreetMap contributors' if dx.audit else '点地标  ·  滚轮换年  ·  Ctrl 滚轮变焦  ·  右拖环绕  ·  R 复位' if dx.names else '滚轮换年  ·  Ctrl 滚轮变焦  ·  右拖环绕  ·  L 显示标注'),13,gold,False,'e')
            line(lo,49,hi,49,'#365764',2)
            rail=line(lo,49,lo+state.pos*gap,49,'#d0bd92',2)
            for i,year in enumerate(YEARS):
                x=lo+i*gap
                dot(x,49,5.1 if i==state.target else 3.6,gold if i==state.target else '#73979b')
                label(x,72,str(year),16 if i==state.target else 15,gold if i==state.target else '#a8c0c4',True,'center',face='Segoe UI')
            pin=dot(lo,49,8.1,gold)
            line(24,91,1256,91,'#304552')
            for i,name in enumerate(SHOTS):
                boxbutton(24+94*i,87,str(i+1)+'  '+name,i==state.preset and not state.flying,lambda i=i:state.view(i))
            boxbutton(400,78,'V  漫步',state.preset in (21,22,23) and not state.flying,scenery)
            boxbutton(485,70,'T  '+('白天' if state.light else '夜景'),state.light,lambda:setattr(state,'light',1-state.light))
            boxbutton(562,83,'空格 '+('暂停' if state.play else '穿越'),state.play,state.loop)
            boxbutton(652,68,'C  同框',overlay.mode==1,lambda:sheet(1))
            boxbutton(727,68,'B  楼高',dx.audit,audit)
            boxbutton(802,67,'M  资料',overlay.mode==2,lambda:sheet(2))
            future=next((j for j in STORY if j>state.target),3)
            boxbutton(876,107,('H  去 '+str(YEARS[future])) if state.preset==20 else 'H  湖的往事',state.preset==20,lake)
            boxbutton(990,76,'6  双馆',state.preset==4 and not state.flying,plaza)
            boxbutton(1073,106,'G   地标导览',overlay.mode==3,lambda:sheet(3))
            boxbutton(1186,70,'L  标注',dx.names and not dx.audit,toggle_labels)
        if not changed and getattr(draw_hud,'oldpos',None)==state.pos:return
        draw_hud.oldpos=state.pos
        x=lo+state.pos*gap
        panel.coords(rail,lo*scale,49*scale,x*scale,49*scale)
        panel.coords(pin,(x-7.6)*scale,(49-7.6)*scale,(x+7.6)*scale,(49+7.6)*scale)
    def point(e):
        nonlocal tracking
        u=e.x/scale;v=e.y/scale
        if 468<=u<=1272 and 30<=v<=90:
            hide();tracking=True;state.go(round((u-lo)/gap));return
        for x0,y0,x1,y1,func in hits:
            if x0<=u<=x1 and y0<=v<=y1:
                if not (601<=u<=869 or 1073<=u<=1179):hide()
                func();return
    def dragbar(e):
        if tracking:
            state.go(round((e.x/scale-lo)/gap))
    def untrack(e):
        nonlocal tracking
        tracking=False
    def hand(e):
        u=e.x/scale;v=e.y/scale
        on=(470<u<1271 and 31<v<91) or any(x<u<i and y<v<j for x,y,i,j,f in hits)
        show_cursor('hand' if on else 'arrow')
    panel.bind('<ButtonPress-1>',point)
    panel.bind('<B1-Motion>',dragbar)
    panel.bind('<ButtonRelease-1>',untrack)
    panel.bind('<Motion>',hand)
    surface.bind('<Motion>',hover)
    surface.bind('<Leave>',lambda e:setattr(dx,'hot',None))
    surface.bind('<ButtonPress-1>',btn_down)
    surface.bind('<B1-Motion>',dragmove)
    surface.bind('<ButtonRelease-1>',btn_up)
    surface.bind('<ButtonPress-3>',begin_orbit)
    surface.bind('<B3-Motion>',move_orbit)
    surface.bind('<ButtonRelease-3>',lambda e:orbit_drag.clear())
    root.bind('<KeyPress>',press)
    root.bind('<KeyRelease>',lambda e:state.keys.discard(e.keysym.lower()))
    for widget in (surface,panel,root):widget.bind('<MouseWheel>',wheel)
    root.bind('<FocusOut>',defocus);root.protocol('WM_DELETE_WINDOW',stop)
    try:
        for i in range(1):
            state.render(dx);dx.wait()
        draw_hud()
        root.update_idletasks()
        if '--check-window' in sys.argv:
            root.attributes('-alpha',0.0)
            root.deiconify()
            root.update()
            # Only this process's own controls are exercised. No system input injection.
            if '--check-paint' in sys.argv:
                gdi=dll('gdi32.dll')
                getdc=pointerAPI.GetDC;releasedc=pointerAPI.ReleaseDC
                getdc.argtypes=[P];getdc.restype=P
                releasedc.argtypes=[P,P];releasedc.restype=I
                read=gdi.GetPixel;paint=gdi.SetPixel
                read.argtypes=[P,I,I];read.restype=U
                paint.argtypes=[P,I,I,U];paint.restype=U
                marker=0x67a3f0
                def probe(widget,put=False):
                    hwnd=widget.winfo_id();dc=getdc(hwnd)
                    try:
                        if put:paint(dc,6,6,marker)
                        return read(dc,6,6)
                    finally:releasedc(hwnd,dc)
                state.render(dx);draw_hud();root.update()
                assert dx.hits
                _,l,t,r,b,*_=dx.hits[0]
                for w0 in (surface,panel):
                    assert probe(w0,True)==marker
                for j in range(80):
                    i=j%4
                    for w0,X,Y in [(surface,(l+r)*.5 if i==2 else 342+j,(t+b)*.5 if i==2 else 291),
                                    (panel,420+j,119 if i==2 else 78)]:
                        w0.event_generate('<Motion>',x=round(X*scale),y=round(Y*scale),when='now')
                        root.update_idletasks()
                        assert probe(surface)==marker and probe(panel)==marker,('Unexpected background repaint',j,w0)
                    if i==2:assert dx.hot==dx.hits[0][0]
                print('PASS: 160 pointer events with zero viewport/toolbar background overwrites',flush=True)
            for j in range(7):
                surface.event_generate('<MouseWheel>',delta=-120,x=51,y=40,when='now')
                root.update()
            assert state.target==0,('wheel-down',state.target)
            for i in range(240):state.advance(1/60)
            assert state.pos==0
            for j in range(7):panel.event_generate('<MouseWheel>',delta=120,x=21,y=10,when='now')
            assert state.target==7,('wheel-up',state.target)
            for i in range(8):
                panel.event_generate('<ButtonPress-1>',x=round((lo+gap*i)*scale),y=round(48*scale))
                panel.event_generate('<ButtonRelease-1>',x=round((lo+gap*i)*scale),y=round(48*scale))
                assert state.target==i,('timeline',state.target,i)
                for j in range(50):
                    state.advance(1/60)
                    if j in (4,24,49):state.render(dx);dx.wait()
                draw_hud()
                dx.present();root.update()
            for i in range(4):
                panel.event_generate('<ButtonPress-1>',x=round((50+i*94)*scale),y=round(118*scale))
                assert state.preset==i
                draw_hud();root.update()
            sheet(1);root.update()
            assert len(overlay.images)==4 and overlay.mode==1
            overlay.event_generate('<ButtonPress-1>',x=10,y=10,when='now');root.update()
            assert state.target==0 and not overlay.mode
            sheet(2);root.update();assert overlay.mode==2
            audit();root.update();assert dx.audit and not overlay.mode
            def settle():
                for _ in range(180):
                    state.advance(1/60)
                    if not state.flight and state.pos==state.target and state.zoomTo==state.cam[5]:break
                assert state.flight is None and state.pos==state.target and state.cam[5]==state.zoomTo
            state.go(7);state.pos=7.;state.view(0);settle();state.render(dx);dx.wait();dx.present()
            assert locate(state.cam,7,.642,.4)[0]==529272473
            assert locate(state.cam,0,.642,.4) is None
            surface.event_generate('<ButtonPress-1>',x=int(.642*W),y=int(.4*H))
            surface.event_generate('<ButtonRelease-1>',x=int(.642*W),y=int(.4*H))
            root.update();assert info.winfo_ismapped()
            audit();plaza();settle();state.render(dx);dx.wait();dx.present();root.update()
            assert sorted(f[0] for f in dx.hits)==[0,1],dx.hits
            for i,l,t,r,b,ax,ay in dx.hits:
                x=int((l+r)*.5*scale);y=int((b+t)*.5*scale)
                surface.event_generate('<Motion>',x=x,y=y)
                surface.event_generate('<ButtonPress-1>',x=x,y=y)
                surface.event_generate('<ButtonRelease-1>',x=x,y=y)
                root.update()
                assert dx.hot==i and active[0]==i and info.winfo_ismapped(),(dx.hot,active)
                assert pin_pick(dx,ax,ay)==i
                hide()
            for i,p in enumerate(PLACES):
                sheet(3);root.update()
                assert len(overlay.images)==12 and overlay.mode==3
                l,t,r,b,idx=gallery[i]
                overlay.event_generate('<ButtonPress-1>',x=int(scale*(l+24)),y=int((t+66)*scale))
                root.update();settle();state.render(dx);dx.wait();dx.present();root.update()
                assert active[0]==i and info.winfo_ismapped() and not overlay.mode
                assert p.first<=state.pos<=p.last and state.preset==p.shot
                assert i in [h[0] for h in dx.hits],(p.tag,dx.hits)
                for obj in info.find_all():
                    if info.type(obj)=='text':
                        left,top,right,bot=info.bbox(obj)
                        assert left>0 and right<info.winfo_width() and top>=0 and bot<info.winfo_height(),(i,info.itemcget(obj,'text'),info.bbox(obj))
                if i in ALT:
                    info.event_generate('<ButtonPress-1>',x=round(54*scale),y=info.winfo_height()-round(32*scale));root.update()
                    settle();assert state.preset==ALT[i] and active[0]==i
                    if i<2:
                        state.render(dx);dx.wait()
                        assert 12+i in [z[0] for z in dx.hits],(i,dx.hits)
                        for l,t,r,b,fn in actions:
                            assert b*scale<=info.winfo_height()
                        z=next(z for z in dx.hits if z[0]==12+i)
                        click_place((z[1]+z[3])/2560,(z[2]+z[4])/1440)
                        assert active[0]==i and state.preset==ALT[i]
                info.event_generate('<ButtonPress-1>',x=round(280*scale),y=info.winfo_height()-round(32*scale));root.update()
                assert active[0]==(i+1)%len(PLACES)
            plaza();settle()
            for i in (True,False,True):
                if dx.names!=i:toggle_labels()
                state.render(dx)
                assert bool(dx.hits)==i
            for year in range(8):
                for cam in CAM:
                    cells=pin_layout(dx,cam,year)
                    for k,(i,l,t,r,b,*_) in enumerate(cells):
                        assert FEATURES[i].first<=year<=FEATURES[i].last
                        assert 0<l<r<1280 and 0<t<b<720
                        assert all(r<x or l>u or b<y or t>v for j,x,y,u,v,*q in cells[k+1:])
            assert locate(CAM[4],7,.68,.48)[0] in PLACES[0].ids
            assert locate(CAM[4],7,.38,.46)[0] in PLACES[1].ids
            for p in [3,5,7]:
                before=tuple(state.cam)
                panel.event_generate('<ButtonPress-1>',x=round(925*scale),y=round(116*scale))
                assert state.target==p and state.preset==20
                if p==3:
                    state.advance(.032)
                    assert tuple(state.cam)!=before and tuple(state.cam)!=CAM[20]
                settle();state.render(dx);dx.wait();draw_hud();root.update()
                assert tuple(state.cam)==CAM[20] and 6 in [v[0] for v in dx.hits]
            surface.event_generate('<MouseWheel>',delta=120,state=4,x=90,y=86,when='now')
            settle()
            assert state.cam[5]>CAM[20][5] and state.pos==7
            surface.event_generate('<ButtonPress-3>',x=220,y=220)
            surface.event_generate('<B3-Motion>',x=345,y=228,state=1024)
            surface.event_generate('<ButtonRelease-3>',x=345,y=228)
            assert state.pivot and state.cam[0]!=CAM[20][0]
            q=projected(state.cam,state.pivot[:3])
            assert math.hypot(q[0]-640,q[1]-360)<.001
            state.view(4);state.advance(.15);state.drag(22,3)
            assert state.flight is None
            state.view(4);settle()
            assert tuple(state.cam)==CAM[4]
            draw_hud();root.update()
            for idx in (21,22,23):
                panel.event_generate('<ButtonPress-1>',x=round(440*scale),y=round(116*scale))
                settle();state.render(dx);dx.wait();draw_hud();root.update()
                assert state.preset==idx and tuple(state.cam)==CAM[idx]
            state.keys.add('w')
            for _ in range(240):state.advance(1/60)
            assert state.trail>37 and state.cam[1]>3.9
            state.keys={'s'}
            for _ in range(240):state.advance(1/60)
            assert abs(state.trail-23)<.001
            state.keys.clear()
            print('PASS: three V presets and two-way walking on the planted roof',flush=True)
            print('PASS: same lens and coordinates for all 3 story eras, zoom + orbit, cancel flight, reset',flush=True)
            print('PASS: both culture picks, label clicks + hover, 12 stops, alternate angles, card bounds and navigation, eras, collision checks',flush=True)
            print('PASS: tower card / 14 wheel events, 8 timeline stops, 4 presets, source mode, reading sheet and matched four-date view',dx.adapter,W,H,flush=True)
            return
        state.preset=21;state.cam=list(CAM[21]);state.zoomTo=CAM[21][5]
        draw_hud()
        root.deiconify()
        root.update();root.lift()
        surface.focus_force()
        state.render(dx);dx.present()
        tick=time.perf_counter;last=stamp=deadline=tick()
        samples=[];start=last;announced=False;measure=('--measure' in sys.argv)
        total=[]
        while running:
            root.update()
            if not running:break
            if overlay.mode:
                draw_hud();time.sleep(.018)
                last=stamp=deadline=tick();samples.clear()
                continue
            if not root.winfo_ismapped():
                time.sleep(.11);last=stamp=deadline=tick();samples.clear()
                continue
            now=tick();dt=now-last;last=now
            if measure and now-start>12:break
            if measure and now-start<9:
                want=abs(7-int((now-start)/.69))
                if state.target!=want:surface.event_generate('<MouseWheel>',delta=120*(want-state.target),x=86,y=95)
            state.advance(dt)
            state.render(dx)
            res=dx.present()
            if res==0x087A0001:
                time.sleep(.073);last=stamp=deadline=tick();samples.clear()
                continue
            draw_hud()
            if dt>.001:
                samples.append(dt*1000)
                if measure:total.append(dt*1000)
            if not announced and now-start>.87 and '--signal' in sys.argv:
                with open(sys.argv[sys.argv.index('--signal')+1],'x',encoding='utf-8') as log:
                    json.dump(dict(started=True,visible=bool(root.winfo_viewable()),adapter=dx.adapter,
                              display=[surface.winfo_width(),surface.winfo_height()],render=[w,h],
                              present=res,frames=len(samples),era=YEARS[state.target],process=os.getpid(),
                              elapsed=round(now-start,3),meanFPS=round(1000*len(samples)/max(1,sum(samples)),1)),log)
                announced=True
            if now-stamp>=1 and samples:
                fps=f'{len(samples)*1000/sum(samples):.0f} FPS     /     {dx.actual[0]} × {dx.actual[1]}    ·    '+('标准模式' if dx.reflect else '省电模式')
                if stat:panel.itemconfigure(badge,text=fps)
                samples.clear();stamp=now
            deadline+=1/60
            slack=deadline-tick()
            if slack>.0002:time.sleep(slack)
            elif slack<-.011:deadline=tick()
        if measure and total:
            print('live',len(total),round(1000*len(total)/sum(total),2),round(sorted(total)[int(.95*len(total))],2),'ms p95',flush=True)
    finally:
        dx.close()
        root.destroy()

def main():
    data=mesh()
    if '--preview' in sys.argv:
        dx=DX(1280,720,data)
        try:
            for i,j,n in ((0,0,0),(1,3,0),(2,5,1),(0,7,0)):
                dx.render(CAM[i],j,6,n);dx.wait()
                dx.capture(f'Tideline_{YEARS[j]}_view{i+1}.png')
        finally:dx.close()
    else:gui(data)
if __name__=='__main__':
    try:main()
    except Exception as err:
        if sys.stderr is not None:raise
        dll('user32.dll').MessageBoxW(None,str(err),'回潮  ·  请确认 Python 和 Direct3D 11 可用',0x10)




