# Dunia 3D dibuat di Blender -> world.glb  (blender -b -P world.py)
import bpy,math,random
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
M={}
def mat(h,glow=0):
    if (h,glow) not in M:
        m=bpy.data.materials.new(h+str(glow));m.use_nodes=True
        b=m.node_tree.nodes['Principled BSDF']
        c=[(int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1]
        b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=.85
        if glow: b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=glow
        M[(h,glow)]=m
    return M[(h,glow)]
P={}
def proto(k):
    if k not in P:
        if k=='box': bpy.ops.mesh.primitive_cube_add(size=1)
        if k=='cyl': bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=1,vertices=20)
        if k=='cone': bpy.ops.mesh.primitive_cone_add(radius1=.5,depth=1,vertices=14)
        if k=='ball': bpy.ops.mesh.primitive_ico_sphere_add(radius=.5,subdivisions=2)
        if k=='gem': bpy.ops.mesh.primitive_ico_sphere_add(radius=.5,subdivisions=1)
        o=bpy.context.object;P[k]=o.data;bpy.data.objects.remove(o)
    return P[k]
OX=0
def add(k,x,y,z,sx,sy,sz,c,rot=0,glow=0,name=None):
    # x=kanan, y=tinggi, z=ke arah kamera (koordinat three.js)
    me=proto(k).copy();me.materials.clear();me.materials.append(mat(c,glow))
    o=bpy.data.objects.new(name or k,me);bpy.context.collection.objects.link(o)
    o.location=(x+OX,-z,y);o.scale=(sx,sz,sy);o.rotation_euler=(0,0,rot)
    return o
def ground(c): add('box',0,-.25,0,30,.5,30,c)
def planks(y,c1,c2):
    for i in range(-14,15): add('box',i*.55,.01,0,.52,.03,14,c1 if i%2 else c2)
def lamp(x,y,z):
    add('cyl',x,y+.6,z,.03,1.2,.03,'2a2028');add('cone',x,y+.05,z,.6,.3,.6,'3c6e55');add('ball',x,y-.1,z,.22,.22,.22,'ffd58a',glow=3)
# 0: kantor bank
OX=0;planks(0,'8a5a3a','7a4c30')
add('box',0,2.4,-4,16,4.8,.3,'2f5d5a')
for i in range(-7,8): add('box',i*.9,.7,-3.8,.8,1.3,.1,'6b3f2a')
for x in (-3,3):
    add('box',x,2.9,-3.8,1.7,2,.12,'e9d9b0');add('box',x,2.9,-3.72,1.45,1.75,.08,'9fd0e8',glow=.6)
    add('box',x,2.9,-3.66,.08,1.75,.06,'e9d9b0');add('box',x,2.9,-3.66,1.45,.08,.06,'e9d9b0')
add('cyl',0,3.3,-3.75,1.1,.12,1.1,'e0b04a').rotation_euler=(math.pi/2,0,0)
add('box',0,.55,.5,3.2,1.1,.9,'5a3322');add('box',0,1.14,.5,3.5,.1,1.1,'7d4a2e')
for i in range(40): add('cyl',random.uniform(-1.5,-.7),1.22+.025*(i%6),.4+.12*(i%3),.14,.025,.14,'f2c14e')
for i in range(14): add('gem',random.uniform(-.35,.35),1.25,random.uniform(.35,.75),.11,.11,.11,random.choice(['bff0ff','e8fbff','d94f6a','4fc98a']),glow=.8)
add('ball',.75,1.35,.5,.45,.4,.45,'a8825a');add('cyl',.75,1.6,.5,.16,.14,.16,'8c6a46')
for x in (-4.2,4.2):
    add('box',x,1.6,-3.3,1.4,3.2,.6,'4a2c1e')
    for s in range(4):
        for b in range(8): add('box',x-.55+b*.16,.6+s*.75,-2.98,.12,.5,.1,random.choice(['b5452f','d9a441','3f6f9e','4f7d52']))
lamp(-1.8,4,-1);lamp(1.8,4,-1)
# 1: toko permata New York
OX=40;planks(0,'d8c9ae','c9b797')
add('box',0,2.6,-4,16,5.2,.3,'7fc4c0')
for x in (-4,-2,2,4):
    add('box',x,2.3,-3.75,1.3,2.6,.2,'f4ead2');add('box',x,2.3,-3.62,1.05,2.3,.1,'33606e')
    for s in range(3):
        add('box',x,1.5+s*.7,-3.5,1.05,.05,.35,'e0b04a')
        for k in range(4): add('gem',x-.36+k*.24,1.65+s*.7,-3.45,.14,.17,.14,random.choice(['bff0ff','e8fbff','d94f6a','4fc98a']),glow=.7)
