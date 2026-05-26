---
title: alphasort(3) - Linux man page
source: "https://linux.die.net/man/3/alphasort"
---

# alphasort(3) - Linux man page

## Name

scandir, alphasort, versionsort - scan a directory for matching entries

## Synopsis

```
#include <dirent.h>

int scandir(const char *  dirp  , struct dirent ***  namelist  ,
       int (*  filter  )(const struct dirent *),
       int (*  compar  )(const struct dirent **, const struct dirent **));

int alphasort(const void *  a  , const void *  b  );

int versionsort(const void *  a  , const void *  b  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**scandir** (), **alphasort** (): _BSD_SOURCE || _SVID_SOURCE **  
versionsort** (): _GNU_SOURCE

## Description

The **scandir** () function scans the directory *dirp* , calling *filter* () on each directory entry. Entries for which *filter* () returns nonzero are stored in strings allocated via **[malloc](https://linux.die.net/man/3/malloc)** (3), sorted using **[qsort](https://linux.die.net/man/3/qsort)** (3) with the comparison function *compar* (), and collected in array *namelist* which is allocated via **[malloc](https://linux.die.net/man/3/malloc)** (3). If *filter* is NULL, all entries are selected.

The **alphasort** () and **versionsort** () functions can be used as the comparison function *compar* (). The former sorts directory entries using **[strcoll](https://linux.die.net/man/3/strcoll)** (3), the latter using **[strverscmp](https://linux.die.net/man/3/strverscmp)** (3) on the strings *(*a)->d_name* and *(*b)->d_name* .

## Return Value

The **scandir** () function returns the number of directory entries selected or -1 if an error occurs.

The **alphasort** () and **versionsort** () functions return an integer less than, equal to, or greater than zero if the first argument is considered to be respectively less than, equal to, or greater than the second.

## Errors

**ENOENT**

The path in *dirp* does not exist.

**ENOMEM**

Insufficient memory to complete the operation.
**ENOTDIR**
: The path in *dirp* is not a directory.

## Versions

**versionsort** () was added to glibc in version 2.1.

## Conforming To

**alphasort** () and **scandir** () are specified in POSIX.1-2008, and are widely available. **versionsort** () is a GNU extension.

The functions **scandir** () and **alphasort** () are from 4.3BSD, and have been available under Linux since libc4. Libc4 and libc5 use the more precise prototype

```
int alphasort(const struct dirent ** a,
              const struct dirent **b);
```

but glibc 2.0 returns to the imprecise BSD prototype.

The function **versionsort** () is a GNU extension, available since glibc 2.1.

Since glibc 2.1, **alphasort** () calls **[strcoll](https://linux.die.net/man/3/strcoll)** (3); earlier it used **[strcmp](https://linux.die.net/man/3/strcmp)** (3).

## Example

```
#define _SVID_SOURCE
/* print files in current directory in reverse order */
#include <dirent.h>

