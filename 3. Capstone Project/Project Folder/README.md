# Nand2Tetris Capstone Project

**Student:** Gargi Verma  
**Roll Number:** 2501010223  
**K:** 23  
**Course:** ETCCNT301 – Nand to Tetris I  

## Project contents
- `Part-A-Computer/`: CPU, Memory and Computer HDL chips.
- `Part-B-Assembler/`: two-pass Python Hack assembler with duplicate-label warnings.
- `Part-C-Box/`: keyboard-controlled 64 x 20 pixel box program.
- `report/`: project report.
- `screenshots/`: place your own simulator/test evidence here.

## K-dependent values
- Starting row: 23
- Width: `16 * ((23 mod 4) + 1) = 64` pixels (4 screen words)
- Height: 20 rows
- Starting screen address: `16384 + 32 * 23 = 17120`
- `23 mod 3 = 2`: duplicate-label warning feature

## Run the assembler
From the project root: `python Part-B-Assembler/assembler.py Part-C-Box/Box.asm`
This creates `Part-C-Box/Box.hack`.

## Verification status
The source code and generated machine-code file are included. Hardware Simulator tests have **not** been represented as passed in this package. Add the official Project 5 test files to `Part-A-Computer/tests/`, run them locally, and save your own screenshots.

## Output

