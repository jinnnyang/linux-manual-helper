---
title: cvs2git(1) - Linux man page
source: "https://linux.die.net/man/1/cvs2git"
---

# cvs2git(1) - Linux man page

## Name

cvs2git - convert a cvs repository into a git repository

## Synopsis

**cvs2git** [ *OPTION* ]... *OUTPUT-OPTIONS CVS-REPOS-PATH* **  
cvs2git** [ *OPTION* ]... *--options=PATH*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CrUbSg44BatiBDrqG_tMPyOyd6AWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTjAU_QOE4TwEhx6ABWjjrOXOXVaWuX-WhwrkEmL02KrzF7x70gYG8sUYjsG5pSG21-qRoJeZtHKr5MQGRAw-uAhJb9uXKxS8gw8RY_GCjvvInq0yHrgdlid9_xyxOK9GCChSUnFvR3aic_kP3UnqmZ3Ipa2pJwSmI9EdmEWstK2BHdCCWft59dvo4PNjEjp30qpyVibBhBz0mrbikoUuMNAidgrrw-mnim-BOeHPv95dfpJR8IeSoBVQzU7KkdyYmijgfpYCL7VPpAYgE9psKzGg-fFOipG6pZKwvzRkdUbLtTj1ELwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4N3DhuSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIrNTHhuSwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE&num=1&cid=CAQS0gEABaugfUNacdSW95beZ3g3hWZ7bKsyEr1OJ_cFVNirJ0Uo9fR5cGoAPOMLbHBWLkQ12h-MfkNs8EnhBfubf608S7fXwOiHCKGL8D11M4M9Zuk9Ma8PtFaovSTSIyoGYI7BeE2EVaQjTmE0FBKcIrQUEUpjpDcfIjOzsLzbP0j6EKGFYGNmJWe7KqqKkTKiN4DTzG1_BzmTF0DTV-sCDOkBYqqTdPqMmFDYTGZp0EcsMMWzEsfXxMVBSUkIAbHShvgijWBPKOZT90bIqn5mxYWocpIYAQ&sig=AOD64_2uQ3zs5POJ8LLdzaSAHDBfkfryHw&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE)[OpenClaw  
一键部署，  
开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CrUbSg44BatiBDrqG_tMPyOyd6AWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTjAU_QOE4TwEhx6ABWjjrOXOXVaWuX-WhwrkEmL02KrzF7x70gYG8sUYjsG5pSG21-qRoJeZtHKr5MQGRAw-uAhJb9uXKxS8gw8RY_GCjvvInq0yHrgdlid9_xyxOK9GCChSUnFvR3aic_kP3UnqmZ3Ipa2pJwSmI9EdmEWstK2BHdCCWft59dvo4PNjEjp30qpyVibBhBz0mrbikoUuMNAidgrrw-mnim-BOeHPv95dfpJR8IeSoBVQzU7KkdyYmijgfpYCL7VPpAYgE9psKzGg-fFOipG6pZKwvzRkdUbLtTj1ELwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4N3DhuSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIrNTHhuSwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE&num=1&cid=CAQS0gEABaugfUNacdSW95beZ3g3hWZ7bKsyEr1OJ_cFVNirJ0Uo9fR5cGoAPOMLbHBWLkQ12h-MfkNs8EnhBfubf608S7fXwOiHCKGL8D11M4M9Zuk9Ma8PtFaovSTSIyoGYI7BeE2EVaQjTmE0FBKcIrQUEUpjpDcfIjOzsLzbP0j6EKGFYGNmJWe7KqqKkTKiN4DTzG1_BzmTF0DTV-sCDOkBYqqTdPqMmFDYTGZp0EcsMMWzEsfXxMVBSUkIAbHShvgijWBPKOZT90bIqn5mxYWocpIYAQ&sig=AOD64_2uQ3zs5POJ8LLdzaSAHDBfkfryHw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CrUbSg44BatiBDrqG_tMPyOyd6AWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTjAU_QOE4TwEhx6ABWjjrOXOXVaWuX-WhwrkEmL02KrzF7x70gYG8sUYjsG5pSG21-qRoJeZtHKr5MQGRAw-uAhJb9uXKxS8gw8RY_GCjvvInq0yHrgdlid9_xyxOK9GCChSUnFvR3aic_kP3UnqmZ3Ipa2pJwSmI9EdmEWstK2BHdCCWft59dvo4PNjEjp30qpyVibBhBz0mrbikoUuMNAidgrrw-mnim-BOeHPv95dfpJR8IeSoBVQzU7KkdyYmijgfpYCL7VPpAYgE9psKzGg-fFOipG6pZKwvzRkdUbLtTj1ELwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4N3DhuSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIrNTHhuSwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE&num=1&cid=CAQS0gEABaugfUNacdSW95beZ3g3hWZ7bKsyEr1OJ_cFVNirJ0Uo9fR5cGoAPOMLbHBWLkQ12h-MfkNs8EnhBfubf608S7fXwOiHCKGL8D11M4M9Zuk9Ma8PtFaovSTSIyoGYI7BeE2EVaQjTmE0FBKcIrQUEUpjpDcfIjOzsLzbP0j6EKGFYGNmJWe7KqqKkTKiN4DTzG1_BzmTF0DTV-sCDOkBYqqTdPqMmFDYTGZp0EcsMMWzEsfXxMVBSUkIAbHShvgijWBPKOZT90bIqn5mxYWocpIYAQ&sig=AOD64_2uQ3zs5POJ8LLdzaSAHDBfkfryHw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CrUbSg44BatiBDrqG_tMPyOyd6AWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTjAU_QOE4TwEhx6ABWjjrOXOXVaWuX-WhwrkEmL02KrzF7x70gYG8sUYjsG5pSG21-qRoJeZtHKr5MQGRAw-uAhJb9uXKxS8gw8RY_GCjvvInq0yHrgdlid9_xyxOK9GCChSUnFvR3aic_kP3UnqmZ3Ipa2pJwSmI9EdmEWstK2BHdCCWft59dvo4PNjEjp30qpyVibBhBz0mrbikoUuMNAidgrrw-mnim-BOeHPv95dfpJR8IeSoBVQzU7KkdyYmijgfpYCL7VPpAYgE9psKzGg-fFOipG6pZKwvzRkdUbLtTj1ELwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4N3DhuSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIrNTHhuSwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE&num=1&cid=CAQS0gEABaugfUNacdSW95beZ3g3hWZ7bKsyEr1OJ_cFVNirJ0Uo9fR5cGoAPOMLbHBWLkQ12h-MfkNs8EnhBfubf608S7fXwOiHCKGL8D11M4M9Zuk9Ma8PtFaovSTSIyoGYI7BeE2EVaQjTmE0FBKcIrQUEUpjpDcfIjOzsLzbP0j6EKGFYGNmJWe7KqqKkTKiN4DTzG1_BzmTF0DTV-sCDOkBYqqTdPqMmFDYTGZp0EcsMMWzEsfXxMVBSUkIAbHShvgijWBPKOZT90bIqn5mxYWocpIYAQ&sig=AOD64_2uQ3zs5POJ8LLdzaSAHDBfkfryHw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE)[天翼云-安全隔离版  
OpenClaw部署服务,低至8.8  
元/月](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CrUbSg44BatiBDrqG_tMPyOyd6AWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTjAU_QOE4TwEhx6ABWjjrOXOXVaWuX-WhwrkEmL02KrzF7x70gYG8sUYjsG5pSG21-qRoJeZtHKr5MQGRAw-uAhJb9uXKxS8gw8RY_GCjvvInq0yHrgdlid9_xyxOK9GCChSUnFvR3aic_kP3UnqmZ3Ipa2pJwSmI9EdmEWstK2BHdCCWft59dvo4PNjEjp30qpyVibBhBz0mrbikoUuMNAidgrrw-mnim-BOeHPv95dfpJR8IeSoBVQzU7KkdyYmijgfpYCL7VPpAYgE9psKzGg-fFOipG6pZKwvzRkdUbLtTj1ELwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4N3DhuSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIrNTHhuSwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE&num=1&cid=CAQS0gEABaugfUNacdSW95beZ3g3hWZ7bKsyEr1OJ_cFVNirJ0Uo9fR5cGoAPOMLbHBWLkQ12h-MfkNs8EnhBfubf608S7fXwOiHCKGL8D11M4M9Zuk9Ma8PtFaovSTSIyoGYI7BeE2EVaQjTmE0FBKcIrQUEUpjpDcfIjOzsLzbP0j6EKGFYGNmJWe7KqqKkTKiN4DTzG1_BzmTF0DTV-sCDOkBYqqTdPqMmFDYTGZp0EcsMMWzEsfXxMVBSUkIAbHShvgijWBPKOZT90bIqn5mxYWocpIYAQ&sig=AOD64_2uQ3zs5POJ8LLdzaSAHDBfkfryHw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImM_HhuSwlAMVOoN_BB1IdgddEAEYASAAEgLqXfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVVaLUp0HGsGPnMoZFZRqcaS2pvzW3Jy5EnmBmPqxjREdsQaNJ8wI-cd24p8vVT97C3fvx9bSSLOS4Zjd0QUwHYOT4y61C3_ShWbuHh6gpM0KQ9lIWxG0UzRpUXF8roudn4szkEExxXvUCNELhuNcN95IlQDtOn1NSoZc3qYxFsXHE7t2o3fuFMvc0EXJ-5tB2iS25FHB1BTHJwcsOyv4BGrhx5u9Hss2ZcT9YJYj7UjE8cNXoq7GhnaohFGJMyVGF6J6e-o_w6VmfNq-d30MrxG7qeLSRKZMqQRNJuS1yEftyOB-OFpsSYD3hkJi1rlgSzXexWqO0-996aFv3owLZciLrUFxGCkQX3-dtC9JCyiU9t9I7N4Qv2dLLph1xT02RAJRoaAEy4X9VXEdKAjlSbAH84spID9KCXrMyhdhHs9fe6Ez_TQDc0SIkRxU0ycajA_NCbIqpZUcPh49sR7dVz6i0ZQEdb77hbhxk-SoNimOVsb18GHPvp8SdQQxY6pZBNE_JdMGgIT9qsqEd9rb9eIhSads7wuZpeg5Cj-b_hMB-oFsxMWshw_juAL-jWcwwVTS8x6Vo0p05U_5dCAoXDPfhe6Vl1jcSW520AGadKihsVsuitwVN0OdC8Xdt5GjqlknlXcCw9j2BueOKNVncxSEB3l02rpae_grlgNIU8pcIlt5R2k7NkzJ-KvKFw0L-LutXZkXhOlOV1fKymr1KJIK_LR8fzbD8d0PMPp4r9uVG3whGxBvTdtJp55yzICmJg9Z4tULThmC459qE7_4VsfbFZekdIuVHHdu43JP3zjfw-RRvVQ_e65i6qoDh9dM7ZftENcrGeg94Qz3ksWRo6Wahu8rBnhdT2g2r0C-28BgbFrEjtebwiYJ5iX_1qZJgsJyJfOxXwsUz5hYoaegyB-Szl67u0tJuvESQvKKBX7GOfRh61QDIR8AweoemHbF-AzvV6_EUo_JVMLB6N6aTUIxzEJRym1mpPhVwKH_63G8wPD2PLB2rl0QU-NJEK8MML7X4l0cqF_hO9apzhFXBFyNM5o7ULSXPMXC4CLIn8BsRr0pO6rdyRgM_Iao5Mi1dZRMtpDtmmQjDmGzvSLaXEk8ctF8nQObWJ-iPJ4qCPCQOn5oyeCOLpKxOYeq8TdnkqAxn45Nq2UsXgfw7H6_St5LZ70AYVL3TpcKKBK-yGuqW_X6-LNpZWkUwol9K2zjbs2xSeVJj8pUZy8s1khdqmLpsBbnvE21RalKBAgl_PDWykPligCXaF3BryUm8s1wg9Z8yvX4nrcqrtHGlWbsoZIT8abYp9YRzVqolQ_KUlTYS8JUGHyvsxPRvuutIIvQaye4jM9NxYzL6d6QwKVI3hpIur1_bkepT-KhMT4TRI2ZmhUQoKZhPcx2EEI6SzEydNE7eV-8aI_bA4xHl1q-GIT6TnAXQyfE_ZjCRWmZnUa9sKEyhV32ifSCVb-HF8-Qb-dfuBNVl6nn-suqZVBedWe8kZCPhNKlX4mQn3zC50JW7vCjdOd0piqNLUCUcoDpAp0u8zSnzw5P_TPmxijR3bYP_pBvUF_VlUjigx9aFjxtv4FR_zY8H1O4MGfnwa-XJUpK1AJe0gKffjnbYMVx2q_UdLUSzUU5sIkxDqvUwJm3PR6njdWmCKhVwlJyQYJ0th_0o6WtqzRFz_5igeKKF4XP9FERqxZPOZRLpJolnMLK29Pu7oNrCmo9zJM52qWstNzLaby6hT4PkWaXMjPMY33GeQTwTOCN8anoJBT00mGNZC2aIulTIpSC4Yk_VM92RZRWCuRt8LYdR5xi4Kf6ZjiU_W72Rp9YKrqQ_zxjnq7c-Ot3f1_V8FURd2BhRAmb3z2Mo8WJJzi6Rh-SaKdYbKMg9BXd8T3NkRyskxGlyL4oilcalz5_NaEPm6kNYZSUrRcNIHWnIdzTFfS2lDqUR0aD4TPFehtKPXG-t0MaqDhsAofheJBy5JzCMcPT6X09PjSXXZzkn30dY-Ozz3PEca7LnbK8IzuWwSpC-sofYG9DMuW9ROASqxJ6HkEIyFZYuT5evnkgaX0E75DPMh7Y8obVExVaGqHLfdBAD7XpykCQg1R-olTENEutE8BzK4y27-yaokLnLBzRqRUP5yXqvs17kKCh_4grF13jqeq6aOLhSRpmPu7CeWuv-MJSpEuBBkj3yAZicnWyrJfSkYI-8I7CL2_HmI8_CC90VM3w61P8lI2uxkUZEkZrI8lNICXo315Ug4c83FzZxa8hYw0dAyVlpPPoperXSjOl42FmaNGxkuNfvfFazLwxQsbHMsZ9yZvmfYbZijJ8G2acsN9QTXnaA2AiDJRHHr0rLM1evkB_wVhrl-TFctn3uUXPVtdW58Do93I4uZz7x8HFYdKb_IanS3vVvaYK4QGaBwNeaRSKo4i8zbHw-Gug&opi=122715837)

