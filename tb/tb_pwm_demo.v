`timescale 1ns/1ps

module tb_pwm_demo;

    reg        clk;
    reg        rst_n;
    reg  [7:0] io_port;
    reg  [7:0] io_wdata;
    reg        io_rd;
    reg        io_wr;
    wire [7:0] io_rdata;
    wire       io_ready;
    wire       pwm_a_high;
    wire       pwm_a_low;
    wire       pwm_b_high;
    wire       pwm_b_low;
    integer    cycle;
    integer    errors;
    integer    b_blank_run;
    integer    b_previous_side;
    integer    b_transitions;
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

    initial begin
        clk = 1'b0;
        rst_n = 1'b0;
        io_port = 8'h00;
        io_wdata = 8'h00;
        io_rd = 1'b0;
        io_wr = 1'b0;
        errors = 0;
        b_blank_run = 0;
        b_previous_side = 0;
        b_transitions = 0;
        b_seen_high = 1'b0;
        b_seen_low = 1'b0;

        repeat (2) @(posedge clk);
        @(negedge clk);
        rst_n = 1'b1;

        write_port(8'h61, 8'h08);
        write_port(8'h62, 8'h00);
        write_port(8'h63, 8'h03);
        write_port(8'h64, 8'h00);
        write_port(8'h65, 8'h00);
        write_port(8'h66, 8'h0C);
        write_port(8'h67, 8'h00);
        write_port(8'h68, 8'h05);
        write_port(8'h69, 8'h00);
        write_port(8'h6A, 8'h02);
        write_port(8'h60, 8'h03);

        for (cycle = 0; cycle < 48; cycle = cycle + 1) begin
            @(posedge clk);
            #1;
            if (pwm_a_high !== ((cycle % 8) < 3) ||
                pwm_a_low !== ((cycle % 8) >= 3)) begin
                $display("FAIL: basic PWM timing at cycle %0d", cycle);
                errors = errors + 1;
            end
            if (pwm_b_high !==
                    ((dut.u_pwm_b.phase_count >= 16'd3) &&
                     (dut.u_pwm_b.phase_count <= 16'd5)) ||
                pwm_b_low !==
                    ((dut.u_pwm_b.phase_count == 16'd0) ||
                     ((dut.u_pwm_b.phase_count >= 16'd8) &&
                      (dut.u_pwm_b.phase_count <= 16'd11)))) begin
                $display("FAIL: channel B exact high/low/blank phase at cycle %0d",
                         cycle);
                errors = errors + 1;
            end
            if ((pwm_a_high && pwm_a_low) || (pwm_b_high && pwm_b_low)) begin
                $display("FAIL: complementary outputs overlapped at cycle %0d",
                         cycle);
                errors = errors + 1;
            end
            if (pwm_b_high)
                b_seen_high = 1'b1;
            if (pwm_b_low)
                b_seen_low = 1'b1;

            if (pwm_b_high || pwm_b_low) begin
                if (b_previous_side != 0 &&
                    ((pwm_b_high && b_previous_side == 2) ||
                     (pwm_b_low && b_previous_side == 1))) begin
                    if (b_blank_run != 2) begin
                        $display("FAIL: channel B dead-time was %0d, expected 2",
                                 b_blank_run);
                        errors = errors + 1;
                    end
                    b_transitions = b_transitions + 1;
                end
                b_previous_side = pwm_b_high ? 1 : 2;
                b_blank_run = 0;
            end else begin
                b_blank_run = b_blank_run + 1;
            end
        end

        if (!b_seen_high || !b_seen_low || b_transitions < 4) begin
            $display("FAIL: channel B did not demonstrate both sides and repeated transitions");
            errors = errors + 1;
        end

        write_port(8'h60, 8'h00);
        @(posedge clk);
        #1;
        if (pwm_a_high || pwm_a_low || pwm_b_high || pwm_b_low) begin
            $display("FAIL: disable did not hold all demonstration outputs low");
            errors = errors + 1;
        end

        if (errors == 0)
            $display("PASS: tb_pwm_demo");
        else
            $fatal(1, "FAIL: tb_pwm_demo had %0d error(s)", errors);
        $finish;
    end

`include "tb/wave_dump.vh"

endmodule
