---
title: tftpd(8) - Linux man page
source: "https://linux.die.net/man/8/tftpd"
---

# tftpd(8) - Linux man page

## Name

**tftpd** - IPv4 Trivial File Transfer Protocol server

## Synopsis

**in.tftpd** [ *options...* ] *directory...*

## Description

**tftpd** is a server for the Trivial File Transfer Protocol. The TFTP protocol is extensively used to support remote booting of diskless devices. The server is normally started by **inetd** , but can also run standalone.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CYm6v3LMCasr9LuTRkPIP_eTbkQef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE3gFP0BGeA7sxltvd4n0mC5_q6EQTcgVAls1uMn2Dz41RQvQfrz5oUJoPSXk7fXCNtu5zotn6ozxMjFf4eYdiWrr1pGr5ev7T1cU16wuX2fGgeBxYBnP9YzhhZsebA_KIvCraqzwPUtQrC6pnrpGQbpBAB7g46NsYxzczqT08mSXgLbUX1p56FaJLC1K3sUObexLdUMY81uJ67R8CWLBEO9PyypGwYqN5QWqtXXswOFL3G5NCTaJdiIGiSnrriWa8tPWRhCy4lrbAMiYCBVt_iYqQoXYPLVWv2QB2uXmRkkfABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljsvu3n-7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjd4e3n-7KUAxXkKEQIHX3yNnLwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE&num=1&cid=CAQS0QEABaugfai4p4xbwuUezpu9qbPJ5hBtoW1rQ4ZkQZ1EFLsHPk-16uCj8O42nrv8hTtWCNEoEM9J1uqTR97U9cnMGeGgWnoJ_zS3tDBMBtLEP1i0OhqBnAgTIBRNZxeuWf9L0RnOraMD56UpRn4-nRpnFz30YWUexQ5oYCHlS4AEliEJRbQfpgdwBlAUMzcT5RsmZexXfoaszpTmmzOR8gYPsREeJUGY0Sn-YtGkyFquTM_urVNJyxqVpK_K42w9HCaxz1anX-X5jchNfRqUBQ1W6BgB&sig=AOD64_1B_eJYcwOmXYspGWEKViwefOQxrQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE)[9.9元囤算力，  
Token一站式  
调用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CYm6v3LMCasr9LuTRkPIP_eTbkQef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE3gFP0BGeA7sxltvd4n0mC5_q6EQTcgVAls1uMn2Dz41RQvQfrz5oUJoPSXk7fXCNtu5zotn6ozxMjFf4eYdiWrr1pGr5ev7T1cU16wuX2fGgeBxYBnP9YzhhZsebA_KIvCraqzwPUtQrC6pnrpGQbpBAB7g46NsYxzczqT08mSXgLbUX1p56FaJLC1K3sUObexLdUMY81uJ67R8CWLBEO9PyypGwYqN5QWqtXXswOFL3G5NCTaJdiIGiSnrriWa8tPWRhCy4lrbAMiYCBVt_iYqQoXYPLVWv2QB2uXmRkkfABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljsvu3n-7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjd4e3n-7KUAxXkKEQIHX3yNnLwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE&num=1&cid=CAQS0QEABaugfai4p4xbwuUezpu9qbPJ5hBtoW1rQ4ZkQZ1EFLsHPk-16uCj8O42nrv8hTtWCNEoEM9J1uqTR97U9cnMGeGgWnoJ_zS3tDBMBtLEP1i0OhqBnAgTIBRNZxeuWf9L0RnOraMD56UpRn4-nRpnFz30YWUexQ5oYCHlS4AEliEJRbQfpgdwBlAUMzcT5RsmZexXfoaszpTmmzOR8gYPsREeJUGY0Sn-YtGkyFquTM_urVNJyxqVpK_K42w9HCaxz1anX-X5jchNfRqUBQ1W6BgB&sig=AOD64_1B_eJYcwOmXYspGWEKViwefOQxrQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE)[打开](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CYm6v3LMCasr9LuTRkPIP_eTbkQef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE3gFP0BGeA7sxltvd4n0mC5_q6EQTcgVAls1uMn2Dz41RQvQfrz5oUJoPSXk7fXCNtu5zotn6ozxMjFf4eYdiWrr1pGr5ev7T1cU16wuX2fGgeBxYBnP9YzhhZsebA_KIvCraqzwPUtQrC6pnrpGQbpBAB7g46NsYxzczqT08mSXgLbUX1p56FaJLC1K3sUObexLdUMY81uJ67R8CWLBEO9PyypGwYqN5QWqtXXswOFL3G5NCTaJdiIGiSnrriWa8tPWRhCy4lrbAMiYCBVt_iYqQoXYPLVWv2QB2uXmRkkfABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljsvu3n-7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjd4e3n-7KUAxXkKEQIHX3yNnLwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE&num=1&cid=CAQS0QEABaugfai4p4xbwuUezpu9qbPJ5hBtoW1rQ4ZkQZ1EFLsHPk-16uCj8O42nrv8hTtWCNEoEM9J1uqTR97U9cnMGeGgWnoJ_zS3tDBMBtLEP1i0OhqBnAgTIBRNZxeuWf9L0RnOraMD56UpRn4-nRpnFz30YWUexQ5oYCHlS4AEliEJRbQfpgdwBlAUMzcT5RsmZexXfoaszpTmmzOR8gYPsREeJUGY0Sn-YtGkyFquTM_urVNJyxqVpK_K42w9HCaxz1anX-X5jchNfRqUBQ1W6BgB&sig=AOD64_1B_eJYcwOmXYspGWEKViwefOQxrQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CYm6v3LMCasr9LuTRkPIP_eTbkQef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE3gFP0BGeA7sxltvd4n0mC5_q6EQTcgVAls1uMn2Dz41RQvQfrz5oUJoPSXk7fXCNtu5zotn6ozxMjFf4eYdiWrr1pGr5ev7T1cU16wuX2fGgeBxYBnP9YzhhZsebA_KIvCraqzwPUtQrC6pnrpGQbpBAB7g46NsYxzczqT08mSXgLbUX1p56FaJLC1K3sUObexLdUMY81uJ67R8CWLBEO9PyypGwYqN5QWqtXXswOFL3G5NCTaJdiIGiSnrriWa8tPWRhCy4lrbAMiYCBVt_iYqQoXYPLVWv2QB2uXmRkkfABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljsvu3n-7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjd4e3n-7KUAxXkKEQIHX3yNnLwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE&num=1&cid=CAQS0QEABaugfai4p4xbwuUezpu9qbPJ5hBtoW1rQ4ZkQZ1EFLsHPk-16uCj8O42nrv8hTtWCNEoEM9J1uqTR97U9cnMGeGgWnoJ_zS3tDBMBtLEP1i0OhqBnAgTIBRNZxeuWf9L0RnOraMD56UpRn4-nRpnFz30YWUexQ5oYCHlS4AEliEJRbQfpgdwBlAUMzcT5RsmZexXfoaszpTmmzOR8gYPsREeJUGY0Sn-YtGkyFquTM_urVNJyxqVpK_K42w9HCaxz1anX-X5jchNfRqUBQ1W6BgB&sig=AOD64_1B_eJYcwOmXYspGWEKViwefOQxrQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CYm6v3LMCasr9LuTRkPIP_eTbkQef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE3gFP0BGeA7sxltvd4n0mC5_q6EQTcgVAls1uMn2Dz41RQvQfrz5oUJoPSXk7fXCNtu5zotn6ozxMjFf4eYdiWrr1pGr5ev7T1cU16wuX2fGgeBxYBnP9YzhhZsebA_KIvCraqzwPUtQrC6pnrpGQbpBAB7g46NsYxzczqT08mSXgLbUX1p56FaJLC1K3sUObexLdUMY81uJ67R8CWLBEO9PyypGwYqN5QWqtXXswOFL3G5NCTaJdiIGiSnrriWa8tPWRhCy4lrbAMiYCBVt_iYqQoXYPLVWv2QB2uXmRkkfABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljsvu3n-7KUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjd4e3n-7KUAxXkKEQIHX3yNnLwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE&num=1&cid=CAQS0QEABaugfai4p4xbwuUezpu9qbPJ5hBtoW1rQ4ZkQZ1EFLsHPk-16uCj8O42nrv8hTtWCNEoEM9J1uqTR97U9cnMGeGgWnoJ_zS3tDBMBtLEP1i0OhqBnAgTIBRNZxeuWf9L0RnOraMD56UpRn4-nRpnFz30YWUexQ5oYCHlS4AEliEJRbQfpgdwBlAUMzcT5RsmZexXfoaszpTmmzOR8gYPsREeJUGY0Sn-YtGkyFquTM_urVNJyxqVpK_K42w9HCaxz1anX-X5jchNfRqUBQ1W6BgB&sig=AOD64_1B_eJYcwOmXYspGWEKViwefOQxrQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIytvt5_uylAMV5ChECB198jZyEAEYASAAEgKjjvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVe2PRkAxJa1NpepeyXMBbkY0ouyqr__k7HvPHRsBQfcqr6fqVrqjAlJh9zH1cztSDFS9dleBg5umzu_aRGc1yU9gWmisWEVSeXmjuAe2TwSLSUgIVXZVr_cKXWnussNJOAWeb4dv7o1P99CfzWPfawMRp4FfmYVj7ujaIQUunXCTx32DjOgiFOe_RKMIQGIxxi6tpluFBoWFpbBnBJE2MlgWxeJjaWGCCBHxr17zMTnNI6NdIRHrraxxTf33yZ2YMk38e3Nx4Cy-fuvgy1OzYlvE4ObVSE5BM0jDIxcJC6VK6pQG5tA9UVIsvy0EuSEFE3G38PybYEwWVzocStJEtsnv5HANYMTEPeaQWnxKHBqMNxJl-UqIEOUOkhKktoW0PK8mmym7Bxngq7yu5HeDakVKL5ml86FrdWXeOtlgEHZvyjDryofd3OeleQx05h9rD2yCfUIHiVMfx-dikDQ2cnGwgIVNZzmZhO_9rSu2KaBtIKTHm4dRJfVjBSdwm_JqpRUw21nqv4skfkanNSP5Im9tIV52zDUs5me-M377qmM1IhbxWGfzFlUcNz0xh4oZF2E4QZ4EpBJP4YsjnMDCouPgTihZSlftAZj_rDc0Rd9oaGgLD93hAj522gqhUn4zwev67L8MXtTI98do3A74JetpPHN2ipw3xAnWXmNaqSV5oiyyDkBnAJRt9YiKzc0APlYixOhsp4Rv3nzBjogBqeiBn8LAx83nbSH9VPcVx1JOF6llwwjJmcNCSs83G3oQlQGyd-3-Qd6Ckh4K2JM8BdjdwBHHSxCrsUHmDCN9lA8gVPeFSKRDsQ287dtn-_Uo9bLarNTs92DdXtreMDVVio1neHy6UQQxlh0C0R0nyiLZ51kmutbGY3uX_Q_8ONJl9VvIhE3OjLnZpJraiQZJ-lW3LVGQ_otmKa5lx_TG3S75dCf-oqJYtzc3696vUuE99g3C03TvpUmNVY5o_Mpk4IHTz1DOR-nNFVQHIPE2LWC4ndnCzzP_czOIGqGWTGbv9vgILbuReeYAPbDrUkMf2xxif7Ufbg6iE-xPtWXXg-EN6AzKMlOE4ylpEMSpzTN7NJ-oG9LjXMb8p-W4HdFyhLzr2_i4KeKxz4rrgIw3BUPS7wutAPum93rNH0xPIv6yE-5HyPQK26hqQMVKKZ1O2ySlRIHTaTA9Fq5u5bRSCjkOemnEQBPfk_3AVCEO-F94oeY46eZevVt9533rN_WAUHBsig4omE4VQqzakwtW9503N_EXKEyQn94fLFfEmsvoegE0VafT1s0HUmkq4eAVFJ31dZJ2ua7o7ikUEcfMJEE97H8F20CpyqAmGM2VR6brw4lBRdn5cFMwJ5HTUCR2JSAhCUkRud34koasmAa3rr9jwHB3nai6PLfXm2b6F9CsqLnFqWxOSzxvY5pyVttjJ0rgY6yLQ2ZlLOQxNQz1VSozyDKCnxJP5jQhSq_4AgmI-BrkMJBWhpmVjOW459926WumUdmjCoLnP6bLrlr7IE_5Aphj_oNX6fUeg7yfC09XH0tSC8ZPLvCkvh0cdUaejvF123ErxrOjCkHkshRPtshWeQHTv3Cn3skB_uniXSxcw2Np5qzVc_FOkQ6-JNPaF7L1JGkvectb-VgtFICZw8D5D104R88mnTDqNgaOdiUyY91UgXo3NIXJaHkBJWS7oa1F4P8Brpjuiie75nLIMCGUAEO8qK_7jq7QDM_FUE0NAUwngqc5lK-Wv5LDHoxXEL-dXCIAGSo3qiWfQCHQ0ZJk0-jNG_9puklOODrO2KG_RCOF6tkliUiVPUtxj1dlb0J6BO4Cni4syRXnvr1A58h3aY7peQyOdqazdDXfDx8Fk_CKS23o32CzI5WAGP5aSXgtj3-i_Gbk3sgYuyWjlm-Pq23nqAppdTe3DwA68dTNwxkWHa62uPUkxepBXXDlQgt4sz4nAnubF-Qi4EI0MvFKIm-jHnQc3yabt0BzI2mvagkbypOyYvYNxjWvqNrmH6ilZVQR_yj29nu4IpSdSSnO8xFfMQFw5Klr37IFMe137KcCLoMKYYGZHcIwgeN2MwBl34vhcKSQNGFxaBBOV59qUtOSj7dhYznqAX90jocFKno1xVZW6Fo2n1lRcHLU1dX-0ZDEc0MsKgwbMrzUZqwZ1X0CLGLsSwXT-HriWBlYL2DuiFtNxXXCK-ZNLDF_ga0-tb4HL46LLmEB6JNz5FjMaTUl2_3VRTuX1--9Xwiehqyfsa40O6oPkaGnsqSpSyUzM4qEAR7yBOODtvifkuuc1Jl2tkGgwmTCGmB2UmXfS0rtHQ5zrco1vuB4_CTHYxac6P4ENa6jY19_HSdrpt0BetuqqBsv2U8W49Cz3-l5fuJYXs_uZF5XqLORQUvMzvjx_RBbHY2xa7GfY&opi=122715837)

