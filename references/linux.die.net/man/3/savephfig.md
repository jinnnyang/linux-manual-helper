---
title: "savephfig(3): save physical figure on disk - Linux man page"
source: "https://linux.die.net/man/3/savephfig"
---

# savephfig(3) - Linux man page

## Name

savephfig - save a physical figure on disk

## Synopsys

```
#include "mpu.h"
void savephfig(ptfig)
phfig_list ∗ptfig;
```

## Parameter

*ptfig*

Pointer to the *phfig* to write on disk

## Description

**savephfig** writes on disk the contents of the figure pointer to by *ptfig* . All the figure lists are ran through, and the appropriate objects written, independently of the figure *mode* .  
The **savephfig** function in fact performs a call to a driver, choosen by the **[mbk_out_ph](https://linux.die.net/man/1/mbk_out_ph)** (1) environment variable. The directory in which the file is to be written is the one set by **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1). See **[mbk_out_ph](https://linux.die.net/man/1/mbk_out_ph)** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1) and **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3) for details.

## Errors

**"∗∗∗ mbk error ∗∗∗ not supported physical output format 'xxx'"**

: The environment variable *MBK_OUT_PH* is not set to a legal physical format.

**"∗∗∗ mbk error ∗∗∗ savephfig : could not open file** *figname.ext* **"**
: Either the directory or the file are write protected, so it's not possible to open *figname.ext* , where *ext* is the file format extension, for writting.

## Example

```
#include "mpu.h"
void save_na2_y()
{
```

**savephfig(getphfig("na2_y"));**

**}**

## See Also

**mbk** (1), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[addphfig](https://linux.die.net/man/3/addphfig)** (3), **[getphfig](https://linux.die.net/man/3/getphfig)** (3), **[delphfig](https://linux.die.net/man/3/delphfig)** (3), **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3), **[flattenphfig](https://linux.die.net/man/3/flattenphfig)** (3), **[rflattenphfig](https://linux.die.net/man/3/rflattenphfig)** (3), **[mbk_out_ph](https://linux.die.net/man/1/mbk_out_ph)** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1).

## Referenced By

**[mbkfopen](https://linux.die.net/man/3/mbkfopen)** (3)