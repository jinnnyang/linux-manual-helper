---
title: "fork(2): create child process - Linux man page"
source: "https://linux.die.net/man/2/fork"
---

# fork(2) - Linux man page

## Name

fork - create a child process

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**pid_t fork(void);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVOiX_8EBatHtD7-hjeYPzYq86Q-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCT1nsA_2_gz6oAwHIA8sEqgTWAU_QMAfh5ZZ7qHlxOnEPlH3mMaGJcjCvEG5VNT4ZbTo-crbZ5i7sBkrRTvEImZ2ig7Yv5Ls7dp4J1Npi78LYW5X2oGRR_iRdRPssQPN-ULfKxxgtaInQRp0nGBwoACm6gdbfgtUK1VbFAwZ2Kv7QKKJNcCHfCR_btvQ0QIH7NqejaZLD2iqM2CyG0o1eAOhmPI9pGawwViWIwpBUv5bbMf8eDiQSiE-Mg2Mpz0yN-958g2Bxn0uUFM4uEDBU2_iakZUrQl9hPreTfcrn12USZ1jrvYMI-KbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli306OTlbGUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiz7aSTlbGUAxW_UMMGHU0FL_3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE&num=1&cid=CAQS0gEABaugfU52Vzwo9piikEXY8RTh6LFTMWGV9boptJJT7q4YuZTjvuzhY3f_QvVyZzd4tuCK1QnQY0GUPj_6D5ZfMiN1VST_PfN_9MYIL83TvFVZ2H_YPXwZjRjDsBGluKnSkJQJLJD-Zqt5ZlD7S8kyeDGmKCug-cypUsovrdlSJyor-UA0yNsWWBVa-f3atSq3g420lo90H23X4VdReewG4Kd2x9rC3iUWHAd_eLjI6DB87kC93qxduQlxvQ6E7MTlMSrEAjq7LIKVh50nd41zDfYYAQ&sig=AOD64_0GGQFD4cJqZrIC7OuF4CJ6tYprGA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVOiX_8EBatHtD7-hjeYPzYq86Q-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCT1nsA_2_gz6oAwHIA8sEqgTWAU_QMAfh5ZZ7qHlxOnEPlH3mMaGJcjCvEG5VNT4ZbTo-crbZ5i7sBkrRTvEImZ2ig7Yv5Ls7dp4J1Npi78LYW5X2oGRR_iRdRPssQPN-ULfKxxgtaInQRp0nGBwoACm6gdbfgtUK1VbFAwZ2Kv7QKKJNcCHfCR_btvQ0QIH7NqejaZLD2iqM2CyG0o1eAOhmPI9pGawwViWIwpBUv5bbMf8eDiQSiE-Mg2Mpz0yN-958g2Bxn0uUFM4uEDBU2_iakZUrQl9hPreTfcrn12USZ1jrvYMI-KbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli306OTlbGUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiz7aSTlbGUAxW_UMMGHU0FL_3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE&num=1&cid=CAQS0gEABaugfU52Vzwo9piikEXY8RTh6LFTMWGV9boptJJT7q4YuZTjvuzhY3f_QvVyZzd4tuCK1QnQY0GUPj_6D5ZfMiN1VST_PfN_9MYIL83TvFVZ2H_YPXwZjRjDsBGluKnSkJQJLJD-Zqt5ZlD7S8kyeDGmKCug-cypUsovrdlSJyor-UA0yNsWWBVa-f3atSq3g420lo90H23X4VdReewG4Kd2x9rC3iUWHAd_eLjI6DB87kC93qxduQlxvQ6E7MTlMSrEAjq7LIKVh50nd41zDfYYAQ&sig=AOD64_0GGQFD4cJqZrIC7OuF4CJ6tYprGA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVOiX_8EBatHtD7-hjeYPzYq86Q-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCT1nsA_2_gz6oAwHIA8sEqgTWAU_QMAfh5ZZ7qHlxOnEPlH3mMaGJcjCvEG5VNT4ZbTo-crbZ5i7sBkrRTvEImZ2ig7Yv5Ls7dp4J1Npi78LYW5X2oGRR_iRdRPssQPN-ULfKxxgtaInQRp0nGBwoACm6gdbfgtUK1VbFAwZ2Kv7QKKJNcCHfCR_btvQ0QIH7NqejaZLD2iqM2CyG0o1eAOhmPI9pGawwViWIwpBUv5bbMf8eDiQSiE-Mg2Mpz0yN-958g2Bxn0uUFM4uEDBU2_iakZUrQl9hPreTfcrn12USZ1jrvYMI-KbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli306OTlbGUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiz7aSTlbGUAxW_UMMGHU0FL_3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE&num=1&cid=CAQS0gEABaugfU52Vzwo9piikEXY8RTh6LFTMWGV9boptJJT7q4YuZTjvuzhY3f_QvVyZzd4tuCK1QnQY0GUPj_6D5ZfMiN1VST_PfN_9MYIL83TvFVZ2H_YPXwZjRjDsBGluKnSkJQJLJD-Zqt5ZlD7S8kyeDGmKCug-cypUsovrdlSJyor-UA0yNsWWBVa-f3atSq3g420lo90H23X4VdReewG4Kd2x9rC3iUWHAd_eLjI6DB87kC93qxduQlxvQ6E7MTlMSrEAjq7LIKVh50nd41zDfYYAQ&sig=AOD64_0GGQFD4cJqZrIC7OuF4CJ6tYprGA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVOiX_8EBatHtD7-hjeYPzYq86Q-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCT1nsA_2_gz6oAwHIA8sEqgTWAU_QMAfh5ZZ7qHlxOnEPlH3mMaGJcjCvEG5VNT4ZbTo-crbZ5i7sBkrRTvEImZ2ig7Yv5Ls7dp4J1Npi78LYW5X2oGRR_iRdRPssQPN-ULfKxxgtaInQRp0nGBwoACm6gdbfgtUK1VbFAwZ2Kv7QKKJNcCHfCR_btvQ0QIH7NqejaZLD2iqM2CyG0o1eAOhmPI9pGawwViWIwpBUv5bbMf8eDiQSiE-Mg2Mpz0yN-958g2Bxn0uUFM4uEDBU2_iakZUrQl9hPreTfcrn12USZ1jrvYMI-KbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli306OTlbGUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiz7aSTlbGUAxW_UMMGHU0FL_3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE&num=1&cid=CAQS0gEABaugfU52Vzwo9piikEXY8RTh6LFTMWGV9boptJJT7q4YuZTjvuzhY3f_QvVyZzd4tuCK1QnQY0GUPj_6D5ZfMiN1VST_PfN_9MYIL83TvFVZ2H_YPXwZjRjDsBGluKnSkJQJLJD-Zqt5ZlD7S8kyeDGmKCug-cypUsovrdlSJyor-UA0yNsWWBVa-f3atSq3g420lo90H23X4VdReewG4Kd2x9rC3iUWHAd_eLjI6DB87kC93qxduQlxvQ6E7MTlMSrEAjq7LIKVh50nd41zDfYYAQ&sig=AOD64_0GGQFD4cJqZrIC7OuF4CJ6tYprGA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVOiX_8EBatHtD7-hjeYPzYq86Q-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCT1nsA_2_gz6oAwHIA8sEqgTWAU_QMAfh5ZZ7qHlxOnEPlH3mMaGJcjCvEG5VNT4ZbTo-crbZ5i7sBkrRTvEImZ2ig7Yv5Ls7dp4J1Npi78LYW5X2oGRR_iRdRPssQPN-ULfKxxgtaInQRp0nGBwoACm6gdbfgtUK1VbFAwZ2Kv7QKKJNcCHfCR_btvQ0QIH7NqejaZLD2iqM2CyG0o1eAOhmPI9pGawwViWIwpBUv5bbMf8eDiQSiE-Mg2Mpz0yN-958g2Bxn0uUFM4uEDBU2_iakZUrQl9hPreTfcrn12USZ1jrvYMI-KbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli306OTlbGUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiz7aSTlbGUAxW_UMMGHU0FL_3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE&num=1&cid=CAQS0gEABaugfU52Vzwo9piikEXY8RTh6LFTMWGV9boptJJT7q4YuZTjvuzhY3f_QvVyZzd4tuCK1QnQY0GUPj_6D5ZfMiN1VST_PfN_9MYIL83TvFVZ2H_YPXwZjRjDsBGluKnSkJQJLJD-Zqt5ZlD7S8kyeDGmKCug-cypUsovrdlSJyor-UA0yNsWWBVa-f3atSq3g420lo90H23X4VdReewG4Kd2x9rC3iUWHAd_eLjI6DB87kC93qxduQlxvQ6E7MTlMSrEAjq7LIKVh50nd41zDfYYAQ&sig=AOD64_0GGQFD4cJqZrIC7OuF4CJ6tYprGA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVOiX_8EBatHtD7-hjeYPzYq86Q-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCT1nsA_2_gz6oAwHIA8sEqgTWAU_QMAfh5ZZ7qHlxOnEPlH3mMaGJcjCvEG5VNT4ZbTo-crbZ5i7sBkrRTvEImZ2ig7Yv5Ls7dp4J1Npi78LYW5X2oGRR_iRdRPssQPN-ULfKxxgtaInQRp0nGBwoACm6gdbfgtUK1VbFAwZ2Kv7QKKJNcCHfCR_btvQ0QIH7NqejaZLD2iqM2CyG0o1eAOhmPI9pGawwViWIwpBUv5bbMf8eDiQSiE-Mg2Mpz0yN-958g2Bxn0uUFM4uEDBU2_iakZUrQl9hPreTfcrn12USZ1jrvYMI-KbABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli306OTlbGUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiz7aSTlbGUAxW_UMMGHU0FL_3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE&num=1&cid=CAQS0gEABaugfU52Vzwo9piikEXY8RTh6LFTMWGV9boptJJT7q4YuZTjvuzhY3f_QvVyZzd4tuCK1QnQY0GUPj_6D5ZfMiN1VST_PfN_9MYIL83TvFVZ2H_YPXwZjRjDsBGluKnSkJQJLJD-Zqt5ZlD7S8kyeDGmKCug-cypUsovrdlSJyor-UA0yNsWWBVa-f3atSq3g420lo90H23X4VdReewG4Kd2x9rC3iUWHAd_eLjI6DB87kC93qxduQlxvQ6E7MTlMSrEAjq7LIKVh50nd41zDfYYAQ&sig=AOD64_0GGQFD4cJqZrIC7OuF4CJ6tYprGA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkemkk5WxlAMVv1DDBh1NBS_9EAEYASAAEgLE0PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUnZUEK_DrlJQq74lfbbPNe9TPNkRsCtlFasOkrQcOMAZLG4gUGhWCX45UFUM92hicJjdke9f2BNIExzWh_t87vrcELVTk6mrsiY1QXtJiq3cVDouftT-ImneJgvHE13JoNjK1VidcTBjzBBPv6i4wColpjt7FG4bRuotYZzaIH2I75KAF7K0bOCx_kN94dyfOnGQn-zScAwUmpsE5MdpX5wHHsb814Bu-MWwKmn166BQlr3gZyFZwp1QxdO6D3eAmny85rTgV9A1gAToUuyo38_7xzOseDLeNbcFmfJfVWY1c09jm_fqiOxI55vRkb0jLmMybRPg24wxDDZXWymYD4kIoVpdq8K6aVzW_bmZlTdjvmpBeKF7UkRz1j4NtARJ_TXCZ78bTRmvsHIuAYxMx_G9E5zC9J8RK9MYc-pMkJLrtmR-ZWenWYVEbjiBBksNmz3L2XPBO5i_KNWvEIdmoE8Kb_zD7nHg3Fjzk-T8vjVEbCeakUknP8ml9v0Ei-5YDS07p_V1XN1F4PhfAqFG3zeiCGT4gFD8-pwUGbWVemwDUxxWu2tObDXwJ2Vhqb3l_L76G1X6oLm6AkDG6GBR0cb5K42_QwU2871AJmn_4d8Tn_Ltd98ESxIQXQMxjT79aAO4fv1cs8X6Rc7BlDtkFRWgQ6rU8bxr0KRA7KdsPMJ_I4JUykO7SoSoK5Y0WmyrpDA6DDr3kMH47_H0SrQ9zmOqv2FzVz-DWMglWfVGiRA5PrWL6cp3s00qvU9lKFp0TWzszeufk17wh7ESVtd9yyD7tlhWIppeLvb1h9d9r7kzUr8xeXd4IVovF2T6K7LP9KxnWQBEGTJT5G5PTU9jQw8y5sM3itKzdLQRy1J8dXm3de-V6v1LqsK6YMF79Szru7JA-lhNIvMrZ2tVj6eD6zhsnjYscFXYzFkBTUahmeEhK1Fs98ku5gznnAKu2ETkBXRno06juXnzwEQiwR9sI3TIQagU1IsJMzTP7eQPTcGSLn4wNWZcqr7STUbGxQm_BAbv3ycb720JGwUwP0j5A6apd4oVNzHeUKon2UAGz-JtvSYaBUl1A3UcqsvNOlby-wn_Yyi0dw93TsaEyX2mExxWJ3p0cW7eyEbPJRQyXh-3uwGzKxXuAWla1dFM425dQ5IdD_R7h59gwLhaMx0xG_ApMOBa3oHrLDQqp3vS5-KeFpibLHvSSuZIzvhcwyrFA_kpl4qgsxb-ZHISigGXOz1n_qup-7eTx7sC6QrhvQYVJK42EboTfWm8V-EkCPfEoLdAPVHkwee7mHk9AKgF4tgIAjDK6RxH3MMZiFUta0QXZP9etXgcurwdCkHsPgxZrOcUktuEt-SnIh8NNLg7iXKF-xYy8414uHXAxAsDMc7oTXP05hxzPxrGj09CjdbKxY5ebb6EdZLZGJigOMRk6l-bxPj33YQOo83h4p_KnXwXH-E4jB7DlYW1bpQVAhNS0k5Rt37jnxQddKCN7eXD3SDOTVDGKzsd0H14EUGD0hC_8JTwJ-IZesEnShMcioKN2Zfq5gqnlqRbwCU7YsEpuRrFDcQzR42PO-2rRdReUFVDWPvjTacyoaZ07AcBgISBqo_fQOekOJyDpaPAiFieR7Ji3TKDdPIFfdWcl2ae_h4_uGdjUljo4nQvJcr7I54kch8ENGBaqvuN_V4xmcA6k19OohZb8iTVfwMqJqu1u3gKNBK5QJ5i42Jrj5P5lRaKNTvG9TP3rDFatqEGvBWfTT0NZPlCQxTY8VVQsMPZES0NMVVJwRbTZVh58rb3XeKNa8BdZzxTI7bmGUaK0JpNZ57Yes8odBvSNJ9bO-HKFVxqEdiunenbI07deHDj8BYoRgCeFe1qkc4Be_vFJixikz22b2jNe5bkuZy3tvIcfookQpM_cvMy4ge0I96H9lavBorzF52JzNvIsR5Eg9n5WCYeeHBr5cwsbTX8JK3TnPem1VPhQM_088v7rfAt142j2pbOLcu8LuRt2riglJ_qV8oFp_amydCbZWM-iaKOu_aoF_8gcAz5IGMsiRI9GkbjmqmFy9zsKYUGAJt5zIJVXSdBfGXDtNKQvXgtWEYGvSZnsm3PyiKk1FV6HvbTDHZRNe6o-4hD6i8vr-mBZAOIT7AL4v4ZHFlrQQTy0IQS7lz9sg6kCp1R3yo_K87ZlTWuQ6u0-09FY_Hj8cNbfcDuqe2pEU2DS4nN71sHhJydUrq32fmFx40oDcBWUq2FI4m-ni6TQXAjTvXcLJKaXH0cwP-q7lQP-PEBYrDTadWfv0l6P_TMoFfXz5m9fAIAZLFVt7xGltUfez_kIVw082ONMVimvKiIIn44oBRld_D8rVLaAh8nFNYYU2tyY9lHYp10aEO2cr5JqE2Zw_s0-PKBYB-lYBguuy7sw&opi=122715837) **fork** () creates a new process by duplicating the calling process. The new process, referred to as the *child* , is an exact duplicate of the calling process, referred to as the *parent* , except for the following points:

