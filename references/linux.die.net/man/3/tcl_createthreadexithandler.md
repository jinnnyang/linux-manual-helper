---
title: tcl_createthreadexithandler(3) - Linux man page
source: "https://linux.die.net/man/3/tcl_createthreadexithandler"
---

# tcl_createthreadexithandler(3) - Linux man page

## Name

Tcl_Exit, Tcl_Finalize, Tcl_CreateExitHandler, Tcl_DeleteExitHandler, Tcl_ExitThread, Tcl_FinalizeThread, Tcl_CreateThreadExitHandler, Tcl_DeleteThreadExitHandler, Tcl_SetExitProc - end the application or thread (and invoke exit handlers)

## Synopsis

```
#include <tcl.h>

Tcl_Exit ( status )

 Tcl_Finalize ()

 Tcl_CreateExitHandler ( proc, clientData )

 Tcl_DeleteExitHandler ( proc, clientData )

 Tcl_ExitThread ( status )

 Tcl_FinalizeThread ()

 Tcl_CreateThreadExitHandler ( proc, clientData )

 Tcl_DeleteThreadExitHandler ( proc, clientData )

Tcl_ExitProc *
                                                                        │ Tcl_SetExitProc ( proc )
                                                                        │
```

## Arguments

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXfhxxCopiPY4zeHFvwM8FOyVo2yCoiighqDFNbBwX4ifHZcWk1eN7f_5Njmh1SNXt8m9RtpgYlmWqIiUVP4uMfY-0peP8yMtxam1RKhd5vAmDwGtwWkJq8FVkflIPiNeceZ0XyxomtNvZbpuI-8IXq-Jdnq1iOIkmysjPMRZ-RBiggjjF0NKOu0xSRCM40NDKLNuxq_wFCtB3m2ZYLmh2NQV-oif55NbUzQm5wHxKniKpt9R8HaJR292OnOmLMu1gk2gGA7s5xRj5ePIV7bn5J3adOMmhJYeTOK4vgHNHCJyNj5bDIxwumtxR4xuPzRJcFSxmKH4UzLSaloVPFPawLwz-9DneFxjO5cy6LC9N3IF8j1i9gtDThXH7azNWZ4IWhF1p1YNdbUFR1RuesUOU5E7SLbwy0Wk-b45hZILg_AFwS2CcNRmJD8W2JL3BBqedNIRZxEgIjrYcH9DWcoSWoUTR9NBbB5CzXm6rhJXZLGCzh3jh9mLbtqNK2zGCRqTzweau8EQMidpJr_sJKt3KTA_y8l_9gGh6qeRJYI0XmAOFEatquN1Lyr_gG_E1zufGBULv2k1kkKm4lL3V74io4WodLSfGq1TpTPjdpXgi4G1kgl5SdfxMxPyYzYjTEd6ByaQUDcB_tMXARB0opR_zdQWWG5-8TPq6_A2n4rKWUUs16TXMnV6rgoXf7FBHvteQf1zvVIjZc6g4NIS5NeWGBkcFci1XcSWiTBK4TRX8ImcZVnoyYLOzXJZlEAr5UAcDrV_B-XE8szegb2DMfLELn5flBbj_EgFliTcvu4ItTjTiJjeOiZl_05RgkMMBkMEQBUzdw9HPaWVUo8B_BjQrX4gyeLRlwlT6R2zyi2c1oRmSR-gmmW9KiCII5oH05QKDljYEvde8UZeP99gEVP3_ZLwLN5kZjD1J0vXKM4cxSQIcJAQIX5Agw9kb3ShdxOmKDiMjWM8W9D0UGX5zSrGPizsIOv4JNJdxdr_Dq0To6a1Myk5PWLf1M97rjBkLtsdCJZklLQPjK6pOChz5StFQIHiPJXciJAYnkyJA8ZC3KzqSyjInE5Jkq-rJi7l7It8OTKiYSfRJ69jFVje1XRyHWEoCTw6OVQ3dDe5OGHZd-HTwiihbDmoRA-94wkIyn9xSAsm8A1jSkPJHTrHbEyeyjLm6QYboXIQOJiLejEBhck-XmfcXyDaUz_ry4TqTgGUn15ia2XeOWANldJgej0zqywHOEfRaDRrL_KqODykQwHJHFWj2Ap2GHLhskJnJ9woSZ0kB5g9S175Hi2wIGOLvAzWk5BbLCGNBYIc5xY-mP3m5DQkDPk8Z1IhyACnwvhg3_lFUTfFYFk8kh93Hdm5pedvwZjl57s_q4Ic6mXUcPQ_kN5KxJF7-kh3l1aURVuIZ8yaIhROT3nTdLMjbz0keU3Sl6TgheRpBpdEGHcX1GEpUp85D8PupwXGTisx2zKjGSaQ-Tg5dYmjMc4Zya5kodRIjrLGwSXu4U5zLLDUYhV-tIFzd1fykcdVYg3kTW2LdUPJQGghnczp-vv4qVOdzw0t9X1kzEPiyJFJbeThHnWRW43Aj1iuxEN7PWob2A22ZAB39UUQ706gA7MWlZz80tKrU-JcmWg3hx59QbY7a-zluEOWtkN2g5oS5QubYIzf3a6t4DSo3V-hbJa7Revwyw9IYFU9lgcNDOyZfjYYz5Tk4PJ5qmrisMR9t4qvcwiwstur7NyGJi8leXCVcTAVZLBdLbxedE307h9GGEmgf13LjTfMkqZyR6CzYehMS5QrZyzfAbDKBToazSqHA9XxKx0VD9lz2Qy00_mVfImwATUHRDWRuX7CmJEvnnXIMQbnX9DzZcWWmjWZGHdD1ayZQ8dL-s7cLkff4mWSY2iIokYBRarZLFAYRbLpN8Im-NOTaQTiloPPj8-hiD6-ZqXV5_2w58vgf4oAFlY74OROB6eF6QYdRwYF4-ot88o99HXptAcus-q9uZwDt5YtERkDOZ160mP2HliDRK4P75rITpkhRbqqqRzFlCEWG4AOeI18ojX_eWOzcYvkdq7dV50M7IaAbZ2Ovjs0V89vlahLqeARdGL_Sv_sw0IQ8YFyB6B667XKx4BH4H_SXTIuCymbkxKzb7lf4csKzJ4i6aVNxskfcn81HHIPdBWQ0B73lmgDpThGoPCB6HzhDe6a2nHw3_4Xo04V8CgFAs1CCpUvD7D9WJ-m8L1zgVPifrQAUx13WCesSv6uyW9gpN5hJhXwo1Brkc4LgJnIju1snYH8ROOglapQbD0LMawnJ28nVYKSvshkLuw2QwDlK7anvM4vQ1hDu3wI0YCjkrEp6r4VW-CZxqwEOGlJr0DJBRahgZy2BP9867bNmk-_1CwE0uzfZ6dI4GU47vOdvYtom97rjlkOv-xCXvMTLN4fWlQL7EGCDeauMWIvnhYgLJ-c8U8avzq6UOZIkmagAIzAbutR8rLHIbR4WmE7ZIhFlqv1ZTquV6JXWr9trr7Q-rYJMtyAcLih3hN9oUJUlTi6X5qGtubqIec5bWDUSNyHMRgfjBdyrJ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS4gQ4US0AG5l4i7P6_ZO6QKfOmkoFFYXSpS-Tq1GyRN5I0ofjnp56G4WGaA2TVo3y5BFvHQ_VrBQa5btWl78i2oluRqg)

