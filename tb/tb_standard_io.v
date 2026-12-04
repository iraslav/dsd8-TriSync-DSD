`timescale 1ns/1ps
module tb_standard_io;
    reg clk=0, rst_n=0, rd=0, wr=0, rx=1;
    reg [7:0] port=0, data=0;
    wire [7:0] rdata, leds;
    wire [6:0] seg;
    wire [3:0] an;
    wire ready, tx;
    integer waits, i, j, hits[0:7], transfers=0;
    reg [7:0] value;
    reg [6:0] codes[0:15];
    io_bus #(.UART_PINS(1),.UART_CLKS_PER_BIT(8),.DISPLAY_DIV_BITS(2)) dut (
        .clk(clk),.rst_n(rst_n),.io_port(port),.io_wdata(data),.io_rdata(rdata),
        .io_rd(rd),.io_wr(wr),.io_ready(ready),.switches(8'hA5),.buttons(5'h1B),
        .leds(leds),.seg(seg),.an(an),.uart_rx(rx),.uart_tx(tx));
    always #5 clk=~clk;
    task access(input bit writing,input [7:0] address,input [7:0] byte_in);
        begin
            @(negedge clk); port=address; data=byte_in; wr=writing; rd=!writing;
            #1; waits=0;
            while (!ready) begin
                @(posedge clk); waits=waits+1;
                if (waits>7) $fatal(1,"FAIL: unbounded I/O stall");
                @(negedge clk); #1;
            end
            value=rdata;
            @(posedge clk); transfers=transfers+1;
            @(negedge clk); rd=0; wr=0;
            #1; if (ready!==0) $fatal(1,"FAIL: idle acknowledged");
        end
    endtask
    task send(input [7:0] byte_in);
        begin
            @(negedge clk); rx=0; repeat(8) @(negedge clk);
            for (integer b=0;b<8;b=b+1) begin rx=byte_in[b]; repeat(8) @(negedge clk); end
            rx=1; repeat(12) @(negedge clk);
        end
    endtask
    initial begin
        codes[0]=7'b0000001; codes[1]=7'b1001111; codes[2]=7'b0010010; codes[3]=7'b0000110;
        codes[4]=7'b1001100; codes[5]=7'b0100100; codes[6]=7'b0100000; codes[7]=7'b0001111;
        codes[8]=7'b0000000; codes[9]=7'b0000100; codes[10]=7'b0001000; codes[11]=7'b1100000;
        codes[12]=7'b0110001; codes[13]=7'b1000010; codes[14]=7'b0110000; codes[15]=7'b0111000;
        for(i=0;i<8;i=i+1) hits[i]=0;
        repeat(3) @(negedge clk); rst_n=1;
        if ({leds,seg,an}!=={8'h00,7'h7F,4'hF}) $fatal(1,"FAIL: reset outputs");
        access(0,0,0); if(value!==8'hA5) $fatal(1,"FAIL: switches");
        access(0,1,0); if(value!==8'h1B) $fatal(1,"FAIL: buttons upper bits");
        access(1,2,8'h5B); if(leds!==8'h5B) $fatal(1,"FAIL: LED latch");
        // Continuous request: each rising edge is a distinct accepted transfer.
        @(negedge clk); wr=1; port=2; data=8'h12;
        @(negedge clk); if(leds!==8'h12 || !ready) $fatal(1,"FAIL: continuous first"); data=8'h34;
        @(negedge clk); if(leds!==8'h34) $fatal(1,"FAIL: continuous second"); wr=0;
        for(i=0;i<256;i=i+1) begin
            if (!(i==0 || i==1 || i==8'h21 || i==8'h22 || i==8'h30 || i==8'h40)) begin
                access(0,i,0); if(value!==0) $fatal(1,"FAIL: write-only/unmapped read %h",i);
            end
        end
        access(1,8'h88,8'hFF); if(leds!==8'h34) $fatal(1,"FAIL: unmapped side effect");
        access(1,8'h31,3); // enable and clear
        if(dut.timer_count!==0) $fatal(1,"FAIL: timer clear precedence");
        repeat(5) @(negedge clk);
        if(dut.timer_count!==5) $fatal(1,"FAIL: timer increments");
        access(1,8'h31,0); value=dut.timer_count;
        repeat(260) @(negedge clk);
        access(0,8'h30,0); if(value!==dut.timer_count) $fatal(1,"FAIL: disabled timer/read");
        access(1,8'h31,2); access(0,8'h30,0); if(value!==0) $fatal(1,"FAIL: timer disabled clear");
        access(1,8'h31,3); repeat(256) @(negedge clk);
        if(dut.timer_count!==0) $fatal(1,"FAIL: timer wrap");
        access(1,8'h31,0);
        // All hexadecimal glyphs, every enable mask, all four scan slots.
        for(i=0;i<16;i=i+1) begin
            access(1,8'h10,(i<<4)|i); access(1,8'h11,3);
            repeat(4) begin
                @(negedge clk); #1;
                if(dut.digit<2) begin
                    if(seg!==codes[i] || an!==(4'hF ^ (1<<dut.digit))) $fatal(1,"FAIL: hex glyph %h",i);
                end else if(an!==4'hF || seg!==7'h7F) $fatal(1,"FAIL: disabled digit");
            end
        end
        for(i=0;i<16;i=i+1) begin
            access(1,8'h11,i);
            repeat(4) begin @(negedge clk); #1;
                if(an !== (i[dut.digit] ? (4'hF ^ (1<<dut.digit)) : 4'hF)) $fatal(1,"FAIL: digit mask");
            end
        end
        access(0,8'h22,0); if(value!==0) $fatal(1,"FAIL: UART reset status");
        access(1,8'h20,8'h48);
        access(0,8'h22,0); if(value!==1) $fatal(1,"FAIL: TX busy status");
        access(1,8'h20,8'hFF); // must not replace in-flight H
        if(dut.u_uart.tx_shift[8:1]!==8'h48) $fatal(1,"FAIL: busy write not ignored");
        wait(!dut.tx_busy);
        send(8'h69); access(0,8'h22,0); if(value!==2) $fatal(1,"FAIL: real RX valid");
        send(8'h21); // overrun retains unread i
        access(0,8'h21,0); if(value!==8'h69) $fatal(1,"FAIL: RX mailbox retention");
        access(0,8'h22,0); if(value!==0) $fatal(1,"FAIL: read-to-clear");
        access(0,8'h21,0); if(value!==0) $fatal(1,"FAIL: empty RX");
        for(i=0;i<256;i=i+1) begin
            access(1,8'h40,i); hits[waits]=hits[waits]+1;
            access(0,8'h40,0); hits[waits]=hits[waits]+1;
            if(value!==i[7:0]) $fatal(1,"FAIL: echo data");
            access(1,2,i); if(waits!=0 || leds!==i[7:0]) $fatal(1,"FAIL: echo blocks unrelated port");
        end
        for(i=0;i<8;i=i+1) begin
            $display("ECHO wait=%0d hits=%0d",i,hits[i]);
            if(!hits[i]) $fatal(1,"FAIL: missing delay bin");
        end
        @(negedge clk); rst_n=0; repeat(2) @(negedge clk);
        if(dut.rx_valid || dut.tx_busy || dut.timer_enable || dut.timer_count || leds || an!==15)
            $fatal(1,"FAIL: repeated reset");
        $display("PASS: tb_standard_io transfers=%0d, all standard ports, 16 glyphs, 16 masks, delays 0..7",transfers);
        $finish;
    end
    initial #2000000 $fatal(1,"FAIL: standard I/O timeout");
    `include "tb/wave_dump.vh"
endmodule
