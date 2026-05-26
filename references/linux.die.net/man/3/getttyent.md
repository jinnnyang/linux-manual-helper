---
title: "getttyent(3): ttys file entry - Linux man page"
source: "https://linux.die.net/man/3/getttyent"
---

# getttyent(3) - Linux man page

## Name

getttyent, getttynam, setttyent, endttyent - get ttys file entry

## Synopsis

**#include <[ttyent.h](https://linux.die.net/include/ttyent.h)>**

**struct ttyent *getttyent(void);**

**struct ttyent *getttynam(const char *** *name* **);**

**int setttyent(void);**

**int endttyent(void);**

## Description

These functions provide an interface to the file **_PATH_TTYS** (e.g., */etc/ttys* ).

The function **setttyent** () opens the file or rewinds it if already open.

The function **endttyent** () closes the file.

The function **getttynam** () searches for a given terminal name in the file. It returns a pointer to a *ttyent* structure (description below).

The function **getttyent** () opens the file **_PATH_TTYS** (if necessary) and returns the first entry. If the file is already open, the next entry. The *ttyent* structure has the form:

: 
  ```
  struct ttyent {
      char *ty_name;     /* terminal device name */
      char *ty_getty;    /* command to execute, usually getty */
      char *ty_type;     /* terminal type for termcap */
      int   ty_status;   /* status flags */
      char *ty_window;   /* command to start up window manager */
      char *ty_comment;  /* comment field */
  };
  ```

*ty_status* can be:

```
#define TTY_ON     0x01  /* enable logins (start ty_getty program) */
#define TTY_SECURE 0x02  /* allow UID 0 to login */
```

## Conforming To

Not in POSIX.1-2001. Present on the BSDs, and perhaps other systems.

## Notes

Under Linux the file */etc/ttys* , and the functions described above, are not used.

## See Also