int *status* (in)

Provides information about why the application or thread exited. Exact meaning may be platform-specific. 0 usually means a normal exit, any nonzero value usually means that an error occurred.

Tcl_ExitProc **proc* (in)

Procedure to invoke before exiting application, or (for **Tcl_SetExitProc** ) NULL to uninstall the current application exit procedure.

ClientData *clientData* (in)

Arbitrary one-word value to pass to *proc* .

_________________________________________________________________

## Description

The procedures described here provide a graceful mechanism to end the execution of a **Tcl** application. Exit handlers are invoked to cleanup the application's state before ending the execution of **Tcl** code.

Invoke **Tcl_Exit** to end a **Tcl** application and to exit from this process. This procedure is invoked by the **exit** command, and can be invoked anyplace else to terminate the application. No-one should ever invoke the **exit** system procedure directly; always invoke **Tcl_Exit** instead, so that it can invoke exit handlers. Note that if other code invokes **exit** system procedure directly, or otherwise causes the application to terminate without calling **Tcl_Exit** , the exit handlers will not be run. **Tcl_Exit** internally invokes the **exit** system call, thus it never returns control to its caller. If an application exit handler has been │ installed (see **Tcl_SetExitProc** ), that handler is invoked with an │ argument consisting of the exit status (cast to ClientData); the │ application exit handler should not return control to Tcl.

