`timescale 1ns/1ps

module tb_pwm_duty_sweep;

    reg clk;
    reg rst_n;
    reg [7:0] io_port;
    reg [7:0] io_wdata;
    reg io_rd;
    reg io_wr;
    wire [7:0] io_rdata;
    wire io_ready;
    wire pwm_a_high;
    wire pwm_a_low;
    wire pwm_b_high;
    wire pwm_b_low;
    reg [1023:0] vcd_file;

    integer samples;
    integer high_samples;
    integer low_samples;
    integer blank_samples;
    integer expected_high;
    integer expected_low;
    integer start_ns;

    pwm_controller dut (
        .clk(clk),
        .rst_n(rst_n),
        .io_port(io_port),
        .io_wdata(io_wdata),
        .io_rdata(io_rdata),
        .io_rd(io_rd),
        .io_wr(io_wr),
        .io_ready(io_ready),
        .pwm_a_high(pwm_a_high),
        .pwm_a_low(pwm_a_low),
        .pwm_b_high(pwm_b_high),
        .pwm_b_low(pwm_b_low)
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

    task measure_duty;
        input [7:0] duty;
        integer sample;
        begin
            write_port(8'h60, 8'h00);
            @(posedge clk);
            #1;
            write_port(8'h61, 8'hFF);
            write_port(8'h62, 8'h00);
            write_port(8'h63, duty);
            write_port(8'h64, 8'h00);
            write_port(8'h65, 8'h00);
            write_port(8'h60, 8'h01);
            @(posedge clk);
            #1;

            samples = 0;
            high_samples = 0;
            low_samples = 0;
            blank_samples = 0;
            start_ns = $time;
            for (sample = 0; sample < 255; sample = sample + 1) begin
                if (sample != 0) begin
                    @(posedge clk);
                    #1;
                end
                samples = samples + 1;
                if (pwm_a_high === 1'b1)
                    high_samples = high_samples + 1;
                else if (pwm_a_low === 1'b1)
                    low_samples = low_samples + 1;
                else if (pwm_a_high === 1'b0 && pwm_a_low === 1'b0)
                    blank_samples = blank_samples + 1;
                else
                    $fatal(1, "FAIL: unknown output during duty sweep");

                if (pwm_a_high && pwm_a_low)
                    $fatal(1, "FAIL: complementary outputs overlapped");
            end

            expected_high = duty;
            expected_low = (duty == 0) ? 0 : 255 - duty;
            if (samples != 255 || high_samples != expected_high ||
                low_samples != expected_low ||
                dut.u_pwm_a.phase_count !== 16'h0000) begin
                $display("FAIL: duty=%0d period=255 high=%0d low=%0d blank=%0d",
                         duty, high_samples, low_samples, blank_samples);
                $fatal(1, "FAIL: PWM duty sweep count mismatch");
            end

            $display("PASS: duty=%0d period=255 high=%0d low=%0d blank=%0d start=%0d end=%0d",
                     duty, high_samples, low_samples, blank_samples,
                     start_ns, $time);
        end
    endtask

    initial begin
        clk = 1'b0;
        rst_n = 1'b0;
        io_port = 8'h00;
        io_wdata = 8'h00;
        io_rd = 1'b0;
        io_wr = 1'b0;

        if ($value$plusargs("VCD=%s", vcd_file))
            $dumpfile(vcd_file);
        else
            $dumpfile("sim/waves/tb_pwm_duty_sweep.vcd");
        $dumpvars(0, tb_pwm_duty_sweep);

        repeat (2) @(posedge clk);
        @(negedge clk);
        rst_n = 1'b1;

        measure_duty(8'd0);
        measure_duty(8'd64);
        measure_duty(8'd128);
        measure_duty(8'd191);
        measure_duty(8'd255);

        write_port(8'h60, 8'h00);
        $display("PASS: tb_pwm_duty_sweep");
        $finish;
    end

endmodule
