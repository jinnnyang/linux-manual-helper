---
title: snmpd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/snmpd_selinux"
---

# snmpd_selinux(8) - Linux man page

## Name

snmpd_selinux - Security Enhanced Linux Policy for the snmpd processes

## Description

Security-Enhanced Linux secures the snmpd processes via flexible mandatory access control.

The snmpd processes execute with the snmpd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep snmpd_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C6XqONbICatGWOLyNvMcPzOPKwAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2wFP0Jsg1WMj8X0WiIErWf9LD-i6QdGkcSgnb5SAG7pV5gGj_s7P9mptB_FckNHqrexfmjRLfMZ64GY3ivftwKfpqtHVXlOYKl55_4r21QANyL1XfbTJKBQ3ilKdE9b3FjR8JuL3Q7-WgZ4tGdO0YGcSkWO2t8IjSXN9gavO3_4QZfUGsW8k9yi8v29QJcGSvYPWb2rtJRufhzdGxeZO6205lCJcNnDOFEJgxkOUcqzf84Ko3Wsn0wMgvuudM-zdPkZRDH0-UAQ4R2cRn34Zj6RBW2naYHhgJJY3YZ3ABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliw6Jye-rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwiOi52e-rKUAxW8Bu8CHcyxErjwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE&num=1&cid=CAQS0QEABaugfSSuHGFBrwTuqS_Z7u0xFbrQhrJKS3Y674bsFLHDtUQFTbTEECAqF8NikUQvytpaLf2PA4Q2Gi91Jd21gwUzhdzp4dRkf0JP_th_G4l8epXsMVi9-ZW0V9g_W0Dv0l-qw5Nw5gxFCWOc0eyJz8nSIS8C-NZa49ddK5DvywqyDSz-LtMMjyBJUNHnpvkdfQO4csMDSAandGxTJrArGbb1OOMyKKzO5f4Zk0PLU6iV5OB95PKxu6cXil-w1BsVO8nIR5MqalcYxldelxhIehgB&sig=AOD64_09y2vAa93jmduhqAARRZIYoV_fEA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE)[9.9元囤算力，Token一站式调用](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C6XqONbICatGWOLyNvMcPzOPKwAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2wFP0Jsg1WMj8X0WiIErWf9LD-i6QdGkcSgnb5SAG7pV5gGj_s7P9mptB_FckNHqrexfmjRLfMZ64GY3ivftwKfpqtHVXlOYKl55_4r21QANyL1XfbTJKBQ3ilKdE9b3FjR8JuL3Q7-WgZ4tGdO0YGcSkWO2t8IjSXN9gavO3_4QZfUGsW8k9yi8v29QJcGSvYPWb2rtJRufhzdGxeZO6205lCJcNnDOFEJgxkOUcqzf84Ko3Wsn0wMgvuudM-zdPkZRDH0-UAQ4R2cRn34Zj6RBW2naYHhgJJY3YZ3ABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliw6Jye-rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwiOi52e-rKUAxW8Bu8CHcyxErjwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE&num=1&cid=CAQS0QEABaugfSSuHGFBrwTuqS_Z7u0xFbrQhrJKS3Y674bsFLHDtUQFTbTEECAqF8NikUQvytpaLf2PA4Q2Gi91Jd21gwUzhdzp4dRkf0JP_th_G4l8epXsMVi9-ZW0V9g_W0Dv0l-qw5Nw5gxFCWOc0eyJz8nSIS8C-NZa49ddK5DvywqyDSz-LtMMjyBJUNHnpvkdfQO4csMDSAandGxTJrArGbb1OOMyKKzO5f4Zk0PLU6iV5OB95PKxu6cXil-w1BsVO8nIR5MqalcYxldelxhIehgB&sig=AOD64_09y2vAa93jmduhqAARRZIYoV_fEA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE)[天翼云](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C6XqONbICatGWOLyNvMcPzOPKwAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2wFP0Jsg1WMj8X0WiIErWf9LD-i6QdGkcSgnb5SAG7pV5gGj_s7P9mptB_FckNHqrexfmjRLfMZ64GY3ivftwKfpqtHVXlOYKl55_4r21QANyL1XfbTJKBQ3ilKdE9b3FjR8JuL3Q7-WgZ4tGdO0YGcSkWO2t8IjSXN9gavO3_4QZfUGsW8k9yi8v29QJcGSvYPWb2rtJRufhzdGxeZO6205lCJcNnDOFEJgxkOUcqzf84Ko3Wsn0wMgvuudM-zdPkZRDH0-UAQ4R2cRn34Zj6RBW2naYHhgJJY3YZ3ABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliw6Jye-rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwiOi52e-rKUAxW8Bu8CHcyxErjwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE&num=1&cid=CAQS0QEABaugfSSuHGFBrwTuqS_Z7u0xFbrQhrJKS3Y674bsFLHDtUQFTbTEECAqF8NikUQvytpaLf2PA4Q2Gi91Jd21gwUzhdzp4dRkf0JP_th_G4l8epXsMVi9-ZW0V9g_W0Dv0l-qw5Nw5gxFCWOc0eyJz8nSIS8C-NZa49ddK5DvywqyDSz-LtMMjyBJUNHnpvkdfQO4csMDSAandGxTJrArGbb1OOMyKKzO5f4Zk0PLU6iV5OB95PKxu6cXil-w1BsVO8nIR5MqalcYxldelxhIehgB&sig=AOD64_09y2vAa93jmduhqAARRZIYoV_fEA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE)[打开](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C6XqONbICatGWOLyNvMcPzOPKwAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2wFP0Jsg1WMj8X0WiIErWf9LD-i6QdGkcSgnb5SAG7pV5gGj_s7P9mptB_FckNHqrexfmjRLfMZ64GY3ivftwKfpqtHVXlOYKl55_4r21QANyL1XfbTJKBQ3ilKdE9b3FjR8JuL3Q7-WgZ4tGdO0YGcSkWO2t8IjSXN9gavO3_4QZfUGsW8k9yi8v29QJcGSvYPWb2rtJRufhzdGxeZO6205lCJcNnDOFEJgxkOUcqzf84Ko3Wsn0wMgvuudM-zdPkZRDH0-UAQ4R2cRn34Zj6RBW2naYHhgJJY3YZ3ABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliw6Jye-rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwiOi52e-rKUAxW8Bu8CHcyxErjwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE&num=1&cid=CAQS0QEABaugfSSuHGFBrwTuqS_Z7u0xFbrQhrJKS3Y674bsFLHDtUQFTbTEECAqF8NikUQvytpaLf2PA4Q2Gi91Jd21gwUzhdzp4dRkf0JP_th_G4l8epXsMVi9-ZW0V9g_W0Dv0l-qw5Nw5gxFCWOc0eyJz8nSIS8C-NZa49ddK5DvywqyDSz-LtMMjyBJUNHnpvkdfQO4csMDSAandGxTJrArGbb1OOMyKKzO5f4Zk0PLU6iV5OB95PKxu6cXil-w1BsVO8nIR5MqalcYxldelxhIehgB&sig=AOD64_09y2vAa93jmduhqAARRZIYoV_fEA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=C6XqONbICatGWOLyNvMcPzOPKwAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2wFP0Jsg1WMj8X0WiIErWf9LD-i6QdGkcSgnb5SAG7pV5gGj_s7P9mptB_FckNHqrexfmjRLfMZ64GY3ivftwKfpqtHVXlOYKl55_4r21QANyL1XfbTJKBQ3ilKdE9b3FjR8JuL3Q7-WgZ4tGdO0YGcSkWO2t8IjSXN9gavO3_4QZfUGsW8k9yi8v29QJcGSvYPWb2rtJRufhzdGxeZO6205lCJcNnDOFEJgxkOUcqzf84Ko3Wsn0wMgvuudM-zdPkZRDH0-UAQ4R2cRn34Zj6RBW2naYHhgJJY3YZ3ABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliw6Jye-rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwiOi52e-rKUAxW8Bu8CHcyxErjwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE&num=1&cid=CAQS0QEABaugfSSuHGFBrwTuqS_Z7u0xFbrQhrJKS3Y674bsFLHDtUQFTbTEECAqF8NikUQvytpaLf2PA4Q2Gi91Jd21gwUzhdzp4dRkf0JP_th_G4l8epXsMVi9-ZW0V9g_W0Dv0l-qw5Nw5gxFCWOc0eyJz8nSIS8C-NZa49ddK5DvywqyDSz-LtMMjyBJUNHnpvkdfQO4csMDSAandGxTJrArGbb1OOMyKKzO5f4Zk0PLU6iV5OB95PKxu6cXil-w1BsVO8nIR5MqalcYxldelxhIehgB&sig=AOD64_09y2vAa93jmduhqAARRZIYoV_fEA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIkYWdnvqylAMVvAbvAh3MsRK4EAEYASAAEgJTgfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUfTzbdUKj0CahvZ6Ura3fGB_x72Q-vkytXG4mshOprIiTmkl3JNVZ43UPFtAMst7nEAvr_T2QiRqpZzU8rJ1UHy3Num5NUlAE1j33Q_ORgHvH4ImdRrl8MfTd8DIwGkeraEBtLV2FMju8ES26Xenyr5rgOlB4YvwGbl3OiTmiQujveMXu7n22eienixVNlxfTdBr9c9O0ygQozgsMUp37T4hRxVNZoDLG3H19Sw5ueYMvxarv81CWr7l4iOraGxNChaAbyRdihSbV6TvnAGcqtNnax8fH9J2LpxD8s2jCNrcFup_JRd5l7l42SvgDdtd-eK9GC4Sx6xAM9pRcT5i6sKdpu2lNoTAn2kf2AhZ8cszKc8aCPCEgkjCY2taXrVydm_38hQu3PBQ3om8ZJrXQhrYMsBPW5WbO-Gg34jxtwridZ1MiGzvPyzk9ydC56GCpdV3eqRyMnGc_HItUz6JngpBsSqvcwHIjLey4mPJVWZjA3OCQEy6VaM-EhVoR2F3lS988mnVYSOMwRQ453LrVBdCccEX82_j7DXD73X8jFHrHWD4eu6_BkoH_turFtM2mMr-iFxYkiwZZkTbbpN8zp1sn0YT0X31U1KL84-Ah9u69A3wydhDlUK2zGXWEDEUruPTvbFWO2ys-Poa1CcVbju0vItVfGkdT88Ou-RbfLoHIEp41prQ6Njgyfu9s5C1aolpjTw4otvjV5I7xQYPeGYNfM8nCxcq7TLfjsTq66gG4R9o7ZTHNfrrsXwSo0u3KNbWVCUpSmpbk38IOSxePFkmnPhw8wgdUfER5O5jXgSQHBYAdlC1Y_dqm8Frasd0oHwGl3PgvcvD6WE_ABekweK-nJKUhWL6I68jAXT63kvl1lgfP09ncn1oGAir9mNmQ6okb13O95lncXhiIuccObRrd-CgiSfytlKmC-31rg4RY9to5tmDMd_Qx6AHyC4jxn5hQbbdqJ3VXm32k1RAGxSxtpqZpDYqxz2maMZ5Eq9TZxZeD_YpVFIDyZNDM6Iz4CcU_CIObIeh5wIYcU1kWx8XBSSonunGheTFfBXyq49sWY37Q3WNoLuOhRA2JL7sqKCNa1qRz4UpPPuvbzzSuaaI3OqaSHI__ZWBzt3pxcYNXsTO-QJnb_EwttSb-67jzI7oY8FGqkYAh2hzx853KYZtHXwCx_G4sIaMqIHUTb97v2umm_Zm7GNt3mOOHzbcYYQaLnDBvuwd1pR-9L6lRxFgM68voaUL8QLFbW52LGau02T5jXrqzK7rSWUkXEgK8k1lT12gTnv_zBcbUm7Oi6V2Z-RmGh05pgLr7K0MHR3R5gqjdz-WfXWwAY_sPzgUiKW3QwSsB-JE3tPkCWjbc7s6IF-oHc-IDhrfNHy5MQ0qkYxDVdKbtSqNsS0xTSB8qgo627NCuTjZqX7v6zRWyo_yJxuZdEOZXB4C8ALIv8DYmoonbCqKRXFLAI2DY1sCbM7-PioK-j9ZxHWV9GnuqPyPNSu3l7uAeP7q2cM1-wrSBz3TqHSP3W7avkPZKLclN3_RcSZVweH-9ftNKfs3OyRhB1yWD18QvXukwpZ4LgRjVhYtqz1Hik8NiHS0u-GUXujhDeIZq_7rUYlKEfk4iYo7axLXdZFPhpNnd-gyt13juKMv8Mf_E-fcf8vj09HFRwY-av5x4Vy9-KD5uPAIKTFdW_bIUUvPxhqc9Fjl9FDNAxCQAzkJKlJufHHxXwaRgLiLqS_XmYSCWJLFqqHGQn_DMCzqd3ffvzdkVltsB3D9sHneO2vCXMgtomBLg-74FxHT6-07MEdqRK5qZCcajudLHT5XYr572ALf4FrUknlCDLls6RGIj_xl3tHTVUQn15eaqNOE26_tE1oKXVv-yXtbJFvK2_TQQrkY-t5_GSTX2m96OaIASBnUGVBiO4H2NzCUTjlmvVL7M1rZKJX3bCm16M8veGuUyye925pmpFsbaIuCEd4AAjmiogC7sBw0E3MDlSXhiHj2P6sjTxjtZklcscc5xk1gmy0gzUO2HrhMa2PXlvmEemH1PARJaALCjrhBmJZqVT8Wa68-jHqLoxJYQBVB0rs4cOV1wkxTXI1mWnWvwvOFMVmYe-ah0GYDMOuaJxZP_HmIC6A70xgBIXvLR6D_RnHvpZ4ubxtiGWnReUV_Jyujwtq7zQ5cQWyO46CAfmvpkNt_4WjC096IbnFx9b8ocQaa3iqhf6IJx-31EIp2yDlmW784A44FY729GBSdTJmyHQ3-H3EgXfHLcMuv-CLK2QuSvGGuQAoUh3U5lOxEGZ7Sz4byesqFWHlMd0f4_AWrdOpl1FJEgNdcke0qTM6UKd9HKvVnBiPEJCyexgza0ISw9m3_TZeD3k_-UiOFcmOToEa9qLSvGLXCb4y1i6-menWZIgevrT_3GHd9bWwM3T7GCS9KlNjn89pm4DwkE&opi=122715837)

