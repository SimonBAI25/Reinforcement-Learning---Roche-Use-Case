"""Zwei eigene 3D-Lagerszenen. Mit Blender 4.3 im Hintergrund rendern."""
import bpy, math, random, sys, os
from mathutils import Vector
from math import sin,cos,pi
args=sys.argv[sys.argv.index('--')+1:]
shot=int(args[0]); test=len(args)>1
base=os.path.dirname(os.path.realpath(__file__))
random.seed(448)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='BLENDER_WORKBENCH'
s.display.render_aa='5'
sh=s.display.shading
sh.light='STUDIO'
sh.studio_light='paint.sl'
sh.color_type='MATERIAL'
sh.show_cavity=True
sh.cavity_type='BOTH'
sh.curvature_ridge_factor=1.25
sh.curvature_valley_factor=1.02
sh.show_specular_highlight=True
sh.show_object_outline=False
sh.show_shadows=True
sh.shadow_intensity=.26
s.display.matcap_ssao_distance=.4

s.cycles.samples=3 if not test else 2
s.cycles.max_bounces=2
s.cycles.diffuse_bounces=1
s.cycles.glossy_bounces=1
s.cycles.use_denoising=False
s.cycles.use_adaptive_sampling=False
s.render.use_persistent_data=True
s.render.resolution_x=800;s.render.resolution_y=640;s.render.resolution_percentage=100
s.render.image_settings.file_format="PNG";s.render.image_settings.color_mode='RGB'
s.render.image_settings.compression=15
s.render.fps=15;s.frame_start=1;s.frame_end=151
s.view_settings.view_transform='Standard'
s.view_settings.look='None'
s.view_settings.exposure=.07
world=bpy.data.worlds.new("Oberlicht");s.world=world
world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.61,.74,.93,1)
world.node_tree.nodes['Background'].inputs[1].default_value=1.15
def mat(name,color,metal=0,rough=.46,glow=0):
 m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*color,1);m.metallic=metal;m.roughness=rough
 b=m.node_tree.nodes.get("Principled BSDF");b.inputs["Base Color"].default_value=(*color,1)
 b.inputs["Metallic"].default_value=metal;b.inputs["Roughness"].default_value=rough
 if glow:
  b.inputs["Emission Color"].default_value=(*color,1);b.inputs["Emission Strength"].default_value=glow
 return m
steel=mat('Aluminium',(.42,.52,.62),.63,.25);floor=mat('Boden',(.38,.46,.55),.13,.34)
navy=mat('Lack',(.012,.053,.133),.22);blue=mat('Neu',(.032,.23,.68),.1)
teal=mat('Petrol',(.008,.31,.34));coal=mat('Gummi',(.013,.02,.03));orange=mat('Orange',(.98,.18,.025),.12)
safety=mat('Gelb',(.97,.52,.012));white=mat('Papier',(.96,.96,.91));pale=mat('Weiss',(.72,.81,.92))
wood=mat('Palette',(.53,.30,.13));led=mat('Licht',(.75,.93,1),glow=4)
green=mat('Signal',(.01,1,.37),glow=4)
brown=[mat('Kraftpapier'+str(i),(.52+i*.042,.31+i*.03,.14+i*.024)) for i in range(4)]
tape=mat('Klebeband',(.65,.44,.24),0,.23)
def empty(n):
 e=bpy.data.objects.new(n,None);s.collection.objects.link(e);return e
