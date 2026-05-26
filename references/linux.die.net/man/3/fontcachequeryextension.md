---
title: fontcachequeryextension(3) - Linux man page
source: "https://linux.die.net/man/3/fontcachequeryextension"
---

# fontcachequeryextension(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CX-9wzI7WASjHmu9AHbBZR_MBFih_3dRDnTjdsHuY4d2YmXjyZdI5LDtbvk7Ks8vCV8nr2qfYxLv-ZqMQvFpwFMfgxY6SWVRlNElA1WidyPAs3YLA)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsu0Ph1pEJhO4Xir_VH5GW1S2fUkD85gukGJM3wR64kEo0j8WE8BCyBa5ac90xj0axKiXka2gD57SICV-7TEIzvmnKVym6HCh9Jg8sf38CGWAu249_sg6Jm1L2b7Xq3jYx_m0MjntkU05pU5iMVvAnphMZ5buFJbva4n90xeUt_plYR2Yt_g7S4dZLEz1mhbeWYmlghUqQaxeSAI2Jc4ZJ-Zi-YF1BDM9CXL4CxXDlLsUC4mY0wwcdSoDk-MDRxgl4XMhQNb6Y7HvNFco8lFaxf8QS91StyAcXT8TCO0-Jl_Z9UcTA-a46bRj-cajaMKv_AaQEYWkk6LAi_KnVUBiljo3A6qZEAJeMDVCrWhitA5UrfhIz5R6DnCGc3GoX0C3VGQAQ87lUrcdxQAL1vFBc-qiO6N08U6DwM6cV2lHIcC6ypAb5IHXUqJtePAzD-sVZucyBHNoBy45bJ9gHt8cWoMT0Cm3IUnaEqVUfmymk_XyyyOrZ0yWnXoJ4hfFiLfl5UC03dLRoujVS2RAoMv5y2t3Iaj-ipbmur0M7fVJw57lqpAnsCuh1Sp5USCAOzecWjFyQ2NLSMw5M34M3QRkydicPaHer5Cd2NhLqANfZQE_ixd50cLFLDvYDsUYnO-KJszKLBDnekhl3gIHfFXufsEwluWtPLPaDMCzhIrS9Ek2hH7VRsIVKnH5PNuX8tqDx0qqQEoBKY0IcnP3bBcNPPqlwJJVB_GmYzBFw1D2VREd73c96TMqtH-DBACw4e1PD0jkalS53rtDbib4z--NQx6OLr4BlIdkQOyH1gL0KgmU6n10_PIQMkLpkLc97TPINNM1DciVIgUyZviEo_OXRC-jTjJTmOL2Jhl7G7-sOoMLYtEGmrYWGc5tAm-GLTY00OmR56WHgtiwksQYh_qrX7Cf5P32eUBzkq7vqW0wP_EOovmPQJ9wy6Iqx4FNkbxNLIPgRCHAnsPbqFzAZeo9mCH0cthpQLPHlqCt75l3vZtTxEgETJobTDVcqdl46uTZhWK7lqL-Hn_BCD8Rv1CjzR7xpCKxn4snsBTfAwURRm9Px4yITG86wK_o6_4Uiyen3RgoBZZqCSrZqrRPIyl4at2uZI6-DRCrqBmmWKIn4xxg9uXjhQxTDB7p8hSSD3I9LnBkagbWuINWLw2ax18XHU7GIGrbwYjpV8bbqGyvVAUlnQ1sEMSWwixnmoJnVCYUiVemmB4_ceqCezOb843AIfHn83E8-2j7KPrrZjNuHgYPKeVXix4GQSN7srdcxCCfcYDRBy7gCBriGtiJTvPZPwb_OQPTUEom4MNqU2_066grkRt2jK7FcjZLLqgnmCHetzblGTo3AxOmn4BmklohGV5wPtVGncJXkzVlkTqKSd0L6Ai9eyrckm5MgDW7mfzIhFW1wwNzHznN2albKZlVIJEdD8nkWtS298UDabt0JbLJLX5U3Xpf9Ng8WZ6QPIRjHG0h9A5ZdXKcIZBko0ZJXL-wdeWH2loPFthaoeRYAC7j50NMFGGA-4iykya67_1ZSiLtgfkKSbq3wJ8_s6vEC0twZTfjt_w56xOqP0WuGPysSwb_idWr69cWksSS4t8TfwuCBJeV5DaSyymZBrnTJvbEZlYvVrI8L8X_CKNPZtwXjN670orgpe2dZF1TvMEm5K-nucDZDnvGc4Dh6Rp5HFdRQtWkmozkOiJpcIcsA&sai=AMfl-YR8ydinUlDpxJoHs41XVJPbvf2Ejl1u2PScy07GmdoGlXRRBx0I--W4NelcwrrCoBifxuNIZNdLLp8VkLvFb_hQbaTneW2ZiT3Ddu1LdUPxuOdeasnY44GLip7xUjXIVeJTAuRFc2VIW6ljxFJnHT6EpvZoCrGw1VOVMuQrDM8pjRODoT9CCoTgj91MZwyDRK0QXQGKUTuCPjfQ-YWUkwsn9tVYxiWIbYixuBhOxa1nGLSFhAVOiPTAxzP_cviCmSl-le6KzQMg-kA-ASaWVU68gSfiE22D-YFPBmRH9pI-ub5DmIZAjBUMJ0Q8RNvUl_cviZL5itdMG-Y9ysuxxH_YMV0wjAEp6qjnv8DX7WeMzsdjldU0uMiTDt6jW1Lja7ryb12e1Er3YhYSaVgRm8ipcKlBR1VeZ9j8mrmNgmXeweMoZa82xtS2i4UgD5TcOag6ChLJn4Iy4lrXfhLcOjRr1QFDA0MQyYYtTVqKdKsz_-TDUxHVoWLqQxUhMIY3P1X5V5MCD2K2PBLIc0hyj7FOEQdlJ9PzoM8nDi7Y5tJV4VFmdx-oHq3Xu0uQQ6Q2ig7QmWNA65vLJbpalFTURJXXB0R1aQ7feOi92YppBPKExwl86HHpOSL_f8TNW8_ie9jvPTyXwjvLFhfP7bnZZoREBg2wCrRWv83DOPqfUXll1PY-pbS3N1sygmG-qXYLpu5F2QXjwn3a8he4s5OzQC7oOy3aMoo1qIOLG7nu5klI9GkryvRrqVq0oT-TGTJznu12eJiOm3iUlAQB-tEnPQs8HprtyY-rEL7Enuq3ggnNCTtz8d6FuFWPa-Y7aGZu0n1L3NWFI-XXPJlulYTBYvCXgwdWUALCXqNRBk2FuSop&sig=Cg0ArKJSzPRF1Y0tRw88&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXAko7XpOJ_ZccilR-iRndxbDyHIs2-OuLkH412KKdPIYshSw3Lfy9v6CfAEFA77veTkAISxe47ZcSBvF906tmlL55YrU1bNg6iOjoHK8MmqkAtO_CxDbgWK8uTRKqP1pwP_EWvckqIH9z6Hf5s5LDzMwbyDrTbLhbueJWkX1S3wQhbXvQk-YL1IghSHAp_UQEfOcW3wi-QK4YMh_nHtosKBdCC908VbxVQdHjKE5ciEjVCNqK2OqCtC-fdCbJFD1rfedluJpvwYc7rmolsLejIGweM5aSevYMmEBu7BgkD0ckcbwPRXTS67y4Nl8hVRI1PdCAZ4_8BK9-zqMUtnMGsC5euwHB6MxQ_DkuuHjPESf9tG1ZsOFmujOJDKlfvFxMAPMdTtbtRBx9UwyK7U0l5tkWjEdwtEV4zyLDs0SEZB_LT33rWRbbGvmGgU6E2zwSOLCkrX1Wx5LzLHmXMCqJbw6leKpse5F3rsKpIUWpDV-C_Q2zBqkJsQptVHMlMP2j1XsMLlpaTClnNCc2eVXDm8zMPbzABIJ51NthwZ-rrLMJxhmV65aEYqeqEjWbCaHbzJquC8nmRzCc5buNcWQxDRjOCIiQlI2jQjyy4LuLHo02ova34MWKlmA8nXidbgd6G_xvLCjpZnci4Grq5pxaFAkM_wAcqcSP8zZBaz-wfCI6qAuh8LkRlu-yPdhDQOkqkenh5cKp3gClA9yj7s2IXDog7mf2NE7t3iOFBxY2alAlN7sc3Di9cBUucFoNm63Pc5Qd2WDoKsfKeqpvnpVXHpe1hMbCqwt8paz4FBquMNEpnn3yS0lVReOt9VrNR5m6rw501K_y9TO_I3fcrJxFopjGqZ6qKOZ5gaOjrCivChLWSyialLZwtdTzWcuZBDxqQaEAAxMDEc9ySXO_lI_2yVyAh9JaoceSmXDfHiBQKv_HFYJxd4xE8HbKKH9dOiY9rngZ78_59zacX_z7JStzEetErLprkJHd7ucyRcMi6Uzg-kmRE2a4GYZ2iJDdVhzjbSaHHdgQxxcztLzO-hZCpkBiu0XMcxaTbbVt029TkOW4-jCFzwgrjUFdwqNVX-T6QRZNRwuefMfSw7Oc1QCgSuPUkaPPGB2xHSuOvNr5rrSaaIbVZvk4cBGAFK8VtdCkubx_GjMOtAoYy14tbGvu4Etlj9kpqnfRKPSEOinC4WQxEuM1VdtmJ9CVKaMAs6X6cPrlh9Q2fuLS6CUgMspoJKaJIR9uDodQiPNh5ur94c5E6RVGbh3L6Dzv2tT--LOZE7-3Y7TfHVbAYjZVJDdYPPNWDA6Ps7e4nEdbKReQqQy54P_sBIFtJSV7NWvYQyiki2RPpvK0Zpi56wG5l_vQqmyDPxtWuE_Wx8cZFxF2bbCa2zRB8sq5t-vZB81jwXmPkrGvocFM645s98LW0I_vzJYNnOpgfLXlBtcx5Kb2-7MRC6rRtNty67R2blngsObDdp9l-jxYRESM9lAtZ-oX-BIUYcDkGw1r6omtUJoCn1SGuH_6a7uyjGE3SdaCdzVVhO9DzlPWXb0qef_Aq_McDux8S4R-SPVlGKbmoleRM3nNV7cCVeCRH3o-CuZ01HpvoY9SSrwItqttm3QcOe86KJXbdVkbPmSEYNmeRt-MHeV5ShzkrMv1Xa6XKbMTqrfSQuWCJWiXiBb9fZu8kxtljIqMEawzNIBuHGCk9PZARoYfv10udH80MtwrTKRv_STUHbTqAjay-2ATSS-5wEwojzYMVHFSiBEVFFKIfC4jD5Cic69ReQKZSlhiiTV5s7rFjj3rGPu60pihNzk0owN8v5kRfMJa4ZVj3p6o-tTGhAi5Swmo0fU5rVcMWcfktp0rpUHxuBamLsaOif8-b5E8fqtY_KX1eJ7FVoPLXFH_c2Jeip-Flkqp4QMCuGW0-GeQXWWoye4hJbl_Yr7eAQIETrk16b0AkwppEX5HHOz8uh-ZqBupa3Iu1NgTcKPoXg0n_9iWN2GQeNKk7Rf_UlpbvBwzhMaUQK8YFF-hHl-yfBK72Fdr52tKE8yHNqbn7FFH7KoBM44hhkG2pirMUR1RKGcRj65YVzPU2uWoXnkVPOMriW483VhfWYNNN8QvQCqaTJ4B-tkNEWAInDjWSX3ebV83qsxOpR85dPmnxrUuuJBr24qU5gmbin_tVOkEc9lMfUcySDn4-D9DM59z57YB_byrDuEWzCzjceD4LfSoaK0LSkyKQJeGC7zVuWGeSC_bL6WPyFH3tz8PeuT03ZQ_j2MuIXJ-YM-4lGi4tX-uC9pBZG4-e_m768wHG4J-IiUAI9Zwl_9PmdTFaugCV8ICv92k0UWtObVB-2lp2cIvygTUfbmIsu5HeLvzc4WUBQZ2KuwZXg7WVweYyMlPUF8F-DJXpNYgL3qnNnAcTB7YPuKDYWRNodilvRxDwpJ9qng)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTAnnMS-UM4R6KXquUe7Av30GcLMn6kObDiFzTcJpODobBg7Txqw86cdRBux9_YowDPBVFKkrmCH6HnlgeS-oAnJREvpQ) **FontCache** is an extension that is used by X-TrueType to cache informations about fonts.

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