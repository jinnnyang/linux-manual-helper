---
title: selabel_lookup(3) - Linux man page
source: "https://linux.die.net/man/3/selabel_lookup"
---

# selabel_lookup(3) - Linux man page

## Name

selabel_lookup - obtain SELinux security context from a string label.

## Synopsis

**#include <selinux/selinux.h>**

**#include <selinux/label.h>**

**int selabel_lookup(struct selabel_handle *** *hnd* **,**

**security_context_t *** *context* **,**

**const char *** *key* **, int** *type* **);**

**int selabel_lookup_raw(struct selabel_handle *** *hnd* **,**

**security_context_t *** *context* **,**

**const char *** *key* **, int** *type* **);**

## Description

**selabel_lookup** performs a lookup operation on the handle *hnd* , returning the result in the memory pointed to by *context* , which must be freed by the caller using **[freecon](https://linux.die.net/man/3/freecon)** (3). The *key* and *type* parameters are the inputs to the lookup operation and are interpreted according to the specific backend that *handle* is open on.

**selabel_lookup_raw** behaves identically to **selabel_lookup** but does not perform context translation.

## Return Value

On success, zero is returned. On error, -1 is returned and *errno* is set appropriately.

## Errors

**ENOENT**

No context corresponding to the input *key* and *type* was found.

**EINVAL**

The *key* and/or *type* inputs are invalid, or the context being returned failed validation.

**ENOMEM**

An attempt to allocate memory failed.

## Author

Eamon Walsh <[ewalsh@tycho.nsa.gov](mailto:ewalsh@tycho.nsa.gov)>

## See Also

**[selabel_open](https://linux.die.net/man/3/selabel_open)** (3), **[selabel_stats](https://linux.die.net/man/3/selabel_stats)** (3), **[selinux_set_callback](https://linux.die.net/man/3/selinux_set_callback)** (3), **[selinux](https://linux.die.net/man/8/selinux)** (8)

## Referenced By

**[selabel_db](https://linux.die.net/man/5/selabel_db)** (5), **[selabel_file](https://linux.die.net/man/5/selabel_file)** (5), **[selabel_media](https://linux.die.net/man/5/selabel_media)** (5), **[selabel_x](https://linux.die.net/man/5/selabel_x)** (5)