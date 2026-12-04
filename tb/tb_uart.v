`timescale 1ns/1ps
module tb_uart;
    reg clk=0,rst_n=0,write=0,read_rx=0;
    reg [7:0] data=0;
    wire tx,busy,valid;
    wire [7:0] received;
    uart #(.CLKS_PER_BIT(8)) dut(.clk(clk),.rst_n(rst_n),.rx(tx),.tx(tx),
        .tx_write(write),.tx_data(data),.tx_busy(busy),.rx_read(read_rx),
        .rx_data(received),.rx_valid(valid));
    always #5 clk=~clk;
    integer i,b;
    reg [7:0] expected;
    initial begin
        repeat(3) @(negedge clk); rst_n=1;
        for(i=0;i<256;i=i+1) begin
            expected=i;
            @(negedge clk); data=i; write=1;
            @(negedge clk); write=0;
            if(tx!==0 || !busy) $fatal(1,"FAIL: UART start");
            // Independently decode the physical TX wire at bit centers.
            repeat(3) @(negedge clk);
            if(tx!==0) $fatal(1,"FAIL: UART start width");
            for(b=0;b<8;b=b+1) begin
                repeat(8) @(negedge clk);
                if(tx!==expected[b]) $fatal(1,"FAIL: UART serial bit %0d",b);
            end
            repeat(8) @(negedge clk); if(tx!==1) $fatal(1,"FAIL: UART stop");
            wait(valid); if(received!==expected) $fatal(1,"FAIL: UART loopback byte");
            wait(!busy); @(negedge clk); read_rx=1;
            @(negedge clk); read_rx=0;
            if(valid || tx!==1) $fatal(1,"FAIL: UART idle/clear");
        end
        $display("PASS: tb_uart all 256 bytes, independently decoded 8N1 frames and real RX loopback"); $finish;
    end
    initial #1000000 $fatal(1,"FAIL: UART timeout");
    `include "tb/wave_dump.vh"
endmodule
