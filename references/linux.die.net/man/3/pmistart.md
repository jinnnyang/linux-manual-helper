---
title: "pmistart(3): establish new LOGIMPORT context - Linux man page"
source: "https://linux.die.net/man/3/pmistart"
---

# pmistart(3) - Linux man page

## Name

**pmiStart** - establish a new LOGIMPORT context

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiStart(const char *** *archive* **, int** *inherit* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**pmiStart($** *archive* **, $** *inherit* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiStart** creates a new context. Each context maintains the following state and metadata:

• The base name ( *archive* ) for the physical files that constitute the output PCP archive.

• The source hostname for the data that will be written to the PCP archive. Defaults to the hostname of the localhost, but can be set using **[pmisethostname](https://linux.die.net/man/3/pmisethostname)** (3).

• The source timezone for the PCP archive. Defaults to the timezone of the localhost, but can be set using **[pmisettimezone](https://linux.die.net/man/3/pmisettimezone)** (3).

• Metrics and instance domains, as defined by **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3).

• Intances for each instance domain, as defined by **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3).

• Handles as defined by **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3). Each handle is a metric-instance pair, and each metric-instance pair may have an associated value in each record written to the output PCP archive.

• An optional set of data values for one or more metric-instance pairs (ready for the next record to be written to the output PCP archive) as defined by calls to **pmPutValue** (3) or **pmPutValuehandle** (3).
If *inherit* is true, then the new context will inherit any and all metadata (metrics, instance domains, instances and handles) from the current context, otherwise the new context is created with no metadata. The basename for the output PCP archive, the source hostname, the source timezone and any data values from the current context are **not** inherited. If this is the first call to **pmiStart** the metadata will be empty independent of the value of *inherit* .

Since no physical files for the output PCP archive will be created until the first call to **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3) or ****pmiPutRecord** (3),** *archive* could be NULL to create a convenience context that is populated with metadata to be inherited by subsequent contexts.

