// Synthesizable 8N1 UART. CLKS_PER_BIT >= 4; no board/baud is assumed.
// One-byte RX mailbox: unread data is retained on overrun. A new byte wins
// over a simultaneous read-to-clear. Busy TX writes are deliberately ignored.
module uart #(parameter CLKS_PER_BIT = 16) (
    input wire clk, input wire rst_n,
    input wire rx, output wire tx,
    input wire tx_write, input wire [7:0] tx_data,
    output wire tx_busy,
    input wire rx_read, output reg [7:0] rx_data,
    output reg rx_valid
);
    localparam CW = (CLKS_PER_BIT < 2) ? 1 : $clog2(CLKS_PER_BIT);
    reg [CW-1:0] tx_count, rx_count;
    reg [9:0] tx_shift;
    reg [3:0] tx_bits;
    assign tx_busy = (tx_bits != 0);
    assign tx = tx_busy ? tx_shift[0] : 1'b1;
    reg rx_meta, rx_sync;
    reg [1:0] rx_state;
    reg [2:0] rx_bit;
    reg [7:0] rx_shift;
    always @(posedge clk) begin
        if (!rst_n) begin
            tx_count <= 0; tx_shift <= 10'h3FF; tx_bits <= 0;
            rx_meta <= 1; rx_sync <= 1; rx_count <= 0;
            rx_state <= 0; rx_bit <= 0; rx_shift <= 0;
            rx_data <= 0; rx_valid <= 0;
        end else begin
            rx_meta <= rx; rx_sync <= rx_meta;
            if (tx_busy) begin
                if (tx_count == 0) begin
                    tx_shift <= {1'b1, tx_shift[9:1]};
                    tx_bits <= tx_bits - 1'b1;
                    tx_count <= CLKS_PER_BIT-1;
                end else tx_count <= tx_count - 1'b1;
            end else if (tx_write) begin
                tx_shift <= {1'b1, tx_data, 1'b0};
                tx_bits <= 10; tx_count <= CLKS_PER_BIT-1;
            end
            if (rx_read) rx_valid <= 0;
            case (rx_state)
                0: if (!rx_sync) begin
                    rx_state <= 1; rx_count <= CLKS_PER_BIT/2-1;
                end
                1: if (rx_count != 0) rx_count <= rx_count-1'b1;
                   else if (rx_sync) rx_state <= 0; // reject a false start
                   else begin rx_state <= 2; rx_bit <= 0; rx_count <= CLKS_PER_BIT-1; end
                2: if (rx_count != 0) rx_count <= rx_count-1'b1;
                   else begin
                       rx_shift[rx_bit] <= rx_sync;
                       rx_count <= CLKS_PER_BIT-1;
                       if (rx_bit == 7) rx_state <= 3;
                       else rx_bit <= rx_bit+1'b1;
                   end
                3: if (rx_count != 0) rx_count <= rx_count-1'b1;
                   else begin
                       rx_state <= 0;
                       if (rx_sync && (!rx_valid || rx_read)) begin
                           rx_data <= rx_shift; rx_valid <= 1;
                       end
                   end
            endcase
        end
    end
endmodule
