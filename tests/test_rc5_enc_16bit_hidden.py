"""
Hidden test suite for RC5 encryption with cellular automata key generation.

This test verifies the correct implementation of:
1. CA_8bit module - Cellular Automata based key generation
2. rc5_enc_16bit module - RC5 encryption with 2 rounds

The tests check various plaintext inputs and verify the ciphertext output.
"""

import cocotb
from cocotb.triggers import RisingEdge, Timer


async def generate_clock(dut):
    """Generate clock pulses for the DUT."""
    for cycle in range(1000):
        dut.clock.value = 0
        await Timer(5, unit="ns")
        dut.clock.value = 1
        await Timer(5, unit="ns")


@cocotb.test()
async def test_encryption_1(dut):
    """Test encryption with plaintext 0x1000"""
    await cocotb.start(generate_clock(dut))
    print("RC5 encryption test 1: plaintext 0x1000")
    await Timer(5, unit="ns")
    dut.reset.value = 0
    dut.enc_start.value = 1
    dut.p.value = 0x1000
    await Timer(15, unit="ns")
    dut.reset.value = 1
    await Timer(150, unit="ns")
    dut._log.info(
        "reset = %d, enc_start = %d, p = %x, c = %x, enc_done = %d",
        dut.reset.value,
        dut.enc_start.value,
        dut.p.value,
        dut.c.value,
        dut.enc_done.value,
    )
    assert dut.c.value == 0x9530, f"Ciphertext is not correct, expected 0x9530, got {dut.c.value:#x}"


@cocotb.test()
async def test_encryption_2(dut):
    """Test encryption with plaintext 0xFFFF"""
    await cocotb.start(generate_clock(dut))
    print("RC5 encryption test 2: plaintext 0xFFFF")
    await Timer(5, unit="ns")
    dut.reset.value = 0
    dut.enc_start.value = 1
    dut.p.value = 0xFFFF
    await Timer(15, unit="ns")
    dut.reset.value = 1
    await Timer(150, unit="ns")
    dut._log.info(
        "reset = %d, enc_start = %d, p = %x, c = %x, enc_done = %d",
        dut.reset.value,
        dut.enc_start.value,
        dut.p.value,
        dut.c.value,
        dut.enc_done.value,
    )
    assert dut.c.value == 0x58CB, f"Ciphertext is not correct, expected 0x58CB, got {dut.c.value:#x}"


@cocotb.test()
async def test_encryption_3(dut):
    """Test encryption with plaintext 0x00FF"""
    await cocotb.start(generate_clock(dut))
    print("RC5 encryption test 3: plaintext 0x00FF")
    await Timer(5, unit="ns")
    dut.reset.value = 0
    dut.enc_start.value = 1
    dut.p.value = 0x00FF
    await Timer(15, unit="ns")
    dut.reset.value = 1
    await Timer(150, unit="ns")
    dut._log.info(
        "reset = %d, enc_start = %d, p = %x, c = %x, enc_done = %d",
        dut.reset.value,
        dut.enc_start.value,
        dut.p.value,
        dut.c.value,
        dut.enc_done.value,
    )
    assert dut.c.value == 0xAFE8, f"Ciphertext is not correct, expected 0xAFE8, got {dut.c.value:#x}"


@cocotb.test()
async def test_encryption_4(dut):
    """Test encryption with plaintext 0xFF00"""
    await cocotb.start(generate_clock(dut))
    print("RC5 encryption test 4: plaintext 0xFF00")
    await Timer(5, unit="ns")
    dut.reset.value = 0
    dut.enc_start.value = 1
    dut.p.value = 0xFF00
    await Timer(15, unit="ns")
    dut.reset.value = 1
    await Timer(150, unit="ns")
    dut._log.info(
        "reset = %d, enc_start = %d, p = %x, c = %x, enc_done = %d",
        dut.reset.value,
        dut.enc_start.value,
        dut.p.value,
        dut.c.value,
        dut.enc_done.value,
    )
    assert dut.c.value == 0x86CF, f"Ciphertext is not correct, expected 0x86CF, got {dut.c.value:#x}"


# ✅ CRITICAL: Pytest wrapper function (required by HUD framework)
def test_rc5_enc_16bit_hidden_runner():
    """
    Pytest wrapper for cocotb tests.
    
    This function is REQUIRED for the HUD framework to discover and run the tests.
    It uses cocotb_tools.runner to build and test the Verilog modules.
    """
    import os
    from pathlib import Path
    from cocotb_tools.runner import get_runner

    # Get simulator (defaults to icarus)
    sim = os.getenv("SIM", "icarus")
    proj_path = Path(__file__).resolve().parent.parent

    # IMPORTANT: Both source files are needed for this problem
    sources = [
        proj_path / "sources/CA_8bit.sv",
        proj_path / "sources/rc5_enc_16bit.sv",
    ]

    # Get runner and build
    runner = get_runner(sim)
    runner.build(
        sources=sources,
        hdl_toplevel="rc5_enc_16bit",  # Top-level module
        always=True,  # Always rebuild
    )

    # Run tests
    runner.test(
        hdl_toplevel="rc5_enc_16bit",
        test_module="test_rc5_enc_16bit_hidden",  # Must match this filename (without .py)
    )