Create a new git repository based on the version history stored in a CVS repository. Each CVS commit will be mirrored in the git repository, including such information as date of commit and id of the committer.

The output of this program are a "blobfile" and a "dumpfile", which together can be loaded into a git repository using "git fast-import".

*CVS-REPOS-PATH* is the filesystem path of the part of the CVS repository that you want to convert. This path doesn't have to be the top level directory of a CVS repository; it can point at a project within a repository, in which case only that project will be converted. This path or one of its parent directories has to contain a subdirectory called CVSROOT (though the CVSROOT directory can be empty).

It is not possible directly to convert a CVS repository to which you only have remote access, but the FAQ describes tools that may be used to create a local copy of a remote CVS repository.

## Options

## Configuration Via Options File

**--options** = *path*

: Read the conversion options from *path* instead of from the command line. This option allows far more conversion flexibility than can be achieved using the command-line alone. See the documentation for more information. Only the following command-line options are allowed in combination with **--options** : **-h** / **--help** , **--help-passes** , **--version** , **-v** / **--verbose** , **-q** / **--quiet** , **-p** / **--pass** / **--passes** , **--dry-run** , **--profile** , **--trunk-only** , **--encoding** , and **--fallback-encoding** . Options are processed in the order specified on the command line.

## Output Options

**--blobfile** = *path*