The snmpd_t SELinux type can be entered via the "snmpd_exec_t" file type. The default entrypoint paths for the snmpd_t domain are the following:"

/usr/sbin/snmp(trap)?d

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux snmpd policy is very flexible allowing users to setup their snmpd processes in as secure a method as possible.

The following process types are defined for snmpd:

**snmpd_t**

Note: **semanage permissive -a snmpd_t**

can be used to make the process type snmpd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux snmpd policy is very flexible allowing users to setup their snmpd processes in as secure a method as possible.

The following file types are defined for snmpd:

**snmpd_exec_t**

- Set files with the snmpd_exec_t type, if you want to transition an executable to the snmpd_t domain.

**snmpd_initrc_exec_t**

- Set files with the snmpd_initrc_exec_t type, if you want to transition an executable to the snmpd_initrc_t domain.

**snmpd_log_t**

- Set files with the snmpd_log_t type, if you want to treat the data as snmpd log data, usually stored under the /var/log directory.

**snmpd_var_lib_t**

- Set files with the snmpd_var_lib_t type, if you want to store the snmpd files under the /var/lib directory.

**snmpd_var_run_t**

- Set files with the snmpd_var_run_t type, if you want to store the snmpd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux snmpd policy is very flexible allowing users to setup their snmpd processes in as secure a method as possible.

The following port types are defined for snmpd:

**snmp_port_t**
Default Defined Ports:
: tcp 161-162,199,1161 udp 161-162

## Managed Files

The SELinux process type snmpd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**mnt_t**

/mnt(/[^/]*)

/mnt(/[^/]*)?

/rhev(/[^/]*)?

/media(/[^/]*)

/media(/[^/]*)?

/etc/rhgb(/.*)?

/media/.hal-.*

/net

/afs

/misc

/rhev

**root_t**

/

/initrd

**snmpd_log_t**

/var/log/snmpd.log.*

**snmpd_var_lib_t**

/var/agentx(/.*)?

/var/net-snmp(/.*)

/var/lib/snmp(/.*)?

/var/lib/net-snmp(/.*)?

/usr/share/snmp/mibs/.index

**snmpd_var_run_t**

/var/run/snmpd(/.*)?

/var/run/snmpd.pid

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[snmpd](https://linux.die.net/man/8/snmpd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)