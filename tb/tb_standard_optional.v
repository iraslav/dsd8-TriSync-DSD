`timescale 1ns/1ps
module tb_standard_optional;
    reg clk=0,rst_n=0;
    wire [7:0] leds;
    wire [6:0] seg;
    wire [3:0] an;
    wire halted,ah,al,bh,bl;
    integer rises=0;
    dsd8_interrupt_top #(.IMAGE("sim/standard_optional.hex")) dut (
        .clk(clk),.rst_n(rst_n),.switches(8'h00),.buttons(5'b0),.leds(leds),
        .seg(seg),.an(an),.halted(halted),.pwm_a_high(ah),.pwm_a_low(al),.pwm_b_high(bh),.pwm_b_low(bl));
    always #5 clk=~clk;
    always @(posedge ah) if(rst_n) rises=rises+1;
    always @(negedge clk) if(rst_n && ((ah && al)||(bh && bl))) $fatal(1,"FAIL: PWM overlap");
    initial begin
        repeat(3) @(negedge clk); rst_n=1;
        wait(halted); @(negedge clk);
        if(leds!==8'hA5 || dut.u_cpu.u_regfile.regs[1]!==8'hA5 ||
           dut.u_cpu.u_regfile.regs[2]==0 || dut.u_cpu.u_regfile.regs[3]!==8'h14 ||
           dut.u_cpu.u_regfile.regs[4]!==0 || rises<3 || dut.u_io_bus.seg_value!==8'hA5)
            $fatal(1,"FAIL: standard/optional isolation");
        $display("PASS: tb_standard_optional LEDs=A5, standard timer=%0d, event=14 then 00, PWM rises=%0d",dut.u_cpu.u_regfile.regs[2],rises);
        $finish;
    end
    initial #100000 $fatal(1,"FAIL: standard/optional timeout");
    `include "tb/wave_dump.vh"
endmodule
