---
title: smiquery(1) - Linux man pageTemu
source: "https://linux.die.net/man/1/smiquery"
---

# smiquery(1) - Linux man page

## Name

smiquery - query single information from SMI MIB modules

## Synopsis

**smiquery** [ **-Vh** ] [ **-p** *module* ] *command* name

## Description

The **smiquery** program is used to query information on a single item from an MIB module, e.g. module meta information or a single type definition.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEN7c56GLngYUuu_5JRt8g5M&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQcD2IsLBAdb7WHCq6RTRL75XrgwEx4TqJoCSrQ4bOrLSC87CTdg7gh62pJzRWlVrd6SHL9TSl1arDuN8eDdnnawN6ftw)

**-V, --version**
: Show the smiquery version and exit.

**-h, --help**
: Show a help text and exit. The help text lists all available **command** s.

**-p *module **, --preload *module******
: Preload the module *module* before reading the main module. This may be helpful if an incomplete main module misses to import some definitions.

*command* name
: This specifies the kind of information to retrieve (module, imports, revisions, node, parent, compliance, index, members, children, type, or macro) and the item to retrieve.

The module in question is searched along a path, which is initialized by the **SMIPATH** environment variable or by /usr/share/mibs if **SMIPATH** is not set. Files with a **.sming** extension are expected to be (old-style!) SMIng module files. Files with a **.my** or without any extension are expected to be SMIv1/v2 module files.

## Example

This example queries for information on the node ifNumber defined in the module IF-MIB.

```
$ smiquery node IF-MIB::ifNumber
       MibNode: IF-MIB::ifNumber
       OID: 1.3.6.1.2.1.2.1
      Type: Integer32
   Declaration: OBJECT-TYPE
      NodeKind: scalar
    Access: read-only
    Status: current
   Description: The number of network interfaces (regardless of their
        current state) present on this system.
```

## See Also

The ***[libsmi](https://linux.die.net/man/3/libsmi)** (3)* project is documented at ***[http://www.ibr.cs.tu-bs.de/projects/libsmi/](http://www.ibr.cs.tu-bs.de/projects/libsmi/)** .*

## Author

(C) 1999-2004 F. Strauss, TU Braunschweig, Germany <[strauss@ibr.cs.tu-bs.de](mailto:strauss@ibr.cs.tu-bs.de)>