`timescale 1ns/1ps
// Public-pin smoke check for the IMAGE-bound synthesized extended system.
// No RTL-private RAM arrays or controller names are assumed to survive synthesis.
module tb_synth_system;
    reg clk=0, rst_n=0;
    wire [7:0] leds;
    wire [6:0] seg;
    wire [3:0] an;
    wire halted, pwm_a_high, pwm_a_low, pwm_b_high, pwm_b_low;
    integer cycles=0;
    reg seen_ah=0, seen_al=0, seen_bh=0, seen_bl=0;
    dsd8_interrupt_top dut (.clk(clk),.rst_n(rst_n),.switches(8'h00),.buttons(5'h00),
        .leds(leds),.seg(seg),.an(an),.halted(halted),.pwm_a_high(pwm_a_high),
        .pwm_a_low(pwm_a_low),.pwm_b_high(pwm_b_high),.pwm_b_low(pwm_b_low));
    always #5 clk=~clk;
    initial begin
        repeat(3) @(negedge clk);
        rst_n=1;
        while (!halted && cycles<300) begin
            @(posedge clk); #1;
            cycles=cycles+1;
            if (^{pwm_a_high,pwm_a_low,pwm_b_high,pwm_b_low,halted,leds} === 1'bx)
                $fatal(1,"FAIL: unknown synthesized output after reset");
            if ((pwm_a_high && pwm_a_low) || (pwm_b_high && pwm_b_low))
                $fatal(1,"FAIL: synthesized PWM overlap");
            seen_ah=seen_ah|pwm_a_high; seen_al=seen_al|pwm_a_low;
            seen_bh=seen_bh|pwm_b_high; seen_bl=seen_bl|pwm_b_low;
        end
        if (!halted || cycles!=225 || leds!==8'hA5 ||
            {seen_ah,seen_al,seen_bh,seen_bl}!==4'b1111 ||
            {pwm_a_high,pwm_a_low,pwm_b_high,pwm_b_low}!==4'b0000)
            $fatal(1,"FAIL: synthesized system postcondition cycles=%0d LED=%h",cycles,leds);
        repeat(4) begin
            @(negedge clk);
            if (!halted || leds!==8'hA5 || {pwm_a_high,pwm_a_low,pwm_b_high,pwm_b_low}!==0)
                $fatal(1,"FAIL: synthesized system post-halt outputs");
        end
        $display("PASS: tb_synth_system (%0d active clocks, LED=A5)",cycles);
        $finish;
    end
    initial #4000 $fatal(1,"FAIL: synthesized system timeout");
    `include "tb/wave_dump.vh"
endmodule
