"""Fiktives Packmittellager. Zwei Kamerafahrten mit räumlicher Geometrie, 24 Vollbilder/s.
Aufruf: python hall.py 1 oder python hall.py 2. Optional --probe für ein Einzelbild.
Linux, EGL/Mesa, DejaVu Sans, Python 3.12, numpy, Pillow, moderngl 5.13.0, ffmpeg.
"""
import math, sys, subprocess, random, time
from pathlib import Path
import numpy as np
import moderngl as gl
from PIL import Image, ImageDraw, ImageFont
from math import sin,cos,pi
shot=int(sys.argv[1])
probe='--probe' in sys.argv
base=Path(__file__).parent
seconds=13 if shot==1 else 11
w,h=(1080,1080)
ctx=gl.create_standalone_context(backend='egl')
rng=random.Random(42)
# Texturen für Lagerplätze, Gebinde und die Bedienelemente des Fahrzeugs.
atlas=Image.new('RGB',(2048,2048),'white')
D=ImageDraw.Draw(atlas)
def printlabel(i,line,size,x,y,c,bold=True):
 f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
 D.text((512*(i%4)+x,256*(i//4)+y),line,fill=c,font=f,anchor='lm')
def rect(i,x,y,X,Y,col):
 a,b=512*(i%4),256*(i//4)
 D.rectangle((a+x,b+y,a+X,b+Y),fill=col)
def barcode(i,x,y,count,height):
 r=random.Random(4+i)
 for j in range(count):
  b=r.choice((1,2,3,5))
  rect(i,x,y,x+b,y+height,'#10212f');x+=b+r.choice((3,4,6))
for i in range(1,16):
 rect(i,0,0,511,255,'#004682')
 printlabel(i,'A %02d'%i,169,30,121,'white')
for i in [16,17,18]:
 rect(i,0,0,511,255,'#f6f6f1')
 printlabel(i,'PACKMITTEL',35,22,36,'#152940')
 printlabel(i,'LOT  27 184   |   CH   01',24,25,88,'#101924')
 barcode(i,23,120,63,72)
 printlabel(i,'0 1 6 0 2 0 9 1 0 0 0 3 5 3 1 9',19,22,221,'#101924',False)
for i in [19,20]:
 c=['#436579','#0066ce'][i-19]
 rect(i,0,0,511,255,'#f6f6f2');rect(i,0,0,511,11,c)
 printlabel(i,'V'+str(i-18),124,11,112,c)
 printlabel(i,'FALTSCHACHTEL',29,224,64,'#173953')
 printlabel(i,'CH    01428   /   0'+str(i-18),22,226,110,'#172634',False)
 barcode(i,227,140,34,54)
 printlabel(i,'DRUCKVERSION',19,26,221,'#102d46')
 printlabel(i,'0 0 3 5 1 2 8 0 0 0 3',16,229,218,'#172634',False)
rect(21,0,0,511,255,'#004094');printlabel(21,'04',218,96,125,'white')
rect(22,0,0,511,255,'#072135'); printlabel(22,'AGV   07',84,38,125,'white')
for i in [23,24]:
 rect(i,0,0,511,255,'#f0f1ec');printlabel(i,'A  04     |    0'+str(i-20),51,30,49,'#0a2344')
 barcode(i,26,110,62,93)
tex=ctx.texture(atlas.size,3,atlas.tobytes());tex.build_mipmaps();tex.anisotropy=8;tex.use(0)
prog=ctx.program(vertex_shader="""#version 330
uniform mat4 vp;
uniform vec3 travel;
in vec3 xyz,n,col;
in vec4 uv;
out vec3 P,N,C;out vec2 U;flat out float M;
void main(){
 P=xyz+travel*uv.w;N=n;C=col;M=uv.z;U=uv.xy;
 gl_Position=vp*vec4(P,1);
}
""",fragment_shader="""#version 330
uniform vec3 eye,travel;
uniform sampler2D paper;
uniform int shot;
in vec3 P,N,C;in vec2 U;flat in float M;
out vec4 color;
float hash(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float sq(float x){return x*x;}
void main(){
 vec3 n=normalize(N);vec3 v=normalize(eye-P); vec3 r=reflect(-v,n);
 vec3 base=C; vec3 q=P-travel;
 float d=length(P-eye);
 float noise=hash((P.xy+P.z*vec2(1.224,.71))*642.);
 float ao=1.;
 vec2 edge=abs(2*U-1.);
 float bevel=(1.-abs(n.z))*smoothstep(.976,1.,max(edge.x,edge.y));
 float sheen=.065;
 float metal=0.;
 if(M>=1.){
  vec2 a=vec2(mod(M,4.),floor(M/4.));
  base=texture(paper,(a+clamp(vec2(U.x,1.-U.y),.005,.995))/vec2(4,8)).rgb;
 }
 if(M==-2. && abs(n.z)<.5){
  // Kraftpapier mit gefalzten Kanten
  base*=1.-.15*bevel+.027*(noise-.5)+.009*sin(895.*P.z);
  ao*=.73+.27*smoothstep(0.,.23,U.y);
  ao*=.89+.11*smoothstep(0.,.12,min(U.x,1.-U.x));
  sheen=.016;
 }
 if(M==-3.){metal=1.;sheen=.26; base*=.96+.065*noise;}
 if(M==-6.){base*=.95+.06*sin((P.x+P.y)*37.+P.z*520.)+.024*noise;sheen=.018;}
 if(M==-5.){sheen=.23;}
 if(M==-7.){base*=.91+.09*noise;sheen=.12;}
 // Indirektes Licht und Umgebungsschatten zwischen den Regalen.
 float side=abs(P.x);float rack=smoothstep(1.97,2.47,side);
 float tier=mod(P.z-.17,1.68);
 if(P.z<8.58)ao*=1.-rack*(.13+.4*smoothstep(2.26,3.18,side)+.28*sq(tier/1.68)+.11*exp(-5.*tier));
 ao*=.72+.28*smoothstep(0.,.24,P.z);
 float bay=mod(P.y+1.5,3.)-1.5;
 vec3 key=normalize(vec3(-.91,-.44,1.35));
 float lum=.67+.23*n.z+.21*max(0.,dot(n,key))+.15*max(0.,dot(n,normalize(vec3(-P.x,-bay,8.4-P.z))));
 lum+=.065*sin(P.y*1.047+P.x*.72)+.033*cos(P.y*2.09);
 lum+=.07*pow(max(0.,1.-abs(P.y-6.)/8.),3.);
 // Diffuse Oberlichter und Spiegelungen im Epoxidboden.
 if(M==-1.){
  vec2 f=P.xy;
  vec2 ij=abs(fract(f/vec2(2.08,3.)+.5)-.5);
  vec2 fw=fwidth(f)/vec2(2.08,3.);
  float groove=1.-smoothstep(.0002,.0009+max(fw.x,fw.y),min(ij.x,ij.y));
  float u=abs(P.x);base*=.84;
  ao=1.-.38*smoothstep(1.42,2.43,u);
  ao*=1.-.22*exp(-5.*length(vec2(u-2.17,bay)));
  vec2 footprint=max(abs(q.xy)-vec2(.56,.68),0.);
  if(shot==1)ao*=1.-.84*exp(-5.*length(footprint))-.094*exp(-1.3*length(footprint));
  base*=1.-.21*groove+.04*(noise-.5)+.012*sin(f.x*5.+sin(f.y*8.));
  vec3 rp=P+r*(8.4/max(.01,r.z));
  float glint=exp(-sq((abs(rp.x)-1.18)/1.3))*exp(-sq((mod(rp.y,3.)-1.5)/1.55));
  base+=vec3(.075,.084,.093)*glint;
  base+=.018*vec3(.54,.73,.98)*(1.-smoothstep(1.3,2.45,u));
  if(shot==1)base*=1.-.21*exp(-2.4*length(max(abs(q.xy+vec2(0.,.73))-vec2(.5,.58),0.)));
  sheen=.03;
 }
 if(shot==1 && side<1.75 && P.z>.01){
  ao*=.86+.14*smoothstep(.12,.66,P.z);
  if(P.z>.515 && P.z<.74)ao*=.70+.30*smoothstep(.51,.8,P.z);
 }
 if(shot==2 && P.z>1.03 && P.z<1.11 && abs(P.y)<.5){
  float a=abs(mod(q.x+.50,1.)-.5);
  ao*=.44+.56*smoothstep(.35,.52,a);
 }
 if(shot==2 && P.z>=1.10 && abs(P.y)<.41){ao*=.77+.23*smoothstep(1.10,1.22,P.z);}
 vec3 sun=vec3(.93,.978,1.05)+.088*vec3(1.,.61,.21)*max(0.,-n.x);
 vec3 clr=base*lum*ao*sun;
 vec3 halfV=normalize(key+v);
 float stripe=exp(-29.*sq(r.z-.77))*(.3+.7*sq(cos(r.x*5.)));
 float spec=pow(max(dot(n,halfV),0.),36.)+.48*stripe+metal*(.32+.35*cos(11.*r.z+2.*r.x));
 clr+=sheen*(spec+pow(1.-max(0.,dot(n,v)),4.)*.38)*vec3(.86,.95,1.)*ao;
 if(M==-4.)clr=C*1.35;
 if(shot==1 && P.z>.507 && P.z<.525 && n.z>.7)clr*=.76+.22*smoothstep(.42,.60,abs(q.x));
 if(shot==2 && P.z>1.11 && P.z<1.625 && abs(P.y)<.4)clr*=.97;
 if(shot==1 && P.z>1.065 && P.z<1.335 && abs(q.y+.55)<.01)clr*=.97;
 if(M==-5.)clr+=.065*bevel;
 clr=mix(clr,vec3(.69,.81,.93),min(.39,.007*d+.00037*d*d));
 clr=clamp(1.08*clr-.034,0.,1.);
 color=vec4(clr,1.);
}""")
# Achsen x quer, y entlang der Gasse, z nach oben. Alle Masse in Metern.
B=[]
moving=0
def quad(a,b,c,d,n,col,m,norm=None):
 rgb=tuple(t/255 for t in bytes.fromhex(col))
 pts=[a,b,c,d]
 for i in (0,1,2,0,2,3):
  B.append((*pts[i],*(norm[i] if norm else n),*rgb, int(i in [1,2]),int(i>1),m,moving))
def box(x,y,z,w,l,h,col,m=0):
 x0,x1=x-w/2,x+w/2;y0,y1=y-l/2,y+l/2;z0,z1=z-h/2,z+h/2
 p=(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)
 for n,i in (((0,-1,0),'0154'),((1,0,0),'1265'),((0,1,0),'2376'),((-1,0,0),'3047'),((0,0,1),'4567'),((0,0,-1),'3210')):
  quad(*(p[int(k)] for k in i),n,col,m)
def cylinder(x,y,z,r,h,ax,col,m=-3,k=32):
 def pair(t,sgn):
  a=[cos(t),sin(t)];a.insert(ax,0)
  v=[c+r*n for c,n in zip([x,y,z],a)];v[ax]+=sgn*h/2
  return tuple(v),tuple(a)
 for j in range(k):
  p,n=pair(2*pi*j/k,-1);q,l=pair(2*pi*(j+1)/k,-1)
  s,_=pair(2*pi*(j+1)/k,1);t,_=pair(2*pi*j/k,1)
  quad(p,q,s,t,n,col,m,[n,l,l,n])
  for sg,i,b in [(-1,p,q),(1,s,t)]:
   f=[x,y,z];f[ax]+=sg*h/2;u=[0,0,0];u[ax]=sg
   quad(f,i,b,f,u,col,m)
def plate(x,y,z,w,h,m,side=0):
 a=(0,side*w/2) if side else (w/2,0)
 def p(k,t):return (x+k*a[0],y+k*a[1],z+t*h/2)
 quad(p(-1,-1),p(1,-1),p(1,1),p(-1,1),(side,0 if side else -1,0),'ffffff',m)
def rounded(x,y,z,w,l,h,c,r,m=0):
 p=[]
 for j in range(4):
  a=(w/2-r)*(1 if j in [0,3] else -1);b=(l/2-r)*(1 if j<2 else -1)
  for i in range(7):
   t=j*pi/2+i*pi/12
   p.append((x+a+r*cos(t),y+b+r*sin(t),(cos(t),sin(t),0)))
 for (a,b,n),(u,v,l1) in zip(p,p[1:]+p[:1]):
  f=z-h/2;g=z+h/2
  quad((a,b,f),(u,v,f),(u,v,g),(a,b,g),n,c,m,[n,l1,l1,n])
  for q,t in ((f,-1),(g,1)):quad((x,y,q),(a,b,q),(u,v,q),(x,y,q),(0,0,t),c,m)
steel='a8b8c5';white='f5f7fc';blue='0755a5';navy='063665';black='19202b';safety='ffba20';wood='c29b70'
def pallet(x,y,z,front=False):
 for i in [-.46,0,.46]:
  box(x+i,y,z+.011,.14,1.15,.022,wood,-6)
  for j in [-.49,0,.49]:box(x+i,y+j,z+.066,.14,.14,.09,'b48e68',-6)
 for j in [-.49,0,.49]:box(x,y+j,z+.123,1.06,.14,.024,wood,-6)
 for i in range(7):box(x-.465+i*.155,y,z+.146,.128,1.15,.022,'d5ad78',-6)
 c=rng.choice(['d3ab80','d8ad7d','d9b28c','bc9163','f5f3ed','e3c198'])
 if front:c='d5a471'
 for k in range(3):
  for i in [-1,1]:
   yy=y+.274*i; zz=z+.346+k*.385
   box(x,yy,zz,1.014,.54,.375,c,-2)
   if front:
    box(x,yy,zz+.17,.058,.543,.036,'b18452')
    box(x,yy,zz+.189,.058,.54,.004,'bf905d')
    if i<0:plate(x+.08,yy-.272,zz,.308,.154,16)
   face=1 if x<0 else -1
   plate(x+face*.509,yy,zz+.005,.196,.098,16,face)
 for a in [-.35,.35]:
  box(x+a,y,z+.733,.028,1.098,1.154,blue if front else 'ad895e',-5)
  box(x+a,y,z+1.313,.028,1.098,.009,blue if front else 'ad895e',-5)
 if front:
  plate(x-.158,y-.552,z+.78,.255,.128,24)
# Halle, gekennzeichnete Stellplätze, Metallprofile, Unterzüge und Lichtbänder.
box(0,6,-.055,13,40,.11,'acb5bd',-1)
for side in [-1,1]:
 for k in range(-2,7):
  y=3*k
  for x in [2.16,3.53]:
   box(side*x,y,4.3,.106,.135,8.6,blue,-5)
   box(side*x,y,.031,.20,.22,.06,steel,-3)
   box(side*x,y,.28,.16,.19,.49,safety,-5)
  if k==6:continue
  for j in range(5):
   z=.11+1.68*j
   box(side*2.845,y+1.50,z+.025,1.35,2.95,.062,steel,-3)
   box(side*2.16,y+1.50,z,.103,2.91,.126,'63809a',-3)
   box(side*2.16,y+1.50,z+.05,.113,2.91,.022,'60a5d1',-5)
   for l in [.75,2.25]:
    if rng.random()>.10:pallet(side*2.845,y+l,z+.06)
    plate(side*2.103,y+l,z,.23,.105,23,-side)
   for off in [.1,.32,.54,.76,.98,1.2,1.42]:
    box(side*2.105,y,z+off,.008,.033,.065,'082947')
   a=(side*2.16,y,z+.06);b=(side*3.53,y,z+1.57)
   quad(a,b,(b[0],y,b[2]+.079),(a[0],y,a[2]+.079),(0,-1,0),steel,-3)
  box(side*2.031,y-.10,2.944,.57,.05,.31,white)
  plate(side*2.031,y-.126,2.944,.552,.286,k+4)
  for dz in (1.79,3.47,5.15,6.83):
   box(side*2.152,y,dz,.15,.27,.199,blue)
   for o in [-.084,.084]:box(side*2.072,y+o,dz,.02,.028,.027,steel,-3)
 box(side*1.648,5.5,.003,.058,28,.005,safety)
 for i in range(-6,18):box(side*1.56,i,.003,.025,.42,.005,'f5ffff')
 box(side*4,5,4.3,.15,30,8.65,'d6e5ee')
 for y in range(-6,18,3):
  box(0,y,8.72,8,.21,.25,steel,-3)
  box(side*1.22,y+1.5,8.46,.171,2.63,.09,'9eb7cb')
  box(side*1.22,y+1.5,8.41,.146,2.59,.016,'ddf6ff',-4)
  box(side*1.22,y+1.5,8.67,.022,.026,.36,'b7bfc9')
 for x in [.5,.59,2.0]:box(side*x,5,8.655,.051,30,.054,'9eacb8',-3)
box(0,18.44,4.39,10,.13,8.78,'d0dae5')
box(0,18.31,1.78,3.58,.18,3.58,'153657')
for j in range(16):
 box(0,18.18,.111+j*.219,3.31,.102,.207,'91a5ba',-3)
 if j==8:
  for x in (-1,0,1):box(x,18.121,.111+j*.219,.8,.022,.161,'293949')
plate(0,18.20,4.63,1.62,.81,21)
for x in [-1.94,1.94]:
 cylinder(x,17.84,.56,.077,1.12,2,safety,-5)
 for z in (.68,1.):cylinder(x,17.84,z,.078,.11,2,'233344',0)
box(0,6,8.94,10,33,.12,'e6eff6')
hall_end=len(B)
if shot==1:
 moving=1
 for s in [-1,1]:
  for y in [-.506,.506]:
   cylinder(s*.497,y,.142,.141,.158,0,black,0)
   cylinder(s*.578,y,.142,.074,.009,0,steel,-3)
 rounded(0,0,.165,1.23,1.51,.16,black,.118)
 rounded(0,0,.221,1.316,1.59,.156,blue,.153,-5)
 rounded(0,0,.304,1.32,1.61,.024,'3edaff',.14,-4)
 rounded(0,0,.381,1.326,1.616,.13,white,.135,-5)
 rounded(0,0,.461,1.287,1.52,.03,navy,.111)
 rounded(0,0,.495,1.15,1.30,.04,steel,.06,-3)
 for s in [-1,1]:
  for y in [-.4,.4]:
   box(s*.666,y,.38,.008,.117,.057,black)
  box(s*.44,-.811,.381,.126,.008,.048,'defcff',-4)
  box(s*.418,-.798,.198,.157,.022,.061,black)
  for x in range(5):box(s*(.362+.028*x),-.816,.198,.007,.01,.03,'53e1ff',-4)
  box(s*.664,.02,.24,.013,.39,.075,'203c5c')
  cylinder(s*.445,-.73,.462,.036,.027,2,'e84b24',0)
 plate(.0,-.81,.381,.238,.109,22)
 box(0,-.808,.191,.348,.07,.106,black)
 for x in [-.11,0,.11]:
  cylinder(x,-.844,.20,.03,.016,1,'718ba5',-3)
  cylinder(x,-.857,.20,.023,.018,1,'0b1b33',0)
 pallet(0,0,.516,True)
else:
 # Rollenbahn und beidseitige Führung, Farb- und Versionswechsel bei laufendem Band.
 for sign in [-1,1]:
  y=sign*.468
  box(0,y,.956,6.7,.069,.213,navy,-5)
  for z in [.89,1.043]:box(0,y,z,6.7,.078,.026,steel,-3)
  for x in [-2.53,-1.24,0,1.24,2.53]:
   box(x,y,.437,.112,.09,.853,steel,-3)
   box(x,y,.052,.2,.15,.092,black)
   box(x,y,.93,.153,.09,.14,blue)
   for dx in [-.049,.049]:cylinder(x+dx,y+sign*.05,.93,.017,.018,1,'cdd6df',-3,10)
 for i in range(-29,30):
  cylinder(i*.112,0,1.043,.054,.881,1,'b4c3ce',-3,24)
  cylinder(i*.112,-.498,1.025,.014,.033,1,'bbc9d4',-3,12)
 for x in [-1.69,1.69]:
  for y in [-.585,.585]:
   box(x,y,1.45,.118,.089,1.28,steel,-3)
   box(x,y,1.35,.147,.119,.167,navy)
   box(x,y-.063,1.36,.075,.007,.017,'3affc4',-4)
  box(x,0,2.05,.179,1.305,.139,white)
  box(x,0,1.96,.089,.78,.039,blue)
 moving=1
 for i in range(-7,8):
  c='4f7187' if i>=0 else '0066d2'
  rounded(i,0,1.36,.756,.622,.522,'eee9df',.012,-2)
  box(i,0,1.174,.758,.625,.066,c,-5)
  box(i,0,1.23,.758,.625,.008,c,-5)
  box(i,0,1.622,.756,.079,.003,'dbc8ae',-5)
  box(i,0,1.624,.756,.002,.001,'756d56')
  for j in (-1,1):
   box(i+j*.379,0,1.568,.003,.079,.113,'dbc8ae')
   plate(i+j*.38,0,1.375,.335,.168,16,j)
  plate(i,-.314,1.417,.58,.286,19 if i>=0 else 20)
B=B[hall_end:]+B[:hall_end]
vbo=ctx.buffer(np.asarray(B,dtype='f4').tobytes())
vao=ctx.vertex_array(prog,[(vbo,'3f 3f 3f 4f','xyz','n','col','uv')])
fb=ctx.simple_framebuffer((w,h),components=4,samples=4)
resolve=ctx.framebuffer(ctx.texture((w,h),4),ctx.depth_texture((w,h)))
# Tiefenschärfe. Der Fokus folgt der Palette bzw. den Faltschachteln.
final=ctx.simple_framebuffer((w,h),components=4)
post=ctx.program(vertex_shader="""#version 330
out vec2 texcoord;
void main(){texcoord=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2*texcoord-1.,0.,1.);}
""",fragment_shader="""#version 330
in vec2 texcoord; uniform sampler2D rgb,zdepth;
uniform float focus,aperture;out vec4 pix;
void main(){
 vec2 tc=texcoord;
 float z=.16032/(1.004-(texture(zdepth,tc).r*2.-1.));
 float radius=aperture*max(0.,1.-focus/z);
 vec3 c=texture(rgb,tc).rgb;
 if(radius>.42){
  const mat2 rotate=mat2(-.73737,.67549,-.67549,-.73737);
  vec2 q=vec2(.00021,0.)*radius;
  for(int i=0;i<19;i++){q=rotate*q;c+=texture(rgb,tc+q*sqrt(float(i+1))).rgb;}
  c*=.05;
 }
 c*=1.03-.23*dot(tc-.5,tc-.5);
 pix=vec4(c,1.);
}""")
post['rgb']=1;post['zdepth']=2
resolve.depth_attachment.compare_func=''
resolve.color_attachments[0].use(1);resolve.depth_attachment.use(2)
filter_vao=ctx.vertex_array(post,[])
fb.use();ctx.enable(gl.DEPTH_TEST)
def norm(x):return x/np.linalg.norm(x)
def camera(eye,target,fov):
 z=norm(np.array(eye)-target);x=norm(np.cross([0,0,1],z));y=np.cross(z,x)
 view=np.eye(4);view[:3,:3]=[x,y,z];view[:3,3]=-view[:3,:3]@eye
 s=1/math.tan(pi*fov/360.)
 proj=np.array([[s*h/w,0,0,0],[0,s,0,0],[0,0,-1.004,-.16032],[0,0,-1,0]])
 prog['vp'].write(np.array((proj@view).T,dtype='f4').tobytes())
 prog['eye'].value=tuple(eye)
prog['shot'].value=shot
def render(t):
 u=t*t*(3-2*t)
 if shot==1:
  pos=(.21,10.55-11.9*t,0)
  camera((-1.01+.49*sin(t*pi),pos[1]-(5.07-2.49*u),3.05-1.96*u),np.array((.20,pos[1]+.49-.34*u,1.48-.45*u)),57.-5*u)
 else:
  pos=(-2.84+6.67*t,0,0)
  camera((-1.03+1.88*u,-1.67-.25*sin(pi*t),1.85+.23*sin(pi*t)),np.array((-.03+.2*t,0.,1.326)),43.8)
 prog['travel'].value=pos
 fb.use();fb.clear(.76,.85,.94);vao.render()
 ctx.copy_framebuffer(resolve,fb)
 final.use();final.clear()
 post['aperture']=3.6 if shot==1 else 9.5
 post['focus']=5.3-2.45*u if shot==1 else 2.26
 filter_vao.render(vertices=3)
 return final.read(components=3,alignment=1)
start=time.time()
if probe:
 for i,t in enumerate([.03,.52,.96]):
  Image.frombytes('RGB',(w,h),render(t),'raw','RGB',0,-1).save(base/f'probe{shot}_{i}.jpg',quality=95)
else:
 out=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-an','-vf','vflip,format=yuv420p','-c:v','libx264','-threads','2','-preset','fast','-crf','19','-movflags','+faststart',str(base/f'Lager{shot}.mp4')],stdin=subprocess.PIPE)
 for i in range(seconds*24):
  out.stdin.write(render(i/(seconds*24-1)))
  if not i%60:print(i,time.time()-start,flush=True)
 out.stdin.close();assert out.wait()==0
print('Sekunden',time.time()-start)
