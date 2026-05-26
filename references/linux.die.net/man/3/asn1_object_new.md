---
title: "asn1_object_new(3): object allocation functions - Linux man page"
source: "https://linux.die.net/man/3/asn1_object_new"
---

# asn1_object_new(3) - Linux man page

## Name

ASN1_OBJECT_new, ASN1_OBJECT_free, - object allocation functions

## Synopsis

```
#include <openssl/asn1.h>

ASN1_OBJECT *ASN1_OBJECT_new(void);
void ASN1_OBJECT_free(ASN1_OBJECT *a);
```

## Description

The ASN1_OBJECT allocation routines, allocate and free an ASN1_OBJECT structure, which represents an ASN1 OBJECT IDENTIFIER .

*ASN1_OBJECT_new()* allocates and initializes a ASN1_OBJECT structure.

*ASN1_OBJECT_free()* frees up the **ASN1_OBJECT** structure **a** .

## Notes

Although *ASN1_OBJECT_new()* allocates a new ASN1_OBJECT structure it is almost never used in applications. The ASN1 object utility functions such as *OBJ_nid2obj()* are used instead.

## Return Values

If the allocation fails, *ASN1_OBJECT_new()* returns **NULL** and sets an error code that can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3). Otherwise it returns a pointer to the newly allocated structure.

*ASN1_OBJECT_free()* returns no value.

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[d2i_asn1_object](https://linux.die.net/man/3/d2i_asn1_object)** (3)

## History

*ASN1_OBJECT_new()* and *ASN1_OBJECT_free()* are available in all versions of SSLeay and OpenSSL.