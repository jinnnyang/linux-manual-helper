---
title: fontcachegetcachesettings(3) - Linux man page
source: "https://linux.die.net/man/3/fontcachegetcachesettings"
---

# fontcachegetcachesettings(3) - Linux man page

## Name

Xfontcache - X-TrueType font cache extension client library

## Synopsis

**#include <X11/extension/FontCache.h>**

```
typedef struct {
    long    himark;
    long    lowmark;
    long    balance;
} FontCacheSettings, *FontCacheSettingsPtr;
struct cacheinfo {
    long    hits;
    long    misshits;
    long    purged;
    long    usage;
};
typedef struct {
    long    purge_runs;
    long    purge_stat;
    long    balance;
    struct cacheinfo    f;
    struct cacheinfo    v;
} FontCacheStatistics, *FontCacheStatisticsPtr;
```

Bool FontCacheQueryExtension(Display * *dpy* ,
: int * *event_basep* , int * *error_basep* );

Status FontCacheQueryVersion(Display * *dpy* , int * *major_versionp* ,
: int * *minor_versionp* );

Status FontCacheGetCacheSettings(Display * *dpy* ,
: FontCacheSettings * *cache info* );

Status FontCacheChangeCacheSettings(Display * *dpy* ,
: FontCacheSettings * *cache info* );

