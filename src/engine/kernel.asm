rp=$10
wp=$12
wt=$14
n=$15
tp=$16
ty=$18
tx=$19
p0=$1A
p1=$1B
msk=$1C
split=$1D
sxl=$1E
sxh=$1F
spd=$20
frm=$21
ox=$22
dbl=$23
rate=$24
vbd=$25
rx=$26
rm=$27
sv=$28
kl=$29
fx=$2F
fa=$30
ax=$31
twh=$46
twl=$47
twi=$48
twp=$49
twv=$4A
twr=$4B
twn=$4C
scx=$4D
scy=$4E
.org $0487
init: SEI
 CLD
 LDX #$FF
 TXS
 INX
 STX $2000
 STX $2001
 TXA
i1: STA $10,X
 INX
 CPX #$F0
 BNE i1
 STA $4015
 LDX #$20
i2: STA $07AF,X
 DEX
 BNE i2
i3: STA $0100,X   ; formas viejas a cero
 INX
 CPX #$D0
 BNE i3
 LDA #$F0
 LDX #0
i4: STA $0200,X
 INX
 BNE i4
 LDA $2002
 LDA #$20
 STA $2006
 STX $2006
 LDY #8
 LDA #$24
i5: STA $2007
 INX
 BNE i5
 DEY
 BNE i5
 LDA #$23
 JSR iat
 LDA #$27
 JSR iat
 LDA #1
 STA rm
 LDA #7
 STA rx
 STA rate
 LDA #3
 STA rp+1
 STA wp+1
 JMP frame
iat: STA $2006
 LDA #$C0
 STA $2006
 LDX #64
 LDA #0
i6: STA $2007
 DEX
 BNE i6
 RTS
.org $0500
frame: BIT $2002
 BPL frame
 LDA #0
 STA vbd
 STA $2003
 LDA #2
 STA $4014
hook1: JSR tw
 LDA #$10
 STA $2000
run: LDA wt
 BEQ r0
 DEC wt
 JMP done
r0: LDA rp
 CMP wp
 BNE r1
 LDA rp+1
 CMP wp+1
 BNE r1
 JMP done
r1: JSR get
 BEQ r0
 BMI rw
 CMP #3
 BEQ poke
 BCC ppu
 CMP #5
 BCC call
 JMP colcmd
rw: AND #$7F
 STA wt
 DEC wt
 JMP done
call: JSR get
 STA cj+1
 JSR get
 STA cj+2
cj: JSR $FFFF
 JMP r0
ppu: PHA
 JSR get
 STA $2006
 JSR get
 STA $2006
 JSR get
 TAX
 PLA
 LSR
 BCC fill
st: JSR get
 STA $2007
 DEX
 BNE st
 JMP r0
fill: JSR get
fl: STA $2007
 DEX
 BNE fl
 JMP r0
poke: JSR get
 STA pk+1
 JSR get
 STA pk+2
 JSR get
 TAX
pl: JSR get
pk: STA $FFFF
 INC pk+1
 BNE p2
 INC pk+2
p2: DEX
 BNE pl
 JMP r0
done: JSR endvb
 LDX #1
 STX $4016
 DEX
 STX $4016
 LDX #8
pr: LDA $4016
 LSR
 ROL p0
 LDA $4017
 LSR
 ROL p1
 DEX
 BNE pr
 SEC
 LDA wp
 SBC rp
 TAX
 LDA wp+1
 SBC rp+1
 AND rm
 CMP rm
 BNE pok
 CPX #$FC
 BCS pno
pok: LDY #0
 LDA p0
 STA (wp),Y
 INC wp
 LDA p1
 STA (wp),Y
 INC wp
 BNE pno
 LDA wp+1
 EOR rx
 STA wp+1
pno: JSR $F2D0
 LDA dbl
 BEQ hook2
 JSR $F2D0
hook2: BIT logic
 JMP objs
