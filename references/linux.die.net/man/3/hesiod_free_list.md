---
title: hesiod_free_list(3) - Linux man page
source: "https://linux.die.net/man/3/hesiod_free_list"
---

# hesiod_free_list(3) - Linux man page

## Name

hesiod, hesiod_init, hesiod_resolve, hesiod_free_list, hesiod_to_bind, hesiod_free_string, hesiod_end - Hesiod name server interface library

## Synopsis

```
#include <hesiod.h>int hesiod_init(void **context)char **hesiod_resolve(void
*context, const char *name,const char *type)void hesiod_free_list(void
*context, char **list);char *hesiod_to_bind(void *context, const char *name,const
char *type)void hesiod_free_string(void *context, char *str);char **hesiod_parse_result(void
*context,unsigned const char *result, int rlen)void hesiod_end(void *context)
cc
file.c -lhesiod
```

## Description

This family of functions allows you to perform lookups of Hesiod information, which is stored as text records in the Domain Name Service. To perform lookups, you must first initialize a *context* , an opaque object which stores information used internally by the library between calls. *hesiod_init* initializes a context, storing a pointer to the context in the location pointed to by the *context* argument. *hesiod_end* frees the resources used by a context.

*hesiod_resolve* is the primary interface to the library. If successful, it returns a list of one or more strings giving the records matching *name* and *type* . The last element of the list is followed by a NULL pointer. It is the caller's responsibility to call *hesiod_free_list* to free the resources used by the returned list.

*hesiod_to_bind* converts *name* and *type* into the DNS name used by *hesiod_resolve* . It is the caller's responsibility to free the returned string using *hesiod_free_string* .

*hesiod_parse_result* parses the result of a name server query into text records. It is the caller's responsibility to call *hesiod_free_list* to free the resources used by the returned list.

## Return Values

If successful, *hesiod_init* returns 0; otherwise it returns -1 and sets *errno* to indicate the error. On failure, *hesiod_resolve* and *hesiod_to_bind* return NULL and set the global variable *errno* to indicate the error.

## Environment

If the environment variable **HES_DOMAIN** is set, it will override the domain in the Hesiod configuration file. If the environment variable **HESIOD_CONFIG** is set, it specifies the location of the Hesiod configuration file.

## See Also

