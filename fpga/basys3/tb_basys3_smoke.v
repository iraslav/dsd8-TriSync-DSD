`timescale 1ns/1ps

module tb_basys3_smoke;
    reg clk = 0, btnC = 0;
    wire [8:0] led;
    dsd8_basys3_smoke dut (.clk(clk), .btnC(btnC), .led(led));
    always #5 clk = ~clk;

    task expect_halt;
        integer cycles;
        begin
            cycles = 0;
            while (led[8] === 1'b0 && cycles < 300) begin
                @(negedge clk);
                cycles = cycles + 1;
            end
            repeat (4) begin
                if (led !== {1'b1, 8'hA5})
                    $fatal(1, "Expected HALT and A5, got %h at %0t", led, $time);
                @(negedge clk);
            end
        end
    endtask

    initial begin
        @(negedge clk);
        if (led !== 9'h000) $fatal(1, "Power-on reset did not clear the outputs");
        expect_halt;
        btnC = 1;
        repeat (4) @(negedge clk);
        if (led !== 9'h000) $fatal(1, "Button reset did not clear the outputs");
        btnC = 0;
        expect_halt;
        $display("PASS: Basys 3 RTL wrapper power-on and button restart, HALT=1 and LED=A5");
        $finish;
    end

    initial #8000 $fatal(1, "Basys 3 wrapper simulation timeout");
endmodule
