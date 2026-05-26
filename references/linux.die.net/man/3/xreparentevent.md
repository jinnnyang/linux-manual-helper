---
title: xreparentevent(3) - Linux man page
source: "https://linux.die.net/man/3/xreparentevent"
---

# xreparentevent(3) - Linux man page

## Name

XReparentEvent - ReparentNotify event structure

## Structures

The structure for *ReparentNotify* events contains:

```
typedef struct {
```

: 
  int type;
  
  /* ReparentNotify */
  
  unsigned long serial;
  
  /* # of last request processed by server */
  
  Bool send_event;
  
  /* true if this came from a SendEvent request */
  
  Display *display;
  
  /* Display the event was read from */
  
  Window event;
  
  Window window;
  
  Window parent;
  
  int x, y;
  
  Bool override_redirect;

} XReparentEvent;

When you receive this event, the structure members are set as follows.

The type member is set to the event type constant name that uniquely identifies it. For example, when the X server reports a *GraphicsExpose* event to a client application, it sends an *XGraphicsExposeEvent* structure with the type member set to *GraphicsExpose* . The display member is set to a pointer to the display the event was read on. The send_event member is set to *True* if the event came from a *SendEvent* protocol request. The serial member is set from the serial number reported in the protocol but expanded from the 16-bit least-significant bits to a full 32-bit value. The window member is set to the window that is most useful to toolkit dispatchers.

The event member is set either to the reparented window or to the old or the new parent, depending on whether *StructureNotify* or *SubstructureNotify* was selected. The window member is set to the window that was reparented. The parent member is set to the new parent window. The x and y members are set to the reparented window's coordinates relative to the new parent window's origin and define the upper-left outer corner of the reparented window. The override_redirect member is set to the override-redirect attribute of the window specified by the window member. Window manager clients normally should ignore this window if the override_redirect member is *True* .

## See Also

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVh3zLRj17LD4TLkpFdFzPDSBTw_b00RKyhC1PBY67NF2K36-qWgio--skDp_SBcwiseivXWiKWN6T-oOmQqB0Oz6KiAJKJ_44LP_HLIv-rk_1Rg1f3DUBs5RkfJyaM56NggQXc6rHMvkkbLZ0C7Eueyg6JVo6lSNFpr53fVm_puTkOEMCtMtKInE5vro3NmWtWPQfnYattnRBWviJdRgP3ErNqKLbPEe6-amxHmCyafUV0l5XHcTT-E-5YqYQo8TY_AGJDdv3sIk_9LMz_eS9VV61GC-Inrv_T0OH9STech-b4fTwUwsnxW165h_OejhyTJkzhGg43ku-FWQ-joy1Yns6Ga0-LX7BYUh1rhqWbZ495awfPEtuo-rb1Nen4WIpvRkMeL8LadCq08iEOc628iuS0Aoa4XLEOoIuD0C4V2ALAfkw5GDbRJGF7BZD4eeGcm1-nsC6YLX7h5GE2g9bfM7f4n3BFZ2awcTyBSZpsddKoHf392Ujxr8fTgKB-M6iexoDNMjrQ9bWJfMYYQu9V8MMaXy_fML3jh80n5cwZ6n7QCDDUdipfRHu5Yath3XW5INM-RP8enq6PS9tKkVahc5RYzHL0qDsPqHMp8WOjvlmIdxtBQ4_og5yQZEcqvoM_3nETbEAGQBUJYGb5m8VV5YDJI3Id35YYi3LaVRDKrt6G_QYP6D4lHaBfm5ABRr9ZSZlYpXEosxXU273ad4aJ2bgOOqn8gvsPdEwQS4H85TqsMIY2LIsskHXLHXAk0z6UAvsCe3JpK1cQ99uiVp_YKJj5lWnbHVn96dZOeTvyyilA7j3-AmX9CZkZlpEYMPUO1TEtAHbk60qFJTJaIGL2QWB67Tj-r_cp0eSow813JTD1REOi3RCBD9TDyox9xblpgMw4EZ_8eqTKEDoyylh1z_UDJKi1DReL7bZBBYFtNikJg-SThwbb6-6JR8s7j7SR28tOeocfQ5FCBl4BD-yrveNSoxsVwEfP4g9J-yFh9yLVthLAwo7D-2_2nPYXgeVFtFpRWqHAvEU1mQuOSOezLkJf2E2BhbqvS7wxPz9VnM98p_WXOi0w5BofsbI9mU-4uSpwFId7GT8uadlWpawGxGNtLoKmrVCakTJPlotAcyRfAZ0t8a5N8FbZlksPPVxnsjbXiTBR_jnrOWZ6stimznvZv_ZFhk_9HbxBRGFptxko0eXjOTmBQyQ4oORRG_M56eVPWrF0QFjW1VVfCxibnCjMNlxK7F7JH34j7uVWdLsPQ_xJ2BrRSqOMbbN0gD8tdE1VwHWq8zispBGYVjDC0ssjfGYDrF3egFeNfriPtsELbQFG7VO9GcpS9tbK2SE_GFwXVn6TyiZvaLtQ60gzztl-5KqzFvLOYi_CNW-j9kxiNXv0BrMNFHyFVsLQ4iAFjA7-2Pqge7WLIEzX-kwkDwR-XWS-W3ZPn_IphPCFasXkNpCQnKYlOaoyN7sQnE76w99bsrkBAEboCEd_0DQBN6hUkT-4q4_pQkrwe-KbZvU0dnL_oYLi3m7yrfFdHorwsvXqLodwMgtmXay07CpZygtMSOgSPOBzgnrZSJysUl5lPFEIdkFAP09RXa2GYpY-b0jVM0TtGtqejEdFLlIGWETmRQsBbSMhFRommj5ilkxMRGr2QgZ9_2ZhsKPPGOZSRlfgcfhtGSRLM-vgK7mt01uO9merrM87w-eZsHJALyoXeYMfAc885A-hCNa80Valky1-dG_nrVVx1J-TOoRPvbmdkTogvICKbAhYYthE7GPHNUPeQVjBovKNBXWppHdVOW3YwzVmCs5U8LDozB7NuiQ_bz7lL-eBm6XhjhnD2CAR4eMIHLmNU3FpSINJ6yds9RVmG4SxmonwAu7KK5ifG6F36K8Whi043EJmcHCmyoL4gb_RJGC18OUBIy2p5gl_BEQqrjoi9wZKpVIg_MLrzI3UaE4lF3IMRWZT26Bc8nxi1BqYKUy2Bh3IhT5waB_-9ZiKG7yjReMqvqRbUsOHEPtyQHE9GCW9j8PePoygG0xk3Zx1D-VUlRmgJTipIcyniZcL9eryTFWB5fABfYKRdFZ_lt2QpwQqMqYO9Y4JDthMzyDhTQY_6a94pGVIA3HQJc6JNuDFnWyTI9nLXSt9ruFntCi9vabR7I1GZAQACC4DIH9HLPkG1Cj4IZgbIs4Jy81yD6qtrLWVjNLC8N2KSj1bdoJawU2jVoOhU1rRZAIYHQ0FpiQaK4-v_xX16UpkfaRod6hKZunMsyyCA82uDTMWOi2uHi2DEbnqY7C6NUQ76zW3SwKE9h-2mq9edL6JzKzFdFplBERoULNWXyxYtcyjwjLKU0KC5QfSCaU9UJvT6sHMPOtUJKYl29k8jqkhRH8dHRSDMPF78DN35ZIMw4apxaezNTfseaBeWkWBRVRtiTtQIb3Ml9NNrfcEeHihSUvC_qkpV1PnRnNw4TDM9FTA4D0X2tK-Gf6otpNZuhmkE3EAEjEHtPQmBK18dY-vKIAMYc8SbVgtRqnWMkoSdx_mYaLq_f_LC37vBSEVKEh7VcgjoYGwqdxN0FhhYFTBtKw4nL1MftCWhCkdlTjBoy0asd7vzO-dnx0EPAJRmsUU4md1hjq9UMcCtbUZtpVgZYWc-9iXUJyQxNLDU2Wc9HhdHZiEZVOwBt071xuuuWNxpDDuROqQ2jMYFQM3pcDnADWLGIk09873odH0qNu8qH0G3iL_DqO-Lfn_TvAPuPDOawZaHEk3iiJlWT3GIIIbDQR4vJY4fPNvCmVigCG1kCXGHzKvlDjjCml2mfgcdAjIjL28lQWpsexvr9rITtnJiGT4nFqGXkkpJRrJZStjS9_Uymey09yziVV-EDg&opi=122715837)Learn moreReplayLearn more

