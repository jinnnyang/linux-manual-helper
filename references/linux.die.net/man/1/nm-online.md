---
title: nm-online(1) - Linux man page
source: "https://linux.die.net/man/1/nm-online"
---

# nm-online(1) - Linux man page

## Name

nm-online - ask NetworkManager whether the network is connected

## Synopsis

**nm-online** [ *OPTIONS* ]

## Description

**nm-online** is a utility to find out whether we are online. It is done by asking NetworkManager about its status. When run, *nm-online* waits until NetworkManager reports an active connection, or specified timeout expires. On exit, the returned status code should be checked (see the return codes bellow).

## Options

**-t, --timeout**
: Time to wait for a connection, in seconds. If not specified, the default is 30 seconds.

**-x, --exit**
: Exit immediately if NetworkManager is not running or connecting.

**-q, --quiet**
: Don't print anything.

## Exit Status

0
: Success - already online or connection established within given timeout

1
: Offline or not online within given timeout

2
: Unspecified error

## See Also

***[nm-tool](https://linux.die.net/man/1/nm-tool)** (1)* , ***[nmcli](https://linux.die.net/man/1/nmcli)** (1)* , *****[networkmanager](https://linux.die.net/man/8/networkmanager)** (8)*** **.** [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU4UBtDkyjgbV026Z89_4Erw6Np0TRoS-KOKu5BGRbkRkdjlvk3O9Mcr4YYC6w_5-66lyvHZo5qGCKV2GS3eMp6xuPw0E-pwVZ_bOnE7p9yXskdY14sFquKTaM_qFgkGINbUSJ9jayCOl2O1dph7abmmQjnnAIuvmGNM5LQWfC3I-nhxTJM3rCG5dbv-lCXlJgMN6cP67B-7bY6e6iLu0_s6O0UPL5BAVXz8jxwvFJeShMH_5_bUEskPg2JKv8tktHmin7tpTw5617nB9Ow_PaloKlwSLbo_P8x5MKaO7EmCK9231ZLSHeVoEeEbr5Delxyf3DB8LaWAJLrlSlxIVK_P3AGc43TmRW_5L_Drm4xg5Pxn8EjT5utV8Ig0BdTZJlKTPFmIpMdXLBsXOezayo6Cfz-O0IPRbPNEei8t30fOWh-NqhvgqiM3kEvzvXTkZC3r9pkAXf1D06xAOAUI_1_6WzfW0yehSEQrvIHUA0adOjLzDrWXeqlQEiYIOuSITTTRvY_P3FlqIQbL5no4XD9PC-NNuBueBKYXVIsViv1CuNK0pdUsriYunDzgU3BtzdK2RGLC0qsxSe7imd3_twFCgEBAgX-1I3Dxx_A5tXVz7oStqsXlnB9T-cGlN6OyEMpeZlJfnVMFbKqjiM0mz-Eyc5iFikImk4B17QirCZ_KIUtHvlSWt762uqcZPTGJoMkAuWD_gyLPL5hpoUwpOW1esKoinoc8wTITzBmu_bn8ZFXbz2ZopkIPfdUq_VgvJdEkEckJ3bYdF07Sc1IqKwTRckZ86iryBiCn7W1H_vE93TkDAbMgzBrAykJjBoPvOfILmb_tFFPsMMhNEP4a6_iQ8O0qpm6fWZywsfj_d6cgwCd9MFcCNbvj2pJfQNq15Yrtz4rlHQlbGnBy6V--VqoS4_cbPU8XPOCw6-bVeUz92t28CE-HXitJ63MJ3XjpXr6mxPKcOFHV7BGS63XYUzkPtIp3QKcel8GJpPxUhxD3GjLjTVQURIC2WUOo9Oa3Y6jRVVVtTAjjYHKlau2HZf7uM0r1CVVYde4ZVl7hz3jqViCGMGGCIuHDSwUPZgZd-1OPaFPJaK3-ULnJJl9ldDjBhpkJmIr9pHqR9cIxrKYZPZF_93uo4BbnLSPJkrc4rClL3LFL-QSOBP6WR5W-dWFjDE76D1fp5F_-gsVzNsAqCFOzQ9OrlgG0G45EdnY5gxO4FepOk81qbWMHSZQlii2-CoPHe4cItfdr3A6VTBLoHHVKTWMLO7MfyezF2LdPQmv5dlThKW7VIP08Ocym0Ul8Xk6xEwozJsF7KPn46rls35ROZxvZta0gKxdGy7Q1479w8G0_qphy4cQvUO_08-QIZUk-VZo9UU24l6XlSaom0LDjVKJDKaklm3K3u0uypX8nMYzKnM6G79iaC_ceeXefpW4FLe2POajBQv9hTqqc9i1zJTckKkWIuhFBhDTFMiHoCi3Suw4PacPlcwPqzsekA6HbHwGbzlyX5T7Znvit1505PFDp8puPRWOS_gjDKNUuFm_jGJrDHiS8zYw0LZUsXdVwdtN-f1HzFqg8YEM_kcwnPKOvoXbcIlXYxgN9jDM1arxx9llJHc05Ni26BkLw63CSrW-lXkG54f3vE1giQ6zZets_kASuWO7-XNjCg8WV-vcyOWXLpCxTFMPlZAZl6b97JllzCWobMpJtN4-UrFMIw1TYM6fbvdpoDs0x2l7VLEhrDbQ1gWsMUAKbURZ9tsHTvMQBIZxCPVPvMHBuBOqAasoU2Lj0EUMwdU9sDooQtpZKPpMgHQz61TbQTmVyINCGjyLzBn1KXxsG4-pHIhohQGg5SseR10ztHrY59lqmn21vHxLzNbvHLteCUxtbeBnsywGgZ-H17gQ1FnfEmysxe64OovyZeoH1BjqjkYZkxUATmcWO0-wlxQcoGAKtxZNNwRhzrDB0zmO_BByr1499zP5EPr-tokWdvIbYEGCTk9C2AMwYSSPH1Ebw_Vcax9kZB_f0pWq3lg7rUeuy1jRxYy-4kBzz7bpJOjXzPh-W6mMALNTWvxPeWl1FD5U3EkG2g8Bsn_nUQQpQXWcNa5KUSHVZYvhgB_vokLfefwPGBKU6IrEUngedIrOtv1KpxkJ8Aj8LYFXLOr-O0y84-J-DZuPxzQQRYo_y6eVB76723802FgJ5u2SB9svpPofJKSwLIU1eJrXak-N-Z-NF4EuNvEYUWmHhug-9n6WLcdMNZVI_be9Rop9oM19U8N8vbx0kMZcif-x5agA0KiD7kqOG_GBjII0MpMJFFNavQq0DBiVqAjikHIJN9AvRexLqaWCzKGP-j4xDewfpszkUsxXgbpCub80kDwGbdL3vSZS-KWWyz7JCNZnJaYfz4VdDAtryAMUJjVTlG6lUsim6_EcJF3862IY9cgWT6IuAcInAwSHpegF5USxibfZ-_aUkEsk0EQ1ZW_8SbUE6C87og&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQlhvMJdGF0tWSAorjjleBvDvWtdunLO9NWMmieEyT9BK8rSJFTr0mnd3fxSQZOMIDU7-SKL6SPqEcNTf1XJghboVQOPQ)