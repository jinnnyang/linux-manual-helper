---
title: "confdb_overview(8): Confdb Library Overview - Linux man page"
source: "https://linux.die.net/man/8/confdb_overview"
---

# confdb_overview(8) - Linux man page

## Name

confdb_overview - Confdb Library Overview

## Overview

The CONFDB library is delivered with the corosync project. This library is used to examine manipulate the configuration database used by corosync.

The library provides a mechanism to:

* Create new objects

* Create new key/value pairs within those objects

* Remove existing keys

* Remove an existing object and all it sub-objects and keys

* Read keys and values

* Iterate keys within an object

* Iterate subobjects within a parent object

* Find a named object

Description of most keys created by corosync itself can be found in confdb_keys (8).

## Bugs

This software is not yet production, so there may still be some bugs.

## See Also

**[confdb_initialize](https://linux.die.net/man/3/confdb_initialize)** (3), **[confdb_finalize](https://linux.die.net/man/3/confdb_finalize)** (3), **[confdb_fd_get](https://linux.die.net/man/3/confdb_fd_get)** (3), **[confdb_dispatch](https://linux.die.net/man/3/confdb_dispatch)** (3), **[confdb_object_create](https://linux.die.net/man/3/confdb_object_create)** (3), **[confdb_object_destroy](https://linux.die.net/man/3/confdb_object_destroy)** (3), **[confdb_object_parent_get](https://linux.die.net/man/3/confdb_object_parent_get)** (3), **[confdb_key_create](https://linux.die.net/man/3/confdb_key_create)** (3), **[confdb_key_delete](https://linux.die.net/man/3/confdb_key_delete)** (3), **[confdb_key_get](https://linux.die.net/man/3/confdb_key_get)** (3), **[confdb_key_replace](https://linux.die.net/man/3/confdb_key_replace)** (3), **[confdb_object_find_start](https://linux.die.net/man/3/confdb_object_find_start)** (3), **[confdb_object_find](https://linux.die.net/man/3/confdb_object_find)** (3), **[confdb_object_iter_start](https://linux.die.net/man/3/confdb_object_iter_start)** (3), **[confdb_object_iter](https://linux.die.net/man/3/confdb_object_iter)** (3), **[confdb_key_iter_start](https://linux.die.net/man/3/confdb_key_iter_start)** (3), **[confdb_key_iter](https://linux.die.net/man/3/confdb_key_iter)** (3), **[confdb_keys](https://linux.die.net/man/8/confdb_keys)** (8)

## Referenced By

**[confdb_context_get](https://linux.die.net/man/3/confdb_context_get)** (3), **[confdb_context_set](https://linux.die.net/man/3/confdb_context_set)** (3), **[corosync](https://linux.die.net/man/8/corosync)** (8)