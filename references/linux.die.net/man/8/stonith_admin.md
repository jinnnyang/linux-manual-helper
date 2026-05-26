---
title: stonith_admin(8) - Linux man page
source: "https://linux.die.net/man/8/stonith_admin"
---

# stonith_admin(8) - Linux man page

## Name

Pacemaker - Part of the Pacemaker cluster resource manager

## Synopsis

**stonith_admin** *mode* [ *options* ]

## Description

stonith_admin - Provides access to the stonith-ng API.

Allows the administrator to add/remove/list devices, check device and host status and fence hosts

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Czdq4rbYCase3DsjAodAPmYnCoA2f5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4QFP0ATKBZ3t2pI-WEoGDTcIINrcOu3TExpx4cVen5eqzu8zQQS2TGup7C9QPNCvZdJ87EQMqPWlkZgSVEu8UrKCGqvDx78XfEo26jzqr6aRiVfgoGDSRZ4fZm2bdYVc6E_DkaYM44YrWpTDbFMVBFUpKLG5ol1JEvj2DtBq7SONZqoHAJLUJ4u6JDrhN0wyYSQJFUpJ9TGi-TlWNbhiVFkEk5SpRTD8wW4of9ZUkaj8Qw6F8jKoP3pYE7ELfiYed_aClIZ8u640wA8SobxUDTdwgwSF3I7yYCaVWlZYETCQk-fABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljLp7O__rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGqDQJDTsgNAeoNEwj8yLO__rKUAxVIYAgEHZmEENTwDQKIDgm4E-QD2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIh8Kzv_6ylAMVSGAIBB2ZhBDUEAEYASAAEgIIxfD_BwE&num=1&cid=CAQS5AEABaugfZer6eOSz-aUk81KBo_AxXGzER3WeWtT55zG86mWNP3XsA_WPaBCVBwUNaI4KLPhOOriLVFWzCydgCAxL9VsmRz-8j2533lfxDUrd8jNrCoxxfOEv94rjQDm_lhVa16LRcrzM5Gs3XeGpyapu-Pr_v8ZqQIhkVGf6Y1IR8jR3dkVbEUDt9UR_2Qi39j0UOMVFId-KL--PRR1ozC0_CILuhkVqT6ZQo6loCmneFgT5gnPIv0QbRqvgAnPhvzhP6xsTc_t-1l1czYV8W7Y4HlHzZ453uj-FJdPTPtgaA7cqGYYAQ&sig=AOD64_3yLn4xGLGOtnYMxhwJt5uIKnNdpg&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIh8Kzv_6ylAMVSGAIBB2ZhBDUEAEYASAAEgIIxfD_BwE)[9.9元囤算力，Token一  
站式调用](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Czdq4rbYCase3DsjAodAPmYnCoA2f5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4QFP0ATKBZ3t2pI-WEoGDTcIINrcOu3TExpx4cVen5eqzu8zQQS2TGup7C9QPNCvZdJ87EQMqPWlkZgSVEu8UrKCGqvDx78XfEo26jzqr6aRiVfgoGDSRZ4fZm2bdYVc6E_DkaYM44YrWpTDbFMVBFUpKLG5ol1JEvj2DtBq7SONZqoHAJLUJ4u6JDrhN0wyYSQJFUpJ9TGi-TlWNbhiVFkEk5SpRTD8wW4of9ZUkaj8Qw6F8jKoP3pYE7ELfiYed_aClIZ8u640wA8SobxUDTdwgwSF3I7yYCaVWlZYETCQk-fABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljLp7O__rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGqDQJDTsgNAeoNEwj8yLO__rKUAxVIYAgEHZmEENTwDQKIDgm4E-QD2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIh8Kzv_6ylAMVSGAIBB2ZhBDUEAEYASAAEgIIxfD_BwE&num=1&cid=CAQS5AEABaugfZer6eOSz-aUk81KBo_AxXGzER3WeWtT55zG86mWNP3XsA_WPaBCVBwUNaI4KLPhOOriLVFWzCydgCAxL9VsmRz-8j2533lfxDUrd8jNrCoxxfOEv94rjQDm_lhVa16LRcrzM5Gs3XeGpyapu-Pr_v8ZqQIhkVGf6Y1IR8jR3dkVbEUDt9UR_2Qi39j0UOMVFId-KL--PRR1ozC0_CILuhkVqT6ZQo6loCmneFgT5gnPIv0QbRqvgAnPhvzhP6xsTc_t-1l1czYV8W7Y4HlHzZ453uj-FJdPTPtgaA7cqGYYAQ&sig=AOD64_3yLn4xGLGOtnYMxhwJt5uIKnNdpg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIh8Kzv_6ylAMVSGAIBB2ZhBDUEAEYASAAEgIIxfD_BwE)[天翼云](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Czdq4rbYCase3DsjAodAPmYnCoA2f5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4QFP0ATKBZ3t2pI-WEoGDTcIINrcOu3TExpx4cVen5eqzu8zQQS2TGup7C9QPNCvZdJ87EQMqPWlkZgSVEu8UrKCGqvDx78XfEo26jzqr6aRiVfgoGDSRZ4fZm2bdYVc6E_DkaYM44YrWpTDbFMVBFUpKLG5ol1JEvj2DtBq7SONZqoHAJLUJ4u6JDrhN0wyYSQJFUpJ9TGi-TlWNbhiVFkEk5SpRTD8wW4of9ZUkaj8Qw6F8jKoP3pYE7ELfiYed_aClIZ8u640wA8SobxUDTdwgwSF3I7yYCaVWlZYETCQk-fABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljLp7O__rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGqDQJDTsgNAeoNEwj8yLO__rKUAxVIYAgEHZmEENTwDQKIDgm4E-QD2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIh8Kzv_6ylAMVSGAIBB2ZhBDUEAEYASAAEgIIxfD_BwE&num=1&cid=CAQS5AEABaugfZer6eOSz-aUk81KBo_AxXGzER3WeWtT55zG86mWNP3XsA_WPaBCVBwUNaI4KLPhOOriLVFWzCydgCAxL9VsmRz-8j2533lfxDUrd8jNrCoxxfOEv94rjQDm_lhVa16LRcrzM5Gs3XeGpyapu-Pr_v8ZqQIhkVGf6Y1IR8jR3dkVbEUDt9UR_2Qi39j0UOMVFId-KL--PRR1ozC0_CILuhkVqT6ZQo6loCmneFgT5gnPIv0QbRqvgAnPhvzhP6xsTc_t-1l1czYV8W7Y4HlHzZ453uj-FJdPTPtgaA7cqGYYAQ&sig=AOD64_3yLn4xGLGOtnYMxhwJt5uIKnNdpg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIh8Kzv_6ylAMVSGAIBB2ZhBDUEAEYASAAEgIIxfD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Czdq4rbYCase3DsjAodAPmYnCoA2f5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4QFP0ATKBZ3t2pI-WEoGDTcIINrcOu3TExpx4cVen5eqzu8zQQS2TGup7C9QPNCvZdJ87EQMqPWlkZgSVEu8UrKCGqvDx78XfEo26jzqr6aRiVfgoGDSRZ4fZm2bdYVc6E_DkaYM44YrWpTDbFMVBFUpKLG5ol1JEvj2DtBq7SONZqoHAJLUJ4u6JDrhN0wyYSQJFUpJ9TGi-TlWNbhiVFkEk5SpRTD8wW4of9ZUkaj8Qw6F8jKoP3pYE7ELfiYed_aClIZ8u640wA8SobxUDTdwgwSF3I7yYCaVWlZYETCQk-fABMH0pcflBYgFuszL4VigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljLp7O__rKUA7EJCwUgJBVzo_-ACgGYCwHICwGADAGqDQJDTsgNAeoNEwj8yLO__rKUAxVIYAgEHZmEENTwDQKIDgm4E-QD2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIh8Kzv_6ylAMVSGAIBB2ZhBDUEAEYASAAEgIIxfD_BwE&num=1&cid=CAQS5AEABaugfZer6eOSz-aUk81KBo_AxXGzER3WeWtT55zG86mWNP3XsA_WPaBCVBwUNaI4KLPhOOriLVFWzCydgCAxL9VsmRz-8j2533lfxDUrd8jNrCoxxfOEv94rjQDm_lhVa16LRcrzM5Gs3XeGpyapu-Pr_v8ZqQIhkVGf6Y1IR8jR3dkVbEUDt9UR_2Qi39j0UOMVFId-KL--PRR1ozC0_CILuhkVqT6ZQo6loCmneFgT5gnPIv0QbRqvgAnPhvzhP6xsTc_t-1l1czYV8W7Y4HlHzZ453uj-FJdPTPtgaA7cqGYYAQ&sig=AOD64_3yLn4xGLGOtnYMxhwJt5uIKnNdpg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIh8Kzv_6ylAMVSGAIBB2ZhBDUEAEYASAAEgIIxfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWYHGYomOLj6DFT7o2SEnKbkwH2q1X5k4wXJCLA5059ZIj1egtcU-PEUR413USlH73CUMSLMQOshQdQpLGD_YmuRvwasjMXyEJLU3EWHRYeVJdO0Jd502LhMclsIRutUcD2q7RSmpq4Wae6ZZhEmML3VZCuSao9yOwHnFI8hiWtJWKZ7w78OMI5igMlG_AjZgbZ4315YKC7vU2TMWG503pbNZvYeh-njPzJfyOofAAwzJDBzPJrPj8d6t4EQ_eKBHxsEsRZLYRXhM4fgkU_vCTWcqtctNIVuBmtx2ufnz80FwTcxNYKVfYJGzEAAGPmxCWAqzHkkk0NEdcWsQWzk0M4wX9vYF38VfdF4dyvlUQvhgTtHPz7B65aL_oZbH_EFaBF5eEgq9xmZPd1TfcDZAAPAU5Viwr7L68gaJrJwONU9D7dlxEs2memkPiltAobO2QYi3zuIyOHLOhzfuAwTzu1dE_5obpEFw7SbdfnBI594Jgp_ckWueA_z1enNE2l_s_W0iFIVykeveC-X6zek8iX75sowZcDMvDlA87vQBWvzZVbwdjvWlO-5o7wNevfR75MXDq98UlVdSRhymKpsvGLvKqECSsFIdkrEuHqvUD7XeXt6A12TwRCDhDw4x_0ZDJZOJEcaw1Y8rCTP8rYi4NrMFdgLW1iaTj_s-3b3mFG-MVCIV0Hg8uxpvtCndN94LzlE0Wzpf6mv1OAwhjSYia0FTn-ZF9f4BFWQSLBS0ZuJVAFdskiwSYqj9waLzRNMtL7QMAcj8DnXI0G7h3CJELfXg2olpg_si87fPN6PLH7lrKJIEnyIH_XI_6Vk3zlmUcsYMB3yByEmmmIdJoE5NjTD0ocK_iCBFzvnTTsvQn6f2x3APdb0H0woMNyttgi-MCmss5ItXjoCJHAVRGM-kntUxK0lKLgVu8Yzd13h00FNxyG-jnB_vzAFzGQ4cONR4V7_VSuQTM1mliMyjXfMvY-nWZs99Do2s_-uIHUDQMEcPuFp_Wj7vWEK8AZwBEzIyN8W8ojaayx1cPgcn0ap0qpRFs_CytMt4kMsVs5-qyCfyw8ZXvHTNROJSK0BA_CshfsKFr-1zwLhup709qXf7fyV6e93aVEIiXLge0rkNvcNalKbwQCqSIB32qlZeTczqzFwQz3h5Moce9z3bz2oMnTlVEwf5kPpCtclXHc04pbKl3fY_9y5eJVn51WltkLJ4gz0ZmRxpfIAnkTzna0N7buGjgPgVU7rhk6uQnGbdkPanMdooMtMOLgA1Q9cKs7u9k8kI8WvJK6M-lZPSkw8EadTSxQJOwnxkkDLuhvNN9R1cS01UXnz6Ypyebw_ZV3Vb_5vIAt8nWpa6EmOzuuSwQFr8YbOFCh92_ugsNOdS8u9zqvrFp9Bt9HUCBRzN9-0hnvAshVaC6K-9Tr55Oa9VlN1QWBKDfGU5wybLtRxBUCsheOknCV8NFcggggXWIOpVZEJbMEfMwFZksUx0WdLDm4Ca7tQh8RWR61errYFi6pKbl7uPs2GG8qjESUdIrhLSwf7Fe7wuVUbbRPDwBrjBhcOIqIP75L6CAK5dv2KrTaiKBunLvB7DhEgQk-Vhg4AupThVHdmAqWO4pJUPA4RddwkyVI0G3mUA75rmRRQ8F3vNHBBp4lWXQvz6BPFrDzDBU5HyIyY-5ot22yX-s5gPsL4QnZJM2P3wUsDnggrRP76NNYZsateC2pgZvygLONx39fAtsqfsOdPErhzBK26tNelIQCr_jwIWd877_GVqAcajCgchw6PBW0lvBWY-G6EfBeNX-9G3ToZ5l72wOCZptx7q6DulQtGpnTlQPRp1uomyfdlDZouWh7wPzoNNQzEwkJ20QJLswGH3OMQziTWRz7rgWflsf3nSvW5yd3fpgOiZgOTAXtf5h9_5f7S2alMOXMgcOLyB1eKXjs4eBmakrry465c4ehxEQc5KiwRXzEeGFAMTAdnxkSx8U3MJ9jpZnWuSsiE5X5ysRrJidVUny1T65Pe4rznr2fwFKRefBCVwJgNuCG1f4M259E6ANO2Ia5SHN60nVGlrcALB0-E8shOwNI68JcQDayasBhD5i_EBcOtNXGyB1_80y0VswsSmDT-3IgXt0J9stIzsfWUwtTEnrkcYQ8JvrEG6ELryFeUoXmFa0tDyWogkF8-Vr7Z6XJBMU4gmhd0cEiF8RceoTvYrC_6a1EpPDW6juekKp6tQ_klr2mt0RKe-mwE5VMY5eIQSVC3AfPtniCnqQgH4H7Is7Ir2whaVrWoWfCdD-5rb6fq7VeFP5aBbfq3av9093EEOcHeVSZEyBUXe68mH7hnw9hoeFo111EfeUZhMP4AgBHLGHRR_TAHdm3iXFSHvoCBifpVF-zsZcSNqAKblr6p-qLzw0PI-VHz3uXV5vhERCoxGDSgBleLpT2IqEGVGP14AXl3xioUyU5oHCxPaYoo3EhL07JuTCELRocGORjSzTv4M3JjECspVYTYVkcHX-hN1x-qIkvOEIA9qB74Nrav6kPzQnBaRuERB8wcq0A-UqVzI4FStrncJj5tyykHZ01LnqZux9zaVHjDc4ep6jxfJJ9KgU3k05k3CkB1XvLEonxWRuaKPZtH2Op-TFbVqS1CO6I1j3N3sraJ3ZhYMg9hEt3Gom4lgmJKDA5T7dsUgWSbpByEuGL9e56BIEKt8-KctevNfw9gxam_CCvWApWcXEouuSZtbWS586BoJHu6kcaaT5UZ4ss8F15JbMp2CQsbTQ5lZeDHdWxYQEOoQzeHsULhaU&opi=122715837)