**Tcl_Finalize** is similar to **Tcl_Exit** except that it does not exit from the current process. It is useful for cleaning up when a process is finished using **Tcl** but wishes to continue executing, and when **Tcl** is used in a dynamically loaded extension that is about to be unloaded. On some systems **Tcl** is automatically notified when it is being unloaded, and it calls **Tcl_Finalize** internally; on these systems it not necessary for the caller to explicitly call **Tcl_Finalize** . However, to ensure portability, your code should always invoke **Tcl_Finalize** when **Tcl** is being unloaded, to ensure that the code will work on all platforms. **Tcl_Finalize** can be safely called more than once.

**Tcl_ExitThread** is used to terminate the current thread and invoke per-thread exit handlers. This finalization is done by **Tcl_FinalizeThread** , which you can call if you just want to clean up per-thread state and invoke the thread exit handlers. **Tcl_Finalize** calls **Tcl_FinalizeThread** for the current thread automatically.

**Tcl_CreateExitHandler** arranges for *proc* to be invoked by **Tcl_Finalize** and **Tcl_Exit** . **Tcl_CreateThreadExitHandler** arranges for *proc* to be invoked by **Tcl_FinalizeThread** and **Tcl_ExitThread** . This provides a hook for cleanup operations such as flushing buffers and freeing global memory. *Proc* should match the type **Tcl_ExitProc** :

: 
  ```
  typedef void Tcl_ExitProc(ClientData  clientData );
  ```

The *clientData* parameter to *proc* is a copy of the *clientData* argument given to **Tcl_CreateExitHandler** or **Tcl_CreateThreadExitHandler** when the callback was created. Typically, *clientData* points to a data structure containing application-specific information about what to do in *proc* .

**Tcl_DeleteExitHandler** and **Tcl_DeleteThreadExitHandler** may be called to delete a previously-created exit handler. It removes the handler indicated by *proc* and *clientData* so that no call to *proc* will be made. If no such handler exists then **Tcl_DeleteExitHandler** or **Tcl_DeleteThreadExitHandler** does nothing.

**Tcl_Finalize** and **Tcl_Exit** execute all registered exit handlers, in reverse order from the order in which they were registered. This matches the natural order in which extensions are loaded and unloaded; if extension **A** loads extension **B** , it usually unloads **B** before it itself is unloaded. If extension **A** registers its exit handlers before loading extension **B** , this ensures that any exit handlers for **B** will be executed before the exit handlers for **A** .

**Tcl_Finalize** and **Tcl_Exit** call **Tcl_FinalizeThread** and the thread exit handlers *after* the process-wide exit handlers. This is because thread finalization shuts down the I/O channel system, so any attempt at I/O by the global exit handlers will vanish into the bitbucket.

**Tcl_SetExitProc** installs an application exit handler, returning the │ previously-installed application exit handler or NULL if no application │ handler was installed. If an application exit handler is installed, │ that exit handler takes over complete responsibility for finalization │ of Tcl's subsystems via **Tcl_Finalize** at an appropriate time. The │ argument passed to *proc* when it is invoked will be the exit status code │ (as passed to **Tcl_Exit** ) cast to a ClientData value.

## Keywords

callback, cleanup, dynamic loading, end application, exit, unloading, thread

## Referenced By

