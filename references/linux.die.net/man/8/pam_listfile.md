---
title: pam_listfile(8) - Linux man page
source: "https://linux.die.net/man/8/pam_listfile"
---

# pam_listfile(8) - Linux man page

## Name

pam_listfile - deny or allow services based on an arbitrary file

## Synopsis

**pam_listfile.so** item=[tty|user|rhost|ruser|group|shell] sense=[allow|deny] file= */path/filename* onerr=[succeed|fail] [apply=[ *user* | *@group* ]] [quiet]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVInxFJoCaumbDoiw5t0P8LL6-A3SqLOEhwGcrPSMoxXlp5388gIQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTcAU_QghzzII5FH6B7gu3WFW5H01MYTV3s5erk5toXHKoA0zNAsVCP-JMwoCSQnnMDp9RqsN3mlk5T0STSKdCHDosEh8av04mwtHV-b9W6arjWu-1rlIwImd5nkqePzGH9pIM6AD430Hm3hE4Y1g12JaLfxK3LC9v2o0PhqiT-0RDJOvBNdK3FU4bYWf62Q5ufZVv85P0olZW_sk3QaA8Ul-_mkvoUal7T174u5TD4_a0a_-jrfR93mTnIhYLcIG9nu9Ory91i9Gu9AIXgO5K_cwvD-xQiFqKE7CYdHIHABOGLoMzLBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliVzLqc47KUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwiL_ryc47KUAxUImLkFHXCZHt_wDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAATyQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6fW8nOOylAMVCJi5BR1wmR7fEAEYASAAEgK9rfD_BwE&num=1&cid=CAQS0gEABaugfV_vuHNOchwrcOmIlcHIR3_vj1aXgsUb4M0VnxgproHwz9QvKkYS1EkSFcrpXyw6qFrYvU9-Y_9XEQqWts8g2XbHzSINkn3mIb9Gcnlrwz9CpC9RX-p81AlSQqg-m4liNNyflIXiGBIv6wGyWs1pwQOV6BC6Pvsbbv9DLajLFmNiHDFx7T7MRYfl9jzDXRH1nZUULucqOXsDA_LBR27HaTfAbQcex39FBgZycqSSTQiliDIO-Qp3woC3YlEM9VHxApSz6FrNLS-AA3gQEJoYAQ&sig=AOD64_2L7GlGiiSazeoS4T8Abkt1xBhHlQ&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D192091260385%26utm_campaign%3D23535535876%26utm_content%3D805209126155%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMI6fW8nOOylAMVCJi5BR1wmR7fEAEYASAAEgK9rfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXUyY1HUr8-jkKpor4DC7yT1lfJBXMApWBTXDdZM6I7GqZpfxxxrJ9Yhe2H0IrBzu-fE_h9qJovswsn2Sk8CeX253B0S3wJYlb-iYDBEkhJ1XCdmAQPN5EaNro0JJQzxtaQfZare0T2JrtAhhj0nq_GgsIb79kjPe_BLDr6T8TwcsMxzCnmdBTcL0_FFr7Qve9tvKD1JXnjS0-DdHYFXEH4SU0xWSu4sjlfFxPqqY2EYysyWJsx-AyoLKoXzMUuZWl3v4OqT3t1nrfrQYuRzUCVmF-MmJ8i5sKmKf0cF9vmS0t_gQN6mQy48nqvsySGEBrMplECwe9Jt-H3Tu8wH6BhMsP5hWRCl1M77KuyvjchPteGsK8VdA3SlP3Vsq7V-n7kk1nux6bdVf7GYm3WqsIHU1nGUxhNJRaNgyHMniElwAhma93fcoL7MnI-XmRONFoW5c6jAuRcZL9sWDa1kiAhy_kFzSFdSKINaGWcPbg0P_YW3zQGg0WqUTYPWmyADOYjLhGs9QaN664diBH7hvH61-VCwfQr5gzqilaNNxvT3u3cGHyejSIt1ZrHEueBqhJPyKAqGZvnXhUmP55H2xgOuSbRMrdqiM-LDTP7YTZ4UkYrGH39ooyzfqff06KFhptUHB0-ZvUQRDhvDn_Y3BFutXfazEIpqVEr0O9Ggxz9aaj6vtKMXhOxWOP_itY1_86KRzJaVQA5nkz5GgmBfjsP9IIPQAFNXqg0UqQwUH2oWcMBgV8_vyPR0herLwrIxQiJsqyKinMUEUOgkQMatBYFhHaMpjPWNqH0PXlLCPxxpCxPGdR2L_MfsEiJ2fI5_-gEiskGgESVFlXHyYrQyRtcQl47lERNr0c4zP5O2_PM-_C9Cv9IsDtpFjFVuT0A113uoCcwlD3w-f2yB-HZSBlgteY2p3PN17cVyIOO2MFzLBYsbpqmlhAo5y5Z9ZcaKhuMsq69JbgMNIuFGVobOytC3_ORkCNzOFJFVPi6baavwtOFjUnVcDtcENCGYRPz8ITFEmVqvgvotWW-05PL_YD3GtQUXxsCe9GcaJjv9csm4-VoOxyT_N20RDpPJEl9xQ27WpUM3cgTD9T7nj4XV9lJefTIHuuOaKzQffj4n9TrjUhnzfa4DcLV8SBsczGrKPyU4Yzs0agHKeKTyhCE5J-ykufKh_3jxTS3P10rM4Eu6SW_FEa1dhmlgk_51vlnL-Fxiu68W6Oz-D-vS21C480LHMybNJyojjebLwOwByxoodk8vbBGtabxtn5iWpBrFcF-XRLV20fJJYDvStl4awOuwsPYhCzrDeTPY56KSmWD9d7tgmohhQXtHMO8Bih5a7G9YqU0FmL3NzBCT66VJzgvq75o--jNnDSsmAHEy-4llVLCYUWpyfXA7L6cONLBpliV1AEViL9IqtN7q2crqHUzsOLIkSmqtaV5KYLd15MO7Dj7-yxQkOsYMBFUQaWHTRhSW_OsaH6nol30i6J5Dx5So7JLm3el43gICRCd6fiEuOcCHl7Qr_nQpbR3pj9ZtiYu3Ut-GZfV6M_Z2OChi3-E6RTOnFRBp9pJR7jG4TQ-a2Gl3_P_LM3Z8v7C9lpgFJrAPPibE6FHSMI9QbTZeEo6laUU1eb4iUAYhrtI9EzmhjRsJlqYBGwkZ-rsgYVs0qT41RMTbT_WyDFnxUANpr25vZpMgPPM5U056oPw8YO8AMsonN35ysq6gwpCOxWsFZ_maFHtSaaswvu51IWR2-aRjKmN5YxOgR6cjdlAN9rLLh4OvUaQnsMZrLvsx7rJeFVAmuCAnAfllbIdMaRMI0ncr3Y7vYaTgHcStgC3MII1arr6J-WXwnrJ8FlIpJ_3sgbGl2Rk9Vg3ckF9LhJH6pH6Po-NWBimnWG5C_qo9aBILKYOB6Fq9Jsun6km62YBLppC6Ke6w-46XbTQWbtu0VKgb-lKaN-d77bXKsTqvwjV22JYGFt7uNz8Fq9n5ROMioFE5QLV5fwzlkgkUwmqowj5YpTJRgSUlQ74k5EXJYtvivvFqNDVNfZgIAFxJnVmIK5_wMk-fIaneTLDjQNm0n6Xc0ntbac_7par2YBaBidqyHWPKPh2pLXqcrYYX_7zGKDp7gtzFtuOaPMYIPVr9iFUqO6r8ZcGpMhRF_6LXoJdn3vfhH0HYPmpQqqvATw5rF1l4A8kt1XBZRafq-9c5cEAbTq9_srTb4P8dKoWNbUfw-FIU1mPrp3k8dEYYpSAZWKRNJ9wOv6DDjrfZAdBmIVJrmp5vU2-qpF-wUe84HjTqASEjC_iAyHtPOmsDbfyOejWOyIg52SBvpTaJ_XHQWqCYW56VX8uhas_82dyfYaZnQMxqIzVM3oSQlE8qlf7AmpYKHb4Np_9SHre9Zl3fE0Say8&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQG-R_KgvwPxaXfyJm1_h42dgrydN1r4y1LGqEkJlw7fzuT96cM8V8rYwNejBbBMckB3pjXBHMD-dR_S5SmWzeudptLOA)

