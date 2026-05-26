---
title: "genlib_save_lofig(3): save netlist on disk - Linux man page"
source: "https://linux.die.net/man/3/genlib_save_lofig"
---

# genlib_save_lofig(3) - Linux man page

## Name

GENLIB_SAVE_LOFIG - save a netlist on disk

## Synopsys

```
#include <genlib.h>
void GENLIB_SAVE_LOFIG();
```

## Description

**SAVE_LOFIG** saves the current working figure previously definded by a **DEF_LOFIG** call. **SAVE_LOFIG** uses environment variables to choose the file format and the path to the file. **MBK_OUT_LO** set up the output file format, the valid ones beeing :

: **hns  
  fne  
  al  
  alx**

you could for example do :
: **setenv MBK_OUT_LO al**

**MBK_WORK_LIB** set up the output file path. Any valid unix path is ok.  
for example :
: **setenv MBK_WORK_LIB ~fred/booth/genlib**

**SAVE_LOFIG** doesn't look on disk for the figure *cellname* , so be careful not to overwrite an existing file while saving.

## Error

**"GENLIB_SAVE_LOFIG impossible : missing GENLIB_DEF_LOFIG"**

: No figure has been yet specified by a call to **DEF_LOFIG** . So it isn't possible to save anything. you must call **DEF_LOFIG** before any other netlist call.

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_LOFIG("mycell");**

**/∗ define interface ∗/**

**GENLIB_LOCON("i", INPUT, "sig1");**

**GENLIB_LOCON("o", OUTPUT, "sig2");**

**/∗ Place an instance ∗/**

**GENLIB_LOINS("model","instance", "sig1", "sig2", EOL);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_LOFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **GENLIB_DEF_LOFIG.3), MBK_OUT_LO** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1).

## Referenced By

**[genlib_def_lofig](https://linux.die.net/man/3/genlib_def_lofig)** (3), **[genlib_load_lofig](https://linux.die.net/man/3/genlib_load_lofig)** (3)