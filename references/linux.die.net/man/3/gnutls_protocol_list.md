---
title: gnutls_protocol_list(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_protocol_list"
---

# gnutls_protocol_list(3) - Linux man page

## Name

gnutls_protocol_list - Get a list of supported protocols

## Synopsis

**#include <gnutls/gnutls.h>**

**const gnutls_protocol_t * gnutls_protocol_list(** *void* **);**

## Arguments

void

## Description

Get a list of supported protocols, e.g. SSL 3.0, TLS 1.0 etc.

## Returns

a zero-terminated list of **gnutls_protocol_t** integers indicating the available protocols.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWnUDXCWjOT9-O_i1Yd7IhCDTaXaLvO8d_imxfZTgIx2G0rIynsSu9mbudSm630MSzU7CNM6v5u9Y79h0u7dPizyUebhAdrSNATGvWdzKXXcgGScxB84JXoAJyUM4PpuX9cIrssOiQOHtzznvv5GDTZHw_j96MCdMrF4YVL5cJ0G1ON8U4EPGoyM9jlrzKheAv88OvSBuEijpA_Vr5RNjsBzQypKaCwE_Jz-vVnpH59t3ZblbSDyprDcMalH-ynyVJA5kAYoYKIZOydIzBfcLiVwvRyotvS77eQv3jLi0NEbQk29MAUe8d15w5zD6btcY0iJROVwSsEgVeJhCPeakrX2APH_6LTaNgIlAv76NsV7xDyJ85ssfZHcNvrAIYTmOIIwShWU2NFTSDYzAcPEJrqTQarN6Y3H-zIfurbLK6_hthRIAM2z10_Gith-YBtppMxi_zOWailxE1iwfbNQZblIWRF8JYeX2-QoHK5xjNYuupsTuHSumAjSGok_2vJwOcqKoW9RGaccj7nwxzSBap9ksK8wvp4WGucOL4fVMcI2tw3fHlxYQYH4meo5EOwlojNjV7Hg4KURJJCRKriYgkqb-HJKHDQaI-1xZ2YZkVXuiNU3dQLWF_KepELUBEQTh6NFf3kTwLkaaSfxu0-xTqZY9qs9N3BC3uBBzYbUp9Ssz4CbCd6rWsMiPbCSEv0t3ZjioDk9uaMqt-PLGBPSTwjHpIMojol3pqgpTzwzrBJUCpSjNskqsZQrNMsppBmjGeupmos4emPh8PGO6ADd9mhDRDa97Y-bi9-KREHHv54GlBIdVfZ_taOqkteIWsiVFsdPjZLnOktzQGkDKF8iuRKjpxMPooUaqBKXsjt0TwGbHjHVBOsuo4UiHnsV2uDTaGgG6hv-J9IJeCHrhIF3rwa6JTRo4WJlCCMLolrnoEuRJ7snQxPCr0cisXdhTAHtU0I3ZWR3Y8yhRfqC_d1JujB6HafPlyVnHUuNxVYZY4SaioncfhPuGmbYIjcW8JPW0LwRnQzzMfFtxprdcoreZ54-2yjfdvOuj-UVddWAZGqcMt4ny0kPTbNgrYEWq1jkSz8nY5Xak-z-D0tOEsiUaiyNG7x899fp2UFI4MfBTBoWVKXILfpLYnzsMWfG4GUzYG62ue4uCeqkyClYiRU0HsX5ZpXxyuBIGIXTqX7g-Q4tuUxqArcWaXxdc2Wn9dljJ60tYHkfxJbIfF11isX25BeMTKxpSGeWhxsLU-hCIC6ajIR8_1-_bGIeTLi6dzP6xcbBlN0S1wou81-RnMLHSOBomz0BdVK-MpuUzdI6F1c6UBER501i_9C3OAmorQMFKgDL5db7eTozQTndWPCjq8-liw6cnhpWgHozk6HtFTa2m-xDvhNtAGKYuNoUDrXVdIsnvDGUjFVqDxJavQw_OJlDrfeoiGZcr0FEFhoUf7WAYdLdFkN3R7xynmzs9PYfwBtOVBHaqquqgJnrbUN8JVWmNuneUIHtIaw9t67TxcA3rr4e9GI1PzX5Fn3TnxDHsn-TEl0eLpJzQ2Ev_IqBchJLPhwrEmAkw8e6x9ZdANYE5l1jcCo4Bt6yHC0VUB8geYWqYUwxjvHwxhWV-r30yRPXFKzHT9H_8ELjKV9f7W6x-CGz5fX1lHDJWASzMV-o8wecx93onWBc6kdojzEfX36DUinwYjxZHO6M333p-Dt7-HC1ir0unYzgsL-FdIYqUPoJcE26Kyh93llExPlOEzbUsTp7ZDV8RiMqOimjl1U9QSWkk31ho25WhxpHhz6eYs51oVK-qaLHlt_wIK_-UJg2cO-b7bKPaIn4VuJjiMIRB5uCgABtGmJaXqpKWJPnxBWko8SvRMc4YWMDoaXLbMp5RcWyAlsV9Cs5vHuox4vlUMGJSjaVS8l3XJ3OY1WEMyZOgfyD3NP9gQR3mareODYCkznkOA6gotZn2iOJDBAM5QsVW_uQXd6pkxcjR-yiDprbA1QZMC9R6mDpL1Pcz36sGXq5KSBYKgFu6VzyYE6Yw5HEFqMY3NmNYP8afHjJestyIbpJe79-J59FuI6Bs7Cth3zTLfey8XIZIhkTJcCiVCSaroI-CSa_EoUr1wcnQu8-8XMrJSERvUCnkSvN00DK77UWRj31O9yIyue_LfXaR35l7iaAs4pLUaIClOyZUSquqPyW6Jqqkmv4WfwQAoh4gLfWQ-u5GTlHQttfFFz2bWOgl0_-MKxlLwtIdLCl0oplMaT3cbQK9bIlq5R-zP2Ec_phPr3-BCAKf0owwV1FcZ8ViU-PjfbWEB0PszVe018g50VOuI5J-87FymkuImdPfiNBsrKm1meAHEWEMhv6cmJDwXZ39BtYqdsVAhrdb3lxrdtEMqEHPSE7y8r9is9SHKTPjxg5-SMXlMYdCBAs7_SsRcLGJKab8Ju0xsJRB3c5uwbUzvgdd-TxTpBaQuKGkuDANo7mG4HdTECTRI28x9LaCznZ3ObM-IusXWZRTADLWJPmVY4HdhwNO-DLQPl_WiUdEMveCFJZe5TvtTP6Rv0Ez10uNp746vokbPv20QXseuYf-3SZA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRCzRdbeLNtDRvQWM2NdVEHH3vsPv26cFwHSt-u7eg5g9fTNqtP4u2vLfzA_o8PBT9VcgBxsesgVe5JQkzzuQ6FKwKYQw)