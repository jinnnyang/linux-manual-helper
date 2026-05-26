---
title: "cmpistring(3): CMPIString class implementation - Linux man pagetemu"
source: "https://linux.die.net/man/3/cmpistring"
---

# cmpistring(3) - Linux man page

## Name

CMPIString - CMPIString class implementation

## Synopsis

**Public Attributes**

int **void * hdl;**
: *Opaque pointer to class instance data.*

**CMPIStringFT** * **ft;**
: *Pointer to the Args Function Table.*

## Methods

**CMPIStatus release** ( **CMPIString** *string)

**CMPIString** * **clone** ( **CMPIString** *string, **CMPIStatus** *rc)
char * **getCharPtr** ( **CMPIString** *string, **CMPIStatus** *rc)

## Description

CMPIString class implementation, representing the Encapsulated String object.

This is the native CMPIString implementation as used for remote providers. It reflects the well-defined interface of a regular CMPIString, however, it works independently from the management broker.

It is part of a native broker implementation that simulates CMPI data types rather than interacting with the entities in a full-grown CIMOM.

## See Also

Common Manageability Programming Interface (CMPI) - OpenGroup

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELxGkTHRM2v82yIFRR5ZJTI&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/9358e43c-446b-11f1-853c-0a580aa82188_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/9358e43c-446b-11f1-853c-0a580aa82188_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/2079f61f2c/cd2f47fa-3813-4ec4-91be-85b03a6aa23b_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/2079f61f2c/cd2f47fa-3813-4ec4-91be-85b03a6aa23b_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/cb694454-4464-11f1-942b-0a580aa2229d_q100.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/cb694454-4464-11f1-942b-0a580aa2229d_q100.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)