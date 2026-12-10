<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

A full adder is a combinational circuit that adds two bits, A and B, and a carry in, Cin. It outputs a sum bit and a carry out bit:

Sum = A xor B xor Cin

Cout = A·B + Cin·(A xor B)

The inputs are ui[0] (A), ui[1] (B) and ui[2] (Cin). The outputs are uo[0] (Sum) and uo[1] (Cout). There are no flip flops, so the clock and reset are not used.

## How to test

Set the three inputs to every combination and check the outputs against the truth table below. The cocotb test in `test/test.py` does this for all 8 rows.

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 |  0  |  0  |  0   |
| 0 | 0 |  1  |  1  |  0   |
| 0 | 1 |  0  |  1  |  0   |
| 0 | 1 |  1  |  0  |  1   |
| 1 | 0 |  0  |  1  |  0   |
| 1 | 0 |  1  |  0  |  1   |
| 1 | 1 |  0  |  0  |  1   |
| 1 | 1 |  1  |  1  |  1   |

## External hardware

None. Three switches on ui[2:0] and two LEDs on uo[1:0] are enough to try it.
