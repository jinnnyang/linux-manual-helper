---
title: xmparsemappingcreate(3) - Linux man page
source: "https://linux.die.net/man/3/xmparsemappingcreate"
---

# xmparsemappingcreate(3) - Linux man page

## Name

**XmParseMappingCreate** - A compound string function to create a parse mapping

## Synopsis

```
#include <Xm/Xm.h>
 XmParseMapping XmParseMappingCreate (
 ArgList arglist ,
 Cardinal argcount );
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXLbKfZBiEHzkYLtoMA7EnFO6U7FXrNp9KXNSAW3Noa4d4t70DJPPxnlx48JlE5ji6Vzp4UOmGrGH-zNJXoj6i_EUaJ4CFu_W3atwWqLgB6-_yeih0mUcsBwI8DioRVMdz1fyYK-MsWn4A3D8Uxkk0zK-K88tpeEXm92pFBvLXXIUiwA1SX8Qb1nRRjeQaEmdQ_hcuBJ-5FhT3lbTp-HDc_7vMYc287kOodJf4BflayVafpkiirGU0Xm-hztTt-kRKo3QJhMTupVQa8F-u8WbcjsRAupt6lmlWJIQEaGEVplIJEtjhDdn5bKDyLTkSQqdA0XHxSZpxUB8pXcM5r6Un9zkAvaQ6vixdOigRVkgTUyz9YRas4DMlYrwsJxOCzDFMIeL_NZRLmdGjQt8EbLsul4seC2OPD6PtYCtx_kVi4FfqWVppbs3HGvO-A6aOR1hvQpCGgCxLJlS4J0WmKXRFfZZEYkou-dIkEsc1S8zgDsdz64bluurlpAdvLJDSfH-6LDiWbPIM_SJCci4zG6oJmnmelb8fzUoyI7KlcY3HXayN3TxsKmFlupGDhiu7NQ6wUSXKBW384IPuC6NkMBkpHipGUTZJ-5zdM-DhcskB3bZCr75i9LJ-s-UIfcHOPXjfNsU1FZeEavTpUNGAugOU4PxqvFSpKNW_V2iAEaoKM05h2nARhmdWMnYIT64lE2S_rhyHfEZrZuu3ZtPmBznWJ6aBQLLeFXTD048fK1cPl1lFK0ZTju8nW3GNPFbwTNZclJjMm0CW4OiT0ZuKDtVhSJQ5i1I4P9vburheb3yGmOqX1pNyupBb8tLqZGQVb7VbA7wI17SDEjEU__RBlzX6OawTvIahE06jF1Wr3Eg5wrn9VRSCIq8hdEE3qebytmhGaSA8UPpN0BcR6Q--0ayp16RCpOaZBs1e4Ufl0ORZmQjnlOd3D__es1vJkc82Hox1R15IZ_DxKudyKWsfUv4G38fVhtgrHOaYofopsk0kd1boGXsc6fgQXwL7rQDt_5qT3jBE_u_3U_IT4zj5y9DbwHbua4Lo_sutoObSWvJlhAv-0HsWBANWWgSfg4DqvReAq62FsoOGFqGOCx5BlDwlK5BE1q51CVP0JdKWJjGVw-i75qGI-cR2GBtqliLvG2vQ5-_gar6dG_AXltma-FS2WwihqRjikrXzNt9Iu4_Y5-bWzO2PV2W9uXrIWXnPqFYB-FMu0kWaD8JrVuWhOB8SV2APEUr3dcjRSKl0AOpJIwndPhYfbvf88vUSkkldJkXNUbYy9_n0QpGjc_8tSYv0zx17zdFnRyokuoYcojKS2DIoh7ChIVSUq592ounni2FEmLZYHEmAKlaJTXwwEi5JRUTb0cecRHo2rhW_ss8zJvsLl6eN9_F_-v0bTGw0yz0VW8EQ1ReZJKG_Bl2AS1XgL-SyLHIa3mTkV7X7K7zUZ_zyK47UsqCCK8GD89paFOyOOC9YFaoFXWeO4rPtAyfsuPQraGELN2z2A0wnP25pmTIZKw9KDQrnoesHv1cxkFVbtOxm6UFft8J1Fh_1cdqcbxtQgD8iPZVN8TWXTNp8kSKC56HrN65tRIeie5afVt2252OyAqTCyOL6pFPRCcQSzaLrhzKfL5rjIpbqZSrISDolwc2pTGEmds7pSlXCO1xjRYv49T8yG1nOYVdWW-3mPQbVP5fwL1ZUTSNBlSwMWTwRnhdsEJuO18eDL1M2tuZAlAm-w3QhCn1jYzKU4E5jVGP0AgJdUaX3-V28I6vSjlophYDta23kgvYExaZ2nmb-tLmwDi4qtPgT0jaBOuZpTmFbq8E_CfwenmSrphUk80pprGC1oYcmF3oOokSRvEqn_apTThTAT07neBphR4cydqO7Sv-1HY7Ka5np0EiD7bq4rnD9uHY8JssyH4NoRldOd5sl0tcowDIoaix3MZNQBPgkiAIYohepX_onQQMrPQFmDsA32gZh-CRQm1fgvqfj2nYDsej3UITnzl-wDvfwm3kkNlY_QUmk_0Si5L21yBM0h0fzSQRabgDTExZ-DfCDSlGpGMlLRbrSgd5KhYAMRLPTzN_83YZ_eyi7T0Xw1QwQnh3jQ--cOSs7fnw6ONB4qZyU5CQqwLy3zT-wKZTW6qitpHB6YxvnYl8dA1NYu3myf9LWnHSQPLyQC8u5R-C_svgy-lznysSrauu_CqVYSEm6FD20UZo05nD-WfTr_HstsAvuUlgnDkWQNZkh3Dw-7B1zfE08e8rgHyRTqA7cYvqxSwFjkeqzuIDvP3G2qUsRem8e8jVE1wzKNlWpo6Q2OrPJ9LjXMcrBA8vNp3Zej-3LDTG6i5JxpEIvedhOydjFxAT4J2fWxVwd-CqjD5xaQjBrxctgn6zk2mWJjHBs-5SWP7x_ohEHOaDNiDGr56FLJVmNO_YoIiMpHIFiagPAQlQINY7wDopBoSa-6zsnDfnfC919PGwbK6q-fcD2otjO5cfo3UC0JZl5vG-p4VLdtWFnHAyEr45JzYLh2c25Uf7ZHzYMRp2kWbuPrXRdAG9KA1kIicG5dqCWL-yFP5L9YZyBYphiwFKHVSiA8ojSen0tOGao&opi=122715837)Learn moreReplayLearn more

**XmParseMappingCreate** creates a parse mapping for use in a parse table. This function allows the application to specify values for components of the parse mapping using a resource-style argument list.

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of **XmParseMapping** and its associated resources, see **[xmparsemapping](https://linux.die.net/man/3/xmparsemapping)** (3).

## Return

Returns the **XmParseMapping** object. The function allocates space to hold the returned **XmParseMapping** object. The application is responsible for managing the allocated space. The application can recover the allocated space by calling **XmParseMappingFree** .

## Related

**[xmparsemapping](https://linux.die.net/man/3/xmparsemapping)** (3), **[xmparsemappingfree](https://linux.die.net/man/3/xmparsemappingfree)** (3), **[xmparsemappinggetvalues](https://linux.die.net/man/3/xmparsemappinggetvalues)** (3), **[xmparsemappingsetvalues](https://linux.die.net/man/3/xmparsemappingsetvalues)** (3), **[xmparsetable](https://linux.die.net/man/3/xmparsetable)** (3), and **[xmstring](https://linux.die.net/man/3/xmstring)** (3).