**--ipv4** , **-4**

: Connect with IPv4 only, even if IPv6 support was compiled in.

**--ipv6** , **-6**
: Connect with IPv6 only, if compiled in.

**-l** , **--listen**
: Run the server in standalone (listen) mode, rather than run from **inetd** . In listen mode, the **--timeout** option is ignored, and the **--address** option can be used to specify a specific local address or port to listen to.

**--foreground** , **-L**
: Similar to **--listen** but do not detach from the foreground process. Implies **--listen** .

**--address** *[address][:port]* , **-a** *[address][:port]*
: 
  Specify a specific *address* and *port* to listen to when called with the **--listen** or **--foreground** option. The default is to listen to the *tftp* port specified in */etc/services* on all local addresses.
  
  **Please note:** Numeric IPv6 adresses must be enclosed in square brackets to avoid ambiguity with the optional port information.

**--create** , **-c**
: Allow new files to be created. By default, **tftpd** will only allow upload of files that already exist. Files are created with default permissions allowing anyone to read or write them, unless the **--permissive** or **--umask** options are specified.

**--secure** , **-s**
: Change root directory on startup. This means the remote host does not need to pass along the directory as part of the transfer, and may add security. When **--secure** is specified, exactly one *directory* should be specified on the command line. The use of this option is recommended for security as well as compatibility with some boot ROMs which cannot be easily made to include a directory name in its request.

