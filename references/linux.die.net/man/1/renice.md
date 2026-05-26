---
title: "renice(1): alter priority of running processes - Linux man pagetemu"
source: "https://linux.die.net/man/1/renice"
---

# renice(1) - Linux man page

## Name

**renice** - alter priority of running processes

## Synopsis

**renice** [ **-n** ] *priority* [

```
[ -p ]  pid ... ] [                                              [ -g ]  pgrp ... ] [                                                                [ -u ]  user ... ]
```

: 
  **renice -h** | **-v**
  
  ## Description

**Renice** alters the scheduling priority of one or more running processes. The following *who* parameters are interpreted as process ID's, process group ID's, or user names. **Renice** 'ing a process group causes all processes in the process group to have their scheduling priority altered. **Renice** 'ing a user causes all processes owned by the user to have their scheduling priority altered. By default, the processes to be affected are specified by their process ID's.

Options supported by **renice** :

```
-n, --priority
```

: 
  The scheduling *priority* of the process, process group, or user.
  
  **-g, --pgrp**  
  Force *who* parameters to be interpreted as process group ID's.
  
  **-u, --user**  
  Force the *who* parameters to be interpreted as user names.
  
  **-p, --pid**  
  Resets the *who* interpretation to be (the default) process ID's.
  
  **-v, --version**  
  Print version.
  
  **-h, --help**  
  Print help.
  
  For example,
  
  renice +1 987 -u daemon root -p 32
  
  would change the priority of process ID's 987 and 32, and all processes owned by users daemon and root.
  
  Users other than the super-user may only alter the priority of processes they own, and can only monotonically increase their ''nice value'' within the range 0 to PRIO_MAX (20). (This prevents overriding administrative fiats.) The super-user may alter the priority of any process and set the priority to any value in the range PRIO_MIN (-20) to PRIO_MAX. Useful priorities are: 20 (the affected processes will run only when nothing else in the system wants to), 0 (the ''base'' scheduling priority), anything negative (to make things go very fast).

## Files

```
/etc/passwd
```

: 
  to map user names to user ID's
  
  ## See Also

**[getpriority](https://linux.die.net/man/2/getpriority)** (2), **[setpriority](https://linux.die.net/man/2/setpriority)** (2)

## Bugs

Non super-users can not increase scheduling priorities of their own processes, even if they were the ones that decreased the priorities in the first place.  
The Linux kernel (at least version 2.0.0) and linux libc (at least version 5.2.18) does not agree entirely on what the specifics of the systemcall interface to set nice values is. Thus causes renice to report bogus previous nice values.

## History

The **renice** command appeared in 4.0BSD.

## Availability

The renice command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

4th Berkeley Distribution June 9, 1993 4th Berkeley Distribution

## Referenced By

**[chrt](https://linux.die.net/man/1/chrt)** (1), **[nice](https://linux.die.net/man/2/nice)** (2), **[skill](https://linux.die.net/man/1/skill)** (1), **[taskset](https://linux.die.net/man/1/taskset)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEVTDnw6pluCYEROi0UVAug&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSF60AT48kB_Bb-iXH6X26ZoSdxo3NBy6HNajXHIa744EmwCRzaMdCP9q6PSj92jIC1xr3CZP5SPbjbhbRO34KvCipRwA)