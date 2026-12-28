-- Banco: mete el nucleo en RAM al arrancar y reproduce las pulsaciones. Guarda RAM, capturas, avisos y paginas de fondo.
local d=os.getenv("SMB_BUILD").."\\";local nm=os.getenv("NOMBRE");local base0=tonumber(os.getenv("BASE"))
local step=tonumber(os.getenv("PASO") or "20");local from=tonumber(os.getenv("DESDE") or "0")
local f=io.open(d.."nucleo.bin","rb");local k=f:read("*a");f:close()
local rows={};for l in io.lines(d.."t_"..nm.."_rows.txt") do local a,b=l:match("(%d+) (%d+)");rows[#rows+1]={tonumber(a),tonumber(b)} end
local cks={};for l in io.lines(d.."t_"..nm.."_cks.txt") do local q=tonumber(l);if q then cks[q]=true end end
local N={"right","left","down","up","start","select","B","A"}
local function pad(v) local t={};for i=1,8 do t[N[i]]=(math.floor(v/2^(i-1))%2==1) end;return t end
emu.speedmode("maximum")
for i=1,3 do emu.frameadvance() end
for i=1,#k do memory.writebyte(base0+i-1,k:byte(i)) end
memory.setregister("pc",base0)
local ram=io.open(d.."t_"..nm.."_ram.bin","wb");local sh=io.open(d.."t_"..nm.."_shots.bin","wb");local lg=io.open(d.."t_"..nm.."_log.txt","w");local pp=io.open(d.."t_"..nm.."_ppu.bin","wb")
local base,cur,bad=0,0,0
local sn=io.open(d.."t_"..nm.."_snd.txt","w")
memory.registerwrite(0x2006,2,function()
  if memory.readbyte(0x1C)~=0 and base>0 then
    local c=debugger.getcyclescount()-base
    if c>2370 and bad<40 then bad=bad+1;lg:write(string.format("fuera de vblank fila %d ciclo %d pc %04X\n",cur,c,memory.getregister("pc"))) end
  end end)
for i=1,#rows do
  cur=i-1
  joypad.set(1,pad(rows[i][1]));joypad.set(2,pad(rows[i][2]))
  base=debugger.getcyclescount();emu.frameadvance()
  if cur%4==0 then local q=sound.get().rp2a03;sn:write(string.format("%d %.2f %.0f %.2f %.0f %.2f %.0f %.2f\n",cur,q.square1.volume,q.square1.frequency,q.square2.volume,q.square2.frequency,q.triangle.volume,q.triangle.frequency,q.noise.volume)) end
  ram:write(string.char(memory.readbyte(0x21)))
  if cks[cur] then pp:write(ppu.readbyterange(0x2000,0x800)) end
  if cur>=from and cur%step==0 then sh:write(gui.gdscreenshot()) end
end
sn:close();ram:close();sh:close();pp:close();lg:write("fin\n");lg:close();emu.exit()
