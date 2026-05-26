---
title: dsa_sig_new(3) - Linux man page
source: "https://linux.die.net/man/3/dsa_sig_new"
---

# dsa_sig_new(3) - Linux man page

## Name

DSA_SIG_new, DSA_SIG_free - allocate and free DSA signature objects

## Synopsis

```
#include <openssl/dsa.h>

DSA_SIG *DSA_SIG_new(void);

void   DSA_SIG_free(DSA_SIG *a);
```

## Description

*DSA_SIG_new()* allocates and initializes a **DSA_SIG** structure.

*DSA_SIG_free()* frees the **DSA_SIG** structure and its components. The values are erased before the memory is returned to the system.

## Return Values

If the allocation fails, *DSA_SIG_new()* returns **NULL** and sets an error code that can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3). Otherwise it returns a pointer to the newly allocated structure.

*DSA_SIG_free()* returns no value.

## See Also

**[dsa](https://linux.die.net/man/3/dsa)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[dsa_do_sign](https://linux.die.net/man/3/dsa_do_sign)** (3)

## History

*DSA_SIG_new()* and *DSA_SIG_free()* were added in OpenSSL 0.9.3.