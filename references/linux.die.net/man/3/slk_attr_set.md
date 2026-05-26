---
title: "slk_attr_set(3): curses soft label routines - Linux man page"
source: "https://linux.die.net/man/3/slk_attr_set"
---

# slk_attr_set(3) - Linux man page

## Name

**slk_init** , **slk_set** , **slk_refresh** , **slk_noutrefresh** , **slk_label** , **slk_clear** , **slk_restore** , **slk_touch** , **slk_attron** , **slk_attrset** , **slk_attroff** , **slk_attr_on** , **slk_attr_set** , **slk_attr_off** , **slk_attr** , **slk_color** - **curses** soft label routines

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CAYyWExY2oYjU1ZAbabhnQSy3uEi4CLd3XJGhewCIk7qQM3q6OyCqndTzYijsPEN6Mm8fN5HJJUdVMRtQSyOyy_r13O7cmA0GXkPpRcZMqaPXeYcw)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstRAVNgAeHvvk2tDwCMiCOg2p03TFBBEGyld1HnQ5-nvZaBHGN1mIz2__o5H43QzCF9uN7UrLLyP9KdQ9b9gxjNAG0iEsGixwafkfw-oOmkL37lbUGBX9zyOZqnncLgVGaaFKIDQxc-d-qp6_HY-u361tnxVjTLq2dU_Y2iSN8Vk3oRaCmCV-cJthVSDZe4REbJr_HhUtJac7mSzaZxMTTGjXkHzE-7PcEJ9x_T3aMfHJCpyVX5p4zupFPquVBwjj8zet5xiHOnI_gqB3N-KAOOs979-l1CvQWn4o1zSIGce2z0aJiJY7drMGbyaJr2ET2tU6AIMCrPhEkuh1tD4fG2dyl_pP_hIecg2xvi6iCMMG3igjIChMjqMEiJucguF9sYy0pd8EtudEyf-QvQWoJS2RFYWNfHP7k7HmpSZ0cgtYyFotuLbhCLqXOtkZ1cK_m1NT7rPQn3XhUX705tAFobQ36M9mLC7sJvlVwsINiMga5SU7NZUOx5P7ljLep45xUOBiAkeGgBxMV2H-Kauax4XbdmrUzzh8dHJRj2WRWY2_leiHZOmoLm8_mCPbZF5QiX_BDQqJCgI-jD6c55-r_cblTbryWUQyYxDmFQAZWH8rvIuVlNENymEWTqJSY7lq_VoX_-hY0d-tcdzEYyerSwqOoXKhrHXzhbQb1ucdRKIK3duFyo0Q5Wo9Ttga6D8NodAPnbuuCedM5ez6h62cD3EuzXCrvDmjwEm1lDSKRc2xhp3IogSmwaqNGYoLx5qqMjeEdlEjrcUuTEAfyTiekhA8ogXMRKZKIYfLdtpBX-5t3CEFl0hGdB_p2kp-oPOq9tZ59yCc9dmiXTfDTp9RyWfm4xfBDLfcaciMnZHQeZZ-k1t8vwoH-BwhKKJoKfL1a0yYve_AF-qshX4AmLFYCq_vHkxchzknOrqL27DT2HCCYCmf2aGJjhUsq9szo3Z98QBHyUvFJDUHDxOKMtlkGOyhlWzkxhe-UbKFejwWXrb_glcBmECfj1-uFNU7pLRHHtoP-B0Y0qojpEJMjuTwp8cBpqavXsB0tNQIWGZsVv9yfueWTQQEc9xfZbeV9gjVmbv5XY2QSVnNWY43GtI5Vq2AsnmGcvTIIsm6vhUX8O944n3pEgQHdxKkWAG13hpmFhUwiSL1dnLrQ0tj08PEbHuLoEJUIYhziRmi7iNppO8-9ZWxCa3p9rYYaxaYpVSVPoECKo2nU32oGrdyiUu3HkkbmYdtgkGmKN6k0qpGGm8V-A70c9ykxXHzff1IpOi6F2pM08xVPcr8fnZqIsptccU9leYCBpvEnl64CX0pOaZpJ6P1tHM2fv7QpuuGXSTMhtgHStw2N3gl_5yFHSTJDsQtt8IYbfitYmvZa4zzUkLbSm4L7tK405adH3U5pd-ZZ_pdYEgcSGG0wJheHCdx2ni8ur0k-TBWKiFigWvDI-JYTjNw_cHlKpx1LGzQFof0Oxeh8UeATYIuZab89W6OAK1jxcdFugJ8NTR1PuZGOdzCaY86fp3k41vjpZ553TdfjM1zslLIo1VPbj3OzH-lYjygJ0VMjxxaQWiCD2-kDY20iSRZ-7sAEzgFGVE2kIQMtTFH8LagcmLxR0PvxgwCEbH5w_Msejp4bjw9o1BhYZZ5_5juucoX3YA9T55_cyTL16Ste9ulmdm7e-3B_c9ctMRz6x5__X2NR18XzC3f-QtlVPeHW_IyEM&sai=AMfl-YQr2baG4ZHCErkGBVtqUXUzJak2c7WwSfrtVpyF5SxlryCGjl9FoO9ASxkJ0QXGKXZfjlRLDwRwnqVInB4ttKpY8vqog-QnRARwSif90uUBqaOwjTArRVbmJN9WcJ1ifSzVXJTa5BmO9Pl86U8AdbWzhTjD06A9KVv_OKj7xiFm1kD7XzK2xzvm7x7Io-lrKf2zzpmGdX8jtfcSiD_y6PAxrSlYvMC69EEXRX5LXlxw2W4wZx-QQfhMKqYNmpunOnDmNZ02Rzs1OSaffNU-nW10IUvqL_BmCaJ24HAnf37tsTgm-x3FI1xGl8URzkzMdvOr9xCT1-ji9CliSh_KEYg53CnvEQc3rfdjRENdwvSmqAOKHyOF0u1IApyMfquA9LQ27pEiFUBqZs2JcJzyGA2MQW9kb_YSEu35jp-sWu37eLqNawu-cxnql0LYuhtnKwYGPNny7lhjyfKqZVaoJ5knf_wXvVyBsuClZyi9qNgN2xkxWmuIKA_7_mimMi_MN4HN9wx9GjMtojwWrBU7LVZPWHKY4gh2fvNsXaqicn4IfaujzAuAhUxos-fJrrzX_5pckkMbxdJae4qYkl3-uvv45nv8MT9rQSF8ocQ49C8Tzyqi6ikflpR6LEE4GiifR61p8n3i3vcteQmsT0BD8im5jWIzG_cCLjHmyJSHMtPuQBzA9q3nXMkXXuZXmxGGNYno6cUfZkRgWirviF8u6X26zoflZU8rPPoEEkVgffi5vtDnGrmDbUh1vdQyu4I&sig=Cg0ArKJSzBb9D0LJEzAn&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVU3BFCuuFojC8--_TG5SRm7N03LiJyVkiirWAK3La5iyuFLfOe0zepEIbxKd9IXm3jN-gJnOuRlKnQR-2_nSQXOuCv-UD3wAiqZ8mVv6xEVQF2-wJk8EZQmLMRLh-D85pFdhxOPEqhXYksE4STPjvw15tw5vgAO18v8ou_hJifR01eRyyFGrPIb4L00mCZjxg5D8AHZ79wM0k6dAgiIb6QTf3qW3Ntd2wnDbaNQ33yuhBq9ta-l1dA8duTGjDqZ_czYlIwNaWU0k6dqkT0W3vuzDp0wlOBn-0nFltRl-w9t7vIgvBW5SrRnZ_FUGjj_n9q6-aoMqrVitHGJzMW_rmZCD2oNkowSGP4mADPuctSwypf5su8nTB6FGyj939VXwLAdCHqKwCCYzzwqDymFslIaGgAC8zs47aZBNEL7QJJEi9ef2X_BiK2VlRT9P3H924GxslPeLRXBSew4-axhgcnBZCm06FFbAPW4PdpVSAGXw1ewYi-sNpdgTMkw-dQW-nXTOZIA_2HF9nnt4zBjO_E-3gcmrdv9I88nJ_vgaKt3sDB4MaxTy4vECOtvVXX5AGZXJiLL-pmV7SIy7Dg3_VNKpy6HA57hUso2tPPoc543CjmzzD_YWsYq2eAXvrTu42nFMP70xWyHZdLC9q1_xFfKO4q2YxNJ9ZTjX9OEGmFHyn_3YL-U8QZjnwp1UyGUJ1XoZnA_B5Ce-zMgaZ184UFSUS_fplFSmCW3Pt10c7YV86QcfggmwNjyZBf6YOWTmThG5bh2t6CwoLxQ9dIZGxabxuG7QbDzoib7OiOCYIZPPO8WsEG1e6f7MVJ38ONioji0K8JKsPGs_r4xVRDXocFivaGq_CUFwd4ChnPM-mXl77kBclTx89nhdJ9gzzLkilCf18FvaVt1JET4GvNe2Aal11mjM6NcQsGvnxX1GZiJjzILYvsNPtEm2laJfq_5I5MXsmqA1sUKsNUSSr7ZrBsH-Mu4uIbJpvI4_6Drif93e-QpPa4m09Mot02PMgnNOagoBtRX7fEqZA5votDIpN-QjQdC7aU13EvVj4pTx-QdPU-GlFjWLiDJrKWr8NXzyKgmsjue9hENeXUBikJMr_Ys6SFSuIE4oX32tdZoTAef6TdkBcUTQ0ynqXjSFtzJhnSS1oGc3IeOniTHPt5S93qNXuIoCOeD4DzGy4_L8U5ac5SP_GyimXaagjk_X4hNhMHcBgyI0OBake_lsWJZazEKm8s5tY_Et5gVqz_qJlSdhcSstFlTMYBCLXxCOtdG7-OYTSk8qZtae-xUT61lJ6_C5eHPhaQBB06gr4m6zd7DLIff-ZN7T9dy2xtzjX6XkuGACFNxUZzfzv7k00r3YRiNOdV7Avqr-1_MsRged9ZPIFLGXJf7Lqr6IYnmPCgeOlobySXXSsMLDPwvwj-2vVbn0Pp6o7Ymr8bX311E_eNi4Ipt0Q889TKLrvbRpKRUjk0yOiLZrtQSupvkEA461sL71MXfW2f7Xt4c-V0ls1c1pVZrKg-gkVnsmmLSQWQFCkTKkk9jZQh8SfKbX2q7UWZr-hFsX70tdZ0YknjlmVS4I1ISpk0Mvd2fzWt-Sgxricc5DP7F6gw75y50l7xvSbZDbY0nOZYllTrVgFU4c4ANB1bpnK_qI-3QiV2bvZq6UhVZWMLngkekb_PC4IW66pyjzdkzZjrwkhp9sFQ8Tyj8ID28OBYpiMq97gMY6E91jhtej9ifX7NR-Wg50ev-6wF63tEThwIl4o6hMlEPLESsuzb2sEugRU-RiOiCkjRVbUgIwpA-BnEngJMgcV90Pm81aFFx16hNhXriyD8jN-mTHK9W3hoTcqaTQ00m3e-5UI93hIpJsYnpKJVxsKPtWIUj8IrD_T1CD3AMuc2DD43GtB8ja9vyQtqNBrqAAq8D_CQtzTRS-GUSOAXA09A8gZM5PITjUAmYHhdMHp6marAgoOSWLjhNSuyi_GMv7Xj5FffjTCP8s9dBdNRFU0n8XcSJ-4BIgfQnPEe3VLTmNnjbOmWJY4DC9H1Ke9D84Vwx5-1u3kDi8hK4rRqoJFZ_TcJiQeBOlVinvGTDpYw9T-OACz9Hh3qBfkr_ffh9o34E5m9xviSCo4dDPfdZmEz3Nde4_61KTfTlhUjBVBw5dAwLRWutsie1fY58Duc-K9rUWqRgE_PiyKvsX_IKMQUERmm6Qy_9DNOmp6gEsZSfPHi1hiBkA98sUcTBctKY8JNBS9gkoMsEm5SAoBv7nvCseLSMS3rbKrK6otEFH8HvbIp5mGGmlcRzDsWnjvsivwbZbN1qtI_fM2lCHUHipWbjM2t90Jf9GJYKOIOUWIYZmky03YjFbstENRNrhVN2p26jtN8ESseTIa94Z5w7kdk)

