
`default_nettype none

module tt_um_dhiyajanky_hamming74 (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,

    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,

    input  wire ena,
    input  wire clk,
    input  wire rst_n
);

wire [7:0] hamming_output;

robbertvanginkel_hamming74 hamming_core (
    .io_in(ui_in),
    .io_out(hamming_output)
);

assign uo_out  = hamming_output;
assign uio_out = 8'b00000000;
assign uio_oe  = 8'b00000000;

wire _unused = &{ena, clk, rst_n, uio_in, 1'b0};

endmodule

`default_nettype wire
