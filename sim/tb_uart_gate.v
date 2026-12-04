`timescale 1ns/1ps
// Public pins only: works unchanged against the generic serial-system netlist.
module tb_uart_gate;
    reg clk=0,rst_n=0,rx=1;
    wire tx,halted;
    wire [7:0] leds;
    wire [6:0] seg;
    wire [3:0] an;
    reg [7:0] expected[0:2],decoded;
    integer received=0;
    dsd8_uart_top dut(.clk(clk),.rst_n(rst_n),.switches(8'h00),.buttons(5'b0),
        .uart_rx(rx),.uart_tx(tx),.leds(leds),.seg(seg),.an(an),.halted(halted));
    always #5 clk=~clk;
    initial begin
        expected[0]=72; expected[1]=105; expected[2]=33;
        repeat(3) @(negedge clk); rst_n=1;
        repeat(40) @(negedge clk);
        for(integer k=0;k<3;k=k+1) begin
            rx=0; repeat(16) @(negedge clk);
            for(integer b=0;b<8;b=b+1) begin rx=expected[k][b]; repeat(16) @(negedge clk); end
            rx=1; repeat(20) @(negedge clk);
            wait(received==k+1); repeat(40) @(negedge clk);
        end
        if(halted || received!=3) $fatal(1,"FAIL: generic UART echo");
        $display("PASS: tb_uart_gate independently decoded Hi! on synthesized serial pins"); $finish;
    end
    initial begin
        wait(rst_n);
        forever begin
            @(negedge tx); repeat(8) @(negedge clk);
            if(tx!==0) $fatal(1,"FAIL: generic UART start");
            for(integer b=0;b<8;b=b+1) begin repeat(16) @(negedge clk); decoded[b]=tx; end
            repeat(16) @(negedge clk);
            if(tx!==1 || received>=3 || decoded!==expected[received]) $fatal(1,"FAIL: generic UART frame");
            received=received+1;
        end
    end
    initial #100000 $fatal(1,"FAIL: generic UART timeout");
endmodule
