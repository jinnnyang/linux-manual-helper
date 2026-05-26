---
title: "chmod(3): change mode of file - Linux man page"
source: "https://linux.die.net/man/3/chmod"
---

# chmod(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

chmod - change mode of a file

## Synopsis

**#include <[sys/stat.h](https://linux.die.net/include/sys/stat.h)>  
**

int chmod(const char * *path* **, mode_t** *mode* **);  
**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cp9uQghUCap6JHvaYjeYPzqeGgA_ThYWEhwHyxIib2RUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE2AFP0Ph_yMTBnzYP1z1u7q6QxiZsO1sFbEBHnAxdUsom2bRt4D5q1NwAVfS_DZIgwEfB4ITI1QTfdxIFKHHO_ax-4hb2IVSVoFEGcQ141czlmixASIVP1DAFU3yKPhmIgqQYh7XWW24EqWBeuPc5bpjTpl_yatIFzafowEwdsS6Jq2lVc2s6XuoRYpAU-IIChLHUpJyPSHjbouUItW4VyYjyvW5Dvfa4oS0oyDyvAKtSk9p49e5bugVMr2xPzvKQKzEIV4k0HibXNmRi1r1USDupnBeiQgRL_mLABLTy5pbZBYgF9KL90VegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliiutnl5LGUA7EJVynMlZ205oiACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwix19nl5LGUAxV2TMMGHc6TAfDwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAYD7sQBIKMTg2Mjc3OTY0MhgBshgJEgKLTxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIntLZ5eSxlAMVdkzDBh3OkwHwEAEYASAAEgL45PD_BwE&num=1&cid=CAQS0gEABaugfTrpKAVdUbItNzKuIhaUMwNq4FN1YSt5Z2ilCs0M_Py-iC3ZKDEArVfOpNni3WzgXBpblZ7s3By9rjvRddBIpdpw_X-xixdJ8HDIle4c_W7vi7XdUhduMrBcTabhYzIN_Qe4P5sbkVP-VMvZ6-i9VztX0sMrtpverudhuwg1eOs_0c-PTrMzDAbUugvUGnUZunNrq-f0ySbEnVqZNYuMWXbJoN9pR0rz9Ig_rmsVlm43wmy5j7OI53iqUKl1zI7GlIG9J2XOlYv6T4uNCYQYAQ&sig=AOD64_3b2W8Ic6-1PtjzZs4Vxl7vt-Wmnw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737270580%26utm_campaign%3D23525806452%26utm_content%3D803370286792%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23525806452%26gclid%3DEAIaIQobChMIntLZ5eSxlAMVdkzDBh3OkwHwEAEYASAAEgL45PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVwpQDKecrr98A6oP71eO_DZ6WW3GCQ1hYN3OunKGgI6rxgI0CfzJ34Of1RP2Ziq2YiSDhWHVCiKBzIp6WGjhrUDC2M6huJ9fjxJsiFZl-LpL4vFDUwxi8xoxpiWZj6Foc1eic-hDebHYVPEV1JRKbDyoNfYHum8rjUr_N7hafmCJD1zt9S06jw6WCqt-LJcyjB3OJPvziqktNInS49lqYpQ1d1QiaLT0PCgS4yN-0oeFsjTVOdCHPwvXYwt9giToDIZfdWDFw3T6gNUGg1-Mx1xVJlb_8M8KCkXVl72pTHKyf8NGfBUj5dpfRXO2bCniQ1SCUp0yJDIiljtuZ3eI6UcFUM98fn2IQzBT39ha5Z4MzPHIUuzYlIWoZPFBew_7zH97bXots95VuP0-azzsfkelwMDOGTeUtB1rUGGC5-jKxYiaoCt_6xoOESh2krfzefsFUoDHdyuYAt7JPIBe4upscx74SulercJH85hPCd-tZo6gaqBa1JDEHL4ZuRjff4wUDCMqN5nFD1UNfqpclmCi99SopOmY4m3Pf64DWcgt1-LbVmCGOCWrEBvkDfuDlw4D2aB9YK49XbtheLpEARWz1AfH7xe_2Qqf55aaCT-fgg0SkDYwKFHwa-8f-tdAZRvc8Y5R20vxjmK7IYCAKLSq4ID-dbrHmBcM7qkzfzVdTwIyIUYtxV3xQo9XQw2Gcjm33uRBySn9nDN9fyCuY-48kj5lYb_yWDyQJx9U80mpCDgz4lhzBqQqpWVOdAxtqza_GtuR1UHFG0xoMpBJavX5BKQpUk29_u3RsCBfxeKMxt8rJqaMXtb4rIcOP4U4u0Po18OQ38M3gmu4rE2eVOP5TSuQOoZg01aMJF448xwejgx8ZYRmQW59ye5mPC_eqVMjntsoURZJOQBKYcIrejyeZakDqG506dQUjLmd9ItKqrYOvXjFUJ71FurK3Js4yAPUbXjQGsRt7DE1m7VioZkBRepaxC0ZIf84j8u1GwsVa3H7Ch4bbM4-OLtRfBv6wcq6u_204a7eW72zRV_7aUyYL6u5mZIGZiYmAKnAwqIGlzLOc3oX0GEVs3F4o8kaOLeFe1JgZ8EzrsEFJ5Grl0W7ipJQw3EM14xJwKv7Y5f7K7OLrp4-7e8r8sNoE1jWF2tF0AKQPB5EIgUk5XS7nyfMq6GbXsyN6wtKmHi0M5eGQOQgryTe3JES_94VSfAxOH6EfgOpewmrdIOOngmD7htAsOwMYvB74nq8OD-EMM2Jsubig0cWmdnnoYkwcP8dCpOO3CcgbJ7XjwMKD-X4XlsTqTSD801tj5jHNZ65K-yBSWRDAV5BzBA1bjVx47yG1xffhHCL7mw1qhiXeyLDdvqTU8XgtEaQTR26gTw-k-cx3D-IehEdVJKphVs7rC4je6UH3jZzoL5OWh_IkVOVpdNA0SsDWO8uBLOQw9yZpzcb7DVbAwZWqFMA7KcPAwbTsELKY3xp38hz5KgBd2Jea3vhSP8uYo0-A_OyFznUemspMuBARrzDEPjqH_0MFNaBPQefGDh9Qf0xlX21iUvf0KKLpLHoQ1roCdJYdqUzicTXO3jAYN5lB5XK-7vnI6ojnNMWoB6uqepXiUVyPvDFNyH921xEyUuq_wRtsVFq4lscOe7XEUuzGB2y3e1KKtLO_S_oRKdEZ91YxZ6trX51jb1TmxL0oQZhnZC549P3X119s4DMmaKnrYs5kk_A9hswXfzphPuR1iJELqQoLcjAnXLySux2Onc-rbAXML3BA22hFDZIlloK20VRLnpFg0DGL60y_jMLac7kXWQzPT8Y2AHw7iAUZRSNMlkMQz7PnLNv0Y4KOWA0DS_EJnsUGl57nlg3bkTrN5uo1VfVkwcneGQt0XRWBVxPb4eFMHLtWtl7t2CHebLOsgVSxoQrPhhcI73O6V2cDYkD3nxWEYCBEK0S-Ea47VJusygouuY_0UmoJQCckFYCVbW67casVOATjXybtZ8ludUJc68p1Ymsoynvcv8_hVyP579tK0y2rN9al2S9cyIfQBvrH4o-gIGopSqYlxifmZScsvbarSO4xeooeil4vQY0imxMg6itM3aqpBPKQ3PS6qO8t08vmPwhD9uJDfenjRTs4BFtuGbUmdfmfxXgNVNgyzt_WoIHZgkmEFX0Hoevu54CRoA8Tdfk9PwShu2ZkTYDHsrLfIQIHTH4IXD67p81MN5T1FdG3qny7oCwTbngKz2NyvjulfCVULXiAMW5FEDNNvf40qA9BVml5ru-YHS5cOO4__V9ZumkXN6OvkZMWhaMV3UQf6L_nPzWf8icCVcJlcNFPL8hC6mdE0iVliXQyCVFy_hdywPbJSb6A8niwzRpBB6Kq8x8MFRg&opi=122715837)

