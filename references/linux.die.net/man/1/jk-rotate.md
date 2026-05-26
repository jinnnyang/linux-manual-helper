---
title: "jk-rotate(1): rotate modjk hosts - Linux man page"
source: "https://linux.die.net/man/1/jk-rotate"
---

# jk-rotate(1) - Linux man page

## Name

jk-rotate - rotate modjk hosts

## Synopsis

jk-rotate URL SECONDS [enable|disable] HOST...

## Description

Command line application for gracefully putting hosts into and out of rotation in a modjk balancer.

## Options

**URL**

: The url that will provide the api.

**SECONDS**
: How long to wait on sleeps.

**ENABLE|DISABLE**
: Enable or disable the host.

**HOST**
: Hosts to enable/disable.

## Examples

Putting two hosts into rotation:

: 
  ```
  jk-rotate "http://myserver/jkmanage?mime=xml" 10 \
      enable www001.myserver.com www002.myserver.com
  ```

Taking a host out of rotation:
: 
  ```
  jk-rotate "http://myserver/jkmanage?mime=xml" 10 \
      disable www003.myserver.com
  ```

## Author

jk-rotate was written by Steve 'Ashcrow' Milner.

## Copyright

Copyright © 2008-2011, Red Hat, Inc

modjkapi is released under the terms of the GPLv3+ license.

## See Also

