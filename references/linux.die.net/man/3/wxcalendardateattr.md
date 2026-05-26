---
title: wxcalendardateattr(3) - Linux man page
source: "https://linux.die.net/man/3/wxcalendardateattr"
---

# wxcalendardateattr(3) - Linux man page

## Name

wxCalendarDateAttr - See external documentation: wxCalendarDateAttr.

## Description

See external documentation: wxCalendarDateAttr.

## Data Types

> *wxCalendarDateAttr()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxCalendarDateAttr()

> See external documentation.

new(X::WxCalendarDateBorder | term()) -> wxCalendarDateAttr()

> See external documentation.  
> Alternatives:
> 
> *new(Border::WxCalendarDateBorder) -> new(Border, [])*
> 
> *new(ColText::wx:colour()) -> new(ColText, [])*

new(X::WxCalendarDateBorder | term(), Options::[Option]) -> wxCalendarDateAttr()

> See external documentation.  
> Alternatives:
> 
> *new(Border::WxCalendarDateBorder, [Option]) -> wxCalendarDateAttr()*  
> Option = {colBorder, wx:colour()}  
> WxCalendarDateBorder = integer()  
> WxCalendarDateBorder is one of ?wxCAL_BORDER_NONE | ?wxCAL_BORDER_SQUARE | ?wxCAL_BORDER_ROUND
> 
> *new(ColText::wx:colour(), [Option]) -> wxCalendarDateAttr()*  
> Option = {colBack, wx:colour()} | {colBorder, wx:colour()} | {font, wxFont:wxFont()} | {border, WxCalendarDateBorder}  
> WxCalendarDateBorder = integer()  
> WxCalendarDateBorder is one of ?wxCAL_BORDER_NONE | ?wxCAL_BORDER_SQUARE | ?wxCAL_BORDER_ROUND

setTextColour(This::wxCalendarDateAttr(), ColText::colour() (see module wx)) -> ok

> See external documentation.

setBackgroundColour(This::wxCalendarDateAttr(), ColBack::colour() (see module wx)) -> ok

> See external documentation.

setBorderColour(This::wxCalendarDateAttr(), Col::colour() (see module wx)) -> ok

> See external documentation.

setFont(This::wxCalendarDateAttr(), Font::wxFont() (see module wxFont)) -> ok

> See external documentation.

setBorder(This::wxCalendarDateAttr(), Border::WxCalendarDateBorder) -> ok

> Types:
> : 
>   WxCalendarDateBorder = integer()

> See external documentation.  
> WxCalendarDateBorder is one of ?wxCAL_BORDER_NONE | ?wxCAL_BORDER_SQUARE | ?wxCAL_BORDER_ROUND

setHoliday(This::wxCalendarDateAttr(), Holiday::bool()) -> ok

> See external documentation.

hasTextColour(This::wxCalendarDateAttr()) -> bool()

> See external documentation.

hasBackgroundColour(This::wxCalendarDateAttr()) -> bool()

> See external documentation.

hasBorderColour(This::wxCalendarDateAttr()) -> bool()

> See external documentation.

hasFont(This::wxCalendarDateAttr()) -> bool()

> See external documentation.

hasBorder(This::wxCalendarDateAttr()) -> bool()

> See external documentation.

isHoliday(This::wxCalendarDateAttr()) -> bool()

> See external documentation.

getTextColour(This::wxCalendarDateAttr()) -> colour() (see module wx)

> See external documentation.

getBackgroundColour(This::wxCalendarDateAttr()) -> colour() (see module wx)

> See external documentation.

getBorderColour(This::wxCalendarDateAttr()) -> colour() (see module wx)

> See external documentation.

getFont(This::wxCalendarDateAttr()) -> wxFont() (see module wxFont)

> See external documentation.

getBorder(This::wxCalendarDateAttr()) -> WxCalendarDateBorder

> Types:
> : 
>   WxCalendarDateBorder = integer()

> See external documentation.  
> WxCalendarDateBorder is one of ?wxCAL_BORDER_NONE | ?wxCAL_BORDER_SQUARE | ?wxCAL_BORDER_ROUND

destroy(This::wxCalendarDateAttr()) -> ok

> Destroys this object, do not use object again

## Authors