: Write the "blob" data (containing revision contents) to *path* .

**--dumpfile** = *path*
: Write the revision data (branches and commits) to *path* .

**--dry-run**
: Do not create any output; just print what would happen.

## Conversion Options

**--trunk-only**

: Convert only trunk commits, not tags nor branches.

**--encoding** = *enc*
: Use *encoding* as the encoding for filenames, log messages, and author names in the CVS repos. This option may be specified multiple times, in which case the encodings are tried in order until one succeeds. Default: ascii. See [http://docs.python.org/lib/standard-encodings.html](http://docs.python.org/lib/standard-encodings.html) for a list of other standard encodings.

**--fallback-encoding** = *enc*
: If none of the encodings specified with **--encoding** succeed in decoding an author name or log message, then fall back to using *encoding* in lossy 'replace' mode. Use of this option may cause information to be lost, but at least it allows the conversion to run to completion. This option only affects the encoding of log messages and author names; there is no fallback encoding for filenames. (By using an **--options** file, it is possible to specify a fallback encoding for filenames.) Default: disabled.

**--retain-conflicting-attic-files**
: If a file appears both inside an outside of the CVS attic, retain the attic version in an SVN subdirectory called 'Attic'. (Normally this situation is treated as a fatal error.)

## Symbol Handling

**--symbol-transform** = *p:s*

: Transform RCS/CVS symbol names before entering them into Subversion. *pattern* is a Python regexp pattern that is matches against the entire symbol name; *replacement* is a replacement using Python's regexp reference syntax. You may specify any number of these options; they will be applied in the order given on the command line.

**--symbol-hints** = *path*
: Read symbol conversion hints from *path* . The format of *path* is the same as the format output by **--write-symbol-info** , namely a text file with four whitespace-separated columns: *project-id* , *symbol* , *conversion* , and *parent-lod-name* . *project-id* is the numerical ID of the project to which the symbol belongs, counting from 0. *project-id* can be set to '.' if project-specificity is not needed. *symbol-name* is the name of the symbol being specified. *conversion* specifies how the symbol should be converted, and can be one of the values 'branch', 'tag', or 'exclude'. If *conversion* is '.', then this rule does not affect how the symbol is converted. *parent-lod-name* is the name of the symbol from which this symbol should sprout, or '.trunk.' if the symbol should sprout from trunk. If *parent-lod-name* is omitted or '.', then this rule does not affect the preferred parent of this symbol. The file may contain blank lines or comment lines (lines whose first non-whitespace character is '#').

**--symbol-default** = *opt*
: Specify how to convert ambiguous symbols (those that appear in the CVS archive as both branches and tags). *opt* must be 'heuristic' (decide how to treat each ambiguous symbol based on whether it was used more often as a branch/tag in CVS), 'strict' (no default; every ambiguous symbol has to be resolved manually using **--force-branch** , **--force-tag** , or **--exclude** ), 'branch' (treat every ambiguous symbol as a branch), or 'tag' (treat every ambiguous symbol as a tag). The default is 'heuristic'.

**--force-branch** = *regexp*
: Force symbols whose names match *regexp* to be branches. *regexp* must match the whole symbol name.

**--force-tag** = *regexp*
: Force symbols whose names match *regexp* to be tags. *regexp* must match the whole symbol name.

**--exclude** = *regexp*
: Exclude branches and tags whose names match *regexp* from the conversion. *regexp* must match the whole symbol name.

**--keep-trivial-imports**
: Do not exclude branches that were only used for a single import. (By default such branches are excluded because they are usually created by the inappropriate use of **cvs import** .)

## Subversion Properties

**--username** = *name*

: Set the default username to *name* when cvs2svn needs to generate a commit for which CVS does not record the original username. This happens when a branch or tag is created. The default is to use no author at all for such commits.

**--auto-props** = *file*
: Specify a file in the format of Subversion's config file, whose [auto-props] section can be used to set arbitrary properties on files in the Subversion repository based on their filenames. (The [auto-props] section header must be present; other sections of the config file, including the enable-auto-props setting, are ignored.) Filenames are matched to the filename patterns case-insensitively.

**--mime-types** = *file*
: Specify an apache-style mime.types *file* for setting svn:mime-type.

**--eol-from-mime-type**
: For files that don't have the kb expansion mode but have a known mime type, set the eol-style based on the mime type. For such files, set svn:eol-style to "native" if the mime type begins with "text/", and leave it unset (i.e., no EOL translation) otherwise. Files with unknown mime types are not affected by this option. This option has no effect unless the **--mime-types** option is also specified.

**--default-eol** = *style*
: Set svn:eol-style to *style* for files that don't have the CVS 'kb' expansion mode and whose end-of-line translation mode hasn't been determined by one of the other options. *style* must be 'binary' (default), 'native', 'CRLF', 'LF', or 'CR'.

**--keywords-off**
: By default, cvs2svn sets svn:keywords on CVS files to "author id date" if the mode of the RCS file in question is either kv, kvl or unset. If you use the --keywords-off switch, cvs2svn will not set svn:keywords for any file. While this will not touch the keywords in the contents of your files, Subversion will not expand them.

**--keep-cvsignore**
: Include *.cvsignore* files in the output. (Normally they are unneeded because cvs2svn sets the corresponding *svn:ignore* properties.)

**--cvs-revnums**
: Record CVS revision numbers as file properties in the Subversion repository. (Note that unless it is removed explicitly, the last CVS revision number will remain associated with the file even after the file is changed within Subversion.)

## Extraction Options

**--use-cvs**

: Use CVS to extract revision contents. This option is slower than **--use-internal-co** or **--use-rcs** .

**--use-rcs**
: Use RCS 'co' to extract revision contents. This option is faster than **--use-cvs** but fails in some cases.

## Environment Options

**--tmpdir** = *path*

: Set the *path* to use for temporary data. Default is a directory called *cvs2svn-tmp* under the current directory.

**--co** = *path*
: Path to the *co* program. ( *co* is needed if the **--use-rcs** option is used.)

**--cvs** = *path*
: Path to the *cvs* program. ( *cvs* is needed if the **--use-cvs** option is used.)

## Partial Conversions

**--pass** = *pass*

: Execute only pass *pass* of the conversion. *pass* can be specified by name or by number (see **--help-passes** ).

**-p** *[start]:[end]* , **--passes** = *[start]:[end]*
: Execute passes *start* through *end* of the conversion (inclusive). *start* and *end* can be specified by name or by number (see **--help-passes** ). If *start* or *end* is missing, it defaults to the first or last pass, respectively. For this to work the earlier passes must have been completed before on the same CVS repository, and the generated data files must be in the temporary directory (see **--tmpdir** ).

## Information Options

**--version**

: Print the version number.

**-h** , **--help**
: Print the usage message and exit with success.

**--help-passes**
: Print the numbers and names of the conversion passes and exit with success.

**--man**

Output the unix-style manpage for this program to standard output.
**-v** , **--verbose**
: Print more information while running. This option may be specified twice to output voluminous debugging information.

**-q** , **--quiet**
: Print less information while running. This option may be specified twice to suppress all non-error output.

**--write-symbol-info** = *path*
: Write to *path* symbol statistics and information about how symbols were converted during CollateSymbolsPass.

**--skip-cleanup**
: Prevent the deletion of temporary files.

**--profile**
: Profile with 'hotshot' (into file *cvs2svn.hotshot* ).

## Files

A directory called *cvs2svn-tmp* (or the directory specified by **--tmpdir** ) is used as scratch space for temporary data files.

## Authors

Main authors are:  
C. Michael Pilato <[cmpilato@collab.net](mailto:cmpilato@collab.net)>  
Greg Stein <[gstein@lyra.org](mailto:gstein@lyra.org)>  
Branko Čibej <[brane@xbc.nu](mailto:brane@xbc.nu)>  
Blair Zajac <[blair@orcaware.com](mailto:blair@orcaware.com)>  
Max Bowsher <[maxb@ukf.net](mailto:maxb@ukf.net)>  
Brian Fitzpatrick <[fitz@red-bean.com](mailto:fitz@red-bean.com)>  
Tobias Ringström <[tobias@ringstrom.mine.nu](mailto:tobias@ringstrom.mine.nu)>  
Karl Fogel <[kfogel@collab.net](mailto:kfogel@collab.net)>  
Erik Hülsmann <[e.huelsmann@gmx.net](mailto:e.huelsmann@gmx.net)>  
David Summers <[david@summersoft.fay.ar.us](mailto:david@summersoft.fay.ar.us)>  
Michael Haggerty <[mhagger@alum.mit.edu](mailto:mhagger@alum.mit.edu)>

Manpage was written for the Debian GNU/Linux system by Laszlo 'GCS' Boszormenyi <[gcs@lsc.hu](mailto:gcs@lsc.hu)> (but may be used by others).

## See Also

**[cvs](https://linux.die.net/man/1/cvs)** (1), **[git](https://linux.die.net/man/1/git)** (1), **[git-fast-import](https://linux.die.net/man/1/git-fast-import)** (1)