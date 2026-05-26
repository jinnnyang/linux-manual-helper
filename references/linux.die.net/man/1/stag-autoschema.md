---
title: stag-autoschema.pl(1) - Linux man page
source: "https://linux.die.net/man/1/stag-autoschema.pl"
---

# stag-autoschema.pl(1) - Linux man page

## Name

stag-autoschema.pl - writes the implicit stag-schema for a stag file

## Synopsis

```
stag-autoschema.pl -w sxpr sample-data.xml

stag-autoschema.pl -dtd sample-data.xml
```

## Description

Takes a stag compatible file (xml, sxpr, itext), or a file in any format plus a parser, and writes out the implicit underlying stag-schema

stag-schema should look relatively self-explanatory.

Here is an example stag-schema, shown in sxpr syntax:

```
(db
 (person*
  (name "s"
  (address+
   (address_type "s")
   (street "s")
   (street2? "s")
   (city "s")
   (zip? "s")))))
```

The database db contains zero or more persons, each person has a mandatory name and at least one address.

The cardinality mnemonics are as follows:

+

1 or more

?

0 or one

*

0 or more
The default cardinality is 1

## Arguments

-p|parser FORMAT

: 
  FORMAT is one of xml, sxpr or itext, or the name of a perl module
  
  xml assumed as default

-dtd
: exports schema as DTD

-w|writer FORMAT
: 
  FORMAT is one of xml, sxpr or itext, or the name of a perl module, OR DTD
  
  The default is sxpr
  
  note that stag schemas exported as xml will be invalid xml, due to the use of symbols *, +, ? in the node names

## Limitations