<>

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU3TLxL4eoSfGiBrTqlK4QHvHfcBTJAm8aTjiCjltcNQLC4AbIuwDNOlUfQ5Wkz5THFVnYKi9tcdIFmYh9_ft5FR-EUrxO1UTmoRz7AACzEAhbnLgSMWdQD00604uVZnrXE3ZXnjA8hSQRbddMC9NfwukK_dl144dtoyy70MPYp32eNPys6Z8lOjBlEotOCS2fTZN4FLy9ZbjrQ3S6app96lSaGRyAht_ccZdo8DTfFNFFgIedhERe2zKr-VnloyQZmljgQ3BYJgUb3GgTfGYO46PMERMqMfAteKRs-VLV7HgTESRRFn57xdtcVuSkMHeCNw2xiOJ2GCarlgvL7nP7xxiQ7wTOKK1L-YRy9P5mqUC94BpOA-Mn-gOwbClL7y_I4D2J0VnNL_Y3whlpMLGbSJCUu9NQdBNc_atbBDeMEusUJ-SOGsW5IHZVs-GSC5QM1Wq3yC167r6nvIE8sBNNG_0j87FohSViKMeq_7DUEK6Z91nvZHFCSiRRRVUNKg-ENTyW3W3663tXmeP-ChDcQOw3Ajb1H2f5seMcNiyI4WOi2qU5W72zLuIgJ7PI6DE5fxYT2PydaI5WoT-zJFy03PveQi3AsOMsSO5yL2tux-NV2i0CvmSRSqdZpXrAG83mdkMcdMBoys60ZSbLH659ToaRJSBuD2kx1B5_LQoNagLxs0nG2UsP780zg31QCr5zX2S2nk8zZdjhACjko3oWOQsuP5c13aZvt1vzQg__4ZRsT-CReJ3uwUnkUcj9xTRlunlAuCkYJbAy7IcrNm7VAFLxu58TmxityzY8gisi8SWSfMJcPI4UNq4qVRK6Y-jyKteHP0ZKtALJyyV_eRPWx94IiVfFOJ9UraiA4ryitVyZvQoz2gLFmXvqCVJLOSErX6_kq-4CQUeRLCPWIMbK0MqNEzkq6l90nfELPAmyaG2iVmrjBYHAK79ljDAEc5-KtjS9BajOPI2zveGZeWqAsI4rj_B0Hmvwmj56wQq8ZWISIPvEiXxGNv0e_cc2k3XmAt2fGOKdSYeBJisA8TBM_ehhTLjZhYB6dcrgaeLs6GsDzSJRO_bqITLINrb_oqwp4SkoSLIReoN3t03B4rs1zouXJUbOTe3asJxgHmGC9y4ra8_HmVQ9zm9RmG_RRGxR_6E-F_EAhYmGtl2L73__4WrfdoGx0VXY5zVZshzb8dm-nzAkJmX0oN52hBYNPXLEd2hq___TTF7s1pVa2T5pYkOs9xroydBW2xnlPQuNnFyTulTKy0cZ5vd9ovXXql5f5OOGL8wNe3i8l4QXPAVqKWr8Uiq-F_QYvR8jUsavZRRMDiAxNu4nMSVUMYQLZXaChJeaNtw6Js-mMQhh3PHfnIpN-cWRo2z5IMy_2qGtBj2gai-n5BoavQelg86gyHTJZOH4H2pUH5-OP_XFYSqRyhDdCD5INwuwBUIewgibolZzHRUCjcrz1yP7LcOoCAIoe7QPESxZ6sFwNHZR554r7HU8l8w2w6pfzbe7zE2oyLGe0Kk8KQH3T832ScvopXM9Ss_2_RMzHJHt6SFWCZadX_Z5llnQ5s0adtxtQ_C1n8c70jH6HO_Jp84UBotAxOP2mZeqoclsJoN0HmGENh19l_iO76mvjIq3cwAW9z3L16VZRjaWR_kn6WyEtrz1Iz9D8EFt7ZKojupbOj4S3INntTbC4sf20ej7oZ_pdtVYOlrranUV8hcyaE-dUyUYBJvMOh0c6vj7MYKKbuYcxJMBeetPSWTNCmw3kLzgnPZ04sqHYwWVjI13Z4eVYkipFIrcyZ2X2tbW0dv-4hhA-Lvy64J7SH-vPq1vc6XkDPiS3Coj6E9q3VL2tHLzX5h-a6PDN0MHSjF3O_Re-rdX0mAC0-byqEma0gHh5syBflfUJbUXAXJ-7eBf8NOMIt0so6_kmWM3syTqyg3NYvxWWULzNbrJkTXABm-dhoX6a49sZKuAFJnBO-WxDyUYr2LVD1SacVVaKimVmfll_4TdVWc1qggS0eBkqpjTzUJ1PJ1LeLq_Vd1fjGDVHVu5C_s02XTLbJ3TrPd2ouFCeQ3FHpF5RCGV1IJvaZgZJnZDznDpSPqghzFJDMV4MRwiiQPVIPwCrRX2Q_yTqpXS-o8eTCluf3cyMtCo2S4j-xd60ouru5kbFzivbEEFZIQtcPECTQP28NvHgmXlsp7neuYej7drhPB239Oge5t6ju8b7fPsp0PR5mYIXxmG1kVFSrP--pr6nHn02eIE3wZufh3okwC3al2tR24i2pNFz9NhM_28wSV_ELUO9b_uSe1zr5IYXppBZNehNKfVBRtatJzuPm68C-GvTEOMRJxHP49zeLzY94zGaUbAqjJBTWH1bzIhyIZczK2teQVigYyRcc_k95kB11oBJxIBE2nnTx3z1rA1zgFq06hsn50KbZkmSHgqHo2VdcVN4RtlTbkFQ67qhcIa1NrOoDIu7MxqsbdYFRSHiievJG6P6e4Rm8tCnk8cb8a6BwJlmcyGwyuU_KyJO3BLFOfv2edycYoZNf2bAnPVRuK_cj0LQVm7dO3CbosrnqZSrZeFMwkdQeQmh4YobNmRyW6QgTwTTCHEc44D0KT3F5s6a-36qK6ZAnhyV3oy-rLq1e08WFJ2gJLAOOMutaKeCKh53nDp9rekLbg3J7s4yDMyFtZbTmqWlLaqkRkzXqMmmY95vyRCSGZ9QorBFrAn0vfiTVmAcGG4SJOeKODIutoCKei8ogoiRnObbCssxWZwJ_ZrwFtL-CX3gTcyf7WKWfPNslCVDGp30CI4XHYuKJ4Bf-UUpRGf33VMAM4Jk5nCCBLxdC-Z6fnucHU2Ph5RiVXja2y6vZUMKBhjf7h5jTtMUcKH_NlCDHvTdrg9ZRvPzWGHS_lIUKvwh4h4OdEaiBQUptTQIKGZ49jT6cTcJS3kWeCI&opi=122715837)Learn moreReplayLearn more