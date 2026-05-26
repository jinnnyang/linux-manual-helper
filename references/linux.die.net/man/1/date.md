---
title: "date(1): print/set system date/time - Linux man page"
source: "https://linux.die.net/man/1/date"
---

# date(1) - Linux man page

## Name

date - print or set the system date and time

## Synopsis

**date** [ *OPTION* ]... [ *+FORMAT* ]  
**date** [ *-u|--utc|--universal* ] [ *MMDDhhmm* [[ *CC* ] *YY* ][ *.ss* ]]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cx1_-NY8Baov4LsrP0PEP1srRiAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp94JfwOv4M-qAMByANIqgTWAU_QGiorCHDn2VOSkfUQYXMgUY57Xt_RlT_7MCNJP9eyxYWVAOhMwlzNJWQ4xEqndExF4yrIlnz6MJ1sNE-2cK1Fikx5BJ0FDsyMzWpjzzSIdaLIYh5eNvZDSyxKhE4bIdmlypvRZWeJEbal4GC9Y6JdoXuh8Ksz7jIstGDSmpH3KXEbdXazdoHi5f5HY-YDOc9ViprfJjaRf0cZBq5FUCka5Rk3oB8sHDKH8mLaNLxv8c1PNlifPYk2zCSlLrF4ciONZkCGaP_1Znm9Yt9CKIsbLyTKJmrABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljJ4NTb5LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiT79jb5LCUAxXKJzQIHVZlFBHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE&num=1&cid=CAQS0gEABaugfWL4vul01rExlv5VvXxUIPhOT5t4H43DohCRsR9BuVLMrDtCxoGshYHpBQgYi1c2tB-O30SxJpfINZ768heVX40X-kpZqQ--KX-3pVwvHBfOkPM8uvzuIGdsAsHaXH_feMfRiFD-5piNg7xC8FQwpfS5KW1yPkhIn3VcFv7q60Jm7KsaYCPNck6I_-vm30_rgJFq-NgYJ3tdD6ZPfEd0RcEIRkNIstcglfjNh8FHNZFfvxuQ7jcFI2ghe5_dnQcyifoOBa-dwBlsgkidkGAYAQ&sig=AOD64_0HpYC7LRJALgiUCYV5GdINwpmENA&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE)[Open…  
一键  
部署…](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cx1_-NY8Baov4LsrP0PEP1srRiAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp94JfwOv4M-qAMByANIqgTWAU_QGiorCHDn2VOSkfUQYXMgUY57Xt_RlT_7MCNJP9eyxYWVAOhMwlzNJWQ4xEqndExF4yrIlnz6MJ1sNE-2cK1Fikx5BJ0FDsyMzWpjzzSIdaLIYh5eNvZDSyxKhE4bIdmlypvRZWeJEbal4GC9Y6JdoXuh8Ksz7jIstGDSmpH3KXEbdXazdoHi5f5HY-YDOc9ViprfJjaRf0cZBq5FUCka5Rk3oB8sHDKH8mLaNLxv8c1PNlifPYk2zCSlLrF4ciONZkCGaP_1Znm9Yt9CKIsbLyTKJmrABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljJ4NTb5LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiT79jb5LCUAxXKJzQIHVZlFBHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE&num=1&cid=CAQS0gEABaugfWL4vul01rExlv5VvXxUIPhOT5t4H43DohCRsR9BuVLMrDtCxoGshYHpBQgYi1c2tB-O30SxJpfINZ768heVX40X-kpZqQ--KX-3pVwvHBfOkPM8uvzuIGdsAsHaXH_feMfRiFD-5piNg7xC8FQwpfS5KW1yPkhIn3VcFv7q60Jm7KsaYCPNck6I_-vm30_rgJFq-NgYJ3tdD6ZPfEd0RcEIRkNIstcglfjNh8FHNZFfvxuQ7jcFI2ghe5_dnQcyifoOBa-dwBlsgkidkGAYAQ&sig=AOD64_0HpYC7LRJALgiUCYV5GdINwpmENA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cx1_-NY8Baov4LsrP0PEP1srRiAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp94JfwOv4M-qAMByANIqgTWAU_QGiorCHDn2VOSkfUQYXMgUY57Xt_RlT_7MCNJP9eyxYWVAOhMwlzNJWQ4xEqndExF4yrIlnz6MJ1sNE-2cK1Fikx5BJ0FDsyMzWpjzzSIdaLIYh5eNvZDSyxKhE4bIdmlypvRZWeJEbal4GC9Y6JdoXuh8Ksz7jIstGDSmpH3KXEbdXazdoHi5f5HY-YDOc9ViprfJjaRf0cZBq5FUCka5Rk3oB8sHDKH8mLaNLxv8c1PNlifPYk2zCSlLrF4ciONZkCGaP_1Znm9Yt9CKIsbLyTKJmrABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljJ4NTb5LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiT79jb5LCUAxXKJzQIHVZlFBHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE&num=1&cid=CAQS0gEABaugfWL4vul01rExlv5VvXxUIPhOT5t4H43DohCRsR9BuVLMrDtCxoGshYHpBQgYi1c2tB-O30SxJpfINZ768heVX40X-kpZqQ--KX-3pVwvHBfOkPM8uvzuIGdsAsHaXH_feMfRiFD-5piNg7xC8FQwpfS5KW1yPkhIn3VcFv7q60Jm7KsaYCPNck6I_-vm30_rgJFq-NgYJ3tdD6ZPfEd0RcEIRkNIstcglfjNh8FHNZFfvxuQ7jcFI2ghe5_dnQcyifoOBa-dwBlsgkidkGAYAQ&sig=AOD64_0HpYC7LRJALgiUCYV5GdINwpmENA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cx1_-NY8Baov4LsrP0PEP1srRiAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp94JfwOv4M-qAMByANIqgTWAU_QGiorCHDn2VOSkfUQYXMgUY57Xt_RlT_7MCNJP9eyxYWVAOhMwlzNJWQ4xEqndExF4yrIlnz6MJ1sNE-2cK1Fikx5BJ0FDsyMzWpjzzSIdaLIYh5eNvZDSyxKhE4bIdmlypvRZWeJEbal4GC9Y6JdoXuh8Ksz7jIstGDSmpH3KXEbdXazdoHi5f5HY-YDOc9ViprfJjaRf0cZBq5FUCka5Rk3oB8sHDKH8mLaNLxv8c1PNlifPYk2zCSlLrF4ciONZkCGaP_1Znm9Yt9CKIsbLyTKJmrABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljJ4NTb5LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiT79jb5LCUAxXKJzQIHVZlFBHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE&num=1&cid=CAQS0gEABaugfWL4vul01rExlv5VvXxUIPhOT5t4H43DohCRsR9BuVLMrDtCxoGshYHpBQgYi1c2tB-O30SxJpfINZ768heVX40X-kpZqQ--KX-3pVwvHBfOkPM8uvzuIGdsAsHaXH_feMfRiFD-5piNg7xC8FQwpfS5KW1yPkhIn3VcFv7q60Jm7KsaYCPNck6I_-vm30_rgJFq-NgYJ3tdD6ZPfEd0RcEIRkNIstcglfjNh8FHNZFfvxuQ7jcFI2ghe5_dnQcyifoOBa-dwBlsgkidkGAYAQ&sig=AOD64_0HpYC7LRJALgiUCYV5GdINwpmENA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE)[天翼云-安全  
隔离版  
OpenClaw部署  
服务,低至8.8元/  
月](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cx1_-NY8Baov4LsrP0PEP1srRiAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp94JfwOv4M-qAMByANIqgTWAU_QGiorCHDn2VOSkfUQYXMgUY57Xt_RlT_7MCNJP9eyxYWVAOhMwlzNJWQ4xEqndExF4yrIlnz6MJ1sNE-2cK1Fikx5BJ0FDsyMzWpjzzSIdaLIYh5eNvZDSyxKhE4bIdmlypvRZWeJEbal4GC9Y6JdoXuh8Ksz7jIstGDSmpH3KXEbdXazdoHi5f5HY-YDOc9ViprfJjaRf0cZBq5FUCka5Rk3oB8sHDKH8mLaNLxv8c1PNlifPYk2zCSlLrF4ciONZkCGaP_1Znm9Yt9CKIsbLyTKJmrABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljJ4NTb5LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiT79jb5LCUAxXKJzQIHVZlFBHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAD73QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE&num=1&cid=CAQS0gEABaugfWL4vul01rExlv5VvXxUIPhOT5t4H43DohCRsR9BuVLMrDtCxoGshYHpBQgYi1c2tB-O30SxJpfINZ768heVX40X-kpZqQ--KX-3pVwvHBfOkPM8uvzuIGdsAsHaXH_feMfRiFD-5piNg7xC8FQwpfS5KW1yPkhIn3VcFv7q60Jm7KsaYCPNck6I_-vm30_rgJFq-NgYJ3tdD6ZPfEd0RcEIRkNIstcglfjNh8FHNZFfvxuQ7jcFI2ghe5_dnQcyifoOBa-dwBlsgkidkGAYAQ&sig=AOD64_0HpYC7LRJALgiUCYV5GdINwpmENA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy-bY2-SwlAMVyic0CB1WZRQREAEYASAAEgLUZvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWUV2-xB2FccwGBxLVuAwebmnoA_z05KN8j0CRaagkzabJCsZW5RqT4cgsPG8CwAmbGPGtZcswzFd0n5YlnndTtU67TSjGNNoe7pyyzjaghQhSm7BVeWMUK6-zj0oKOLSKbI3KmR3Az9uws3o5Pgc3krUL9xm2j59i_MVGeAF9s9IJc3vAs0RuiAf7B7I3V3BWUo7DaogevxVHncxHyEVCLlvya9fH_sOFDNy-JPkrN68hUHDGiiqIQOJS6yhoEPmgRrRTEiJFyd1jIOQB74BGiVUB4AM3hX-CJi7__jMFH2RZL7LYoPOixmwbCPgqgS37noYOlNJldEOj_kmZMCNJUAHid8vwkIlePoR9LLncDBwEJ_1B3L3DujjqzneeftAFY6Y5hK6xEvo3m1TanG77kJuyD4wHrGijXPKYiy1WZyFVjO2M5OqlmIaxoOBrF3xxjo896GrHDaEhShrFvjxFNcS5OFaw_nTyIQ6YmUT04I8gcQZSACwp48H4LpcYornsAOeCPWkbsc10xDXTeCpiHz4gaS3lGURVTzY-h3B8QRLmVHWCx77T9gsdEFZZgBhc4XN_cPmBFYCHpBuHV25qfBxyVW12VU4WjefAx_siu9zqCrOA627_YHE318_oogzmTxJCSQ04WPhNcAmmq49bSkKl5e0-E-sdr5eI30PCVGY5oPZdekVa6zs6n_f6UvAjOSSfWO0WDr-RK49UQNlwSUD2-s8p0Lpe0LpkQhkREdqLX-FT0WCr_rwtUW4noANNraKj__mCvHblKoRPZswkZkPivy-_CklL-H01u8UEL-Iyo0eQiDz2jZfNp_ZmoE53FRZeFWrPAi43hIRMUlodp4avb0p8ESgNqgu98zSdjI-A2EW9gnDpVDfWgrr6VFPBs6i24da4pGfoBZoBler5N44Mr4lQ-BG1mHlzIKk9mJyd3P7Z1FnYpAyj2kLTbfBt9XgQjK59phvTYPfmNJcoPuWsovUm1OQDISEys29BQMQSZdk3uTnF2l6yv51NbCyPE5s1lnNKLXhMMJmYjL79OpnSWsUmkvFlZmp1T4w5p7hsZ6pkEVtYa8EoCp0da5FGVONuxrwIHzrzRX3wG5XPUPKcShloCgfVPMhxHFa5A7d7MXrv3TLW7Oi1zhob-2Qi8BYDtc8xlikSPfJFHUZWDf_ge3nQPoM1wcLHMRJeimy2ZoFMK3HvdNjcf8m_-Xc0ZM4xC3oaV_WbSbIUi7MFXVzO2Tp-9uK0Bb9lDK7Gn8sNV8dTRdiYx64PGHiYskLoMzxb-5IvACVaRxgz14U6IE68MC33yepyZ1m8VO_70Yqxm4vDV0Y77k0JFbsJngjto9mPLj641tCEHiULoGONdKOmTfj17XKrB1QhzZub4CdIsP8oMD4WHywoXjMJ4rcTILF7vWH9c2Qij5mUnkvobpV6eSTqRb59B0YRs953xowR6EKEM48bYhRNx8hvcdjS-ZQwdsKFX4f1NyTXKR9pzi-TmU02PdJ3p5NaE2tz1MDC4vObGFJRGMpgg00sgHsXoYlpQYQALsHzJRaFNRnG4rPLyWdFl5MutOANi5E38dk_0fWcmHXgEZXU4coqIpoTHc6e4nGVU8qTZaPes79Lc3jyL8tVurW4P6ziiwVkD16XqhWfxfwhI2tLZ6lcDq6x2DNq4W0vY6ffiFHJNjJ3PhLTC9uGN5G376YVAhGSdq9nb0YXRnuXezXZkzpgGxo7UE1p51Gmr6r8NXfWN9TW4NedNHANpUbu_FrFVSx0dWmOPz8Qqd_FTVX8cNN2lRzaazxncWcqCmjsvdBPtWr5_w01oevEkxPwV-i2ftgh6TAfbrAHrvIyMqhrZJe2fJbI3DI1sBdFeYVOZfvbCDsqNt0aKXRS8is1VTuG38t3SmKIO0F3cKwrpKmegiIMSbbo2CuoS79k8_fpvw1B06TvZbteh_VScTO8J4nGpJXgBq9jUJGTHyQqg-RmwGG-3yJsoW5cpa2gZpPPzHcVYI6oIHIlHRb7bg8aq2u-MkeoUp51Fo8nUZobByKVa5KbOeoeSfC8Mxf5Q_d3Nv2OBXyWcGgGHMD8ZwFGkuGWYexx47brWlPHjU3sY0H37a4U-p_X1BS4nsF0LXXVxCSH3QbfmjOVXTJzyyk5C_8vuPwQhOqQOZqj1soJJimEz_m5psd_QQvmNOinQ_NGqE7OsJoHvjG2bKs640Z7AGmDlF4sjUzaODnidZkL_qDdc35TmFt8rStJ221m-Lbyej8XZdh62yH7S9MLfNHQQHDp7qR-i_Mhyz4sEmlpkZ6ggxmEhwnyxz-vjmTzJMG5GggiscBjdc7A7PIboCIrwb2p_UD8S6S0r4w6MbVr2v86ppXuX21WrFiZMaeI8BNtkWm-g0MgG5TY4pofsXYU&opi=122715837)

