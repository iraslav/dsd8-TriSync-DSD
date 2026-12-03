// =============================================================================
// Module: pwm_controller
// Description: Two complementary PWM channels with programmable dead-time.
//              Register interface occupies ports 0x60-0x6A.
// =============================================================================

module pwm_controller (
    input  wire       clk,
    input  wire       rst_n,
    input  wire [7:0] io_port,
    input  wire [7:0] io_wdata,
    output reg  [7:0] io_rdata,
    input  wire       io_rd,
    input  wire       io_wr,
    output wire       io_ready,
    output wire       pwm_a_high,
    output wire       pwm_a_low,
    output wire       pwm_b_high,
    output wire       pwm_b_low
);

    reg        enable_a;
    reg        enable_b;
    reg [15:0] period_a;
    reg [15:0] duty_a;
    reg [7:0]  deadtime_a;
    reg [15:0] period_b;
    reg [15:0] duty_b;
    reg [7:0]  deadtime_b;

    assign io_ready = 1'b1;

    always @(*) begin
        case (io_port)
            8'h60: io_rdata = {6'b000000, enable_b, enable_a};
            8'h61: io_rdata = period_a[7:0];
            8'h62: io_rdata = period_a[15:8];
            8'h63: io_rdata = duty_a[7:0];
            8'h64: io_rdata = duty_a[15:8];
            8'h65: io_rdata = deadtime_a;
            8'h66: io_rdata = period_b[7:0];
            8'h67: io_rdata = period_b[15:8];
            8'h68: io_rdata = duty_b[7:0];
            8'h69: io_rdata = duty_b[15:8];
            8'h6A: io_rdata = deadtime_b;
            default: io_rdata = 8'h00;
        endcase
    end

    always @(posedge clk) begin
        if (!rst_n) begin
            enable_a   <= 1'b0;
            enable_b   <= 1'b0;
            period_a   <= 16'h0000;
            duty_a     <= 16'h0000;
            deadtime_a <= 8'h00;
            period_b   <= 16'h0000;
            duty_b     <= 16'h0000;
            deadtime_b <= 8'h00;
        end else if (io_wr) begin
            case (io_port)
                8'h60: begin
                    enable_a <= io_wdata[0];
                    enable_b <= io_wdata[1];
                end
                8'h61: period_a[7:0]  <= io_wdata;
                8'h62: period_a[15:8] <= io_wdata;
                8'h63: duty_a[7:0]    <= io_wdata;
                8'h64: duty_a[15:8]   <= io_wdata;
                8'h65: deadtime_a     <= io_wdata;
                8'h66: period_b[7:0]  <= io_wdata;
                8'h67: period_b[15:8] <= io_wdata;
                8'h68: duty_b[7:0]    <= io_wdata;
                8'h69: duty_b[15:8]   <= io_wdata;
                8'h6A: deadtime_b     <= io_wdata;
                default: begin
                end
            endcase
        end
    end

    pwm_channel u_pwm_a (
        .clk           (clk),
        .rst_n         (rst_n),
        .enable        (enable_a),
        .period        (period_a),
        .duty          (duty_a),
        .deadtime      (deadtime_a),
        .pwm_high      (pwm_a_high),
        .pwm_low       (pwm_a_low)
    );

    pwm_channel u_pwm_b (
        .clk           (clk),
        .rst_n         (rst_n),
        .enable        (enable_b),
        .period        (period_b),
        .duty          (duty_b),
        .deadtime      (deadtime_b),
        .pwm_high      (pwm_b_high),
        .pwm_low       (pwm_b_low)
    );

endmodule

module pwm_channel (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        enable,
    input  wire [15:0] period,
    input  wire [15:0] duty,
    input  wire [7:0]  deadtime,
    output reg         pwm_high,
    output reg         pwm_low
);

    reg [15:0] phase_count;
    reg [7:0]  deadtime_count;
    reg        pending_high;
    reg        output_active;
    reg        active_high;

    wire desired_high = (duty != 16'h0000) &&
                        ((duty >= period) || (phase_count < duty));

    always @(posedge clk) begin
        if (!rst_n) begin
            phase_count    <= 16'h0000;
            deadtime_count <= 8'h00;
            pending_high   <= 1'b0;
            output_active  <= 1'b0;
            active_high    <= 1'b0;
            pwm_high       <= 1'b0;
            pwm_low        <= 1'b0;
        end else if (!enable || period == 16'h0000 || duty == 16'h0000) begin
            phase_count    <= 16'h0000;
            deadtime_count <= 8'h00;
            output_active  <= 1'b0;
            pwm_high       <= 1'b0;
            pwm_low        <= 1'b0;
        end else begin
            if (phase_count >= (period - 16'h0001))
                phase_count <= 16'h0000;
            else
                phase_count <= phase_count + 16'h0001;

            if (deadtime_count != 8'h00) begin
                if (desired_high != pending_high) begin
                    pending_high   <= desired_high;
                    deadtime_count <= deadtime;
                end else begin
                    deadtime_count <= deadtime_count - 8'h01;
                    if (deadtime_count == 8'h01) begin
                        output_active <= 1'b1;
                        active_high   <= pending_high;
                        pwm_high      <= pending_high;
                        pwm_low       <= !pending_high;
                    end
                end
            end else if (!output_active || desired_high != active_high) begin
                pending_high  <= desired_high;
                active_high   <= desired_high;
                pwm_high      <= 1'b0;
                pwm_low       <= 1'b0;
                if (deadtime == 8'h00) begin
                    output_active <= 1'b1;
                    pwm_high      <= desired_high;
                    pwm_low       <= !desired_high;
                end else begin
                    output_active  <= 1'b0;
                    deadtime_count <= deadtime;
                end
            end
        end
    end

endmodule
