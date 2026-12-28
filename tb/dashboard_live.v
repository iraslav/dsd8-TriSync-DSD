`timescale 1ns/1ps

module tb_dashboard_live #(
    parameter EXTENDED = 0
);
    reg clk = 0;
    reg rst_n = 0;
    reg [1023:0] image_path;
    reg [1023:0] vcd_path;
    reg image_ready;
    wire [7:0] leds;
    wire halted;
    wire [8:0] cpu_pc;
    wire [8:0] cpu_next_pc;
    wire [15:0] cpu_ir;
    wire [2:0] cpu_state;
    wire cpu_retire;
    wire cpu_rf_we;
    wire [2:0] cpu_rf_addr;
    wire [7:0] cpu_rf_data;
    wire [3:0] cpu_flags;
    wire [63:0] cpu_registers;
    wire [7:0] cpu_a;
    wire [7:0] cpu_b;
    wire [7:0] cpu_alu;
    wire [1:0] cpu_wb_sel;
    wire cpu_mem_we;
    wire [7:0] cpu_mem_addr;
    wire [7:0] cpu_mem_data;
    wire cpu_io_rd;
    wire cpu_io_wr;
    wire cpu_io_ready;
    wire [7:0] cpu_io_port;
    wire [7:0] cpu_io_wdata;
    wire [7:0] cpu_io_rdata;
    wire [3:0] pwm_outputs;

    always #5 clk = ~clk;

    generate
        if (EXTENDED) begin : extended
            dsd8_interrupt_top dut (
                .clk(clk), .rst_n(rst_n), .switches(8'h00), .buttons(5'b0),
                .leds(leds), .seg(), .an(), .halted(halted),
                .pwm_a_high(pwm_outputs[3]), .pwm_a_low(pwm_outputs[2]),
                .pwm_b_high(pwm_outputs[1]), .pwm_b_low(pwm_outputs[0])
            );
            assign cpu_pc = dut.u_cpu.pc_reg;
            assign cpu_next_pc = dut.imem_addr;
            assign cpu_ir = dut.u_cpu.instr_reg;
            assign cpu_state = dut.u_cpu.u_ctrl.state;
            assign cpu_retire = dut.u_cpu.retire;
            assign cpu_rf_we = dut.u_cpu.rf_we_w;
            assign cpu_rf_addr = dut.u_cpu.dec_rd;
            assign cpu_rf_data = dut.u_cpu.rf_wd_w;
            assign cpu_flags = dut.u_cpu.flags_out;
            assign cpu_registers = {
                dut.u_cpu.u_regfile.regs[0], dut.u_cpu.u_regfile.regs[1],
                dut.u_cpu.u_regfile.regs[2], dut.u_cpu.u_regfile.regs[3],
                dut.u_cpu.u_regfile.regs[4], dut.u_cpu.u_regfile.regs[5],
                dut.u_cpu.u_regfile.regs[6], dut.u_cpu.u_regfile.regs[7]
            };
            assign cpu_a = dut.u_cpu.rf_rd1;
            assign cpu_b = dut.u_cpu.rf_rd2;
            assign cpu_alu = dut.u_cpu.alu_result;
            assign cpu_wb_sel = dut.u_cpu.wb_sel;
            assign cpu_mem_we = dut.u_cpu.dmem_we_w;
            assign cpu_mem_addr = dut.u_cpu.rf_rd1;
            assign cpu_mem_data = dut.u_cpu.rf_rd2;
            assign cpu_io_rd = dut.io_rd;
            assign cpu_io_wr = dut.io_wr;
            assign cpu_io_ready = dut.io_ready;
            assign cpu_io_port = dut.io_port;
            assign cpu_io_wdata = dut.io_wdata;
            assign cpu_io_rdata = dut.io_rdata;

            initial begin
                wait (image_ready);
                #1;
                $readmemh(image_path, dut.u_imem.mem);
            end
        end else begin : baseline
            dsd8_top dut (
                .clk(clk), .rst_n(rst_n), .switches(8'h00), .buttons(5'b0),
                .leds(leds), .seg(), .an(), .halted(halted)
            );
            assign pwm_outputs = 4'b0;
            assign cpu_pc = dut.u_cpu.pc_reg;
            assign cpu_next_pc = dut.imem_addr;
            assign cpu_ir = dut.u_cpu.instr_reg;
            assign cpu_state = dut.u_cpu.u_ctrl.state;
            assign cpu_retire = dut.cpu_retire;
            assign cpu_rf_we = dut.u_cpu.rf_we_w;
            assign cpu_rf_addr = dut.u_cpu.dec_rd;
            assign cpu_rf_data = dut.u_cpu.rf_wd_w;
            assign cpu_flags = dut.u_cpu.flags_out;
            assign cpu_registers = {
                dut.u_cpu.u_regfile.regs[0], dut.u_cpu.u_regfile.regs[1],
                dut.u_cpu.u_regfile.regs[2], dut.u_cpu.u_regfile.regs[3],
                dut.u_cpu.u_regfile.regs[4], dut.u_cpu.u_regfile.regs[5],
                dut.u_cpu.u_regfile.regs[6], dut.u_cpu.u_regfile.regs[7]
            };
            assign cpu_a = dut.u_cpu.rf_rd1;
            assign cpu_b = dut.u_cpu.rf_rd2;
            assign cpu_alu = dut.u_cpu.alu_result;
            assign cpu_wb_sel = dut.u_cpu.wb_sel;
            assign cpu_mem_we = dut.u_cpu.dmem_we_w;
            assign cpu_mem_addr = dut.u_cpu.rf_rd1;
            assign cpu_mem_data = dut.u_cpu.rf_rd2;
            assign cpu_io_rd = dut.io_rd;
            assign cpu_io_wr = dut.io_wr;
            assign cpu_io_ready = dut.io_ready;
            assign cpu_io_port = dut.io_port;
            assign cpu_io_wdata = dut.io_wdata;
            assign cpu_io_rdata = dut.io_rdata;

            initial begin
                wait (image_ready);
                #1;
                $readmemh(image_path, dut.u_imem.mem);
            end
        end
    endgenerate

    integer cycle_no = 0;
    integer state_before;
    reg retire_before;
    reg rf_we_before;
    reg [2:0] rf_addr_before;
    reg [7:0] rf_data_before;
    reg mem_we_before;
    reg [7:0] mem_addr_before;
    reg [7:0] mem_data_before;
    reg io_rd_before;
    reg io_wr_before;
    reg io_ready_before;
    reg [7:0] io_port_before;
    reg [7:0] io_wdata_before;
    reg [7:0] io_rdata_before;
    reg [1:0] wb_sel_before;
    reg [7:0] a_before;
    reg [7:0] b_before;
    reg [7:0] alu_before;

    initial begin
        image_ready = $value$plusargs("IMAGE=%s", image_path);
        if (!image_ready)
            $fatal(1, "LIVE_ERROR|Missing IMAGE plusarg");
        if ($value$plusargs("VCD=%s", vcd_path)) begin
            $dumpfile(vcd_path);
            $dumpvars(0, tb_dashboard_live);
        end
        repeat (3) @(negedge clk);
        rst_n = 1;
    end

    always @(posedge clk) begin
        if (!rst_n) begin
            cycle_no = 0;
        end else if (!halted) begin
            cycle_no = cycle_no + 1;
            state_before = cpu_state;
            retire_before = cpu_retire;
            rf_we_before = cpu_rf_we;
            rf_addr_before = cpu_rf_addr;
            rf_data_before = cpu_rf_data;
            mem_we_before = cpu_mem_we;
            mem_addr_before = cpu_mem_addr;
            mem_data_before = cpu_mem_data;
            io_rd_before = cpu_io_rd;
            io_wr_before = cpu_io_wr;
            io_ready_before = cpu_io_ready;
            io_port_before = cpu_io_port;
            io_wdata_before = cpu_io_wdata;
            io_rdata_before = cpu_io_rdata;
            wb_sel_before = cpu_wb_sel;
            a_before = cpu_a;
            b_before = cpu_b;
            alu_before = cpu_alu;
            #1;
            $display(
                "LIVE|%0d|%0.0f|%03h|%03h|%04h|%0d|%0d|%0d|%0d|%0h|%02h|%01h|%016h|%02h|%02h|%02h|%0h|%02h|%0d|%02h|%02h|%0d|%0d|%0d|%02h|%02h|%02h|%01h",
                cycle_no, $realtime - 1, cpu_pc, cpu_next_pc, cpu_ir,
                state_before, cpu_state, retire_before, rf_we_before,
                rf_addr_before, rf_data_before, cpu_flags, cpu_registers,
                a_before, b_before, alu_before, wb_sel_before, leds, mem_we_before,
                mem_addr_before, mem_data_before, io_rd_before, io_wr_before,
                io_ready_before, io_port_before, io_wdata_before, io_rdata_before,
                pwm_outputs
            );
            $fflush;
            if (halted) begin
                $display("DONE|%0d", cycle_no);
                $finish;
            end
        end
    end

    initial #100000 $fatal(1, "LIVE_ERROR|Program did not halt");
endmodule
