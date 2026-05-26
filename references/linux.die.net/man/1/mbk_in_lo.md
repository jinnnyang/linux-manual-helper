---
title: mbk_in_lo(1) - Linux man page
source: "https://linux.die.net/man/1/mbk_in_lo"
---

# mbk_in_lo(1) - Linux man page

## Name

MBK_IN_LO - define the logical input format of mbk and genlib

## Synopsys

```
c-shell running
setenv MBK_IN_LO format
```

## Description

**MBK_IN_LO** sets the logical input format of the mbk database. The database will be filled with informations found in the given format file.

valid formats are :
: - **al** , **alx** , that are alliance logical formats  
  - **edi** , that is edif standart netlist format  
  - **hns** , **fns** , **fne** , **fdn** , **hdn** , that are vti logical formats  
  - **spi** , that's spice netlist  
  - **vst** , that structural vhdl description

## Errors

**"MBK_IN_LO : 'xxx' unknown format"**

: The argument given to the setenv is not a legal logical input format for mbk. You must changed it before any other action.

## Example

**setenv MBK_IN_LO al**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[mbk_out_lo](https://linux.die.net/man/1/mbk_out_lo)** (1).

## Referenced By

**[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3), **[genlib_loinse](https://linux.die.net/man/3/genlib_loinse)** (3), **[loadlofig](https://linux.die.net/man/3/loadlofig)** (3), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3), **[nero](https://linux.die.net/man/1/nero)** (1), **[ocp](https://linux.die.net/man/1/ocp)** (1), **[ring](https://linux.die.net/man/1/ring)** (1), **[scapin](https://linux.die.net/man/1/scapin)** (1)