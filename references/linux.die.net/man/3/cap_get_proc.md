---
title: "cap_get_proc(3): capability change on processes - Linux man pagetemu"
source: "https://linux.die.net/man/3/cap_get_proc"
---

# cap_get_proc(3) - Linux man page

## Name

cap_get_proc, cap_set_proc, capgetp - capability manipulation on processes

## Synopsis

**#include <sys/capability.h>**

**cap_t cap_get_proc(void);**

**int cap_set_proc(cap_t** *cap_p* **);**

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**

**cap_t cap_get_pid(pid_t** *pid* **);**

Link with *-lcap* .

## Description

**cap_get_proc** () allocates a capability state in working storage, sets its state to that of the calling process, and returns a pointer to this newly created capability state. The caller should free any releasable memory, when the capability state in working storage is no longer required, by calling **cap_free** () with the *cap_t* as an argument.

**cap_set_proc** () sets the values for all capability flags for all capabilities to the capability state identified by *cap_p* . The new capability state of the process will be completely determined by the contents of *cap_p* upon successful return from this function. If any flag in *cap_p* is set for any capability not currently permitted for the calling process, the function will fail, and the capability state of the process will remain unchanged.

**cap_get_pid** () returns *cap_d* , see ***[cap_init](https://linux.die.net/man/3/cap_init)** (3)* , with the process capabilities of the process indicated by *pid* . This information can also be obtained from the */proc/<pid>/status* file.

## Return Value

The functions **cap_get_proc** () and **cap_get_pid** () return a non-NULL value on success, and NULL on failure.

The function **cap_set_proc** () return zero for success, and -1 on failure.

On failure, *errno* is set to **EINVAL** , **EPERM,** or **ENOMEM** .

## Conforming to

**cap_set_proc** () and **cap_get_proc** () are specified in the withdrawn POSIX.1e draft specification. **cap_get_pid** () is a Linux extension.

## Notes

The library also supports the deprecated functions:

**int capgetp(pid_t** *pid* **, cap_t** *cap_d* **);**

**int capsetp(pid_t** *pid* **, cap_t** *cap_d* **);**

**capgetp** () attempts to obtain the capabilities of some other process; storing the capabilities in a pre-allocated *cap_d* . *See* **cap_init** () for information on allocating an empty capability set. This function, **capgetp** (), is deprecated, you should use **cap_get_pid** ().

**capsetp** () attempts to set the capabilities of some other process(es), *pid* . If *pid* is positive it refers to a specific process; if it is zero, it refers to the current process; -1 refers to all processes other than the current process and process '1' (typically ***[init](https://linux.die.net/man/8/init)** (8)* ); other negative values refer to the *-pid* process group. In order to use this function, the kernel must support it and the current process must have **CAP_SETPCAP** raised in its Effective capability set. The capabilities set in the target process(es) are those contained in *cap_d* . Kernels that support filesystem capabilities redefine the semantics of **CAP_SETPCAP** and on such systems this function will always fail for any target not equal to the current process. **capsetp** () returns zero for success, and -1 on failure.

Where supported by the kernel, the function **capsetp** () should be used with care. It existed, primarily, to overcome an early lack of support for capabilities in the filesystems supported by Linux. Note that, by default, the only processes that have **CAP_SETPCAP** available to them are processes started as a kernel thread. (Typically this includes ***[init](https://linux.die.net/man/8/init)** (8)* , kflushd and kswapd). You will need to recompile the kernel to modify this default.

## Example

The code segment below raises the **CAP_FOWNER** and **CAP_SETFCAP** effective capabilities for the caller:

```
cap_t caps;
cap_value_t cap_list[2];
caps = cap_get_proc();
if (caps == NULL)
    /* handle error */;
cap_list[0] = CAP_FOWNER;
cap_list[1] = CAP_SETFCAP;
if (cap_set_flag(caps, CAP_EFFECTIVE, 2, cap_list, CAP_SET) == -1)
    /* handle error */;
if (cap_set_proc(caps) == -1)
    /* handle error */;
if (cap_free(caps) == -1)
    /* handle error */;
```

## See Also

***[libcap](https://linux.die.net/man/3/libcap)** (3)* , ***[cap_clear](https://linux.die.net/man/3/cap_clear)** (3)* , ***[cap_copy_ext](https://linux.die.net/man/3/cap_copy_ext)** (3)* , ***[cap_from_text](https://linux.die.net/man/3/cap_from_text)** (3)* , ***[cap_get_file](https://linux.die.net/man/3/cap_get_file)** (3)* , ***[cap_init](https://linux.die.net/man/3/cap_init)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Referenced By

**[cap_to_text](https://linux.die.net/man/3/cap_to_text)** (3), **[capset](https://linux.die.net/man/2/capset)** (2) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGJgMNVsrMDlxcaYG7H-E9s&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTJf_A88hvBieKb4M3YhX5lUG96-_ogQE0qszqT-YcdBUZt8WFbwUqTRadOqnksDYN_tzl-v2OioW3niWUypR4sKWsOKg)