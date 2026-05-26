---
title: ldapadd(1) - Linux man page
source: "https://linux.die.net/man/1/ldapadd"
---

# ldapadd(1) - Linux man page

## Name

ldapmodify, ldapadd - LDAP modify entry and LDAP add entry tools

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4wiTCb8Bate2F_G40PEP_vDXiQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAmAr9L-Kv4M-qAMByANIqgTbAU_QG-AOLQduR_PlkO_vhnw3VA9KrtEhxY4ROUm60d9FDxHpaTRf-henXIydEFlOtNMwXVvcnoqv-TsKipnzGFKnkPTLn5gi0uxbQu4_LGP64yH1zVSjxpZMeyaqCXCq4fEBgdaze36ZMqz_Xr3OMTvjVM0DZWfNOeCpngg9zBSYYnDlUXMBpkA-ve9FlFYfPdYyQ4HwfiHzrfMbOtDw6fpsH86nG9y129WuODJ1XyL1FKfW_UExZ3BUa9HDg1QEo4PUowC9347pevM6A8nRWp9OTwp_qA5MquhG2cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLPs76mSsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOTk86mSsZQDFXEcNAgdfvg1wfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE&num=1&cid=CAQS0QEABaugfU6ei3-2eKIXfJcEVg0cTzZYiNvel5hx6vVfk3GdbUrl8MVLBLIq9a_X9Ai_ek-RK2sVrM0PwFWdxKy3jKMbZfqp9IQbeXyxlnASQeZVmX1Neit0RUrT_Y97Jxk6pSXt0QfHhnq46Vt6UXXL3yUPXh50M3eEUxbSgwnYEU3prmENDyhbMOJ2C6eIJPSX2AGS0hX1V8__KmztnfCbwleNl-yIlx19DUw0TM_oEWHktuRMJNO66N6NkYJdGWmaVtfMivztwwCpoEbsXZE43xgB&sig=AOD64_1cQZiOOz4VnPFd7Atbs5mqyEmdRg&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE)[Open…  
一键  
部署…](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4wiTCb8Bate2F_G40PEP_vDXiQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAmAr9L-Kv4M-qAMByANIqgTbAU_QG-AOLQduR_PlkO_vhnw3VA9KrtEhxY4ROUm60d9FDxHpaTRf-henXIydEFlOtNMwXVvcnoqv-TsKipnzGFKnkPTLn5gi0uxbQu4_LGP64yH1zVSjxpZMeyaqCXCq4fEBgdaze36ZMqz_Xr3OMTvjVM0DZWfNOeCpngg9zBSYYnDlUXMBpkA-ve9FlFYfPdYyQ4HwfiHzrfMbOtDw6fpsH86nG9y129WuODJ1XyL1FKfW_UExZ3BUa9HDg1QEo4PUowC9347pevM6A8nRWp9OTwp_qA5MquhG2cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLPs76mSsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOTk86mSsZQDFXEcNAgdfvg1wfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE&num=1&cid=CAQS0QEABaugfU6ei3-2eKIXfJcEVg0cTzZYiNvel5hx6vVfk3GdbUrl8MVLBLIq9a_X9Ai_ek-RK2sVrM0PwFWdxKy3jKMbZfqp9IQbeXyxlnASQeZVmX1Neit0RUrT_Y97Jxk6pSXt0QfHhnq46Vt6UXXL3yUPXh50M3eEUxbSgwnYEU3prmENDyhbMOJ2C6eIJPSX2AGS0hX1V8__KmztnfCbwleNl-yIlx19DUw0TM_oEWHktuRMJNO66N6NkYJdGWmaVtfMivztwwCpoEbsXZE43xgB&sig=AOD64_1cQZiOOz4VnPFd7Atbs5mqyEmdRg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4wiTCb8Bate2F_G40PEP_vDXiQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAmAr9L-Kv4M-qAMByANIqgTbAU_QG-AOLQduR_PlkO_vhnw3VA9KrtEhxY4ROUm60d9FDxHpaTRf-henXIydEFlOtNMwXVvcnoqv-TsKipnzGFKnkPTLn5gi0uxbQu4_LGP64yH1zVSjxpZMeyaqCXCq4fEBgdaze36ZMqz_Xr3OMTvjVM0DZWfNOeCpngg9zBSYYnDlUXMBpkA-ve9FlFYfPdYyQ4HwfiHzrfMbOtDw6fpsH86nG9y129WuODJ1XyL1FKfW_UExZ3BUa9HDg1QEo4PUowC9347pevM6A8nRWp9OTwp_qA5MquhG2cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLPs76mSsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOTk86mSsZQDFXEcNAgdfvg1wfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE&num=1&cid=CAQS0QEABaugfU6ei3-2eKIXfJcEVg0cTzZYiNvel5hx6vVfk3GdbUrl8MVLBLIq9a_X9Ai_ek-RK2sVrM0PwFWdxKy3jKMbZfqp9IQbeXyxlnASQeZVmX1Neit0RUrT_Y97Jxk6pSXt0QfHhnq46Vt6UXXL3yUPXh50M3eEUxbSgwnYEU3prmENDyhbMOJ2C6eIJPSX2AGS0hX1V8__KmztnfCbwleNl-yIlx19DUw0TM_oEWHktuRMJNO66N6NkYJdGWmaVtfMivztwwCpoEbsXZE43xgB&sig=AOD64_1cQZiOOz4VnPFd7Atbs5mqyEmdRg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4wiTCb8Bate2F_G40PEP_vDXiQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAmAr9L-Kv4M-qAMByANIqgTbAU_QG-AOLQduR_PlkO_vhnw3VA9KrtEhxY4ROUm60d9FDxHpaTRf-henXIydEFlOtNMwXVvcnoqv-TsKipnzGFKnkPTLn5gi0uxbQu4_LGP64yH1zVSjxpZMeyaqCXCq4fEBgdaze36ZMqz_Xr3OMTvjVM0DZWfNOeCpngg9zBSYYnDlUXMBpkA-ve9FlFYfPdYyQ4HwfiHzrfMbOtDw6fpsH86nG9y129WuODJ1XyL1FKfW_UExZ3BUa9HDg1QEo4PUowC9347pevM6A8nRWp9OTwp_qA5MquhG2cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLPs76mSsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOTk86mSsZQDFXEcNAgdfvg1wfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE&num=1&cid=CAQS0QEABaugfU6ei3-2eKIXfJcEVg0cTzZYiNvel5hx6vVfk3GdbUrl8MVLBLIq9a_X9Ai_ek-RK2sVrM0PwFWdxKy3jKMbZfqp9IQbeXyxlnASQeZVmX1Neit0RUrT_Y97Jxk6pSXt0QfHhnq46Vt6UXXL3yUPXh50M3eEUxbSgwnYEU3prmENDyhbMOJ2C6eIJPSX2AGS0hX1V8__KmztnfCbwleNl-yIlx19DUw0TM_oEWHktuRMJNO66N6NkYJdGWmaVtfMivztwwCpoEbsXZE43xgB&sig=AOD64_1cQZiOOz4VnPFd7Atbs5mqyEmdRg&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE)[天翼云-安全隔离  
版OpenClaw  
部署服务,低至  
8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4wiTCb8Bate2F_G40PEP_vDXiQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAmAr9L-Kv4M-qAMByANIqgTbAU_QG-AOLQduR_PlkO_vhnw3VA9KrtEhxY4ROUm60d9FDxHpaTRf-henXIydEFlOtNMwXVvcnoqv-TsKipnzGFKnkPTLn5gi0uxbQu4_LGP64yH1zVSjxpZMeyaqCXCq4fEBgdaze36ZMqz_Xr3OMTvjVM0DZWfNOeCpngg9zBSYYnDlUXMBpkA-ve9FlFYfPdYyQ4HwfiHzrfMbOtDw6fpsH86nG9y129WuODJ1XyL1FKfW_UExZ3BUa9HDg1QEo4PUowC9347pevM6A8nRWp9OTwp_qA5MquhG2cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLPs76mSsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOTk86mSsZQDFXEcNAgdfvg1wfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE&num=1&cid=CAQS0QEABaugfU6ei3-2eKIXfJcEVg0cTzZYiNvel5hx6vVfk3GdbUrl8MVLBLIq9a_X9Ai_ek-RK2sVrM0PwFWdxKy3jKMbZfqp9IQbeXyxlnASQeZVmX1Neit0RUrT_Y97Jxk6pSXt0QfHhnq46Vt6UXXL3yUPXh50M3eEUxbSgwnYEU3prmENDyhbMOJ2C6eIJPSX2AGS0hX1V8__KmztnfCbwleNl-yIlx19DUw0TM_oEWHktuRMJNO66N6NkYJdGWmaVtfMivztwwCpoEbsXZE43xgB&sig=AOD64_1cQZiOOz4VnPFd7Atbs5mqyEmdRg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9_zqZKxlAMVcRw0CB1--DXBEAEYASAAEgJSjfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXCOKw3Uhx3-dsJDczWfhJwDgPB5rj_kkyyurlstHzGmBGKMqUtrD7UOux9fryryzx-Hhsa-aC15KHr9Tx0u2ZlpupujcpHni-UEmexNWi_FuTuSariVD7iWS4BYSR-ILWAEmG-BZ8Y8AAx5qqIisV_HvbjNiKmu5Zldyc3EALeZ0sMJ0SC8VjJE7gBtsmvHUje4vyIXqxDGHvPuMjEfiP53-BPvav1HKgGv3AwjxFReipX2evbqvjd8r9h5oiSepHBQ-Fk6ulvy0N_JyUEgRQDXct1adafT1heeFAexE6iIRKMx8FOFpNk5m0CGZbIVOO6xspvC-y3Cau-fMkx69M3NMS_m5zuhbTTZ_XGpVJ8ekgaYipGgfeo4bCJCfPqKFNC0tzgYW5fGMpYybWZJE_Ap6Jg0aPDts2AJf6t0sdV0F7MifdfzjFBISBIEFhZzeGFtrBPHJWdH6E7oQyoTjrZ5ibV2xTgSIDK9hrhmmeQuZKmPMMpDNSPgx2_gJ_ttiXhyN8QsCQ1YH4eZWgI_t-Nn_GCog_cBJ3d7KnuQav8rTUHTUmxz-S2PGyUFyD-85lxBijzC0nKRK8oHzSho_XWIV55F4pV9PfEdPi3Av8J6p1kHLwiCcdUpsdEpJhhUdGvipJBzdpdWKoUcstg3HGkp2laS9PqFJiuDQLuJGoW1qaDihUfU7Pq-8eNRAk92AyhAgZBdqgI0hn94xPizpVjj1sRVcwbGg4VY5ubw6sZiJ-SsJrWNBJ6wwJp4iq3tDXrOiPHVxhyz8b7tUPdOfAVxPM_PYhBBe74HFjVX6M9nz_KsoFsB8QpX5Sx8PGdzQerWOjPaGchcpeGY9VHnqKFQuxZGr4zbtErJCkonCUXJEJonVQyqT8eeYThxyBZxLXXhKPHrmodkfEpHwNr5ntSTCK3EZRhLGDjdzCriQgfeOEdtM1INPdx3pNkSCGPjT6T8U9YoCIsXjKH7jEpzJrWZXsxWVpZ3UxACL7_3k1Xr-iJj-71wBnRLwnzjFgENk-BAFL7aseU2k8tesNctpVCDuHDhwmqPRakFF-JWnkCNmIdfRXfxQ8KFlDunVa3-Nq4jXwLifubHbo04YNm-iVaqmlSF1RpCkvX86UKxIRk4u0vAdHR7DtxUHO-u_yyhz7kCUBfiWerRkdTIBQ87bpbHQTTFcW1fbM-DZfvQvCs84KBuzQ4UmJUEWUtr973KeqYq2MTMIl92Fg-lAPlqwyBkRPgO9gzLAbpl1hwWtSsG__P68LtsHdt3zyJNEkfx4W0sSbweFaPJTGon5vrFiEK7UMm3zRkQhYLuPDKOXRPvjTy9Qyv0ZfSm6zCgHgjwrrc0paW4wkfOz0KRxp2aU918xE_7IIGeLtpHr_4kn9ZwK0BoY5S1yyn6RloYoJ86brAFR_ibR3c31gCKBuIXRXcWyvDts2flSut9oG5QsBORgwbIFWRpFdD5K6_JAAAJkGEgm8WtitKD1GJu9pL_cqOWO4i8oOEom6A0RFhXFv8lOWOk-iODSjSFqwHxky38ayW6mdug1NYuC2tDhr3A3irmqd3ftHaFPa3axcKjQ1rfGWIvGkhoThuTm3rRCWdqwAZUjSyFMiAEsca7TD9umPqIUWwotCmi5tRWij21c2Mm9RHb-U9TiGc7m_-Qo7YVzJgy1QrioopMaOLhIAwGLS2Tcz4v8_NU51oqaQrsAz2b_RPhnwJM80-sIhTlc8-FYFxsP2CN0iGzcklEPVzSLmlYCUMo7NUO00fmB6jHYf1AMiDZ5QNGtGbRuaqDY-XMEGpxnfs-deloNl6Mh4FIbXcN-1pqwGIeLB6dJMwDagWYxS8QkxvWTB-FLovotG6K9g1yU1yL0zLBV6ppjr7qvkaHM0a9UpjX6S0a_ZVVPUwu8YX4tCxPWJoysBm1NxToaJ_CJqp-lCnncr_4fHZwtGuF_fbeNNloEyTpQQYJ4AwfT3ez2Aog3NMH3rpDckQGbCrOfN4uTGp5rG9HzMlCGC87kFpd1UIIz7p1b0AiyJ-Hx_VQY71KWW9ixFS2RJyDl4u9hEEPvgzLYe-KIx99mH-Ga0rIyH_GjmEItV2f1cmYYqtFxNueHAWruISirrgf3g8Q00rYWpiPxtTwKWflKb1kUY0D0xuKhV5EpZsMK8QEnMASbLh7nWwQ7HVsBzYbkqU-VFumazPALr2COAHMCm1F26dT-9GNDfK4-OsCoZVIM8xD5cpIQPX-yYKHnQta-9UN3DDdtxE3C3noKVWgq0VkUecGPJnU2W10tg05C5ZQaYASiBc-iDONVrhev_kOZ948pIlMvL_o3W0RO6Wz2YJm3ipHVUSxy2n0t_sU6uSmMwS9YDv43iEKaygNgBP1BSfGXnk280pOad7DKwIfffLkVfWbprOF6_Ub2yB66w&opi=122715837)

