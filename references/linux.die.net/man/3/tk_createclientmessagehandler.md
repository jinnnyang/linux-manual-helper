---
title: tk_createclientmessagehandler(3) - Linux man page
source: "https://linux.die.net/man/3/tk_createclientmessagehandler"
---

# tk_createclientmessagehandler(3) - Linux man page

## Name

Tk_CreateClientMessageHandler, Tk_DeleteClientMessageHandler - associate procedure callback with ClientMessage type X events

## Synopsis

```
#include <tk.h>

Tk_CreateClientMessageHandler ( proc )

 Tk_DeleteClientMessageHandler ( proc )
```

## Arguments

Tk_ClientMessageProc **proc* (in)

Procedure to invoke whenever a ClientMessage X event occurs on any display.

_________________________________________________________________

## Description

**Tk_CreateClientMessageHandler** arranges for *proc* to be invoked in the future whenever a ClientMessage X event occurs that is not handled by **WM_PROTOCOL** . **Tk_CreateClientMessageHandler** is intended for use by applications which need to watch X ClientMessage events, such as drag and drop applications.

The callback to *proc* will be made by **Tk_HandleEvent** ; this mechanism only works in programs that dispatch events through **Tk_HandleEvent** (or through other Tk procedures that call **Tk_HandleEvent** , such as **Tk_DoOneEvent** or **Tk_MainLoop** ).

*Proc* should have arguments and result that match the type **Tk_ClientMessageProc** :

: 
  ```
  typedef int Tk_ClientMessageProc(
      Tk_Window  tkwin ,
      XEvent * eventPtr );
  ```

The *tkwin* parameter to *proc* is the Tk window which is associated with this event. *EventPtr* is a pointer to the X event.

Whenever an X ClientMessage event is processed by **Tk_HandleEvent** , the *proc* is called if it was not handled as a **WM_PROTOCOL** . The return value from *proc* is normally 0. A non-zero return value indicates that the event is not to be handled further; that is, *proc* has done all processing that is to be allowed for the event.

If there are multiple ClientMessage event handlers, each one is called for each event, in the order in which they were established.

**Tk_DeleteClientMessageHandler** may be called to delete a previously-created ClientMessage event handler: it deletes each handler it finds that matches the *proc* argument. If no such handler exists, then **Tk_DeleteClientMessageHandler** returns without doing anything. Although Tk supports it, it's probably a bad idea to have more than one callback with the same *proc* argument.

## Keywords