Display the current time in the given FORMAT, or set the system date.

**-d** , **--date** = *STRING*
: display time described by STRING, not 'now'

**-f** , **--file** = *DATEFILE*
: like **--date** once for each line of DATEFILE

**-r** , **--reference** = *FILE*
: display the last modification time of FILE

**-R** , **--rfc-2822**
: output date and time in RFC 2822 format. Example: Mon, 07 Aug 2006 12:34:56 **-0600**

**--rfc-3339** = *TIMESPEC*
: output date and time in RFC 3339 format. TIMESPEC='date', 'seconds', or 'ns' for date and time to the indicated precision. Date and time components are separated by a single space: 2006-08-07 12:34:56-06:00

**-s** , **--set** = *STRING*
: set time described by STRING

**-u** , **--utc** , **--universal**
: print or set Coordinated Universal Time

**--help**
: display this help and exit

**--version**
: output version information and exit

FORMAT controls the output. Interpreted sequences are:

%%
: a literal %

%a
: locale's abbreviated weekday name (e.g., Sun)

%A
: locale's full weekday name (e.g., Sunday)

%b
: locale's abbreviated month name (e.g., Jan)

%B
: locale's full month name (e.g., January)

%c
: locale's date and time (e.g., Thu Mar 3 23:05:25 2005)

