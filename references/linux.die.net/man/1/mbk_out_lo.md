---
title: mbk_out_lo(1) - Linux man page
source: "https://linux.die.net/man/1/mbk_out_lo"
---

# mbk_out_lo(1) - Linux man page

## Name

MBK_OUT_LO - define the logical output format of mbk and genlib

## Synopsys

```
c-shell running
setenv MBK_OUT_LO format
```

## Parameters

*param*

pwet

## Description

**MBK_OUT_LO** sets the logical output format of the mbk data structure. The files resulting of the work on mbk will have the given format.

valid formats are :
: - **al** , **alx** , that are alliance logical formats  
  - **cct** , that is genrad hilo netlist format  
  - **edi** , that is edif standart netlist format  
  - **hns** , **fns** , **fne** , **fdn** , **hdn** , that are vti logical formats  
  - **spi** , that's spice netlist  
  - **vst** , that is structural vhdl description

## Errors

**"MBK_OUT_LO : 'xxx' unknown format"**

: The argument given to the setenv is not a legal logical output format for mbk. You must changed it before any other action.

## Example

**setenv MBK_OUT_LO al**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[mbk_in_lo](https://linux.die.net/man/1/mbk_in_lo)** (1).

## Referenced By

**[cougar](https://linux.die.net/man/1/cougar)** (1), **[lvx](https://linux.die.net/man/1/lvx)** (1), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3), **[nero](https://linux.die.net/man/1/nero)** (1), **[savelofig](https://linux.die.net/man/3/savelofig)** (3), **[scapin](https://linux.die.net/man/1/scapin)** (1)