pam_listfile is a PAM module which provides a way to deny or allow services based on an arbitrary file.

The module gets the **item** of the type specified -- *user* specifies the username, *PAM_USER* ; tty specifies the name of the terminal over which the request has been made, *PAM_TTY* ; rhost specifies the name of the remote host (if any) from which the request was made, *PAM_RHOST* ; and ruser specifies the name of the remote user (if available) who made the request, *PAM_RUSER* -- and looks for an instance of that item in the **file=** *filename* . filename contains one line per item listed. If the item is found, then if **sense=** *allow* , *PAM_SUCCESS* is returned, causing the authorization request to succeed; else if **sense=** *deny* , *PAM_AUTH_ERR* is returned, causing the authorization request to fail.

If an error is encountered (for instance, if filename does not exist, or a poorly-constructed argument is encountered), then if *onerr=succeed* , *PAM_SUCCESS* is returned, otherwise if *onerr=fail* , *PAM_AUTH_ERR* or *PAM_SERVICE_ERR* (as appropriate) will be returned.

An additional argument, **apply=** , can be used to restrict the application of the above to a specific user ( **apply=** *username* ) or a given group ( **apply=** *@groupname* ). This added restriction is only meaningful when used with the *tty* , *rhost* and *shell* items.

Besides this last one, all arguments should be specified; do not count on any default behavior.

