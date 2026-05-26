---
title: "getlofig(3): give back pointer to lofig - Linux man page"
source: "https://linux.die.net/man/3/getlofig"
---

# getlofig(3) - Linux man page

## Name

getlofig - give back a pointer to a *lofig*

## Synopsys

```
#include "mlo.h"
lofig_list ∗getlofig(figname, mode)
char ∗figname;
char mode;
```

## Parameters

*figname*

Name of the figure to be created

*mode*

Demanded mode for the figure

## Description

**getlofig** returns a pointer to the figure called *figname* with the warranty that the expected information is present in memory.  
If *mode* is **'A'** then the figure has all its lists filled, else the figure may either be complete or interface only.  
This function allows to completly mask disk access for applications programs. If the figure is in memory, with the specified *mode* , then the function returns the appropriate pointer. Else, the function performs a call to the ****[loadlofig](https://linux.die.net/man/3/loadlofig)** (3)** and returns a pointer to the loaded figure.

## Return Value

**getlofig** returns a pointer to the wanted figure.

## Errors

**getlofig** cannot give any errors, but the subsequent calls it performs to parsers do. So the source of trouble may be the call to **getlofig** . See **[loadlofig](https://linux.die.net/man/3/loadlofig)** (3) for details.

## Example

```
#include "mlo.h"
lofig_list ∗na2_y()
{
```

**/∗ find in memory or load from disk na2_y ∗/**

**return getlofig("na2_y", 'A');**

**}**

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[addlofig](https://linux.die.net/man/3/addlofig)** (3), **[dellofig](https://linux.die.net/man/3/dellofig)** (3), **[loadlofig](https://linux.die.net/man/3/loadlofig)** (3), **[savelofig](https://linux.die.net/man/3/savelofig)** (3), **[flattenlofig](https://linux.die.net/man/3/flattenlofig)** (3), **[rflattenlofig](https://linux.die.net/man/3/rflattenlofig)** (3).

## Referenced By

**[guessextdir](https://linux.die.net/man/3/guessextdir)** (3), **[lofigchain](https://linux.die.net/man/3/lofigchain)** (3), **[restorealldir](https://linux.die.net/man/3/restorealldir)** (3), **[restoredirvbe](https://linux.die.net/man/3/restoredirvbe)** (3), **[unflattenlofig](https://linux.die.net/man/3/unflattenlofig)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=cabf0979ff03ccb565ec5d7e591d0685&acid=35131&data=M3S73yOoothAY83Rubew3ymD94SPsIhXfQIJ2EjozY6qG8KF1JCa-YYn_qBQYdwqs7NL5FVfkMZjaHumsWY5vdpRur2Nxd-_YW0KidcxEp7gtiwGji_LpPbOCMrMFcVrifzV6QGsLMqqLAIGuvIcU9k7rAnlASnBcS7967wNZCTJhA3KTWaBZlBtIzHd9AKWc-bY7E4oLv1Xr3_IO34P78pd2PKYeEbTTY5fXkXA7lAwjjj7sh2UzT_juiDo7eEs9hvCZKU4ThLz0VlHg29xm_wGPkZo0WHZRHH_oQQ2kb0fitew7xrRq0unhmZrjUXZBTQFOb_YSjAnhANvLD1ILEXSL3CTMQey_IynBq0N9oH6TQ_uMyRKvPKELS3RPZIjZlwgCEtpTJdCIUG7E0P1gSt7X_QIZRuYbHaVwVsXvDhfUjDfq4pU24bWd0yUh_z_AsLcJ06Cee_8dkMee9k6HEi6EFfaLk7OXVKQ2y1lLBzuKc2ivBxbTn2lSVmtolBwFkiLvta4LEW9IalDtEXv31leu0LjjMAdglZkFmhkYheirLmOsGwx3yV72hoWnAwt6J_lKBvK4SETkEFGYmGWx6gHuKQykwzLsrDn51ojSBp1D5CZqGZ1g9KXBmZacnfvMopCl_Dj-UNhdxv9nVaFLLPrjnqaj2TEUhV9wMAjFF1fU5RKm63c30a2KOso8d0j-k1WhXg1qgFSRkavaALUtaOYsc3DkrJm3pQI3A9dyb7EmM3jthtF9sSRVWbN087O9Y_FWqk5MubLn3Zo63FQ_qV73D2v9V7f9LKkw9Dp83br_HpxCTCYEbDFfpwtdBZjNx_Xq3m44bswOMxyuGMJYlmQw5uZxG2TMq7QrBWTwF_n0MwL-A6FJv_vfTEDrn50RKBiG3LwopyRX8WVAtCSUmEeXFctDN6DHWJNXwfRN3613HE5fB3FuVYHksivU65OlLzQhDV2ZmPi6eFPjLZvbIn5PJWeX2f6ieFxzGjc12CCECchXKwPom7c_0HnsICZqWR9fy5fF3S2WiwCjmQJOmx1Sy31WNIdEweaya7gJh6nQ9-jzr48zZ_VVnt0YE17a5vzCGyWbuLMBf_Q83XEEGf-R90CgWsN6HAHZMRQOHVlMsH1m0lQI1_4630puSAERfRHkQhdC4VjVBA3qsyHGNADGw1xpzH21Z1QrGuzDx9wYzfJvEutUXV9W_4HEEfTtnn8YHPxtnmSjTikFrC2QQWRDAAtoTPfqeRY5-TGtyRu75cZrAYaU0f1VsSS7FLNSJXelw6CYprCrBnmV-fvN_6vV869BBn5xgO3uYk1plOTNd3gBqVoW-kbh9VdUTRcPTrerzaUyCGU0xBeAcVU_JKoUBejQrtwzEP-E4OO7yciZJNetdW3oIMoKTfWUnZSiBoayAwfwH-dHrtwFDkgWpcpdAcR3yd3WoHu5yy_0pGC8qDO0emAOq0EuS2Kcf0J0eLaHY3yaz4qcu6mF5xFa6cEtCPitTJw1UqJ97he7DjBQ2NPycFeNx04ifY6dMdvCFFyRlO2YlMSsOi73PCS2cSht7R4WLIpB5cwWsRjGqM8NoobkOluHJJ4dQXHIwhsW9REGC8dtwoqWWifmLvxIZ8at2E8VQyrTFwcSj6K03tr1FsEtfuAma0NX4-u0CuEUAEho8nJVWw_8qucDZLOw74_ZnnFeJ1nKpF76AxdLNyQqQTngzY2yQzO7isGFNJZs37G0F5WMv9L2EAzoO9ySHw9b3gEgOoO-F_yU2j-3SNDy_e_yPrgsmSq52oyDpQxLLynP1OxRB7XFv8w0wg5EnKU5UqSlivTzbLLJwIZaVU6XQTDZdxwli1Kq-y-8cWqRd0mvKFh5HDEUbmKfVSY-JXw2uRemWISMZkOPA1lHulN1q4PoTNIG6WVeapFaTR27XK_JOSTGScuBBVMvElTRhkuGo2yg6Hh9r5WrtAH1ySslq9-pzMT3pnWgFRPCxyMglkaSbZ89GsZL7gwvTKW39wKiFhnylwFVJAu__nzGbH2EewfETG7saLfgtwX_QDPqm9Uh8CvkVXrCdB0XLFPQSY3OtcBssHC71mDLXnU3Q-_C9kZiELWXFD8fy92PmQFkWB4XEtNnDVe3O4xIqIfoYoY_rbAGURWTsQdHfa1UburY-r9bft1Y4LCLnbGJ9NwQXIf3sdf7y0f1h_3FiwNLcgMAoDqrMzTinAHWYDDvczJUT9UPMAHaRNYM8xxxicjFUNNnZrCYVxJBpVQP-oQ1Q&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.032041&tid=102&gprice=HltrI06ijHHGb_fZc4OQyammai3XPvrorciXrY4kXO8&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC0lE1iXwCaraZC-WMvMcPudrw0Q-ltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSEAk_Qtx6auw7aTKpXI-wZykBBXLqxlIlOTQVAI9rhVy7antk83ve_i1hLudMIgKHs8hKXuV32LcXBukwOAbkKaBCJElZc3gFW4IVPu33Ojx0iP_pTnQzlCi-MH5mbJ_OzTAontyzjCL8yGm_cduyiw00OoJQf8VD2648FS11dx6eYAKA5jIz3XG0VU0Fu0_cP0HCgdoU0FgfAcMfBkCBxcoA4_DCUnIJKR2-siHbYhiWe0HqUGCWkgPdZc9s7gDr2FbAOSM0k1E1zRxl1o8aXeA-ZVJ5ddq_aI7XP9bJjknAIbnzn9-tqHu35Ydw0GN-8bnZsAs7spp-8FCFkYIj5NqQIjdNtgAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYu-qQhseylAP6CwIIAYAMAaoNAlVT6g0TCK6GkYbHspQDFWUG7wIdOS08-ogOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJHC_dJAYA2UASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_0H-4wre48p2Y9WtRmv4sEmdtZPMQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=cabf0979ff03ccb565ec5d7e591d0685&acid=35131&data=qAvGaAi0b9ZwOl1B6mQK9jBbRwLQFveKSiGaZL4qbMc2UlpVMspJp7vsMgwsT64l54sB2J1aND5x8Enbaxlw1IF379g4JmbLLdgcAQ0ua-8tIn3cecxmkz3ha1T9UA3kDhn4Pvgp8uuvVRQmVTTFNRL4Y_vIWYUM1zpkdv7YToHSsfMAjiwKTNU3SBXCWlS10z4pkJqxkLZBQfloLnEXEPyM-sIDVnjJ02-0t9sUtiD963boKMz9sCJfG__p2tuuP1971mF9ixja2yrisPv1S9orOcJyXNTLDIeMkRe4-2H5eraPaJx8a4YoutxFrLaJD_kM1cKOAWEhFUGufwJZe4d4ScBZ53JrukMbZMbZc19RZ2_WJUe5x5uuGbmuVF1ecRmgt-f0BnRuOYpKvVMvA7D1xn5LURBw79fYirWBEBwmgZIxh6ki-cjy4Wsa_Lu-PQ-VZNeYf5U8xXPjLiM0Z_LobpUn058sQndsA0K7ddyGsh2RlRe7cpI-qgCVZBMzaNeZ6cFghwJPR7x_qH_kdcYgEa4bLznhVIrKgcNY0FEbL9g0hPHvL_7KdimJ_GWR99zW-qUctav4f0e30L7A1kEQlJ45Z2W2K6kq3IP-H2MKyN21Zl9xFxfj_U2XdRtNQbm9jkIasUaDfvlGGFrQ9WgmOBGxYcI9vac5tlOKwIErgUJQzfvfCb3fb3cYZ2RXhbV8YYB0_b6kJcuKI9JBz2lYL-dRmukda4iFkUZKRnL_wGjmv8DP0fB9RzglDfmaLBDd2_wYBWHfQBVABEj1jGVcE9uHE8y02jog4Sf0R6kNDWBv0-kV01mkK5eC_IqOBmIaQZVlu0NbeV0MvCmLx4da8-C4kyUJtZt78XHUFEmNwXbWGxZVumW0Yo3SziUUGiHxcA7RKudoYZfQ6dESEvVrAVclzsxqievwRFUNTkrK2PRSw7WGTkrZpK91z5M7DqrIKIhbpJG3rm8PUe35JYaqAZj2d6Jcrn5tEX39lsGH3xIfe3N8uaz2f6UtqL4QY1QKbvIXSvHg1oFQxY5QZk5pLn9ZTi09TVC0vUirDJ0l3Y-P-pbgBAWs7M4bp4D0eD9qDiDcWg-g1PemrVpQdeIVBFAwqVvfIJa2wVTyNRGClPsEakhUk7CITaAHu7-jwhiJQrMJrOgwzSUVGm3idq5bdpvd8k8h5RW96xkrDCoYtEWCnppuOeenDkvoZSrWMlvkbp4C80pKc9v3G5HAwWjvVILZfebs_KLYeQotfoOTfLktfrrH71WttywpoAbWF-UaUJDiLib5WIutqU98SK9wVGdlfjXdbX38DLD-spiMCAKDN0lEufZpy2uohkOcyjrNsIVAiN6nPxyx7k8geZJ6pW-Y8_HJE_SBwyBRcnMiRX_uClxuz9VEpRWaVXkyd9nApHjhfHg0VXR-YyJgjM0zbQbQI4rEybt_7fDKeeKGxsNT3O7vhvMCnrmhdLzNKYNz9CFz2jM5xwPjk4Mx7kSmG7gC_uaH-QbLcCItzFxJIKjZ7eFkrzbeGOLeGnPQcDPgUMnqG1gKIM-hzJi2CMHod_QhyIukTeMmPQGJJIYU-5xiCx0WjB42ueoCikhkJ1g0-kPe1Ka07zdMOm5XlWVbG4cIxSc9g6AU8jkm0V7wRF7fB2VZWrW-YDREmgVO1_BKkWXhMK2YIMY6olRHPJ0km04bTYRmcU2j-BfKzpLz8jC1pLkpwrLMnVZ3OnXJWgDo8lfjxETeJOskGnOXIw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.032041&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSOK9HiPkn3pRrd8Zk22Im4De2ddx6HfA6HPDn8zxtnUfGtFo-FFt7OVHUBAnDZx0dg3VWl0dWcJ4PPWUl4mv3zb-RTKg)