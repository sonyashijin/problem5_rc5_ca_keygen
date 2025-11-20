`timescale 1ns/1ps

module CA_8bit(
	input wire clock,		//Clock input
	input wire reset,		//Reset input
	input wire [7:0] CA_seed, 	//8-bit Cellular Automata (CA) seed
	output reg [7:0] CA_out); 	//8-bit CA output
	
	// TODO: Implement 8-bit Cellular Automata key generation
	// Rule combination: R90-R90-R150-R90-R150-R90-R150-R90
	// See docs/Specification.md for details
	
endmodule