bind, callback, event, handler

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXscqm2a95gE2akxvlHb4SNSPYzdfdj73lxElsUR2IZg24ryRqrW41WfMW2RjUZpjRndT3bWy4deNUYCNz32IDybmPnlcf_QiF7bt8jmgZh84JlD1RkapSAs8Y7FHLmsBfq7wD31Bay08PWfEjIlQC7DkY-1OObzEujhOb7A0OZPbzQL0-yzwwfruLdeM7wR9ZkhTBxqF4nFM7YZMYIz7XnKtS_ijmL6rnl_4v1tLM9TyWCQgdM_u0tAR2YGx5eNm-g_nlkqq1xctTzRAp6HFZ8L_fg39IhMGHpGV9biutEfp8g1-K-ZXf-x55atGNmae_SgbwNiUa_Mo8F35pPftUBfwe72-ArxF4moiklt_3t4tJsbZrOQE63OlBdXth59T-iwUoPTqBcPmK7vRpSVTk7ueg11zwWPaXqGP__Aoi1Ly1mmCF_D17zrHlMpFwRL1GL6_N5Wgj4L2OIZkjjwuLj2VLN1BTWxaMl1jHl2Av-PoH0y44xs0bI2SlD2zjPNYTOD0GMh4gXaChXBlMboz3bzFWjMyO5iDbaeCgI6EQsgQwFsPuhXDtgQ-koMetJ5e1VS220aqHV5ERA-2L1ciF4eVoapDmuIl2113R0IG5uwyReQVhAy16H7BxouU4T9SvibG0SIbeaICt70teC5qhtKkXo_RdMBFLcKVEiiYbQPajgvlIypt_mhs_j1fWjXS2rf6T8oOLwQ7F1cWK2run-kG5MDvfkmGvLcW-m8GXQADjcSqKEsK9-ex-XooZi14Q-xs4M3yQNqKI_tcEo_sOqJ0ZfchP7cOpvwT-kawbdTwnsfxJgJU8DC96CPOAHzT2FelCe8rmefc2nSd25NNDj6y_Q8NcSuV9SLeilGBM1sUjzaTojzJcoFAG3W688apTKKgQPKoS6_hSAmK7WegrQuXdLbdPiVItDaKZo_QP4fcss-KFcsRbBkLSHx2b6l86FjVHFqJKkIFn4NgWEdFxZyf_AUWWBHtYfJLbLqATl1SK7FR9SdE4AtN_tbEjbswr4-wrDXRPBQIMhdODXYgL3S7uXFBGbMTNTWAdKiPwlZ-zgmejtvzWMTpMmHbnxRtENV0DtO2MLmAa-YGdBLU8YGz86b7BtHgsN0rdOfGYg7uq-UIoBc3YazUeU1B0AIkA_zWmFZA6vjzSgv2RaQS029S6R95h8w3uJA7KgmpsKEWfXwqojXoRzp9QN06fBDGoP7OmHTH0ODcMK7srBVacQfy6H53Y-RqnKzd4DpPUtF2bA7MvTlo1oI-ht140qCUmcMY2-jzP4YAIK7NyZZRi6aRqQH4E94hvqyjNKlie-kkAXOYnas6HSHslpeDILxZTY_ghg_4aFsMIRyzEj1rAhyG9zmMOBiCu3l0DOGDsHCKrajvKIz9sO4__U_HceNUIjEC4G51dSC1NzO0WUZ1xBDAHku1mQ4sppCdbMyTu4Ls2HJ1tbnnLHSOLqambpkuAkBz_SSb38cvXZ7D_zyQWM7H41lHi5r94kco6URmo9VSXFFnjMS2Mfp6oGWr-FWBYnm31c9tgk7L4S7NG2GOLvlNTYMmWjyGYdW6CPwI9FbSCL6LgQbiU5sj-MTSH1oZGUGejUqxS4h2ymIlO_oXClS7h895zbeRuzDpOalGrqWKOsIJO2WwYNFcwE4pVIx-Mz5-Ntg4-1qly04YZrM34D5XOjr6cL5E5QS9h1h9NjdA93PbNRRnoxqXrk_SKfs_52q8FcLzzOdZnQgr4HkmPKvLTrkHOnFD9OKOCraSGrlj6krnR4064UrqkANMnfbVLwuOXz2ETH-qu8cByGGo12gCrBUnMQqtclki8Iy34AjGLeMuLLtyhzc2Yp5In-6h4sqgiDXunfKLyym0OqNzqp_BXPYRAK2d1bVWn7jJi0yr-_kS6MTPxmerfJNBGnBjRiRxajkktiNLy9mh1EPf4NMnlIS-vRGKXqrGi4z-IaFkPVCeOWjyN3rIScukDxv5EUjl7gPAUvOXtGIxTQ19PpLEM0vAQ5_4OqlePvir-7Lomcf9K8kkx2rMjUB6wO4AAmo_ZBwfBA1wKk7WpHXL27kMH78vSStTQ4nr0_Fny87Mk523vYNa-JRbPAmV9heXDVkDiHV4JqZmHJOouCB2bq-D0HQ1YaD3LoZ4SmrX_dqU9AB-lTkZJgeq-JX70wW-ltiauHuc0fqBsTCyUgo-85Sl7PYE1QPDncwiSotbWqa-HZ8q16Fk_WL2_KXMKaNfnllbzY0IouwPpfsjJlPfbrVHj0nLdzM3CGG9b8KCIbFuOatChNw5OB9jn7mfTxUqxXiJGtBHJpCv8BX9XlNzHnaLT4QVd1DNfYB31JWISsRAWqSuXdufsZYrKTMLClPIetx0hDRojflFSEvtK4f789VhoK62zYuaSsECaM8NyvwDCQjnae33p0UmnIMVbIaEyLzksmFoaiC_xsx0WchUgY0Rrkcm-jnkNZMCPvLhNG-mEmnznA_R1vvmelIcgDg6qMHWZm52CiRtk07giGQ8hAEYERrO-lwdXuoayGjbos0JRDb0n50j1CRXWkm4l7zcLQcpImFRGTaC3aCA&opi=122715837)Learn moreReplayLearn more