'Hesiod - Project Athena Technical Plan -- Name Service', ***[named](https://linux.die.net/man/8/named)** (8)* , ***[hesiod.conf](https://linux.die.net/man/5/hesiod.conf)** (5)*

## Errors

Hesiod calls may fail because of:

ENOMEM
: Insufficient memory was available to carry out the requested operation.

ENOEXEC
: *hesiod_init* failed because the Hesiod configuration file was invalid.

ECONNREFUSED
: *hesiod_resolve* failed because no name server could be contacted to answer the query.

EMSGSIZE
: *hesiod_resolve* or *hesiod_to_bind* failed because the query or response was too big to fit into the packet buffers.

ENOENT
: *hesiod_resolve* failed because the name server had no text records matching *name* and *type* , or *hesiod_to_bind* failed because the *name* argument had a domain extension which could not be resolved with type ''rhs-extension'' in the local Hesiod domain.

## Author

Steve Dyer, IBM/Project Athena  
Greg Hudson, MIT Team Athena  
Copyright 1987, 1988, 1995, 1996, 2000 by the Massachusetts Institute of Technology.

## Bugs

The strings corresponding to the *errno* values set by the Hesiod functions are not particularly indicative of what went wrong, especially for *ENOEXEC* and *ENOENT* . [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUQ9W0rNg-Eh-8Q2jRSgE5jSpRWp2fjweHdX_BdSUp6C81TCpe-_9GKqUP7TV20MR-AQlarhR9H4Va0DYkkIysgk9FlXgWHK_WZPcfHYDVQe8TcgmTrYejXm28qaErZ78-nYtkHkSJSqUAezxLH063Rkiv2f7QqHLthAVb6zKdNN19Wym3M_TjEtqFnSzsXuV741MqvWassIWT5R19-O5bV2a-jyJdY718kJ-M7kvhWQzjZCBEzvS4BzBC2zAB1-yiH19_u-6q1QrqeO5wXr7Rht9T7mE5iEDtBTZ9qF3pE08D0g4IOcNMYPvfXGu2Pyavprh8REZVoJE6Y-sQkyJgatG8GJZ8vwI5foZw2txLa-E4ZD0BWTRmV-fDmsCq7FWCrDBKHfTK2uly5hVMJbzbLXp-xNmCIIOB6GLjMeKGfBO1o5_i_DaT7KvBJD6_bPaqVtHRgC5ClPsc_7UYWVI_AGBO-9dn0tzrCNRLIM1M-RvTIF0XgXtot3Ktx-3nLIOCFUenjhQfLTnPvUpnllNcCjUEfLS3PzwwYwTiuHCL_Al4qMnXAYiiHp3KLFn2uYMznwaGhqG_k41ey8cX9TaFyjoZe6vTDFN5Fb93Te4DsIbbPohC-QNZ2veb4tA4yJVpX3RaZ52trbEKCr8kprEpcBg-vg8tBgEf_LLxUh6Vqykd4Elg0bd3dgf7RI-t7ygepL7vuyTjrmqyo_GoVjRqxXQGOpG9jWPRc-cQD9WQ2TLOV_gh9tB_6eZGRQ1tzNtJOkgfKrz0YZsq9Ql39mKS0pmLErUZI4QOX7HmLSDQbioTfWyUuznlleaiZn3L7-gJ08TR0KJxXj50VDIgNtUqP1WUL4gv1KX2_jkkpvX-Fote9vbTtCkMac4z0uqzPyJs_C11oEt8Vfy1jlcXoHNe-BpO3iuHxOCFyow5CFP94dswiz8Zl-uVwwuWt66EFBEZHBVjWdMB9PWzZIYuz135z4I9yXd64rlh8LT6SNI_1_TNro0JRVLtJKQXH3rbhXXgd5aHELPAGARCcQ6y3HKn2Oz9X6OROUlifa9onN52liJYYv1o7jP0s2I8On6rm9A7W1hCL0CMajiL25x--A5mqOpzNz2K0L7NP8_XHFkW3bKu_Or73rBnUeyt0fuK3qkFIev6COmH6GS4IBbC1FNGrfCibkIU2kcPDEutzkzjSYmCOW9p4iUXGJRdwle9VgXbRU-jFLvxU_2LTTUkaGooh-tmXtqeT60PM-EL24llda-SEntiM_cs3HuPL-i40l5fB5foPvyYGMB9JPBTphAvUIXB8fnrRb5-zxovQ3TogfzIukHcFJkVKKgcLxanExZ7XAOICmAlWWpoh6Ffz5YNa4rtoBcnDnd31qMcW1z-51UyLz6VDYyBqev0F0NpW3e2K8tbsPv3C54b63VOXl4wUNDmeFAxOKbV3FDTtdAOCzC9zGhkNSH2X9v0jDWn-IVIX4qFCxuwYOxJTXKoXtlUBpn68J7FWn3QN3A5w1B9guVNSHf-OP0SIn4pTFakKLt9tk-hvWtMscEEvh5j3dk0TOaFRmFepipd33hJxP4mDNovUg2aOtFhAoxzEKLRkgtUhhWL2XJbaXyBFW6ydRLmZv07YyfmBCEImEjs1MGOt1KyL9F9E3MPTysyueuy0YxDUjuuyic8niuUR77MHvwfe5Cmr79lDCuAeqNMkQ2-ac9l0J5IKI2Pk-nmK_tzzKZZPWrSsYCYBEvSK-Djgp_raMls2zAb1zU4Yy-h2yW6tMgP6RlJFBEl_hnsl7cp3SuENFlP7u2ZDEknLEEunWKzzVZMyw74hOK4bGe66HVy1Vrv2VBd5DwSaT3NoRMhvz9nWRHr8kdkFdFi790JTL2zipao64kwHJa4Sa57UcW4KOMta-hGLjJQy9xFXurVBPNto3RudlKs2zhPed7n4eRqjH5xqfaCwmUs7NPiAino_4cId6NDrLFN4s6HoF6etnveW3O4IbWh2-ZtnT9O9JSCOcegJCTx4x7uGSapfF1YmH-y7QuQGXj2YELc3TtzKr8LT848HIVN_99YYfzsDERItt5YJ7mVRI_Fhej8hwzorNYxEVnUvWJiB6dCNoNz6wgRKKh7EQa5TgNMad_gTDljPu0JjOhIyz3uaKgiblfCCKfmKMWXaE2HxuPK0UjVde82FUuyfNzGXJ2Y2BBLNxpTbP85yHvSfz-q1WGoRalBsuI6PDeFEjgwwTWc-m59FtHYw7Yt5EvyqUGEVos4SGzyNrmOZnwLMmxYKTGnxdlP4wBGhGcruBEzdTh5xRT5uXl-o9HIBtx1z9HdxQU2sKH0s3OLHOfDVrJe-M1Z1eAwhV9inCacJUIv5cjrfNdJAc_wsEx7Hl29RZ0hZB3mT_qg7LUf6rYjhulgeUW5VcoGj1ELC-6l7zIQJT3-hHwa2-zQKNlOCzfuYvfwSjOsffpjNpg3HFlF-YC52xGLoyTs5jg74XR18yWx-OAq2wLxfIFTxXTg3bAR9N1Jl62qt1GhB&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQI5NSAjI1cvbxKAQyx4-I0UBjQykFbShWt0D1DH5rnhA6xtHgirEU_uAAptBTuatf6C_DB0uoVJ-Rm4y4M1b48ckOgsQ)