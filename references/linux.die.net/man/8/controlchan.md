---
title: controlchan(8) - Linux man page
source: "https://linux.die.net/man/8/controlchan"
---

# controlchan(8) - Linux man page

## Name

controlchan - channel-fed control message handler

## Synopsis

**controlchan**

## Description

*Controlchan* removes the responsibility for handling control messages (except cancels) from **[innd](https://linux.die.net/man/8/innd)** (8) and instead processes them from a channel or file feed. To reduce load, *controlchan* keeps a copy of *control.ctl* in memory and checks permissions (including any required PGP headers) before any scripts are called. Also, the default (''bad message'') case is handled internally. The ''drop'' case is handled with far less fuss.

Normally, *controlchan* is invoked by **[innd](https://linux.die.net/man/8/innd)** (8) as configured in *newsfeeds* . An example entry is below. Make sure that you've created the newsgroup control.cancel so that *controlchan* doesn't have to scan through cancels, which it won't process anyway.

: 
  ```
  controlchan!\
     :!*,control,control.*,!control.cancel\
     :Tc,Wnsm\
     :<pathbin in inn.conf>/controlchan
  ```

Note that in the (very, very unlikely) event that you need to process ihave/sendme control messages, be sure that *logipaddr* is set to false in *inn.conf* , because in this case controlchan needs a site name, not an IP address.

*Controlchan* tries to report all log messages through **[syslog](https://linux.die.net/man/3/syslog)** (3), unless connected to an interactive terminal. To enable **[syslog](https://linux.die.net/man/3/syslog)** (3)'ing for versions of Perl prior to 5.6.0, you will need to have run ''h2ph'' on your system include files at some point (this is required to make ''Sys::Syslog'' work). If you have not done so, do this:

```
cd /usr/include
h2ph * sys/*
```

If you run FreeBSD, you will need to run the following in addition:

```
h2ph machine/*
```

## History

Written by Katsuhiro Kondou <[kondou@nec.co.jp](mailto:kondou@nec.co.jp)> for InterNetNews. This is revision 5909, dated 2002-12-03.

## See Also

**[control.ctl](https://linux.die.net/man/5/control.ctl)** (5), **[inn.conf](https://linux.die.net/man/5/inn.conf)** (5).

## Referenced By

**[active](https://linux.die.net/man/5/active)** (5), **[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUbsoR1_v488clVAjSTKRbYkXB51YDIBnzM37BKd6eB-jesOrj2TV4Rll8BGtLIW3qci41XerdeIQ9HbKlYLOzRog2Irw7yAGwJJmOqsunupLd9D07ahYomTC91n9oUjsxfJR8tZCkwPh4HebE2p2t2XJMpHH177BAuCwT0IfUoIOUB24vvew-kn2vh_9sPuxNWIw1kejDMohcbVT8SqXNyc_PCzGKJQ5qBww_QaZHTN4RNN6JNQWzh9MVIN_t4XHUXstLNgi-6BRMq5elkrFIsHd0wV5I9Z4JcF3IUSnoxSri6B77qkzI_5WSwk6qU3DFY41fe0mZSGrNOjq-7PqND2ituVGuhCK9qlwSWiKTeWWJ81WQudjCU0rm1049x95vh1et0wFQmaPGLD-V7xIxrpWjABQH19toad3IhpXKjAE65ZHT6NLbs-IxkQ35HX2ZQ0Pzsz1_DhjqDdOV-SJwoQuK0YsmfCYvyaUyF_WpBb0MrFTPOn5DqVAQxvPtq4T4iqRbzh0Cyv0nQZb0A4KB2063tLxjTMvqKh9TpbWdaX1TbAY9UzRfNK1Fk1xZooDZtrlFaTcBGwiQUZIH80XZ-_lds-RkX-za5ludJ-wxwXjKej1D1_xqhnyZuK0orlepdQD3xX7-kHF1X2V3Sw934EnoBPNT24RzW_DxMCGvZpRLwYLW1FEQ2klMIwqiHP5cexg-JX20_-a6C9ZEK7uCHuFlwPq9iC9r29MKYr9_p4dc8XD77RCUnSooWsOPrRtuUUPz0uxKDIMarru2bilYmxUl9mFoDkYAkXwNVFS5pxZ5x2T3bMBix3d3_b67BTdnGryqVlE_LR3mcQuSBDADC-syRSbejnX3k0lPmpWcslu12TM8qoOSR003RWjK0zZCWePiY0wOS8Kwsqb4Be2sjtt1XAsaG1SfPGKMUyQnmamG5gfXiu9nU3IkHd1OrOb8cfDdsUEpaKVHcPIDYy-oSq-CvTgYeuLHPs4CWDzaGKknO9rTIs8EGHb_-hL4F9qKgud4VPmS56vGzYd7nN0ox2LTGsfZ8rHQUcTaFXb9U7dQ5ip5OeyPS3qxwyYFGEbaF7wzYd8eEyLGjsTk5twtY6037IbX5PTpPnC-82uWOEfIsDuxnz2WUK0c60EV_1RaLdJrMH_8dtf3ChOGMAlPj88ng2cNmqLfVD2JS4Ci78KzbLc-OOCRQ49OIH0Fv_iuoCF7M4R9xVvbRU4jjxzwQqzLKPqBZg1dlQf9evlDlHbc24IaFYs8guiro09_8ABW2KIceoCxPaTv9q6jeefvtCaMHsajv3ykXfj_Wghmk--7QZkwF2521S-ULYu2w9TBfsnGcGRy11INUpCvy-C6MlQzyB4GTgoXRr5DB2llEpzc3w3F3FwsXTX2WGMj4HOt00wvjDwQTP2Fzsng89QjTAaKn5G8N2cyQ4Wg6kAdAGttrIRgs-PGTs5PfUce0QkyU20C5O9HPQs-Yi0r83GHj_quCQZ5CeDjGCsO5mKPxChfTvUneL3F2GZGZDA8JA9hTwiEyqv-0gUWxWOc2imyQFJv0SgdVbYLFMJuU3-7pRpTkuEhsVZJzgErF-qtz79gM55_uyLG7prMHcVMBQ0MA1BniVnBVLwLfZPoHO5246HX1I8d10NbTYDkwqLPZS6lAWL9VR3DCYHYUqKeVtTiZa6LIPidqa39YtPhlKB-6wHPxBBf3WDmW3lHIaRtAsWSEwvqr9ZBglJ8ZsnO9zV0pwXGiBlg21lFAoNmesKp-kfFadg2T1Y923VtmD2LDF--Fgy3z5AOtEHSxIyvJ9cC-iyjDzTJrsE85Th6bOUz2fLAombc6L19odrSYJtqLPGE8CrR97mZ-h_zx46Bbh3XyYXYykd0i4SVN9ztCUEnDakqeeD0_mn0IXcYC2PIVcBpNsODArOq1q9iFfGpdVTNIyR9MzdXGIpZcFT6HpKBQ9VzDcdQFMsyzxJ-awxAztKhuhbhUBYJ-pE7sc3JZzeIUEzH3AnAs5owndJZtotX0OM-xensz1W_9c-2nuTJCqFkbNjaccEBQ7OphcWOUfVPczk_2pG3tCuMAgYKM1d4NeTZCg0ONTYhMZaXJo6YzFKZHtD01V4jG_JQgU7jGFJ2EAqFZLyCapuOCJ8Jndh4-h1OI3H9G3SwvJNgQsH_U7wau75oCQBZzOhXFCOk2NseN-xQ_ZbCs8Mx6fxR3eDYs9tqKmb75eiQ31ogF2AwGlFyFFKQywGEcyX0FB6a7fI38Wswc-u3XXhv-BCpWpXohagpi9E_GnAJW10anHe24lS7CKA8QlUUyBI508A4cYhO-KQhyV6O7LFUTpS3oU2k4TpQP9IWMwz9oYwoE9XUuFAlGTorPW63LmYrwxFSz0TDv7qRv--jEJQjHyykomlv9vHhxTjbv3XfjsYhlR0qril8noVy5_FKx01usfPRmCh3U1jYbff6TgZeeVVCdm5ztYCdRWAhC6-8eB75n8_9K1Tkqva0fPYf00IC_AfML_l1ZQhBMODrrHkBoYv1kRh4&opi=122715837)Learn moreReplayLearn more