**#include <curses.h>**

**int slk_init(int fmt);  
int slk_set(int labnum, const char *label, int fmt);  
int slk_refresh(void);  
int slk_noutrefresh(void);  
char *slk_label(int labnum);  
int slk_clear(void);  
int slk_restore(void);  
int slk_touch(void);  
int slk_attron(const chtype attrs);  
int slk_attroff(const chtype attrs);  
int slk_attrset(const chtype attrs);  
int slk_attr_on(attr_t attrs, void* opts);  
int slk_attr_off(const attr_t attrs, void * opts);  
int slk_attr_set(const attr_t attrs,**

**short color_pair_number, void* opts);**

**attr_t slk_attr(void);  
int slk_color(short color_pair_number);**

## Description

The slk* functions manipulate the set of soft function-key labels that exist on many terminals. For those terminals that do not have soft labels, **curses** takes over the bottom line of **stdscr** , reducing the size of **stdscr** and the variable **LINES** . **curses** standardizes on eight labels of up to eight characters each. In addition to this, the ncurses implementation supports a mode where it simulates 12 labels of up to five characters each. This is most common for todays PC like enduser devices. Please note that ncurses simulates this mode by taking over up to two lines at the bottom of the screen, it does not try to use any hardware support for this mode.

The **slk_init** routine must be called before **initscr** or **newterm** is called. If **initscr** eventually uses a line from **stdscr** to emulate the soft labels, then *fmt* determines how the labels are arranged on the screen. Setting *fmt* to **0** indicates a 3-2-3 arrangement of the labels, **1** indicates a 4-4 arrangement and **2** indicates the PC like 4-4-4 mode. If **fmt** is set to **3** , it is again the PC like 4-4-4 mode, but in addition an index line is generated, helping the user to identify the key numbers easily.