**ldapmodify** [ **-V** [ **V** ]] [ **-d** *debuglevel* ] [ **-n** ] [ **-v** ] [ **-a** ] [ **-c** ] [ **-f** *file* ] [ **-S** *file* ] [ **-M** [ **M** ]] [ **-x** ] [ **-D** *binddn* ] [ **-W** ] [ **-w** *passwd* ] [ **-y** *passwdfile* ] [ **-H** *ldapuri* ] [ **-h** *ldaphost* ] [ **-p** *ldapport* ] [ **-P** { **2** | **3** }] [ **-e** [ **!** ] *ext* [ **=** *extparam* ]] [ **-E** [ **!** ] *ext* [ **=** *extparam* ]] [ **-o** *opt* [= *optparam* ]] [ **-O** *security-properties* ] [ **-I** ] [ **-Q** ] [ **-N** ] [ **-U** *authcid* ] [ **-R** *realm* ] [ **-X** *authzid* ] [ **-Y** *mech* ] [ **-Z** [ **Z** ]]

**ldapadd** [ **-V** [ **V** ]] [ **-d** *debuglevel* ] [ **-n** ] [ **-v** ] [ **-c** ] [ **-f** *file* ] [ **-S** *file* ] [ **-M** [ **M** ]] [ **-x** ] [ **-D** *binddn* ] [ **-W** ] [ **-w** *passwd* ] [ **-y** *passwdfile* ] [ **-H** *ldapuri* ] [ **-h** *ldaphost* ] [ **-p** *ldapport* ] [ **-P** { **2** | **3** }] [ **-e** [ **!** ] *ext* [ **=** *extparam* ]] [ **-E** [ **!** ] *ext* [ **=** *extparam* ]] [ **-o** *opt* [= *optparam* ]] [ **-O** *security-properties* ] [ **-I** ] [ **-Q** ] [ **-N** ] [ **-U** *authcid* ] [ **-R** *realm* ] [ **-X** *authzid* ] [ **-Y** *mech* ] [ **-Z** [ **Z** ]]

