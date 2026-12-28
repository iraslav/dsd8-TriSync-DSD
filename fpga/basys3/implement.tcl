# Invoke with Vivado in batch mode. Produces a routed checkpoint and reports;
# inspect them before writing a bitstream (see docs/ARTIX7_FPGA.md).
set root [file normalize [file join [file dirname [info script]] ../..]]
cd $root
set out [file join $root build basys3]
file mkdir $out
set image_path [file join $root sim interrupt_smoke.hex]
set fd [open $image_path r]
set words [regexp -all -inline {\S+} [read $fd]]
close $fd
if {[llength $words] != 512} { error "Expected a padded 512-word ROM at $image_path" }
foreach word $words {
    if {![regexp {^[0-9A-Fa-f]{4}$} $word]} { error "Invalid 16-bit HEX ROM word: $word" }
}

read_verilog [lsort [glob rtl/*.v]]
read_verilog fpga/basys3/dsd8_basys3_smoke.v
read_xdc fpga/basys3/basys3_smoke.xdc
synth_design -top dsd8_basys3_smoke -part xc7a35tcpg236-1 -verilog_define SYNTHESIS=1
opt_design
place_design
route_design

report_route_status -file [file join $out route-status.rpt]
report_timing_summary -delay_type min_max -report_unconstrained -file [file join $out timing.rpt]
report_utilization -file [file join $out utilization.rpt]
report_drc -file [file join $out drc.rpt]
write_checkpoint -force [file join $out routed.dcp]