The **slk_set** routine requires *labnum* to be a label number, from **1** to **8** (resp. **12** ); *label* must be the string to be put on the label, up to eight (resp. five) characters in length. A null string or a null pointer sets up a blank label. *fmt* is either **0** , **1** , or **2** , indicating whether the label is to be left-justified, centered, or right-justified, respectively, within the label.

The **slk_refresh** and **slk_noutrefresh** routines correspond to the **wrefresh** and **wnoutrefresh** routines.

The **slk_label** routine returns the current label for label number *labnum* , with leading and trailing blanks stripped.

The **slk_clear** routine clears the soft labels from the screen.

The **slk_restore** routine restores the soft labels to the screen after a **slk_clear** has been performed.

The **slk_touch** routine forces all the soft labels to be output the next time a **slk_noutrefresh** is performed.

The **slk_attron** , **slk_attrset** , **slk_attroff** and **slk_attr** routines correspond to **attron** , **attrset** , **attroff** and **attr_get** . They have an effect only if soft labels are simulated on the bottom line of the screen. The default highlight for soft keys is A_STANDOUT (as in System V curses, which does not document this fact).

The **slk_color** routine corresponds to **color_set** . It has an effect only if soft labels are simulated on the bottom line of the screen.

## Return Value

These routines return **ERR** upon failure and OK (SVr4 specifies only "an integer value other than **ERR** ") upon successful completion.