The *chmod* () function shall change S_ISUID, S_ISGID, S_ISVTX, and the file permission bits of the file named by the pathname pointed to by the *path* argument to the corresponding bits in the *mode* argument. The application shall ensure that the effective user ID of the process matches the owner of the file or the process has appropriate privileges in order to do this.

S_ISUID, S_ISGID, S_ISVTX, and the file permission bits are described in *<[sys/stat.h](https://linux.die.net/include/sys/stat.h)>* .

If the calling process does not have appropriate privileges, and if the group ID of the file does not match the effective group ID or one of the supplementary group IDs and if the file is a regular file, bit S_ISGID (set-group-ID on execution) in the file's mode shall be cleared upon successful return from *chmod* ().

Additional implementation-defined restrictions may cause the S_ISUID and S_ISGID bits in *mode* to be ignored.

The effect on file descriptors for files open at the time of a call to *chmod* () is implementation-defined.

Upon successful completion, *chmod* () shall mark for update the *st_ctime* field of the file.

## Return Value

Upon successful completion, 0 shall be returned; otherwise, -1 shall be returned and *errno* set to indicate the error. If -1 is returned, no change to the file mode occurs.

## Errors

The *chmod* () function shall fail if:

**EACCES**
: Search permission is denied on a component of the path prefix.

**ELOOP**
: A loop exists in symbolic links encountered during resolution of the *path* argument.

**ENAMETOOLONG**
: The length of the *path* argument exceeds {PATH_MAX} or a pathname component is longer than {NAME_MAX}.

**ENOTDIR**
: A component of the path prefix is not a directory.

**ENOENT**
: A component of *path* does not name an existing file or *path* is an empty string.

**EPERM**
: The effective user ID does not match the owner of the file and the process does not have appropriate privileges.

**EROFS**
: The named file resides on a read-only file system.

The *chmod* () function may fail if:

**EINTR**
: A signal was caught during execution of the function.

**EINVAL**
: The value of the *mode* argument is invalid.

**ELOOP**
: More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the *path* argument.

**ENAMETOOLONG**
: As a result of encountering a symbolic link in resolution of the *path* argument, the length of the substituted pathname strings exceeded {PATH_MAX}.

*The following sections are informative.*

## Examples

### Setting Read Permissions for User, Group, and Others

The following example sets read permissions for the owner, group, and others.

> ```
> #include <sys/stat.h>
> 
> const char *path;
> ...
> chmod(path, S_IRUSR|S_IRGRP|S_IROTH);
> ```

### Setting Read, Write, and Execute Permissions for the Owner Only

The following example sets read, write, and execute permissions for the owner, and no permissions for group and others.

> ```
> #include <sys/stat.h>
> 
> const char *path;
> ...
> chmod(path, S_IRWXU);
> ```

### Setting Different Permissions for Owner, Group, and Other

The following example sets owner permissions for CHANGEFILE to read, write, and execute, group permissions to read and execute, and other permissions to read.

> ```
> #include <sys/stat.h>
> 
> #define CHANGEFILE "/etc/myfile"
> ...
> chmod(CHANGEFILE, S_IRWXU|S_IRGRP|S_IXGRP|S_IROTH);
> ```

### Setting and Checking File Permissions

The following example sets the file permission bits for a file named **/home/cnd/mod1** , then calls the *stat* () function to verify the permissions.

> ```
> #include <sys/types.h>
> #include <sys/stat.h>
> 
> int status;
> struct stat buffer
> ...
> chmod("home/cnd/mod1", S_IRWXU|S_IRWXG|S_IROTH|S_IWOTH);
> status = stat("home/cnd/mod1", &buffer;);
> ```

## Application Usage

In order to ensure that the S_ISUID and S_ISGID bits are set, an application requiring this should use *stat* () after a successful *chmod* () to verify this.

Any file descriptors currently open by any process on the file could possibly become invalid if the mode of the file is changed to a value which would deny access to that process. One situation where this could occur is on a stateless file system. This behavior will not occur in a conforming environment.

## Rationale

This volume of IEEE Std 1003.1-2001 specifies that the S_ISGID bit is cleared by *chmod* () on a regular file under certain conditions. This is specified on the assumption that regular files may be executed, and the system should prevent users from making executable *setgid* () files perform with privileges that the caller does not have. On implementations that support execution of other file types, the S_ISGID bit should be cleared for those file types under the same circumstances.

Implementations that use the S_ISUID bit to indicate some other function (for example, mandatory record locking) on non-executable files need not clear this bit on writing. They should clear the bit for executable files and any other cases where the bit grants special powers to processes that change the file contents. Similar comments apply to the S_ISGID bit.

## Future Directions

None.

## See Also

*chown* (), *mkdir* (), *mkfifo* (), *open* (), *stat* (), *statvfs* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[sys/stat.h](https://linux.die.net/include/sys/stat.h)>* , *<[sys/types.h](https://linux.die.net/include/sys/types.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .