---
title: mpi_err_truncate(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_err_truncate"
---

# mpi_err_truncate(3) - Linux man page

## Name

Constants - Meaning of MPI *s defined constants*

## Data Types

Note that the Fortran types should only be used in Fortran programs, and the C types should only be used in C programs. For example, it is in error to use MPI_INT *for a Fortran INTEGER.* Datatypes are of type MPI_Datatype *in C and of tyep* INTEGER *in Fortran.*

## C Datatypes

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CjkYP7LYCarL5HKCsodAP8NmdiAWf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE-gFP0LiClvNo-dcD4oV3-pwdLEM8IEaTmd_N1471T5PHnU0HNh6cQ3oevbibaF0LPzHREKIm5pDmnVVZ2HUSBxA4dR7LS5daUKJecryuRLB6lBnGmJNXuqH36aGZR6clv4z27LHvbB9OSpwe1xLFItH4VdXgV2zJ-g5r65TFF6fPoyjJ0lrGiYpBjpTQKQ6LhhnJRTCgB4m-e7B79Ro6qQzyYvVWjAu3w5VQYYLl7ABBW5u_pcuGLU89DlMAFlQ7cEmSeio-vC9bNd-Hhwc81tcdauHOzUAFk255aKwMNkKI4nRwtqwJOxOAx3R1GTqaFLWxeArxxy5SODSRwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY_YXH3f6ylAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMI8aPH3f6ylAMVIFYIBB3wbAdR8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE&num=1&cid=CAQS0gEABaugffHsjmd3YLUnDt6_vfUkBiroXysFmuai4UCZygRBSc3i3QBnxzmZTMYZ_iWEdgDB59gQv65l5SrU49aP_ND_hREGQdBE_DWT-mCpCrm9APPXfAR2XkLuL2-Q4O8r_cR-caUe9M8-4YH5D00_U6synz9yW5izNIF238_G0AaTIqoGMKltCO1dydgdwrFoe6pUWTU9FXbovxLKISronIXL41_0gT232ipJh9EyfURsDnK2bC5Ciq8fmt7gdaZT6a9QyM-NIHb9nF03Nw5aIykYAQ&sig=AOD64_0JZoaEAzM3IJTd2_MR_yZT21yteA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE)[9.9元囤算力，  
Token一站式  
调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CjkYP7LYCarL5HKCsodAP8NmdiAWf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE-gFP0LiClvNo-dcD4oV3-pwdLEM8IEaTmd_N1471T5PHnU0HNh6cQ3oevbibaF0LPzHREKIm5pDmnVVZ2HUSBxA4dR7LS5daUKJecryuRLB6lBnGmJNXuqH36aGZR6clv4z27LHvbB9OSpwe1xLFItH4VdXgV2zJ-g5r65TFF6fPoyjJ0lrGiYpBjpTQKQ6LhhnJRTCgB4m-e7B79Ro6qQzyYvVWjAu3w5VQYYLl7ABBW5u_pcuGLU89DlMAFlQ7cEmSeio-vC9bNd-Hhwc81tcdauHOzUAFk255aKwMNkKI4nRwtqwJOxOAx3R1GTqaFLWxeArxxy5SODSRwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY_YXH3f6ylAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMI8aPH3f6ylAMVIFYIBB3wbAdR8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE&num=1&cid=CAQS0gEABaugffHsjmd3YLUnDt6_vfUkBiroXysFmuai4UCZygRBSc3i3QBnxzmZTMYZ_iWEdgDB59gQv65l5SrU49aP_ND_hREGQdBE_DWT-mCpCrm9APPXfAR2XkLuL2-Q4O8r_cR-caUe9M8-4YH5D00_U6synz9yW5izNIF238_G0AaTIqoGMKltCO1dydgdwrFoe6pUWTU9FXbovxLKISronIXL41_0gT232ipJh9EyfURsDnK2bC5Ciq8fmt7gdaZT6a9QyM-NIHb9nF03Nw5aIykYAQ&sig=AOD64_0JZoaEAzM3IJTd2_MR_yZT21yteA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CjkYP7LYCarL5HKCsodAP8NmdiAWf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE-gFP0LiClvNo-dcD4oV3-pwdLEM8IEaTmd_N1471T5PHnU0HNh6cQ3oevbibaF0LPzHREKIm5pDmnVVZ2HUSBxA4dR7LS5daUKJecryuRLB6lBnGmJNXuqH36aGZR6clv4z27LHvbB9OSpwe1xLFItH4VdXgV2zJ-g5r65TFF6fPoyjJ0lrGiYpBjpTQKQ6LhhnJRTCgB4m-e7B79Ro6qQzyYvVWjAu3w5VQYYLl7ABBW5u_pcuGLU89DlMAFlQ7cEmSeio-vC9bNd-Hhwc81tcdauHOzUAFk255aKwMNkKI4nRwtqwJOxOAx3R1GTqaFLWxeArxxy5SODSRwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY_YXH3f6ylAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMI8aPH3f6ylAMVIFYIBB3wbAdR8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE&num=1&cid=CAQS0gEABaugffHsjmd3YLUnDt6_vfUkBiroXysFmuai4UCZygRBSc3i3QBnxzmZTMYZ_iWEdgDB59gQv65l5SrU49aP_ND_hREGQdBE_DWT-mCpCrm9APPXfAR2XkLuL2-Q4O8r_cR-caUe9M8-4YH5D00_U6synz9yW5izNIF238_G0AaTIqoGMKltCO1dydgdwrFoe6pUWTU9FXbovxLKISronIXL41_0gT232ipJh9EyfURsDnK2bC5Ciq8fmt7gdaZT6a9QyM-NIHb9nF03Nw5aIykYAQ&sig=AOD64_0JZoaEAzM3IJTd2_MR_yZT21yteA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CjkYP7LYCarL5HKCsodAP8NmdiAWf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE-gFP0LiClvNo-dcD4oV3-pwdLEM8IEaTmd_N1471T5PHnU0HNh6cQ3oevbibaF0LPzHREKIm5pDmnVVZ2HUSBxA4dR7LS5daUKJecryuRLB6lBnGmJNXuqH36aGZR6clv4z27LHvbB9OSpwe1xLFItH4VdXgV2zJ-g5r65TFF6fPoyjJ0lrGiYpBjpTQKQ6LhhnJRTCgB4m-e7B79Ro6qQzyYvVWjAu3w5VQYYLl7ABBW5u_pcuGLU89DlMAFlQ7cEmSeio-vC9bNd-Hhwc81tcdauHOzUAFk255aKwMNkKI4nRwtqwJOxOAx3R1GTqaFLWxeArxxy5SODSRwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY_YXH3f6ylAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMI8aPH3f6ylAMVIFYIBB3wbAdR8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE&num=1&cid=CAQS0gEABaugffHsjmd3YLUnDt6_vfUkBiroXysFmuai4UCZygRBSc3i3QBnxzmZTMYZ_iWEdgDB59gQv65l5SrU49aP_ND_hREGQdBE_DWT-mCpCrm9APPXfAR2XkLuL2-Q4O8r_cR-caUe9M8-4YH5D00_U6synz9yW5izNIF238_G0AaTIqoGMKltCO1dydgdwrFoe6pUWTU9FXbovxLKISronIXL41_0gT232ipJh9EyfURsDnK2bC5Ciq8fmt7gdaZT6a9QyM-NIHb9nF03Nw5aIykYAQ&sig=AOD64_0JZoaEAzM3IJTd2_MR_yZT21yteA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CjkYP7LYCarL5HKCsodAP8NmdiAWf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE-gFP0LiClvNo-dcD4oV3-pwdLEM8IEaTmd_N1471T5PHnU0HNh6cQ3oevbibaF0LPzHREKIm5pDmnVVZ2HUSBxA4dR7LS5daUKJecryuRLB6lBnGmJNXuqH36aGZR6clv4z27LHvbB9OSpwe1xLFItH4VdXgV2zJ-g5r65TFF6fPoyjJ0lrGiYpBjpTQKQ6LhhnJRTCgB4m-e7B79Ro6qQzyYvVWjAu3w5VQYYLl7ABBW5u_pcuGLU89DlMAFlQ7cEmSeio-vC9bNd-Hhwc81tcdauHOzUAFk255aKwMNkKI4nRwtqwJOxOAx3R1GTqaFLWxeArxxy5SODSRwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY_YXH3f6ylAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMI8aPH3f6ylAMVIFYIBB3wbAdR8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE&num=1&cid=CAQS0gEABaugffHsjmd3YLUnDt6_vfUkBiroXysFmuai4UCZygRBSc3i3QBnxzmZTMYZ_iWEdgDB59gQv65l5SrU49aP_ND_hREGQdBE_DWT-mCpCrm9APPXfAR2XkLuL2-Q4O8r_cR-caUe9M8-4YH5D00_U6synz9yW5izNIF238_G0AaTIqoGMKltCO1dydgdwrFoe6pUWTU9FXbovxLKISronIXL41_0gT232ipJh9EyfURsDnK2bC5Ciq8fmt7gdaZT6a9QyM-NIHb9nF03Nw5aIykYAQ&sig=AOD64_0JZoaEAzM3IJTd2_MR_yZT21yteA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIsp_H3f6ylAMVIFYIBB3wbAdREAEYASAAEgKJLfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWHEUI_KDBJcmnV6VKpdx5S2gUd3n2VOi_FQIaZYp5cVBw-1KPnsWkQHKTtX2XkImbKu47hYGjjgDW_BGQSBIdXzFfHbBmA4sGrwRP8YmeAl7aivcXjk5crWrXpIDlpUHH4m6AsAXy8umgRuhoGVvoL1rKe9Pmv1EBSoGqpkotQocn3CncV9fmdHTUXoNQbP1dNdfiY3XJH6d94m_s87ylS9fGpKz0C0hMQk2Ci8Ig2kWtRRDE8k9RbBINCrjdzG5EQUEHX2kKI3eB1ycpdh2ATmr_hklV2ap6RXuO6swwmu2L-y4XM7TLWbdNzRQRCdhG3u0ENX2bJj1ZaOKACN2rDApbknMsuVhg6hQwRbVRXDcQ64O99pdLIK2sPLHZ495NUqnz2Nry_DJ_VemlaFz1ILLpKQiGKyzQzChQ1K0ytvdY-heGACFmjpdplvVFl68V8vX8GUD0nInsIuJE33G5D9sljFG8C-BtAwXA5YAkGYNEWPXsSXgixkwFRoErKOdCzqIrE2UcEIFStE-RXqkLQ53AP3UVwJLlr3uAc0DarpALOrj1-2yAPlXyMsHrBr7-j3wcmcpOYYc5d-83KKhDn4d6pdz6gPcVciORsOdE5jzsYqdU4iCijEIEZ7mGl8DvXfKgM55YPWMtSvq2D7H_vucFak_NfhjjuNWo3OUZRGgfey23q46VLHS2ePxdU3BFiqmeRIOHwNsUFu_hzTLlptIn74Gtz_cm1ar2m2yDUZ-1YYKs-nafWXLj9h_qek2ZQ8jWmjcRTOyr88MzomxKF625O-qbAvkMXA1ugy0h-hcH21lerign54tRznR1de2gncMq1Yf0m2IW6RewboV1LuOVnTW4qMYfWWqN5BM22K27UuHx-0XpMsO89ND9BESso0lq39wiaP7MaoMIagRgz91G30cHNt6nTa1ZSGeD7jjBWnaTgwx9zsLLG6rhIIPzE-JYV07U1r6twtNvZJUrAtM6VoOWpI6Tm-Z_0Gh_7u384-aMqeNH7CfpGb5EpkUHYateMZH2MpkjqJoYjkJLeFFyV9Us5DJHZx1Kk0B6CWtISAu1XTZVaV1iEMg-3KtkEqqr0PQcrmSzICDgMWK3924Jkh_HrWxjLD4ZZNu6jkRyXFJj4MQ2OROcd2cjPXrxCkSYD2EqR9_H0K1cIhn6WweC7pYlorEo22oTTMw0cjJ3laQjXtxY4930eAWRisNYuqpwCKJfX3b2PYYxXnulgy5ReaFB08yaqXx9vAaRh5BjVhqEiR-jLx5x5yYlRt1g_WRDe1FEnExBpCXHZNvfnjni-AHzkvzGUglpaGUJdNqFf6l9TIYXekY1wqoXALW9F0MtGNvb0PHLjy9fJ2V_8s6L0a8ADl1FinvI_VQPA5HJa19T0BYfxRDxy70Cctu4MB6qYAT6YFy-QzjGVdzSUlxfHVsV0TMtaNhQMW2W5tdlsMPySNwx30OveBTA8MI6Y26Qd1mJyxgLa_qq-dWFHGIuTYEpn9bJlgVTx-sl-MBrFIjGdz6-IeRZ04AZUAFi7V1rmj4n1lzw2gT9wEnfU94HYBOPDdQz1aJigNRpdkzNMZ4TFzpVT-Zx6X4XzmwHFFn0sm0vUw-kotHqKnNZI8b-tYlhjRqVSuOalUBfMhl_8ZOEUPbHoeyVDI1OJfvdllnOb7S44QeF7y7YzWyskQfCI2AQB2NUIsCMGxgL5njFzeIIzfi33C4T8JpX_KOa44o0v0H4BXCtTQuNKdaYGJYcFkKs887Bk3rbg7AKO2n43RqnVddSnqAd35rsXsHFM40AFWpGAHxerdpg_t1MyOhn_WW3b_hNfuI4StYPGdRAtuiDj__e1GzoAi3VjL_TlJKhRfbmHgIuTjgRQ6Yf2Cu9Hd8YLb05WdGEeSWfxjHZPbinIMoyLqxVCn-XmXRDtqNmKfN0JXAgX7a6xxG183WE3Wd0B7uoAKNANvvnF7PbvUpAppScohHa_3IYowOdhlVgOJxJkRk0tTrBNa8qPWTVwoY6KCZnq93DqZ1Z6aStS3Yeu_GMHzC_VcXKCip0ef9kWIhPez63W8xxAzRdjd6DloqUTAFvKcIzytpNIgfpAR6oI48dGIKGnpuOiXcfzkQ55-B1FhAd2pG3D2uELy-ms712V1K4MJwA0Ah0NZ1sAQAH0c42tzKTS8aOaIgwHc9lwrlotXlYo1qmUUfSZlTVWWa-T9A1xWEavvduHTJMjnVY3Fa3Hujw62iVRkvCLwKPJdvuRWmTUcDZKwb4GRzE4ynGnBYtsBF4E8-oINKlB4r2fjQsAyk-4f-UTctdT038Y7_pwflLMyEj6dvLbObw6g86Sy2d1HQZPEolrKZaeoR6kU4UPSIn0MFAjTa6N-MXGBLfKGZ1VNqljAio9kaOybH6fGCttSPZLExKKnXD0EJp0k91w2xMgX5KEvHh1O7ZqANN4OHlpy4T4O_mvkg&opi=122715837)

