---
title: installsieve(1) - Linux man page
source: "https://linux.die.net/man/1/installsieve"
---

# installsieve(1) - Linux man page

*

## Name

installsieve - user utility for managing sieve scripts

## Synopsis

**installsieve**

## Description

*installsieve* is a utility that allows users to manage their sieve scripts kept on the server.

## Options

*-v* <name> View script with the given name. The script if retrieved sucessfully is output to standard output.

*-l* List all of the scripts currently on the server. If one of the scripts is active a arrow is printed indicating that it is the active script.

*-p* <port> Port to connect to. If left off this defaults to "sieve" as defined in /etc/services.

*-i* <file> Install a file onto the server. If a script with the same name already exists on the server it is overwritten. Upon sucessfully putting the script on the server the script is set active. If <file> has the extension .script it is chopped when put on the server since sieve names may not contain a '.'.

*-a* <name> Set <name> as the active script. The list of available names can be obtained from the '-l' option..

*-d* <name> Delete the sieve script on the server with <name>.

*-m* <mechanism> Force installsieve to use <mechanism> for authentication. If not specified the strongest authentication mechanism is chosen.

*-g* <name> Get the sieve script with <name> and save it to disk with a ".script" extension. If a file with that name already exists it is overwritten.

*-u* <user> Userid/Authname to use for authentication; by default, the current user.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUaYLCyTPu4D40ZNs9o59pJrwFMkvdjSioZHXfZOs7K6_a6IDvZg5viOSYhlb0Pq36x6PfdJXBOVFcvFhRuX276_TKVPJ4pKEp6dtc2bc4TdhedE3AuJZyII7UTDFDiaVm3SCah-MuX9FjqQZ337D6RUtCYIpuN5KquS3Ce1gcAzdbLWpNm3uf-O3w4ItHAg91ccbCSN3UApOtN71RvXHD1o51emW0vCP6MB92RRfn-G-ESBMiUsTcfalzp5ssb8xvOpDGuxKoz3xomZz9Irw1jIgkyevybiC6va8pfUNgNiVWjvxDIJN50uayERhvVHVNs7SLRNnHjVRTisR9Ts_IuYBGZMnvE5aqN8JSajTy_AXy7vHCQpnkb0u4GjHovp9paH6fWZXG51kL4wdr-bALhIgS2-fNLrotXz7LgqjPIfNFL-cs2Y2GNWUcQ8V6m_v5tAVesw-xbkyQU_CLLLMAnwkhEbFeniv4YYdUI2-YUcZb_Ii23V7LyVgNaHpzeeWOXdoA5QTETeHpkGMvf3-9Ap_BXX6i7qI81Z5e5NVyZRT5wFs95efGtvrFUb4E_U0_VVL1LfEPQ3ZJ_MNyeh-HHMRcowF0y7DII3feEQucwsDNgUw6LaLo1DqJY_WDu9h_mFD8PutZmmxFVzMq2Y-p3UYhOFCQUnuqYF30HJ9kmlJm6Qe9uqyd4-XZUmOcjKDc5iMigxs_IzWAg4Cmod-hzlJZdsVvV_4gRCYPlSFgBAEb32UtgmPUJBXb_NkpyBOorlHVT3wddgkr2kyUMEPoSDv-Ri7fZ75Qtsd8W_GSfCyw1Ogc6gGOHOmcmm6MbpfOWx7A_LVWMEqhqklfEvHyCVV_DCSWZ80z4yXK-wujTzc3rEQx-yqvqgbzq0KUWsinpYPakUEIpZJ8eGH77oAl1_Adi1l46w8jBgVBZvpJXnzy8j31kAxVvReZrK0miga_wnk0LpP4YKXUbGT5TebXlIjOFbS-num8ep_OFnCV7YH9ocyfzR7jbsSw-Ed2LzDqDtvPCMc5vNnPfHzKx82wh9JEVX30uBLlowivuzHS2gsQ8oBGF97cjKgWfyPUFsrknIN1yN0QcnCNFCLqOs79IiTFP5AhqzjmdQoBpZkZ46P1jcTgayAqNR4QlRrJBMh0YsCjO3EH-w_MLgsf3MAyFxe04lmYAq4-av3Nq_CPrgY_j1pfImHdzi3ftUPbDWN2MKuVHtRGql0dX19g1YAJV-6k4vE7R_TYCstz7D6eGNkA1ziqoOpKcHRUkX9UUjILeSlXhObOLRhH68mpfmjwO2YsBbTjUTQDR9t19n6pmw1D_bWRND-95EW14vQu3PIVxaBz6ifPz23f47v9u8Ej0jR5ScL717-rRvweCn6c2EJxnMRQMy2so1800XhNjSFEjJV18azabppPxa3Df4v1Zil_wWiNyKEXtQLpuG7UKxOuSthMh17ce9voUPCvPBsxpiERSk71_XQ7aCAnGSUUlG7DucSfSO7j3qaruQjxMY-u-yg0DOjJyBLPt6fX8A5pgXr3BTA_h4ATMSlfK25sASw6HGyDWOzhspaVnDCCaiQnjHKTRHAIxkE9g2Pc-0DZjcnG8XyZtLLdOSmpd4ECcmfKCq3dzP5Rz6wISoAnDg2qwH14qxuy8L0rxZLQgRuq3X4qj85KAMMQA7riHJ6ftg8hNX1b5VdB-tB29UO4wncsXzK6qEjuGt0n3d4WTAjMam-Bg0DcQL_BxG4FOCEneqA-VVLgXHzCXhihaOb5Pg6ZvXWA_CxpFMESdBiqwvHGtz5nzPzVNT6bHSh09IhtZTo427z1FcMSUCr7UtIlJ-iyD3zZMFDAV9d4GllKQpOdAZEXsJ2FKxdr_jMWlMwHu4r_XwW9Qdbi6FJLzKsPlVlvV6mfqXWPdIg3Se0-rmHT_iASBNeNEHUmH40vaQ8wZZhx2uw9K9YBtM3kCzeGgddHbBW9IeJTncxIBNAS6mKIDTmQdYma4_hjpVlwv03ixzCAf_YlK9Pjo4w4dDnMdg_qV3gFpVUsch2ZDNsLnay_fCLFn5S94IGqa8nNi9jxJbeYzov1YX2FXONnyg4G-ET_BD2MsdDms8D4_riYR5KfiaFloX52jV15LHC_qBkRXPfJfqFYJ9e_u1bm-RNQ6KgY6IUlhAXRpmIYiJa0GyBel2TrXXQ7gajngqw3_07SuxI83Jq7fU2Lo74Fv6HHsBTCbKjfj8INMI0R-6PYKz_Zp3rXjPmoTTZCTsAthpqMYrTCQaVd4XIzCN0Cdh51qbWvVfD7XVrGaaPrD55NrZ5PUVNcbe365MD4DgimWaWO6zxXWNGowMmUU0TWuuSQ8qtvFoqjNgcKig9Ms48Xn5F7n5fjCyai8BVm3r9I-bhLemR9Z3dtiy8L3BI5UYnX9cGZOJIff586_QRzORm3HSSw8A0m7mh3HpP84nhHhspKcK3mxaw-yCqcKJv9q1cNxSrXrVNlg5ZFvGh2kc_NlPoUmCUeLLTCmtBWn7WWIDImfrL98WCyreumSqjRTrRM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTDh4g1LDBhiYwLJi02k5MVuuzdkako5CuXIizYyLlf4rRAcDMogo2rlB13o-f7HbPSXXxeDM9zO_VqPtrEEu6GpBVWqA)