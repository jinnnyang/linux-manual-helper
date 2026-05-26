---
title: fontcachechangecachesettings(3) - Linux man page
source: "https://linux.die.net/man/3/fontcachechangecachesettings"
---

# fontcachechangecachesettings(3) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXghNIF8PhqKdg05N_xpGHeBdZ0TaZvfruHxSw4UAprnOf2rhmUueU54dL99JdJGpz0sLTe3i5jOLSBYejASpeRrsKzPD4Tm52buEhzjkPoLlrPHDsnHAGhGJclQGxh-j_gBZnlEYC24Yb_MH5g_lwaL3GkGd8gLIXsleLciQc8186PAP0q3_PypN6fq1VkbusfBfKveHqx-iPFEr-pvbVkQEthXOFQBoVdjhlmiQtwMZEzkbiLn0Mi3139PCo8DU-ql-4ovgVyUeAW635bc7kbmLYw7HnasOogvy3R4erMOlsI2Xhfrw8irJSKeYYFoUW2DP6EPY5teehJX5jMegBNWnASXArEjpgYttgduAJ91MbtUfN9bTeLZ6XcaYEUPEyRfayALkSA4dQI5wCb2LlWB0ZcuKU1JA_BugQC23r_8tmsejmH9Ftz7u3hH88dXPNd47EQmST9fu0E_LwdTbqfVnb9SntfaCUMw2ecErYNzwbK5EiCCHmuh5upTJzKJ2Tc2ScPfUHdx1i33GVbod6r6-gmZSGq1odt9KFeuM5XBPJH3IbKd2-UzW7x-2T23lFjRhqT9MFSxvY2wbg3hqb4XHVHVf8d2gxNX59smPF9JVUTZAst6dvAB-t0kTyYGbgT1eMvSTt6bPfptLuswONLCJDB_nIvy6no1cMzEDmNlZYliHktf8XDZGQFsCHjWbk9GlBXpYqMdlf3TN2jI5Rp-di5EgHqW4ujy7eQUmTlQ-L3V80TuGRmZeHfS747eXo9JhQJdSFgzMlbf7xZwQ4Y8mnWUsYc4dO35moTVM4FCpXF_9wPfUsEN70MN5UoSueJSfEglMoJ-qxMkcMNlr8j38my75cU_cV6G8OrYOQTN8UAcWWHM7dB3whJ1GqoWLhp338X_wSiNzWIEUB4kiIYwKdeeYyCaKBzydL3g6r1dROGkOlQeZtKjRgnEI5D8u8IbJ-y8a1uSOzDu6F2f_U8h_nrkjeinsbteKB1_Ugt1Ubezp-nlZTLFTBDmSwP-euOcqWavWRFnVM5xzlqxfNN8T17f8dKo8cGdihIl5GLYBHBya-SF0rQkSN939po80ImrN9EbikfnMkZYXu-efI978R107MabUG6upi0Sdh8zDPblHsjiMc6RWFKWziVyyoAYML0KNl6-Xp4Yo5HYrwrdw5sL6RGHZw3SYQNmGCUnGQAO1oSsMViaybl3Q8kTwPErzTMlsTPrE6nVXfZ8VlAww7Qy6GtbPi6N-XmhHKry28KvEWR4rELdyrTP3JUc84Q0f95rJfPoR9qPxt0AvrUmjrGSjcLwa7eg5xBz4sZuD1jAN_GwgVubUTyvD0iI5eXz1eO0CQQKEfcUbr79DBv6Sniku-VqA7-Ec0Zqfp-Vef6Gu_RjNMy5FDmeGpV3R9_U5w1UhlXj44MoJKIhwm4vxG042gdis5WvI4N4Kl2x06JPaJda2Q8vjdhbhYTvgj7g-lq8HPh61rbYmoU7CucwLGGuZM42KrVkQSmJQxIUBYK_NevTNcmAqz8yF-2S0Dj-9K82D0Rl9NSJnf2h2egmAdggXvufxNUo7M50L79K-PB1bx17UOpQ8eY5jYbezKwCAaZU6shYWasFMjwFPP61KaPog_yq0mjjgUHq8p33DHI9Q8hIvnMWHqTz1wug_WuXlYLHAHrRdpTm8dFs8d8-z0LMFmMG0sJipGues1YSfa-Z9oUz9v2fIZvuOmnG8N3W5HKe0QJigl4jKckqa-vpcP7gXYPT0Ryg5VYTRkKGj3Ps7oilfg6ANvu47JW0NjGvPEa9TeJIyTgnKzVmP0P-Gm7lUH0LjYIP9kmtP6k19gajtntuYCaB-IFvqADqH2njUQhteaWoqHyDHkanlSkJZm0FeSNTt39qQRanlT6CKoqbpStVXu_jy-8hA8MkBXkjVZfdRdaBebWlzlyFvJToQNvf-1o85I12Vj_gDb4X60yk8C1G83-_PYaH1mcSb8K_DUOnP2VnzGotTxvEDJ5MBnW7nQQPho2Zk2EWK4gQ1QUxWCg3zVkEiC-UDYfspVRWrwzfafqwbfR4ZxB5rhc6C75OkDK6mL1Q7FHK34i9oUkFVqeYlhlQgzkxdoVih-BCWsvjQC-gQ5kLzUnQHPjVPrYUbSXW8dpFIBBWPibNuMyasfnkcP_ZsKP9v5f45jQJ7li-NIM4wB1Zx3IFrc2GOEurtFOPH_4YGZeOYyJD9e3XbhoE2DNGayl-WDKA1g5IJeC_P-B4afPfvXGYK0BBHdoO2YBKEfaaQ6z1FaNm6aUr2L8ATRmFZu5SMjouja-MNx0xiALYnyJxV613joz2bcLiSf9eqBdFtK9zfWvnPBHJdOPDwS0IokVSJiFbDMSWWUApFh3lhiVtpzWRSa1bPi1RFfamYHRC0uPq8ZGOv21sTQK2e4fQuW9bcVzfL-apd-ohBEQr9ALBD75zsJWfDVyZgxktgIXPfEVVCED4e8g_f-Zid-mCNXqKGZbMGE&opi=122715837)Learn moreReplayLearn more **FontCache** is an extension that is used by X-TrueType to cache informations about fonts.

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