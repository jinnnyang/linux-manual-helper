---
title: useraudi(1) - Linux man page
source: "https://linux.die.net/man/1/useraudi"
---

# useraudi(1) - Linux man page

## Name

useraudi - User autentication daemon interface

## Synopsis

```
useraudi [<configfile>]
```

## Description

The inetd or xinetd daemon can be configured to run this program on incoming network connections on a specific port.

The useraudi program reads useraud protocol requests from standard input, passes the requests to a useaud daemon over a UNIX domain socket and write the response from useraud to standard output.

## Return Value

The program returns exit status code 0 on success, any other status code indicates an error.

## Author

Dirk Krause

## Copyright And License

Copyright © 2010, Dirk Krause All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

```
* Redistributions of source code must retain the above
  copyright notice, this list of conditions and the
  following disclaimer.

* Redistributions in binary form must reproduce the above
  copyright notice, this list of conditions and the following
  disclaimer in the documentation and/or other materials
  provided with the distribution.

* Neither the name of the Dirk Krause nor the names of
  contributors may be used to endorse or promote products
  derived from this software without specific prior written
  permission.
```

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS " AS IS " AND ANY EXPRESS OR IMPLIED WARRANTIES , INCLUDING , BUT NOT LIMITED TO , THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED . IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT , INDIRECT , INCIDENTAL , SPECIAL , EXEMPLARY , OR CONSEQUENTIAL DAMAGES ( INCLUDING , BUT NOT LIMITED TO , PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES ; LOSS OF USE , DATA , OR PROFITS ; OR BUSINESS INTERRUPTION ) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY , WHETHER IN CONTRACT , STRICT LIABILITY , OR TORT ( INCLUDING NEGLIGENCE OR OTHERWISE ) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE , EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE .

## See Also

