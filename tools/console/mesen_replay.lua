-- Mando robot: entrega 2 bytes por cada lectura (flanco de bajada de $4016), como una placa en una NES real
local D=os.getenv("SMB_BUILD").."\\";local N=os.getenv("NOM");local MAX=tonumber(os.getenv("MAX"));local fr0=tonumber(os.getenv("FRMAX"))
local f=io.open(D.."reads.bin","rb");local B=f:read("a");f:close()
local cks={};local fc=io.open(D.."reads_checks.txt");if fc then for l in fc:lines() do cks[tonumber(l)]=true end;fc:close() end
local ram,cpu=emu.memType.nesInternalRam,emu.memType.nesMemory
local k,u,a,b,frames,ult,ace,extra=0,0,0,0,0,0,-1,0
local log=io.open(D.."m_"..N..".txt","w");local pp=io.open(D.."m_"..N..".ppu","wb");local rf=io.open(D.."m_"..N..".ram","wb")
local ng,gp=0,{};local DR=os.getenv("DR")
local function out(...) log:write(string.format(...),"\n");log:flush() end
local ini={};for i=0,7 do ini[#ini+1]=string.format("%02X",emu.read(i*37,ram)) end;out("ram inicial %s",table.concat(ini," "))
local function dump(m,n,h) local t={};for i=0,n-1 do t[i+1]=string.char(emu.read(i,m)) end;h:write(table.concat(t)) end
local function fin(m) local g=io.open(D.."m_"..N..".gap","w");g:write(table.concat(gp,"\n"));g:close();out("frames sin lectura %d",ng);out("%s | lecturas %d frames %d ace %d modo %d tarea %d",m,k,frames,ace,emu.read(0x770,ram),emu.read(0x772,ram));
  local s=io.open(D.."m_"..N..".png","wb");s:write(emu.takeScreenshot());s:close();log:close();pp:close();rf:close();emu.stop(0) end
emu.addMemoryCallback(function(ad,v)
  v=v&1
  if u==1 and v==0 then
    if k*2+2<=#B then a,b=B:byte(k*2+1,k*2+2) else extra=extra+1;a=(extra>=180 and extra<186) and 16 or 0;b=0 end
    if cks[k] then pp:write(string.pack("<I4",k));dump(emu.memType.nesNametableRam,2048,pp) end
    if DR and k<4300 then dump(ram,2048,rf) end
    if frames-ult>1 then ng=ng+frames-ult-1;if #gp<6000 then gp[#gp+1]=k..":"..(frames-ult-1) end end
    k=k+1;ult=frames
  end
  u=v
end,emu.callbackType.write,0x4016,0x4016)
emu.addMemoryCallback(function() local r=(a>>7)&1;a=(a<<1|1)&255;return 0x40|r end,emu.callbackType.read,0x4016,0x4016)
emu.addMemoryCallback(function() local r=(b>>7)&1;b=(b<<1|1)&255;return 0x40|r end,emu.callbackType.read,0x4017,0x4017)
emu.addMemoryCallback(function() if ace<0 then ace=k;out("ACE: el procesador ejecuta los botones en la lectura %d, frame %d",k,frames) end end,emu.callbackType.exec,0x6FC,0x6FC)
-- tiempos de pantalla apagada y punto de guardado
local z0,z1=tonumber(os.getenv("Z0") or "-1"),tonumber(os.getenv("Z1") or "-1")
local cy=function() return emu.getState()["cpu.cycleCount"] end
if z0>=0 then
  emu.addMemoryCallback(function(ad,v) if k>=z0 and k<=z1 then out("  k%d f%d ciclo %d $%04X=%02X linea %s",k,frames,cy(),ad,v,tostring(emu.getState()["ppu.scanline"])) end end,emu.callbackType.write,0x2001,0x2001)
  emu.addMemoryCallback(function(ad,v) if k>=z0 and k<=z1 then out("  k%d f%d ciclo %d $%04X=%02X linea %s",k,frames,cy(),ad,v,tostring(emu.getState()["ppu.scanline"])) end end,emu.callbackType.write,0x4014,0x4014)
end
local GU,CA=os.getenv("GUARDA"),os.getenv("CARGA");local ref;local ya=false
if GU or CA then ref=emu.addMemoryCallback(function()
  if ya then return end
  if GU and k==3500 then ya=true;local h=io.open(D.."mesen_state.bin","wb");h:write(string.pack("<I1I1",a,b),emu.createSavestate());h:close();out("guardado");emu.removeMemoryCallback(ref,emu.callbackType.exec,0x8000,0xFFFF)
  elseif CA then ya=true;local h=io.open(D.."mesen_state.bin","rb");local q=h:read("a");h:close();a,b=q:byte(1,2);k=3500;frames=3511;ult=3511;ace=3438;emu.loadSavestate(q:sub(3));out("cargado en 3500") end
end,emu.callbackType.exec,0x8000,0xFFFF) end
emu.addEventCallback(function()
  frames=frames+1
  if frames-ult>120 and k>0 then fin("PARADO") elseif k>=MAX or frames>=fr0 then fin("FIN") end
end,emu.eventType.endFrame)
