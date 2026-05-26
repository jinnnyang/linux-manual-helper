---
title: csync2(1) - Linux man page
source: "https://linux.die.net/man/1/csync2"
---

# csync2(1) - Linux man page

## Name

csync2 - cluster synchronization tool, 2nd generation

## Synopsis

**csync2** [ *-v..* ] *[-C config-name]* [-D database-dir] *[-N hostname]* [-p port] *...*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cucd6Ho4BavuKB7Cf_tMP3c3RqAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTiAU_QT6qHUjsKOfMv6Idne6TyhZ4XfWlzK7NZhCumx_ugWSJynTTOLEXwPBKx5TYMJOH5PdiCiJAum75vH0QfXDTuZZaxOSfX_P4XlOaNp4hoWrD-yLvs8OES71EdH1AkUTuzt7NBG4lCdQeuw6KajAMyUBPqnayTM4t8wHT-l2gYjej3aka6iBU7tg3qluiLdGF-crmAqIPyPbSZdpc2yVHodEJKW419hXzX7ckhyy4fG9n4r9WyE49yLFIWCcIo4ZER_eCNFv2GyCIwP-H2AdNZ3ATbXbAkyNszMBObNE5qy1zABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljGm6jW47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjZmKzW47CUAxWwj38EHd1mFBXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE&num=1&cid=CAQS9QEABaugfdWNFD7nZs26xcaTDULiXq96iiQ-eg7LekjTLFyJAc_YtZ6rVdWdMHau4oQ8Ih1dP-Rc4p8K5lbs_pdmmP1NrU4UHwU4RLhOPcQgPYFisg4c56GUKel2-1I-NkxwRPX5g99sdmtlUw52pemiF-W2oEXlyrFV97rtDEVF4ZJaBgDt_b9rn1uHa3cnBMDE1izXzrXyNu8vyzKHFfXehZ48V6PE9auuwoKcPb4Jh27Xzf1ndTdfXQOUgbMQg2CtNaai-Pk4BSgvKEe6TaAg4GUPBNgEnf2Ukysj0w3VOOu9Tt09FcV-obIEGsEBWuVQc3DEFRgB&sig=AOD64_29AZAFluK_Ak7jriVLmGawX471yA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cucd6Ho4BavuKB7Cf_tMP3c3RqAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTiAU_QT6qHUjsKOfMv6Idne6TyhZ4XfWlzK7NZhCumx_ugWSJynTTOLEXwPBKx5TYMJOH5PdiCiJAum75vH0QfXDTuZZaxOSfX_P4XlOaNp4hoWrD-yLvs8OES71EdH1AkUTuzt7NBG4lCdQeuw6KajAMyUBPqnayTM4t8wHT-l2gYjej3aka6iBU7tg3qluiLdGF-crmAqIPyPbSZdpc2yVHodEJKW419hXzX7ckhyy4fG9n4r9WyE49yLFIWCcIo4ZER_eCNFv2GyCIwP-H2AdNZ3ATbXbAkyNszMBObNE5qy1zABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljGm6jW47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjZmKzW47CUAxWwj38EHd1mFBXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE&num=1&cid=CAQS9QEABaugfdWNFD7nZs26xcaTDULiXq96iiQ-eg7LekjTLFyJAc_YtZ6rVdWdMHau4oQ8Ih1dP-Rc4p8K5lbs_pdmmP1NrU4UHwU4RLhOPcQgPYFisg4c56GUKel2-1I-NkxwRPX5g99sdmtlUw52pemiF-W2oEXlyrFV97rtDEVF4ZJaBgDt_b9rn1uHa3cnBMDE1izXzrXyNu8vyzKHFfXehZ48V6PE9auuwoKcPb4Jh27Xzf1ndTdfXQOUgbMQg2CtNaai-Pk4BSgvKEe6TaAg4GUPBNgEnf2Ukysj0w3VOOu9Tt09FcV-obIEGsEBWuVQc3DEFRgB&sig=AOD64_29AZAFluK_Ak7jriVLmGawX471yA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cucd6Ho4BavuKB7Cf_tMP3c3RqAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTiAU_QT6qHUjsKOfMv6Idne6TyhZ4XfWlzK7NZhCumx_ugWSJynTTOLEXwPBKx5TYMJOH5PdiCiJAum75vH0QfXDTuZZaxOSfX_P4XlOaNp4hoWrD-yLvs8OES71EdH1AkUTuzt7NBG4lCdQeuw6KajAMyUBPqnayTM4t8wHT-l2gYjej3aka6iBU7tg3qluiLdGF-crmAqIPyPbSZdpc2yVHodEJKW419hXzX7ckhyy4fG9n4r9WyE49yLFIWCcIo4ZER_eCNFv2GyCIwP-H2AdNZ3ATbXbAkyNszMBObNE5qy1zABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljGm6jW47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjZmKzW47CUAxWwj38EHd1mFBXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE&num=1&cid=CAQS9QEABaugfdWNFD7nZs26xcaTDULiXq96iiQ-eg7LekjTLFyJAc_YtZ6rVdWdMHau4oQ8Ih1dP-Rc4p8K5lbs_pdmmP1NrU4UHwU4RLhOPcQgPYFisg4c56GUKel2-1I-NkxwRPX5g99sdmtlUw52pemiF-W2oEXlyrFV97rtDEVF4ZJaBgDt_b9rn1uHa3cnBMDE1izXzrXyNu8vyzKHFfXehZ48V6PE9auuwoKcPb4Jh27Xzf1ndTdfXQOUgbMQg2CtNaai-Pk4BSgvKEe6TaAg4GUPBNgEnf2Ukysj0w3VOOu9Tt09FcV-obIEGsEBWuVQc3DEFRgB&sig=AOD64_29AZAFluK_Ak7jriVLmGawX471yA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cucd6Ho4BavuKB7Cf_tMP3c3RqAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTiAU_QT6qHUjsKOfMv6Idne6TyhZ4XfWlzK7NZhCumx_ugWSJynTTOLEXwPBKx5TYMJOH5PdiCiJAum75vH0QfXDTuZZaxOSfX_P4XlOaNp4hoWrD-yLvs8OES71EdH1AkUTuzt7NBG4lCdQeuw6KajAMyUBPqnayTM4t8wHT-l2gYjej3aka6iBU7tg3qluiLdGF-crmAqIPyPbSZdpc2yVHodEJKW419hXzX7ckhyy4fG9n4r9WyE49yLFIWCcIo4ZER_eCNFv2GyCIwP-H2AdNZ3ATbXbAkyNszMBObNE5qy1zABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljGm6jW47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjZmKzW47CUAxWwj38EHd1mFBXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE&num=1&cid=CAQS9QEABaugfdWNFD7nZs26xcaTDULiXq96iiQ-eg7LekjTLFyJAc_YtZ6rVdWdMHau4oQ8Ih1dP-Rc4p8K5lbs_pdmmP1NrU4UHwU4RLhOPcQgPYFisg4c56GUKel2-1I-NkxwRPX5g99sdmtlUw52pemiF-W2oEXlyrFV97rtDEVF4ZJaBgDt_b9rn1uHa3cnBMDE1izXzrXyNu8vyzKHFfXehZ48V6PE9auuwoKcPb4Jh27Xzf1ndTdfXQOUgbMQg2CtNaai-Pk4BSgvKEe6TaAg4GUPBNgEnf2Ukysj0w3VOOu9Tt09FcV-obIEGsEBWuVQc3DEFRgB&sig=AOD64_29AZAFluK_Ak7jriVLmGawX471yA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cucd6Ho4BavuKB7Cf_tMP3c3RqAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTiAU_QT6qHUjsKOfMv6Idne6TyhZ4XfWlzK7NZhCumx_ugWSJynTTOLEXwPBKx5TYMJOH5PdiCiJAum75vH0QfXDTuZZaxOSfX_P4XlOaNp4hoWrD-yLvs8OES71EdH1AkUTuzt7NBG4lCdQeuw6KajAMyUBPqnayTM4t8wHT-l2gYjej3aka6iBU7tg3qluiLdGF-crmAqIPyPbSZdpc2yVHodEJKW419hXzX7ckhyy4fG9n4r9WyE49yLFIWCcIo4ZER_eCNFv2GyCIwP-H2AdNZ3ATbXbAkyNszMBObNE5qy1zABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljGm6jW47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjZmKzW47CUAxWwj38EHd1mFBXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE&num=1&cid=CAQS9QEABaugfdWNFD7nZs26xcaTDULiXq96iiQ-eg7LekjTLFyJAc_YtZ6rVdWdMHau4oQ8Ih1dP-Rc4p8K5lbs_pdmmP1NrU4UHwU4RLhOPcQgPYFisg4c56GUKel2-1I-NkxwRPX5g99sdmtlUw52pemiF-W2oEXlyrFV97rtDEVF4ZJaBgDt_b9rn1uHa3cnBMDE1izXzrXyNu8vyzKHFfXehZ48V6PE9auuwoKcPb4Jh27Xzf1ndTdfXQOUgbMQg2CtNaai-Pk4BSgvKEe6TaAg4GUPBNgEnf2Ukysj0w3VOOu9Tt09FcV-obIEGsEBWuVQc3DEFRgB&sig=AOD64_29AZAFluK_Ak7jriVLmGawX471yA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cucd6Ho4BavuKB7Cf_tMP3c3RqAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTiAU_QT6qHUjsKOfMv6Idne6TyhZ4XfWlzK7NZhCumx_ugWSJynTTOLEXwPBKx5TYMJOH5PdiCiJAum75vH0QfXDTuZZaxOSfX_P4XlOaNp4hoWrD-yLvs8OES71EdH1AkUTuzt7NBG4lCdQeuw6KajAMyUBPqnayTM4t8wHT-l2gYjej3aka6iBU7tg3qluiLdGF-crmAqIPyPbSZdpc2yVHodEJKW419hXzX7ckhyy4fG9n4r9WyE49yLFIWCcIo4ZER_eCNFv2GyCIwP-H2AdNZ3ATbXbAkyNszMBObNE5qy1zABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljGm6jW47CUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjZmKzW47CUAxWwj38EHd1mFBXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOf4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE&num=1&cid=CAQS9QEABaugfdWNFD7nZs26xcaTDULiXq96iiQ-eg7LekjTLFyJAc_YtZ6rVdWdMHau4oQ8Ih1dP-Rc4p8K5lbs_pdmmP1NrU4UHwU4RLhOPcQgPYFisg4c56GUKel2-1I-NkxwRPX5g99sdmtlUw52pemiF-W2oEXlyrFV97rtDEVF4ZJaBgDt_b9rn1uHa3cnBMDE1izXzrXyNu8vyzKHFfXehZ48V6PE9auuwoKcPb4Jh27Xzf1ndTdfXQOUgbMQg2CtNaai-Pk4BSgvKEe6TaAg4GUPBNgEnf2Ukysj0w3VOOu9Tt09FcV-obIEGsEBWuVQc3DEFRgB&sig=AOD64_29AZAFluK_Ak7jriVLmGawX471yA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-5Gs1uOwlAMVsI9_BB3dZhQVEAEYASAAEgKO8_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXVPjpt5E0UEHXkz0-YuusdrIBMN7TscCphW3SYXmAwT5fHgwp00-jm2J4oFRSH62hwGkgaMRDeo1kXJnbz04snFPxZ-mWfMUB4mZFIZxEM4icu0QQm2SXvrr9oOpAYNKQyUm52O5AvCdrWDEiSFa8dl6cLxJNlCO467QUpkQAkdqU86LseodVWi7Z-GQwIbNzDVQkrI-Odq2D8o5ZkqNMd_SJ-oQ7FoPMygd0y1n69panPPaWg2mIFLEnaOfdHFxFMvNbCDk0vrA7C0yhq-iWMWAcv8lI7-XQYlcgVm6IIzlXONGEyIxOI_iqVbyXD4J8YqjTzn29zQBmPI98ZDNIDQC95K7yZRR8ephzgArpyHKKP-XeEKAKwPS2I24kTM_x0G59jx80pYfXRek9CLe3x3Kan461dMTsyjxWGkV4nxyaF23Tw23sy7qSXIMkwCzOiSOmHZdJiiMkUpeykF-TBipuNmrq7KPmva4n7_jnJ-dsJlIBbfN_mIMiJwvwqbIpD9BLIWlpNJBqU5v3MKMvymFJ9WbgXwwVaCga_Sj94VBVtteNQyuKlIJOuc2PzKcxxVTYyqrtBDYh4IMtjgEb0cAuOZsH-e0Zg_G5206OhSrTDGX4S0eSbcSj96EEWleQygBY4SeU5JdavY9mnqkkQxcDQKkDqdzhKhOwod283njAbk-san_3y1fgBeOZTAMGlGWhaVshOQ0ibMGDKoPRnOKb5mzLKUr26GeAH6Tjs_yibvgelDS5W8m7dth_qG4vyl6-X3wTu7hdktHIMohvESftfddsW42S_Tm7mH6u0jvQLY_LWjoM3omFNAKAFcS9cQTK58-0QUZcfwPxmlvsgehNFwsVHwIkHIdAHf3881ugk61hB_oHsXJhz0IJfGJX1Inur6--IjUMwkrQ5v1Tn_TbIfNXw7P50DzlhkIjlcOY4mQSHVUMQZ-r6ruO5aH398JY1ui5Ly5OQFe1bV465fP_7B7igvekbZx0LX4zYoqjhGT8uR7PH9r6fxYa4P7SCAnm6xYKl32bHcEYROnvM4uYhoKCWeh2SSOdMaF65Kw1M48yxPb1EMRslxCShrQxOdUPmRYayEk7LdbGb6OcNUtPP7Znd3x4yLSyY05M20Ds712RZtERS2jgoRMp8vlzKvadZEQA6IAWjehRHuRLLHw5Phsm-Mf3ZKsbGiXzncdKorXr2p9w-5-d_wsvHYZDbDbBCaW9D_l9pS0WV3gAtOBkLsrQs3F-aHdD66cG7eFT602TpdU7XwIOwGvhsNTWjEtqJdeLce3YBK1xc2PuH8sMmoTkR4ZifCUOZCO1VJkoFC5Uf-FVTwSnhe-wtHMhwgPufCn9lHNSTLxpPYXkCvUL-C5COZKlMp6a-p__1WB9cj6NMu2wNc-dCjqynjBAcP29fluhpkQiEtUqZTh3APzLZwUXKlK6SLgbIbgHlboJB4rR3LWNV_iblRTQFTJmOifDheih5uoO5fcIwAIVtgGiiRKWPfIax34XGhFfHiDJAq36-GQTYxwS7dCLkCoJZY6IKxBhinbdufsZwP6CTHfyfcsVOK6Ng9ylm7uQVmweiTcrfLWo8pmBu64Sn6svtcM9vUaNwnhA3AOLr1Th-Q2ez-_hI3fuJhc1gN02QjwceWI01Ny-R3TTd609dtmgwuOKHmKwyYpoo_0B-44EQoMCbn5QzvZNTMH0f50azWqvnC8g2ZOz3rwTChh21H7qkVUUYYQpu64aap1y5jsQySxRdqQZNUfzOAgXBFJ4hMAcF1TicHvGELJFE12kD0l-5Gk4_YnosX_k-UslIHoduzWrrhFs8U2g6gJQd2WxEBEdDTj1a-kCs3VZFc7RCPZcxvT7paP9IPoqFp-Vhpp_8tmanj5duf1R0Vc9qRNUXZpAU22EuXMfcQwY_R4zrujgLa4abAJSCoWGuDmLxfL09bspogJ7q0vok2HHtnqaWT7vBJ-7f5U6x7ySZkgFldTf-WGKhcce08xhA8FQctBoxyom21jbTn-q2plBYR2qn26p47dpKFo97YCFzqzT9sQVk7RBedbnkIz1Zw3gdZO6bDpjYPIblEzC5OUWiwaRa51eEX6kQknJgXarTxeK6JC0qbvOEIrycQC5v8robmgGUCmeq3sOl8pntI2jkAI1pZjjyaXhSoviGHH9oBPQkmgM4VM8D0wq3PJieoEyebAB18FeSCOj-sQd0hu5EJFF3EXRWR3A0TY0fUaqyvu9vGUzp7KDbuPIudbk5zoEnJorRARkfS18c7OWiLaAkkZPLjlGaiS3uwR36cyZ7gcYhg7c-b9p1Mpa-po0QrQDYPU6J-iWH5IJ6f3vR6cFp0HQl7wsMC7y4Be5Ol9OUyKiaqeq4utkkJYDS3EWUoAklVuZQuGMXPguPf6hehZolg2_ygVL2Fmb2CZoNdgmSjdTxGgMlxcngbBLPP23dabNH5nrx7VrFFSgXzhvvNnJKveqFAe261nmImHo&opi=122715837) This manual page documents briefly the **csync2** command.

