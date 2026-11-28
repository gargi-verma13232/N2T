// Box.asm - Gargi Verma | Roll No. 2501010223 | K = 23
// Draws a 64-pixel-wide, 20-row-high box while a key is pressed;
// clears the same area when no key is pressed.
// Width = 16 * ((K mod 4) + 1) = 16 * (3 + 1) = 64 pixels = 4 words.
// Start row = K = 23. Base = SCREEN + 32*K = 16384 + 736 = 17120.

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JNE
    @CLEAR
    0;JMP

(DRAW)
    @fill
    M=-1
    @DOFILL
    0;JMP

(CLEAR)
    @fill
    M=0

(DOFILL)
    @20
    D=A
    @rowcount
    M=D
    @17120
    D=A
    @addr
    M=D

(ROWLOOP)
    @rowcount
    D=M
    @LOOP
    D;JEQ

    // Word 0
    @fill
    D=M
    @addr
    A=M
    M=D

    // Word 1
    @addr
    A=M+1
    D=A
    @addr1
    M=D
    @fill
    D=M
    @addr1
    A=M
    M=D

    // Word 2
    @addr
    D=M
    @2
    D=D+A
    @addr2
    M=D
    @fill
    D=M
    @addr2
    A=M
    M=D

    // Word 3
    @addr
    D=M
    @3
    D=D+A
    @addr3
    M=D
    @fill
    D=M
    @addr3
    A=M
    M=D

    // Advance to next screen row and decrement row count
    @32
    D=A
    @addr
    M=D+M
    @rowcount
    MD=M-1
    @ROWLOOP
    0;JMP