**MPI_CHAR**

: - char

**MPI_BYTE**
: - See standard; like unsigned char

**MPI_SHORT**
: - short

**MPI_INT**
: - int

**MPI_LONG**
: - long

**MPI_FLOAT**
: - float

**MPI_DOUBLE**
: - double

**MPI_UNSIGNED_CHAR**
: - unsigned char

**MPI_UNSIGNED_SHORT**
: - unsigned short

**MPI_UNSIGNED**
: - unsigned int

**MPI_UNSIGNED_LONG**
: - unsigned long

**MPI_LONG_DOUBLE**
: - long double (some systems may not implement)

**MPI_LONG_LONG_INT**
: 
  - long long (some systems may not implement)
  
  The following are datatypes for the MPI functions MPI_MAXLOC *and* MPI_MINLOC *.*

**MPI_FLOAT_INT**
: - struct { float, int }

**MPI_LONG_INT**
: - struct { long, int }

**MPI_DOUBLE_INT**
: - struct { double, int }

**MPI_SHORT_INT**
: - struct { short, int }

**MPI_2INT**
: - struct { int, int }

**MPI_LONG_DOUBLE_INT**
: 
  - struct { long double, int }; this is an OPTIONAL type, and may be set to NULL
  
  Note that there is no *MPI_LONG_LONG_INT* type corresponding to a *struct { long long, int }* .
  
  Special datatypes for C and Fortran

