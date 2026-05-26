---
title: "getgrent_r(3): group file entry reentrantly - Linux man page"
source: "https://linux.die.net/man/3/getgrent_r"
---

# getgrent_r(3) - Linux man page

## Name

getgrent_r, fgetgrent_r - get group file entry reentrantly

## Synopsis

```
#include <grp.h>

int getgrent_r(struct group *  gbuf  , char *  buf  ,
               size_t   buflen  , struct group **  gbufp  );

int fgetgrent_r(FILE *  fp  , struct group *  gbuf  , char *  buf  ,
                size_t   buflen  , struct group **  gbufp  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getgrent_r** (): _GNU_SOURCE **  
fgetgrent_r** (): _SVID_SOURCE

## Description

The functions **getgrent_r** () and **fgetgrent_r** () are the reentrant versions of **[getgrent](https://linux.die.net/man/3/getgrent)** (3) and **[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3). The former reads the next group entry from the stream initialized by **[setgrent](https://linux.die.net/man/3/setgrent)** (3). The latter reads the next group entry from the stream *fp* .

The *group* structure is defined in *<[grp.h](https://linux.die.net/include/grp.h)>* as follows:

: 
  ```
  struct group {
      char    *gr_name;     /* group name */
      char    *gr_passwd;   /* group password */
      gid_t    gr_gid;      /* group ID */
      char   **gr_mem;      /* group members */
  };
  ```

For more information about the fields of this structure, see **[group](https://linux.die.net/man/5/group)** (5).

The nonreentrant functions return a pointer to static storage, where this static storage contains further pointers to group name, password and members. The reentrant functions described here return all of that in caller-provided buffers. First of all there is the buffer *gbuf* that can hold a *struct group* . And next the buffer *buf* of size *buflen* that can hold additional strings. The result of these functions, the *struct group* read from the stream, is stored in the provided buffer **gbuf* , and a pointer to this *struct group* is returned in **gbufp* .

## Return Value

On success, these functions return 0 and **gbufp* is a pointer to the *struct group* . On error, these functions return an error value and **gbufp* is NULL.

## Errors

**ENOENT**

No more entries.

**ERANGE**

Insufficient buffer space supplied. Try again with larger buffer.

## Conforming To

These functions are GNU extensions, done in a style resembling the POSIX version of functions like **[getpwnam_r](https://linux.die.net/man/3/getpwnam_r)** (3). Other systems use prototype

```
struct group *getgrent_r(struct group *grp, char *buf,
                         int buflen);
```

or, better,

```
int getgrent_r(struct group *grp, char *buf, int buflen,
               FILE **gr_fp);
```

## Notes

The function **getgrent_r** () is not really reentrant since it shares the reading position in the stream with all other threads.

## Example

```
#define _GNU_SOURCE
#include <grp.h>
#include <stdio.h>
#include <stdlib.h>
#define BUFLEN 4096