## Description

**ldapmodify** is a shell-accessible interface to the **[ldap_add_ext](https://linux.die.net/man/3/ldap_add_ext)** (3), **[ldap_modify_ext](https://linux.die.net/man/3/ldap_modify_ext)** (3), **[ldap_delete_ext](https://linux.die.net/man/3/ldap_delete_ext)** (3) and **[ldap_rename](https://linux.die.net/man/3/ldap_rename)** (3). library calls. **ldapadd** is implemented as a hard link to the ldapmodify tool. When invoked as **ldapadd** the **-a** (add new entry) flag is turned on automatically.

**ldapmodify** opens a connection to an LDAP server, binds, and modifies or adds entries. The entry information is read from standard input or from *file* through the use of the **-f** option.

## Options

**-V** [ **V** ]

Print version info. If **-VV** is given, only the version information is printed.
**-d** *debuglevel*
: Set the LDAP debugging level to *debuglevel* . **ldapmodify** must be compiled with LDAP_DEBUG defined for this option to have any effect.

**-n**

Show what would be done, but don't actually modify entries. Useful for debugging in conjunction with **-v** .

**-v**

Use verbose mode, with many diagnostics written to standard output.

**-a**

Add new entries. The default for **ldapmodify** is to modify existing entries. If invoked as **ldapadd** , this flag is always set.

**-c**

Continuous operation mode. Errors are reported, but **ldapmodify** will continue with modifications. The default is to exit after reporting an error.
**-f** *file*
: Read the entry modification information from *file* instead of from standard input.

**-S** *file*
: Add or change records which where skipped due to an error are written to *file* and the error message returned by the server is added as a comment. Most useful in conjunction with **-c** .

**-M** [ **M** ]

Enable manage DSA IT control. **-MM** makes control critical.

**-x**

Use simple authentication instead of SASL.
**-D** *binddn*
: Use the Distinguished Name *binddn* to bind to the LDAP directory. For SASL binds, the server is expected to ignore this value.

**-W**

Prompt for simple authentication. This is used instead of specifying the password on the command line.
**-w** *passwd*
: Use *passwd* as the password for simple authentication.

**-y** *passwdfile*
: Use complete contents of *passwdfile* as the password for simple authentication.

**-H** *ldapuri*
: Specify **URI** (s) referring to the ldap **server** (s); only the protocol/host/port fields are allowed; a list of URI, separated by whitespace or commas is expected.

**-h** *ldaphost*
: Specify an alternate host on which the ldap server is running. Deprecated in favor of **-H** .

**-p** *ldapport*
: Specify an alternate TCP port where the ldap server is listening. Deprecated in favor of **-H** .

**-P** { **2** | **3** }
: Specify the LDAP protocol version to use.

**-e** [ **!** ] *ext* [ **=** *extparam* ]
**-E** [ **!** ] *ext* [ **=** *extparam* ]
: 
  Specify general extensions with **-e** and search extensions with **-E** . ' **!** ' indicates criticality.
  
  General extensions:
  
  ```
  [!]assert=<filter>   (an RFC 4515 Filter)
  [!]authzid=<authzid> ("dn:<dn>" or "u:<user>")
  [!]manageDSAit
  [!]noop
  ppolicy
  [!]postread[=<attrs>]        (a comma-separated attribute list)
  [!]preread[=<attrs>] (a comma-separated attribute list)
  abandon, cancel (SIGINT sends abandon/cancel; not really controls)
  ```
  
  Search extensions:
  
  ```
  [!]domainScope                               (domain scope)
  [!]mv=<filter>                               (matched values filter)
  [!]pr=<size>[/prompt|noprompt]       (paged results/prompt)
  [!]sss=[-]<attr[:OID]>[/[-]<attr[:OID]>...]  (server side sorting)
  [!]subentries[=true|false]           (subentries)
  [!]sync=ro[/<cookie>]                        (LDAP Sync refreshOnly)
          rp[/<cookie>][/<slimit>]     (LDAP Sync refreshAndPersist)
  ```

**-o** *opt* [= *optparam* ]]
: 
  Specify general options.
  
  General options:
  
  ```
  nettimeout=<timeout>  (in seconds, or "none" or "max")
  ```

