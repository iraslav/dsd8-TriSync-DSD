`timescale 1ns/1ps
// Additional contract harness; the original tb/tb_dsd8.v is preserved.
module tb_spec_contract;
    reg clk=0,rst_n=0;
    wire [7:0] leds;
    wire [6:0] seg;
    wire [3:0] an;
    wire halted;
    reg [1023:0] image,trace_file;
    integer f,seq=0,cycles=0,stalls=0,reads=0,writes=0;
    dsd8_top #(.IMAGE("sim/multiply.hex")) dut(.clk(clk),.rst_n(rst_n),
        .switches(8'hA5),.buttons(5'h1B),.leds(leds),.seg(seg),.an(an),.halted(halted));
    always #5 clk=~clk;
    initial begin
        if(!$value$plusargs("IMAGE=%s",image) || !$value$plusargs("TRACE=%s",trace_file))
            $fatal(1,"FAIL: image/trace required");
        #1; $readmemh(image,dut.u_imem.mem);
        f=$fopen(trace_file,"w"); if(!f) $fatal(1,"FAIL: trace open");
        repeat(3) @(negedge clk); rst_n=1;
        wait(halted); repeat(4) @(negedge clk);
        $fclose(f);
        $display("SIDE leds=%02h seg_value=%02h seg_enable=%01h cycles=%0d retired=%0d stalls=%0d reads=%0d writes=%0d",leds,dut.u_io.seg_value,dut.u_io.seg_enable,cycles,seq,stalls,reads,writes);
        for(integer a=0;a<256;a=a+1) $display("RAM %02h %02h",a[7:0],dut.u_cpu.u_dmem.mem[a]);
        $display("PASS: tb_spec_contract"); $finish;
    end
    always @(posedge clk) if(rst_n && !halted) begin
        cycles=cycles+1;
        if((dut.io_rd || dut.io_wr) && !dut.io_ready) stalls=stalls+1;
        if(dut.io_ready && dut.io_rd) reads=reads+1;
        if(dut.io_ready && dut.io_wr) writes=writes+1;
        if(dut.cpu_retire) begin
            seq=seq+1;
            $fdisplay(f,"%04d %03X %04X %01d %01d %02X %01d %02X %02X %04b",seq,
                dut.cpu_retire_pc,dut.cpu_retire_ir,dut.cpu_retire_rf_we,dut.cpu_retire_rf_addr,
                dut.cpu_retire_rf_data,dut.cpu_retire_mem_we,dut.cpu_retire_mem_addr,
                dut.cpu_retire_mem_data,dut.cpu_retire_flags);
        end
    end
    initial #2000000 $fatal(1,"FAIL: contract watchdog");
    `include "tb/wave_dump.vh"
endmodule