%C
: century; like %Y, except omit last two digits (e.g., 20)

%d
: day of month (e.g, 01)

%D
: date; same as %m/%d/%y

%e
: day of month, space padded; same as %_d

%F
: full date; same as %Y-%m-%d

%g
: last two digits of year of ISO week number (see %G)

%G
: year of ISO week number (see %V); normally useful only with %V

%h
: same as %b

%H
: hour (00..23)

%I
: hour (01..12)

%j
: day of year (001..366)

%k
: hour ( 0..23)

%l
: hour ( 1..12)

%m
: month (01..12)

%M
: minute (00..59)

%n
: a newline

%N
: nanoseconds (000000000..999999999)

%p
: locale's equivalent of either AM or PM; blank if not known

%P
: like %p, but lower case

%r
: locale's 12-hour clock time (e.g., 11:11:04 PM)

%R
: 24-hour hour and minute; same as %H:%M

%s
: seconds since 1970-01-01 00:00:00 UTC

%S
: second (00..60)

%t
: a tab

%T
: time; same as %H:%M:%S

%u
: day of week (1..7); 1 is Monday

%U
: week number of year, with Sunday as first day of week (00..53)

%V
: ISO week number, with Monday as first day of week (01..53)

%w
: day of week (0..6); 0 is Sunday

