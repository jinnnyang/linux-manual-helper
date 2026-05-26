---
title: swift-object-auditor(1) - Linux man page
source: "https://linux.die.net/man/1/swift-object-auditor"
---

# swift-object-auditor(1) - Linux man page

## Name

**swift-object-auditor** - Openstack-swift object auditor

## Synopsis

**swift-object-auditor** [CONFIG] [-h|--help] [-v|--verbose] [-o|--once] [-z|--zero_byte_fps]

## Description

The object auditor crawls the local object system checking the integrity of objects. If corruption is found (in the case of bit rot, for example), the file is quarantined, and replication will replace the bad file from another replica.

The options are as follows:

: -v
: --verbose
: log to console
: 
  -o
  
  --once
: only run one pass of daemon
: -z ZERO_BYTE_FPS
: --zero_byte_fps=ZERO_BYTE_FPS
: Audit only zero byte files at specified files/sec

## Documentation

More in depth documentation in regards to **swift-object-auditor** and also about Openstack-Swift as a whole can be found at **[http://swift.openstack.org/index.html](http://swift.openstack.org/index.html)**

## See Also

****[object-server.conf](https://linux.die.net/man/5/object-server.conf)** (5)**

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWOUbGJ_LrO06yqKaFpWHf28SRdrOdqz8A4ng9BhnrxDG0HmQJBzbr2vywNajHrrrPR7FDbwQ4Sjyx-gDQ33Nc4Njlyd_-WqbXEdkSUUK8MrACOrAKWEZUkftffDgvUtLpLwVkTt8BnK_Tb4d-qUxefRxXpNhmJwZ9s_Zy5aqAtZtt1TgF8r8fA9cWLP6d7TyYQjB6tFH6ZbwlnjUColFbB6oLCtzex0h8tR3_DgZU_srdOKDcZ9LzxL1NLaC62hbLRRPCFqZENBbj65Kg2zP6MufcXxMekY2U-6ncbQtY2GLuvSJmTMgIa3DDFongMl5WUNs_u5D60KiiVNhaydUJr-MGCaGfg_HySOdITKzDGMsOvC22wd5G-ezHXWWaJvl4-8spSuCmMYCUdoB3fTPtbBwFqRMwYJ1onr9Wdnr1zZQWC6sHZ7B_Xsqlr-ItMeRCgArHeWgZMOfPFoY_q-QHu0CEhNFNqi1wW-U6v15DyTNKxAZadCJd8jk64gyFzaEgxK2WGYD7WdDzosnYOibXHSP5IZAJo8v4oVos0tRak1sqO5iyUotctq2u3mKUmIwqZtVHDJB9NhjNoI96pSn27IHG0esG7fVPzGAy1x1hPjT3au1-ZOfqWgujldwPj5XX10J22H3rwHfJCj8P2NmaiN9sy_exXOjgyqENrP_3Glnj9gCqwC92LXoPyiFzWmqtFmLyJiaI8x4riSvQZW-vZVxGZtaEf1iCWDiUhzXhMihlk6hBtoOOJ5soiOvZYxr4PocqxBBxGvSKNPDO65s3pOMuQhTxIQSRiHf_bxN8ZftKI2EE90cV-gvWd2kPjavIT48ULrHjAC-ug6KNm7I62EAXJbwfCEvhPiamT2S132QL56drI6kzYnT9i7kpLZDgzOgToZWlqeOP_l_NBoo8gObF0xVxsQK3UxJg-0kGuiJsmJlpTlxPuGR7Y7GbhdST0ilASbCcFuXe5J7oE3rDZNBqmK8GVmDSzYjlWEtVdWw85zDS5YuP55P2hhkjBygxII0GHRvpNsMQ5JRnR7_hwDoa1AsSQ2PEcUQULEHZmlhm0sIINIFa9C7OKkJJuqSrM8maOWgxavckqHp_3T_NJxXP18Ifdys5aptibaTsNeeG0E5tWqgOPGMi95y9UtePZfLmR_A0ieumEa2ofG7rrlGy_A6Rq4VYHFgh2zF0x9c2Ek7FB2NmRW2Rxc7L-cwoD6mmAxAAKSLlpxiZpmGvj0Ym-lbcWb-_jjv6CtP9E3TwAoOnD90oYtd6GKP4ocMe-JLuvKgtnYJt7Let_7iixn-U6PB9XZ6xba7pgXDkgq3Yf4ztWLOws2_-a05pqymj4gCTKZ48sUuoGBFB4R2-65KTLyj6HJeW1XSb2kCtssJAM2ea510Pmrei1cVazxNFsNG6Qlt1C_27eRwNPgxOD3wasJ_2WMEzPCUuqho6y75hAQ7viSQoGv5BrORuTfg78WD1kwBBox3s4se2BLklomHQhtB8-PLJ2kJfmkPjekOR9vmXEv33aW2eFZpEWoBsJyViUNSU-tbg00DJzF8l67xaUUsxdM9XWxQ0octZWLqqKarRxIEX2oSC7fUK8UsOqDbc9OzeXnSIeE2-jUT9HtEr3cKkyKNM37BMa4Yf-sgzJT0hZ3t1eExJmcs7nEDPKvKUAATGMsDyt8L2WNKy1UIoESeTFSiPB9CRzcmeOnhxVYrluMhodXTXb7q5gXQlWPYkS7r6NfFb5w2NKlshuSg-C_vrvP1_JC7xfAFvoEQAVI5WW75ZWqMmM14YBKyLktDA8Zp1Y-3G3uKcRjYlxymTXAkVWerxZJBILL72fuoaMUoXVt6KqcwSpGxuE8F8OHOdBp0TKUUkjTIoOIG2aLryICOJYzR2sO1rbUwfxQn0gDPJCdgQ2Qlel_7fwqx5MB5b5hfVq99JU_hvxbt-jMqgQmXShQZcs3Wp1Am63k6jEBWOrphRx9JLzpGuPigtm_GgDqlV6oO2srFVoAFFKvT7-O5x1lHrZ2IBYJILRcVDwWtXIKjQy7N833U0iz6zTlIu5-X4AeU2hX8zoOUmRU127IhjkD5tNB2ZbUpnerbg7YOTUjq8J55PX3pVLz3_MUhiEuUo8yWVO_Pew-qfhm1dofDs5-6InV0mE906GExWTggRBsfG83o-FKEXHb2cv40uWJjk2J-7X2Ro-La9VGaLFv3SSLMoaRtv231AxFaAZ5guDjGXqZdpevZWvWS5q6bSQXVLTIVosK2hQIco8M8_nbZ7V9cwhVBQAtbKH9jjQgyvW2c0DGh45BMRubuDSp7yWv0L5ZOW-sx8GVDjP_9qfj8AbmwfbheDE5kHA4pnzwir3QjtF5PCWPb74vIZy-03r_GpCjRI2ai8Q83FzhzdjcPLOosqRQGzflu8dhaKTbmsT7tTsPZZWR60gYaEYbQJcTz8h1E-6p3bjMAIqk7eP577IUMLkWU3B8uNU8PGTcAuyZvw4vkHTps0Z0Fn-f6S30YlxhLmV2PhMAoMo84U7etAmfwJWU90Hj1KRSV2L37oxiWi48ewQHdYO0NP9csu4MpA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTmXpOqq_Ed4E3JhrJeXeHlvv6ErFYLhAXHHYi-0mZ7EFHCmfVbiPov_nJe9oFIwLC23-i52MqhguYUCmnsNKKws-YIqA)