The return value is a context identifier that could be used in a subsequent call to **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3) and the new context becomes the current context which persists for all subsequent calls up to either another **pmiStart** call or a call to **[pmiusecontext](https://linux.die.net/man/3/pmiusecontext)** (3) or a call to **[pmiend](https://linux.die.net/man/3/pmiend)** (3).

## Diagnostics

It is an error if the physical files *archive* . **0** and/or *archive* . **index** and/or *archive* . **meta** already exist, but this is not discovered until the first attempt is made to output some data by calling **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3) or ****pmiPutRecord** (3),** so **pmiStart** always returns a postive context identifier.

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmiend](https://linux.die.net/man/3/pmiend)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3), **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3), **[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3), **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3), **[pmisethostname](https://linux.die.net/man/3/pmisethostname)** (3), **[pmisettimezone](https://linux.die.net/man/3/pmisettimezone)** (3), **[pmiusecontext](https://linux.die.net/man/3/pmiusecontext)** (3) and **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXJ2plAoVRw0ew24VsFamktIo3DB65QJegRogmVCeFSSljJcyThenWG91cfZeOD-18hS7sHeWmvj-EF8hqwDq1xkxWYFaodtX-uNwcR-4GAvVAFG3Jtnkz9hjyoJuSNSkOFDKoyStXotBBlG_pym__0emz1z1xU3KXVGNRu3KQB1dvhqbxtL5ZH24j0B4tuzLvqjbk-0yN6DwKtwW_BlremXLUhu6mfDTU_2noWoLMHk5kQKyykDCs3hbY2RYAchSdxw5JVpChfe8xSJww_94Ive9i5H6SV2SFkDc1s7qSMLDintBKxg_0aLAHElf6dbPaJIcKmIPLCYIV2P3n_OoRtWH83-aJhCcBOFNUcwDdQbL6XY-8r0pU0Z2z7Jkz7A3pyHbT5wirZT3Lq3tjGpaTOUpnlLP-e28E1WHx2-C7uWjc3hOlXuRTlw_yr6ujRygiFxtCvwhGk6g7Y6ZaJ8E0p3lGOtMZ2EBIUH2Spr-4v_hdmAE0wvY5_EnRh4KvTf6V5CSFr-PXrlozVz3y6RuHvkb2OQqtnIKf5brbJTpYnx4Lb_pqa_noXqnawp4TS9_e8WICPB3D0UZhzrQTXK3U4AHuM6IigbETKHP2SK6k2sEsQqqRBQfKzRMtrqr8CSTodb2zmiUiJ7DPjZrle8w3gloidun-B4k4mqfG6yu4lFb0zgMn1rm65In8Qy2TAlGJ-mZTPGCAb6LCylV3JfDfPI6HcTHwHFZVntTuO4To-89ZWtOUVO_m0qD3-eC-f2LBYRvubj-3kKvOKQd03VJ4qG1eRHyyznGVpHR0Adokv3_ScB4O9A1tLEX13eF7ksSkiw7rNB1c7HOpKhQXhQDOM0blB6BMqXBh0_K2lcD0wopFR6c4i0YOK4nFB3aJXZeHK0TyZZNSlD62vVuel3nRM-asT4n_FdL0qjRYcJxmp30qoSJXWt9a_Rx2n28HWOKO-L7XCJQDFRJZhLDuZj8oBzjEi0whqyUa6dQuFItONgFIM1FdZeiPdkcZeNwX7PChuV-qlnRDl-CPb3dno5NOc_Z-EioFp8ot3w3ur1E0BgWU69zvOyz-d-_hSGQQ2WngfrzjN_ZPWC6Xd4rf0XYCxDkDKS3KVmCsCiAi-TmljSMqckznP4MwzABdJ9fwOtEkbGg9iKZactLIFd03ZLiJtd7WpkWYxJvdLX-3cLkdViuhIrVMROuCs2PP8fB3J0IfX8JKW-70H6aTn2QtEseRhDTZtcXm2stLi905QlwNTWJ2eiuXP4UWBk0hzscZMEYFJV_x3WxBQq2cluMAI_UMjbHqe9RYCbMq9sQRS1P_1ECA526xZZnntfXCRoXHLsyQ1doRHKDbfy02crXZ1JSX36iQb1FlIU0uZIljttmG1_3dKOFBeHlR9iTx004ezjo1Cj6OCYRaTiZU5vaDnsuw6XZ1dvz5uFrN8asmZ2pQ7JCDup360tuNR08ooUP-DU4-8Joy_WW_fgWGkDQyNEDd_fZSbizUGoYLjnsRD-99F84uRKCSIshgurXF1oQo0aHLA6nLLvlfJeY64rPlUVMp4USmVTw09u5Lt7W3bjkjktMDkGvQIO3jnVm_rspmN-uY9-3qv6O7hXyc-aO6hRgRF-XktYxTXRnqiSezKLDqofmGs1sGQBkRGkBVYbZTHPcHCNPBcW9btp5G86sWqa_WF0T0XjXU0pHlKaS_Jj9oGEYCvnHUDO7sMSBvLRado7HSRe4Hst-zaSfrEjqIb6JUFOw53PYe3CBR_GhhCBVWG2gmHXcvz5QYJtnWkaDOVO8jxX9CHxwldCqkH7L7NCiW8rMgYKIsmkTZQHah-Vf41NX_TGvGsi2RfCr-BdufxyP_JSIOQ5LSd-LG3GbL4eqZMCY3rGvBOD204PDWYyF6Jf-kAyW5BDFWK9jSZe5ixnuf0GkUpKfX5pdm57j0l4MBv3zWjVdYwiMw7uSDhIA2of9M6hsCDGzvRpHdtrUTGcRXDhaa-jUYC_h0E7stxpVcu-KckObxs5AA8W0FczJjBm_mCegQ19GUnGGs5yPziMHb5c26k1X6hmmygKYBaHaapdShGlrFmpxzb38AFwcXzKLdNLz8dxDGpP4Zb_JH8u6Il5zlgwO_wYjMq6CXiTKA84pBmK7xhBHgNgxAlZrg-bc6vAcMtj_URdOCW1VUaozJuIWG8lNN-c0evv-dEBaPdBlyiMJDjI8bV9qB7VhjUePMdw03hQnv0tjuQYTLuREowBrIZ0oakl6RgVPPRv-GelruY_Ddohehiii_YoRpN5yzK4QxxjdAvt6Cs3mspXsTEywkoFrTcMUM557_Yi597k-Ol-5rDHP0fAejfWwPnopa9eCicbinSi0LO3zq8zPdl6E0jMoBBl6h1SvzZbzBpPWgcTHcadyoWoR_0WapNoh_XiQQkFOLhInl8JccxM47AqjEIIvf_PSyFnH-2yNOMQz0-GBjPza5HefzrJJZiMGIQ1nzhOEQDvaWQzJDyEtheA3Za56cmfIzo8lAcxnCpa6Fjzk-c6TReGw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaStcqNq0YAMJwqP4IqcUXxV7lZBaWnXJXw1UuLsj4GFjU_B4NIEB5H5DuIGHYoX6jYY5AT4ggHm5cW0iaYKRd-pnbI0iw)