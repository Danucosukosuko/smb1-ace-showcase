local d=os.getenv("SMB_BUILD").."\\"
local tot=tonumber(os.getenv("TOT"));local rows=tonumber(os.getenv("ROWS"));local s=os.getenv("SUF") or ""
local ram=io.open(d.."ram"..s..".bin","wb");local vi=io.open(d.."vid"..s..".bin","wb");local ix=io.open(d.."idx"..s..".txt","w");local ap=io.open(d.."apu"..s..".txt","w")
local cyc=debugger.getcyclescount;local t={}
memory.registerwrite(0x4000,0x18,function(a,sz,v) if a~=0x4014 and a~=0x4016 then t[#t+1]=string.format("%.0f %d %d",cyc(),a-0x4000,v or -1) end end)
emu.speedmode("maximum")
local ant=nil;local k=-1
local function g(i)
  local q=gui.gdscreenshot()
  if q~=ant then vi:write(q);ant=q;k=k+1 end
  ram:write(memory.readbyterange(0,0x800))
  ix:write(string.format("%d %.0f %d\n",k,cyc(),memory.readbyte(0x770)))
  if #t>0 then ap:write(table.concat(t,"\n"),"\n");t={} end
end
for i=0,tot-1 do
  if i>=rows then joypad.set(1,{start=(i>=rows+180 and i<rows+186)}) end
  emu.frameadvance();g(i)
end
ram:close();vi:close();ix:close();ap:close()
local q=io.open(d.."fin"..s..".txt","w");q:write(emu.framecount());q:close();emu.exit()