**MPI_PACKED**
: - For *MPI_Pack* and *MPI_Unpack*

**MPI_UB**

- For *MPI_Type_struct* ; an upper-bound indicator

**MPI_LB**

- For *MPI_Type_struct* ; a lower-bound indicator

## Fortran Datatypes

**MPI_REAL**

: - *REAL*

**MPI_INTEGER**
: - *INTEGER*

**MPI_LOGICAL**
: - *LOGICAL*

**MPI_DOUBLE_PRECISION**
: - *DOUBLE PRECISION*

**MPI_COMPLEX**
: - *COMPLEX*

**MPI_DOUBLE_COMPLEX**
: 
  - *complex*16* (or *complex*32* ) where supported.
  
  The following datatypes are optional

**MPI_INTEGER1**
: - *integer*1* if supported

**MPI_INTEGER2**
: - *integer*2* if supported

**MPI_INTEGER4**
: - *integer*4* if supported

**MPI_REAL4**
: - *real*4* if supported

**MPI_REAL8**
: 
  - *real*8* if supported
  
  The following are datatypes for the MPI functions *MPI_MAXLOC* and *MPI_MINLOC* . In Fortran, these datatype always consist of two elements of the same Fortran type.

**MPI_2INTEGER**
: - *INTEGER,INTEGER*

