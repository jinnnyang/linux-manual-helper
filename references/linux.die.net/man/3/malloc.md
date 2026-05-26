---
title: "malloc(3): allocate/free dynamic memory - Linux man page"
source: "https://linux.die.net/man/3/malloc"
---

# malloc(3) - Linux man page

## Name

malloc, free, calloc, realloc - allocate and free dynamic memory

## Synopsis

```
#include <stdlib.h>

void *malloc(size_t   size  );
void free(void   *ptr  );
void *calloc(size_t   nmemb  , size_t   size  );
void *realloc(void   *ptr  , size_t   size  );
```

## Description

The **malloc** () function allocates *size* bytes and returns a pointer to the allocated memory. *The memory is not initialized* . If *size* is 0, then **malloc** () returns either NULL, or a unique pointer value that can later be successfully passed to **free** ().

The **free** () function frees the memory space pointed to by *ptr* , which must have been returned by a previous call to **malloc** (), **calloc** () or **realloc** (). Otherwise, or if *free(ptr)* has already been called before, undefined behavior occurs. If *ptr* is NULL, no operation is performed.

The **calloc** () function allocates memory for an array of *nmemb* elements of *size* bytes each and returns a pointer to the allocated memory. The memory is set to zero. If *nmemb* or *size* is 0, then **calloc** () returns either NULL, or a unique pointer value that can later be successfully passed to **free** ().

The **realloc** () function changes the size of the memory block pointed to by *ptr* to *size* bytes. The contents will be unchanged in the range from the start of the region up to the minimum of the old and new sizes. If the new size is larger than the old size, the added memory will *not* be initialized. If *ptr* is NULL, then the call is equivalent to *malloc(size)* , for all values of *size* ; if *size* is equal to zero, and *ptr* is not NULL, then the call is equivalent to *free(ptr)* . Unless *ptr* is NULL, it must have been returned by an earlier call to **malloc** (), **calloc** () or **realloc** (). If the area pointed to was moved, a *free(ptr)* is done.

## Return Value

The **malloc** () and **calloc** () functions return a pointer to the allocated memory that is suitably aligned for any kind of variable. On error, these functions return NULL. NULL may also be returned by a successful call to **malloc** () with a *size* of zero, or by a successful call to **calloc** () with *nmemb* or *size* equal to zero.

The **free** () function returns no value.

The **realloc** () function returns a pointer to the newly allocated memory, which is suitably aligned for any kind of variable and may be different from *ptr* , or NULL if the request fails. If *size* was equal to 0, either NULL or a pointer suitable to be passed to **free** () is returned. If **realloc** () fails the original block is left untouched; it is not freed or moved.

## Conforming To

C89, C99.

## Notes

