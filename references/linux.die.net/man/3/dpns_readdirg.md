---
title: dpns_readdirg(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/dpns_readdirg"
---

# dpns_readdirg(3) - Linux man page

## Name

dpns_readdir - read DPNS directory opened by **dpns_opendir** in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**struct dpns_direnstatg *dpns_readdir (dpns_DIR *** *dirp* **)**

## Description

**dpns_readdir** reads the DPNS directory opened by **dpns_opendir** in the name server. This routine returns a pointer to a structure containing the current directory entry including the GUID associated.

```
struct dpns_direnstatg {
    u_signed64    fileid;
    char        guid[CA_MAXGUIDLEN+1];
    mode_t        filemode;
    int        nlink;        /* number of files in a directory */
    uid_t        uid;
    gid_t        gid;
    u_signed64    filesize;
    time_t        atime;        /* last access to file */
    time_t        mtime;        /* last file modification */
    time_t        ctime;        /* last metadata modification */
    short        fileclass;    /* not used */
    char        status;        /* ' ' --> online, 'm' --> migrated */
    char        csumtype[3];    /* "CS", "AD" or "MD" */
    char        csumvalue[33];
    unsigned short    d_reclen;    /* length of this entry */
    char        d_name[1];    /* basename in variable length */
};
```

**dpns_readdir** caches a variable number of such entries, depending on the filename size, to minimize the number of requests to the name server.

*dirp*
: specifies the pointer value returned by **dpns_opendir** .

## Return Value

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECBc9m2oWI6tfD8bEpVvogw&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRy-B7NHKVmjsAqL4LqHXf8tgdtnDNnIbK9JBlkYmYpIsWYO5DxTHMujvKyP8CtLkdpcJ763Jfj-Cc2n__SxbElM1LP8w) This routine returns a pointer to a structure containing the current directory entry if the operation was successful or NULL if the end of the directory was reached or if the operation failed. When the end of the directory is encountered, serrno is not changed. If the operation failed, **serrno** is set appropriately.

As dpns_readdir returns a null pointer both at the end of the directory and on error, an application wishing to check for error situations should set **serrno** to 0, then call dpns_readdir, then check **serrno** and if it is non-zero, assume an error has occurred.

## Errors

**EBADF**
: File descriptor in DIR structure is invalid.

**EFAULT**
: *dirp* is a NULL pointer.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## See Also

*****[dpns_closedir](https://linux.die.net/man/3/dpns_closedir)** (3)*** , *****[dpns_opendir](https://linux.die.net/man/3/dpns_opendir)** (3)*** , *****[dpns_rewinddir](https://linux.die.net/man/3/dpns_rewinddir)** (3)***

## Author

**LCG Grid Deployment** Team