**-O** *security-properties*
: Specify SASL security properties.

**-I**

Enable SASL Interactive mode. Always prompt. Default is to prompt only as needed.

**-Q**

Enable SASL Quiet mode. Never prompt.

**-N**

Do not use reverse DNS to canonicalize SASL host name.
**-U** *authcid*
: Specify the authentication ID for SASL bind. The form of the ID depends on the actual SASL mechanism used.

**-R** *realm*
: Specify the realm of authentication ID for SASL bind. The form of the realm depends on the actual SASL mechanism used.

**-X** *authzid*
: Specify the requested authorization ID for SASL bind. *authzid* must be one of the following formats: **dn:** *<distinguished name>* or **u:** *<username>*

**-Y** *mech*
: Specify the SASL mechanism to be used for authentication. If it's not specified, the program will choose the best mechanism the server knows.

**-Z** [ **Z** ]

Issue StartTLS (Transport Layer Security) extended operation. If you use **-ZZ** , the command will require the operation to be successful.

## Input Format

The contents of *file* (or standard input if no **-f** flag is given on the command line) must conform to the format defined in **[ldif](https://linux.die.net/man/5/ldif)** (5) (LDIF as defined in RFC 2849).

## Examples

Assuming that the file **/tmp/entrymods** exists and has the contents:

```
dn: cn=Modify Me,dc=example,dc=com
changetype: modify
replace: mail
mail: modme@example.com
-
add: title
title: Grand Poobah
-
add: jpegPhoto
jpegPhoto:< file:///tmp/modme.jpeg
-
delete: description
-
```

the command:

```
ldapmodify -f /tmp/entrymods
```

will replace the contents of the "Modify Me" entry's *mail* attribute with the value "modme@example.com", add a *title* of "Grand Poobah", and the contents of the file "/tmp/modme.jpeg" as a *jpegPhoto* , and completely remove the *description* attribute.

Assuming that the file **/tmp/newentry** exists and has the contents:

```
dn: cn=Barbara Jensen,dc=example,dc=com
objectClass: person
cn: Barbara Jensen
cn: Babs Jensen
sn: Jensen
title: the world's most famous mythical manager
mail: bjensen@example.com
uid: bjensen
```

the command:

```
ldapadd -f /tmp/newentry
```

will add a new entry for Babs Jensen, using the values from the file **/tmp/newentry.**

Assuming that the file **/tmp/entrymods** exists and has the contents:

```
dn: cn=Barbara Jensen,dc=example,dc=com
changetype: delete
```

the command:

```
ldapmodify -f /tmp/entrymods
```

will remove Babs Jensen's entry.

## Diagnostics

Exit status is zero if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.

## See Also

**ldapadd** (1), **[ldapdelete](https://linux.die.net/man/1/ldapdelete)** (1), **[ldapmodrdn](https://linux.die.net/man/1/ldapmodrdn)** (1), **[ldapsearch](https://linux.die.net/man/1/ldapsearch)** (1), **[ldap.conf](https://linux.die.net/man/5/ldap.conf)** (5), **[ldap](https://linux.die.net/man/3/ldap)** (3), **[ldap_add_ext](https://linux.die.net/man/3/ldap_add_ext)** (3), **[ldap_delete_ext](https://linux.die.net/man/3/ldap_delete_ext)** (3), **[ldap_modify_ext](https://linux.die.net/man/3/ldap_modify_ext)** (3), **[ldif](https://linux.die.net/man/5/ldif)** (5)

## Author

The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

## Referenced By

**[slapadd](https://linux.die.net/man/8/slapadd)** (8), **[slapcat](https://linux.die.net/man/8/slapcat)** (8), **[slapindex](https://linux.die.net/man/8/slapindex)** (8)