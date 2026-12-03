`timescale 1ns/1ps
module tb_instr_memory;
    reg clk = 0; // Deliberately never toggled: reads are asynchronous.
    reg [8:0] addr;
    wire [15:0] data;
    instr_memory #(.IMAGE("tb/rom_edges.hex")) dut(.clk(clk),.addr(addr),.data(data));
    task probe(input [8:0] a, input [15:0] expected);
        begin addr = a; #5;
            if (data !== expected) $fatal(1,"FAIL: ROM[%03h] expected %04h, got %04h",a,expected,data);
        end
    endtask
    initial begin
        probe(0,16'h120D); probe(1,0); probe(9'h1FF,16'hF000); probe(0,16'h120D);
        $display("PASS: tb_instr_memory"); $finish;
    end
    `include "tb/wave_dump.vh"
endmodule
