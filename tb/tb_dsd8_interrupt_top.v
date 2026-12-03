`timescale 1ns/1ps

module tb_dsd8_interrupt_top;

    reg        clk;
    reg        rst_n;
    reg  [7:0] switches;
    reg  [4:0] buttons;
    wire [7:0] leds;
    wire [6:0] seg;
    wire [3:0] an;
    wire       halted;
    wire       pwm_a_high;
    wire       pwm_a_low;
    wire       pwm_b_high;
    wire       pwm_b_low;
    integer    cycles;
    integer    errors;
    reg        seen_pwm_a_high;
    reg        seen_pwm_a_low;
    reg        seen_pwm_b_high;
    reg        seen_pwm_b_low;

    dsd8_interrupt_top #(.IMAGE("sim/interrupt_smoke.hex")) dut (
        .clk      (clk),
        .rst_n    (rst_n),
        .switches (switches),
        .buttons  (buttons),
        .leds     (leds),
        .seg      (seg),
        .an       (an),
        .halted   (halted),
        .pwm_a_high(pwm_a_high),
        .pwm_a_low (pwm_a_low),
        .pwm_b_high(pwm_b_high),
        .pwm_b_low (pwm_b_low)
    );

    always #5 clk = ~clk;

    initial begin
        clk = 1'b0;
        rst_n = 1'b0;
        switches = 8'h00;
        buttons = 5'h00;
        cycles = 0;
        errors = 0;
        seen_pwm_a_high = 1'b0;
        seen_pwm_a_low = 1'b0;
        seen_pwm_b_high = 1'b0;
        seen_pwm_b_low = 1'b0;

        repeat (3) @(posedge clk);
        @(negedge clk);
        rst_n = 1'b1;

        while (!halted && cycles < 1000) begin
            @(posedge clk);
            #1;
            cycles = cycles + 1;
            if (pwm_a_high && pwm_a_low) begin
                $display("FAIL: integrated channel A outputs overlap");
                errors = errors + 1;
            end
            if (pwm_b_high && pwm_b_low) begin
                $display("FAIL: integrated channel B outputs overlap");
                errors = errors + 1;
            end
            if (pwm_a_high) seen_pwm_a_high = 1'b1;
            if (pwm_a_low) seen_pwm_a_low = 1'b1;
            if (pwm_b_high) seen_pwm_b_high = 1'b1;
            if (pwm_b_low) seen_pwm_b_low = 1'b1;
        end

        if (!halted) begin
            $display("FAIL: CPU did not halt within 1000 cycles");
            errors = errors + 1;
        end
        if (leds !== 8'hA5) begin
            $display("FAIL: expected LED value A5, got %02X", leds);
            errors = errors + 1;
        end
        if (dut.u_interrupt_controller.timer_a_irq !== 1'b0) begin
            $display("FAIL: Timer A IRQ flag was not cleared by the program");
            errors = errors + 1;
        end
        if (!seen_pwm_a_high || !seen_pwm_a_low ||
            !seen_pwm_b_high || !seen_pwm_b_low) begin
            $display("FAIL: CPU program did not drive both integrated PWM channels");
            errors = errors + 1;
        end
        if (dut.u_cpu.u_dmem.mem[8'hF0] !== 8'h10 ||
            dut.u_cpu.u_dmem.mem[8'hF1] !== 8'h00 ||
            dut.u_cpu.u_dmem.mem[8'hF2] !== 8'h06 ||
            dut.u_cpu.u_dmem.mem[8'hF3] !== 8'h00 ||
            dut.u_cpu.u_dmem.mem[8'hF4] !== 8'h01 ||
            dut.u_cpu.u_dmem.mem[8'hF5] !== 8'h18 ||
            dut.u_cpu.u_dmem.mem[8'hF6] !== 8'h00 ||
            dut.u_cpu.u_dmem.mem[8'hF7] !== 8'h09 ||
            dut.u_cpu.u_dmem.mem[8'hF8] !== 8'h00 ||
            dut.u_cpu.u_dmem.mem[8'hF9] !== 8'h02 ||
            dut.u_cpu.u_dmem.mem[8'hFA] !== 8'h03) begin
            $display("FAIL: CPU PWM register readback did not match programmed settings");
            errors = errors + 1;
        end
        if (pwm_a_high || pwm_a_low || pwm_b_high || pwm_b_low ||
            dut.u_pwm_controller.enable_a || dut.u_pwm_controller.enable_b) begin
            $display("FAIL: CPU program did not safely disable both PWM channels before halt");
            errors = errors + 1;
        end

        if (errors == 0)
            $display("PASS: tb_dsd8_interrupt_top (%0d cycles)", cycles);
        else
            $fatal(1, "FAIL: tb_dsd8_interrupt_top had %0d error(s)", errors);
        $finish;
    end

`include "tb/wave_dump.vh"

endmodule