cache={}
batches={}
def box(x,y,z,w,d,h,m,parent=None,b=0,angle=(0,0,0)):
 key=(w,d,h,m,b)
 if not b and not any(angle):
  verts,faces=batches.setdefault((parent,m),([],[]))
  n=len(verts)
  verts.extend([(x+i*w/2,y+j*d/2,z+k*h/2) for i,j,k in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]])
  faces.extend([tuple(n+i for i in f) for f in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]])
  return
 if key not in cache:
  mesh=bpy.data.meshes.new(m.name)
  mesh.from_pydata([(i*w/2,j*d/2,k*h/2) for i,j,k in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
  mesh.materials.append(m);cache[key]=mesh
 ob=bpy.data.objects.new(m.name,cache[key]);s.collection.objects.link(ob)
 ob.location=(x,y,z);ob.parent=parent;ob.rotation_euler=angle
 if b:
  v=ob.modifiers.new("Kante",'BEVEL');v.width=b;v.segments=3
 return ob
def cyl(x,y,z,r,h,m,par=None,angle=(0,pi/2,0)):
 bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r,depth=h,location=(x,y,z),rotation=angle)
 ob=bpy.context.object;ob.parent=par;ob.data.materials.append(m)
 for f in ob.data.polygons:f.use_smooth=len(f.vertices)==4
 return ob
def label(text,x,y,z,size,m,par=None,angle=(pi/2,0,0)):
 t=bpy.data.curves.new(text,'FONT');t.body=text;t.align_x='CENTER';t.align_y='CENTER';t.size=size;t.extrude=.001
 o=bpy.data.objects.new(text,t);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=angle;o.parent=par
 t.materials.append(m)
def key(o,p,i):
 o.location=p;o.keyframe_insert(data_path='location',frame=i)
def lamp(x,y,z,power,w,col):
 d=bpy.data.lights.new('Licht','AREA');d.energy=power;d.shape='DISK';d.size=w;d.color=col
 o=bpy.data.objects.new('Licht',d);s.collection.objects.link(o);o.location=(x,y,z)
def pallet(x,y,z,p=None):
 for j in [-.46,0,.46]:box(x,y+j,z+.055,1.05,.105,.11,wood,p)
 for i in range(6): box(x-.465+i*.186,y,z+.132,.16,1.12,.044,wood,p)
def load(x,y,z,p=None,face=0):
 pallet(x,y,z,p)
 m=random.choice(brown)
 for k in range(3):
  for j in [-.267,.267]:
   zz=z+.326+.355*k
   box(x,y+j,zz,.98,.519,.346,m,p,.009 if p else 0)
   if face:
    xx=x+.492*face
    box(xx,y+j+.045,zz,.003,.196,.108,white,p)
    box(xx+face*.003,y+j+.045,zz+.023,.002,.15,.018,navy,p)
    box(xx+face*.003,y+j+.041,zz-.018,.002,.102,.022,coal,p)
   else:
    box(x+.18,y+j-.262,zz,.26,.003,.152,white,p)
    box(x+.18,y+j-.265,zz+.029,.194,.002,.022,teal,p)
    for q in range(8):box(x+.11+q*.019,y+j-.265,zz-.031,.004*(1+q%3),.002,.04,coal,p)
 for a in [-.31,.31]:
  box(x+a,y,z+.69,.032,1.064,1.09,teal if p else tape,p)
  box(x+a,y,z+1.215,.032,1.064,.012,teal if p else tape,p)
# Hallenboden und Regale
box(0,7,-.12,21,51,.235,floor)
for side in [-1,1]:
 for k in range(-3,7):
  y=3*k
  for x in [2.2,3.5]:
   box(side*x,y,4,.116,.112,8,navy)
   box(side*x,y,.29,.174,.163,.58,safety)
  if k==6:continue
  for level in range(5):
   h=level*1.59+.12
   for x in [2.2,3.5]: box(side*x,y+1.5,h,.1,2.96,.135,orange)
   box(side*2.84,y+1.5,h+.039,1.24,2.95,.046,steel)
   for j in [.78,2.22]:
    if random.random()<.88:load(side*2.84,y+j,h+.066,None,-side)
    box(side*2.14,y+j,h,.013,.4,.099,white)
   box(side*2.84,y,h+.81,.06,.066,1.96,steel,angle=(0,side*(-1)**level*.67,0))
  if k>-2:
   box(side*2.19,y-.068,2.95,.48,.06,.68,navy)
   label('A%02d'%(k+2),side*2.19,y-.104,2.95,.205,white)
 box(side*1.68,4,.003,.084,35,.009,safety)
 for j in range(-7,17):box(side*1.54,1.6*j,.002,.033,.69,.008,white)
 box(side*4.7,4,4.1,.16,32,8.2,pale)
for k in range(-3,7):
 box(0,k*3,8.18,9.5,.17,.19,steel)
 for x in [-1.1,1.1]:box(x,3*k+1.5,8,.145,2.68,.045,led)
box(0,18.3,4.2,10,.2,8.45,pale)
box(0,18.15,1.86,3.86,.2,3.73,navy)
for i in range(14):box(0,18.03,.17+.246*i,3.58,.07,.23,steel)
label("04",0,17.99,4.6,1.16,navy)
for y in [-5,1,7,13,17]:lamp(0,y,7.8,1100,5.5,(.83,.91,1))
cam=bpy.data.cameras.new('Tracking');obj=bpy.data.objects.new('Kamera',cam)
s.collection.objects.link(obj);s.camera=obj;cam.lens=31
def view(i,p,target):
 key(obj,p,i);obj.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler();obj.keyframe_insert(data_path='rotation_euler',frame=i)
if shot==1:
 car=empty('Autonomer Ladungstraeger')
 box(0,0,.205,1.29,1.64,.32,navy,car,.075)
 box(0,0,.31,1.315,1.66,.23,safety,car,.064)
 box(0,0,.455,1.21,1.39,.09,steel,car,.026)
 box(0,-.837,.3,.85,.018,.147,coal,car,.008)
 box(0,-.85,.32,.52,.018,.025,green,car)
 box(0,-.859,.26,.17,.019,.052,navy,car)
 for side in [-1,1]:
  box(side*.537,-.838,.29,.087,.015,.07,led,car)
  for y in [-.49,.49]:
   cyl(side*.55,y,.152,.148,.16,coal,car)
   cyl(side*.633,y,.152,.074,.011,steel,car)
 load(0,0,.505,car)
 key(car,(.42,8.6,0),1);key(car,(.42,-1.96,0),151)
 for i,p,t in [(1,(-.96,-.6,3.57),(.25,6.5,1.7)),(76,(-.61,-1.45,2.3),(.2,3.7,1.22)),(151,(-.82,-4.75,1.47),(.4,-1.6,1.03))]:view(i,p,t)
 lamp(-1.3,-3,4.3,360,3.8,(1,.79,.57))
else:
 # Rollenbahn entlang x, Kartons mit zwei unterschiedlichen Druckversionen
 for n in [-1,1]:
  box(0,n*.47,.94,4.2,.093,.21,navy)
  box(0,n*.47,1.054,4.2,.093,.03,steel)
  for x in [-1.5,.2,1.53]:
   box(x,n*.45,.465,.11,.12,.93,steel)
   box(x,n*.45,.054,.19,.21,.108,coal)
 for j in range(35):
  cyl((j-17)*.119,0,1.014,.055,.87,steel,None,(pi/2,0,0))
 for q in range(8):
  c=empty('Karton')
  m=orange if q<4 else blue
  box(0,0,.245,.72,.62,.49,white,c,.015)
  box(0,0,.121,.725,.623,.096,m,c,.004)
  box(0,0,.003,.70,.618,.006,steel,c)
  box(0,0,.49,.718,.081,.006,pale,c)
  box(.21,-.313,.338,.195,.006,.107,pale,c)
  for n in range(16):
   box(.132+n*.0102,-.317,.336,.0024*(1+n%3),.002,.073,navy,c)
  label("V1" if q<4 else "V2",-.194,-.315,.32,.154,navy,c)
  for sign in [-1,1]:label("V1" if q<4 else "V2",sign*.362,0,.32,.12,navy,c,(pi/2,0,sign*pi/2))
  key(c,(1.17-q*.96,0,1.071),1);key(c,(6.03-q*.96,0,1.071),151)
 for side in [-1,1]:
  box(side*2.04,0,1.25,.16,1.5,2.5,steel)
  box(side*1.95,0,1.405,.05,.812,.7,coal)
  box(side*1.91,-.63,1.95,.08,.075,.122,green)
 lamp(-1.6,-1.9,3,90,3,(1,.87,.74))
 cam.lens=43
 cam.dof.use_dof=True;cam.dof.focus_distance=2.30;cam.dof.aperture_fstop=5
 view(1,(-1.22,-1.94,1.84),(-.12,0,1.33));view(151,(.94,-1.99,2.0),(.12,0,1.3))
for (par,m),(verts,faces) in batches.items():
 mesh=bpy.data.meshes.new(m.name)
 mesh.from_pydata(verts,[],faces);mesh.materials.append(m)
 o=bpy.data.objects.new(m.name,mesh);s.collection.objects.link(o);o.parent=par
for o in s.objects:
 if o.animation_data:
  for f in o.animation_data.action.fcurves:
   for k in f.keyframe_points:k.interpolation='LINEAR'
if test:
 s.frame_set(95);s.render.filepath=f'{base}/work{shot}.png';bpy.ops.render.render(write_still=True)
else:
 s.render.filepath=f'{base}/shot{shot}/';s.frame_end=150;s.frame_step=2;bpy.ops.render.render(animation=True)