By default, Linux follows an optimistic memory allocation strategy. This means that when **malloc** () returns non-NULL there is no guarantee that the memory really is available. In case it turns out that the system is out of memory, one or more processes will be killed by the OOM killer. For more information, see the description of */proc/sys/vm/overcommit_memory* and */proc/sys/vm/oom_adj* in **[proc](https://linux.die.net/man/5/proc)** (5), and the Linux kernel source file *Documentation/vm/overcommit-accounting* .

Normally, **malloc** () allocates memory from the heap, and adjusts the size of the heap as required, using **[sbrk](https://linux.die.net/man/2/sbrk)** (2). When allocating blocks of memory larger than **MMAP_THRESHOLD** bytes, the glibc **malloc** () implementation allocates the memory as a private anonymous mapping using **[mmap](https://linux.die.net/man/2/mmap)** (2). **MMAP_THRESHOLD** is 128 kB by default, but is adjustable using **[mallopt](https://linux.die.net/man/3/mallopt)** (3). Allocations performed using **[mmap](https://linux.die.net/man/2/mmap)** (2) are unaffected by the **RLIMIT_DATA** resource limit (see **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2)).

To avoid corruption in multithreaded applications, mutexes are used internally to protect the memory-management data structures employed by these functions. In a multithreaded application in which threads simultaneously allocate and free memory, there could be contention for these mutexes. To scalably handle memory allocation in multithreaded applications, glibc creates additional *memory allocation arenas* if mutex contention is detected. Each arena is a large region of memory that is internally allocated by the system (using **[brk](https://linux.die.net/man/2/brk)** (2) or **[mmap](https://linux.die.net/man/2/mmap)** (2)), and managed with its own mutexes.

The UNIX 98 standard requires **malloc** (), **calloc** (), and **realloc** () to set *errno* to **ENOMEM** upon failure. Glibc assumes that this is done (and the glibc versions of these routines do this); if you use a private malloc implementation that does not set *errno* , then certain library routines may fail without having a reason in *errno* .

Crashes in **malloc** (), **calloc** (), **realloc** (), or **free** () are almost always related to heap corruption, such as overflowing an allocated chunk or freeing the same pointer twice.

Recent versions of Linux libc (later than 5.4.23) and glibc (2.x) include a **malloc** () implementation which is tunable via environment variables. For details, see **[mallopt](https://linux.die.net/man/3/mallopt)** (3).

## See Also

**[brk](https://linux.die.net/man/2/brk)** (2), **[mmap](https://linux.die.net/man/2/mmap)** (2), **[alloca](https://linux.die.net/man/3/alloca)** (3), **[malloc_get_state](https://linux.die.net/man/3/malloc_get_state)** (3), **[malloc_info](https://linux.die.net/man/3/malloc_info)** (3), **[malloc_trim](https://linux.die.net/man/3/malloc_trim)** (3), **[malloc_usable_size](https://linux.die.net/man/3/malloc_usable_size)** (3), **[mallopt](https://linux.die.net/man/3/mallopt)** (3), **[mcheck](https://linux.die.net/man/3/mcheck)** (3), **[mtrace](https://linux.die.net/man/3/mtrace)** (3), **[posix_memalign](https://linux.die.net/man/3/posix_memalign)** (3)

## Referenced By

**[all_hash](https://linux.die.net/man/3/all_hash)** (3), **[all_list](https://linux.die.net/man/3/all_list)** (3), **[all_queue](https://linux.die.net/man/3/all_queue)** (3), **[argz_add](https://linux.die.net/man/3/argz_add)** (3), **[asprintf](https://linux.die.net/man/3/asprintf)** (3), **[avc_init](https://linux.die.net/man/3/avc_init)** (3), **[backtrace](https://linux.die.net/man/3/backtrace)** (3), **[cdecl](https://linux.die.net/man/1/cdecl)** (1), **[cdt](https://linux.die.net/man/3/cdt)** (3), **[cfree](https://linux.die.net/man/3/cfree)** (3), **[cp_string_create](https://linux.die.net/man/3/cp_string_create)** (3), **[cp_string_cstrdup](https://linux.die.net/man/3/cp_string_cstrdup)** (3), **[cp_string_dup](https://linux.die.net/man/3/cp_string_dup)** (3), **[cpu_set](https://linux.die.net/man/3/cpu_set)** (3), **[csh](https://linux.die.net/man/1/csh)** (1), **[dbopen](https://linux.die.net/man/3/dbopen)** (3), **[diff](https://linux.die.net/man/3/diff)** (3), **[duma](https://linux.die.net/man/3/duma)** (3), **[end](https://linux.die.net/man/3/end)** (3), **[environ](https://linux.die.net/man/5/environ)** (5), **[environ](https://linux.die.net/man/7/environ)** (7), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_malloc](https://linux.die.net/man/3/explain_malloc)** (3), **[explain_malloc_or_die](https://linux.die.net/man/3/explain_malloc_or_die)** (3), **[explain_output](https://linux.die.net/man/3/explain_output)** (3), **[fgetln](https://linux.die.net/man/3/fgetln)** (3), **[fio](https://linux.die.net/man/1/fio)** (1), **[fmemopen](https://linux.die.net/man/3/fmemopen)** (3), **[fopen](https://linux.die.net/man/3/fopen)** (3), **[fseek](https://linux.die.net/man/3/fseek)** (3), **[fts](https://linux.die.net/man/3/fts)** (3), **[ftw](https://linux.die.net/man/3/ftw)** (3), **[gc](https://linux.die.net/man/3/gc)** (3), **[genders_index_attrvals](https://linux.die.net/man/3/genders_index_attrvals)** (3), **[genders_load_data](https://linux.die.net/man/3/genders_load_data)** (3), **[genders_nodelist_create](https://linux.die.net/man/3/genders_nodelist_create)** (3), **[genders_query](https://linux.die.net/man/3/genders_query)** (3), **[genders_testquery](https://linux.die.net/man/3/genders_testquery)** (3), **[getcwd](https://linux.die.net/man/2/getcwd)** (2), **[getifaddrs](https://linux.die.net/man/3/getifaddrs)** (3), **[getline](https://linux.die.net/man/3/getline)** (3), **[glob](https://linux.die.net/man/3/glob)** (3), **[hsearch](https://linux.die.net/man/3/hsearch)** (3), **[if_nameindex](https://linux.die.net/man/3/if_nameindex)** (3), **[im_add_eval_callback](https://linux.die.net/man/3/im_add_eval_callback)** (3), **[im_region_local](https://linux.die.net/man/3/im_region_local)** (3), **[lber-memory](https://linux.die.net/man/3/lber-memory)** (3), **[ldap_err2string](https://linux.die.net/man/3/ldap_err2string)** (3), **[ldap_memfree](https://linux.die.net/man/3/ldap_memfree)** (3), **[libefence](https://linux.die.net/man/3/libefence)** (3), **[lwres_context](https://linux.die.net/man/3/lwres_context)** (3), **[mallinfo](https://linux.die.net/man/3/mallinfo)** (3), **[malloc_hook](https://linux.die.net/man/3/malloc_hook)** (3), **[malloc_stats](https://linux.die.net/man/3/malloc_stats)** (3), **[memtester](https://linux.die.net/man/8/memtester)** (8), **[mhash](https://linux.die.net/man/3/mhash)** (3), **[mlockall](https://linux.die.net/man/2/mlockall)** (2), **[mpool](https://linux.die.net/man/3/mpool)** (3), **[mremap](https://linux.die.net/man/2/mremap)** (2), **[nodeupdown_get_up_nodes_list](https://linux.die.net/man/3/nodeupdown_get_up_nodes_list)** (3), **[nodeupdown_get_up_nodes_string](https://linux.die.net/man/3/nodeupdown_get_up_nodes_string)** (3), **[nodeupdown_is_node_up](https://linux.die.net/man/3/nodeupdown_is_node_up)** (3), **[nodeupdown_load_data](https://linux.die.net/man/3/nodeupdown_load_data)** (3), **[nodeupdown_nodelist_create](https://linux.die.net/man/3/nodeupdown_nodelist_create)** (3), **[numa](https://linux.die.net/man/3/numa)** (3), **[perldebguts](https://linux.die.net/man/1/perldebguts)** (1), **[perlipc](https://linux.die.net/man/1/perlipc)** (1), **[pmdafetch](https://linux.die.net/man/3/pmdafetch)** (3), **[pmdainstance](https://linux.die.net/man/3/pmdainstance)** (3), **[pmdatext](https://linux.die.net/man/3/pmdatext)** (3), **[pmfreeresult](https://linux.die.net/man/3/pmfreeresult)** (3), **[pth](https://linux.die.net/man/3/pth)** (3), **[pthread_setcanceltype](https://linux.die.net/man/3/pthread_setcanceltype)** (3), **[radixsort](https://linux.die.net/man/3/radixsort)** (3), **[readline](https://linux.die.net/man/3/readline)** (3), **[reallocf](https://linux.die.net/man/3/reallocf)** (3), **[realpath](https://linux.die.net/man/3/realpath)** (3), **[samefile](https://linux.die.net/man/1/samefile)** (1), **[scandir](https://linux.die.net/man/3/scandir)** (3), **[setbuf](https://linux.die.net/man/3/setbuf)** (3), **[setmode](https://linux.die.net/man/3/setmode)** (3), **[sphere_i](https://linux.die.net/man/3/sphere_i)** (3), **[strndup](https://linux.die.net/man/3/strndup)** (3), **[talloc](https://linux.die.net/man/3/talloc)** (3), **[tempnam](https://linux.die.net/man/3/tempnam)** (3), **[tst](https://linux.die.net/man/3/tst)** (3), **[varnishd](https://linux.die.net/man/1/varnishd)** (1), **[wcsdup](https://linux.die.net/man/3/wcsdup)** (3), **[wnsearch](https://linux.die.net/man/3/wnsearch)** (3), **[zzip_disk_open](https://linux.die.net/man/3/zzip_disk_open)** (3)