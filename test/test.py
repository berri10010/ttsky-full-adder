# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0
# ECE 5960 A22: cocotb test of the 1 bit full adder (all 8 rows of the truth table)

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    dut._log.info("Test project behavior")
    dut._log.info("A B Cin | Sum Cout")

    # Apply every input combination: ui_in[0] = A, ui_in[1] = B, ui_in[2] = Cin
    for value in range(8):
        a = value & 1
        b = (value >> 1) & 1
        cin = (value >> 2) & 1
        dut.ui_in.value = value

        # Wait a few clock cycles to see the output values
        await ClockCycles(dut.clk, 10)

        total = a + b + cin
        exp_sum = total & 1
        exp_cout = total >> 1
        out = int(dut.uo_out.value)
        got_sum = out & 1
        got_cout = (out >> 1) & 1
        dut._log.info(f"{a} {b}  {cin}  |  {got_sum}    {got_cout}")

        assert got_sum == exp_sum, f"Sum wrong for A={a} B={b} Cin={cin}"
        assert got_cout == exp_cout, f"Cout wrong for A={a} B={b} Cin={cin}"
        assert out >> 2 == 0, "unused outputs must stay 0"

    dut._log.info("All 8 truth table rows passed")