X/Open defines no error conditions. In this implementation

: **slk_attr**
: returns the attribute used for the soft keys.
: **slk_attroff** , **slk_attron** , **slk_clear** , **slk_noutrefresh** , **slk_refresh** , **slk_touch**
: return an error if the terminal or the softkeys were not initialized.
: **slk_attrset**
: returns an error if the terminal or the softkeys were not initialized.
: **slk_attr_set**
: returns an error if the terminal or the softkeys were not initialized, or the color pair is outside the range 0..COLOR_PAIRS-1, or opts is not null.
: **slk_color**
: returns an error if the terminal or the softkeys were not initialized, or the color pair is outside the range 0..COLOR_PAIRS-1.
: **slk_init**
: returns an error if the format parameter is outside the range 0..3.
: **slk_label**
: returns **NULL** on error.
: **slk_set**
: returns an error if the terminal or the softkeys were not initialized, or the *labnum* parameter is outside the range of label counts, or if the format parameter is outside the range 0..2, or if memory for the labels cannot be allocated.

## Notes

Most applications would use **slk_noutrefresh** because a **wrefresh** is likely to follow soon.

## Portability

The XSI Curses standard, Issue 4, describes these functions. It changes the argument type of the attribute-manipulation functions **slk_attron** , **slk_attroff** , **slk_attrset** to be **attr_t** , and adds **const** qualifiers. The format codes **2** and **3** for **slk_init()** and the function **slk_attr** are specific to ncurses.

