// Section 7.2 standard I/O. CPU-facing ports and original board outputs retained.
// The frozen dsd8_top has no serial pins: UART_PINS=0 holds RX idle there.
// dsd8_uart_top enables the synthesizable line-level RX/TX connection.
module io_bus #(
    parameter UART_PINS = 0,
    parameter UART_CLKS_PER_BIT = 16,
    parameter DISPLAY_DIV_BITS = 16
) (
    input wire clk, input wire rst_n,
    input wire [7:0] io_port, input wire [7:0] io_wdata,
    output reg [7:0] io_rdata,
    input wire io_rd, input wire io_wr, output wire io_ready,
    input wire [7:0] switches, input wire [4:0] buttons,
    output reg [7:0] leds, output reg [6:0] seg, output reg [3:0] an,
    input wire uart_rx, output wire uart_tx
);
    reg [7:0] seg_value;
    reg [3:0] seg_enable;
    reg [DISPLAY_DIV_BITS-1:0] display_div;
    wire [1:0] digit = display_div[DISPLAY_DIV_BITS-1 -: 2];
    reg [3:0] nibble;
    // Active-low abcdefg and digit selects. Byte is shown as 00HH on four
    // multiplexed digits; bit n of SEG_ENABLE permits physical digit n.
    always @(*) begin
        case (digit)
            0: nibble = seg_value[3:0];
            1: nibble = seg_value[7:4];
            default: nibble = 0;
        endcase
        an = 4'b1111;
        seg = 7'b1111111;
        if (seg_enable[digit]) begin
            an[digit] = 0;
            case (nibble)
                0: seg=7'b0000001; 1: seg=7'b1001111;
                2: seg=7'b0010010; 3: seg=7'b0000110;
                4: seg=7'b1001100; 5: seg=7'b0100100;
                6: seg=7'b0100000; 7: seg=7'b0001111;
                8: seg=7'b0000000; 9: seg=7'b0000100;
                10: seg=7'b0001000; 11: seg=7'b1100000;
                12: seg=7'b0110001; 13: seg=7'b1000010;
                14: seg=7'b0110000; 15: seg=7'b0111000;
            endcase
        end
    end

    wire request = io_rd || io_wr;
    reg [7:0] slow_echo_data;
    reg [7:0] echo_prng;
    reg [2:0] slow_delay_counter;
    reg slow_busy;
    wire slow_selected = (io_port == 8'h40);
    // Delay is selected before acknowledgment, isolated to port 40. Zero
    // accepts immediately; each other transfer has exactly 1..7 wait edges.
    assign io_ready = request && (!slow_selected ||
        (slow_busy ? slow_delay_counter == 0 : echo_prng[2:0] == 0));

    reg [7:0] timer_count;
    reg timer_enable;
    wire tx_busy, rx_valid;
    wire [7:0] rx_data;
    uart #(.CLKS_PER_BIT(UART_CLKS_PER_BIT)) u_uart (
        .clk(clk), .rst_n(rst_n), .rx(UART_PINS ? uart_rx : 1'b1), .tx(uart_tx),
        .tx_write(io_wr && io_ready && io_port == 8'h20), .tx_data(io_wdata),
        .tx_busy(tx_busy), .rx_read(io_rd && io_ready && io_port == 8'h21),
        .rx_data(rx_data), .rx_valid(rx_valid)
    );
    always @(*) begin
        io_rdata = 0;
        if (io_rd) begin
            case (io_port)
                8'h00: io_rdata = switches;
                8'h01: io_rdata = {3'b0,buttons};
                8'h21: io_rdata = rx_valid ? rx_data : 8'h00;
                8'h22: io_rdata = {6'b0,rx_valid,tx_busy};
                8'h30: io_rdata = timer_count;
                8'h40: io_rdata = slow_echo_data;
                default: io_rdata = 0;
            endcase
        end
    end
    always @(posedge clk) begin
        if (!rst_n) begin
            leds <= 0; seg_value <= 0; seg_enable <= 0; display_div <= 0;
            slow_echo_data <= 0; echo_prng <= 1;
            slow_delay_counter <= 0; slow_busy <= 0;
            timer_count <= 0; timer_enable <= 0;
        end else begin
            display_div <= display_div + 1'b1;
            if (timer_enable) timer_count <= timer_count + 1'b1;
            if (request && slow_selected) begin
                if (io_ready) begin
                    slow_busy <= 0;
                    echo_prng <= {echo_prng[6:0],echo_prng[7]^echo_prng[5]^echo_prng[4]^echo_prng[3]};
                    if (io_wr) slow_echo_data <= io_wdata;
                end else if (!slow_busy) begin
                    slow_busy <= 1; slow_delay_counter <= echo_prng[2:0]-1'b1;
                end else if (slow_delay_counter != 0)
                    slow_delay_counter <= slow_delay_counter-1'b1;
            end else begin
                slow_busy <= 0; slow_delay_counter <= 0;
            end
            if (io_wr && io_ready) begin
                case (io_port)
                    8'h02: leds <= io_wdata;
                    8'h10: seg_value <= io_wdata;
                    8'h11: seg_enable <= io_wdata[3:0];
                    8'h31: begin
                        timer_enable <= io_wdata[0];
                        if (io_wdata[1]) timer_count <= 0;
                    end
                    default: ;
                endcase
            end
        end
    end
endmodule