**--user** *username* , **-u** *username*
: Specify the username which **tftpd** will run as; the default is "nobody". The user ID, group ID, and (if possible on the platform) the supplementary group IDs will be set to the ones specified in the system permission database for this username.

**--umask** *umask* , **-U** *umask*
: Sets the *umask* for newly created files to the specified value. The default is zero (anyone can read or write) if the **--permissive** option is not specified, or inherited from the invoking process if **--permissive** is specified.

**--permissive** , **-p**
: Perform no additional permissions checks above the normal system-provided access controls for the user specified via the **--user** option.

**--timeout** *timeout* , **-t** *timeout*
: When run from **inetd** this specifies how long, in seconds, to wait for a second connection before terminating the server. **inetd** will then respawn the server when another request comes in. The default is 900 (15 minutes.)

**--retransmit** *timeout,* **-T** *timeout*
: Determine the default timeout, in microseconds, before the first packet is retransmitted. This can be modified by the client if the **timeout** or **utimeout** option is negotiated. The default is 1000000 (1 second.)

**--mapfile** *remap-file* , **-m** *remap-file*
: Specify the use of filename remapping. The *remap-file* is a file containing the remapping rules. See the section on filename remapping below. This option may not be compiled in, see the output of **in.tftpd -V** to verify whether or not it is available.

