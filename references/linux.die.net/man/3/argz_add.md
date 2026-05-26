---
title: "argz_add(3): functions to handle argz list - Linux man page"
source: "https://linux.die.net/man/3/argz_add"
---

# argz_add(3) - Linux man page

## Name

argz_add, argz_add_sep, argz_append, argz_count, argz_create, argz_create_sep, argz_delete, argz_extract, argz_insert, argz_next, argz_replace, argz_stringify - functions to handle an argz list

## Synopsis

```
#include <argz.h>

error_t argz_add(char **  argz  , size_t *  argz_len  , const char *  str  );

error_t argz_add_sep(char **  argz  , size_t *  argz_len  ,
             const char *  str  , int   delim  );

error_t argz_append(char **  argz  , size_t *  argz_len  ,
             const char *  buf  , size_t   buf_len  );

size_t argz_count(const char *  argz  , size_t   argz_len  );

error_t argz_create(char * const   argv  [], char **  argz  ,
             size_t *  argz_len  );

error_t argz_create_sep(const char *  str  , int   sep  , char **  argz  ,
             size_t *  argz_len  );

error_t argz_delete(char **  argz  , size_t *  argz_len  , char *  entry  );

void argz_extract(char *  argz  , size_t   argz_len  , char  **  argv  );

error_t argz_insert(char **  argz  , size_t *  argz_len  , char *  before  ,
             const char *  entry  );

char *argz_next(char *  argz  , size_t   argz_len  , const char *  entry  );

error_t argz_replace(char **  argz  , size_t *  argz_len  , const char *  str  ,
             const char *  with  , unsigned int *  replace_count  );

void argz_stringify(char *  argz  , size_t   len  , int   sep  );
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXVK9mrHhJeYDR2ih4zb-2QC4u1bAspvi9ydkm8vamcUNIbQCtx6ADK_7yc-41xEXAXtt0WhN-Fj7fnjiPFlIG698HRtXnFMlXrIQX6Wpt-itzxvA8wWewsWzy8QGXvn4Zfr_1_z8_zet_Nx_sPYkWOt3wbeLEgstOGUyBErckjrHN6pCL1_0A6l2Z2w9IqJddri-8nPwb4PiI1cWC7sGfLs7bwwHMeM9rtK_RayPrwMSM1XfHc-zlTp4U0-a78kn-jl0pvXV-xzysJB3ouao9uSd0ZnJB1BDHs-UAFeuCiAJdTUyIhpk6QHSG-xfGlw9TmLH8aZFUp_YR2hhBt51U5wL6sWHAcYRuAZEToZfwnV-7hyNU3cT7ZoTLOvtw3i-ktzZJl_drUjceaid1rK5VVCuSu3ZDrWy0uCShj0Qt2Hbr2DRqKVCVICr8P6Vccwv_ksF1NYprj38Vcfqu9sHC6FbBHLMlMr49MDxnkXS9OhbxOMBg62DOz3jM-gs3L9RAswr3g3S5gg51u8gfShoWdrH_VRieBj9Mr0brKXQiLFmzHseoUt4z0g9LqCJDB9rCR5_NHnhYUU5kkwpTpyBzEi4mBJtlBZN69zErPFazbzoNbv2ifdNiMhBUBZDooRgdu4pSBwMp0UH8eCBZsysBUUGrTR4mwiUJefn5FjIHi7ubxL0npfbcixpsawl94wRMR2sX9VENR9mWaov7k_zXZBQ160-14nJg6yql5tz2GDDVHpseDFNzs50KSWMtqvKWZVt4QZu6J9ZWAawFZbQepGdg0EAUtRrH3AnJWtwoXHzx1_0bbKeFhUHWkhT9P0dVJHAXDepjZwvxNNinP3-eFPjIur3BD2yGesFGYnYoEh_eTya3cwgDOQpQKulsqE7mYfP4dzQyv21gXZuRdo9Xn57vLHvFdwNlr6G37VRZI1TmAqGDwEBZ-4bBmfFBU2XwX9h_xOfwnpjxc1cG0XdPzyUy4QLd5sg7eQ7NWCv1q3RsLJUN047efvDwc6YPk1YuAAdO97Jsico5oRIgyxhkmu8gzW3QcLCpvGck_2MGSxrzczfMYsDLgYnXrJwm3D3bKeuloi7cdLZb3lYggQGBIQLkg8RooP2vIXnXUqp44PRboyGO9AhYK-J_IQGusAy09Ep_2EC8Nulj67dSmataSLh9dLsyP2L1ZJKzFQS6Tqfiu1f4DN4QTz4npqQp4IV2bN6A810q3fxjQhkbc6AjWEErFPfEj_s3GKngawcYkDi0utbIxNe-KN8cTKaXmuw1M_a1q-doYd5CKtXl-8-XDW7Y_m-CnnWeT1THXwIRej2FNntyUV1cdO0ST3Yc18sAkuby6R2fWARqDbRvb6hDwwcvaRuGXyAdI6bVJXrSj-jaDZkOwSsWYS7md3Hf6MSBgNjwAyDl6GcP7FfOLTX-gBdNtW9SBHhEdTdpn21KBM0dw6iFbH5o_21KS575xn72VEWE6YhuB0ScUZfzYH8K88x3WzW043PAScKRBF-nHpZ3xCApy9RixlsopztQbU1AkzTh811BXkzKFYj42jWpb1xrv7dHqg54UBJqsT_LDSxH5SQpDJ4gHLaU_hIheDwD3OQHizeDoGxZiHdv3UIzP9kIrbm2P5C7Bl3DxpkJEcnW0aMcpvcw0NEJazUDXRkVNYeq1XJ1DIIxS10qKCXrgjKKM1ihnJ6OLxvc4pknM-EEj90qr3YlLwnilHdDOIYNY1c7YY2Y-EdV33R2WvzzST8tefXHg0gIgFNVq-8ljcfplkcf7ssKRzRvYLP9bA673ickEDY9NoVnrTQ9QZ-2XpDGEJPZq1AcyEYJjOhPlHUSY-C81jrQwZCa0kxUWgdwutnZgdrIN5s1gpO-Ins_-nrzRYY0gru2Q__YdPUgwVkmrw8EQUeb-hvl6CryONrOIKwSiWAEeJfA2KRuKp9ngJu1PVOhQgNqR73VomKLY8hhx6LhYMs8I0D7MD0GfkTV5cZWA30aZuqjaaJ7_uKhlE9sB6iee8AC-z7kJ5bfpIOKWRG8YGbBBdmhNSpQiwcu3XHdBjPkeE3xRiHPU3XR6RIKSN2IzVHhsVvG4kd7hpdAEWjrlR-WGNg45Y1187S-uxO3rPPyN4KERtGYaT_yQfqHLMBCXN0UM-8F53lHLNm8PaoA6cqVvjs3Y06cpEQ0zhr99dd_jXgDXFiRG_WOikdBVAbpDam5FDFaRoLYBySFTTJ_IQnTIbkaHbivSj3TI1NX4J83lurHWNqZI0DA_D82C_4fPuU6JjZDCMCJAPh-UMfNRlq10kQZsaWXHiGGHRbXuZFdheANv2iNYYp-VvJ3P0bM-aZo8Ot89UxzERjLIuuyrpCctXrCdgpjw-T-xQBRBlEeQIDkQfLTs-g93Gk2Pez4EW5t5AhE53YT71omY8tUzMztVfSj4Vv2cz4MTvGKLPgL5bfktSVmPPO4lRkN3eyDdCMY_YNo8rVdSzvBGwoVnBPf3seLvF6c5QLjt-bfsmff8VpWq_KluLUBCv7YN&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQpjqTQMtrqpAzajf1ustsvxNHyW9QRVWxhMYOjc0YXkE5Otf8Iu2EiAuId10sdIcVpRY-rkDcjDivuBm7YO9jZBBDz8g)

These functions are glibc-specific.

An argz vector is a pointer to a character buffer together with a length. The intended interpretation of the character buffer is an array of strings, where the strings are separated by null bytes ('\0'). If the length is nonzero, the last byte of the buffer must be a null byte.

These functions are for handling argz vectors. The pair (NULL,0) is an argz vector, and, conversely, argz vectors of length 0 must have NULL pointer. Allocation of nonempty argz vectors is done using **[malloc](https://linux.die.net/man/3/malloc)** (3), so that **[free](https://linux.die.net/man/3/free)** (3) can be used to dispose of them again.

**argz_add** () adds the string *str* at the end of the array **argz* , and updates **argz* and **argz_len* .

**argz_add_sep** () is similar, but splits the string *str* into substrings separated by the delimiter *delim* . For example, one might use this on a UNIX search path with delimiter ':'.

**argz_append** () appends the argz vector ( *buf* , *buf_len* ) after ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . (Thus, **argz_len* will be increased by *buf_len* .)

**argz_count** () counts the number of strings, that is, the number of null bytes ('\0'), in ( *argz* , *argz_len* ).

**argz_create** () converts a UNIX-style argument vector *argv* , terminated by *(char *) 0* , into an argz vector ( **argz* , **argz_len* ).

**argz_create_sep** () converts the null-terminated string *str* into an argz vector ( **argz* , **argz_len* ) by breaking it up at every occurrence of the separator *sep* .

**argz_delete** () removes the substring pointed to by *entry* from the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* .

**argz_extract** () is the opposite of **argz_create** (). It takes the argz vector ( *argz* , *argz_len* ) and fills the array starting at *argv* with pointers to the substrings, and a final NULL, making a UNIX-style argv vector. The array *argv* must have room for *argz_count* ( *argz* , *argz_len* ) + 1 pointers.

**argz_insert** () is the opposite of **argz_delete** (). It inserts the argument *entry* at position *before* into the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . If *before* is NULL, then *entry* will inserted at the end.

**argz_next** () is a function to step trough the argz vector. If *entry* is NULL, the first entry is returned. Otherwise, the entry following is returned. It returns NULL if there is no following entry.

**argz_replace** () replaces each occurrence of *str* with *with* , reallocating argz as necessary. If *replace_count* is non-NULL, **replace_count* will be incremented by the number of replacements.

**argz_stringify** () is the opposite of **argz_create_sep** (). It transforms the argz vector into a normal string by replacing all null bytes ('\0') except the last by *sep* .

## Return Value

All argz functions that do memory allocation have a return type of *error_t* , and return 0 for success, and **ENOMEM** if an allocation error occurs.

## Conforming To

These functions are a GNU extension. Handle with care.

## Bugs

Argz vectors without a terminating null byte may lead to Segmentation Faults.

## See Also

**[envz_add](https://linux.die.net/man/3/envz_add)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVhmsWkLsBs2EwQc36nX9SNX5tORxwRga6a9OaR-Y0r4cSMMJDyv1CnknvwugbtgfE3ST1uyKrGP3YLKi5FbMLx4cv86NxdRsuCKzyVrFYCUJ_3kvBr3aw3IylT7MEkS5V8_Jbtgx8sF9NTW8RwJABoUr4I_qVZdpZl3xlHuURqAQYf8o7OQMWYA9_-ItDUOmstJeIqW1hwGrY-TMwNueGZjsheckUko3t7mmMa8VNPkC3lkpOQEoxIuAHopcaNTkJaad202iioUgyympj9ufF5fJnbr6_sNA6FAZ10kf7afUjJhwW0py8_klr6mTzLNzwsbG5Z6UXKc-Iv4EMoe99tZ0vW05ARWuoJqBUohUeHhJosmjHlS8Bo2flPMNBaX-XFdzsHZM9K2U812NFgJQR4pJIDSdS90WizPBC2nM6-5Vc3-ReXM1vUFYcpRYvIep03ZDCeJaa9L2MeTq2Bial_choLq9HfiRFhdCB-6tVLabXTkYqIhriCCS4cF-LXKbr8zna_cKFRWVXxGcoAp4jDzARE2sWn34Ro-N_sFeU3vlEDt4AuazSmP9T7jFywg7aa6R5whVI3C-Bpv8xBwR5D8QcQhOQznFbnZe1eRx89lDPsLOD4-Ft3e3SMIqkGCrCT2W7f9N1CSUFetaXWGbdClRwPh9hxCy7JJ39oYzL_sArKZffBj5f-K1x05qJvZ9-vFPphzdU2KFPEIUOR1BKIp_GbOE1kvhppWN-5hCCkn7couXYKWBLDaKeBT-M3WnXvunN2Ytpt77FEsocnNSpdkCfv9E9kswFbbT4yg6eu2vSjGpl1xSrZiS8Fv4yv887Bwv00g6F97NK56mXkYc2U0UHYRIL6H_u8oLEx1HDCaDcvyUrbQSEz13LjjBrlZ2Kj7tXXATxwT_9nV7fOuitWm033uZ2-KfpY-oIlCuzkJTUqOQGxuYzIXeNZCQmUjGA5XKAURxHnv6UurPRBooJEuG2jsvkWOe5WAfpI7u0txR-wg_lvUMhllMzYTnfdDqMHeEFfdRTXfecOK0VTqVjhk3OIQ9HQhKdm8KXP7E9xYe6TAmzzl6xvGJk9yF8IVJmsJmy4ms71ZRm5xiqvXz85aPnP0ReWAS6AucUBvXgC3nqpw74c4QX70Ns3dllHrv1bDZCitJjUbt6xthrqN-iDtci46n1DLcVfPVwfaLFAbaqCqs67lt0SgaChfeXgpop1w1EkgROuwR2IzDqNw6jLTBBuamaGQD2DTbJgcpiBZxA00WjjZg5Ks9w_BXmigtxBTaGAMw1nVWlfCxNVGZ3nSKsVoOjurRS__BLzPpx5-VOsKTFNp9R6RNo3nOqGk6D2HPJwD0Ici_5e8rP5g7lwN_5laWxDObWXxFA0Qj4EsgK9bNGViNSml0VZIrOGBr-bCIZIfEteuoc_E7knDcPg59lRg-LiAtX-Hk7nhEQmk3zCoP-fkJu3pLkw-IBOiJj3318pNELEnE3zzbEwUwTwem5fGSk9Gdvgh2ioDaWqJUAz95sb1gC_bYrRPN0ltOwOWgCGxDUQUk2qbpn7bNax5C4dk3q6DmwKHBcpdUPggMlGj583w2IZVEO7_XcUJ6GO-CzES3NZNm8fxMXylfl2Ns4B_drD4fWDiVYffzn6voNw5e7cXXi5Zo-Zas8mVZ2i7cV_b1GBKlS9D1htZ6h2a9TQ9ET5qfD9AnWHy888-ZACzeLjlONZ3kLwfr-A7n-q8P6w3piZMeiKRmUr9jAZz_zX40iQ_BwIX0vbdbphw4zOCWmr1fYVrVG7jDJORhmig2P37phLE-sUz1ZOPLFEO7Rg1vyeWxLiHewFCAnm86ZmGAtIXkvr1qya9jXxKLCELfht4qKfwgoiKZjWNSOe7zkhbAVb_v6z0ArOvYs-s01dKUOcDOYu_pXBDS9bZjJnKEdPAAjuJMRYl_ktug75uXvB4R5NyvSFGaCZA2h38_saqFjGSy0gajgfwOrY_0Kccg4LygxFg6PF4JV0q0qqvwgh4ihuldeFYnuhzegU5qWZfPniDjPBdQmLopV1P46Q_t2Y2kY92HyVXUgYjv2BW9BbXrBtFKzgMQp8eIddA3lPUz-4Ikvg3AU_mO115lpdEIVzOtQtVRd0mSkRdgYzz4zw3KMpro_pn_ZULGakggph672Xg-edoYYlNUZ94Bl0FF_FeX7Na5xaIB-ZYDTqYKQkBIKiluQm18Kv9n8Ux0ZNEbrtusiGnbTf-JxrGwwpzHg9bbppXoREOxnBQkoNHFT5eeZJslKt_np5u44vt_TTFXKcOS2Pwe0fehcMilrJ303aslaTOJB_Uq9XRBGkexPpBVG55zh3sIzY5zFWifYMOmeG0R09XPKKlk68uXCj6KL-1_JsFOS3Ajx1hMQpAEFbKlJt6s7Wb2W6_sr3aleC-1M7-esCzV960bu7lHQpz_L7jU4EOHxe018Eahe5hnRT6GMPCiw7X25MJlD5xvT6HKd9j-bNTw83DYZEPDUvRN7JerZdQswr7T-cfg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRPDyjkfbqrvZb7AHhym1nk2Q9arT2hmNocAoJwClYBLexguFzYt5w1_x313DYhAGJQHZIufuYnBlQ4_Xgx6HwD17ZyZg)