**[xanyevent](https://linux.die.net/man/3/xanyevent)** (3), **[xbuttonevent](https://linux.die.net/man/3/xbuttonevent)** (3), **[xcreatewindowevent](https://linux.die.net/man/3/xcreatewindowevent)** (3), **[xcirculateevent](https://linux.die.net/man/3/xcirculateevent)** (3), **[xcirculaterequestevent](https://linux.die.net/man/3/xcirculaterequestevent)** (3), **[xcolormapevent](https://linux.die.net/man/3/xcolormapevent)** (3), **[xconfigureevent](https://linux.die.net/man/3/xconfigureevent)** (3), **[xconfigurerequestevent](https://linux.die.net/man/3/xconfigurerequestevent)** (3), **[xcrossingevent](https://linux.die.net/man/3/xcrossingevent)** (3), **[xdestroywindowevent](https://linux.die.net/man/3/xdestroywindowevent)** (3), **[xerrorevent](https://linux.die.net/man/3/xerrorevent)** (3), **[xexposeevent](https://linux.die.net/man/3/xexposeevent)** (3), **[xfocuschangeevent](https://linux.die.net/man/3/xfocuschangeevent)** (3), **[xgraphicsexposeevent](https://linux.die.net/man/3/xgraphicsexposeevent)** (3), **[xgravityevent](https://linux.die.net/man/3/xgravityevent)** (3), **[xkeymapevent](https://linux.die.net/man/3/xkeymapevent)** (3), **[xmapevent](https://linux.die.net/man/3/xmapevent)** (3), **[xmaprequestevent](https://linux.die.net/man/3/xmaprequestevent)** (3), **[xpropertyevent](https://linux.die.net/man/3/xpropertyevent)** (3), **[xresizerequestevent](https://linux.die.net/man/3/xresizerequestevent)** (3), **[xselectionclearevent](https://linux.die.net/man/3/xselectionclearevent)** (3), **[xselectionevent](https://linux.die.net/man/3/xselectionevent)** (3), **[xselectionrequestevent](https://linux.die.net/man/3/xselectionrequestevent)** (3), **[xunmapevent](https://linux.die.net/man/3/xunmapevent)** (3), **[xvisibilityevent](https://linux.die.net/man/3/xvisibilityevent)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[xclientmessageevent](https://linux.die.net/man/3/xclientmessageevent)** (3)