int
main(void)
{
    struct dirent **namelist;
    int n;

   n = scandir(".", &namelist, NULL, alphasort);
    if (n < 0)
        perror("scandir");
    else {
        while (n--) {
            printf("%s\n", namelist[n]->d_name);
            free(namelist[n]);
        }
        free(namelist);
    }
}
```

## See Also

**[closedir](https://linux.die.net/man/3/closedir)** (3), **[fnmatch](https://linux.die.net/man/3/fnmatch)** (3), **[opendir](https://linux.die.net/man/3/opendir)** (3), **[readdir](https://linux.die.net/man/3/readdir)** (3), **[rewinddir](https://linux.die.net/man/3/rewinddir)** (3), **[scandirat](https://linux.die.net/man/3/scandirat)** (3), **[seekdir](https://linux.die.net/man/3/seekdir)** (3), **[strcmp](https://linux.die.net/man/3/strcmp)** (3), **[strcoll](https://linux.die.net/man/3/strcoll)** (3), **[strverscmp](https://linux.die.net/man/3/strverscmp)** (3), **[telldir](https://linux.die.net/man/3/telldir)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWDo6r-2qn7tidc5c8PD0T6oihhYbvUFIsI1AJumMleKtSgU6Y3qUbvvtdvaehkJnLbMTdIUN08duRsCyPRSQoUqGdf34JtPecfl1mCHSIJOWhBkKkYXzWsQfFTVA8DvWLE3wv7d45D3C5TIiRZ3E9mxeep8n9QJHWUmBdbykkkKFBVYBZHNkXUiPibKbc-ALQq6DRpfGKJnY6N84lkFiiF8ZQ_QaktLQlZtwor4ieNU_Jtimi0i4-2s1NG3-TjRxqufACcbaD5ba519MpTFHITSv67BygZ5xv-NQDBUQTZFG2UfnfQrvaWc29tOP757e44NiWMMelW2eJCFE4hsRQy8BO2A0JKzHWcqmRYr6V5lQYWm5EZAxg6fSwUdiMV9BIqnQLJWsqDRiaXLqpWt_iFERpQr_Esi2auw9AIz848aJO74xl3w8uePssJQBF7gvOg2xvsq35-_XXbYFTf2Q8bAZHkfjJ_-5AjI4oPcb_uro1XDGbTAYLSO73QkojA-0y6fO78jM0Ce-JG0LCl7kSLQaFvWtDTOswvlSdK3puawqXJzG7WVs3FDBVTfZoxOBuFPu0LrYxtUg2nKqM6dTpZnMYa8Xy3Jbw09XydcTrYZRQUriOWvYWerSMcBcLUlEx3hPINjFErP5Z2KPj5KFDSx2b3bEcV12DdE8oIhWsnxhVlkz1upfQW0wZvt8skJvtsGOupH8G9Fb-Gy2Z6k59_R2rSG-ZYaOFmbhXbSQ2nGCLXkoThnBIcbywxeudvr9BrDsHW1VdB5sTXgWSg5YIxyHeF9ckWN3tfIdE7uyRYagUKfDv_kX2ifAkW2WDCTjM782Cs0GvfFS9vcEESLoJuUsxazJ9bjOruTYL2jEP82a-u9c71SHgf7_I1sbhDVU2dJRGc7qBUzSBF5x7HkicTarDy1_xcLsfyxDabwAnrpBfBUWrhuMJ4F-bsmS1ZRlFLuSCkEXPNs23enf1M72deg97sHAjKF4FKGqDKWWwdWNtZSS7WumWdlBIHzZQtcSNuopAAUVRJ_GkDP8PGIKB8ij-RiC_S8ct1q8XzCUWKhbgxHrzsvOItX-cnyBvJkmxEcP7-yx-t-wOaNbFVPeOS6kTmKwnbnQax79eagPT6Ospvr7te98vqSAM0mp4yFEKAIpgHx9mJTleUMnKqW8xE4QQ9d3aDCyIrL34nqKITzGYqqDXzfvnioeCvF4cbULDOcnWPqpNxBb7D5W-DrFLyClaLKJvbIJ5KVXPg44_NFav6W_fRGOB9JYjgpQbhFvrmvX3kBzyl1BW-x12ggtwI0YXeVY7w-6P8aAvURe89WmxLgTHDLm6K-GMnLsfBSfahgT1ZTJkkZGBVFzf3gB-e-QrKu13yoZtGbbZE7kbXYKli99K5s3mm4eiOV--FyfX2BvrPB4HGQhEmDvSo3o8y_FRbtce6ZxbdOSLaPGJo5dAqOUDs-ve5LPv4uKyNLqvmeBB0hEErrFeG6LPSLk61_5OlI4E9BzuES0m_xN0vuWguvdZN8orqK3G-mjm_o0odQW5E_e8cBLICJpsapw_FWw5byQKStLYZNyws0joC1OuuOvdZ5E3Kr58ocWcpp7Wa2txgp-Cjt0Wu24yZCIDAGwXC0P-s4CtRHKmMuLAEtQwcAPaZzhQF0pPHDXRAJuvbnr93M2zrzOxnIHkYdiZJ6hprqA4eO1vhhh4-Jl46d-iuYyVVl-c1DZjbeKSZj4_2_BoPEtzuoSWCbRfclJBEcuE7BOiGS06BRDrmCtmLAXMvdtFL-axqXo-7OrJ0iyBnlDnTiB86tgVbhr-hvcTZqgQCBncxPmLRzPmMHzhGsqFOP9CAzgosbEkOb5tfSPnIdM4c1RQwxlsVZE7bbwbabtE1lkY4ODYmlYaHu593TE91JT9wM3R_oZBtKXYATZTmBBMwlfaGOKbXsKTtTlZWMjCz0ZCGZjoKcbIvtrYY5MgCBlYzYbDksvPBgMRaxboRFsxiRA-8AeBe9ehNOwYsrtcKDzFeZzbzGArRyNIqZ4ff7I3g66jgSqK5pcfOmZSqrB1nu-nQLwJwB50FAQym2TVAI54F3gQhG2GLCVX3m2eoP99hi48uiqY02vs07w9BGmkF319dGTJd85DgRvYwqPItesb7lPnWkToQ1me5YKuxoe6MOMNiXS_5GivWoYjyNDtWaRRz3S3IiEXhFFXc6DEkryTY9d58XXE3N-xds_3sRmpyV4s7gSzHVpq_KzPAHsPxPhqU2Vaudf9rsMAsJCIDRnY_4QrVMExRPzdvf-fLdhByp4lPdxX7tO8AJ-X7Ww2Rswc5KoRk03Qf9pWpUKe6etveb8tRi7oZT6Z-pnpSLq1MYMjMDGChY2zcgZZf9eMbcIyhNKfQdeMVtdDkmu_gcaosdoai5j_LkOLBsqRI6A4NtA2g6yK7r9zzpGabQ9a4TXBhqT8Zhg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT9626gzW8qjzg63J1SlG9nXGqJmAlvu7ACYWSpfhl8G--ozVebz0FCyIeF7JKo9MK4aab2kYhtHDhqARorgo--r-pmyg)