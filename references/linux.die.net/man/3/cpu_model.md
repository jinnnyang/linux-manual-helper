---
title: cpu_model(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cpu_model"
---

# cpu_model(3) - Linux man page

## Name

cpu_model - Contains the Intel CPU submodel. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern int cpu_model;**

## Description

Contains the CPU submodel, where applicable. Allegro defines at least the following CPU family types (see include/allegro/system.h for a more complete list):

```
CPU_FAMILY_I586:
   CPU_MODEL_PENTIUM, CPU_MODEL_K5, CPU_MODEL_K6

CPU_FAMILY_I686:
   CPU_MODEL_PENTIUMPRO, CPU_MODEL_PENTIUMII,
   CPU_MODEL_PENTIUMIIIKATMAI, CPU_MODEL_PENTIUMIIICOPPERMINE,
   CPU_MODEL_ATHLON, CPU_MODEL_DURON

CPU_FAMILY_EXTENDED:
   CPU_MODEL_PENTIUMIV, CPU_MODEL_XEON,
   CPU_MODEL_ATHLON64, CPU_MODEL_OPTERON

CPU_FAMILY_POWERPC:
   CPU_MODEL_POWERPC_x, for x=601-604, 620, 750, 7400, 7450
```

You can read this variable after you have called check_cpu() (which is automatically called by allegro_init()). Make sure you check the cpu_family and cpu_vendor so you know which models make sense to check.

## See Also

***[check_cpu](https://linux.die.net/man/3/check_cpu)** (3)* , ***[cpu_vendor](https://linux.die.net/man/3/cpu_vendor)** (3)* , ***[cpu_family](https://linux.die.net/man/3/cpu_family)** (3)* , ***[cpu_capabilities](https://linux.die.net/man/3/cpu_capabilities)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAZmEau9sas3p8eJqLraR58&pixel=true) ![https://img.kwcdn.com/product/fancy/e2c54e7a-01fe-47cf-aecc-d29062d803f1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/e2c54e7a-01fe-47cf-aecc-d29062d803f1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ4IYsdJpfwQOH43dwyl6LcUqj3HV9RrYWXP-WXI1dgNroy7QV2EBXLNa8xm1dwJjfNkUbHOY0j-_T46Cb6BrIG7kdIyQ)