**--verbose** , **-v**
: Increase the logging verbosity of **tftpd** . This flag can be specified multiple times for even higher verbosity.

**--verbosity** *value*
: Set the verbosity value to *value* .

**--refuse** *tftp-option* , **-r** *tftp-option*
: Indicate that a specific RFC 2347 TFTP option should never be accepted.

**--blocksize** *max-block-size* , **-B** *max-block-size*
: Specifies the maximum permitted block size. The permitted range for this parameter is from 512 to 65464. Some embedded clients request large block sizes and yet do not handle fragmented packets correctly; for these clients, it is recommended to set this value to the smallest MTU on your network minus 32 bytes (20 bytes for IP, 8 for UDP, and 4 for TFTP; less if you use IP options on your network.) For example, on a standard Ethernet (MTU 1500) a value of 1468 is reasonable.

**--port-range** *port:port* , **-R** *port:port*
: Force the server port number (the Transaction ID) to be in the specified range of port numbers.

**--version** , **-V**
: Print the version number and configuration to standard output, then exit gracefully.

## Rfc 2347 Option Negotiation

This version of **tftpd** supports RFC 2347 option negotation. Currently implemented options are:

**blksize** (RFC 2348)
: Set the transfer block size to anything less than or equal to the specified option. This version of **tftpd** can support any block size up to the theoretical maximum of 65464 bytes.