No credentials are awarded by this module.

## Options

**item=[tty|user|rhost|ruser|group|shell]**

: What is listed in the file and should be checked for.

**sense=[allow|deny]**
: Action to take if found in file, if the item is NOT found in the file, then the opposite action is requested.

**file=** */path/filename*
: File containing one item per line. The file needs to be a plain file and not world writable.

**onerr=[succeed|fail]**
: What to do if something weird happens like being unable to open the file.

**apply=[** *user* **|** *@group* **]**
: Restrict the user class for which the restriction apply. Note that with **item=[user|ruser|group]** this does not make sense, but for **item=[tty|rhost|shell]** it have a meaning.

**quiet**
: Do not treat service refusals or missing list files as errors that need to be logged.

## Module Types Provided

All module types ( **auth** , **account** , **password** and **session** ) are provided.

## Return Values

PAM_AUTH_ERR

: Authentication failure.

PAM_BUF_ERR
: Memory buffer error.

PAM_IGNORE
: The rule does not apply to the **apply** option.

PAM_SERVICE_ERR
: Error in service module.

PAM_SUCCESS
: Success.

## Examples

Classic 'ftpusers' authentication can be implemented with this entry in /etc/pam.d/ftpd:

: 
  ```
  #
  # deny ftp-access to users listed in the /etc/ftpusers file
  #
  auth    required       pam_listfile.so \
          onerr=succeed item=user sense=deny file=/etc/ftpusers
  ```

Note, users listed in /etc/ftpusers file are (counterintuitively) *not* allowed access to the ftp service.

To allow login access only for certain users, you can use a /etc/pam.d/login entry like this:
: 
  ```
  #
  # permit login to users listed in /etc/loginusers
  #
  auth    required       pam_listfile.so \
          onerr=fail item=user sense=allow file=/etc/loginusers
  ```

For this example to work, all users who are allowed to use the login service should be listed in the file /etc/loginusers. Unless you are explicitly trying to lock out root, make sure that when you do this, you leave a way for root to log in, either by listing root in /etc/loginusers, or by listing a user who is able to *su* to the root account.

## See Also

**[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

pam_listfile was written by Michael K. Johnson <[johnsonm@redhat.com](mailto:johnsonm@redhat.com)> and Elliot Lee <[sopwith@cuc.edu](mailto:sopwith@cuc.edu)>.