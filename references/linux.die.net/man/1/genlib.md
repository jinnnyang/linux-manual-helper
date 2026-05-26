---
title: genlib(1) - Linux man page
source: "https://linux.die.net/man/1/genlib"
---

# genlib(1) - Linux man page

## Name

genlib - Procedural design language based upon C.

## Description

**genlib** is a set of C functions dedicated to procedural generation purposes. From a user point of view, genlib is a circuit's description language that allows standard C programming flow control, variable use, and specialized functions in order to handle vlsi objects.

Based upon the **Alliance mbk** data structures, the **genlib** language gives the user the ability to describe both netlist and layout views, thus allowing both standard cell and full custom approachs.

### Netlist Capture

It is a hierachical structural description of a circuit in terms of connectors (I/Os), signals (nets), and instances.

The function calls used to handle the netlist view are :

- ***[genlib_def_lofig](https://linux.die.net/man/3/genlib_def_lofig)** (3)*
- ***[genlib_save_lofig](https://linux.die.net/man/3/genlib_save_lofig)** (3)*
- ***[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3)*
- ***[genlib_locon](https://linux.die.net/man/3/genlib_locon)** (3)*
- ***[genlib_losig](https://linux.die.net/man/3/genlib_losig)** (3)*
- ***[genlib_flatten_lofig](https://linux.die.net/man/3/genlib_flatten_lofig)** (3)* Some facilities, in order to create vectors are also available :
- ***[genlib_bus](https://linux.die.net/man/3/genlib_bus)** (3)*
- ***[genlib_elm](https://linux.die.net/man/3/genlib_elm)** (3)*

### Standard Cell Placement

The following functions allows to define a placement file for a standard cell design. This file can be used by the standard cell router ***ocr** (1)* :

- ***[genlib_def_phsc](https://linux.die.net/man/3/genlib_def_phsc)** (3)*
- ***[genlib_save_phsc](https://linux.die.net/man/3/genlib_save_phsc)** (3)*
- ***[genlib_sc_place](https://linux.die.net/man/3/genlib_sc_place)** (3)*
- ***[genlib_sc_right](https://linux.die.net/man/3/genlib_sc_right)** (3)*
- ***[genlib_sc_top](https://linux.die.net/man/3/genlib_sc_top)** (3)*
- ***[genlib_sc_left](https://linux.die.net/man/3/genlib_sc_left)** (3)*
- ***[genlib_sc_bottom](https://linux.die.net/man/3/genlib_sc_bottom)** (3)*

### Full Custom Symbolic Layout

Those functions are dedicated to optimized full custom procedural layout. In order to provide some process independance, **Alliance** uses a symbolic layout approach (fixed grid without compaction).

The symbolic objects are segments (wires), vias (contacts), connectors (I/Os), references and instances. For more informations, see ***phseg** (1)* , ***phvia** (1)* , ***phcon** (1)* , ***phref** (1)* , ***phins** (1)* and ***[alc](https://linux.die.net/man/1/alc)** (1)* .

- ***[genlib_def_phfig](https://linux.die.net/man/3/genlib_def_phfig)** (3)*
- ***[genlib_save_phfig](https://linux.die.net/man/3/genlib_save_phfig)** (3)*
- ***[genlib_def_ab](https://linux.die.net/man/3/genlib_def_ab)** (3)*
- ***[genlib_def_phins](https://linux.die.net/man/3/genlib_def_phins)** (3)*
- ***[genlib_phcon](https://linux.die.net/man/3/genlib_phcon)** (3)*
- ***[genlib_copy_up_con](https://linux.die.net/man/3/genlib_copy_up_con)** (3)*
- ***[genlib_copy_up_con_face](https://linux.die.net/man/3/genlib_copy_up_con_face)** (3)*
- ***[genlib_copy_up_all_con](https://linux.die.net/man/3/genlib_copy_up_all_con)** (3)*
- ***[genlib_phseg](https://linux.die.net/man/3/genlib_phseg)** (3)*
- ***[genlib_copy_up_seg](https://linux.die.net/man/3/genlib_copy_up_seg)** (3)*
- ***GENLIB_THRU_H** (3)*
- ***GENLIB_THRU_V** (3)*
- ***GENLIB_THRU_CON_H** (3)*
- ***GENLIB_THRU_CON_V** (3)*
- ***[genlib_wire1](https://linux.die.net/man/3/genlib_wire1)** (3)*
- ***[genlib_wire2](https://linux.die.net/man/3/genlib_wire2)** (3)*
- ***[genlib_wire3](https://linux.die.net/man/3/genlib_wire3)** (3)*
- ***[genlib_phvia](https://linux.die.net/man/3/genlib_phvia)** (3)*
- ***[genlib_place](https://linux.die.net/man/3/genlib_place)** (3)*
- ***[genlib_place_right](https://linux.die.net/man/3/genlib_place_right)** (3)*
- ***[genlib_place_top](https://linux.die.net/man/3/genlib_place_top)** (3)*
- ***[genlib_place_left](https://linux.die.net/man/3/genlib_place_left)** (3)*
- ***[genlib_place_bottom](https://linux.die.net/man/3/genlib_place_bottom)** (3)*
- ***[genlib_place_on](https://linux.die.net/man/3/genlib_place_on)** (3)*
- ***[genlib_phref](https://linux.die.net/man/3/genlib_phref)** (3)*
- ***[genlib_copy_up_ref](https://linux.die.net/man/3/genlib_copy_up_ref)** (3)*
- ***[genlib_copy_up_all_ref](https://linux.die.net/man/3/genlib_copy_up_all_ref)** (3)*
- ***[genlib_place_via_ref](https://linux.die.net/man/3/genlib_place_via_ref)** (3)*
- ***[genlib_place_con_ref](https://linux.die.net/man/3/genlib_place_con_ref)** (3)*
- ***[genlib_place_seg_ref](https://linux.die.net/man/3/genlib_place_seg_ref)** (3)*
- ***[genlib_flatten_phfig](https://linux.die.net/man/3/genlib_flatten_phfig)** (3)*
- ***[genlib_get_ref_x](https://linux.die.net/man/3/genlib_get_ref_x)** (3)*
- ***[genlib_get_ref_y](https://linux.die.net/man/3/genlib_get_ref_y)** (3)*
- ***[genlib_get_con_x](https://linux.die.net/man/3/genlib_get_con_x)** (3)*
- ***[genlib_get_con_y](https://linux.die.net/man/3/genlib_get_con_y)** (3)*
- ***[genlib_height](https://linux.die.net/man/3/genlib_height)** (3)*
- ***GENLIB_WIDTH** (3)* In order to have information about each of these functions, use the online documentation with ***[man](https://linux.die.net/man/1/man)** (1)* , as in *man function-name* .

It is strongly recommended to read some books on C programming, in order to take full advantage of the C flow control possibilities, as it may greatly reduce the size of a **genlib** source code.

## Environment Variables

- ***[mbk_in_lo](https://linux.die.net/man/1/mbk_in_lo)** (1)* , default value : al
- ***[mbk_out_lo](https://linux.die.net/man/1/mbk_out_lo)** (1)* , default value : al
- ***[mbk_in_ph](https://linux.die.net/man/1/mbk_in_ph)** (1)* , default value : ap
- ***[mbk_out_lo](https://linux.die.net/man/1/mbk_out_lo)** (1)* , default value : ap
- ***[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1)* , default value : .
- ***[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1)* , default value : .
- ***[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1)* , default value : CATAL See the corresponding manual pages for further informations.

In order to compile and execute a **genlib** file, one has to call **genlib** with one argument, that is the **genlib** source file. The source file must have a .c extension, but the extension should not be mentionned on the command line.

The names used in genlib, as arguments to genlib functions, should be alphanumerical, including the underscore. They also are not case sensitive, so VDD is equivalent to vdd. Vectorized connectors or signal can be declareds using the [n:m] construct.

## Synopsis

**genlib** [ **-cklmnv** ] [ **--no-rm-core** ] [ **--keep-makefile** ] [ **--keep-exec** ] [ **--keep-log** ] [ **--no-exec** ] [ **--verbose** ] **program** [ **-e *program_args*** ]

### Options

- <program> : the name of the C file containing the **genlib** program, whitout extention. Mandatory argument.
- [--no-rm-core|-c] : in case of core dump, do not remove the generated core file. This option must be used with [--keep-exec|-k].
- [--keep-makefile|-m] : do not erase the generated makefile after execution.
- [--keep-exec|-k] : keep the generated executable after the **genlib** run.
- [--keep-log|-l] : do not erase the log file after a successfull completion (the log is keeped after a faulty run).
- [--no-exec|-n] : do not run the generated program. Should be used with [--keep-exec|-k].
- [--no-verbose|-v] : self explanatory.
- [-e] : all the following arguments are handled to the compiled program.

## Examples

Compile and run a file *amd2901.c* :

```
genlib -v amd2901
```

## See Also

***mbk** (1)* ,

## Diagnostic

Many errors may occur while executing the source file, so refer to the proper genlib function manual for more. When an error occur, **genlib** left a log file *<program>.grr* . As *<program>.c* is a C program, all syntatic C error can occurs...

All genlib functions are listed below alphabetically sorted.

## Referenced By

**[dpgen_adsb2f](https://linux.die.net/man/3/dpgen_adsb2f)** (3), **[dpgen_and2](https://linux.die.net/man/3/dpgen_and2)** (3), **[dpgen_and3](https://linux.die.net/man/3/dpgen_and3)** (3), **[dpgen_and4](https://linux.die.net/man/3/dpgen_and4)** (3), **[dpgen_buff](https://linux.die.net/man/3/dpgen_buff)** (3), **[dpgen_buse](https://linux.die.net/man/3/dpgen_buse)** (3), **[dpgen_const](https://linux.die.net/man/3/dpgen_const)** (3), **[dpgen_dff](https://linux.die.net/man/3/dpgen_dff)** (3), **[dpgen_dfft](https://linux.die.net/man/3/dpgen_dfft)** (3), **[dpgen_fifo](https://linux.die.net/man/3/dpgen_fifo)** (3), **[dpgen_inv](https://linux.die.net/man/3/dpgen_inv)** (3), **[dpgen_mux2](https://linux.die.net/man/3/dpgen_mux2)** (3), **[dpgen_nand2](https://linux.die.net/man/3/dpgen_nand2)** (3), **[dpgen_nand2mask](https://linux.die.net/man/3/dpgen_nand2mask)** (3), **[dpgen_nand3](https://linux.die.net/man/3/dpgen_nand3)** (3), **[dpgen_nand4](https://linux.die.net/man/3/dpgen_nand4)** (3), **[dpgen_nbuse](https://linux.die.net/man/3/dpgen_nbuse)** (3), **[dpgen_nmux2](https://linux.die.net/man/3/dpgen_nmux2)** (3), **[dpgen_nor2](https://linux.die.net/man/3/dpgen_nor2)** (3), **[dpgen_nor2mask](https://linux.die.net/man/3/dpgen_nor2mask)** (3), **[dpgen_nor3](https://linux.die.net/man/3/dpgen_nor3)** (3), **[dpgen_nor4](https://linux.die.net/man/3/dpgen_nor4)** (3), **[dpgen_nul](https://linux.die.net/man/3/dpgen_nul)** (3), **[dpgen_or2](https://linux.die.net/man/3/dpgen_or2)** (3), **[dpgen_or3](https://linux.die.net/man/3/dpgen_or3)** (3), **[dpgen_or4](https://linux.die.net/man/3/dpgen_or4)** (3), **[dpgen_rf1](https://linux.die.net/man/3/dpgen_rf1)** (3), **[dpgen_rf1d](https://linux.die.net/man/3/dpgen_rf1d)** (3), **[dpgen_rom2](https://linux.die.net/man/3/dpgen_rom2)** (3), **[dpgen_rom4](https://linux.die.net/man/3/dpgen_rom4)** (3), **[dpgen_sff](https://linux.die.net/man/3/dpgen_sff)** (3), **[dpgen_sfft](https://linux.die.net/man/3/dpgen_sfft)** (3), **[dpgen_shift](https://linux.die.net/man/3/dpgen_shift)** (3), **[dpgen_xnor2](https://linux.die.net/man/3/dpgen_xnor2)** (3), **[dpgen_xnor2mask](https://linux.die.net/man/3/dpgen_xnor2mask)** (3), **[dpgen_xor2](https://linux.die.net/man/3/dpgen_xor2)** (3), **[genlib_flatten_all_loins](https://linux.die.net/man/3/genlib_flatten_all_loins)** (3), **[genlib_flatten_all_phins](https://linux.die.net/man/3/genlib_flatten_all_phins)** (3), **[genlib_get_ins_x](https://linux.die.net/man/3/genlib_get_ins_x)** (3), **[genlib_get_ins_y](https://linux.die.net/man/3/genlib_get_ins_y)** (3), **[genlib_load_lofig](https://linux.die.net/man/3/genlib_load_lofig)** (3), **[genlib_load_phfig](https://linux.die.net/man/3/genlib_load_phfig)** (3), **[genlib_locap](https://linux.die.net/man/3/genlib_locap)** (3), **[genlib_loinse](https://linux.die.net/man/3/genlib_loinse)** (3), **[genlib_lores](https://linux.die.net/man/3/genlib_lores)** (3), **[genlib_loself](https://linux.die.net/man/3/genlib_loself)** (3), **[genlib_losigmerge](https://linux.die.net/man/3/genlib_losigmerge)** (3), **[genlib_lotrs](https://linux.die.net/man/3/genlib_lotrs)** (3), **[genlib_outline](https://linux.die.net/man/3/genlib_outline)** (3), **[genlib_reverse_phcon](https://linux.die.net/man/3/genlib_reverse_phcon)** (3), **[genlib_unflatten_lofig](https://linux.die.net/man/3/genlib_unflatten_lofig)** (3), **[mbk](https://linux.die.net/man/3/mbk)** (3), **[mbk_ck](https://linux.die.net/man/1/mbk_ck)** (1), **[mbk_out_ph](https://linux.die.net/man/1/mbk_out_ph)** (1), **[mbk_separ](https://linux.die.net/man/1/mbk_separ)** (1), **[mbk_vdd](https://linux.die.net/man/1/mbk_vdd)** (1), **[mbk_vss](https://linux.die.net/man/1/mbk_vss)** (1), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3), **[ring](https://linux.die.net/man/1/ring)** (1), **[sxlib](https://linux.die.net/man/5/sxlib)** (5)