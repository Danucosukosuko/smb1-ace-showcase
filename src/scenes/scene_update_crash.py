"""Windows Update, cuelgue y pantallazo azul"""
from desktop_ui import *
from scene_game_window import ventana
def escena(s):
    d,cur=desk(s);s.mark("update");p=pop(d.copy(),6,4,24,{2:"WINDOWS UPDATE",4:"INSTALANDO 0001 DE 1985"[:22]},h=16) if 0 else pop(d.copy(),6,3,26,{2:"ACTUALIZANDO WINDOWS",4:"0001 DE 1985"},h=16,x_=False);s.paint(p);ding(s);n=0x2000+10*32+10
    s.wait(40);s.say("pc","NO APAGUE EL EQUIPO.",13,hold=16)
    for k in(2,3,4,9,58,377):s.str(n,txt("%04d"%k));s.snd("sq2",0x10);s.wait(12)
    s.say("pc","NO TOQUE NADA.",15,hold=16,keep=True)
    for k in(811,1206,1700,1984):s.str(n,txt("%04d"%k));s.snd("sq2",0x10);s.wait(12)
    s.say("pc","NI RESPIRE.",17,hold=60,keep=True);s.str(n,txt("1985"));s.snd("sq2",0x40);s.wait(50);s.hush()
    s.say("pc","LISTO!",13,hold=36);s.say("pc","AHORA LAS IMPORTANTES.",15,hold=24,keep=True);s.str(n-1,txt("1 DE 999999   "));ding(s);s.wait(70)
    # cuelgue
    s.mark("cuelgue");s.str(0x2000+8*32+5,txt(" WINDOWS NO RESPONDE  "));buzz(s);s.wait(20)
    for x,y,n in((60,90,10),(200,130,10),(80,170,10),(220,60,10),(120,120,12)):s.run(cur.gmv(x,y,n));clic(s)
    s.wait(20)
    for i in range(15):
        r,c=(4+i,1+i) if i<8 else (3+(i-8)*3,19-(i-8)*2);a=0x2000+r*32+c;t=("  ERROR!  ","  ERROR!  ","  ERROR!  ","OTRO ERROR","  ERROR!  "," Y OTRO.. ")[i%6]
        s.fill(a,12,0x26);s.str(a+32,[0x26]+txt(t)+[0x26]);s.fill(a+64,12,0x26);s.tone(0,0x83,880 if i%2 else 1175);s.wait(max(3,14-i))
    s.wait(30);s.str(0x2000+13*32+9,[0x26]*14);s.str(0x2000+14*32+9,[0x26]+txt("  AY MADRE. ")+[0x26]);s.str(0x2000+15*32+9,[0x26]*14);s.wait(60);s.poke(0x4015,[0]);s.wait(2)
    # pantallazo
    c=C()
    for r,t in((2,"SE HA DETECTADO UN PROBLEMA Y"),(3,"WINDOWS SE HA CERRADO PARA"),(4,"PROTEGER AL FONTANERO."),(6,"FONTANERO-NO-ENCONTRADO"),(8,"SI ES LA PRIMERA VEZ QUE VE"),(9,"ESTA PANTALLA - CORRA."),(11,"SI ES LA SEGUNDA - YA SABE."),(13,"STOP 0X00001985 - CLIPO.SYS")):c.text(r,2,t)
    s.scene("bsod",[(0x02,0x30,0x30,0x30)]*4,[None]*4,c);s.show(0x1E);s.poke(0x4015,[0x0F]);s.wait(130)
    s.say("dos","PULSE CUALQUIER TECLA.",16,2,rate=1,hold=0);s.blink(17,2,3);s.say("dos","ESA NO.",18,2,keep=True,rate=1,hold=0);s.blink(19,2,2)
    s.say("dos","ESA TAMPOCO.",20,2,keep=True,rate=1,hold=0);s.blink(21,2,3);s.say("dos","DEJALO.",22,2,keep=True,rate=3,hold=50);s.say("dos","LLAMANDO AL SOPORTE TECNICO...",25,1,keep=True,rate=1,hold=30)