add('box',0,.5,.5,3.4,1,.9,'f4ead2');add('box',0,1.04,.5,3.6,.08,1,'33606e')
add('box',0,1.12,.5,.9,.08,.55,'7a1f35')
for i in range(9): add('gem',-.3+(i%5)*.15,1.22,.4+.18*(i//5),.13,.15,.13,'e8fbff',glow=1,name='kilau')
lamp(-2,4.2,-.5);lamp(0,4.4,-2);lamp(2,4.2,-.5)
# 2 & 3: ladang berlian
for OX,sand,rock in ((80,'355e3c','443d5c'),(120,'5f9a3a','b5653f')):
    ground(sand)
    for i in range(14):
        x=-13+i*2+random.uniform(-.6,.6);h=random.uniform(2,5.5)
        add('cyl',x,h/2,-10-random.random()*3,random.uniform(2,3.5),h,2,rock,random.random())
        add('cyl',x,h+.15,-10.5,1.6,.35,1.4,rock)
    for i in range(130):
        x,z=random.uniform(-9,9),random.uniform(-8,4)
        if abs(x)<2.4 and z>-1.6: add('gem',x,.02,z+2.4,.09,.06,.09,rock)
        else: add('gem',x,.08,z,*(random.uniform(.15,.5),)*3,rock,random.random())
    for x in (-4.5,-3,3.4,5):
        z=random.uniform(-4,-1.5)
        add('cyl',x,.9,z,.32,1.8,.32,'3f7d52');add('ball',x,1.8,z,.34,.34,.34,'3f7d52')
        add('cyl',x+.35,1.2,z,.18,.7,.18,'3f7d52');add('ball',x+.35,1.55,z,.2,.2,.2,'3f7d52')
    for i in range(34):
        x,z=random.uniform(-1.8,1.8),random.uniform(.3,1.8)
        add('gem',x,.07,z,.1,.13,.1,random.choice(['bff0ff','e8fbff','d94f6a','4fc98a','5a8cf0']),glow=1.6,name='kilau')
    for x in (-1.3,1.4): add('ball',x,0,.9,.9,.4,.7,'8a5c38')
OX=80
add('ball',3.5,8,-13,2,2,2,'fff2c4',glow=2)
for i in range(70): add('gem',random.uniform(-10,10),random.uniform(5,14),-15,.07,.07,.07,'ffffff',glow=3,name='kilau')
add('cyl',-2.6,.35,-.3,.4,.6,.4,'2a2028');add('ball',-2.6,.75,-.3,.3,.3,.3,'ffb14a',glow=4)
OX=120
add('ball',-4,9,-14,2.4,2.4,2.4,'ffe08a',glow=2)
add('cone',-3.6,1,-2.6,2.6,2,2.6,'efe0c0');add('cyl',2.7,.7,-1,.05,1.4,.05,'6b3f2a');add('box',3,1.25,-1,.6,.4,.04,'d9483b')

OX=160;ground('7fa35a')
add('box',0,1.5,-4,4.6,3,2,'c98b5e');add('box',0,3.15,-4,5,.35,2.4,'7a3328');add('box',0,3.5,-4,3.8,.4,1.9,'7a3328');add('box',0,3.85,-4,2.4,.4,1.4,'7a3328')
add('box',0,.85,-2.95,.9,1.7,.1,'4a2c1e');add('ball',.28,.85,-2.85,.12,.12,.12,'f2c14e')
for x in (-1.5,1.5): add('box',x,1.7,-2.98,.9,.9,.1,'ffd58a',glow=1);add('box',x,1.7,-2.9,.06,.9,.05,'4a2c1e')
for x in range(-8,9): add('box',x*.7,.45,-2.2,.12,.9,.12,'efe0c0') if abs(x)>2 else None
for x in (-4.6,4.4,-7,7): add('cyl',x,1,-4,.35,2,.35,'6b3f2a');add('ball',x,2.7,-4,2,2.2,2,'4f8f4a')
for i in range(70): add('gem',random.uniform(-6,6),.08,random.uniform(-1,3),.1,.16,.1,random.choice(['f2c14e','e86a7a','fff2c4']))

def pos(k,x,y,z,s,c,n=1,**kw):
    return add(k,x,y,z,*s,c,**kw)
def rnd(a,b): return random.uniform(a,b)
# bank: lis dinding, brankas, lampu gantung, bingkai, karpet, teralis, balok
OX=0
for i in range(-12,13): add('box',i*.55,4.95,-3.75,.3,.25,.25,'6b3f2a'); add('box',i*.55,1.45,-3.72,.5,.08,.1,'e0b04a')
add('box',0,.035,1.6,4.6,.03,2.6,'8f2f2f');add('box',0,.05,1.6,4.1,.02,2.15,'c9973f');add('box',0,.062,1.6,3.8,.02,1.85,'7a2430')
add('box',-2.45,1.1,-2.6,1.3,2.2,.8,'3a3f46');add('cyl',-2.45,1.3,-2.15,.55,.12,.55,'c9ced6').rotation_euler=(math.pi/2,0,0)
for a in range(4): add('box',-2.45,1.3,-2.05,.75,.06,.06,'e0b04a').rotation_euler=(0,a*math.pi/4,0)
for x,y in ((-1.3,2.9),(1.3,2.9),(-1.4,2.05),(1.4,2.05)):
    add('box',x,y,-3.8,.8,.65,.1,'e0b04a');add('box',x,y,-3.73,.66,.5,.06,'4a6a78');add('ball',x,y-.08,-3.69,.3,.3,.05,'d8b48a')
add('cyl',0,4.9,-1.2,.04,.8,.04,'e0b04a');add('cyl',0,4.5,-1.2,1.4,.07,1.4,'e0b04a')
for i in range(8):
    a=i*math.pi/4;x,z=.7*math.cos(a),-1.2+.7*math.sin(a);add('cyl',x,4.65,z,.07,.25,.07,'f4ead2');add('ball',x,4.83,z,.1,.16,.1,'ffd58a',glow=4)
for i in range(9):
    for k in range(3): add('box',1.0+.3*(i%3),1.22+.05*k,.3+.25*(i//3),.26,.045,.16,'8fbf7a')
add('cyl',-1.35,1.32,.85,.12,.26,.12,'1d2a3a');add('cone',-1.3,1.6,.85,.06,.5,.2,'f4ead2')
for i in range(6): add('box',rnd(-.6,.6),1.2,rnd(.6,.95),.35,.008,.25,'f4ead2',rot=rnd(-.5,.5))
# toko: ubin, tirai, timbangan, lampu gantung, kotak
OX=40
for i in range(-9,10):
    for k in range(-6,8):
        if (i+k)%2: add('box',i*.6,.035,k*.6,.6,.012,.6,'8fa8a4')
for x in (-5.2,5.2):
    for i in range(5): add('cyl',x+i*.22*(1 if x<0 else -1),2.4,-3.5,.3,4.8,.3,'7a1f35')
add('box',0,4.75,-3.6,11,.35,.4,'e0b04a')
for i in range(-8,9): add('box',i*.21,.5,.97,.07,.85,.05,'33606e')
add('cyl',1.25,1.4,.5,.05,.65,.05,'e0b04a');add('ball',1.25,1.76,.5,.12,.12,.12,'e0b04a')
for i in range(14): add('box',rnd(-1.6,-.8),1.15+rnd(0,.15),rnd(.3,.7),.22,.14,.18,random.choice(['7a1f35','1f4a55','c9973f']),rot=rnd(-.4,.4))
# ladang: rumput, semak, tulang, tong, pagar, tenda, gerobak tambang, lapisan tebing
for OX,night in ((80,True),(120,False)):
    g1,g2=('3d5a4a','4a6b52') if night else ('8a9a3f','b0a23c')
    for i in range(170):
        x,z=rnd(-9,9),rnd(-8,5)
        if abs(x)<1.8 and z>-.5: continue
        for j in range(4): add('cone',x+rnd(-.12,.12),.14,z+rnd(-.1,.1),.07,rnd(.2,.4),.07,random.choice([g1,g2]))
    for i in range(16):
        x,z=rnd(-8,8),rnd(-8,-3)
        for j in range(5): add('gem',x+rnd(-.3,.3),.25+rnd(0,.25),z+rnd(-.2,.2),.45,.4,.45,random.choice([g1,g2]))
    for i in range(14):
        x=-13+i*2
        add('cone',x+rnd(-.5,.5),.45,-9.2,rnd(1.6,2.6),rnd(.8,1.3),1.4,'5a5470' if night else 'c98455')
    for x in (-7,-6.2,-5.4,-4.6,4.6,5.4,6.2,7):
        add('box',x,.5,-1.8,.13,1,.13,'6b3f2a');add('box',x+.4,.75,-1.8,.85,.09,.07,'8a5a3a')
    for x,z in ((-3.4,-2.4),(-2.8,-2.8),(3.9,-2.3)):
        add('cyl',x,.45,z,.65,.9,.65,'8a5a3a')
        for h in (.2,.7): add('cyl',x,h,z,.69,.07,.69,'3a3f46')
    add('cone',3.2,.85,-4.5,2.4,1.7,2.4,'e8dcc0' if not night else '8a86a0');add('cone',3.2,.5,-3.6,.8,1,.3,'3a2a22')
    add('box',-2.2,.45,-4,1.2,.55,.7,'6b6f78')
    for dx in (-.4,.4): add('cyl',-2.2+dx,.2,-3.6,.4,.1,.4,'2a2028').rotation_euler=(math.pi/2,0,0)
    for i in range(10): add('gem',-2.2+rnd(-.45,.45),.78,-4+rnd(-.25,.25),.3,.25,.3,'8a6a5a')
    for i in range(3):
        x=rnd(-6,6);add('cyl',x,.07,rnd(2.5,4),.08,.6,.08,'efe6d2').rotation_euler=(0,math.pi/2,rnd(0,3))
# rumah: jalan setapak, cerobong, kusen, atap genteng, bunga, awan, bukit
OX=160
for i in range(14): add('box',rnd(-.15,.15),.03,-2.6+i*.45,.9,.04,.38,'b9ab90',rot=rnd(-.1,.1))
add('box',1.4,4.0,-4.3,.45,1.0,.45,'8a4a3a');add('box',1.4,4.55,-4.3,.58,.14,.58,'5a2a22')
for k,(y,wd) in enumerate(((3.32,5),(3.67,3.8),(4.02,2.4))):
    for i in range(int(wd/.28)): add('cyl',-wd/2+.14+i*.28,y-.13,-2.8-.2*k,.26,.12,.26,'9a4636')
for x in (-1.5,1.5):
    for dy in (-.5,.5): add('box',x,1.7+dy,-2.9,1.1,.1,.1,'f4ead2')
    add('box',x,1.08,-2.8,1.1,.22,.3,'6b3f2a')
    for i in range(6): add('ball',x-.45+i*.18,1.27,-2.75,.16,.16,.16,random.choice(['e86a7a','f2c14e','ffffff']))
for i in range(350): add('cone',rnd(-9,9),.1,rnd(-3,5),.06,rnd(.14,.28),.06,random.choice(['6f9a48','8fb85a']))
for x,y in ((-6,9),(5,11),(1,13)):
    for j in range(6): add('ball',x+j*.6,y+rnd(-.2,.3),-18,1.4,1,1,'ffffff',glow=.35)
for x in (-11,-3,6,13): add('ball',x,-1,-16,10,7,4,'5f8a52')

for OX,cols in ((80,('3f7048','4f8455','2f5a3a')),(120,('6fae42','86c04e','4f8a32'))):
    add('cyl',0,.012,1.1,4.6,.02,2.6,'8a5c38')
    for i in range(1100):
        x,z=random.uniform(-9,9),random.uniform(-7,5.5)
        if abs(x)<2.3 and -.3<z<2.5: continue
        for j in range(2): add('cone',x+random.uniform(-.08,.08),.09,z+random.uniform(-.08,.08),.05,random.uniform(.12,.3),.05,random.choice(cols))
    for i in range(70):
        x,z=random.uniform(-7,7),random.uniform(-4,5)
        if abs(x)<2.3 and -.3<z<2.5: continue
        add('gem',x,.13,z,.09,.07,.09,random.choice(['fff2c4','ffffff','f2c14e']))
    for i in range(12): add('ball',-12+i*2.2,0,-8.6,3.6,1.6,1.6,random.choice(cols))
for o in list(bpy.context.collection.objects):
    x,y,z=o.location.x,-o.location.y,o.location.z
    day=100<x<140
    if (day or 60<x<100) and y<-8.5 and o.data.materials and o.data.materials[0].name[:6] in ('b5653f','c98455','443d5c','5a5470') and z>.2:
        i=int(x*7.3)%4
        o.data.materials[0]=mat((['b0473a','d9713c','e89a4a','a8506a'] if day else ['4a3a7a','3a4a8a','5a3a70','33407a'])[i],0)
for OX,cols in ((80,('2a2a6a','3a2a70')),(120,('8a6ac0','6a7ad0'))):
    for i in range(9): add('cone',-22+i*5.5,2.6,-20,9,random.uniform(5,7.5),3,cols[i%2])
bpy.ops.export_scene.gltf(filepath='web/world.glb',export_format='GLB',export_apply=False)
