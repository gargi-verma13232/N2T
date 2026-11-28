#!/usr/bin/env python3
"""Hack Assembler - Nand2Tetris Capstone
Student: Gargi Verma | Roll No.: 2501010223 | K = 23
Two-pass assembler with duplicate-label warning (K mod 3 = 2 feature).
Usage: python assembler.py path/to/file.asm
"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

PREDEFINED = {"SP":0,"LCL":1,"ARG":2,"THIS":3,"THAT":4,"SCREEN":16384,"KBD":24576}
PREDEFINED.update({f"R{i}":i for i in range(16)})
COMP = {
 "0":"0101010","1":"0111111","-1":"0111010","D":"0001100","A":"0110000","M":"1110000",
 "!D":"0001101","!A":"0110001","!M":"1110001","-D":"0001111","-A":"0110011","-M":"1110011",
 "D+1":"0011111","A+1":"0110111","M+1":"1110111","D-1":"0001110","A-1":"0110010","M-1":"1110010",
 "D+A":"0000010","D+M":"1000010","D-A":"0010011","D-M":"1010011","A-D":"0000111","M-D":"1000111",
 "D&A":"0000000","D&M":"1000000","D|A":"0010101","D|M":"1010101"
}
DEST = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "DM": "011",
    "A": "100",
    "AM": "101",
    "MA": "101",
    "AD": "110",
    "DA": "110",
    "AMD": "111",
    "ADM": "111",
    "MAD": "111",
    "MDA": "111",
    "DAM": "111",
    "DMA": "111"
}
JUMP={"":"000","JGT":"001","JEQ":"010","JGE":"011","JLT":"100","JNE":"101","JLE":"110","JMP":"111"}
SYMBOL_RE=re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")

def clean_source(path: Path):
    result=[]
    for lineno, raw in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        line=raw.split('//',1)[0].strip()
        if line: result.append((lineno,line))
    return result

def first_pass(lines):
    symbols=dict(PREDEFINED); instructions=[]; duplicates=[]; rom=0
    for lineno,line in lines:
        if line.startswith('(') or line.endswith(')'):
            if not (line.startswith('(') and line.endswith(')') and len(line)>2):
                raise ValueError(f"Line {lineno}: malformed label declaration: {line}")
            label=line[1:-1].strip()
            if not SYMBOL_RE.match(label): raise ValueError(f"Line {lineno}: invalid label: {label}")
            if label in symbols:
                duplicates.append((lineno,label))
                print(f"WARNING: duplicate label '{label}' at line {lineno}; first definition is retained.")
            else:
                symbols[label]=rom
        else:
            instructions.append((lineno,line)); rom+=1
    return instructions,symbols,duplicates

def encode_a(symbol, symbols, next_var):
    if symbol.isdigit(): value=int(symbol)
    else:
        if not SYMBOL_RE.match(symbol): raise ValueError(f"invalid symbol: {symbol}")
        if symbol not in symbols:
            symbols[symbol]=next_var[0]; next_var[0]+=1
        value=symbols[symbol]
    if not 0 <= value <= 32767: raise ValueError(f"A-instruction value out of range: {value}")
    return format(value,'016b')

def encode_c(line):
    dest=''; jump=''
    if '=' in line:
        if line.count('=') != 1: raise ValueError('invalid C-instruction destination')
        dest,line=line.split('=',1)
    if ';' in line:
        if line.count(';') != 1: raise ValueError('invalid C-instruction jump')
        line,jump=line.split(';',1)
    if dest not in DEST: raise ValueError(f"invalid dest mnemonic: {dest}")
    if line not in COMP: raise ValueError(f"invalid comp mnemonic: {line}")
    if jump not in JUMP: raise ValueError(f"invalid jump mnemonic: {jump}")
    return '111'+COMP[line]+DEST[dest]+JUMP[jump]

def assemble(path: Path):
    lines=clean_source(path)
    instructions,symbols,duplicates=first_pass(lines)
    next_var=[16]; machine=[]
    for lineno,line in instructions:
        try:
            if line.startswith('@'):
                machine.append(encode_a(line[1:].strip(),symbols,next_var))
            else:
                machine.append(encode_c(line))
        except ValueError as exc:
            raise ValueError(f"Line {lineno}: {exc}") from exc
    output=path.with_suffix('.hack')
    output.write_text('\n'.join(machine)+'\n',encoding='utf-8')
    print(f"Assembled {len(machine)} instructions -> {output.name}")
    print(f"Duplicate-label warnings: {len(duplicates)}")
    return output

def main():
    parser=argparse.ArgumentParser(description='Two-pass Hack assembler')
    parser.add_argument('assembly_file',type=Path)
    args=parser.parse_args()
    if not args.assembly_file.is_file():
        print(f"Error: file not found: {args.assembly_file}",file=sys.stderr); return 1
    try: assemble(args.assembly_file)
    except (OSError,ValueError) as exc:
        print(f"Assembly failed: {exc}",file=sys.stderr); return 1
    return 0
if __name__=='__main__': raise SystemExit(main())