*
: The child has its own unique process ID, and this PID does not match the ID of any existing process group ( ***[setpgid](https://linux.die.net/man/2/setpgid)** (2)* ).

*
: The child's parent process ID is the same as the parent's process ID.

*
: The child does not inherit its parent's memory locks ( ***[mlock](https://linux.die.net/man/2/mlock)** (2)* , ***[mlockall](https://linux.die.net/man/2/mlockall)** (2)* ).

*
: Process resource utilizations ( ***[getrusage](https://linux.die.net/man/2/getrusage)** (2)* ) and CPU time counters ( ***[times](https://linux.die.net/man/2/times)** (2)* ) are reset to zero in the child.

*
: The child's set of pending signals is initially empty ( ***[sigpending](https://linux.die.net/man/2/sigpending)** (2)* ).

*
: The child does not inherit semaphore adjustments from its parent ( ***[semop](https://linux.die.net/man/2/semop)** (2)* ).

*
: The child does not inherit record locks from its parent ( ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* ).

*
: The child does not inherit timers from its parent ( ***[setitimer](https://linux.die.net/man/2/setitimer)** (2)* , ***[alarm](https://linux.die.net/man/2/alarm)** (2)* , ***[timer_create](https://linux.die.net/man/2/timer_create)** (2)* ).

*
: The child does not inherit outstanding asynchronous I/O operations from its parent ( ***[aio_read](https://linux.die.net/man/3/aio_read)** (3)* , ***[aio_write](https://linux.die.net/man/3/aio_write)** (3)* ), nor does it inherit any asynchronous I/O contexts from its parent (see ***[io_setup](https://linux.die.net/man/2/io_setup)** (2)* ).

The process attributes in the preceding list are all specified in POSIX.1-2001. The parent and child also differ with respect to the following Linux-specific process attributes:

*
: The child does not inherit directory change notifications (dnotify) from its parent (see the description of **F_NOTIFY** in ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* ).

*
: The ***[prctl](https://linux.die.net/man/2/prctl)** (2)* **PR_SET_PDEATHSIG** setting is reset so that the child does not receive a signal when its parent terminates.

*
: The default timer slack value is set to the parent's current timer slack value. See the description of **PR_SET_TIMERSLACK** in ***[prctl](https://linux.die.net/man/2/prctl)** (2)* .

*
: Memory mappings that have been marked with the ***[madvise](https://linux.die.net/man/2/madvise)** (2)* **MADV_DONTFORK** flag are not inherited across a **fork** ().

*
: The termination signal of the child is always **SIGCHLD** (see ***[clone](https://linux.die.net/man/2/clone)** (2)* ).

*
: The port access permission bits set by ***[ioperm](https://linux.die.net/man/2/ioperm)** (2)* are not inherited by the child; the child must turn on any bits that it requires using ***[ioperm](https://linux.die.net/man/2/ioperm)** (2)* .

Note the following further points:

*
: The child process is created with a single thread--the one that called **fork** (). The entire virtual address space of the parent is replicated in the child, including the states of mutexes, condition variables, and other pthreads objects; the use of ***[pthread_atfork](https://linux.die.net/man/3/pthread_atfork)** (3)* may be helpful for dealing with problems that this can cause.

*
: The child inherits copies of the parent's set of open file descriptors. Each file descriptor in the child refers to the same open file description (see ***[open](https://linux.die.net/man/2/open)** (2)* ) as the corresponding file descriptor in the parent. This means that the two descriptors share open file status flags, current file offset, and signal-driven I/O attributes (see the description of **F_SETOWN** and **F_SETSIG** in ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* ).

*
: The child inherits copies of the parent's set of open message queue descriptors (see ***[mq_overview](https://linux.die.net/man/7/mq_overview)** (7)* ). Each descriptor in the child refers to the same open message queue description as the corresponding descriptor in the parent. This means that the two descriptors share the same flags ( *mq_flags* ).

*
: The child inherits copies of the parent's set of open directory streams (see ***[opendir](https://linux.die.net/man/3/opendir)** (3)* ). POSIX.1-2001 says that the corresponding directory streams in the parent and child *may* share the directory stream positioning; on Linux/glibc they do not.

## Return Value

On success, the PID of the child process is returned in the parent, and 0 is returned in the child. On failure, -1 is returned in the parent, no child process is created, and *errno* is set appropriately.

## Errors

**EAGAIN**
: **fork** () cannot allocate sufficient memory to copy the parent's page tables and allocate a task structure for the child.

**EAGAIN**
: It was not possible to create a new process because the caller's **RLIMIT_NPROC** resource limit was encountered. To exceed this limit, the process must have either the **CAP_SYS_ADMIN** or the **CAP_SYS_RESOURCE** capability.

**ENOMEM**
: **fork** () failed to allocate the necessary kernel structures because memory is tight.

**ENOSYS**
: **fork** () is not supported on this platform (for example, hardware without a Memory-Management Unit).

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## Notes

Under Linux, **fork** () is implemented using copy-on-write pages, so the only penalty that it incurs is the time and memory required to duplicate the parent's page tables, and to create a unique task structure for the child.

Since version 2.3.3, rather than invoking the kernel's **fork** () system call, the glibc **fork** () wrapper that is provided as part of the NPTL threading implementation invokes ***[clone](https://linux.die.net/man/2/clone)** (2)* with flags that provide the same effect as the traditional system call. (A call to **fork** () is equivalent to a call to ***[clone](https://linux.die.net/man/2/clone)** (2)* specifying *flags* as just **SIGCHLD** .) The glibc wrapper invokes any fork handlers that have been established using ***[pthread_atfork](https://linux.die.net/man/3/pthread_atfork)** (3)* .

## Example

See ***[pipe](https://linux.die.net/man/2/pipe)** (2)* and ***[wait](https://linux.die.net/man/2/wait)** (2)* .

## See Also

***[clone](https://linux.die.net/man/2/clone)** (2)* , ***[execve](https://linux.die.net/man/2/execve)** (2)* , ***[exit](https://linux.die.net/man/2/exit)** (2)* , ***[setrlimit](https://linux.die.net/man/2/setrlimit)** (2)* , ***[unshare](https://linux.die.net/man/2/unshare)** (2)* , ***[vfork](https://linux.die.net/man/2/vfork)** (2)* , ***[wait](https://linux.die.net/man/2/wait)** (2)* , ***[daemon](https://linux.die.net/man/3/daemon)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)* , ***[credentials](https://linux.die.net/man/7/credentials)** (7)*

## Referenced By

**[atexit](https://linux.die.net/man/3/atexit)** (3), **[chdir](https://linux.die.net/man/2/chdir)** (2), **[chroot](https://linux.die.net/man/2/chroot)** (2), **[collectd-exec](https://linux.die.net/man/5/collectd-exec)** (5), **[core](https://linux.die.net/man/5/core)** (5), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[csh](https://linux.die.net/man/1/csh)** (1), **[dbpmda](https://linux.die.net/man/1/dbpmda)** (1), **[dc_client](https://linux.die.net/man/1/dc_client)** (1), **[dc_ctx_new](https://linux.die.net/man/2/dc_ctx_new)** (2), **[dkim-filter](https://linux.die.net/man/8/dkim-filter)** (8), **[dkim-filter.conf](https://linux.die.net/man/5/dkim-filter.conf)** (5), **[epic](https://linux.die.net/man/1/epic)** (1), **[epoll](https://linux.die.net/man/7/epoll)** (7), **[eventfd](https://linux.die.net/man/2/eventfd)** (2), **[exec](https://linux.die.net/man/3/exec)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_fork](https://linux.die.net/man/3/explain_fork)** (3), **[explain_fork_or_die](https://linux.die.net/man/3/explain_fork_or_die)** (3), **[faxq](https://linux.die.net/man/8/faxq)** (8), **[fetchnews](https://linux.die.net/man/8/fetchnews)** (8), **[fio](https://linux.die.net/man/1/fio)** (1), **[flock](https://linux.die.net/man/2/flock)** (2), **[forkpty](https://linux.die.net/man/3/forkpty)** (3), **[getitimer](https://linux.die.net/man/2/getitimer)** (2), **[getpid](https://linux.die.net/man/2/getpid)** (2), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[gettid](https://linux.die.net/man/2/gettid)** (2), **[halockrun](https://linux.die.net/man/1/halockrun)** (1), **[hylafax-log](https://linux.die.net/man/5/hylafax-log)** (5), **[ibv_fork_init](https://linux.die.net/man/3/ibv_fork_init)** (3), **[inn.conf](https://linux.die.net/man/5/inn.conf)** (5), **[iopl](https://linux.die.net/man/2/iopl)** (2), **[iv_signal](https://linux.die.net/man/3/iv_signal)** (3), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[lseek](https://linux.die.net/man/2/lseek)** (2), **[ltrace](https://linux.die.net/man/1/ltrace)** (1), **[mmap](https://linux.die.net/man/2/mmap)** (2), **[mount](https://linux.die.net/man/2/mount)** (2), **[mpadvise](https://linux.die.net/man/3/mpadvise)** (3), **[nice](https://linux.die.net/man/2/nice)** (2), **[on_exit](https://linux.die.net/man/3/on_exit)** (3), **[opendkim](https://linux.die.net/man/8/opendkim)** (8), **[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5), **[pam_end](https://linux.die.net/man/3/pam_end)** (3), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[pipe](https://linux.die.net/man/7/pipe)** (7), **[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[popen](https://linux.die.net/man/3/popen)** (3), **[proc](https://linux.die.net/man/5/proc)** (5), **[pth](https://linux.die.net/man/3/pth)** (3), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[sched_getaffinity](https://linux.die.net/man/2/sched_getaffinity)** (2), **[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2), **[sec](https://linux.die.net/man/1/sec)** (1), **[select_tut](https://linux.die.net/man/2/select_tut)** (2), **[sem_init](https://linux.die.net/man/3/sem_init)** (3), **[set_mempolicy](https://linux.die.net/man/2/set_mempolicy)** (2), **[setns](https://linux.die.net/man/2/setns)** (2), **[setpgrp](https://linux.die.net/man/2/setpgrp)** (2), **[setpriority](https://linux.die.net/man/2/setpriority)** (2), **[setsid](https://linux.die.net/man/2/setsid)** (2), **[shmat](https://linux.die.net/man/2/shmat)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2), **[signal](https://linux.die.net/man/7/signal)** (7), **[signalfd](https://linux.die.net/man/2/signalfd)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[smartd](https://linux.die.net/man/8/smartd)** (8), **[smartd.conf](https://linux.die.net/man/5/smartd.conf)** (5), **[strace](https://linux.die.net/man/1/strace)** (1), **[sudo](https://linux.die.net/man/8/sudo)** (8), **[syslogd](https://linux.die.net/man/8/syslogd)** (8), **[system](https://linux.die.net/man/3/system)** (3), **[timerfd_create](https://linux.die.net/man/2/timerfd_create)** (2), **[umask](https://linux.die.net/man/2/umask)** (2), **[wait4](https://linux.die.net/man/2/wait4)** (2), **[xargs](https://linux.die.net/man/1/xargs)** (1)