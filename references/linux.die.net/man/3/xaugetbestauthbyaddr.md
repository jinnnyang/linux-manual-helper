---
title: xaugetbestauthbyaddr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xaugetbestauthbyaddr"
---

# xaugetbestauthbyaddr(3) - Linux man page

## Name

Xau library: XauFileName, XauReadAuth, XauLockAuth, XauUnlockAuth, XauWriteAuth, XauDisposeAuth, XauGetAuthByAddr, XauGetBestAuthByAddr - X authority database routines

## Synopsis

**#include <X11/Xauth.h>**

```
typedef struct xauth {
    unsigned short    family;
    unsigned short    address_length;
    char    *address;
    unsigned short    number_length;
    char    *number;
    unsigned short    name_length;
    char    *name;
    unsigned short    data_length;
    char    *data;
} Xauth;

char *XauFileName (void); Xauth *XauReadAuth (FILE *auth_file); int XauWriteAuth
(FILE *auth_file, Xauth *auth); Xauth *XauGetAuthByAddr (unsigned short
family, unsigned shortaddress_length, const char *address, unsigned shortnumber_length,
const char *number, unsigned shortname_length, const char *name);Xauth
*XauGetBestAuthByAddr (unsigned short family, unsigned shortaddress_length,
const char *address, unsigned shortnumber_length, const char *number, int
types_length,char **types, const int *type_lengths); int XauLockAuth (const
char *file_name, int retries, inttimeout, long dead); int XauUnlockAuth
(const char *file_name); int XauDisposeAuth (Xauth *auth); Description
XauFileName
generates the default authorization file name by first checking the XAUTHORITY
environment variable if set, else it returns $HOME/.Xauthority.  This name
is statically allocated and should not be freed. XauReadAuth reads the next
entry from auth_file.  The entry is not statically allocated and should
be freed by calling XauDisposeAuth.
XauWriteAuth writes an authorization
entry to auth_file.  It returns 1 on success, 0 on failure.
XauGetAuthByAddr
searches for an entry which matches the given network address/display number
pair.  The entry is not statically allocated and should be freed by calling
XauDisposeAuth.
XauGetBestAuthByAddr is similar to XauGetAuthByAddr, except
that a list of acceptable authentication methods is specified.  Xau will
choose the file entry which matches the earliest entry in this list (e.g.,
the most secure authentication method).  The types argument is an array
of strings, one string for each authentication method.  types_length specifies
how many elements are in the types array. types_lengths is an array of integers
representing the length of each string.
XauLockAuth does the work necessary
to synchronously update an authorization file.  First it makes two file
names, one with ''-c'' appended to file_name, the other with ''-l'' appended.  If
the ''-c'' file already exists and is more than dead seconds old, XauLockAuth
removes it and the associated ''-l'' file.  To prevent possible synchronization
troubles with NFS, a dead value of zero forces the files to be removed.
 XauLockAuth makes retries attempts to create and link the file names,
pausing timeout seconds between each attempt.  XauLockAuth returns a collection
of values depending on the results:
    LOCK_ERROR    A system error occurred, either a file_name
        which is too long, or an unexpected failure from
        a system call.  errno may prove useful.
    LOCK_TIMEOUT    retries attempts failed
    LOCK_SUCCESS    The lock succeeded.
```

**XauUnlockAuth** undoes the work of *XauLockAuth* by unlinking both the ''-c'' and ''-l'' file names.

**XauDisposeAuth** frees storage allocated to hold an authorization entry.

## See Also

***[xauth](https://linux.die.net/man/1/xauth)** (1)* , ***[xdm](https://linux.die.net/man/1/xdm)** (1)*

## Author

Keith Packard, MIT X Consortium '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELkMagop7H-y3aG6_9nckw8&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTEWR8G-FZBEE6R1ZGoBrtpiXbUDJG6Iq2QjahsBck7kaNNVb4pr5QnadCF6voIYoLWIGsM1JzeAExqKlcAI7GmeYtJuQ)