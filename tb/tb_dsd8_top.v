`timescale 1ns/1ps
// Use the real ROM and top-level wiring, unlike the frozen trace harness.
module tb_dsd8_top;
    reg clk = 0, rst_n = 0;
    wire [7:0] leds;
    wire [6:0] seg;
    wire [3:0] an;
    wire halted;
    dsd8_top #(.IMAGE("sim/walkthrough.hex")) dut (.clk(clk), .rst_n(rst_n),
        .switches(8'h00), .buttons(5'b0), .leds(leds), .seg(seg), .an(an), .halted(halted));
    always #5 clk = ~clk;
    integer cycles = 0, retired = 0, stalls = 0, reset_edges = 0;
    reg [255:0] touched = 0;
    reg [1023:0] image;
    reg profile;
    reg [8:0] halt_pc;
    // Sample controls BEFORE nonblocking assignments; HLT's WB counts.
    always @(posedge clk) begin
        if (!rst_n) reset_edges = reset_edges + 1;
        else if (!halted) begin
            cycles = cycles + 1;
            if ((dut.io_rd || dut.io_wr) && !dut.io_ready) stalls = stalls + 1;
            if (dut.cpu_retire) begin
                retired = retired + 1;
                if (dut.cpu_retire_ir[15:12] == 4'h2 || dut.cpu_retire_mem_we)
                    touched[dut.u_cpu.rf_rd1] = 1;
            end
        end
    end
    initial begin
        #1; // ROM initialization has completed. Alternate images must be padded to 512 words.
        profile = $value$plusargs("IMAGE=%s", image);
        if (profile) $readmemh(image, dut.u_imem.mem);
        repeat (3) @(negedge clk); rst_n = 1;
        wait(halted); @(negedge clk); halt_pc = dut.imem_addr;
        if (!profile && (leds !== 5 || dut.u_cpu.u_dmem.mem[8'h2A] !== 5 ||
            retired != 14 || halt_pc !== 15 || dut.u_cpu.flags_out !== 4'b1010 || stalls == 0))
            $fatal(1,"FAIL: walkthrough postcondition");
        repeat (4) begin
            @(negedge clk);
            if ({halted,dut.cpu_retire,dut.io_rd,dut.io_wr,dut.u_cpu.rf_we_w,
                 dut.u_cpu.dmem_we_w,dut.u_cpu.flags_we_w} !== 7'b1000000 || dut.imem_addr !== halt_pc)
                $fatal(1,"FAIL: architectural state not quiescent after HLT");
        end
        $display("PROFILE reset=%0d execution=%0d retired=%0d stalls=%0d dmem=%0d leds=%02h",
                 reset_edges,cycles,retired,stalls,$countones(touched),leds);
        $display("PASS: tb_dsd8_top"); $finish;
    end
    initial #1000000 $fatal(1,"FAIL: program did not halt");
    `include "tb/wave_dump.vh"
endmodule
