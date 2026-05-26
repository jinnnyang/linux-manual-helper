---
title: genlib_macro(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_macro"
---

# genlib_macro(3) - Linux man page

## Name

GENLIB_MACRO - Interface with all MACRO generators.

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (long *function **, char * *modelname **, long *flags **, long *N **, long *drive **, long *regNumber **, char * *constVal **);*********************

## Description

The **GENLIB_MACRO()** fonction call is the generic interface to all **genlib** macro generators. As all generators do not have the sames arguments it takes a variable number of arguments.

Arguments are of two kinds :

- Mandatory arguments : those arguments must always be supplied. They represents the minimal set of common arguments for all macro-generators. Mandatory arguments comme firts in the arguments list.
- Optional arguments : arguments specifics to a macro-generator or a class of macro-generators.

### Arguments

1. ..
2. long *function* : (mandatory) specify which macro-generator is to be invoked. For example, to create a two entry multiplexer gives GENLIB_MUX2..
3. char* *modelname* : (mandatory) specify the name of the model to be generated. For example : "model_mux2_32bits"..
4. long *flags* : (mandatory) tells which views are to be generated. It is a logical combination of the following values : ( **ORed** ) .
5. F_PLACE : generate physical view (placement only)..
6. F_BEHAV : generate behavioral view ( **VHDL** view)..
7. F_LSB_FIRST : the terminal of index zero is matched to the LSB, thus a 32 bits vector will be written : "signal[31:0]".
8. F_MSB_FIRST : the terminal of index zero is matched to the MSB, thus a 32 bits vector will be written : "signal[0:31]" (aka. IBM notation).

1. ..
2. long *N* : (mandatory) width of the model's bus to be generated..
3. long *drive* : (optional) output power drive..
4. long *regNumber* : (optional) number of registers or depth of for a FIFO macro-generator.
5. char* *constval* : (optional) a character string holding a constant. For example : "0xFFFF0000".

### Available Macro-generators

- Inverters and Buffers :
- ***[dpgen_inv](https://linux.die.net/man/3/dpgen_inv)** (3)*
- ***[dpgen_buff](https://linux.die.net/man/3/dpgen_buff)** (3)*

- Boolean Operators :
- ***[dpgen_nand2](https://linux.die.net/man/3/dpgen_nand2)** (3)*
- ***[dpgen_nand3](https://linux.die.net/man/3/dpgen_nand3)** (3)*
- ***[dpgen_nand4](https://linux.die.net/man/3/dpgen_nand4)** (3)*
- ***[dpgen_and2](https://linux.die.net/man/3/dpgen_and2)** (3)*
- ***[dpgen_and3](https://linux.die.net/man/3/dpgen_and3)** (3)*
- ***[dpgen_and4](https://linux.die.net/man/3/dpgen_and4)** (3)*
- ***[dpgen_nor2](https://linux.die.net/man/3/dpgen_nor2)** (3)*
- ***[dpgen_nor3](https://linux.die.net/man/3/dpgen_nor3)** (3)*
- ***[dpgen_nor4](https://linux.die.net/man/3/dpgen_nor4)** (3)*
- ***[dpgen_or2](https://linux.die.net/man/3/dpgen_or2)** (3)*
- ***[dpgen_or3](https://linux.die.net/man/3/dpgen_or3)** (3)*
- ***[dpgen_or4](https://linux.die.net/man/3/dpgen_or4)** (3)*
- ***[dpgen_xor2](https://linux.die.net/man/3/dpgen_xor2)** (3)*
- ***[dpgen_xnor2](https://linux.die.net/man/3/dpgen_xnor2)** (3)*

- Multiplexers and Tristates :
- ***[dpgen_nmux2](https://linux.die.net/man/3/dpgen_nmux2)** (3)*
- ***[dpgen_mux2](https://linux.die.net/man/3/dpgen_mux2)** (3)*
- ***[dpgen_nbuse](https://linux.die.net/man/3/dpgen_nbuse)** (3)*
- ***[dpgen_buse](https://linux.die.net/man/3/dpgen_buse)** (3)*

- Programmable Masks :
- ***[dpgen_nand2mask](https://linux.die.net/man/3/dpgen_nand2mask)** (3)*
- ***[dpgen_nor2mask](https://linux.die.net/man/3/dpgen_nor2mask)** (3)*
- ***[dpgen_xnor2mask](https://linux.die.net/man/3/dpgen_xnor2mask)** (3)*

- Arithmetics Operators :
- ***[dpgen_adsb2f](https://linux.die.net/man/3/dpgen_adsb2f)** (3)*
- ***[dpgen_shift](https://linux.die.net/man/3/dpgen_shift)** (3)*

- Miscellaneous :
- ***[dpgen_nul](https://linux.die.net/man/3/dpgen_nul)** (3)*
- ***[dpgen_const](https://linux.die.net/man/3/dpgen_const)** (3)*
- ***[dpgen_rom2](https://linux.die.net/man/3/dpgen_rom2)** (3)*
- ***[dpgen_rom4](https://linux.die.net/man/3/dpgen_rom4)** (3)*

- Registers :
- ***[dpgen_rf1](https://linux.die.net/man/3/dpgen_rf1)** (3)*
- ***DPGEN_RF1R0** (3)*
- ***[dpgen_fifo](https://linux.die.net/man/3/dpgen_fifo)** (3)*
- ***[dpgen_rf1d](https://linux.die.net/man/3/dpgen_rf1d)** (3)*
- ***DPGEN_RF1DR0** (3)*
- ***[dpgen_dff](https://linux.die.net/man/3/dpgen_dff)** (3)*
- ***[dpgen_dfft](https://linux.die.net/man/3/dpgen_dfft)** (3)*
- ***[dpgen_sff](https://linux.die.net/man/3/dpgen_sff)** (3)*
- ***[dpgen_sfft](https://linux.die.net/man/3/dpgen_sfft)** (3)*

## See Also

***mbk** (1)* ,