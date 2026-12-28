at=$01A8
lb=$01B0
rb=$01CA
mt=$DC
sf=$36
cc=$2A
pend=$2B
sm=$2C
lc=$2D
cs=$2E
len=$2F
cn=$30
half=$31
gp=$32
hi=$34
lo=$35
.org $0400
colcmd: STA cn
 JSR endvb
 LDX #12
 LDA #0
k1: STA mt,X
 DEX
 BPL k1
 LDA cn
 AND #$20
 BEQ k2
 LDX #$54
 STX mt+11
 STX mt+12
k2: LDA cn
 AND #$0F
 STA cn
 BEQ k5
k3: JSR get
 PHA
 AND #$0F
 STA len
 PLA
 LSR
 LSR
 LSR
 LSR
 TAX
 JSR get
k4: STA mt,X
 INX
 DEC len
 BPL k4
 DEC cn
 BNE k3
k5: LDA cc
 AND #15
 TAY
 LDX #0
 LDA mt+10
 CMP #$10
 BCC k6
 CMP #$80
 BCS k6
 INX
k6: TXA
 STA sf,Y
 LDA cc
 LSR
 BCS k8
 LDX #7
 LDA #0
k7: STA at,X
 DEX
 BPL k7
k8: LDX #0
k9: LDA mt,X
 ASL
 ROL
 ROL
 AND #3
 TAY
 STY half
 LDA GL,Y
 STA gp
 LDA GH,Y
 STA gp+1
 LDA cc
 LSR
 BCC j1
 ASL half
 ASL half
j1: TXA
 LSR
 BCC j2
 LDA half
 ASL
 ASL
 ASL
 ASL
 STA half
j2: TXA
 LSR
 TAY
 LDA half
 ORA at,Y
 STA at,Y
 LDA mt,X
 ASL
 ASL
 TAY
 STX sv
 TXA
 ASL
 TAX
 LDA (gp),Y
 STA lb,X
 INY
 LDA (gp),Y
 STA lb+1,X
 INY
 LDA (gp),Y
 STA rb,X
 INY
 LDA (gp),Y
 STA rb+1,X
 LDX sv
 INX
 CPX #13
 BNE k9
 INC cc
 INC pend
 LDA #1
 STA wt
 JMP done
.org $0100
addr: LDX #$14
 STX $2000
 STA lo
 AND #$10
 LSR
 LSR
 STA hi
 LDA lo
 AND #15
 ASL
 STA lo
 RTS
colflush: LDA pend
 BEQ smash
 DEC pend
 LDX cc
 DEX
 TXA
 JSR addr
 LDA hi
 ORA #$20
 STA $2006
 LDA lo
 ORA #$80
 STA $2006
 LDX #0
b1: LDA lb,X
 STA $2007
 INX
 CPX #26
 BNE b1
 LDA hi
 ORA #$20
 STA $2006
 LDA lo
 ORA #$81
 STA $2006
 LDX #0
b2: LDA rb,X
 STA $2007
 INX
 CPX #26
 BNE b2
 LSR lo
 LSR lo
 LDA lo
 ORA #$C8
 STA lo
b3: LDA hi
 ORA #$23
 STA $2006
 LDA lo
 STA $2006
 CLC
 ADC #8
 STA lo
 LDA at-26,X
 STA $2007
 INX
 CPX #33
 BNE b3
bx: RTS
smash: LDA sm
 BEQ bx
 LDX #0
 STX sm
 JSR addr
 LDY #2
b4: LDA hi
 ORA #$21
 STA $2006
 LDA lo
 STA $2006
 INC lo
 LDX #18
 LDA #$24
b5: STA $2007
 DEX
 BNE b5
 DEY
 BNE b4
 RTS
.org $0771
logic: LDA sxl
 CLC
 ADC spd
 STA sxl
 BCC q1
 INC sxh
q1: LDA sxh
 STA hi
 LDA sxl
 CLC
 ADC #116
 BCC q2
 INC hi
q2: LSR hi
 ROR
 LSR
 LSR
 LSR
 CMP lc
 BEQ bx2
 STA lc
 AND #15
 TAX
 LDA sf,X
 BEQ bx2
 DEC sf,X
 LDA lc
 ORA #$20
 STA sm
 LDA #1
 STA $FD
 JMP spawn
bx2: RTS
.org SPA
spawn: LDX cs
 LDY #0
w1: LDA tmpl,Y
 STA 0,X
 INX
 INY
 CPX #$C8
 BNE w2
 LDX #$8C
w2: CPY #20
 BNE w1
 STX cs
 RTS
tmpl: .db <CHK,>CHK,0,118,0,160,$30,0,$88,6
 .db <CHK,>CHK,0,112,0,176,$D8,0,$A8,6
