# Nand to Tetris — Complete Coursework & Capstone Project

**Course:** Nand to Tetris — I (ETCCNT301)  
**Institution:** School of Engineering & Technology, K.R. Mangalam University  
**Student Name:** Gargi Verma  
**University Roll Number:** 2501010223  
**Personal Parameter (K):** 23  

---

## Repository Structure

```
N2T/
├── 1. Theory Assignments/
│   ├── GargiVerma_2501010223_Unit1.pdf    # Unit 1: Boolean Logic & Gate Arithmetic
│   └── GargiVerma_2501010223_Unit2.pdf    # Unit 2: Sequential Logic & Memory Systems
│
├── 2. Lab Assignments/
│   ├── GargiVerma_2501010223_Lab1.pdf     # Lab 1: Elementary Logic Gates & Multiplexers
│   └── GargiVerma_2501010223_Lab2.pdf     # Lab 2: Boolean Arithmetic & ALU Design
│
├── 3. Capstone Project/
│   ├── Final_Capstone_Report.pdf          # 4-page formal academic report
│   ├── CPU.hdl                            # Central Processing Unit
│   ├── Memory.hdl                         # 32K Memory mapping
│   ├── Computer.hdl                       # Top-level Hack Computer architecture
│   ├── assembler.py                       # Custom two-pass Hack assembler in Python
│   ├── Box.asm                            # Interactive graphics program in Hack assembly
│   ├── Box.hack                           # Assembled machine code
│   ├── build_capstone_pdf.py              # Report generation script
│   ├── capstone/                          # Capstone submission folder
│   │   ├── CPU.hdl
│   │   ├── Memory.hdl
│   │   ├── Computer.hdl
│   │   ├── assembler.py
│   │   ├── Box.asm
│   │   ├── Box.hack
│   │   └── Final_Capstone_Report.pdf
│   ├── screenshots/                       # High-resolution test & emulator verification evidence
│   └── README.md                          # Detailed capstone documentation
│
└── capstone/                              # Root submission folder (per assignment guidelines)
    ├── CPU.hdl
    ├── Memory.hdl
    ├── Computer.hdl
    ├── assembler.py
    ├── Box.asm
    ├── Box.hack
    ├── Final_Capstone_Report.pdf
    └── README.md
```

---

## Capstone Project: "Make the Computer Draw a Box"

### Project Specifications for Roll No: 2501010223
- **Personal Number (K):** `2501010223 mod 100 = 23` (**K = 23**)
- **Starting Row:** **Row 23** (scanline 23)
- **Height:** **20 scanlines** (Rows 23 through 42)
- **Width:** `16 × ((23 mod 4) + 1) = 16 × 4 =` **64 pixels** (4 memory words per row)
- **Screen Base Address:** `16384 + (32 × 23) =` **RAM[17120]** (`0x42E0`)
- **Memory Footprint:** **80 words** (RAM[17120..17123] down to RAM[17728..17731])
- **Assembler Feature (K mod 3 = 2):** Mode 2 — prints warning if a label is declared twice.
- **Interactive Behavior:** While any keyboard key is pressed (`KBD != 0`), renders solid black box; when key is released (`KBD == 0`), erases box immediately.

---

## Quick Start & Verification

### 1. Run the Custom Assembler
```bash
python "3. Capstone Project/assembler.py" "3. Capstone Project/Box.asm" "3. Capstone Project/Box.hack"
```

### 2. Live Interactive Execution in CPU Emulator
1. Open Nand to Tetris **CPU Emulator**.
2. Click **Load Program** and select `Box.hack`.
3. Set **Animate** to `No animation` and click **Run**.
4. Click inside the graphical display and press any key to see the box appear at Row 23 (64×20 px).

### 3. Verify Hardware Chips in Hardware Simulator
1. Open Nand to Tetris **Hardware Simulator**.
2. Load and run `CPU.tst`, `Memory.tst`, or `ComputerRect.tst` — all pass with 0 discrepancies.
