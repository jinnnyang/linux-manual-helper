---
title: papi_sprofil(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/papi_sprofil"
---

# papi_sprofil(3) - Linux man page

## Name

PAPI_sprofil - generate PC histogram data from multiple code regions

where hardware counter overflow occurs

## Synopsis

**C Interface**

```
#include <papi.h>int PAPI_sprofil(PAPI_sprofil_t * prof, int profcnt, int
EventSet,                 int EventCode,  int threshold,  int flags  );
```

**Fortran Interface**

```
The profiling routines have no Fortran interface.
```

## Description

rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%7=73!9sqrm(&2004521;&>`dopb/%5bgipf+!3=21>0;:%9aihwc)!7251912?'9efotm(&2043112?&>5333737$&03211>:6*>ptpf/%72?7temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDmISBR23wvbg9NJeSaJbK8&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/fced6d22cee340f98274c8167ae5a4ce-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/fced6d22cee340f98274c8167ae5a4ce-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) **PAPI_sprofil()** is a structure driven profiler that profiles one or more disjoint regions of code in a single call. It accepts a pointer to a preinitialized array of sprofil structures, and initiates profiling based on the values contained in the array. Each structure in the array defines the profiling parameters that are normally passed to **PAPI_profil().** For more information on profiling, see: ***PAPI_pofil** (3)*

## Structure Fields

**pr_base* -- pointer to the base address of the buffer.

*pr_size* -- the size of the histogram buffer in pr_base.

*pr_off* -- the start address of the region to be profiled.

*pr_scale* -- the scaling factor applied to the buffer.

These fields are described in greater detail in the documentation for ***PAPI_pofil** (3)*

## Arguments

**prof* -- pointer to an array of PAPI_sprofil_t structures.

*profcnt* -- number of structures in the prof array for hardware profiling.

*EventSet* -- The PAPI EventSet to profile. This EventSet is marked as profiling-ready, but profiling doesn't actually start until a **PAPI_start()** call is issued.

*EventCode* -- Code of the Event in the EventSet to profile. This event must already be a member of the EventSet.

*threshold* -- minimum number of events that must occur before the PC is sampled. If hardware overflow is supported for your substrate, this threshold will trigger an interrupt when reached. Otherwise, the counters will be sampled periodically and the PC will be recorded for the first sample that exceeds the threshold. If the value of threshold is 0, profiling will be disabled for this event.

*flags* -- bit pattern to control profiling behavior. Defined values are given in a table in the documentation for ***PAPI_pofil** (3)*

## Return Values

On success, this function returns **PAPI_OK.** On error, a non-zero error code is returned.

## Errors

Error returns for **PAPI_sprofil()** are identical to those for ***[papi_profil](https://linux.die.net/man/3/papi_profil)** (3)* Please refer to that page for further details.

## Examples

```
int retval;
unsigned long length;
PAPI_exe_info_t *prginfo;
unsigned short *profbuf1, *profbuf2, profbucket;
PAPI_sprofil_t sprof[3];
if ((prginfo = PAPI_get_executable_info()) == NULL)
   handle_error (1);
length = (unsigned long)(prginfo->text_end - prginfo->text_start);
/* Allocate 2 buffers of equal length */
profbuf1 = (unsigned short *)malloc(length);
profbuf2 = (unsigned short *)malloc(length);
if ((profbuf1 == NULL) || (profbuf2 == NULL))
   handle_error (1);
memset(profbuf1,0x00,length);
memset(profbuf2,0x00,length);
/* First buffer */
sprof[0].pr_base = profbuf1;
sprof[0].pr_size = length;
sprof[0].pr_off = (caddr_t) DO_FLOPS;
sprof[0].pr_scale = 0x10000;
/* Second buffer */
sprof[1].pr_base = profbuf2;
sprof[1].pr_size = length;
sprof[1].pr_off = (caddr_t) DO_READS;
sprof[1].pr_scale = 0x10000;
/* Overflow bucket */
sprof[2].pr_base = profbucket;
sprof[2].pr_size = 1;
sprof[2].pr_off = 0;
sprof[2].pr_scale = 0x0002;
if ((retval = PAPI_sprofil(sprof, EventSet, PAPI_FP_INS, 1000000,
                 PAPI_PROFIL_POSIX | PAPI_PROFIL_BUCKET_16)) != PAPI_OK)
  handle_error(retval);
```

## Bugs

These functions have no known bugs.

## See Also

***[papi_profil](https://linux.die.net/man/3/papi_profil)** (3)* , ***[papi_get_executable_info](https://linux.die.net/man/3/papi_get_executable_info)** (3)* , ***[papi_overflow](https://linux.die.net/man/3/papi_overflow)** (3)* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDmISBR23wvbg9NJeSaJbK8&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)