**blksize2** (nonstandard)
: Set the transfer block size to anything less than or equal to the specified option, but restrict the possible responses to powers of 2. The maximum is 32768 bytes (the largest power of 2 less than or equal to 65464.)

**tsize** (RFC 2349)
: Report the size of the file that is about to be transferred. This version of **tftpd** only supports the **tsize** option for binary (octet) mode transfers.

**timeout** (RFC 2349)
: Set the time before the server retransmits a packet, in seconds.

**utimeout** (nonstandard)
: Set the time before the server retransmits a packet, in microseconds.

The **--refuse** option can be used to disable specific options; this may be necessary to work around bugs in specific TFTP client implementations. For example, some TFTP clients have been found to request the **blksize** option, but crash with an error if they actually get the option accepted by the server.

## Filename Remapping

The **--mapfile** option specifies a file which contains filename remapping rules. Each non-comment line (comments begin with hash marks, **#** ) contains an *operation* , specified below; a *regex* , a regular expression in the style of **egrep** ; and optionally a *replacement pattern* . The operation indicated by *operation* is performed if the *regex* matches all or part of the filename. Rules are processed from the top down, and by default, all rules are processed even if there is a match.

The *operation* can be any combination of the following letters:

**r**

Replace the substring matched by *regex* by the *replacement pattern* . The replacement pattern may contain escape sequences; see below.

**g**

Repeat this rule until it no longer matches. This is always used with **r** .

**i**

Match the *regex* case-insensitively. By default it is case sensitive.

**e**

If this rule matches, end rule processing after executing the rule.

**s**

If this rule matches, start rule processing over from the very first rule after executing this rule.

**a**

If this rule matches, refuse the request and send an access denied error to the client.

**G**

This rule applies to GET (RRQ) requests only.

**P**

This rule applies to PUT (WRQ) requests only.

**~**

Inverse the sense of this rule, i.e. execute the *operation* only if the *regex doesn't* match. Cannot used together with **r** .
The following escape sequences are recognized as part of the *replacement pattern* :
**\0**

The entire string matched by the *regex* .
**\1** to **\9**
: The strings matched by each of the first nine parenthesized subexpressions, \( ... \), of the *regex* pattern.

**\i**

The IP address of the requesting host, in dotted-quad notation (e.g. 192.0.2.169).

**\x**

The IP address of the requesting host, in hexadecimal notation (e.g. C00002A9).

**\\**

Literal backslash.
**\** *whitespace*
: Literal whitespace.

**\#**

Literal hash mark.

**\U**

Turns all subsequent letters to upper case.

**\L**

Turns all subsequent letters to lower case.

**\E**

Cancels the effect of **\U** or **\L** .
If the mapping file is changed, you need to send **SIGHUP** to any outstanding **tftpd** process.

## Security

The use of TFTP services does not require an account or password on the server system. Due to the lack of authentication information, **tftpd** will allow only publicly readable files (o+r) to be accessed, unless the **--permissive** option is specified. Files may be written only if they already exist and are publicly writable, unless the **--create** option is specified. Note that this extends the concept of ''public'' to include all users on all hosts that can be reached through the network; this may not be appropriate on all systems, and its implications should be considered before enabling TFTP service. Typically, some kind of firewall or packet-filter solution should be employed. If appropriately compiled (see the output of **in.tftpd --version** ) **tftpd** will query the **[hosts_access](https://linux.die.net/man/5/hosts_access)** (5) database for access control information. This may be slow; sites requiring maximum performance may want to compile without this option and rely on firewalling or kernel-based packet filters instead.

The server should be set to run as the user with the lowest possible privilege; please see the **--user** flag. It is probably a good idea to set up a specific user account for **tftpd** , rather than letting it run as "nobody", to guard against privilege leaks between applications.

Access to files can, and should, be restricted by invoking **tftpd** with a list of directories by including pathnames as server program arguments on the command line. In this case access is restricted to files whole names are prefixed by one of the given directories. If possible, it is recommended that the **--secure** flag is used to set up a chroot() environment for the server to run in once a connection has been set up.

Finally, the filename remapping ( **--mapfile** flag) support can be used to provide a limited amount of additional access control.

## Conforming To

RFC 1123, *Requirements for Internet Hosts - Application and Support* .  
RFC 1350, *The TFTP Protocol (revision 2)* .  
RFC 2347, *TFTP Option Extension* .  
RFC 2348, *TFTP Blocksize Option* .  
RFC 2349, *TFTP Timeout Interval and Transfer Size Options* .

## Author

This version of **tftpd** is maintained by H. Peter Anvin <[hpa@zytor.com](mailto:hpa@zytor.com)>. It was derived from, but has substantially diverged from, an OpenBSD source base, with added patches by Markus Gutschke and Gero Kulhman.

## See Also

**[tftp](https://linux.die.net/man/1/tftp)** (1), **[egrep](https://linux.die.net/man/1/egrep)** (1), **[umask](https://linux.die.net/man/2/umask)** (2), **[hosts_access](https://linux.die.net/man/5/hosts_access)** (5), **[regex](https://linux.die.net/man/7/regex)** (7), **inetd** (8).

## Referenced By

**[system-config-netboot](https://linux.die.net/man/8/system-config-netboot)** (8), **[tftpd_selinux](https://linux.die.net/man/8/tftpd_selinux)** (8)