## See Also

**curses** (3X), **curs_attr** (3X), **curs_initscr** (3X), **curs_refresh** (3X)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVC4y8jBjujZojkjHw4XTZa7XQa9eDQNlOVZ_ad-aSSTcfD3s0sEVgmTxbQWMcK82IMThw6m4aatEsAxK-TUNS4W_3JBR6whOaKm5QN4RueFVblU36AR5kqF6qh9zenHXrkP61APLLFM4biqPVC1HnY-OmQDbfoY9teDjvmO4xTYx-p-y6aP-RYzTHac8L45rztaYLpRb2VHzBW8glyHhIb40OTLMvpenUsBADQ63cCZGeL-VyE_p_LebEOaQSOB6bGO7gWCcxh-gYm7IgT6rExEtro4sr6cCasnzTT1tIEYZcgCY6EHvT-lncZmajRKe3Iv7eZHdzMoLjk5oLF4_WnZjuosxbDhV5PsYnFyfUtPYNgNeBTUqgHMJ6ss7jfQXIiEgc5HI-ZM25okTgjvYmD6USDA_lM6DE2_CjG7H1Yi-QDQUg7LlZNBvjtoUIs6Ug4bBHJaJW9EmgnUOCmN2uvQSnTgBihK3mbMdLM-yhLqj0_IHfjVtq02qt7zxV_XYsMYpj-LUBCyLU3pc3zLVyeBMnkgMTsT9ndQz6StzhDJcLv18Hi5cpu8FK2pHhB07XES4T6Y9CaNGmmZqEtyWVyRBQ8mPV8Uoy4x9yNZSUM-FcQKMXwz-po_LAx2KheKOzpqjLcKPdyzEH7Wcy6yC8Hz-6DOSlAKUnktNNMYCkAJOtFH34jLx-_O38h3VQU4Xws7_TCIYTV_DeuZ4AZyJSH9kovvDtgU4SSfOUPx7S1q8plXu1r8JJ5triRTGNUR0-IBVOPjf5MjdFUW3AuT34ui7HjUhRK29pQ4_2CM4aEbbHXwfETPlElGg-8VpN9W1Um9w72rb0oc-GZ4hLMP85dMvQHV0YqjIJO8JmbGxhUyhyflaqoPRXA9PnQEWMgRJg6rCV8IdAJJqlUp909phoGjtt649fbcAYt0BFdhsst4r81yBuy36zKnCaxBBiE_8lsB4X6-7_3oKKA4xqLJCZ1sOEyy03Ac7TtnkzYv5AYWsQBe8hmxvLIWcUBwDhSkfLJ3YfTYVMk_WuNBj14j9nG0NwpvPCXgR7h1Wtw_dWFjy-sEUVo7xQRNTxKq2CAHqRbqlYunXUdk0caITvxzWVbyURc8qzdxenkD2fP2SD-TDE_9EdsCJhZhoW50wFDlOugi26_c1n-L1xFCftGzEWN4U5ZuUXhMHxxT_PFcSLJHlU34n38eOl5GLBzJCqYDh4zsrBSBWh1xVB6bGc7T0sX0g-NcAPBqF0nNUpaIVZu6rtskepUNNsgkhSVx-wE2NVPDN-tegzh1jK_CuPb--84gjX_Ysbk0y3i4Msz1qEZHhKly93x1IKZqnsXIJEI4ZS30LqOOp2ldNtJfvFpMMtDi210lVA8OciDM6HYuCqDR0hDtINaRlmX9s2Qp-3A3eDIQK0kLI0jHNuNxet3Jlf_QrCGd46C1EcQtzQb94akZhuJVWV8i26low0hfx2pB1VuoHP1W_gRs_t9IeL96aug3D82IseBP8lUcsVIR0mnq6mbWh3r2EgL938PfCRRMJrg4Fffyh4AO3AWRwGOX6axYSsWCh1MNndr-gcmEL_M_dDgg_YqzMPIKazuJv6fXhM0QuXEojsFiYAOMAvmwGtZWYPWG1R1olRV9cuAzDM6YBekl7GCtfb-1tUnxHVHKHw_vqAtRbNpdEg4KkGPlbfA-m_EWEq3ohZCUvfcwLVsp2wzyoDflPxq8qfFkYDnOOR46vE3XaJSg4J0ciuO52WOlqau2ZMc8Tc1lCNxKogIO9Q_stVcqJ84aqza8s8y4XzWQGtCVjDo9p-q5nmqmBEjWQMWF5TNk5UGPWVKp7xcHisYkKXLBqJD38S9FWtcX9dmfSdRnVJ4dky_b1NKewWkJ6fHbKn-uXeKl1H8q90z19XOYaqipBLNafdLaMO_AMZnNm5mN07QETgd1vX1ZwfRtU20XdfFh1k14YlvSHuQcp87RuxXDNxq8EXywrrhmWUTAd01QDE32Ob3Y7jhjiN-5sxLTGoVawU1fin6g1T3pGKWWiVHkGsRhA-pp0EQ1Nn6T-dcfm79nZcTvai5534CcWDc7SLdaw3xtBFFShekQH1kUhVgMeK4f827XUDAps80NXwv2YgMykJPKE9ZArd14QozxADCmHdjg68vMtxKSCeEwvtpn8jaenSazAUfK7EJ6Pb85Q97JK3EQRyzedtg2X_CvD5KSoJH7HbjOzqVr_vqVlnWeRK_eutfirgXYGrhv4sTGyQZ3I5DiV-lgaQAJVZCesdcvq7xJcvLc-l1Ys02ZXQ7yszBhvKLs-NADeql1vqARhne98rM8oRoSSBj8mIk6-qaxrbN5E4wwPIUjL4waej_EhqJrY4nM44fYr-s4oabCDpjXWXc4AWPnHrY32Y6upqx-36N4HLfCcYfImPBkdbP955XKpPg_7MqOpejYkYNDGU9qYASQ1C7L5l3xvLhs-GCHRH5rD7dKX3wrXMUBeuiUQqIlmwm4Ul_-0fQEd4bCs1f58VjfotMzYlm&opi=122715837)Learn moreReplayLearn more