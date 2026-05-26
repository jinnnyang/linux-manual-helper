---
title: "im_new(3): memory allocation macros - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/im_new"
---

# im_new(3) - Linux man page

## Name

IM_ARRAY, IM_NEW, IM_NUMBER - memory allocation macros

## Synopsis

#include <vips/vips.h>  
#include <vips/util.h>

type-name *IM_NEW( IMAGE *im, type-name )  
type-name *IM_ARRAY( IMAGE *im, int number, type-name )  
int IM_NUMBER( array )

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEHxJ1OEgifmjXvtnBKcjr0&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

NEW, NUMBER and ARRAY are macros built on ***[im_malloc](https://linux.die.net/man/3/im_malloc)** (3)* which make memory allocation slightly easier. Given a type name, NEW returns a pointer to a piece of memory large enough to hold an object of that type. ARRAY works as NEW, but allocates space for a number of objects. Given an array, NUMBER returns the number of elements in that array.

#define IM_NEW(IM,A) ((A *)im_malloc((IM), **sizeof** (A)))  
#define **IM_NUMBER** (R) ( **sizeof** (R)/sizeof(R[0]))  
#define IM_ARRAY(IM,N,T) ((T *)im_malloc((IM),(N) * **sizeof** (T)))

Both IM_ARRAY and IM_NEW take an image descriptor as their first parameter. Memory is allocated local to this descriptor, that is, when the descriptor is closed, the memory is automatically freed for you. If you pass NULL instead of an image descriptor, memory is allocated globally and is not automatically freed.

(NOTE: in versions of VIPS before 7.3, ***NEW** (3)* and ***[array](https://linux.die.net/man/3/array)** (3)* did not have the initial IMAGE parameter. If you are converting an old VIPS7.2 program, you will need to add a NULL parameter to the start of all ***NEW** (3)* and ***[array](https://linux.die.net/man/3/array)** (3)* parameter lists.)

Both functions return NULL on error, setting im_errorstring.

Example:

#include <vips/vips.h>  
#include <vips/util.h>

/* A structure we want to carry about.  
*/  
typedef struct {  
...  
} Wombat;

/* A static array of them.  
*/  
static Wombat swarm[] = {  
{ ... },  
{ ... },  
{ ... }  
};  
static int swarm_size = IM_NUMBER( swarm );

int  
transform_wombat( IMAGE *in, IMAGE *out )  
{  
/* Allocate space for a Wombat.  
*/  
Wombat *mar = IM_NEW( out, Wombat );

/* Allocate space for a copy of swarm.  
*/  
Wombat *mar = IM_ARRAY( out, swarm_size, Wombat );

....  
}

## Copyright

National Gallery, 1993

## See Also

***[im_malloc](https://linux.die.net/man/3/im_malloc)** (3)* , ***[im_open_local](https://linux.die.net/man/3/im_open_local)** (3)* .

## Author

J. Cupitt - 23/7/93

## Referenced By

**[im_add_eval_callback](https://linux.die.net/man/3/im_add_eval_callback)** (3) rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%7=73!9sqrm(&2004521;&>`dopb/%5bgipf+!3=21>0;:%9aihwc)!7251912?'9efotm(&2043112?&>5333737$&03211>:6*>ptpf/%72?7temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEHxJ1OEgifmjXvtnBKcjr0&pixel=true) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1)