> A verbose manual can be found on the **csync2** homepage:
> 
> ***[http://oss.linbit.com/csync2/paper.pdf](http://oss.linbit.com/csync2/paper.pdf)***
> 
> **csync2** is a program for cluster synchronization.

## Options

With file parameters:
**-h [-r] file..**
: Add (recursive) hints for check to db

**-c [-r] file..**
: Check files and maybe add to dirty db

**-u [-d] [-r] file..**
: Updates files if listed in dirty db

**-f file..**
: Force this file in sync (resolve conflict)

**-m file..**
: Mark files in database as dirty

Simple mode:
**-x [-d] [[-r] file..]**
: Run checks for all given files and update remote hosts.

Without file parameters:
**-c**
: Check all hints in db and eventually mark files as dirty

**-u [-d]**
: Update (transfer dirty files to peers and mark as clear)

**-H**
: List all pending hints from status db

**-L**
: List all file-entries from status db

**-M**
: List all dirty files from status db

**-S myname peername**
: List file-entries from status db for this synchronization pair.

**-T**
: Test if everything is in sync with all peers.

**-T filename**
: Test if this file is in sync with all peers.

**-T myname peername**
: Test if this synchronization pair is in sync.

**-T myname peer file**
: Test only this file in this sync pair.

**-TT**
: As -T, but print the unified diffs.

Notice: The modes -H, -L, -M and -S return 2 if the requested db is empty. The mode -T returns 2 if both hosts are in sync.
**-i**
: Run in inetd server mode.

**-ii**
: Run in stand-alone server mode.

**-iii**
: Run in stand-alone server mode (one connect only).

**-R**
: Remove files from database which do not match config entries.

Modifiers:
**-r**
: Recursive operation over subdirectories

**-d**
: Dry-run on all remote update operations

**-B**
: Do not block everything into big SQL transactions. This slows down csync2 but allows multiple csync2 processes to access the database at the same time. Use e.g. when slow lines are used or huge files are transferred.

**-A**
: Open database in asynchronous mode. This will cause data corruption if the operating system crashes or the computer loses power.

**-I**
: Init-run. Use with care and read the documentation first! You usually do not need this option unless you are initializing groups with really large file lists.

**-X**
: Also add removals to dirty db when doing a -TI run.

**-U**
: Don't mark all other peers as dirty when doing a -TI run.

**-G Group1,Group2,Group3,...**
: Only use this groups from config-file.

**-P peer1,peer1,...**
: Only update this peers (still mark all as dirty).

**-F**
: Add new entries to dirty database with force flag set.

**-t**
: Print timestamps to debug output (e.g. for profiling).

**-s filename**
: Print timestamps also to this file.

**-W fd**
: Write a list of directories in which relevant file can be found to the specified file descriptor (when doing a -c run). The directory names in this output are zero-terminated.

Creating key file:
: **csync2 -k filename**

Warning: Csync2 will refuse to do anything when a /etc/csync2.lock file is found.

## See Also

***[sqlite](https://linux.die.net/man/1/sqlite)** (1)* .

## Author

csync2 was written by Clifford Wolf <[clifford@clifford.at](mailto:clifford@clifford.at)>.

This manual page was written by Michael Prokop <[mika@grml.org](mailto:mika@grml.org)>, for the Debian project (but may be used by others). It is now further maintained by Clifford Wolf.