int
main(void)
{
    struct group grp, *grpp;
    char buf[BUFLEN];
    int i;

   setgrent();
    while (1) {
        i = getgrent_r(&grp, buf, BUFLEN, &grpp);
        if (i)
            break;
        printf("%s (%d):", grpp->gr_name, grpp->gr_gid);
        for (i = 0; ; i++) {
            if (grpp->gr_mem[i] == NULL)
                break;
            printf(" %s", grpp->gr_mem[i]);
        }
        printf("\n");
    }
    endgrent();
    exit(EXIT_SUCCESS);
}
```

## See Also

**[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3), **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **[getgrgid](https://linux.die.net/man/3/getgrgid)** (3), **[getgrnam](https://linux.die.net/man/3/getgrnam)** (3), **[putgrent](https://linux.die.net/man/3/putgrent)** (3), **[group](https://linux.die.net/man/5/group)** (5)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ea7d48c37f7750ea0ce2e03633a67480&acid=35131&data=YyBsSsqAXWc0STfOnFENw1T5LKc_r4ki7shym6Ix48CVIEJhX0Hb9wLKqEoXmoeYhwJyBL6XeJrR-p4ZM2YRiVSuU6eyEqs8cFi50BZHXedPQVNt0PPDdgUFOQXLvmizfhyrniKSthdNlPLX89Zjos2nhCebxbY_Uz55-aCgm5r4l9h6cgfmQMgXPQZ1Gp_P9MWuQxxv5HrAWi3M1hhMKSCxJXeo_ApvOZk4E_1W4k-t_AoQt5zMeMmK4WsPidCjH-Bm3jW4l10RqVtSvO27iGj2nDxG30QhfbMAnAP-QK70_DjeAEHaNzOlX3nibrZ1DjESdetU-2A2rr2rr4JPTXVFZ5y4rI9YE3Gduw3Qc8roDRgpAxlXx7GnLfPMDmbQpYOkrzP3_BRTUe7uKryK3MXbLZ_02zAnpWeZXC6M7EdDYmT9BYzU5fYwaUBmc4ILmALmWveFbZoWLQT2tVtj4zF6FuUX-MATb-eWclaCOCzAPRSdRSrF_AUqPIKLd0sohE4rFsDjZKQZXeDpJ_IKAsKj76x63IUNG7-TwZdf1boy6tBUm7cDPGAwXRnEiFIveKKpBOt2MPHbvyHOsiFmxBAV1keXF2_XuYYSd99aMbi4K_LC4NCbtjvRxy7dvJTTmign3i1hYQoPhpd-ij-KnnD3yBRJNqZ8pDFRuaT8haM5zKMU-gDq_boGb-jIsPQ8nD6WXzKCVa3YYngPbrw2LZia3P8GK52wgbYMgDGcmgEVE45S_EGM0HienW08tj57waiYcsjuw-77fvY7JYsoNpYylVmpegFaN6VaPq97ycx1m3BNpTidYM9aPh1EuHn3MZFMYWjNozkyhgbDui1GWYj5tj3JFBgvWnqCFDtqalf_fPeH18NBO5WUorNzuywZWm8w1PWQfvRaVJYZR_O769Xc6BotlAqU6k-j7OxGg3LdnWMWuVMSokyNTHbI7lCIMUY8x3Vg2tgMcSycUFmNraGU2AIHJeAwfsFbnjQb3oum4Ps2L9TiBcpy4RGaqAEkeBNwsZwo3wKmyz233ogKP0i63ZlL7JPGkjZj7FK40Gde_nttNf1ND7FlssaDxUpWl2qhcAnpqlaW2TdgeRLzfBJWMdvVf-H5s8pvI8RrzGem00iqOY1MUmiIV3uZAY883sLxTVvuQw_oljAESUXkpf0jA9rTe9NfuBst8E3K0mXD7sMgE9Zc0BkNCsxLQsUKc5tbCeU72qfzm85JIjRBdXBlFz--Trhd2NDWvD6bKgKI_KCiPuCfDqw-aGUCrx_fS_bBUEehlBVViKTRKiYm4FPVGwqWPt2aisXDftCUK9XfFpLIz1LWZfKTOYgRdFWVpmvJ4yn4RUb17fHAmh1UL8uzW2tagZ5q7Aj0CssclOpEycwR4a0uIBV9feak7w4RX27WfsLAcW1c4ekP55faKzTPEkUtsQoP34dfEqOOfbpWSVZZklUb-pKKwOAIgGcgBH1LmpDhJ9Q0QjdaW6xbKfRWpF_4fL_0aVNHT7jJt2eK-m9Wrcv1AyHDGsV8S2EO3I7sOPgDzCZV3WWZFpZkK8MdqJCVgnExSiOH6cIsewEibTO0FVSx3KbbIC3-W1Qkem5b5rr4xcqHAslVQ3JIDb7QcFpLS4g9a_fMtJO-ysdImppUyqslgmA1Kw1LEaY-G1gArXwZiRkrtd6iz8gCXYefyd0jWP1ThfuyPmFS2-8x18DEZ_JO26bUd5vwTbpywiqzpzVA__4TapeoUF23tjjwpfCdSQNmqwIGt167OfVD3DX1rWXq_Y7QMHSKkSBVPYOFCp2Fy_tg-zS6RdvQmogp9vxoRvLddS8HjhCKSeiHhywWpSPgFpSHUZX5l4aoo5Vj4PKxp7ooAQ_cupeaXoCMMPIECKu_loxlfh6nupTmOqT-9SYFpEUpGnXRwSLNwWrY3IZ-cdk2tuJWYMbDuM8nbQ_8B-22JQmTkpzbWQ1cdqeuPQ_0Su_xP0qjogP2i9Pk4LatsoC-SdIP3s2_U9GIdkScrt-ndgQP5wsC3yNSyCAqa2iHXKlAVuKTy51Uy0XZUwkCIu1t00lEF5hrstYdzeIE-08whoh4LNDLrVDeH8oI6LdUH0_CJcwhvXFZVeyON-9B-w-s_YtwviJ5hZ5SAmCNLJIbbJBPa316m-VK3zUE3jxcI5pNXQNWcMRjvbrApQGDZ0TAPdvvrjhDB847BC298zxACk_5iFU40O0Xp1OLKz_SgXGJ9k7If49HN16sBf7Th6lz1lqLpyhlHQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.021062&tid=102&gprice=tdcBe-BQt0Zk2RakhX3t9zJzRvDAMX0JVz0uu37XUYw&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCAZ138HsCao_PBfiRur8PtY614QGltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSGAk_Q2Bbtukf112LSRIRMQXgqavgEG3FGzTnCOLUkDqVpeALSm6J39cXMSjcFyTYr0eCJLSnROr7G-IeMiqGtuxwcSWaNL2L1yHg6ZXRlWdMw_xJJM5-hOmH6KaRGdvFuF5qnDsWhdOvGvH_ziEz9-eQt1jKZ5b6JQt8u3_nHCdjjRiyZ9QZMxOi_cQxCAk-1PLbjf3LrX5e4gLFelcH7-wULg0_uzxTTDNqH9_-8TQExt_bx4wHY_43UZ-soawhAIlNYFkRg0GQgi1AhFH9KHyxZHtn9mHrcNMMCyF4U7WKc2gwHbrXUzI3eiFbW6qtWEVWzg0icQDxmB-do8lA84BGOhZxjl7CABtTqmpKQze2Z3QGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljH6JC9xrKUA_oLAggBgAwBqg0CVVPqDRMI6I6RvcaylAMV-IjuAR01Ry0ciA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwnqJjEIBGjQQBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_0CULmpM58mUzYn-YsD166I8Pk8EA%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ea7d48c37f7750ea0ce2e03633a67480&acid=35131&data=dxfAVL_bRMnwwtOb3K2eYk6qrg7PISPbne2jcsZ180DjK4UEeyATRuoGBRWk6Cr7dQzNF8vHXosAuWnBLYewZYXn3v_fqfIn7uZEb-YoxPghdX5OHHWV98sMtA4WIrCaO19uINi0ohs_y_W7vSwVJm-AkqgSepyHJJbotZC_wuEpf7RfILuUCkSaS6GNqHO2Ret-du3Bc_RR6SYFQl7Ofu59cHbwtyxWIdy2jYfNWprOtCKd0hluUpCEBu-GpRBV_SWTE23YDPBPxOU9iIMdJkg2cNswaQtT1fF5CCLNGIsiBEbVaCQJ-xRZHJ9l9jbEdToyubGWUT3Q_uyeodfPY0QIETvkUqkpyHV7XnaQygJSWaUZy4zVM_ytUwcMyOY11UBhAaoQ03hHx94Svktt2cU6dNuehT5HsagSQuFqNkzN40yx0iGs-cOUyFQ0Bgon1DVSbsTS5QHpsQ0xYyM53ZyNj143mCLoaDeCLhZbDtpzv7d9cv-txadHL1Pv1nnKX3QHVJJmkzUUZkfrmQCWGYAoklcOMwdm1ID-xXDzShVu_YCG-1SEz1wQxYIiMkVTntKsPDwSjb-FOIp34Z8RL3EFIbrNFhtNBCSkUaVytf7GXJz3TYT1D2HJp-TIJxppa7P_sTiu2jE_jeiAPcKIgQ_xkq00ItGhGr4jjJ4G0WkgUgkqA4qq33d_vIoa7hlgptWoxkyqcqswJMpsXuJZUKYvAyal6T3Pw2DMD9hPIjCzBz3Kr40F-DXLSBswLG3hJlBqixgkLl6Hj2wNy-IhuWQBloSqqbhKH3JViVgEQZ1peI0LQcb9H--WmckJwDtMbNvPPKB4LJFuo4BtIcrn_GBiANu6Pv392jvW22lmU7jNsI31DKp9299aDYUTND0FCoXQIcZha-PRZWTmctKexxPLMKkXn_lL37eMWWgUqvc6sAbWf15ViCRkzgODx21BjZWltxRNoXd1vqkflcRJRzhJ-8wMRclbgb00Xju3LrOic4olfbSqo9_3TP6iVTIIzEk9vjNbtjyX1uDTZ5-r3jMXbH7Yab0dNFITwJRnxEBI-_zHFtidCzUaQIjOjSNaJK_CkVDmEyCFqdbx0lpN39YLxk8KM8RDo4NQckw-er5cvb5bkQJ70CS7GYsLSmazjNHbPq5jNpZQAYWh7XJ0D5pmwKDEED70CRgoWQPPCYCK5XsQFgsDKJ7aVZ68PtLKVrhooDYx7QYDaR7JIH5g3mIQRrRKOtQvs9RGzMX77g6U7O3jfxPVPTgMY8iDdOoXLwO_GtiLci57GbEV8NtaY4B-Boj-obFFlCaNZ9TolYDygAUH5ZRNL1b4saEhMTmvuOKLAXziskPUbA8XgXB_hp4p3LF7Ou3WTPUrUihKYoxMcN_-lja48HuZlP-khpo_14Z3ykhE1O0Vqs-Dfqt4QTKB8lrlHYNKt-7SXc0Wo7FFz4VnyXp1HR7dvAvykVCBF16g4STiegQpr3rXS9W-T-P2Fnq3KHC21Be_xSV3CP2x2JzEFHWPW33776d0umD4z2pMKklWfx_uVIJErkdKfGtOthIm5RfcjWOpRiejPqyWAxp_aD2gWxLrlrAZXA4SZ_CupF0AJ4vKnlceq5sP9SKbV_yXkOeUPjHV2pZ3-uwWh_2MHHj8fVvEsCj97BS2Yl4skcGHS0urKQxgSwbXz_cHLcs_seG5VXpGGXiXH77sG8fFv_fScAzfwp1ubAnPP_3v_wADYU37saBKGMEKnA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.021062&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQxYKCJo17UxhD67TQkd4xWS0T2qjF5PexwTuf-epSc4GK3etQOia3-j2bNhtRFi0jVcxMr3DwNMazXsGlSuuP7UD27Pg)