**MPI_2REAL**
: - *REAL, REAL*

**MPI_2DOUBLE_PRECISION**
: - *DOUBLE PRECISION, DOUBLE PRECISION*

**MPI_2COMPLEX**
: - *COMPLEX, COMPLEX*

**MPI_2DOUBLE_COMPLEX**
: - *complex*16, complex*16*

## Communicators

Communicators are of type *MPI_Comm* in C and *INTEGER* in Fortran

**MPI_COMM_WORLD**
: - Contains all of the processes

**MPI_COMM_SELF**
: - Contains only the calling process

## Groups

Groups are of type *MPI_Group* in C and *INTEGER* in Fortran

**MPI_GROUP_EMPTY**
: - A group containing no members.

## Results Of The Compare Operations

**MPI_IDENT**

: - Identical

**MPI_CONGRUENT**
: - (only for *MPI_COMM_COMPARE* ) The groups are identical

**MPI_SIMILAR**
: - Same members, but in a different order

**MPI_UNEQUAL**
: - Different

## Collective Operations

The collective combination operations ( *MPI_REDUCE* , *MPI_ALLREDUCE* , *MPI_REDUCE_SCATTER* , and *MPI_SCAN* ) take a combination operation. This operation is of type *MPI_Op* in C and of type *INTEGER* in Fortran. The predefined operations are