%W
: week number of year, with Monday as first day of week (00..53)

%x
: locale's date representation (e.g., 12/31/99)

%X
: locale's time representation (e.g., 23:13:48)

%y
: last two digits of year (00..99)

%Y
: year

%z
: +hhmm numeric timezone (e.g., **-0400** )

%:z
: +hh:mm numeric timezone (e.g., **-04** :00)

%::z
: +hh:mm:ss numeric time zone (e.g., **-04** :00:00)

%:::z
: numeric time zone with : to necessary precision (e.g., **-04** , +05:30)

%Z
: alphabetic time zone abbreviation (e.g., EDT)

By default, date pads numeric fields with zeroes. The following optional flags may follow '%':

-
: (hyphen) do not pad the field

_
: 
  (underscore) pad with spaces
  
  - (zero) pad with zeros

^
: use upper case if possible

#
: use opposite case if possible

After any flags comes an optional field width, as a decimal number; then an optional modifier, which is either E to use the locale's alternate representations if available, or O to use the locale's alternate numeric symbols if available.

## Date String

The --date=STRING is a mostly free format human readable date string such as "Sun, 29 Feb 2004 16:21:42 -0800" or "2004-02-29 16:21:42" or even "next Thursday". A date string may contain items indicating calendar date, time of day, time zone, day of week, relative time, relative date, and numbers. An empty string indicates the beginning of the day. The date string format is more complex than is easily documented here but is fully described in the info documentation.