**[tcl_mutexunlock](https://linux.die.net/man/3/tcl_mutexunlock)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVPpZdl5drTkDyD2oJuAX52NkPgwtf5sP9PFkV5QfhdiFQpVFC-ySbcxqWvnXnny31CyYi6u0uF8aks2LrlWhjOcNIX8RZvdsygg0an5OQyJehu7TgbcNcPL_0VboXC5SfeQKPAj6kdQAxrzcOoHuCbHg1xcwM7AWqQlMdmJ8viiO-Mq0Nf7qF4bKgOchhYNRaLPtNjB3NgD4GA1EQ9I_y7QiNJBl86_rEAu6Wnm6MOs14ix8_XxR0Ml_bpOatKktiWjbv8Lhtheg9BYoNWiR_C1AqxS0NPOgoScSIAXgo4neqgMbbeYzivA23G6X0M51EycANd4risRQIt05iEh0GGws9qKTNaBfYjLiJlWDwWPJo9fbloTupzP7Wr34B28hghGg3-m2pNuOwB8RLAQiKC5J1cqYCVpSeH1mfw-1ucCvO0kCxD4yTWJEbxkJ_BuOwuZcTvmmqBi-WPV_FOp7YRd1td1B0AgG5SE78wcX08jziLNEe2D_TBZRzRKuS-Uci_2kxjjbpLpl7wrOoeaSGQSZvNUZ1x0s0Desl5g2wB7_4TzJtd2vgYttlGuupWAIzy-pk9CrZMTOrg9QtCldmaQ7VBKtD-PP4g_qg7qBJClJ8jxVq1cv-XlZH7fAwohjf2CezMXvguBiwpjAsMwtZniE07hOHkiYStkwOPW3gay8GBltVrOiGtqVDy-DAyscqsgThOwQNtKubDXZCmjcynX09JhkQ3QonBZ90gIwVMqKJjXkIPZxIDAVIAMygZExLZ_sXoq50yxW0f6faU6pLQX0v8Klz6nJKRPfDuBjw9a7dWI2ru9E66RlD1BMWfQdxxNcb_1pM8Qsq5P4uBr8ATFyk6t7o05VEC_3ZqI5yTuniw6EBJsYOrtkFhxm3eNWE7TlxKmMHw6P6BdkFsjrTiSVxr8Q2Y5ZbTrbSrR_1kiL6OH32UyCKYWVEG5tvKOuhpHZqlBvX555tLjayGkZn2fuLIZlHAItiXRqE5SFmT4gMcfkzBdJ-KVLUt2HfBsGlNSWAxYF6H0K0Mxn2iIFsOnmsZTgd5h_sWf23vCqKZAO9ahHvRE302PeflyLDJ2yOPu9XQ-9RW9Tu5kM46cNpqcnkrZD8-iBy3ragTCv540vjIWpD4iwPWxtk823q72-ZNE7gqHg_dqgX0-JKV2PiJrocQ2MazKmNhIFwzHF5TLNIFue6hC4Xa_wy7BRG7yBxCNG2ZHNb9JSvjXUGrT4eDSbB4VifP4b87XJ4fj8GMoYmzFI21JwsC7kgWUZw5A5Edc6rcdhcpTC4_edDUXV2zvNgoaSEP6lSseTKJ9jot_kBUSDaqJTVnbG3u9MByHYpLdX-t9b2ajd8-I9Xn9cnGJf5BX_uNf5YQHL46OP0sOMq6uiBD67X2Go2yaxp0EDWdJwWkEPaWyR4Eheuc2KR1a7jPNnayg3VxxrfaNbSf7GPP9tjvsDxWLTtVtAEGkSRGyEi2HXA-POm-0kfxJ-4QOaQbfFVMpwhEYc3Q39SiYLFq10uoBwi0KxqbSJKJOPOrVS9fooINKMoPwOFdecOEfLKFDJSXwHD4aN4jKobxmtFxSd49eZjbkbk9GlHZgkWxy-kmmR20suX1vPxb9OoVwHbmvTcrlqoC7dnUb1xSlY5zoIPbEZmUbo6K84BHEvTygOl9ZhFEk0vQ_MNsSszFwr-4B4_U25PaIdnCTaemhZWe0fz0VUx_HIEUe2xnFmXmBeXpfEzldoi_XLw_txzrM_75yrK7Y5djuz9uvph4kdAXZeXtvQ9Iwc9avd0Y9naDOkzrUvNvKVEib0lnK577VmF-yobcu-iLeF2aChy2QY2oZQ9y_gAfIXceIK9Wko9THnLM7zur3T7aWKSTQl7IUz7A_8KoPTDKj7yCY82qP7_sGPpAY2ib5b2-5zDzYxqRdMNWDaXzBbie-lxd5Jmv2Ytt9zu_7f60WXFEUKBogipGnCVM0G28q16VENOCd2dNUlz-UDRa-0C5XBBUOPWX1g8uotBNJH-R2Vd6VwvqV44ZglXAB2S-1mg0kzG7MZuqgsGj1gInqAcG8V2WuzcbyJn8m-yzS6uyLtOgPSOfj-0e0mezHlvrDM2s47A8l0qei12nbHV2ZoZYFJNA7SxzOepbL8EKH-m69et7iNh5W7Tep8WJcz3nW2Bxl1VSgvAGMTTQmhJkM2Hi_cM6zZDdKd-pKuoeosQg2ww77n02Z-DnsoUCeLQpP1dbHs3vGTlgqDtJ6PNEU_YcmKNacXwd_6r0kIq_E919SCPdoAYKO0DXm4IjfTRQQsrz6gdRZ7Clrvo89DloFTWiy3CjA_u6B32jpD8aqATLIfoST5RgYoZg4umQo1bjMYqlpW1W5P-E4YryTdg5Lid7jzp-KWdlDVr-UHBpfi5qWKFAKIyDeoZW1NcOcMNP-So3sF_fM1H4SI_uDlVTmg_wgBnw_efquaihG9cEfNR8PgYme8jGm_Anuc3EeAVLtJ4Xrb6BFMxdCA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTjXDx2Z13XJjyY3YkR8urC_1JjXJZnawgoueki3H_12_oQL2pLy8X1YY0TLyfSfnene0EWCp6l8Homzt2XLtTgmbPAyw)