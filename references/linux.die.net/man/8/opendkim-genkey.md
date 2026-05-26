---
title: opendkim-genkey(8) - Linux man page
source: "https://linux.die.net/man/8/opendkim-genkey"
---

# opendkim-genkey(8) - Linux man page

## Name

**opendkim-genkey** - DKIM filter key generation tool

## Synopsis

**opendkim-genkey** [options]

## Description

**opendkim-genkey** *generates (1)* a private key for signing messages using ***[opendkim](https://linux.die.net/man/8/opendkim)** (8) and (2)* a DNS TXT record suitable for inclusion in a zone file which publishes the matching public key for use by remote DKIM verifiers.

The filenames of these are based on the selector (see below); the private key will have a suffix of ".private" and the TXT record will have a suffix of ".txt".

Both long and short names are supported for most options.

## Options

*-a*
: (--append-domain) Appends the domain name (see -d below) to the label in the generated TXT record, followed by a trailing period. By default it is assumed the domain name is implicit from the context of the zone file, and is therefore not included in the output.

*-b* bits
: (--bits=n) Specifies the size of the key, in *bits,* to be generated. The default is 1024 which is the value recommended by the DKIM specification.

*-d* domain
: (--domain=string) Names the *domain* which will use this key for signing. Currently only used in a comment in the TXT record file. The default is "example.com".

*-D* directory
: (--directory=path) Instructs the tool to change to the named *directory* prior to creating files. By default the current directory is used.

*-h* algorithms
: (--hash-algorithms=name[:name[...]]) Specifies a list of hash *algorithms* which can be used with this key. By default all hash algorithms are allowed.

*--help*
: Print a help message and exit.

*-n* note
: (--note=string) Includes arbitrary *note* text in the key record. By default, no such text is included.

*-r*
: (--restricted) Restricts the key for use in e-mail signing only. The default is to allow the key to be used for any service.

*-s* selector
: (--selector=name) Specifies the *selector,* or name, of the key pair generated. The default is "default".

*-S*
: (--[no]subdomains) Disallows subdomain signing by this key. By default the key record will be generated such that verifiers are told subdomain signing is permitted.

*-t*
: (--[no]testmode) Indicates the generated key record should be tagged such that verifiers are aware DKIM is in test at the signing domain.

*-v*
: (--verbose) Increase verbose output.

*-V*
: (--version) Print version number and exit.

## Notes

Requires that the ***openssl** (8)* binary be installed and in the executing shell's search path.

## Version

This man page covers the version of *opendkim-genkey* that shipped with version 2.7.4 of *OpenDKIM.*

## Copyright

Copyright © 2007, 2008 Sendmail, Inc. and its suppliers. All rights reserved.

Copyright © 2009, 2011, 2012, The Trusted Domain Project. All rights reserved.

## See Also

***[opendkim](https://linux.die.net/man/8/opendkim)** (8), **openssl** (8)*

RFC6376 - DomainKeys Identified Mail

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=1&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLcVB1OXZTdHBRREZaNEdSQWdkc2djaHJ3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCijSt8uf-v____8BMNK3y58COAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2OVZabTFMcGpxWnpsaTlyb1NIUk1zQ2F6YTRyRkx2dkFzekNJV254MHoyMk02WldTdnR0LUJLV2lPazFzd045WWNaQ1BjQ3I0ajZWSHlOdmk5QW9xczlOR08zUGVZcVp5UWJEWWdWR1RCbFV1UWJpRjF6V0VSbmpYT2xvSDRsQXJWUXl5ckIyM1IyMk03SGlxRkhPR1A3TWc4elc0S2FXUUJ2eU0wVkhJUHhBYmo4cWxRV0t6cjRGbEVIdTRILTVWWkc5ZjhxRXlLRy1ydDJ4MGtSZDQmc2FpPUFNZmwtWVNwcjcwV2MwallHQ1dvQkVPRU90Y29RaEpmVFZGbEhOYWpYZnk0alFob2x0LVFrNERUTDNRcVV4ZGVVZndUUUZ1TTBzejNXOVlDb0RPMGlVd0g0QTJ0RTNoMVpZRDdxc0ZWSXdkMVN6cE5zX295UTJ1RzYwMHJiVzExbnJKeTM3aDlGQWtRZnpyNWZmM3gyQzZEX2hJcU1PZGsxYl9JY3lqSnhMbGlJZUEwTm4xZnFaYnNDdmhsWFQwWkhZaUFwbElDRlZxMWhKSWo4Sk5tRmM2SHFPRWJ0TDBlbm5XaVBDRTlQbWZzakk3Zzh6d1FIN2VyT3plY0tyME05ME1fWHF3QUZaSmxmSUxZZkpQd3lYM3F2MzRId2JQcGtzSlFaeDRKWmlHa1VFWEJKUVBHRW82Y09iLVFKQjdlbG9TaWdTQzU4MW9YJnNpZz1DZzBBcktKU3pKdEo0dGlHRHQ2OUVBRSZjaWQ9Q0FRUzBRRUFCYXVnZmZwNFlSVWJXWkppX0c1YjhjREpoWWpubFJNS3RLTXQ2YTBjdUZmSjFVdl9OOWoxbm5Ra3YwZkRVRHhDZDVaWldZNkxIbFZ0UHNiMmx4RkI0ajZsTzNmUEN0S2w0U0l3aUFHMlRjak1YZmw1WUdCMVlmR3Nidnd0V2Z6eXFUTlVoaTY5YnY4NS0tdFdSeTZ1dzJ2b2R4ZUhMNXVqZk1pZlUwcGZrXzZjMmRJSEJxSzhOd2dQNi1UZ05feWxFZjNRMU9scmJsUjVHX1BWamYwempMaE5nZWZMQ0VERHdXbGUta1UxTlU2bHRQTGIwUXlKZnFuZEhlSkNKUnBka09KM2FqclRQNUZfT0QyRXVtaF9saGdCEgAaACABKAAwBDgAGh4KGkNLcVB1OXZTdHBRREZaNEdSQWdkc2djaHJ3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-leaderboard" lang="en" data-creative-load-listener="">[Free Plan Available](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C90qXo6EEauqxNZ6NkPIPso-E-QqqyeKEhwG-u8bn8xWF3aOn2QIQASCHifUBYJ3B3oHYBaABz-PLxinIAQGoAwHIA8sEqgToAU_Qu0Hs-RN_CqKO1Y-H9kqLETC7hY2d2EZIHnYhMtFdys6ZJw6hVqebDqu6XP9u_YEa75s_N0qfXkQ1x8dnIH0UQ0Ay8cwZjDgpHLTafJsypmtWjdmiELWTU946D6ziO7hWy74wubNvEns6nVU2iIRudkiRvmeUPccAgZWAXLJiyTo0BKt8S-rQ6k9UMPD9Q86eHN1oZ5UtXQ8tJo0irtG7igkyJoPeY3lvGko9u4CRPaUXcr35udDR4PHyx2r3fAOWa22g9WOd_kDmeLDpU2FYT40ed9Zh3oX2vlvTfaS8tYu_SApyME7ABMXxyb7aBYgFvIbZ51iAB8-bnKYEqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliAwbnb0raUA7EJXwUg5mWwLIaACgGYCwHICwGiDAOQAQGqDQJDTsgNAeoNEwi4l7vb0raUAxWeBkQIHbIHIa_wDQKIDgmwDvjkw4AZ2BMM0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAACh9kASCjkyNDY0NDU2NDQYAbIYCRIC6FkYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIqo-729K2lAMVngZECB2yByGvEAEYASAAEgIbZ_D_BwE&num=1&cid=CAQS0QEABaugffp4YRUbWZJi_G5b8cDJhYjnlRMKtKMt6a0cuFfJ1Uv_N9j1nnQkv0fDUDxCd5ZZWY6LHlVtPsb2lxFB4j6lO3fPCtKl4SIwiAG2TcjMXfl5YGB1YfGsbvwtWfzyqTNUhi69bv85--tWRy6uw2vodxeHL5ujfMifU0pfk_6c2dIHBqK8NwgP6-TgN_ylEf3Q1OlrblR5G_PVjf0zjLhNgefLCEDDwWle-kU1NU6ltPLb0QyJfqndHeJCJRpdkOJ3ajrTP5F_OD2Eumh_lhgB&sig=AOD64_1KRWJFV9X0DuEm1mL0rmx_luMzUw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://app.salesmartly.com/registration%3Flang%3Den-US%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3DPmax-%25E4%25BA%25A7%25E5%2593%2581%25E8%25AF%258D-EN-260512-%25E9%2587%258D%25E7%2582%25B9%25E5%259C%25B0%25E5%258C%25BA-MDF-1%26utm_content%3D%25E5%25AE%25A2%25E6%259C%258D%25E4%25BF%25A1%25E5%258F%25B7-CTIG%25E6%25B7%25B7%25E6%258A%2595%26utm_campaign%3D%26campaignid%3D23834502630%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9061366%26utm_matchtype%3D%26utm_targetid%3D%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3D%26utm_content%3D%26utm_campaign%3D%26campaignid%3D23834502630%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9061366%26utm_matchtype%3D%26utm_targetid%3D%26gad_source%3D5%26gad_campaignid%3D23839785788%26gclid%3DEAIaIQobChMIqo-729K2lAMVngZECB2yByGvEAEYASAAEgIbZ_D_BwE)[Quickly resolve customer issues across multiple channels from one centralized inbox.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C90qXo6EEauqxNZ6NkPIPso-E-QqqyeKEhwG-u8bn8xWF3aOn2QIQASCHifUBYJ3B3oHYBaABz-PLxinIAQGoAwHIA8sEqgToAU_Qu0Hs-RN_CqKO1Y-H9kqLETC7hY2d2EZIHnYhMtFdys6ZJw6hVqebDqu6XP9u_YEa75s_N0qfXkQ1x8dnIH0UQ0Ay8cwZjDgpHLTafJsypmtWjdmiELWTU946D6ziO7hWy74wubNvEns6nVU2iIRudkiRvmeUPccAgZWAXLJiyTo0BKt8S-rQ6k9UMPD9Q86eHN1oZ5UtXQ8tJo0irtG7igkyJoPeY3lvGko9u4CRPaUXcr35udDR4PHyx2r3fAOWa22g9WOd_kDmeLDpU2FYT40ed9Zh3oX2vlvTfaS8tYu_SApyME7ABMXxyb7aBYgFvIbZ51iAB8-bnKYEqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliAwbnb0raUA7EJXwUg5mWwLIaACgGYCwHICwGiDAOQAQGqDQJDTsgNAeoNEwi4l7vb0raUAxWeBkQIHbIHIa_wDQKIDgmwDvjkw4AZ2BMM0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAACh9kASCjkyNDY0NDU2NDQYAbIYCRIC6FkYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIqo-729K2lAMVngZECB2yByGvEAEYASAAEgIbZ_D_BwE&num=1&cid=CAQS0QEABaugffp4YRUbWZJi_G5b8cDJhYjnlRMKtKMt6a0cuFfJ1Uv_N9j1nnQkv0fDUDxCd5ZZWY6LHlVtPsb2lxFB4j6lO3fPCtKl4SIwiAG2TcjMXfl5YGB1YfGsbvwtWfzyqTNUhi69bv85--tWRy6uw2vodxeHL5ujfMifU0pfk_6c2dIHBqK8NwgP6-TgN_ylEf3Q1OlrblR5G_PVjf0zjLhNgefLCEDDwWle-kU1NU6ltPLb0QyJfqndHeJCJRpdkOJ3ajrTP5F_OD2Eumh_lhgB&sig=AOD64_1KRWJFV9X0DuEm1mL0rmx_luMzUw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://app.salesmartly.com/registration%3Flang%3Den-US%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3DPmax-%25E4%25BA%25A7%25E5%2593%2581%25E8%25AF%258D-EN-260512-%25E9%2587%258D%25E7%2582%25B9%25E5%259C%25B0%25E5%258C%25BA-MDF-1%26utm_content%3D%25E5%25AE%25A2%25E6%259C%258D%25E4%25BF%25A1%25E5%258F%25B7-CTIG%25E6%25B7%25B7%25E6%258A%2595%26utm_campaign%3D%26campaignid%3D23834502630%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9061366%26utm_matchtype%3D%26utm_targetid%3D%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3D%26utm_content%3D%26utm_campaign%3D%26campaignid%3D23834502630%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9061366%26utm_matchtype%3D%26utm_targetid%3D%26gad_source%3D5%26gad_campaignid%3D23839785788%26gclid%3DEAIaIQobChMIqo-729K2lAMVngZECB2yByGvEAEYASAAEgIbZ_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C90qXo6EEauqxNZ6NkPIPso-E-QqqyeKEhwG-u8bn8xWF3aOn2QIQASCHifUBYJ3B3oHYBaABz-PLxinIAQGoAwHIA8sEqgToAU_Qu0Hs-RN_CqKO1Y-H9kqLETC7hY2d2EZIHnYhMtFdys6ZJw6hVqebDqu6XP9u_YEa75s_N0qfXkQ1x8dnIH0UQ0Ay8cwZjDgpHLTafJsypmtWjdmiELWTU946D6ziO7hWy74wubNvEns6nVU2iIRudkiRvmeUPccAgZWAXLJiyTo0BKt8S-rQ6k9UMPD9Q86eHN1oZ5UtXQ8tJo0irtG7igkyJoPeY3lvGko9u4CRPaUXcr35udDR4PHyx2r3fAOWa22g9WOd_kDmeLDpU2FYT40ed9Zh3oX2vlvTfaS8tYu_SApyME7ABMXxyb7aBYgFvIbZ51iAB8-bnKYEqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliAwbnb0raUA7EJXwUg5mWwLIaACgGYCwHICwGiDAOQAQGqDQJDTsgNAeoNEwi4l7vb0raUAxWeBkQIHbIHIa_wDQKIDgmwDvjkw4AZ2BMM0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAACh9kASCjkyNDY0NDU2NDQYAbIYCRIC6FkYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIqo-729K2lAMVngZECB2yByGvEAEYASAAEgIbZ_D_BwE&num=1&cid=CAQS0QEABaugffp4YRUbWZJi_G5b8cDJhYjnlRMKtKMt6a0cuFfJ1Uv_N9j1nnQkv0fDUDxCd5ZZWY6LHlVtPsb2lxFB4j6lO3fPCtKl4SIwiAG2TcjMXfl5YGB1YfGsbvwtWfzyqTNUhi69bv85--tWRy6uw2vodxeHL5ujfMifU0pfk_6c2dIHBqK8NwgP6-TgN_ylEf3Q1OlrblR5G_PVjf0zjLhNgefLCEDDwWle-kU1NU6ltPLb0QyJfqndHeJCJRpdkOJ3ajrTP5F_OD2Eumh_lhgB&sig=AOD64_1KRWJFV9X0DuEm1mL0rmx_luMzUw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://app.salesmartly.com/registration%3Flang%3Den-US%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3DPmax-%25E4%25BA%25A7%25E5%2593%2581%25E8%25AF%258D-EN-260512-%25E9%2587%258D%25E7%2582%25B9%25E5%259C%25B0%25E5%258C%25BA-MDF-1%26utm_content%3D%25E5%25AE%25A2%25E6%259C%258D%25E4%25BF%25A1%25E5%258F%25B7-CTIG%25E6%25B7%25B7%25E6%258A%2595%26utm_campaign%3D%26campaignid%3D23834502630%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9061366%26utm_matchtype%3D%26utm_targetid%3D%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3D%26utm_content%3D%26utm_campaign%3D%26campaignid%3D23834502630%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9061366%26utm_matchtype%3D%26utm_targetid%3D%26gad_source%3D5%26gad_campaignid%3D23839785788%26gclid%3DEAIaIQobChMIqo-729K2lAMVngZECB2yByGvEAEYASAAEgIbZ_D_BwE)[SaleSmartly](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C90qXo6EEauqxNZ6NkPIPso-E-QqqyeKEhwG-u8bn8xWF3aOn2QIQASCHifUBYJ3B3oHYBaABz-PLxinIAQGoAwHIA8sEqgToAU_Qu0Hs-RN_CqKO1Y-H9kqLETC7hY2d2EZIHnYhMtFdys6ZJw6hVqebDqu6XP9u_YEa75s_N0qfXkQ1x8dnIH0UQ0Ay8cwZjDgpHLTafJsypmtWjdmiELWTU946D6ziO7hWy74wubNvEns6nVU2iIRudkiRvmeUPccAgZWAXLJiyTo0BKt8S-rQ6k9UMPD9Q86eHN1oZ5UtXQ8tJo0irtG7igkyJoPeY3lvGko9u4CRPaUXcr35udDR4PHyx2r3fAOWa22g9WOd_kDmeLDpU2FYT40ed9Zh3oX2vlvTfaS8tYu_SApyME7ABMXxyb7aBYgFvIbZ51iAB8-bnKYEqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliAwbnb0raUA7EJXwUg5mWwLIaACgGYCwHICwGiDAOQAQGqDQJDTsgNAeoNEwi4l7vb0raUAxWeBkQIHbIHIa_wDQKIDgmwDvjkw4AZ2BMM0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAACh9kASCjkyNDY0NDU2NDQYAbIYCRIC6FkYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIqo-729K2lAMVngZECB2yByGvEAEYASAAEgIbZ_D_BwE&num=1&cid=CAQS0QEABaugffp4YRUbWZJi_G5b8cDJhYjnlRMKtKMt6a0cuFfJ1Uv_N9j1nnQkv0fDUDxCd5ZZWY6LHlVtPsb2lxFB4j6lO3fPCtKl4SIwiAG2TcjMXfl5YGB1YfGsbvwtWfzyqTNUhi69bv85--tWRy6uw2vodxeHL5ujfMifU0pfk_6c2dIHBqK8NwgP6-TgN_ylEf3Q1OlrblR5G_PVjf0zjLhNgefLCEDDwWle-kU1NU6ltPLb0QyJfqndHeJCJRpdkOJ3ajrTP5F_OD2Eumh_lhgB&sig=AOD64_1KRWJFV9X0DuEm1mL0rmx_luMzUw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://app.salesmartly.com/registration%3Flang%3Den-US%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3DPmax-%25E4%25BA%25A7%25E5%2593%2581%25E8%25AF%258D-EN-260512-%25E9%2587%258D%25E7%2582%25B9%25E5%259C%25B0%25E5%258C%25BA-MDF-1%26utm_content%3D%25E5%25AE%25A2%25E6%259C%258D%25E4%25BF%25A1%25E5%258F%25B7-CTIG%25E6%25B7%25B7%25E6%258A%2595%26utm_campaign%3D%26campaignid%3D23834502630%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9061366%26utm_matchtype%3D%26utm_targetid%3D%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3D%26utm_content%3D%26utm_campaign%3D%26campaignid%3D23834502630%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9061366%26utm_matchtype%3D%26utm_targetid%3D%26gad_source%3D5%26gad_campaignid%3D23839785788%26gclid%3DEAIaIQobChMIqo-729K2lAMVngZECB2yByGvEAEYASAAEgIbZ_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVwRscP2kEUaLDQFxY3ifl0jf4R_H-x_QqWyuNjS94tDYUT9GsRFOTHXHGo2ERkd22yje5VReTY1yaxC2FZqmN5BEyfJ2KsXGYcd3Sn-EIIUqAUDTgyWoSdhCIg2TOi3fJe6iTT59dgKDsVBE6rk6glZ2DsjJhv6VkTp7fIckdDccGVKIh2LqopZztWcjLWY3_PP5-HA4DEedj_Jwm13H6pMpZfPX9StE2aVL7LCRMy7QpZ-sUMNv7ae6ey5mjhNGvODS6HJxkzkxQJm5RHL_oQYtnfof7wU6UFmht0JxFuLpbyW9F_tKMQZmRynWm2PuG8N8bSLN7egLMA5jZn1DLZhnfPahbGux5322SalL2YlFm5ERsgRFg2Mc_X8JJ-uKxqS22ApxTJ-N0yd1Ys8GNNq_RYHI8BwnAHcmOqxKcYPL22sN7-JfoPQSLkInwwooQ1mGgD01eF_-eK8QinW8vvHH7raAWYvFySrN5VK9jJPZpyUKseK1YPuIQlsF_TPKEdesoe7sKRAavX5Yn2hkWEXKwIz8YpSrjaP4g3cBHjLHPqv4XISawTjkOOetOrmcxCA3R_IOTG3NfG_Gi9Tg-SLUJMwUqoyRwph_cDTOd5q9SPt2nv6D-Ws6aAs2BHJjajg_vc1IPTNxGR8d8VJ_mln0-nM68rSZfdaICCb_VGJlTzTywBVh4iUJTCZC9I_89Ngrnu0e698-JgeaLL4dd5IRiTUp3u5rSqp6q4ibmh-ZqrE-wl5uVkRUHBd1nqpa3B-wh8flZSsD2Bst3hFiLQYeglWXIQKEbo6HPufMF6euFxsggqv4D0falC1UTI1NcknEFW17Yk3Gebs4jTKIx5E9FKEVzKAE-rR_M51K-gWGHcW2GQ1XSYgQpco5QsZZmQXhF1IaIT3GlBOBXcsyutHb_E5meFxApBwy-N8OFYXP7E6SDKw9kWJUt3h0cPY1yxByhiMO17kY61K7vcS0D7mQDKMsZIDLzqFMKU6OryHMRltLHycdu2DxawE3yuISxwfg-l64v8ba3QSz-mmFIhOUeW9lNJHAh-Pn9DV1-AiuWIShVy-wajm1rK_48lxw8z-4Pjn0X6r9nRs_eGX9TIkpaaWIuY7TaCOADe8M9r87hEY84gHT9R2x8Ee5lnmxIbQrYmVLzOq5WShAZIdfbB7qpvLUMlCzYVlv385PLevLvhzXSfkBWRjr39ZD-NJQKPSJs1OLYJYAvSS0zyn4avjBAAtP9tquzOuMQlJuf2MCK9QJetNRTpXsfAc_f8htXw6M65v4uxOmK1mCV6Q6u504E2OLzuZu_02FmOV-ja22lvKusdUw2UrOgXJ8D-ASPk0d0QNJH8ysBYSJOia7maWku67vvxpflLwLzHkATrK3H4PJ8Px_UXYVANWA6PBnbE6h36-ggZNxclPyBGQDo7Dg5OhiQMTrt68E5GFWXK6VLaJ9zM18PyO-6S6KTX4wsR7fkhT3ebEXoxRXR5-ExGCk2OOaGfXcNLBJGn0Xz6jt05HK2_U8thlkg-rp74S0Swm4xsJP9R_ySG0-B_OYD0gPC8gjmIGtAcfNCQ5vZmORXY4dtk9H3R-k7mjqS-u4H3h4RQbGezC2xc539R7vaI28STZ6RKRC9own25OnTje2bQrbuZ-s01tV8DmG0-Kv7QArw_fd_x4rSJtzeaheasO3FC_VPMzJ8PhgOyUDqspyIwhrgMYiX74TTxSvqvkmADbFrAm5ywUYoMNRLytrKgTAQ9NZuRi2sJRpBtcTpX1RSdQVk7JasRvnQAHSslO10IQoVb-viu_YCfVlJQqtRyzaoI6Nma1IOZ6JHRqXc3L90p0glHR4hRo4vEYEjrKa_9mbCe7Jiu9Efgksob9DlYXW8EQ2orhbopo-4ULthrwAf2KbO7jcwVHyuCr_ccVsMQfADBVQlsplGndZtv0TIsumAXXggIJXBbBx8z6Un2_BcB0LlKM9gHKM_hx-cvIteBZREGBDjw_2XXSlVb_gnRZqtG6Ic8uohT91grEB7l7DrDn9OfvtI4IpvAfNyDhWOQcaqX30Q02jhiL27hk8WRgdqOjjoH5PiyA3jIwtLVLILbsVEyDyOydgICXctW1vOfaUs0q7munL7VGsmyZBWu9DrpavY8YsJ2EGG2Lris5yrWvQUHGpFThBPxbeNYrvyuUh_SZTiW-Gi7t_JjTTgy9Wfr7dH17Kyl88o6V7dFalWpUElyZf2MaY6ENmjOzGdI21v1kWZvlGZ0fZ1Zx2rbtS4qfTAkU8-RuXbBaBc7ylQfCXfOmhkxDhfvN-_BDBMB1UtF6JUZosW-BPJCkWdJzhIyvmdW0jb1YM4GpqqiG79BsADJWWgVJ2FRPwiX_-_guus5cXWKqV4mll7OoC1v4V4SyVvr4qj3Y3zm_llSXmw47IEqtclfSRaqc7uvREOWKDbX3jO59jnfgWFAlNwGJfLZl8CbijYa7IiN2Q&opi=122715837)