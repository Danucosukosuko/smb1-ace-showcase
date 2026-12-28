local d=os.getenv("SMB_BUILD").."\\"
local n0=tonumber(os.getenv("INI"));local tot=tonumber(os.getenv("TOT"));local paso=tonumber(os.getenv("PASO") or "120")
local cks={};for l in io.lines(d.."f_cks.txt") do local q=tonumber(l);if q then cks[q]=true end end
local ram=io.open(d.."f_ram.bin","wb");local sh=io.open(d.."f_shots.bin","wb");local pp=io.open(d.."f_ppu.bin","wb");local sn=io.open(d.."f_snd.txt","w")
emu.speedmode("maximum")
for i=0,tot-1 do
  emu.frameadvance()
  if i>=n0-30 then
    ram:write(string.char(memory.readbyte(0x21)))
    if cks[i-n0] then pp:write(ppu.readbyterange(0x2000,0x800)) end
    if (i-n0)%4==0 then local q=sound.get().rp2a03;sn:write(string.format("%d %.2f %.0f %.2f %.0f %.2f %.0f %.2f\n",i-n0,q.square1.volume,q.square1.frequency,q.square2.volume,q.square2.frequency,q.triangle.volume,q.triangle.frequency,q.noise.volume)) end
    if (i-n0)%paso==0 and i>=n0 then sh:write(gui.gdscreenshot()) end
  end
end
local k=memory.readbyterange(0x487,0x2EA)
local kf=io.open(d.."f_nucleo.bin","wb");kf:write(k);kf:close()
for i=1,40 do emu.frameadvance() end
sh:write(gui.gdscreenshot())
for i=1,6 do joypad.set(1,{start=true});emu.frameadvance() end
for i=1,120 do emu.frameadvance() end
sh:write(gui.gdscreenshot());ram:close();sh:close();pp:close();sn:close()
local q=io.open(d.."f_fin.txt","w");q:write(string.format("frame %d modo %d\n",emu.framecount(),memory.readbyte(0x770)));q:close();emu.exit()
