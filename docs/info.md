
# How it works

This project implements a Hamming (7,4) encoder and decoder using Verilog HDL.

The encoder accepts 4-bit input data and generates a 7-bit Hamming codeword using three parity bits calculated through XOR operations.

The decoder accepts a 7-bit codeword and calculates a 3-bit syndrome to identify the position of a single-bit error. It corrects the corrupted bit and recovers the original 4-bit data.

The operation is selected using the mode input:

- Mode 0: Encoding (4-bit data to 7-bit codeword).
- Mode 1: Decoding (7-bit codeword to 4-bit data).

The design uses combinational logic and does not require a clock for encoding or decoding.

# How to test

The design is verified using Cocotb and Icarus Verilog.

The testbench performs the following tests:

1. Encoding all 16 possible 4-bit input combinations.
2. Decoding all 16 valid Hamming codewords.
3. Detecting and correcting single-bit errors at all seven bit positions for every valid codeword.

A total of 144 verification cases are performed.

To run the RTL simulation:

1. Navigate to the test directory.
2. Execute:

   ```bash
   make -B
   ```

3. Check the simulation results to verify that all encoding, decoding and error-correction tests pass.

# External hardware

No external hardware is required. The design is implemented as a digital ASIC using the SKY130 technology platform.
