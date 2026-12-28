local T=tonumber(os.getenv("TOT"));local L={};local i=0;local u=0
memory.registerwrite(0x4016,1,function(a,s,v) v=v or 0;if u%2==1 and v%2==0 then L[#L+1]=i end;u=v end)
emu.speedmode("maximum");while i<T do emu.frameadvance();i=i+1 end
local f=io.open(os.getenv("SMB_BUILD").."\\reads.txt","w");f:write(table.concat(L,"\n"));f:close();emu.exit()
