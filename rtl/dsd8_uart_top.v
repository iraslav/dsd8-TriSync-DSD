// Serial-capable system shell; the frozen dsd8_top pin list is unchanged.
module dsd8_uart_top #(
    parameter IMAGE = "program.hex",
    parameter CLKS_PER_BIT = 16
) (
    input wire clk, input wire rst_n,
    input wire [7:0] switches, input wire [4:0] buttons,
    input wire uart_rx, output wire uart_tx,
    output wire [7:0] leds, output wire [6:0] seg,
    output wire [3:0] an, output wire halted
);
    wire [8:0] imem_addr;
    wire [15:0] imem_data;
    wire [7:0] io_port, io_wdata, io_rdata;
    wire io_rd, io_wr, io_ready;
    instr_memory #(.IMAGE(IMAGE)) u_imem (.clk(clk),.addr(imem_addr),.data(imem_data));
    dsd8_cpu u_cpu (.clk(clk),.rst_n(rst_n),.imem_addr(imem_addr),.imem_data(imem_data),
        .io_port(io_port),.io_wdata(io_wdata),.io_rdata(io_rdata),.io_rd(io_rd),
        .io_wr(io_wr),.io_ready(io_ready),.halted(halted),.retire(),.retire_pc(),
        .retire_ir(),.retire_rf_we(),.retire_rf_addr(),.retire_rf_data(),
        .retire_mem_we(),.retire_mem_addr(),.retire_mem_data(),.retire_flags());
    io_bus #(.UART_PINS(1),.UART_CLKS_PER_BIT(CLKS_PER_BIT)) u_io (
        .clk(clk),.rst_n(rst_n),.io_port(io_port),.io_wdata(io_wdata),.io_rdata(io_rdata),
        .io_rd(io_rd),.io_wr(io_wr),.io_ready(io_ready),.switches(switches),
        .buttons(buttons),.leds(leds),.seg(seg),.an(an),.uart_rx(uart_rx),.uart_tx(uart_tx));
endmodule