Status FontCacheGetCacheStatistics(Display * *dpy* ,
: FontCacheStatistics * *cache statistics info* );

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXNlvWeXMVCk9I-bZrmlFnF0RJeCDhPm9wj2NDPy2m8sFaX_EopKN-Wg5qgyxOfo4ClaZjMDYEYwe-9YesrfK91-6FASGftVhPQtJ3M0PkaVLjZ4GQl1F9bYpjgzad5_BxTtwlk0OTckbQmPUiImO4HB8TgwtrwbrKJEiBVLbDBPYiLX-Agpk55AhVXso6Nt9w9vRjWFHd7s3Gdc_1eVry1JVL22nlD12AwT6Dp5J8QmMIlvUv5Ei17HsKkhMdKImA-LQq5O2uSLfaTnfd2y14IwGr9Ig5WjFeq383pzg8YlSQckzJYTHpzmViDusqKfKUp5JUXihgR00_xikKknxJzYJUWcJwcLt9u2gdJutVIGjlQ6_xax40CdUtCfEAkEbtA_Dar0H7vsY75VIKOA1dChKFM9WDDnLgazHKIeZ3dzsowJor7rquGekQQjgFhMG5BVqqf3Dfhp59lfxxUn-s6rG_Qyu5f3j73BXEHXK8ds6NdlKagDaVtyNpmiiMMztNmBFVGp-2B63jmxSgDArzvnx6-qJGArgXSuvqPcrQidEjWSAKt5xOI824aqzqGNdqU-dM0XWFEsJrcZD5XoWXGgrHxVvtEnpREaom_-13TlnyFVscW0ONs2ZjhkyTSdpvfonZshtefb0ab_wzYSxApnyDN6QTcfrbpZfM_eip9ME_sSYs2rqSjHGjpF-rfQbyrN-QL7d3AwdpjqpY2lFYht0jjpIjgKDInZEkkTHGQv5fmKKS5UOuEHUgHMBmteBNlWvs0aqahe0ETchNXyJfGbC3WQzSnAlnt953UFrtKPK79LqkwN0524CdvxnZ-vE6xAZf1kCU1mTSO52PD1m9Qxkt88bL-jWGMEGvEpV11CCnNHt6OuxB6JeoveN6hyepec1sDcsaalUnfxv4NDXzUfGzFcoLdEO46DGdlDNLW2Cc-YdUL4i5MwUW5wKAzzBhaSpbMysrMpUlhVjjR9fni666h2K0XfrlZJZFlVm1EpsYNbwurkvFGkmaNG7C0q_1jOWBZsv03UP2XSRgXHu5l4xYhi93jR98UDRdUYDW4CPHtVrf-vkC3Vqln4Kz9WB0ONWyj3GDa4UQ_ujFGuhdDetvitMBoi_xw0LcFB9yMuMVslkAfbetpppmCgGVbTWvryKnMvPgd7v0yfpaG8ku8O1hcero_LR9gAFl9qMyOZvJK8eo5LpXzZdF4j5KyN9Uic1wrDt7thYwXkueWDnAfy-07GrYC0YwX3jHJ_Jh-i0RUsuD8arcFX9B7eo696fwsGkDwYLgTgUSpgm0-5gEOKQwkkFSUQ7lRpywDwFN1RWfeitYVxn7W0iUoT_kD7VapzTuWgnsDyLJ7FtcHcMsv06pfMub5QRNlYRerbEaporoK1gpv7---BkalU1qAtXSjr8ksCAqbWWg31DTFGgmj1Je0ScdzaE-SKhE3R6fajlHCR1EUdZZF-TYwYhr0izQl42MpeWd006vit3V53tMrcjk5llVJnwjfk1W99yn81Op23uR4VIULc4ZYhd5CeCDQ8fe27dJ7yPS0fhJrCQ25fJgnvEB2m0VuCaHBKWJQHIrkqIAApm_AQkm0Odob-pszAhqI1ZpiFxCG9wvJNz3YQJVJD4dCZNJ_UxVLqfXKDlPTh2kx2dkHt8MKHj80TlCywtk3B0-n6MPjCrQzdtVNmzYtbKS1dzFbjCCqfpA-qI2mcdbR7SIsefzfr_1astgVBaguVlt2hrAKdya2FPqDuoNBoGqZsiYbangBQBhAzYTbyrxYb0Mg85giT0XsmVjaLiiBAIU7G0U9Qjgj60kMNfaTBSTxNgMaEnAkR74qKftAPcv8dUkkK4h-VOJMLHSeNdquPEtosETN-Qtt6OmNL711WxwvwXGkKG6_M2t32cgXRzB9pph4hMlgg9W3PaCipH4Zie1pJiixoh-TwZa_1gOWpOkgZos22RpnMfZgXF0OW-KSENJFY8tTFv2s2t5AbAJLS00CZC4ac_b7rUKUv9hToT6AdlWnSMG8JKuE1BASvLfnQlSN_IJkyIIQYrebUTeFvP4-LxMtIU0s2jtpxKY0uDdEiBBJQd-u3RaaJeT-vvSzVaSU0a3QXt_VdVY59PqKW_A394fAg33FdEjzSyknrX8sMvLeJUchKywdJEoWf5JVxSS6ARJHMTvq4phnsQO49aOu0Qs7j9ZxqTSCHxtThH9kUY57wbwHEuEc3WsmLa1BKOUo8n_XVz7C8sxRuQ523zJDFpZG3CB8FrdQuQ0lCoL_cHwCG3xpjxU1q9ROn4DH2HZ4ECRIdQEBl3rs79c9FmqPLor4mY0Wa3xNkmpRwnyEeYQ9lVuxC1IbjoK-oecRPWCbiCa7um29mnKrF7J9W0lERBlqdVna1TF1-8fKR9Nu5C2XqFpP1xtKf2gHUo2X4QnI_b9keKPdaM4Wmppls70-7zZwFNiA_68UVterJ1fVJwOFKS3tic7AEwP0CSoJ0cqS3Uzuq2a3FQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRxT0ogemGWo9TIINLaLyFdh9qNsc4mvcP61HmRPJm2FmWZ8R7d5-lFmvhtcSgub4KjtnCFctKKv3xMDCDMsHT1VjP6eQ) **FontCache** is an extension that is used by X-TrueType to cache informations about fonts.

**FontCacheQueryExtension** returns **True** if the *FontCache* extension is available on the given display. A client must call **FontCacheQueryExtension** before calling any other Xfontcache function in order to negotiate a compatible protocol version; otherwise the client will get undefined behavior (Xfontcache may or may not work).

**FontCacheQueryVersion** returns **True** if the request succeeded; the values of the major and minor protocol versions supported by the server are returned in *major_versionp* and *minor_versionp* .

**FontCacheGetCacheSettings** should be documented here. Returns **True** on success or **False** on failure.

**FontCacheChangeCacheSettings** should be documented here. Returns **True** on success or **False** on failure.

**FontCacheGetCacheStatistics** should be documented here. Returns **True** on success or **False** on failure.

## Errors

**FontCacheChangeCacheSettings** will return *BadValue* if passed an illegal parameters for lowmark, himark or balance fields.

## See Also

***[x](https://linux.die.net/man/7/x)** (7)*

## Author

Akio Morita, X-TrueType team, Nozomi Ytow.

## Stability

This API is considered as experimental. The Xfontcache library major revision may be incremented whenever incompatible changes are done to the API without notice. Use with care.