**[useraud](https://linux.die.net/man/1/useraud)** (1), [http://dktools.sourceforge.net/useraud.html](http://dktools.sourceforge.net/useraud.html)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX6okZHLKnd_lzHjL-lGWPSZ73T3s3nLAG0DM87V1YaRzanBcvvNI4aV8Vh_saxwGSOTZp2KkwaXZZfmTxDGtvPTFTAuDVNgxFX4EmhwQnP9-Wj6iYnkl8T2Dlf7gH7VAHGFSDB3_FEUhYQ4GsTicELuIWLGB8sdhC5pSWkm6z50qoNWOunptCuCAw3dl-qiXKZW2T8cqk8SrHJoHN5Qv-MLxTmExoJdJ5xJ8Tu7uBgu3cv5qRsJ1OhKf6W_6DPgLJzUA0PMRYcTrpr5jj_wMjrgA1rQDuI88H-ydx4UinWS7NDhYzZsCU1boUejahXMHRNbko_4e31m-fjNk-oQo443Rg3FsE5hlCPzlMvjL4aItuxXYb5rtyOqfJqXHJ8nxsPU28KW1z3X5AcCq4cOXGHG0OOtOU-B4TPka0Em3FVD2rpek7Yt1Kzg0ADfpA3j4yWZ31W-DisXuhujErqYTbDA1K5cDwctMkqR6sYl8OMvQtuurqg2LG9UJCk-Amenabzdrl9zlPg2XmFqCgKt5lFZ6YH7e0vxf600s_TZiBBfD6pzpJcJsK8gKSqi_Be89p6WB_BI9xHbaJwn4V7l3TNnZMVaOFyvZUmzL1xlS7XMVZnr8DTj4_UuS00nzgJp2b_25WR0ZcofRUefSHTkaqdTdVnpI2ENi5svQoM0JbPoFQPBACesBqQ0E0zJk3-9b5USUHOfc86IAXM4cyX4-mf4HNksQa4HoY6DF697F0YXNxlgd83FBGDyhQziZFy2MyhNEzAzt51c8aU24F9J7_uCQJYTHJKiDaUnZmFRyrGU28d3iNQeT98AKY3Iyn88eTmc85eXTdRX2Pjdk-FS086DycFpwZbpRbR_uMosL28WIyNnLgUjwWf_k99LGsCkZpN8WNMA2120zP-LqcPf0IXc5uKspcePdekOaQ3B_LTAiJ_ffj4ZkkDdmU6OTm6mdA-lWPtOQxX2-nyx_cymnmNwHnjlCwb02EhpHSBquIjZs1dzAD19RZFypgd8l6QWZ1zwgKHlrxkVuULQuyapgC9sxPL8xYwwWtLLR0tdI7moED8gU9OMpedK57urfcuk-LIAVv1HbdZcHHA7djSAVtuJnrB7Ytvl37lmRq-dYHoQQCZIuXGD6AyZV2lc0CD_4UTHm5sax954U3q9k_lsIY60xVhNWal16yTs9bztkEpr5t9MYIkSfjppiOpcAx13qvlXO-64sCI9zkVMpH6hYgMSJ0II2gJabirrMHrjTWsRS1qRa31kpSs5rkxsMHX8o18OK8QuCX_8vmJ0Q4dvSc-6qzjmk7xXQaAivY62lf-MMFpYaVClH2i_YzaP-YqOvypRNJjt_iUQVu7-nUaEuKghN3d8NBucC-wzpm1XosE0-qUXIAO52HEebJcigU6vb92OV76NMQZAyg98IPWD2McKAA_h-9C6myDX6JndAJoZ2-PH6F5GwctcuarEq_9-6iiURe05orqthSKYyyjLb9mEjx_X-RET4z9DtX3VTeAqr01AdJ0vMhzOLsiW0P_Bkxg6TMwu3mQsrE8fSgmrfI28QazExJYS9EOZ4Kw9q8zJPY28ZBobhltc8jU90nV-UZJldAVfex9lx3eEpGVpP1Ort34J0oZhyyThWnwnzgU0DkQ-4I-aQ-rIt34Iv8mYEOBmyHdrESFYAxYy9kbkUsz8L1atImuN7eeFNk-XeTmoXfPVJ3kKvG9bM8NjvvIX4AusesQmhjVa8nBAt4d8eVIWc1ktVrH0ye77QPZySahUZWM91Vd3KXR64VrXywcsH6JiumumFAGxSJvr6UH2_cddzq4bpfNem8BtZvg21k5P90fMFetY6xMXawt2LmJHIllNHahzrJS3L81GFUXVatmSEKIdyrN3wBemS9FtiUPRiuPGX4g21ea20dONcAyjwaalZ1nNWPsZO37cmmqTMl3p18cmRHXOfbDvzPuxYq4K6o5w54cYt7nY8m9qVS1L8StcMwbN-ynLJRSKSHBeoLk95hxJ0emp4C2q9OjzZIZwtjNrg_fmgxGmtMF2GGodQpAbmXfV7gZVCgU3zmTM25laetuFjjqpHkQwgK2FLF9PudENJGpYwiK1rmUwkny1rQ24NBoVmqaZvjs7g0L008AAj-HeOVOkaDnOjN0HGfVMAwDTgdEPgdAN6a7RyC14BEABNNtBr1T9dQpH2p3ejyvAZQFuHgkRza4kE8PDwU0luqK2RaB6U1iJxjoHgW6CZVAMB4SXEyGYakS1Wz0aSORrpqn2a8g_G48XPmcz4FsnezS8tpSJVwBWunmB58jhaqBc1GJE3RnVk0WDXFNW_8NYJI7qF8Hgy6Tek5i6sD8zUc3CBgwsdTQ4TN0TzTMERKu_yrYI3HyHqQJgkzqR1_hQCTNXs_R9aWFa3BixMqAeCY1JUuH_KVvU4_9DhwT_cHWZDNVcJuuCKlzTo6x3EN0MD1iDDwJat-0cC0Zziu6_VPz0ehfMA1sqV0wb2-X3NkzePxrQBzH0fkgr7USKxPeF7HUIg1kmyvouGoUsZ6SqnMFIJF6_u5nX_m1-ymLW3jbNtZF2ZSTlCr0Akw5cWD6Uv0b34mZSWmlGWsB9I3mSdHoTZCVllwIcKbkBwfaisvIZDAbGM_a016z51qWh6AnS_LG_BxFNVSGTaoUR8iW-y870SgpHTWLxb5ZZvpThvyrEV9zsDCuGsFEl6Cdl8__qtpuSbiAPLPT2m9to0BbXKsZgkGJgkF15jn7cN3u4RhQ_bmwsh-niJlKAU_uEVzgQ46EkN6DNZRqZMylD2wpt5-wcjMbvIEMU0YYlPz4DwqrXjfyoTNKPULCQoTi5FsI-4U_XdzvWUoBeAmDV29kcmlpPWBi&opi=122715837)Learn moreReplayLearn more