not event based - memory usage becomes exhorbitant on large files; prepare a small sample beforehand

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXArX06ZVwZuxvG6EQeYHGaGruwBBr_b54myG672FY_iCrChACNbkzNv1jS6ECykuClodI_S0eE4ALLZteP8jpBh4oMFmDXU9dRET8RN-K8uU0ZK3qMiGQc74Om7Ozf9I7IOiAykAZAwLJETeKKdVnhNgnG3YeiUO8ET7HK_HL7l3t3-tUcN6gfXLEs2eQCcnHSshqjtsitK4r91WWeMBIb_QMH7Xq26Oj4W6H3mxCeRyvbMTIQcsSO26cIVnpf2E3OnD5q9pTVEmPKqYuUuByXZMNTWj0UcfAWjVFWRnB_G06pcxud_vJM4t-irRWdL733VFZkmWxJt0s1GJs3ujmKFFKwOR_tIjFJgX9Kjpv4oYkqIpiRKUAdALSpSpUaiUW1WAp29yAe9A3oqyV2cxFWomPlAzWnlaEZuPevzh3Sxer6rqypSsRvah-yVKoEgFBslHidtZ7829yDKtxqCaEwLP7q5W5LRAD835W4jDCfUQRYo3Sj-4rwpHJWuHlvK1UODdrKjbWQb9n9YjcRVbtqNUGtqSmJhdLj5nFMLmyUyuMTTweQbMzW-DPskNUlfIl7jdoiqasp_FMHEwKXlyRaCvgo3E8DeqcM3Jaksdoe2tcLJMZ3A-5iHEykbjVsK_kQOYUA2IaLo3tw5jY6zAFF00AkhyVvvnzD5PJvaJvwrDnReePaPg6-TPPZG9g_1Q2TfSCbd8NvoC5yL9ky3oQhMsliKKV23Bil4SGPyyZI1sbks4A8pDs4578altZ5Vsw_Api9RGNCRibdUvyHAPA9haxxN43F-pZr8PspX9K4v6WYEgDxJSHzKznxfdQMG53Xw6TgoHGquCC659EVfVoKMlq-KIW-lW84P6-z83Vu9YL50ZlHwg447xPTRL-u1m3zpRJ3mGR0v5kgoVBWfodxNDc6qn3AmBGuLgfRnWQ8oCwayPCr6ybD3rVRFndQIPdNZw9dhsMqjm1Wz_xlSfk2opN1b2EKgkngMqEqRiyyQulF0djebfdm79VX_A3BjH771hyrLQk472xDOg-L-y34ZkhkKX0BGGDaj4qsei0NYFbWJc67x0bg5nKzC87fveCNi2uxDs1O4iftAETfnmtX14gC7DhwzAIfsf5vmnB8ES0CBRrH_m5-V-L0kW5UJd_-Npe-B96KrIaqaANOm4GIEI3-o3jWGyL-RPOnUHTVEG0ZX12YdC2gZuAVm8gETPKTe-cOnJ5AhOWaXHvunUmZsEHDTDv7YNf7XF5_2YskJ2wOwJigcVhlIKXri9nvScW86ULkbJw7BtYXs9dvkW4RKVzonMjVdUIo7tRjn_0Q-SwjZzmHWzni0qOvVXqecAl8O_udbpfcGuAWbHwOB9BU3rt6HptRN3uBrPX1mhXrMO2WdZzR-8z5fdSPRmizsT_S7uP38xRbUbNYRcRWkvDA06KbmUrdZW3hdHw32RqhJoWxydtqIgOouk5PKsJvuf7E0rfZGlavWS94KzzHdfUhDlQ3Ao8dhzQ6vhoO7o-1I1aHNYeMANiBc4GUYhJE1x2VIpL93xk8lqvjqsKnA_hf9KB2iBM4HlJh1SZEJLiZZpcoKsB18SrpHzNVk8n4c3_dQ70YCLvJ3Ue9_kt2M6R7j0PhIr7A0EbOfSjsLnU1l8faUC1aXzI6R1NhLavVL-6W-Zge61u2kWPZbL3HxZoHH0MOUGuIThtXTeuH15g0XZ1HMBoF7qdCiH1xFI4hootDiJIlrjfehSjz5RFzf4UW_j9znET0eKfCNhslvh06XxUF7rF9-_fE3-4aA26CJPBKeMDDamT1h6Zfc1XXVSCIRK8Eao0WH1-4QSiMajtl6UaZZcc49LgMZtwxPDJhwCX7OQPyP3Rjx-4qM13JY7hL4--xL1exHQ9hTVE1igEVzcvBK25P5NgGH19qHNiJaW302Zc_8N7EYaY_1ena1xilsacYdHaZ5BnfYTTCj33_woTPRxYcrsrpND0wsdC3rYDCDQ-Jl_pWLYMC8hQhttRJ4OgV___D-Ky1DC3uS2sbdO1CYKynaaz7uizRhaP8t48LW33ThxuXCfTOOQbKBaBCjGFVlg6qx8mHB_Lx9nSk2PY_-ieWc2xT1os7U_zIzWKPPnRIu3hyuP-ZzZbxwtHp3cYcZgR8qwbDmDXuWxzAteiVcRMKrczGHgfOm6fUGNzkTa_SeE1LNvxTYSLW4JQ5sTSH0su7A8khRFjQ53JQa3_lpDw-6_Whv2McsiRzzf97waXZEZJznUtio5xY9e3waGVn7SyNJvMB2fyfJQsDo0kPKwU1YxanRfDrrEUKSAe_D4nYV1Z5lpHtdIUZHSW52K3kJo_fPt5NkoHouBEtdMtts8CACOptVScj3RifjOdnMtjbPOWqyd0Erwoa8L5Wg35-sof6XTiM2mPm5i8eEzJgEPIfxKsDa3vzK0ZMY-L9bu86rnDbyIqgoy7d3kNvSF9cwSi6NWDLWRJl0dJE84_VEEEivdyrMik&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRQ9gcbxGBJpLRb2Zkk2odNYjEBbWD5skTlOxK5OD4aIp0ELoOXsexSyGEgqwcdZVvuyKTnPul9x013OUeZkZb0xcqRSw)