## Environment

TZ
: Specifies the timezone, unless overridden by command line parameters. If neither is specified, the setting from /etc/localtime is used.

## Author

Written by David MacKenzie.

## Reporting Bugs

Report date bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report date translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **date** is maintained as a Texinfo manual. If the **info** and **date** programs are properly installed at your site, the command

**info coreutils aqdate invocationaq**

should give you access to the complete manual.

## Referenced By

**[alevt-date](https://linux.die.net/man/1/alevt-date)** (1), **[awk](https://linux.die.net/man/1/awk)** (1), **[clock_gettime](https://linux.die.net/man/2/clock_gettime)** (2), **[clock_gettime](https://linux.die.net/man/3/clock_gettime)** (3), **[co](https://linux.die.net/man/1/co)** (1), **[cronolog](https://linux.die.net/man/1/cronolog)** (1), **[cronosplit](https://linux.die.net/man/1/cronosplit)** (1), **[csh](https://linux.die.net/man/1/csh)** (1), **[dbmail-export](https://linux.die.net/man/8/dbmail-export)** (8), **[ddate](https://linux.die.net/man/1/ddate)** (1), **[difftime](https://linux.die.net/man/3/difftime)** (3), **[exiftime](https://linux.die.net/man/1/exiftime)** (1), **[faxcron](https://linux.die.net/man/8/faxcron)** (8), **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2), **[gltext](https://linux.die.net/man/6/gltext)** (6), **[gphoto2](https://linux.die.net/man/1/gphoto2)** (1), **[hwclock](https://linux.die.net/man/8/hwclock)** (8), **[i3status](https://linux.die.net/man/1/i3status)** (1), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[localtime](https://linux.die.net/man/3/localtime)** (3), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[parsedate](https://linux.die.net/man/3/parsedate)** (3), **[perlfaq8](https://linux.die.net/man/1/perlfaq8)** (1), **[pmdashping](https://linux.die.net/man/1/pmdashping)** (1), **[pmdate](https://linux.die.net/man/1/pmdate)** (1), **[rdup-snap](https://linux.die.net/man/1/rdup-snap)** (1), **[rdup-snap](https://linux.die.net/man/8/rdup-snap)** (8), **[recvstats](https://linux.die.net/man/8/recvstats)** (8), **[rtc](https://linux.die.net/man/4/rtc)** (4), **[rtcwake](https://linux.die.net/man/8/rtcwake)** (8), **[run](https://linux.die.net/man/1/run)** (1), **[sec](https://linux.die.net/man/1/sec)** (1), **[sge_types](https://linux.die.net/man/1/sge_types)** (1), **[srec_examples](https://linux.die.net/man/1/srec_examples)** (1), **[stime](https://linux.die.net/man/2/stime)** (2), **[strftime](https://linux.die.net/man/3/strftime)** (3), **[tcpslice](https://linux.die.net/man/8/tcpslice)** (8), **[time](https://linux.die.net/man/2/time)** (2), **[time](https://linux.die.net/man/7/time)** (7), **[tuxpaint-import](https://linux.die.net/man/1/tuxpaint-import)** (1), **[tzset](https://linux.die.net/man/3/tzset)** (3), **[utmp](https://linux.die.net/man/5/utmp)** (5), **[vfs_readonly](https://linux.die.net/man/8/vfs_readonly)** (8), **[vfs_shadow_copy](https://linux.die.net/man/8/vfs_shadow_copy)** (8), **[vfs_shadow_copy2](https://linux.die.net/man/8/vfs_shadow_copy2)** (8), **[vnstat.conf](https://linux.die.net/man/5/vnstat.conf)** (5), **[webcam](https://linux.die.net/man/1/webcam)** (1), **[xferfaxstats](https://linux.die.net/man/8/xferfaxstats)** (8), **[yest](https://linux.die.net/man/1/yest)** (1), **[zpool](https://linux.die.net/man/8/zpool)** (8)