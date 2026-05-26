---
title: combinedeltarpm(8) - Linux man page
source: "https://linux.die.net/man/8/combinedeltarpm"
---

# combinedeltarpm(8) - Linux man page

## Name

combindeltarpm - combine multiple deltarpms to a single one

## Synopsis

**combinedeltarpm** [ **-v** ] [ **-V** *version* ] [ **-z** *compression* ] [ **-S** *signaturerpm* ] *olddeltarpms... newdeltarpm*

## Description

combinedeltarpm creates a new deltarpm from multiple old ones. Applying the rsulting deltarpm has the same effect as applying each of the old ones in the specifed order. Use the **-v** option to make combinedeltarpm more verbose about its work.

combinedeltarpm normally produces a V3 format deltarpm, use the **-V** option to specify a different version if desired. The **-z** option can be used to specify a different compression method, the default is to use the same compression method as used in the last of the old deltarpms.

If you want to use a different header signature you can also specify a rpm with the **-S** option which will be used as signature reference. This feature can be used to if a deltarpm was made against an unsigned rpm which later got signed.

## See Also

***[makedeltarpm](https://linux.die.net/man/8/makedeltarpm)** (8) **[applydeltarpm](https://linux.die.net/man/8/applydeltarpm)** (8)*

## Author

Michael Schroeder <[mls@suse.de](mailto:mls@suse.de)>

## Referenced By

**[drpmsync](https://linux.die.net/man/8/drpmsync)** (8)