**MPI_MAX**
: - return the maximum

**MPI_MIN**
: - return the minumum

**MPI_SUM**
: - return the sum

**MPI_PROD**
: - return the product

**MPI_LAND**
: - return the logical and

**MPI_BAND**
: - return the bitwise and

**MPI_LOR**
: - return the logical or

**MPI_BOR**
: - return the bitwise of

**MPI_LXOR**
: - return the logical exclusive or

**MPI_BXOR**
: - return the bitwise exclusive or

**MPI_MINLOC**
: - return the minimum and the location (actually, the value of the second element of the structure where the minimum of the first is found)

**MPI_MAXLOC**
: - return the maximum and the location

## Notes On Collective Operations

The reduction functions ( *MPI_Op* ) do not return an error value. As a result, if the functions detect an error, all they can do is either call *MPI_Abort* or silently skip the problem. Thus, if you change the error handler from *MPI_ERRORS_ARE_FATAL* to something else, for example, *MPI_ERRORS_RETURN* , then no error may be indicated.

The reason for this is the performance problems in ensuring that all collective routines return the same error value.

Note that not all datatypes are valid for these functions. For example, *MPI_COMPLEX* is not valid for *MPI_MAX* and *MPI_MIN* . In addition, the MPI 1.1 standard did not include the C types *MPI_CHAR* and *MPI_UNSIGNED_CHAR* among the lists of arithmetic types for operations like *MPI_SUM* . However, since the C type *char* is an integer type (like *short* ), it should have been included. The MPI Forum will probably include *char* and *unsigned char* as a clarification to MPI 1.1; until then, users are advised that MPI implementations may not accept *MPI_CHAR* and *MPI_UNSIGNED_CHAR* as valid datatypes for *MPI_SUM* , *MPI_PROD* , etc. MPICH does allow these datatypes.

## Permanent Key Values

These are the same in C and Fortran

**MPI_TAG_UB**
: - Largest tag value

