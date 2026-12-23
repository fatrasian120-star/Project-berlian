// end = detik akhir adegan, mengikuti jeda narasi (audio.mp3, 46,3 dtk)
const A=(role,x,z,e,L,R,h=2.2,from,m0,m1)=>({role,x,z,e,L,R,h,from,m0,m1});
const I=(a,item,hand=0,until)=>({...a,item,hand,until});
const S=(end,o,c0,c1,l0,l1,sky,actors,fx,night)=>({end,o,fx,night,sky,c0:[o+c0[0],c0[1],c0[2]],c1:[o+c1[0],c1[1],c1[2]],l0:[o+l0[0],l0[1],l0[2]],l1:[o+l1[0],l1[1],l1[2]],
 actors:actors.map(a=>({...a,x:o+a.x*.8,from:a.from&&[o+a.from[0],a.from[1]]}))});
export const SHOTS=[
 // 1 "Tahun 1872, dua sepupu membawa sekantong batu berkilau"
 S(6.83,0,[1.2,2.5,10.5],[-.3,2,8.2],[0,2,0],[0,1.7,0],'#2f5d5a',[I(A('hand1',-1,1.35,'sly','hold','down',2.2,[-4,2],1.2,3.6),'bag'),A('hand3',1.15,1.3,'smirk','down','hold',2.2,[4.2,2],1.6,4.2),A('he_suit',0,-.7,'smirk','down','down',2.7)],
  f=>{f.text('1872',0,3.75,-1,.75,0xffd25a,.1);f.flow('gem',26,[-.8,1.1,1.6],[0,1.2,.8],.8,1.1,4.2,true)}),
 // 2 "Para bankir langsung melongo. Taksirannya?"
 S(9.63,0,[-1.2,2.6,8],[.2,2.5,5.8],[0,2.2,0],[0,2.2,0],'#2f5d5a',[A('he_suit',-.75,-.3,'shock','up','up',2.8),A('buyer',1.2,-.2,'shock','hold','up',2.6)],
  f=>{f.flow('gem',30,[0,1.3,1],[0,1.2,1],.8,1.2);f.text('?',0,3.9,-.5,.8,0xffffff,2.2)}),
 // 3 "Seratus lima puluh ribu dolar!"
 S(14.13,40,[-1.6,2.2,9.2],[1,2.3,7.8],[0,2,0],[0,2,0],'#7fc4c0',[{...A('buyer',0,-.5,'proud','hold','eyelens',2.8),item:'lens',hand:1},A('hand1',-1.15,1.2,'grin','up','down',2)],
  f=>{f.text('$150.000',0,3.75,-.6,.55,0xffd25a,.15);f.flow('coin',16,[-1.5,3.4,.5],[-1.3,.2,1.8],.3,1.5,.5);f.flow('coin',16,[1.5,3.4,.5],[1.3,.2,1.8],.3,1.6,.7)}),
 // 4 "membeli permata murah": penjual di belakang meja, sepupu di depan meja (tidak menempel)
 S(16.35,40,[.9,2.9,10.2],[-.3,2.8,9.6],[0,1.55,.6],[0,1.55,.6],'#4f7f86',[I(A('x5',0,-.75,'sly','down','point',2.75),'bag',0),A('hand1',-1.35,2.25,'sly','down','point',2,[-3.4,2.3],0,.7),I(A('hand3',1.35,2.25,'wink','hold','down',2,[3.4,2.3],0,.7),'money',0)],
  f=>{f.text('MURAH!',0,3.75,-.5,.55,0xff6a4a,.6);f.flow('coin',12,[.9,1.2,2.1],[0,1.35,.3],.9,1,.6);f.flow('gem',10,[0,1.25,.5],[-.9,1.15,2.1],.9,1.1,.9)}),
 // 5 "lalu diam-diam menaburnya di ladang terpencil"
 S(19.23,80,[2.5,3.8,9.8],[-1.2,2,7.8],[0,1.1,0],[0,1.2,0],'#141432',[A('hand1',-.9,.2,'sly','down','throw',2.2,[-2.6,-.5],0,2),I(A('hand3',1.1,.5,'grin','dig','dig',2.2,[2.8,.8],0,1),'shovel')],
  f=>{f.flow('gem',24,[-.7,1.4,.3],[-.2,.1,1.8],1,.9);f.flow('coin',6,[1.2,.2,1],[2,.1,1.8],1,.7,1)},true),
 // 6 "Saat para bankir diajak ke sana"
 S(21.6,120,[-3.2,3,10.5],[-.6,2.1,8.6],[0,1.4,0],[0,1.5,0],'#9fd3f0',[A('hand1',-1.5,.8,'grin','down','point',2.2,[-4,.8],0,2),A('he_suit',.3,0,'smirk','down','down',2.4,[-6,0],0,2.3),A('buyer',1.7,-.6,'proud','down','down',2.5,[-5,-.6],0,2.4)],
  f=>{f.text('LADANG RAHASIA',0,4,-3,.4,0xfff0c8,.3);f.wagon(-2,-7,-.2,2.2);f.weed(1.8,-4,3);f.dust(-1.5,.5,0);f.dust(0,0,.9)}),
 // 7 "berlian, rubi, zamrud berserakan. Semua bersorak"
 S(27.48,120,[2.2,3.6,9.6],[-1,1.9,7.2],[0,1,0],[0,1.7,0],'#9fd3f0',[I(A('he_suit',-1.2,.4,'laugh','dig','dig',2.4),'pick'),A('buyer',1.2,0,'grin','point','up',2.5),I(A('hand3',-2.6,-1.6,'smirk','dig','dig'),'shovel')],
  f=>{f.flow('gem',22,[-.8,.1,1.6],[-1.6,.15,2],2.2,1.2,.2);f.flow('gem',22,[.6,.1,1.5],[1.6,.15,2],2.8,1.4,1.4);f.fall('confetti',150,4.1,1.8);f.text('BERLIAN',-.1,4.1,-1,.42,0xdff6ff,1);f.text('RUBI',-1,3.5,-.8,.42,0xff5a7a,2.3);f.text('ZAMRUD',.8,3.4,-.6,.42,0x45d68a,2.9);f.flow('coin',30,[0,1.4,1.2],[0,.1,2.4],1.6,1.3,4.4)}),
 // 8 "mengantongi ratusan ribu dolar dari para bankir"
 S(31.58,0,[1.8,2.4,9],[-.6,2,7.6],[0,1.7,0],[0,1.6,0],'#2f5d5a',[I(A('hand1',-1.15,1.1,'laugh','up','hold'),'money',0),I(A('hand3',1.15,1.1,'grin','hold','up'),'money',1),A('he_suit',0,-1,'sad','down','down',2.7)],
  f=>{f.flow('coin',26,[0,1.3,.2],[-1,1.1,1.4],1.3,1.3);f.flow('coin',26,[0,1.3,.2],[1,1.1,1.4],1.3,1.45,.2);f.fall('bill',80,.4,3.2);f.text('$$$',0,3.9,-.8,.6,0x7ee08a,.3)}),
 // 9 "kemudian mereka menghilang"
 S(33.06,120,[0,2.4,9],[1.2,2.6,10],[0,1.5,0],[1,1.5,0],'#f0b98a',[I(A('hand1',7,0,'wink','down','up',2.2,[-.8,.8],.05,1.35),'money'),I(A('hand3',8,-.5,'grin','down','down',2.2,[.6,.4],.05,1.4),'money',1)],
  f=>{f.weed(2,-4,5);f.dust(-.6,.8,.1);f.dust(.6,.5,.25);f.dust(2,.4,.55);f.dust(3.4,.2,.8)}),
 // 10 "Sampai seorang ahli geologi memeriksa ladang itu": jalan, jongkok meneliti, angkat ke mata
 S(37.0,120,[2.2,1.8,8.4],[.2,1.9,6.6],[0,1.4,0],[.1,1.45,0],'#f0b98a',[{...A('x11',-.3,.8,'sly','sample','inspect',2.5,[-3.6,.8],0,1.25),item:'lens',hand:1,item2:'stone'}],
  f=>{const C=[0x45d68a,0xff5a7a,0xffffff,0x5a8cf0,0xbff0ff];const rock=f.mesh(new OctahedronGeometry(1),0x9a5a38,0,.55,.22,.45);rock.position.set(f.o+.42,.3,.85);rock.scale.set(.45,.4,.35);
   for(let i=0;i<9;i++){const m=f.mesh(new OctahedronGeometry(1),C[i%5],.45,.07,.1,.07);m.position.set(f.o+.42+Math.sin(i*2.4)*.25,.64+(i%3)*.04,.9+Math.cos(i*2.4)*.14);f.up.push(t=>{m.rotation.y=t*2+i;m.material.emissiveIntensity=.3+.6*Math.max(0,Math.sin(t*6+i*1.7))})}
   [0,1,2,3].forEach(i=>f.gleam(.42+Math.sin(i*1.9)*.25,.7,1.1,.45,i*1.7));f.dust(-2,.8,.1)}),
 // 11 "permata itu mustahil muncul bersamaan di satu tempat"
 S(40.82,120,[-2,2.6,8.4],[1.4,2.2,6.8],[0,1.9,0],[0,1.8,0],'#e7a77a',[I(A('x11',-.9,.4,'sly','hold','point',2.5),'book'),A('he_suit',1.3,-.3,'panic','up','up',2.5)],
  f=>{[[0xffffff,-.7],[0xff5a7a,0],[0x45d68a,.7]].forEach(([c,x],i)=>{const m=f.mesh(G0(),c,.5,.25,.36,.25);f.up.push((t,q)=>{m.visible=q>i*.35;m.position.set(f.o+x,3.25+Math.sin(t*4+i)*.12,.6);m.rotation.y=t*2.5+i})});[-.7,0,.7].forEach((x,i)=>f.gleam(x+.08,3.4,.95,.9,i*1.3,i*.35));f.text('MUSTAHIL!',0,4.1,-.4,.5,0xff6a4a,1.5)}),
 // 12 "Penipuan terbongkar"
 S(42.1,120,[0,2,9.5],[0,2.2,7],[0,2.2,0],[0,2.2,0],'#8a2f2a',[A('hand1',-1.1,.5,'panic','up','up'),A('hand3',1.1,.5,'shock','up','up')],
  f=>{f.stamp(0,3.55,.3,.05);f.fall('confetti',30,.2,1.2);f.flow('gem',30,[0,1,1],[0,.1,2],2.6,1,0)}),
 // 13 "salah satu pelakunya pulang kampung, tak pernah dipenjara"
 S(46.3,160,[-2,2,9],[1.2,3.2,11.5],[0,1.6,0],[0,1.8,-1],'#8fc7e8',[I(A('hand1',-.2,.6,'proud','down','up',2.4,[-4,1.2],0,1.7),'money')],
  f=>{f.smoke(1.4,4.7,-4.3);f.text('PULANG KAMPUNG',0,4.7,-3,.38,0xfff0c8,.4);
   for(let i=0;i<6;i++){const b=f.mesh(Bx(),0x555a66,0,.09,1.9,.09);f.up.push((t,q)=>{const r=Math.min(1,Math.max(0,(q-2.5-i*.08)/.5));b.position.set(f.o+1.4+i*.3+r*r*(i-2)*.3,.95-r*r*.85,.4);b.rotation.z=r*r*(1.2+i*.1)*(i%2?1:-1)})}
   f.flow('coin',14,[-1.4,1.6,1],[-.9,.1,2],.6,1.6,1.8)})];
import {OctahedronGeometry,BoxGeometry} from 'three';
function G0(){return new OctahedronGeometry(1)} function Bx(){return new BoxGeometry(1,1,1)}
