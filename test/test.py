
# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.triggers import Timer


def hamming_encode(data):
    """Encode 4-bit data into a 7-bit Hamming code."""

    d0 = (data >> 0) & 1
    d1 = (data >> 1) & 1
    d2 = (data >> 2) & 1
    d3 = (data >> 3) & 1

    p1 = d1 ^ d2 ^ d3
    p2 = d0 ^ d2 ^ d3
    p3 = d0 ^ d1 ^ d3

    code = (
        (d3 << 6) |
        (d2 << 5) |
        (d1 << 4) |
        (p1 << 3) |
        (d0 << 2) |
        (p2 << 1) |
        p3
    )

    return code


@cocotb.test()
async def test_hamming_encoder_decoder(dut):

    dut._log.info("Starting Hamming (7,4) verification")

    dut.ena.value = 1
    dut.uio_in.value = 0
    dut.clk.value = 0
    dut.rst_n.value = 1

    # TEST 1: Encoding all 16 possible inputs
    dut._log.info("Testing Hamming encoder")

    for data in range(16):

        dut.ui_in.value = data
        await Timer(10, unit="ns")

        expected = hamming_encode(data)
        actual = int(dut.uo_out.value)

        assert (actual & 0x7F) == expected, (
            f"Encoding failed: input={data:04b}, "
            f"expected={expected:07b}, actual={actual & 0x7F:07b}"
        )

        assert ((actual >> 7) & 1) == 0

    dut._log.info("All 16 encoding tests passed")

    # TEST 2: Decoding all 16 valid codewords
    dut._log.info("Testing Hamming decoder")

    for data in range(16):

        code = hamming_encode(data)

        dut.ui_in.value = 0x80 | code
        await Timer(10, unit="ns")

        actual = int(dut.uo_out.value)

        decoded = actual & 0x0F
        error = (actual >> 4) & 1

        assert decoded == data, (
            f"Decoding failed: code={code:07b}, "
            f"expected={data:04b}, actual={decoded:04b}"
        )

        assert error == 0, (
            f"False error detected for valid codeword {code:07b}"
        )

    dut._log.info("All 16 decoding tests passed")

    # TEST 3: Single-bit error detection and correction
    dut._log.info("Testing single-bit error correction")

    for data in range(16):

        original_code = hamming_encode(data)

        for bit in range(7):

            corrupted_code = original_code ^ (1 << bit)

            dut.ui_in.value = 0x80 | corrupted_code
            await Timer(10, unit="ns")

            actual = int(dut.uo_out.value)

            decoded = actual & 0x0F
            error = (actual >> 4) & 1

            assert decoded == data, (
                f"Correction failed: data={data:04b}, "
                f"flipped bit={bit}, "
                f"decoded={decoded:04b}"
            )

            assert error == 1, (
                f"Error not detected: data={data:04b}, "
                f"flipped bit={bit}"
            )

    dut._log.info("All 112 single-bit correction tests passed")

    dut._log.info("====================================")
    dut._log.info("ALL HAMMING TESTS PASSED")
    dut._log.info("Encoding tests: 16")
    dut._log.info("Decoding tests: 16")
    dut._log.info("Error correction tests: 112")
    dut._log.info("Total tests: 144")
    dut._log.info("====================================")
