; SNAKE en RAM. Tablero de casillas 16x16: pos = yyyyxxxx, campo y=3..12, x=1..14
dir=$10
nxt=$11
head=$12
tail=$13
kind=$14
pos=$15
timer=$16
seed=$17
score=$18
pad=$1B
qn=$1C
eat=$1D
speed=$1E
new=$1F
lo=$20
hi=$21
i=$22
qp=$30
qt=$38
body=$0600
occ=$0700
.org $0300
start: SEI
 CLD
 LDX #$FF
 TXS
 LDA #0
 STA $2000
 STA $4015
 LDA #$5A
 STA seed
restart: LDA #0
 STA $2001
 STA dir
 STA score
 STA score+1
 STA score+2
 STA qn
 STA tail
 LDA $2002
 LDA #$20
 STA $2006
 LDA #0
 STA $2006
 LDX #8
 LDY #0
 LDA #$24
c1: STA $2007
 INY
 BNE c1
 DEX
 BNE c1
 LDA #$23
 STA $2006
 LDA #$C0
 STA $2006
 LDY #64
 LDA #0
c2: STA $2007
 DEY
 BNE c2
 LDA #$3F
 STA $2006
 STY $2006
c3: LDA pal,Y
 STA $2007
 INY
 CPY #4
 BNE c3
 LDY #0         ; mapa: 1 = muro o cuerpo, 2 = comida
c4: LDX #1
 CPY #$30
 BCC wall
 CPY #$D0
 BCS wall
 TYA
 AND #$0F
 BEQ wall
 CMP #$0F
 BEQ wall
 LDX #0
wall: TXA
 STA occ,Y
 BEQ c5
 CPY #$20
 BCC c5
 CPY #$E0
 BCS c5
 STY i
 TYA
 LDX #1
 JSR draw
 LDY i
c5: INY
 BNE c4
 JMP setup2
.org $0400
setup2: LDA #$20
 STA $2006
 LDA #$42
 STA $2006
 LDY #0
t1: LDA title,Y
 STA $2007
 INY
 CPY #5
 BNE t1
 LDX #0          ; serpiente inicial: $74 $75 $76
s1: TXA
 CLC
 ADC #$74
 STA body,X
 TAY
 LDA #1
 STA occ,Y
 STX i
 TYA
 LDX #2
 JSR draw
 LDX i
 INX
 CPX #3
 BNE s1
 LDA #2
 STA head
 LDA #1
 STA dir
 STA nxt
 LDA #8
 STA speed
 STA timer
 JSR food
 JSR flush
 JSR vbl
 JSR show
w0: JSR frame     ; soltar todo y luego Start para empezar
 LDA pad
 BNE w0
w1: JSR frame
 LDA pad
 AND #$10
 BEQ w1
main: JSR frame
 LDX #3
k1: LDA pad
 AND keys,X
 BEQ k2
 LDA delta,X
 CLC
 ADC dir
 BEQ k2          ; no dar media vuelta
 LDA delta,X
 STA nxt
k2: DEX
 BPL k1
 JSR rnd
 DEC timer
 BNE main
 LDA speed
 STA timer
 LDX head
 LDA nxt
 STA dir
 CLC
 ADC body,X
 STA new
 TAY
 LDA occ,Y
 STA eat
 CMP #1
 BNE alive
 JMP die
alive: LDA body,X
 LDX #2
 JSR queue
 LDA eat
 BNE grow
 LDX tail
 INC tail
 LDY body,X
 LDA #0
 STA occ,Y
 TYA
 LDX #0
 JSR queue
grow: INC head
 LDX head
 LDA new
 STA body,X
 TAY
 LDA #1
 STA occ,Y
 TYA
 LDX #3
 JSR queue
 LDA eat
 BEQ main
 JSR point
 JMP main
.org $0500
draw: STA pos     ; A=casilla X=tipo
 AND #$0F
 ASL
 STA lo
 LDA pos
 AND #$30
 ASL
 ASL
 ORA lo
 STA lo
 LDA pos
 ROL
 ROL
 ROL
 AND #3
 ORA #$20
 STA hi
 STA $2006
 LDA lo
 STA $2006
 TXA
 ASL
 ASL
 TAX
 LDA tiles,X
 STA $2007
 LDA tiles+1,X
 STA $2007
 LDA hi
 STA $2006
 LDA lo
 ORA #$20
 STA $2006
 LDA tiles+2,X
 STA $2007
 LDA tiles+3,X
 STA $2007
 RTS
queue: LDY qn
 STX kind
 LDX qn
 STA qp,X
 LDA kind
 STA qt,X
 INC qn
 RTS
flush: LDX qn
 BEQ f2
 DEX
 STX qn
 LDY qt,X
 LDA qp,X
 STY kind
 LDX kind
 JSR draw
 JMP flush
f2: RTS
rnd: LDA seed
 ASL
 BCC r1
 EOR #$1D
r1: STA seed
 RTS
food: JSR rnd
 TAY
 LDA occ,Y
 BNE food
 LDA #2
 STA occ,Y
 TYA
 LDX #4
 JMP queue
vbl: BIT $2002
 BPL vbl
 RTS
show: LDA #$20    ; marcador, scroll y pantalla encendida
 STA $2006
 LDA #$5B
 STA $2006
 LDA score
 STA $2007
 LDA score+1
 STA $2007
 LDA score+2
 STA $2007
 LDA #$10
 STA $2000
 LDA #0
 STA $2005
 STA $2005
 LDA #$0A
 STA $2001
 RTS
frame: JSR vbl
 JSR flush
 JSR show
read: LDA #1
 STA $4016
 LDX #8
 LDA #0
 STA $4016
p1: LDA $4016
 LSR
 ROL pad
 DEX
 BNE p1
 RTS
.org $03A0
pal: .db $0F,$30,$17,$27
title: .db $1C,$17,$0A,$14,$0E
over: .db $10,$0A,$16,$0E,$24,$18,$1F,$0E,$1B
keys: .db $01,$02,$04,$08
delta: .db $01,$FF,$10,$F0
; tipo: vacio, muro, cuerpo, cabeza, comida (TL TR BL BR)
tiles: .db $24,$24,$24,$24,$AB,$AD,$AC,$AE,$47,$47,$47,$47,$53,$54,$55,$56,$A5,$A6,$A7,$A8
.org $0200
point: LDA #1     ; pitido, punto y mas velocidad
 STA $4015
 LDA #$86
 STA $4000
 LDA #0
 STA $4001
 LDA #$6A
 STA $4002
 LDA #$08
 STA $4003
 INC score+2
 LDA score+2
 CMP #10
 BNE pt
 LDA #0
 STA score+2
 LDA speed
 CMP #4
 BEQ slow
 DEC speed
slow: INC score+1
 LDA score+1
 CMP #10
 BNE pt
 LDA #0
 STA score+1
 INC score
pt: JMP food
die: JSR vbl
 LDA #$20
 STA $2006
 LDA #$4A
 STA $2006
 LDY #0
d1: LDA over,Y
 STA $2007
 INY
 CPY #9
 BNE d1
 JSR show
d2: JSR frame
 LDA pad
 AND #$10
 BEQ d2
 JMP restart
