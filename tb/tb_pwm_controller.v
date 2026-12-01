`timescale 1ns/1ps

module tb_pwm_controller;

    reg        clk;
    reg        rst_n;
    reg  [7:0] io_port;
    reg  [7:0] io_wdata;
    wire [7:0] io_rdata;
    reg        io_rd;
    reg        io_wr;
    wire       io_ready;
    wire       pwm_a_high;
    wire       pwm_a_low;
    wire       pwm_b_high;
    wire       pwm_b_low;
    integer    errors;
    integer    cycles;
    integer    a_blank_run;
    integer    b_blank_run;
    integer    a_max_blank;
    integer    b_max_blank;
    integer    high_samples;
    integer    a_prev_side;
    integer    b_prev_side;
    reg        a_seen_high;
    reg        a_seen_low;
    reg        b_seen_high;
    reg        b_seen_low;

    pwm_controller dut (
        .clk        (clk),
        .rst_n      (rst_n),
        .io_port    (io_port),
        .io_wdata   (io_wdata),
        .io_rdata   (io_rdata),
        .io_rd      (io_rd),
        .io_wr      (io_wr),
        .io_ready   (io_ready),
        .pwm_a_high (pwm_a_high),
        .pwm_a_low  (pwm_a_low),
        .pwm_b_high (pwm_b_high),
        .pwm_b_low  (pwm_b_low)
    );

    always #5 clk = ~clk;

    // Outputs are registered: check every settled edge, across ALL scenarios.
    always @(negedge clk) if (rst_n) begin
        if ((^{pwm_a_high,pwm_a_low,pwm_b_high,pwm_b_low}) === 1'bx ||
            (pwm_a_high && pwm_a_low) || (pwm_b_high && pwm_b_low))
            $fatal(1,"FAIL: unknown or overlapping PWM outputs");
    end

    task write_port;
        input [7:0] port;
        input [7:0] data;
        begin
            @(negedge clk);
            io_port = port;
            io_wdata = data;
            io_wr = 1'b1;
            @(posedge clk);
            #1;
            io_wr = 1'b0;
        end
    endtask

    task check_port;
        input [7:0] port;
        input [7:0] expected;
        input [8*40-1:0] label_text;
        begin
            io_port = port;
            io_rd = 1'b1;
            #1;
            if (io_rdata !== expected) begin
                $display("FAIL: %0s expected %02X, got %02X",
                         label_text, expected, io_rdata);
                errors = errors + 1;
            end
            io_rd = 1'b0;
        end
    endtask

    initial begin
        clk = 1'b0;
        rst_n = 1'b0;
        io_port = 8'h00;
        io_wdata = 8'h00;
        io_rd = 1'b0;
        io_wr = 1'b0;
        errors = 0;
        cycles = 0;
        a_blank_run = 0;
        b_blank_run = 0;
        a_max_blank = 0;
        b_max_blank = 0;
        a_prev_side = 0;
        b_prev_side = 0;
        a_seen_high = 1'b0;
        a_seen_low = 1'b0;
        b_seen_high = 1'b0;
        b_seen_low = 1'b0;

        repeat (2) @(posedge clk);
        @(negedge clk);
        rst_n = 1'b1;
        #1;
        check_port(8'h60, 8'h00, "reset enables");
        if (pwm_a_high || pwm_a_low || pwm_b_high || pwm_b_low) begin
            $display("FAIL: reset did not hold PWM outputs low");
            errors = errors + 1;
        end
        if (io_ready !== 1'b1) begin
            $display("FAIL: PWM register interface is not ready");
            errors = errors + 1;
        end

        write_port(8'h61, 8'h04);
        write_port(8'h62, 8'h00);
        write_port(8'h63, 8'h02);
        write_port(8'h64, 8'h00);
        write_port(8'h65, 8'h00);
        write_port(8'h66, 8'h06);
        write_port(8'h67, 8'h00);
        write_port(8'h68, 8'h03);
        write_port(8'h69, 8'h00);
        write_port(8'h6A, 8'h00);
        write_port(8'h62, 8'h01);
        write_port(8'h64, 8'h01);
        write_port(8'h67, 8'h01);
        write_port(8'h69, 8'h01);
        check_port(8'h62, 8'h01, "channel A period high byte");
        check_port(8'h64, 8'h01, "channel A duty high byte");
        check_port(8'h67, 8'h01, "channel B period high byte");
        check_port(8'h69, 8'h01, "channel B duty high byte");
        write_port(8'h62, 8'h00);
        write_port(8'h64, 8'h00);
        write_port(8'h67, 8'h00);
        write_port(8'h69, 8'h00);
        check_port(8'h61, 8'h04, "channel A period");
        check_port(8'h63, 8'h02, "channel A duty");
        check_port(8'h65, 8'h00, "channel A dead-time");
        check_port(8'h66, 8'h06, "channel B period");
        check_port(8'h68, 8'h03, "channel B duty");
        check_port(8'h6A, 8'h00, "channel B dead-time");
        write_port(8'h60, 8'h03);

        for (cycles = 0; cycles < 12; cycles = cycles + 1) begin
            @(posedge clk);
            #1;
            if (pwm_a_high !== ((cycles % 4) < 2) ||
                pwm_a_low !== ((cycles % 4) >= 2)) begin
                $display("FAIL: channel A period/duty at sample %0d",
                         cycles);
                errors = errors + 1;
            end
            if (pwm_b_high !== ((cycles % 6) < 3) ||
                pwm_b_low !== ((cycles % 6) >= 3)) begin
                $display("FAIL: channel B period/duty at sample %0d",
                         cycles);
                errors = errors + 1;
            end
        end

        write_port(8'h60, 8'h00);
        write_port(8'h65, 8'h01);
        write_port(8'h6A, 8'h02);
        write_port(8'h60, 8'h03);
        a_blank_run = 0;
        b_blank_run = 0;
        a_max_blank = 0;
        b_max_blank = 0;
        a_seen_high = 1'b0;
        a_seen_low = 1'b0;
        b_seen_high = 1'b0;
        b_seen_low = 1'b0;
        a_prev_side = 0;
        b_prev_side = 0;

        for (cycles = 0; cycles < 48; cycles = cycles + 1) begin
            @(posedge clk);
            #1;
            if (pwm_a_high && pwm_a_low) begin
                $display("FAIL: channel A complementary outputs overlap");
                errors = errors + 1;
            end
            if (pwm_b_high && pwm_b_low) begin
                $display("FAIL: channel B complementary outputs overlap");
                errors = errors + 1;
            end

            if (pwm_a_high) a_seen_high = 1'b1;
            if (pwm_a_low) a_seen_low = 1'b1;
            if (pwm_a_high || pwm_a_low) begin
                if (a_prev_side != 0 &&
                    ((pwm_a_high && a_prev_side == 2) ||
                     (pwm_a_low && a_prev_side == 1)) &&
                    a_blank_run != 1) begin
                    $display("FAIL: channel A transition dead-time was %0d, expected 1",
                             a_blank_run);
                    errors = errors + 1;
                end
                a_prev_side = pwm_a_high ? 1 : 2;
                a_blank_run = 0;
            end else begin
                a_blank_run = a_blank_run + 1;
                if (a_blank_run > a_max_blank)
                    a_max_blank = a_blank_run;
            end

            if (pwm_b_high) b_seen_high = 1'b1;
            if (pwm_b_low) b_seen_low = 1'b1;
            if (pwm_b_high || pwm_b_low) begin
                if (b_prev_side != 0 &&
                    ((pwm_b_high && b_prev_side == 2) ||
                     (pwm_b_low && b_prev_side == 1)) &&
                    b_blank_run != 2) begin
                    $display("FAIL: channel B transition dead-time was %0d, expected 2",
                             b_blank_run);
                    errors = errors + 1;
                end
                b_prev_side = pwm_b_high ? 1 : 2;
                b_blank_run = 0;
            end else begin
                b_blank_run = b_blank_run + 1;
                if (b_blank_run > b_max_blank)
                    b_max_blank = b_blank_run;
            end
        end

        if (!a_seen_high || !a_seen_low || a_max_blank != 1) begin
            $display("FAIL: channel A PWM/dead-time behavior high=%0d low=%0d blank=%0d",
                     a_seen_high, a_seen_low, a_max_blank);
            errors = errors + 1;
        end
        if (!b_seen_high || !b_seen_low || b_max_blank != 2) begin
            $display("FAIL: channel B PWM/dead-time behavior high=%0d low=%0d blank=%0d",
                     b_seen_high, b_seen_low, b_max_blank);
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h61, 8'h0A);
        write_port(8'h62, 8'h00);
        write_port(8'h63, 8'h08);
        write_port(8'h64, 8'h00);
        write_port(8'h65, 8'h00);
        write_port(8'h60, 8'h01);
        repeat (6) @(posedge clk);
        #1;
        if (dut.u_pwm_a.phase_count !== 16'h0006) begin
            $display("FAIL: phase counter did not reach expected live-update point");
            errors = errors + 1;
        end
        write_port(8'h61, 8'h04);
        if (dut.u_pwm_a.phase_count !== 16'h0007) begin
            $display("FAIL: period write did not preserve the current phase for that edge");
            errors = errors + 1;
        end
        @(posedge clk);
        #1;
        if (dut.u_pwm_a.phase_count !== 16'h0000 || !pwm_a_high || pwm_a_low) begin
            $display("FAIL: shortened live period did not recover and restart at phase zero");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h61, 8'h08);
        write_port(8'h63, 8'h06);
        write_port(8'h60, 8'h01);
        repeat (3) @(posedge clk);
        #1;
        if (!pwm_a_high || pwm_a_low) begin
            $display("FAIL: live duty-change setup was not in the high interval");
            errors = errors + 1;
        end
        write_port(8'h63, 8'h02);
        if (!pwm_a_high || pwm_a_low) begin
            $display("FAIL: duty update affected the output before its next PWM sample");
            errors = errors + 1;
        end
        @(posedge clk);
        #1;
        if (pwm_a_high || !pwm_a_low) begin
            $display("FAIL: live duty change did not take effect at the next phase sample");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h61, 8'h02);
        write_port(8'h63, 8'h01);
        write_port(8'h65, 8'h00);
        write_port(8'h60, 8'h01);
        for (cycles = 0; cycles < 8; cycles = cycles + 1) begin
            @(posedge clk);
            #1;
            if (pwm_a_high !== ((cycles % 2) == 0) ||
                pwm_a_low !== ((cycles % 2) != 0)) begin
                $display("FAIL: period-2 duty-1 timing at sample %0d", cycles);
                errors = errors + 1;
            end
        end
        write_port(8'h60, 8'h00);
        write_port(8'h61, 8'h01);
        write_port(8'h63, 8'h01);
        write_port(8'h60, 8'h01);
        repeat (4) @(posedge clk);
        #1;
        if (!pwm_a_high || pwm_a_low) begin
            $display("FAIL: period-1 duty-1 did not produce continuous high-side output");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h61, 8'h00);
        write_port(8'h62, 8'h02);
        write_port(8'h63, 8'h00);
        write_port(8'h64, 8'h02);
        write_port(8'h65, 8'hFF);
        write_port(8'h60, 8'h01);
        for (cycles = 0; cycles < 255; cycles = cycles + 1) begin
            @(posedge clk);
            #1;
            if (pwm_a_high || pwm_a_low) begin
                $display("FAIL: maximum dead-time ended before 255 blank cycles");
                errors = errors + 1;
            end
        end
        @(posedge clk);
        #1;
        if (!pwm_a_high || pwm_a_low) begin
            $display("FAIL: maximum dead-time did not activate after 255 blank cycles");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h61, 8'hFF);
        write_port(8'h62, 8'hFF);
        write_port(8'h63, 8'h01);
        write_port(8'h64, 8'h00);
        write_port(8'h65, 8'h00);
        write_port(8'h60, 8'h01);
        high_samples = 0;
        for (cycles = 0; cycles < 65535; cycles = cycles + 1) begin
            @(posedge clk);
            #1;
            if (pwm_a_high !== (dut.u_pwm_a.phase_count == 16'h0001) ||
                pwm_a_low !== (dut.u_pwm_a.phase_count != 16'h0001)) begin
                $display("FAIL: period-FFFF duty-1 output/phase mismatch at sample %0d",
                         cycles);
                errors = errors + 1;
            end
            if (pwm_a_high)
                high_samples = high_samples + 1;
        end
        if (high_samples != 1 || dut.u_pwm_a.phase_count !== 16'h0000) begin
            $display("FAIL: period-FFFF did not produce one exact pulse per 65535 clocks");
            errors = errors + 1;
        end
        @(posedge clk);
        #1;
        if (!pwm_a_high || pwm_a_low) begin
            $display("FAIL: period-FFFF did not restart its duty-1 pulse after wrap");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h63, 8'hFF);
        write_port(8'h64, 8'hFF);
        write_port(8'h60, 8'h01);
        repeat (4) @(posedge clk);
        #1;
        if (!pwm_a_high || pwm_a_low) begin
            $display("FAIL: maximum duty did not remain continuously high-side");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h61, 8'h08);
        write_port(8'h62, 8'h00);
        write_port(8'h63, 8'h02);
        write_port(8'h64, 8'h00);
        write_port(8'h65, 8'h03);
        write_port(8'h60, 8'h01);
        a_seen_low = 1'b0;
        for (cycles = 0; cycles < 32; cycles = cycles + 1) begin
            @(posedge clk);
            #1;
            if (pwm_a_high) begin
                $display("FAIL: dead-time longer than the 2-cycle high interval passed a pulse");
                errors = errors + 1;
            end
            if (pwm_a_low)
                a_seen_low = 1'b1;
            if (pwm_a_high && pwm_a_low) begin
                $display("FAIL: long-dead-time complementary outputs overlapped");
                errors = errors + 1;
            end
        end
        if (!a_seen_low) begin
            $display("FAIL: long-dead-time channel never entered its low-side interval");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h02);
        b_seen_high = 1'b0;
        b_seen_low = 1'b0;
        for (cycles = 0; cycles < 12; cycles = cycles + 1) begin
            @(posedge clk);
            #1;
            if (pwm_a_high || pwm_a_low) begin
                $display("FAIL: disabled channel A kept driving");
                errors = errors + 1;
            end
            if (pwm_b_high) b_seen_high = 1'b1;
            if (pwm_b_low) b_seen_low = 1'b1;
        end
        if (!b_seen_high || !b_seen_low) begin
            $display("FAIL: channel B did not continue independently");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        repeat (2) @(posedge clk);
        #1;
        if (pwm_a_high || pwm_a_low || pwm_b_high || pwm_b_low) begin
            $display("FAIL: PWM outputs did not turn off when disabled");
            errors = errors + 1;
        end

        write_port(8'h61, 8'h00);
        write_port(8'h63, 8'h01);
        write_port(8'h60, 8'h01);
        repeat (2) @(posedge clk);
        #1;
        if (pwm_a_high || pwm_a_low) begin
            $display("FAIL: zero period did not hold channel A low");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h61, 8'h01);
        write_port(8'h63, 8'h00);
        write_port(8'h65, 8'h00);
        write_port(8'h60, 8'h01);
        repeat (3) @(posedge clk);
        #1;
        if (pwm_a_high || pwm_a_low) begin
            $display("FAIL: zero duty did not hold both channel A outputs low");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h63, 8'h01);
        write_port(8'h60, 8'h01);
        repeat (3) @(posedge clk);
        #1;
        if (!pwm_a_high || pwm_a_low) begin
            $display("FAIL: duty equal to period was not continuously high-side");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        write_port(8'h63, 8'h02);
        write_port(8'h60, 8'h01);
        repeat (3) @(posedge clk);
        #1;
        if (!pwm_a_high || pwm_a_low) begin
            $display("FAIL: duty greater than period was not continuously high-side");
            errors = errors + 1;
        end

        @(negedge clk);
        rst_n = 1'b0;
        #1;
        if ({pwm_a_high,pwm_a_low} !== 2'b10)
            $fatal(1,"FAIL: active pair changed before synchronous reset edge");
        @(posedge clk);
        #1;
        if (pwm_a_high || pwm_a_low || pwm_b_high || pwm_b_low) begin
            $display("FAIL: reset did not stop active PWM outputs");
            errors = errors + 1;
        end
        @(negedge clk);
        rst_n = 1'b1;
        #1;
        check_port(8'h60, 8'h00, "reset clears PWM enables");
        check_port(8'h61, 8'h00, "reset clears PWM period");

        if (errors == 0)
            $display("PASS: tb_pwm_controller");
        else
            $fatal(1, "FAIL: tb_pwm_controller had %0d error(s)", errors);
        $finish;
    end

`include "tb/wave_dump.vh"

endmodule
