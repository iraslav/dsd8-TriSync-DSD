`timescale 1ns/1ps
// A legal read responder drives useful data ONLY on the accepting edge.
// Exercise the core directly, without relying on the idle values of io_bus.
module tb_cpu_handshake;
    reg clk = 0, rst_n = 0;
    always #5 clk = ~clk;
    wire [8:0] pc;
    wire [7:0] port, wdata, wb_data;
    wire rd, wr, retire, halted;
    reg [15:0] word;
    integer waits = 0, accepted = 0, retired = 0;
    wire ready = (rd || wr) && waits == 4;
    wire [7:0] response = rd && ready ? 8'hA6 : 8'hDE;
    always @* case (pc)
        0: word = 16'hE255; // IN R1,55
        1: word = 16'hE356; // OUT 56,R1
        default: word = 16'hF000;
    endcase
    dsd8_cpu dut (.clk(clk), .rst_n(rst_n), .imem_addr(pc), .imem_data(word),
        .io_rd(rd), .io_wr(wr), .io_ready(ready), .io_port(port),
        .io_wdata(wdata), .io_rdata(response), .retire(retire), .halted(halted),
        .retire_rf_data(wb_data));

    always @(posedge clk) if (rst_n) begin
        if (rd || wr) begin
            if ({pc,port,rd,wr} !== (accepted == 0 ? {9'd0,8'h55,2'b10} : {9'd1,8'h56,2'b01}) ||
                (wr && wdata !== 8'hA6) || dut.flags_out !== 0 ||
                {retire,dut.pc_en_w,dut.rf_we_w,dut.dmem_we_w,dut.flags_we_w} !== 0)
                $fatal(1,"FAIL: request or architectural state changed during access");
            if (ready) begin accepted <= accepted + 1; waits <= 0; end
            else waits <= waits + 1;
        end else if (waits != 0) $fatal(1,"FAIL: request dropped before acknowledge");
        if (retire) begin
            if (retired == 0 && wb_data !== 8'hA6)
                $fatal(1,"FAIL: IN accepted A6 but wrote %02h", wb_data);
            retired <= retired + 1;
        end
    end
    initial begin
        repeat (3) @(negedge clk); rst_n = 1;
        wait (halted); repeat (3) @(negedge clk);
        if (pc !== 2 || retired != 3 || accepted != 2)
            $fatal(1,"FAIL: completion counts PC=%h retired=%d accepted=%d",pc,retired,accepted);
        $display("PASS: tb_cpu_handshake"); $finish;
    end
    initial #1000 $fatal(1,"FAIL: handshake timeout");
    `include "tb/wave_dump.vh"
endmodule
