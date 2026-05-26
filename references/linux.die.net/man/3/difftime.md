---
title: "difftime(3): calculate time diff - Linux man page"
source: "https://linux.die.net/man/3/difftime"
---

# difftime(3) - Linux man page

## Name

difftime - calculate time difference

## Synopsis

```
#include <time.h>
double difftime(time_t time1, time_t time0);
```

## Description

The **difftime** () function returns the number of seconds elapsed between time *time1* and time *time0* , represented as a *double* . Each of the times is specified in calendar time, which means its value is a measurement (in seconds) relative to the Epoch, 1970-01-01 00:00:00 +0000 (UTC).

## Conforming to

SVr4, 4.3BSD, C89, C99.

## Notes

On a POSIX system, *time_t* is an arithmetic type, and one could just define

> ```
> #define difftime(t1,t0) (double)(t1 - t0)
> ```

when the possible overflow in the subtraction is not a concern.

## See Also

***[date](https://linux.die.net/man/1/date)** (1)* , ***[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2)* , ***[time](https://linux.die.net/man/2/time)** (2)* , ***[ctime](https://linux.die.net/man/3/ctime)** (3)* , ***[gmtime](https://linux.die.net/man/3/gmtime)** (3)* , ***[localtime](https://linux.die.net/man/3/localtime)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CsTGdVEkCavarF8_ujeYPwPeD4Qfq-9uEhwHhx4j1qRWhpvjz0B0QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTiAU_Q0FyGPNXWjdCF6A0RSgXiSWe42RTYuclWcCM7zyVD7Q-4LqbBgT3bNBEOIYV-UDgLJyZKudi2iEEE6MS07R2cH17JizzmdCEBWeoRuwd0mstzkC-PhyCCU4J3Fk2oNJVLkKcOwvsdLx2bo2GVFSyossja9ce-2A9I8DAcSrY89CLzWH3vYefi36DPCIo2TVmqETTeuunQzNABaJ5GUtQj5b3vcaScHne0Gxl4s-kGPlm0mDbfjnNOWZhVVkJU_KDQ1fHiXC64gjSOTCKnbgL_AaJmUKdjL-JrLxZlUKv6XNDABKPWnNnIBYgFmoPdk1egBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli_kK-blrKUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwi6qa-blrKUAxVPd8MGHcD7IHzwDQKIDgnYEw3QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgo5MjQ2NDQ1NjQ0UAa6FwI4AaoYFwkAAAAA4NHqQBIKOTI0NjQ0NTY0NBgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9qWvm5aylAMVT3fDBh3A-yB8EAEYASAAEgKswPD_BwE&num=1&cid=CAQS0gEABaugfccDOnJonsWhDDhj6NXtBchfW2vNlUwPG25CI2B1pTGtPGm6nGTeRDqvgkCbFFQ5gUAj38Sdq2-OrQtiD982oCAzLW1UfudeagGV07KcVL5JtEphj2_R2mU8RuRt5FTeWgxxpee1dUn89Lp1QWBtUqcv0dMDxgicHPOzsd6KsD0J2_9EK-XvTXOwQn32T7CWt2N02Q5vppELjsc4sWTC9_ZUKcmRygnkhvo_XLESHIy3vhCdnNJQmfi5Rd54CPiinW9xapVKIgu2PtDrv7QYAQ&sig=AOD64_2tXhnzUQg7JFDGcGo5QJ617KXK5w&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313160995%26utm_campaign%3D23395254682%26utm_content%3D789432421671%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMI9qWvm5aylAMVT3fDBh3A-yB8EAEYASAAEgKswPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV2_jf635UE6atpx8vDBzt8JGFS4AP9xvQcshcbVXjPP5WrZdRXWg_VMf19nplsLbmXujQSwmF1BdEOixVYG5Zcx62H3fQRk817jrV5c4435_pV5SiosNLVkRc9FcLSv_IcCfVPKq4s9PtC7zotac-AuEAprrhJyevw6VV9NuK21SLuZPM7JO4ROvwXGWpumHY4H_U4Y_Ty-3rWMdhEOOZZfSSXBvjlks5kVZUauBfPS53KYEWiyhzYZl6ZQ02ykDu-lJJXzASr5UjdecPvv6_Ot930rEEqxWjaMJsIL8qDguWBPuNvj7vvODmEYdxREsKthduLQA0Jc-OntvcS7zL9SmflINzRRYghfCwshdzM2uKr_DleV3_09uDsibcsgFghkdks9QbCk1iOiLHDdMffWBW_QojkljqAr8rZGRVppbmFClRB9bi5FyfllzhPfNylOpq-1teI6odfKZxV8rqhY93ghF5sjuLOqr5vSkG4rDYtI_UUh0LC-9rOEeOJm_JJxIffxhX1W5f_Yv3aNTb4eJtXIexPm5aNQwb3mhAouqRtYY1lvjMNOUGK3-KBfRnFn-kYNs3WpqTSi-1vq8scZrHD5b31jqm1eWFQzjrTHE2a5WvrH2nSR4wIWipBoYFwftvrv8JflnIUPVnxtkFmXSmxThna1IbUHZy6vXUK7rv-H3vvZA2DkYXCeGw3MJ2C01TRIYWUPwM509HZIjNvkoSmKOtGn5zFpo_xOsu-osxaoU6zWJgOGAPGTanZPxxV8wttXNGvZC8-AE6ZTTxYqOfExOr4RQ-Fmnpz5Z3TL9zSVRrxqeZ5sHsunaCy0r2pZqS9ajkzz6zwflIOHdUb9TNtPAVMCWvBqAMc_FVWxZNSF5kcGQsVroT_pF9Z18tMCC5sg7T029dCphJo1FoL2SisO178VUrP9esVrtFYrdkHn0zXtzlrBneIEKw34HvYtcclHLyuUB7rwCBs8z6MN-0cf-vngRFZyhYN1jTG4fxRmVmnvex_iHL-9ovLnpB2M5QtuHwUQvEg-x136Y9ORlGexgWecPGimrNOCVNqyqNA6hMCKgTctOAbboJhFqPKhIi-a0jgbUTpSn88KNFEuJbDsWCj2K0mo6jKo-sSPQskhffOM5xd6193rIfQDVt3aMPQM7_9m0fuPaQUQr1BC01jNorfEfBWdPvNtVhKKJ6rS2FnuObEkXJ8JROLSgfFOZ3q7EdwL0-dZ_A3SegsQs6haGqgik_80LJ1KFBob6zXinjtfOSbNxcNMF9qXQFFWP6ecl_9T1ab0OSytFIi0c1fFO2yg4OB-o6FZNwrTc76XiiqbEkR8_3AC7zjXJt1-kaizGC3QuP75OSEbihZQ7MwHGaeGsAknm1uPCNglPD0UjPqKggojodStYXyJEf2wE7ED3kONtq2pOcxDyz5W0ywzK8IskvJO4SKE43JM2yZMoYL9ibDuyRAIKOeEm7pARfg-lk-6U4UBwN90bkgAA_GpCp6wrgEul18CKJg2mh-FKsbegYyd6lBrStdQTZbvRemp2RoN_f7e8ARdlbHGXk7Py7RRfVaOAnAlYFF2d711ORaziZQlb4WSM5aXGzax1-XZa3qoW2SHT6j797MWenFnkkK6nIExr2Js2SUHSuZyLHZIoNRHsI-mD24SIIiPTTK0VOGXWy3NSPQNyDvEizXmKnRd2KviwlMGcjRUV_gRmF9VX6FCqJqjA4QqEHvOKeSAmhB7R9spUtG2pa88ruDdAfDRsmEP7mHE0yVhL0ypsssLvBYlwKo8HUGLrJKtx8InCb9fJrReO_EOc9Qn-Cd3I69y1dhRP99nqIqf-YrvQgjqIp8kcvGIGAgjAaI8aWQzqczm-wRzrsHIcC52tw_fFUshCuFSQ-eLu2WEB1qOGs9bNAfiVCChEDqVSaBB6IBgyCMIaJWVorvDKxAA4n_OAfQcqBKKn4dtdACtD2q2anfzxAXD2s7JhLwkBoC9KSMF7HuVcCuwhJPilZyFoCkN9gwuqkWlfrfQFSFCnGIYaU2xwJEk1GiKzkrMLW9tZIxMFN0vsLBKhGvGfRilEmHw_p4OUUnFdY2hnXE3quFKDYDRDnx3gNzOWr9ba7iJ9jsu_SAzMsMIBy3Xo2rx3zdRKajBkk6MuF91cEtiXXG4pgzt2aw-Q2LokUBPhcQsNa4lilpJf5h8SPbxBzMHpSxuoNUdIXEQHUzW4bVNEQuT3vlOLLa1-OPehuUKVxFzql6BJWSlR0yt0nXd8RTMf678KtXpydvRA1UDn9O5E8tBxgzfas8_o07EN0rdC4mK3UvzEdekp0VKDwIyu9M_rGE1G0Ttaut5bVbKqHJ1wjaLCsilAWZHqgWdS7QfIV4mq4e9jEgcP8iHlXTnlybYQoEtA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSxzPV6LLf0HVkyifjvJwiyJmJdt5Y1b3tTmOTOXmTNx_WqtowDRwe7QFi0kkibitgO1lM8PYufgXK8BfM3S93BW9wBzA)