Taboot home page (python-modjkapi distribution point): [https://fedorahosted.org/Taboot/](https://fedorahosted.org/Taboot/)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWH8JstRRG5igPyg369LqYuDH613v78f0kKd4XjUgTwiPo2ww2008vgQCoKb31WEkHVB6TsYir3SP4tNWexsRuMmSHoCTBiJt0JvslVfPf_2icm5fQzUuJ_ai5OUKBrxqSyekkP40M6_J2d98IHQNnza7F0nnl68wa5skfbuIJd-N3pvrdmtL5S7D2Pft1xkSpSwi77gBGIeMXv6BZg6buEOiHOTsl0AuRVPzyPt2joQhnK0F9utvfI79yK3MdIAflDn7ejlzoNQQCeWPt4q_lGWzZiWWBKkprC9dUFzmi6f7t8-mZiQxPdkoihe-KdQlD0IxP7TauqNPFvbpBcYyWWC2Lpddaou28FRvuhVoYUd7vMz6pOZg14oZSnLChlOk_wLjTC5N3AbNoIEU0WwCsQauVHBn0eU2mRutsKAdKz-sVDMQCKerCZY2c-IbXUxb0D1DJECQUKVGx4E9gtKVrVXUIx4-4O497S-dJ8hFDhRDxB0UbI77UNKRBBvNF_TcQfutouqSks-EIhdsJ9wm4a8v4JuRakzNdMArO6sLiDmkDNV4mONPVYizzr5LGXgPQ7ODTCfidjuNKzMe7siPCmpnKOymKtulJyyDNc4Bp4MJdxknr9DjH1IT5icQ6Qb8s6ib5Xb2Ef5J2R87-XuI-Ws4_KG5MyuJrCFaI4wGKnDdt6IGvvk-xv48Z4SBr7pN8M4Y4xzc8Vqn-XtfTGrkyoBbX3n4RYT6aHJfDRwGLDlbMXRat0BWThF_sMjSiYAmNYbQS2R8r54N8SuPNM4dHSh7TBMO1KgJ-UDryGO7-lF7PvF4r_gdpHxVMwiMyQK5wPLHmWZoF6UQ-MXvMMaOHksKgMDUyhvrNl9eUB2tYQ9RsfKJ8ToFm4rkPR4LTH57CeVJBapqYO0vCoAca9841ShTRyvatAX5VEwNuMYsVy3qIha7tFQiJfWRr7BwfTiuOAuiXO02HGWbpsUxLmIL89nMe0wJp8r5jwAllznSW-lqUy67PXHzR-JXAOaU6RvGe5n1rNJ8KDmtWa75u6AWA_332aSAao8w5WXsUbEDGSdxZOyYp2RxviT8WQ74dBBRJeDZi1iqKf7ylnher3yJkvAUsOgeGiBg72GM_Mymcfob1zw6rPp5CHKTbQV7LpGiHiI82DK4G2lkLNh484FpA_4F0dOSI0JuXdsCIGc08HIHJ7JCRdTRHuR4nAtUFhqawqG9xbf49CbEUnvaQ3GQxCq6bjCFLxIKzoSQgmstO5g_QcAJnP-XXYfhx8HvfenevqN0-fBdsA_3YlPnsnE3McXrbu40RP3CuWhT-IYNKJaCRJHg44ukbXriO39kwE5xHHt1fhzEGFEvq1lGxuoJmc1QRU0Ck4j8u1oCfHVVKHiHWGYkQ1GuS3r6u3Su3YHN6zOmgEL2Fq-lI9f01aciH0cdCUzAgyMOzfw7q6KCZ1Hgh5nD2MC66uz-J6Cj99qUWrh6vo8QEuGsraLQ0vgiJHa36LO8Pyti2x4KhHDIA3rQQH2wXeGmxwkm_jBQeqZ594gXjufgIgWoDDJwb2mz3sMQKNhoTpzD583GqK3cakSS50NEFbRxkyoynCSGFcAdxOqHimZfxMEHQLQFvSfh8LMuFNu8Qh9A9ttRrnrTmqHI3n6c2bHQ5WFAisz9c-1OQAQQwDNhLTCh0-d51sAOhR6XY5JzB253DjfP-NyN8bpmccZCFyGkewjprK_yW8OouA3kBwOfM3p82ECOV3mUK-t7HEsou7zH72kCryWgXQ3Hr6KTb_y9z9gvRbaK3f8t9rGZ0IDfWHmwC3uxRO4-9ym9VN5wifByV8iE8X0Cr3QNskCtZq-gdCqcOaz1IzqerZM6bB1TW7w0NAJyJGDYIR8JNWsZV7abWb48w6Gi3S_DnxZ9aDaGZISOPAVS0Ok_Qa0JBFqIHKH-b8KvjRbqYb6_bzrxVPvWYt_0C102lYd-WTNj8fp-zVT63loQbX0aKrDkJB8dJW7doTA8mT3EF0JypwIJ9o0JvBTi-6Yr-VGzCVJdMN3NL-oL7L67xgD2oZM8uYR9XrE4g-Y42FPgZW6CNSoxQxu39Cw2fVrGIjrrXLGZ48g2EuDYj5Nam59q6x7uXSDLE3Hm5CaLPC9OMalEOuzd5XZgBWuUtWWPoSHu5fEFz7c6JGI5QNnO28caFNo6PGPx1iOQsgsU-5iefKi8_2sncNIEJ4Q5sMR0BjzwSMEfZy9XVfEUrTB1hzSXIf3nCgX6bFhuyquRY1Cm28igcxj51ss-z939Llgjx2GuaERm4ZR0Xfhg1gWCrsEX6iC_enyCr3oDcK6NihAw_5bRYes_rSgkiJjQYOU0nhxeazq1AK7wO-4g4MxxduGAXUtTFiCF3EVKkI7rMl-pnsp6Lm73ITKiPK8CUicuxIXXijqiBwulaG0d27iHHKZJi0DFjzdffMuwvYoiRzajROAG5ElzTHb2wslnwOWv4C-XhbHaXZh9B35_NNMCPXsh7SN62TxG6s7Pkw4XPfLIreswA1e0cWapQp0b8LPmXXcxbWkdfo8hN2NBGd5FBcQ8ilDF-bR1GHSyfwys4m&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTsPP86GOmMbc2C5aOlwFLTX__dW2j7scUsr-4-MKgqEM2zshXs4ndMZ57egYx6NVwPrqyEbnXhFBerrfugoXlY53C1LA)