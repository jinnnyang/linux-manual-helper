---
title: htonl(3) - Linux man page
source: "https://linux.die.net/man/3/htonl"
---

# htonl(3) - Linux man page

## Name

htonl, htons, ntohl, ntohs - convert values between host and network byte order

## Synopsis

```
#include <arpa/inet.h>
uint32_t htonl(uint32_t hostlong);
uint16_t htons(uint16_t hostshort);
uint32_t ntohl(uint32_t netlong);
uint16_t ntohs(uint16_t netshort);
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXoFWLkTNT4qn6Pw5G--EeBHAZdy04FPS4mgxie40lxMCEnzN_y9nWqqllzZs3UoJ7BVrvuqhm_UdmdTVdn1uu7GCpw2UPylTFirJhWMLFJrh9urmfOUmmiMhOh0ml-3blZchyWOYthC5G0PrmiO8bUt66Sur-Q-CZKyy5l_QVOxAmVfjO-oJiQ0uDVRZMurd6ta_3NUgB2MgzzkHbl6O5Gs-zQ8rJzSI9uCj8oRBrYyl2b2OF5A2L5G2otSUKbaBQhawuxrLKiJfNAGPpz-HzEdbiN-PqY4189I9nMARfeZaueLyXgbIXyGfx9BdOmi9xtuxePIDZmT3QY00ybScfkOq9ljgQg3mhoZ-7r33znlvjg6SG-AGJg2YSbbY5yHjU2pEkubaJh3804UuumqAtaKrWi63-m8miIyS5UfutkuaKqsVhI78d92B9sGiBVR56UnhQBjG4Mfx08EuXxzzsPY7iaE91iClBtX1_pbVS0WUB_OGYQjNTg-aO07BsAtlen1ouVf8kesXZp17nMR2vBGW5AbvRjKOhijBcEWPIqyiQ3a7KbwBJq7sNpFrK9TThwAxkNUXQCsHpDFT6Kklruslk2MYIr4-gRd5nBdESwYjKiSIOeYSTkcy0b_95TLKzLXWCegykcFg_8gsU4H0I-Y_co1IaqnV057Deo-41yJ2gZU8V-fANTiZtuYEu8Y5iZ80Sg-iE1iRJrYBml3Bkbx-Gz4OnVBZKccS0SFOyDGTEnpG1ZuPz6gsAuH1l1wcFvxlm8zgJROUjMuSo8le0cMiRZjMzvQlgjxbJQK1wTjF_gAvA7Kq7HA49_3In-BShuA5QMcVYjSQ3HO5m220kzsP0D8DUecibziDchx30GLsmIsTt5QssG2lrZAymVEw3N5yrawkumc68IBmze2e_8kxLY-Dvipon0cdVI_-ieIHAKanb1WHva5KrOGhZ43FME_YqZXPRz3t5xDAYQyl9hyHSu0XKWWqTcSOjULDCglSapmMUbcN1yyouUSdKJnErxwxsAFh8UrOATG1GkUx-gO4aEZeyujKHUcgLE6JsEL-xHwtbuw7qZzkxz1z40GbHzKpMutVDdBvzF1id4U9Xr369omS4uyh-i0XdmkXE2WtJH9mGRYhK0liF6O7Cm16_pe-u8i_Zk1rg9WHky85saqI2wG0E7zKn9vPMP-wtNLtzfG-clfBjqhv2b78ra7eBxLbO4A9lyVlOY9ClKTdKUcRgxaAwzPtKX1hEbX3rk3UKFxutRc3wRxLl929geg60UnIzSELACvb_jLpVOLn8u8oXmADNI_CTKQ34QT_KmMrPLLounz5gBk9ajQX6E1CAjrxieS0vmCrAzaiAhKtxEBvXgmk4MOuhNpHyvqBah34_yBCgIExgoHNLMK7o2sAhVLjyMotAfKeyUJyJYQpI4QCBqNXAe4R3ixNMSzDFbZnOF-nEO6V87x7sLEBJ1X8kjJkm9erXnSRWIi71-x5GszORIVsr1tV20RfVFDDQl_w6FKsKGbZF0b5qomAcDy-QDS90WTsT-1HFau4P-ak7iK4fQcqPCkq9oYirE-StJr5y1UJFHyUG5e8Bxty5-gIwhuZR4kev90-a_Ru_2-Ey2-shSL4PXQTVy6KnlKq5cIwygSqzWioFP13DNLMLHsRXpXzx_6liGxX3d26mhnGaPIBy3KeMir06aMCc95WZ6ALY3yN0ZjA7X5TRnkt-J_EKsHnAk-rCVuqUJGcejUFgBXIZMBrKWPxo6TDIQqOtLJZ_JKw0RTH1I4gkX8r2wv03kvP99PoeQvr-6MQzmklzzc-yUK4mdfL-_SLOtNMLP_EX_7Y_bYqgw03DvqFkIhjbS9VTsqV9NgLN6lr5MO54FsyE3ugPAJtSaqPDOZC07MiAV463QBHLMDUd4tec91cEaSgX6iBf_gHzXJa3JJRRMrnLeXRr35BrqJB-hKLuFa9vRtGjsYpKnlzcNDt1r6QAP5lq-dw7W4hL4m5AcuuuqiUt5XQLukyMnV9D4TIxCt8fqtcz8vJjCKvaEmStBi054fTBejs9c4UDCcgKv--snlVzY8Sj7qnwMVbyQP36pKtj-3MXP-xwl3ROCFW-QKDUrW38AsX-D67j8Dxv2YHGM1OaSNCiA42dtvyAOtkSuIJx3GBozQnqNWTcI7CokhLVRa-0f6DrnXWxYPZ4OImOa_oEtGf78ATEtu_XINdF-h7RYZ9DYQMaaxPPLy7UbJWazRHDHgpWKFiKS_jmS6uHlBF70rL3CXdno73sPawzZACgYMGSCPM26A8QHyxYZPTaF1YqT0XxlBiyf9V_fEPvbIAaixAr0C_dVoK9YqDrJrXc4bUdepoAlBPrRJCWIv-Iyce_vq9ihlcN82Q3BTkL3I_MWhxdpC195JVcrg0UTtyVw1CzAuNhWFJu43oZy8R4thRM4sqbH1VPyEwliYp0pK02IJLh-tn3c7vXIywXhbjiebB8-&opi=122715837)Learn moreReplayLearn more The **htonl** () function converts the unsigned integer *hostlong* from host byte order to network byte order.

The **htons** () function converts the unsigned short integer *hostshort* from host byte order to network byte order.

The **ntohl** () function converts the unsigned integer *netlong* from network byte order to host byte order.

The **ntohs** () function converts the unsigned short integer *netshort* from network byte order to host byte order.

On the i386 the host byte order is Least Significant Byte first, whereas the network byte order, as used on the Internet, is Most Significant Byte first.

## Conforming to

POSIX.1-2001.

Some systems require the inclusion of *<[netinet/in.h](https://linux.die.net/include/netinet/in.h)>* instead of *<[arpa/inet.h](https://linux.die.net/include/arpa/inet.h)>* .

## See Also

***[endian](https://linux.die.net/man/3/endian)** (3)* , ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* , ***[getservent](https://linux.die.net/man/3/getservent)** (3)*

## Referenced By

**[pmdacachestorekey](https://linux.die.net/man/3/pmdacachestorekey)** (3)