**MPI_HOST**
: - Rank of process that is host, if any

**MPI_IO**

- Rank of process that can do I/O
**MPI_WTIME_IS_GLOBAL**
: - Has value 1 if *MPI_WTIME* is globally synchronized.

## Null Objects

**MPI_COMM_NULL**

: - Null communicator

**MPI_OP_NULL**
: - Null operation

**MPI_GROUP_NULL**
: - Null group

**MPI_DATATYPE_NULL**
: - Null datatype

**MPI_REQUEST_NULL**
: - Null request

**MPI_ERRHANDLER_NULL**
: - Null error handler

## Predefined Constants

**MPI_MAX_PROCESSOR_NAME**

: - Maximum length of name returned by *MPI_GET_PROCESSOR_NAME*

**MPI_MAX_ERROR_STRING**
: - Maximum length of string return by *MPI_ERROR_STRING*

**MPI_UNDEFINED**
: - Used by many routines to indicated undefined or unknown integer value

**MPI_UNDEFINED_RANK**
: - Unknown rank

**MPI_KEYVAL_INVALID**
: - Special keyval that may be used to detect uninitialized keyvals.

**MPI_BSEND_OVERHEAD**
: - Add this to the size of a *MPI_BSEND* buffer for each outstanding message

**MPI_PROC_NULL**
: - This rank may be used to send or receive from no-one.

**MPI_ANY_SOURCE**
: - In a receive, accept a message from anyone.

**MPI_ANY_TAG**
: - In a receive, accept a message with any tag value.

**MPI_BOTTOM**
: - May be used to indicate the bottom of the address space

## Topology Types

**MPI_GRAPH**

: - General graph

**MPI_CART**
: - Cartesian grid

## Mpi Status

The *MPI_Status* datatype is a structure. The three elements for use by programmers are

**MPI_SOURCE**
: - Who sent the message

**MPI_TAG**
: - What tag the message was sent with

**MPI_ERROR**
: - Any error return

## Special Mpi Types And Functions

**MPI_Aint**

: - C type that holds any valid address.

**MPI_Handler_function**
: - C function for handling errors (see *MPI_Errhandler_create* ) .

**MPI_User_function**
: - C function to combine values (see collective operations and *MPI_Op_create* )

**MPI_Copy_function**
: - Function to copy attributes (see *MPI_Keyval_create* )

**MPI_NULL_COPY_FN**
: - Predefined copy function

**MPI_Delete_function**
: - Function to delete attributes (see *MPI_Keyval_create* )

**MPI_NULL_DELETE_FN**
: - Predefined delete function

**MPI_DUP_FN**
: - Predefined duplication function

**MPI_ERRORS_ARE_FATAL**
: - Error handler that forces exit on error

**MPI_ERRORS_RETURN**
: - Error handler that returns error codes (as value of MPI routine in C and through last argument in Fortran)

## Mpi Error Classes

**MPI_SUCCESS**

: - Successful return code

**MPI_ERR_BUFFER**
: - Invalid buffer pointer

**MPI_ERR_COUNT**
: - Invalid count argument

**MPI_ERR_TYPE**
: - Invalid datatype argument

**MPI_ERR_TAG**
: - Invalid tag argument

**MPI_ERR_COMM**
: - Invalid communicator

**MPI_ERR_RANK**
: - Invalid rank

**MPI_ERR_ROOT**
: - Invalid root

**MPI_ERR_GROUP**
: - Null group passed to function

**MPI_ERR_OP**
: - Invalid operation

**MPI_ERR_TOPOLOGY**
: - Invalid topology

**MPI_ERR_DIMS**
: - Illegal dimension argument

**MPI_ERR_ARG**
: - Invalid argument

**MPI_ERR_UNKNOWN**
: - Unknown error

**MPI_ERR_TRUNCATE**
: - message truncated on receive

**MPI_ERR_OTHER**
: - Other error; use Error_string

**MPI_ERR_INTERN**
: - internal error code

**MPI_ERR_IN_STATUS**
: - Look in status for error value

**MPI_ERR_PENDING**
: - Pending request

**MPI_ERR_REQUEST**
: - illegal mpi_request handle

**MPI_ERR_LASTCODE**
: - Last error code -- always at end

## Location

/home/MPI/mansrc/mpiconsts.txt