---
title: "gnu_get_libc_release(3): glibc version/release - Linux man page"
source: "https://linux.die.net/man/3/gnu_get_libc_release"
---

# gnu_get_libc_release(3) - Linux man page

## Name

gnu_get_libc_version, gnu_get_libc_release - get glibc version and release

## Synopsis

```
#include <gnu/libc-version.h>

const char *gnu_get_libc_version(void);
const char *gnu_get_libc_release(void);
```

## Description

The function **gnu_get_libc_version** () returns a string that identifies the glibc version available on the system.

The function **gnu_get_libc_release** () returns a string indicates the release status of the glibc version available on the system. This will be a string such as *stable* .

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming To

These functions are glibc-specific.

## Example

When run, the program below will produce output such as the following:

: 
  ```
  $  ./a.out
   GNU libc version: 2.8
  GNU libc release: stable
  ```

**Program source**

```
#include <gnu/libc-version.h>
#include <stdlib.h>
#include <stdio.h>

int
main(int argc, char *argv[])
{
    printf("GNU libc version: %s\n", gnu_get_libc_version());
    printf("GNU libc release: %s\n", gnu_get_libc_release());
    exit(EXIT_SUCCESS);
}
```

## See Also

**[confstr](https://linux.die.net/man/3/confstr)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVXDJTnlXxqLz00KKv1OrcLwIQrpj_1awR5UGqKRH3TndoQqOZQg2fW1kLo16v8oxdDcLxCGozEHXb7uNiarnQbmQU8Ejg3naXnv1mvuAkxiHyhY-RpzFccWLOs_f5GmeCb6HTi3JJIE9Pr4iJRTIc0Xxt1OlTjYYi2unHUYeM30fElUrWw9NWqvl_B41J179VG5QLVZKWPoKuPp17rwecYVSPLl0sINDxMubgxmtosnf4uNAC4_9AdlXv8KHAU72KJONIDjqjzUOk7hnoKQpOdcjtVRQMr2iw2LNa3hQ7Yateu0x2AYi_dprSjy-bTeDM4lbBwIFKhtIbaF6WqHkvP0yEoi3MEsdx2PVkXo5wAEgHpsR5kWAwaIGYH7vCM_cUnCPQCdZB5_947J3nsA0HUqeDD7UZzjgHg9LPKZlDPZVt0PFXN6rVuNv7rVtzbgStzNBOiUwqS1wba6yTQO541P9boRWWqwn6R-fZ7JLN0YQLO-T4vCpTwlazgIn0HSD1KmBR5zID0JR8rveVsREGkrJqxvy4z4HmQEptFrLBbGUOA_K3zTr_9HjAtuXG5peOGO0wCJ1RaK8hny9DbDqpSTU0bXCWk19VpYqkmT_F3M2yT04DdTW2ivgA0RGaswc97iXqQnQSi6psVYLt5JahGuffB4to9i85wpekViOjqyffkRvXP8ztenEHp2SoRU-b5U0HA9spgiZmUgS8wOYvfx0Nmd4T-7qDIJAoeExPeri-ruHDcLa2F5IAGJa5vy84w2F3psHhVQ8lmmllqu1nomRyPcpfKNyMM98FKiMQ07sW_3PWHZHqvSc9U_XWDnHScbOipaf8OjaPF-iCkb7o-IaMaZpMxzruK7mvNuYtJaAvLlJFMg7ncV5mCr1PKOPSccOTzNk1nGXQ3p2F5nb9K74sHsKu309y8ukeT5wicNU8ufedMyCPrFtmhY3Jq9OeZCIXOLiLIqqsQRwS3iyfkZ3WvhHPPljVdlOqKEfRcOep48-jqytiX05NeTHumGdvYdruIabXZilTzAhKcydcr3sVrLg05VgnQyj-uCuAM-HoUQ7LYtFrBDVPnZbHMEvkP3oP6Dmp3VdRM4e9oUc5EEu5e6NMvtIKU1VJQgBRgCf9nZgl6PZN-fqPVyio3GThy7pU4k3JMF2pfcDlYEboYaWzuBU0DzynEW9coerou0OoS48TaZRFLGI-03SbjtfM7aCber6vJkXphbXZ7rt9Q4E0PxvxpnYiGmU3BpRgFM3Q5_0fwU-zcWsCUkL44_bhNkXIwhoCPE67iARiK2MrCqUEHZ3tmO071Mgqn3ip6z48ghVuJjfbCbv77FNehELf0Y7YyTIcqWEGON8ZTQisuPWualkQwjCB7BhZkv6p0fWAHfGg8l4Eu784Egi1xnC6mS1ScxSHDFqEDlcTqFIDalpStAM8-YCCa9nURaoFQI-7H4awSEDSlAefsnHA3vUH6xIXeinLeQ1oNHlGaVF9cfrR40ccJxNkBanLVmjVrfS1OD2sJBg_MTP7CCCoGrskjf9SXe7nVpUOvU6NhUzy0Wj3fgkVVmpjK1zwM1vUxTr6yTDSCCUtcUVDtcYp1PhOlGTKfeJKhyxT02HvMKbhW_mFftUPF9_700vRze2jwew9Q9W-v6sMONW_y0aZZTW2AKBSsf9L6FZT06xFOd4ZGaQ0d1QN29M-54BMy_Fqj6xISt_KOsjkAsibQc37bnzxTYjawqxu4SjPCpgZw3Y0d6t8GuRwAF6sNNDO0HA1u7nQJzJmQImfeXpkNkqMZW00tW55T8F012I5smi6PkM7l6d8ihXcOACop-ta1T-L098vYGXCmcGSuw3QOqELNKe69RyRCxkq4bGwhuac65CzhDo1pTiR_zWu69ImCMbsDtEH1czIRK0hINKQZKQJGmQb6oovH52g3Z9aUL5N4eb11vANd5k44TEs8ZdObtUAvALdT5vfb-H3JU3xknBZwktJWb5r3QmoeQ49ZODkn72PQCqOjGuZK6KZdwNCd0tDQ1ANNdPIfZpuk8uuNaNXAB_BsnezAwdtGOmYXkg1h1LZ5zltew0q6YSpxKgxg5BvGCO4nRg6PkAC-FYTrSsW4bU5BnQE_n7Wpklk4sDdEqIJcKnHTr0YuWAqPrVTsBodou5w0Mo7JpjiYiBPpIG4m0ocavr5RVk8ZdZkxKMV9vQaKuFsf1UfKmFQgJhSTUYgKirl0NQRYyLbb7_twugGX3vwNjU1lNl6X6vuzxz6nQTl9rNUvMOk5iP_B9dnM7Pgd6l2DTHfK6BFAW2pk-nzSvqcmyIkPd0maIiIjAlLpG0zQH_VPf9a3PFknP025h1a5DBMPea_YYzdN0_oN7S07XEbycoX8CojUc0eFk9jMjiSZFSLnSsnS0efSDcoo1TOSXiOQfCaMDZhCFnaH-ne22Vxtux-mZs9iX7qO0m4Rv2DXtPqSjQ8EQUesgiXXxfLO5DLUTvHqm1fFQN-OnY5mDPualjE5qQQ3O79a6AXBQ6RrNB_je6Bjrjiyp_FTUcLu8RM5oclbD05qpAIjFG-VfX-JGRAXPg8&opi=122715837)Learn moreReplayLearn more