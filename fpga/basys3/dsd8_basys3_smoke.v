// Basys 3 LED-only smoke top. The course core and system are unmodified.
module dsd8_basys3_smoke (
    input  wire       clk,
    input  wire       btnC,
    output wire [8:0] led
);
    // Vivado implements the initial ones as flop INIT values. Hold reset
    // over the first clock edges and synchronize the active-high button.
    (* ASYNC_REG = "TRUE" *) reg [1:0] reset_sync = 2'b11;
    always @(posedge clk)
        reset_sync <= {reset_sync[0], btnC};

    dsd8_interrupt_top #(.IMAGE("sim/interrupt_smoke.hex")) u_system (
        .clk(clk), .rst_n(~reset_sync[1]),
        .switches(8'h00), .buttons(5'h00),
        .leds(led[7:0]), .halted(led[8]), .seg(), .an(),
        .pwm_a_high(), .pwm_a_low(), .pwm_b_high(), .pwm_b_low()
    );
endmodule