**[ttyname](https://linux.die.net/man/3/ttyname)** (3), **[ttyslot](https://linux.die.net/man/3/ttyslot)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=e08ba5d6491d7df7a58bdf65b4e942f1&acid=35131&data=5_8YtEevAPpGyZCEUML-gr71VI-7av61nGbON0UTVugQRm28c51_RWs0MUrSMOCX6QcqShU09W6GvXvHfWWcqeARDrv8KKJfLMHRTfq5pTvY6W_ZoPFxlur3xlQE2e8zMRa1WI1_AqdhBrQqhBZLi4c17G0Cm5_1X6yKqL95GPBq4bxG5J0MT2AlCfx40_eGkr1mPQdvlHgdbd34R3jGMxkeLJIliGSRdM6z0dAcxQWkYBpxZTsPaVj9nJkmy9j0yatHH4BiUNRSLXMBAIF6dfiXKt1Qrp-cOkxeaaqdpO04-Os3yCiJSbre9vRcISGqeFqS6DML0N_DvRf6acSpp7WDMB1VD9oSzPoTKZcA0AB1dQ42_ndy1ZGNQ6l2vvVsXUB9JjnnpymYaqehIV2eK_3zJ77HetQw9l6TMRaRG_k_9E2RoV-bFi0PnZowpjZAAuqqntLWv-fprE-heuca4TBPMR7MivnC5UGqSy6iOMGczh8_tt1qOAF6Y_KM5PGRkBqo7on2NGF7CAuxgjaGyBT1xIS61-sdK9l_z1tal3xIF2odjO7F5H4TkB5YxrY9y3G0QnNjyalj5EwvcSGPHcNhDtIaxej1TEdeAsuGnJI8XuFYXVAtujEr8m97edkrMC_6XhHPwmZZRHDocRZmNNbXVZKm4jrKsmZ8_4Z3-RChfSZV9k53QREOHQBZZ4GUHVK0NaseT6EzAyrXZovC8Ps4pLD3JBpJXeFm4jjh5tcvc2dII4Ga_bRIG9UHvKqSzsXUonDa_NCsrR4S_fB5kffCSF3Rww09exJX212_a9XFAw832ekDSiZcqzglD1dxPFQS5jkJEaglCgye5IY9fy_tUWyN_HR6rMhTk2v2kqWpZLHAgiRbgQCTk7XTHM8e3a5oXLakIULrtUuPb1OI33AB637ePK6f01quS0pAjhVaiIgxwDfkn3_bL54smcfUzcmTNf_FVE5HWKaX8rTYX5OS6qMWAFhAIviFzf4if4ApZG6HQGv1IxPevtSydBJElvctNEIkiYh-64QQ8YzpSzDYi24oHCwZyJrpAed7fTVQpMZOSigVAumwdx9kjsu0N4yFPUwrnrSJTRn5qcOFfd3-D9HTrUZcdbXOarsWwSD_ONZaSenpgulQfg0Prqp47-i9d3ivuw3erA3yNLDQrNirCwMEuy5uqTF-HZuTRAjJsv0_jeuh0OobbbegX8WlZ4E9aR38KOeGL5zigJyqD8G0sKoIib_tVIR-YzwpL0jDGlQBTzYFTjKyO31pKswwZFwIbNTUI3x9MWjnRAJBiVSpzXL0QQ68xBkrRd3YG2Tl1wJf4dkWAqxBJ7GWQUvCld9V0fmx7NMS6PEOHqSXyXAx9yxbsrOMwBXcL2s9hx-xZ1Q7cIOdVYsyt5ktQP9SxJdH4UPBXSdI2EOMFIJC_yIpBwHN42odl9aB2paN7C_PKc4rvGc3rtYmyZ2mDQw_ETuu5RjlgY1ib7aRqMJCRyoNRiE-jqXN6JnUJ4-4y6jqQ9ot1RLCeu84hFnuxXdaYG1SgdHhBjyUd21HY0E4YqyGK3ag_Ucx3gqtUB57Q9vwhoDguA3JvXdDcn3acT7a9Z7SIeiQW72p_9wa_iJORaVGqETzMlS4QWeRCShhqJOUCFTBgYs3rTr2qSvCSVFnJtDC4_CCzB5nU2nP3cOB-DNaaW9vOakV9FTrKYD_4TRO4GCKAdvDYq8ksahMAS_WLyGDbSB1lpNLJBsZubWXEKT_C8Ti_eQWPpmSvdTyDJ5iRAptHz4Qmxv6PP2apdIhBTuxOPslBe4B5Q4paiExa2_1AVSsrY2NC-0iePgeu8fzM0_k2Ad6nCyMl959by9FphIRhlGETw2yViTHOTVLAwt5itCqnmMX8HZ8Aq1rDIeZOw1Gvm9Wo7mDwPGUfVegYF4qqW7T6UuhAcFadhrK8fCTuOQKU527lXUv2TRWQay7hslCTvOOdpefyYpnida5nCh5AleCUBCR9KfDXAMwbffY7IuyMGzubrDP3I2e33s4td7Y4skEJurbhr5seNZtCUvlrRqp1cPq61kywPWRGh7s4mpzaYeJc5c5o50zXBOH1zDiIqd8pYUshz9K29bJU0Str_5fPXAc-MQDlGPpeXKotJEvr2HNRazsOa-grkxV9HXC_LNwYwCrRbzIl14Ezg51OZajA2eCNtpn95yUmPjVlSNMe92p19YH6KLaZx4v0LJ1tJXtpNfLQtKDxOoeIAxgJrNnGYzPTaTTMLqJIg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.023147&tid=102&gprice=Rkiy4sjlcFG9My9GkM9Fg1oM0PUwfV_-8t5GMNrNQqU&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCM3kpj34Cap25DKilodAPubCJqAyltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSFAk_Qki-o-JJCx6XTjCS7kSbCsESFkuq7bSR-FL3wHBCM1bTIQ2J4DtrTbPFwAyplkBw8SyjLENhAESoylseIjal1BM5uRmHPIsoZZgbReMvGOsKElk24jNm1_ZGS_qc1n2vpuMtN9oMnW0HxuZ0dyWKT7CWsH3vS0KWAX2s48nFHnOBcAGpFUEIjFMw8Iu0KFokqQY1PbwrjmzUXfQXSWfDSMv3Fuvz3zYFKSCNpcpKt9xf_5xLG68HYl8ZsGBnQDVLMGwVtErhbC3384kSBiqgs3sH5e6Ysx9FY-dZujzqs9a60R0Cjk0VdiuQWS0Anc3HFr1_poa2KmyJQ1L7W-XriG0NsSoAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WMSjkv3IspQD-gsCCAGADAGqDQJVU-oNEwiIxZL9yLKUAxWoUggEHTlYAsWIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCdz5fmoE-NFAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_1zDLY65zyEMRct9hi6LkHcW7J1xA%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=e08ba5d6491d7df7a58bdf65b4e942f1&acid=35131&data=0mgphmTaj5rmK1AwiLudRoFdZ4gxqb_v0WPLKuu487Wm-GNE2XIft2lD1zWf0yDzj8ayNz7YyAeigRO8hXx4-HybJAAijykRvbYVBOihL75VNrdM3YReFcXJnP1jOliDedNzSdqKRqHRzHvENUsPZB3rUhrZAudW6vt0LpoWFgaVSyrzMD9e4JScMtT02sKm6ZDN9qQUxfeHSTN4ZPJkiKCR4k3VkOI-0V5MdKjK_Mb3KOP0ECPbNb090ts0NOCpb2DMidJyfEZjx6EtYEhFXnG4aYP8osanOU-73YxecrFTN0aUSPuEo_V_aFwG6cnI1OkmJcLzzTyvuCrf_04nzdV1BNbN5BJ0-HN4uzSkRVLfMIvLa0sYySg1Zmp9jaCXXQnQA0JW_Qys8t3IYOrzPIyU06UVtqwRPWcJZbJDfTGd5ofFhZVp5nCVmdLBAT6yM8o-oyAl_9s-pobue9Q3JOokvlrWScBm8Def_JxegCV0Ed7sezTDM6Pr82L9ClIh-iOM9-WrfOVGFKUcItrcsAcZpNVtUgqfDquQWNOwZOE5Xf7CIDtWL3RgwN5DkJkpS5uuGm3bps0tRUoJOjeaa8O2jDGG83dYg3P0gC7HwJ9_UHuAGrfTgy9uK5SYgghcgW0fYUzyHdscRxkF-oX7YgwbzYiFm6AOBLRyITPYDjvxLVOXdo0KzQuCyci4-LhdWqG5k4TO1XPpaxk_wMloBHjRgufbyqbkwS7K_fRPNm6p7sj2twvkMwjCXqrYgNMcHtM5RSP4TyqoEA-Bt8VNGqQmbgXMdNd9wVmmli4qNMwZ3doNMUYunN0Ei-SfX55lsmic6cvsL8wQX6GjI8ZCEm5RMv3Lo-J8YvhwRAyeOA8KVNkh2uKKvh2B80dRMRQ54J1O-lxckOP66w70AEISB9gRsjK1HoRbaPugj_WPngLCvZgODpn7h2mzvPMsZI05LMDU5rzZnf8cjMLnMWeAWrkQsBpi3BrfXi-w8Nf2HixrNsdr2Zp1Ws5xiQIUSF173QPAQAVXMyjg50-X6mXo9iUojTnW-X0no_PdVNm4Y0gpQQP-J0VxfMXusdveJ9BGbCoBnm7JYe8pJD0iPbclcfBlaOjKuwsrPgEj1YbntyZDfRV3DYUpL1erS2w0XuQ5bigvYwTIX5Z8BAeOvoL7EiwYZBnpYyiFfu9VfOWqrnrKHX_tKDAs5yCCHibdfbaeBUQwee9TSvRtICMsXIr56LGx1-mszdQzXC6p9CYoRF3se1yajshm5cGyShHEuDzMJmNO9K2TJQWqH9bGKCef7Zjy6Zxk4Vzwvymlizx6eu5o61FbpDZq7XDNH8wcVkkyTYOm7qjKVBAGIV50ot761hPF15L76j-2VR7Gh8hlxBCkfaSNzBDZmJBitsdI4R68YC3bY9RHOWftBVbihflrryFpsshkHAxQrjSicX-2dD8fduhwU_GPOuGwKl8qCNP6c4zYPv7zbxsCiwmFJ_cOy2ecaL8EJ74dmKmxPh1PmEnjTvkcTEA9PVHs6G97a4HyTumvjnbmerPJJ5N2DOiIz9r5LojXEhGu31uCU_RHnEwe74cXN3RgLetvvO7AoaO6BPB4Y6z-qtdyU_HgiL-nzn0DIPnXjcaC5m9XYK_9_79xTO09yDevqc1njtbDUzbjcGgt89mlMgvcvxgAfgfi4s2cGf6pZlBT088pqF8TQJuZMVpT9NeX3Zw2FDKsxRo_haTUYfljkBARbcnL_cttYw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.023147&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRQma2PhEIj9nVV8k8ncxg-upTvCHH_zSlQY3B1BXrGHrQnjibcMYnS9Eb7LiDreYhNIdUmWYnOT9jysC8kFx3Dkn4T4A)