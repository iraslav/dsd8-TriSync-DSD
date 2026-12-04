`timescale 1ns/1ps
// Public T40-contract test: real ROM/CPU/io_bus/UART, serial stimulus Hi!.
// Expected bounded non-halting execution is distinct from a timeout failure.
module tb_uart_echo;
    reg clk=0,rst_n=0,rx=1;
    wire tx,halted;
    wire [7:0] leds;
    wire [6:0] seg;
    wire [3:0] an;
    integer sent=0, received=0, polls=0, reads=0, writes=0, retired=0;
    reg [7:0] expected[0:2];
    reg [3:0] held_flags;
    reg [7:0] decoded;
    dsd8_uart_top #(.IMAGE("sim/uart_echo.hex"),.CLKS_PER_BIT(8)) dut (
        .clk(clk),.rst_n(rst_n),.switches(8'h00),.buttons(5'b0),
        .uart_rx(rx),.uart_tx(tx),.leds(leds),.seg(seg),.an(an),.halted(halted));
    always #5 clk=~clk;
    always @(posedge clk) if(rst_n) begin
        if(dut.io_rd && dut.io_ready && dut.io_port==8'h22) polls=polls+1;
        if(dut.io_rd && dut.io_ready && dut.io_port==8'h21) begin
            if(!dut.u_io.rx_valid || dut.io_rdata!==expected[reads]) $fatal(1,"FAIL: RX accepted data");
            reads=reads+1;
        end
        if(dut.io_wr && dut.io_ready && dut.io_port==8'h20) begin
            if(dut.u_io.tx_busy || dut.io_wdata!==expected[writes]) $fatal(1,"FAIL: TX acceptance");
            writes=writes+1;
        end
        if(dut.u_cpu.retire) begin
            retired=retired+1;
            if(dut.u_cpu.retire_ir[15:12]==14 && dut.u_cpu.retire_flags!==dut.u_cpu.flags_out)
                $fatal(1,"FAIL: I/O flags changed");
        end
    end
    task send(input [7:0] value);
        begin
            @(negedge clk); rx=0; repeat(8) @(negedge clk);
            for(integer i=0;i<8;i=i+1) begin rx=value[i]; repeat(8) @(negedge clk); end
            rx=1; repeat(10) @(negedge clk); sent=sent+1;
        end
    endtask
    initial begin
        expected[0]=8'h48; expected[1]=8'h69; expected[2]=8'h21;
        repeat(3) @(negedge clk); rst_n=1;
        repeat(40) @(negedge clk);
        for(integer k=0;k<3;k=k+1) begin
            send(expected[k]); wait(received==k+1); repeat(24) @(negedge clk);
        end
        repeat(100) @(negedge clk);
        if(halted || reads!=3 || writes!=3 || received!=3 || polls<6 || dut.u_io.rx_valid || dut.u_io.tx_busy)
            $fatal(1,"FAIL: UART echo postconditions");
        for(integer k=0;k<256;k=k+1)
            if(dut.u_cpu.u_dmem.mem[k]!==0) $fatal(1,"FAIL: I/O disturbed RAM");
        $display("UART terminal: Hi!");
        $display("PASS: tb_uart_echo sent=%0d RX_reads=%0d TX_frames=%0d polls=%0d retired=%0d expected_nonhalting=1",sent,reads,received,polls,retired);
        $finish;
    end
    initial begin
        wait(rst_n);
        forever begin
            @(negedge tx);
            repeat(4) @(negedge clk);
            if(tx!==0) $fatal(1,"FAIL: serial start center");
            for(integer b=0;b<8;b=b+1) begin repeat(8) @(negedge clk); decoded[b]=tx; end
            repeat(8) @(negedge clk);
            if(tx!==1 || received>=3 || decoded!==expected[received]) $fatal(1,"FAIL: independent TX frame %h",decoded);
            $display("TX frame %0d = %02h at %0t",received,decoded,$time);
            received=received+1;
        end
    end
    initial #100000 $fatal(1,"FAIL: UART echo watchdog, expected frames missing");
    `include "tb/wave_dump.vh"
endmodule
