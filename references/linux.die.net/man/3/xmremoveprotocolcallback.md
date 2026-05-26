---
title: xmremoveprotocolcallback(3) - Linux man page
source: "https://linux.die.net/man/3/xmremoveprotocolcallback"
---

# xmremoveprotocolcallback(3) - Linux man page

## Name

**XmRemoveProtocolCallback** - A VendorShell function that removes a callback from the internal list

## Synopsis

```
#include <Xm/Xm.h>
#include <Xm/Protocols.h>
 void XmRemoveProtocolCallback (
 Widget shell ,
 Atom property ,
 Atom protocol ,
 XtCallbackProc callback ,
 XtPointer closure );
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVHPwY_8LvtsDbnVHO7jKD532HtM31Imb6Qs5kvuy33d4OlauC9_fh-nldgpVtVIiNVLT_lF3mnbTe7CoA9wcKwKg9xxTYgrARZ3fU20TvwRm1xZIR09suDsp7sXeZijC1wYfZe7uaTLWsFg0WacobVphPGzL1e0nj0LdipYNLUfcFadwmqbqY_HBApL2hVaQJFk_ULK7baPugKQ6Xr1q1kCwV7ytV7E5UumBIBR1YhoJX6wouCd0tPDsgG5mRvSG6X2xOxLHCzaCWmGRq6okqzl2Cchl7NoOGhfzsWSoYzNccKTKB5pwItlkMryFJaUeK8AvBALsX4XtO-d6wq2TaAM9guwhOTDCt4Cy_WjyvAvxBROJABHrTfWozyK_CcrmB_GTGjgAtclcDNUlRLOPdTANxf3ugjUDECSt-V46hncRJV5d3_pgPP-YYch7eXzau24b7EHgqjLTLGyOZIXVdOZKw8egTnvdmdKqa_8uxMgrZCffgwonnJDdNv_RiYM216kASS3EjMnak7VorlEIJyJF-Ul48actMGk7trF3Hogn5fRtIhL-QHk0CqL773tO_dPrySPZe-fn8lAHV8PmsZLCfJWHbOsRujfULHp_cqNtH81x4gc-8h8VYN_CEvT8JDTjABV2XaGa5IVMy0SEBi7NP-3VcbeGwa8CpFA_VPODcM39jpOPWArTUP1pVpDlTiYfPidu8WZfjFvTuNRAEwDUljkZ69DLpdo1ZtLLZWpTfAl-m-G7Vq9R9ZaTJ2bNNHR7fInwf0rwjKFL41QVLqTD6H3YkT2HiJI35k2hw8H1qrV0NGLVeOo0fafDD0mjWH5bSJ5A-kAsMcDYGNFESMLSpCLbsrmS8boHd8paeeDFRxWwlPUgB-_5rAMVBUYxDNsCCJlpHahuadRr4CMGOzFuI-YSIqCo32P3oy-KAG4cIpAeVEM6pjkYjCO74x2jd9F2ozvWO0-kG3P57UWSdOeJYJYUVp940cqhIKsnOWNrQ9RIs1jH6eh0dozfapeApBtpOMti3Vg52GWgPZEH5ziQfRHjfXZ9tN8OK1P7I4IeiE6gL0MnQ-UAb_-bFciV1wvKIb3F0B-5QMH_w07MFmf_D9-029h8e0JqNqiLlZOOpCtY1TXUseeDW9dJjbHfgLFckywVQ77L4THJyZMPJVKET9CqYhomEL0c5-Nd0jRg2hbkmjO0YCi04FG5yopyVNbUwrqs2kEQ1Dm1my46JC4N5vgob65RB8CvwD6YTrE1eKEaOVtp8BkT668I-DRGzQcuHHUh5jjIdlftlGatS2hQk7MPFTqhdNbvqCC_ngyMVI-ns5kDLmQ8bEF7RmKJH47UHmJ5aS2I7VdHk_FQmrijvMzgoGrqCD5WywSc6KA5q8SaTe2kj4r161RVkcacqK3uuJCwIhGVpfBGqG1kkn1A28Y9ieWV06JXVcvEBs6xK6265jrTrZoy6B8OJa7c3NrGF3mD_QH9YZf_ciRjO4lvDljRPoT0qES8-7kjc9XXwsAJDAvZwKLKIKw1TYaprvigw2ZmmVbsZXwtRlX_rpRgoSXSXUlZEmDeIyBE-Huy7Mkyl4oRSQXLA61LsxrpzbLPK-h7lmyBGhuaQk1SjxBLvSvBe4KciWP_LpuRZi_ukZxLj6s4_n_oE_pZWhQvB9Fi-reSXoYw4Iw7YK_0ObuxvWYytobT5WbEnYi00gPh_MuYGY_kCxDxA1kRHyy-mYr-Y3BniwYMesfVxwYbV4vpNjubkZiVBcjgcqNXphoPltjDSQ_YsDchStgdqptA47Nc3a5DAiVew8vCC-mTONr655DkIegeb3HC-b6LXa2lbpr5VxaAYiMM0bAcCSF6y72oHRfBtkkq9Vai5YmcIF4tMhSMv5byXYNgLVKv0TBT0w-4_juVM6TT54KDCnaEEr579GXmPW6J-iRS23BUIeyVWCCwPexs1T5nkwrkdnm-QqMTtQIX2ciwDcmvM3pj7P140WYudzpytUdnWo-P-ni9-NfzfyjiXlqa2Rz27ebvmavRe21mffJTYvkcgouS4ENhJ8K7wdviL74E6LJO3thbiDiU4qQ4eWr4Vt_LXNj0N6IEXATUTFIg8URbUaf2AZRmZENASAG5Ga_s2B6BVCO9Mqgc7cimkkOte0YDr5Hg4CKxHu3EU6KClgcAbCEn4FxHGCMpllPDtwUnEhA_ab6zzFYL5pExhrRKRCH_y_plJ7gtoTbAYmX7vAIOUFf8ZAyG7ykyTG6AjOMO1GzaX8BGCzGx2masatzsas4dAFJETjaEj4S9goNCuwe7ZJHKzr5rWCNZwaU6J_5bf9gD69VzTF2d86_XCkDA7rSs5Jxs1E3QNAec6u7jU6_LuU1tB04auIZSkZK9rc92zcUw3UN0wTxlwlURNQYgVilz-dgi2mu0A6vEFITeEU03UDQ4Ju5y0dbLnu5bKzno7lFX6HgJo_my5MjIcYrshRVjIBT9VEn6egeB7U_d-oXNHtFApXvvQD-R1ri-5UcTA9sxni3Q&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRsusSbqcyHHt5sqDIFEH_IiTU7KcqGHZgJ5LlR_GdUK8C-QANW6EDBjChtL-3cY-BEaNQ7xsOAKWJvRId63cj7ycCRiw)

**XmRemoveProtocolCallback** removes a callback from the internal list.

**XmRemoveWMProtocolCallback** is a convenience interface. It calls **XmRemoveProtocolCallback** with the property value set to the atom returned by interning **WM_PROTOCOLS** .

*shell*

Specifies the widget with which the protocol property is associated

*property*

Specifies the protocol property

*protocol*

Specifies the protocol atom

*callback*

Specifies the procedure to call when a protocol message is received

*closure*

Specifies the client data to be passed to the callback when it is invoked
For a complete definition of VendorShell and its associated resources, see **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3).

## Related

**[vendorshell](https://linux.die.net/man/3/vendorshell)** (3), **[xmaddprotocolcallback](https://linux.die.net/man/3/xmaddprotocolcallback)** (3), **[xminternatom](https://linux.die.net/man/3/xminternatom)** (3), and **[xmremovewmprotocolcallback](https://linux.die.net/man/3/xmremovewmprotocolcallback)** (3).