-?, **--help**
: This text

-$, **--version**
: Version information

**-V** , **--verbose**
: Increase debug output

**-q** , **--quiet**
: Print only essential output

### Commands:

**-l** , **--list** = *value*
: List devices that can terminate the specified host

**-L** , **--list-registered**
: List all registered devices

**-I** , **--list-installed**
: List all installed devices

**-M** , **--metadata**
: Check the device's metadata

**-Q** , **--query** = *value*
: Check the device's status

**-F** , **--fence** = *value*
: Fence the named host

**-U** , **--unfence** = *value*
: Unfence the named host

**-B** , **--reboot** = *value*
: Reboot the named host

**-C** , **--confirm** = *value*
: Confirm the named host is now safely down

**-H** , **--history** = *value*
: Retrieve last fencing operation

**-R** , **--register** = *value*
: Register the named stonith device. Requires: **--agent** , optional: **--option**

**-D** , **--deregister** = *value* De-register the named stonith device
**-r** , **--register-level** = *value*
: Register a stonith level for the named host. Requires: **--index** , one or more **--device** entries

**-d** , **--deregister-level** = *value*
: De-register a stonith level for the named host. Requires: **--index**

### Options and modifiers:

**-a** , **--agent** = *value*
: The agent (eg. fence_xvm) to instantiate when calling with **--register**

**-e** , **--env-option** = *value*
**-o** , **--option** = *value*
**-v** , **--device** = *value*
: A device to associate with a given host and stonith level

**-i** , **--index** = *value*
: The stonith level (1-9)

**-t** , **--timeout** = *value*
: Operation timeout in seconds

**--tolerance** = *value*
: (Advanced) Do nothing if an equivalent **--fence** request succeeded less than N seconds earlier

**-L** , **--list-all**
: legacy alias for **--list-registered**

## Author

Written by Andrew Beekhof

## Reporting Bugs

Report bugs to [pacemaker@oss.clusterlabs.org](mailto:pacemaker@oss.clusterlabs.org)