get: LDY #0
 LDA (rp),Y
 INC rp
 BNE g1
 PHA
 LDA rp+1
 EOR rx
 STA rp+1
 PLA
g1: TAY
 RTS
endvb: LDA vbd
 BNE ev
 INC vbd
 LDA $2002
 LDA msk
 STA $2001
 LDA scx
 STA $2005
 LDA scy
 STA $2005
ctl: LDA #$10
 STA $2000
 LDA split
 BEQ ev
s1: BIT $2002
 BVS s1
s2: BIT $2002
 BVC s2
 LDX #20
s3: DEX
 BNE s3
 LDA sxl
 STA $2005
 STX $2005
 LDA sxh
 AND #1
 ORA #$10
 STA $2000
ev: RTS
axis: LDA 6,X
 ASL
 ASL
 ASL
 ASL
 CLC
 ADC 2,X
 STA 2,X
 PHP
 LDA 6,X
 LSR
 LSR
 LSR
 LSR
 CMP #8
 BCC a1
 ORA #$F0
a1: PLP
 ADC 3,X
 STA 3,X
 LDA 6,X
 BCS a2
 BPL a3
 STA kl
 RTS
a2: BMI a3
 STX kl
a3: RTS
objs: LDA #4
 STA ox
 LDX #$50
ol: LDA 1,X
 BNE ol1
 JMP nx
ol1: LDA #0
 STA kl
 JSR axis
 INX
 INX
 JSR axis
 DEX
 DEX
 LDA 5,X
 CMP #$F0
 BCS dead
 LDA kl
 BEQ alive
dead: LDA #0
 STA 1,X
 JMP nx
alive: LDA 8,X
 CLC
 ADC 9,X
 BVS o1
 STA 8,X
o1: LDA frm
 AND rate
 BNE o2
 LDA 7,X
 BEQ o2
 BMI fl1
 EOR 0,X
 STA 0,X
 JMP o2
fl1: LDA 2,X
 EOR #1
 STA 2,X
o2: LDA 0,X
 STA tp
 LDA 1,X
 STA tp+1
 LDA 3,X
 STA tx
 LDA 5,X
 STA ty
 LDA 4,X
 AND #4
 ASL
 ASL
 ASL
 STA ax
 LDA 4,X
 AND #3
 ORA ax
 STA ax
 LDY #0
 LDA 2,X
 LSR
 BCC nf
 LDA ax
 ORA #$40
 STA ax
 DEY
nf: STY fx
 TYA
 AND #9
 STA fa
 STX sv
 LDX ox
 BEQ nx1
 LDY #0
 LDA (tp),Y
 STA n
dl: INY
 LDA (tp),Y
 CLC
 ADC ty
 STA $0200,X
 INY
 LDA (tp),Y
 STA $0201,X
 INY
 LDA (tp),Y
 EOR ax
 STA $0202,X
 INY
 LDA (tp),Y
 EOR fx
 CLC
 ADC fa
 CLC
 ADC tx
 STA $0203,X
 BCC d1
 LDA #$F0
 STA $0200,X
d1: INX
 INX
 INX
 INX
 BEQ d2
 DEC n
 BNE dl
d2: STX ox
nx1: LDX sv
nx: TXA
 CLC
 ADC #10
 TAX
ocp: CPX #$F0
 BEQ ol2
 JMP ol
ol2: LDX ox
 BEQ of
 LDA #$F0
h1: STA $0200,X
 INX
 INX
 INX
 INX
 BNE h1
of: INC frm
 JMP frame
kend: BIT $00
tw: LDA twn
 BEQ twx
 LDA frm
 AND twr
 BNE twx
 LDA twh
 STA $2006
 LDA twl
 STA $2006
 LDX twi
tb: LDA $07D0,X
 STA $2007
 INC twl
 INC twi
 DEC twn
 CMP #$24
 BEQ twx
 ASL
 ADC twp
 STA $4006
 LDA twv
 BEQ twx
 LDX #$86
 STX $4004
 STA $4007
twx: RTS
tend: BIT $00
