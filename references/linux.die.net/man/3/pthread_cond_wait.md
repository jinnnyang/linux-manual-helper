---
title: "pthread_cond_wait(3): wait on condition - Linux man page"
source: "https://linux.die.net/man/3/pthread_cond_wait"
---

# pthread_cond_wait(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

pthread_cond_timedwait, pthread_cond_wait - wait on a condition

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNdkN3WlNQdHBRREZXczhSQWdkSEpZTURBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES7RAK3hBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzRFBJem1MYmJtVkdtTHJKUzVVSjVWaXNYMy1nbE9NQmNremZNOGZTTS1qUEU4d0lmN09pWDNnUV9MSmhhRkFTaXZ2aXVnNXhESXdLSURRS3pPT0lVUnhfYVZWdE9GUC15dGhVb21jVW8xVGtwZ2hseENFeWN1RHlLNEFZdDdsdkhVWG1MVE9PYWhRakQ4STRSWDhhRENkZXJmbnZmMEF5N1J4cVdFRDlsek1KMXdJb2U3dUIwam5hbDFoQW5Ta0xHTnFkZHVnS3NBczZtd0hINDZuZDhtYnp3YmpJOW1tRTc4RjdPOWg2VGpGenYzUENoLXZ6b19femhpdDdWaV91MF92cHM2dVVLWUJMTE9CUzgzd2gtXzhnb1o1cnNmSmQ4T2dIV2szaENIZ01fWmFtcmx0S0xqdFZRZHVpc1Fnd251MHdqclB3a2EyRXpRdWFxSUFSTnF1RFBsUWxUd1ZwcnJ4Ul9fOFZnT1pSNWIzXzNRRGdmd0o3WEN5OG93bGc0QjBfd2d4N1ctZmpjeFZnSGExMm5jSERxM000UE41U2xIU01YX1FDWVhMTWVqeF9DOTNac245NE1XMUhLcFJTVGRhU0l3REdDZ0hiLS1SVWNNdmQ1aVlXbjJJUW1CUmZRZTVqUjZnRnRSdWlnMHlFaUd2NWduOEU5VDdsX0FpZW5xN0w1LTVfSE1ETGRIcV9wWXFpN0UxUXpaNjhyOTlka2VxODFxYVZFY1RwTVk5cDZVWXBPTlpRZGFQNi1zdm5mQ1RPR2FJVnVrTWY1UFZHaloteGxtdk54aFoyejJjQVhrR2hRd1Qwcjh2ZVVxdkRCWWdGZlo5akY1eml0SkdvQUNfMzM2V3EtTHZ4NWswb2EwTGhzdng4b0ZwVXdvcVBLdmRPZFZBNGx0RjcxMVptc1RnV1pQaVRuaXc5Z013a2lxRjZwb3NObEptVlhZQS1IWEVwVTVoa01YZjd6RkhOS3kyUkdhT0o3cjJBZXpqcklyRzhVbWp0MFNyWE9NZGFjS2hRQ2w2Q2gxZDBFNGg1QVIxZEJZY0p0akVra3JRTTJuVmp3cHRHVG0wbU90bGx1STRlNzlQcXBqOEVsZzlCeUhXY0xuQU04Z0IzSUM5NXJ5bnZTQkRGSlV3SHlrZzEyY245dVVSdGhON1dlTGdDX2pyeGJST2xDbXczWkZJVXR6U2tQMzFFTDhrekhNeDVIczdzZV9zN2dTU2tvWUdHNVBzV0dxV2g2NzlWNVJLYUpUYnJabmhzaUd5X2g2SWRGbEtadzZ5UXJ6TGRYVF84M19Nc0J4bFBoMjdOY2ppS2dfTC0wNDZGR09pWUhaMjFnNXVhNFh3V1kxUks5WGRfWVhueWQ2UEg3VDNjRDhsSlJvaG1FY1FmX2FKXzJKdWxqenN5QVo3WFdlUlViaU5lamRncEl4MU5qZ1lqMFB6NkwtUnY2LUpYUlVFQTVzdE5DUXZJbkJvTnVxYkFIZThNdU1kWUpKQlZ3LV9PalFCZ2Y4LUI2MlhqNmpoam95cG5HLWNnNkdfNHg4VmlSbGJESThoVDNUNHpyb3BTQ0VORkhyOFdnYVJzNE5xNlllcHZ0Tk1hOUhNZE9Xdmg5V2N5enhEakN0eXhOY1gtUXdaYlBxY0VzTDdZWWFEby1BbEQ5Zi1sOWhHRDJmb1VDMmF0VmdTWTZOeEt2QWpIWW50TzBpR3JPMmZXWmZycmhuSXVuRmpuMzNaTXU5TDZfUmdrdXBMa0lOQ0hzblJtT3VveDV4TWIxX2I4b3JIRkliZFFodVJmdUI5Z2VBQmVSaUJMZnZfU1hBY2JpUEh1R1ZZRFlDam44ZHZsWHdKWXpfdzVPd0c0eXd5QSZzYWk9QU1mbC1ZVElpeEhXbjZESThlQk0xeUtvSktTcm55WTUzNjFmQmtzSWpfSEJuNVFXazJaaVotNTNsVzZ3OXlOYmgxMWNNT0tsSDR4UWV5SmVSVjBHSkRRREFPNVFmSmRPQWNBZ3M1dU1yS29OZlNEUGNRVENOWjBJdjA5enJIYS1NNDY5cVpfcUF1QktweFNRRlhPTVloTWdadndHMXZ3TWUybVhpLTNaUWtIVmVFMk5kR0I0QjNTcVFIYlpUWHJVeEVPcWI2dFhpR2YzOWxjVGhreVI0WXdPV0c4WDV3VDJROEMwMkhWMTB4TW9NZ3k2b1pWQnNpcTlCOGNfc0N0bklETHRwOHdnZ1ZkeFlxZjFzZHAwY0xsYmtOdi11MzFsNU90Yk11RlNDTUdUTlNYTWdWaGR5T0xpQ25LWVJMWEJDSzJDR3RIOGlOYVBWaFNPUjFGV0ZfdVFWTC00N0k0JnNpZz1DZzBBcktKU3pONUF0NUxIQ1QtckVBRSZjaWQ9Q0FRUzBnRUFCYXVnZmFpbnlLNU1HRzZWX0FaaWFyME9EN0dyRkVFcWkxTkNhWmNUYUkxUjNKQ0RhRDk3MVBwbkdzQTZaTTVLNGtNTUhFQVp0cGl3enNJa2U1ektxWEZvVFdJci1ITllENVVhel9UOEs2al9TTi1NdG5oOWNrSXU2Ni01NkJhT0llVFcxc0JJalZyNEpoRDRqVUFlVnZZRGZhMHQzZzhFaGdQdXNTTEJyb3JOazMybGx5azJ3WkxCMndid0VBbl9KeXRRa0pUQ2NmVlJQbmI2S0VTaGxkMUFYVmVMZmNTdTRxX1FCZEFrVjMzT3A5Ul8tVU42TXh0YldoQ0Q1QW5JRTNQcHJvX1dHTEktbFRUUnV1MGRrTlFZQVESABoAIAEoADAEOAAaHgoaQ012Q3daU1B0cFFERldzOFJBZ2RISllNREEQBQ" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CT4pmzVoEaouoN-v4kPIPnKyyYJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCOjC0O-TCgz6oAwHIA8sEqgTjAU_QiyDfQBMasJYPVrRaL3PdiJgBABCm2qp_MluMVLW9TYQIvLeH9JZPmEP4qA1dWXwrGnj_GVg12pylfJhpx1XFc9DB4zR-QBDCu14mJQmoFTnzHIzuw3Ha34AlbkRQ-FhQUX0a8MRccIZP5K1LioQBXZFO6vKNcaeGnHS5XR1Q0UcrEDFSoFZFmOsMSO-cmXSqAHIW3jjbvT8q3Y2LF1jaSOTLFwu0YqDzX0LC7eAlRsReZ9BcJiaJ7ltykJ7i_qR9Q9ask5aOPz5IVI24lbVInCKGpcLiv0SXSXYLEslyMYkVwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4KHBlI-2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMItNTBlI-2lAMVazxECB0clgwM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE&num=1&cid=CAQS0gEABaugfainyK5MGG6V_AZiar0OD7GrFEEqi1NCaZcTaI1R3JCDaD971PpnGsA6ZM5K4kMMHEAZtpiwzsIke5zKqXFoTWIr-HNYD5Uaz_T8K6j_SN-Mtnh9ckIu66-56BaOIeTW1sBIjVr4JhD4jUAeVvYDfa0t3g8EhgPusSLBrorNk32llyk2wZLB2wbwEAn_JytQkJTCcfVRPnb6KEShld1AXVeLfcSu4q_QBdAkV33Op9R_-UN6MxtbWhCD5AnIE3Ppro_WGLI-lTTRuu0dkNQYAQ&sig=AOD64_1zSncaOpsPL24R88CYG-nBWwtzjQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CT4pmzVoEaouoN-v4kPIPnKyyYJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCOjC0O-TCgz6oAwHIA8sEqgTjAU_QiyDfQBMasJYPVrRaL3PdiJgBABCm2qp_MluMVLW9TYQIvLeH9JZPmEP4qA1dWXwrGnj_GVg12pylfJhpx1XFc9DB4zR-QBDCu14mJQmoFTnzHIzuw3Ha34AlbkRQ-FhQUX0a8MRccIZP5K1LioQBXZFO6vKNcaeGnHS5XR1Q0UcrEDFSoFZFmOsMSO-cmXSqAHIW3jjbvT8q3Y2LF1jaSOTLFwu0YqDzX0LC7eAlRsReZ9BcJiaJ7ltykJ7i_qR9Q9ask5aOPz5IVI24lbVInCKGpcLiv0SXSXYLEslyMYkVwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4KHBlI-2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMItNTBlI-2lAMVazxECB0clgwM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE&num=1&cid=CAQS0gEABaugfainyK5MGG6V_AZiar0OD7GrFEEqi1NCaZcTaI1R3JCDaD971PpnGsA6ZM5K4kMMHEAZtpiwzsIke5zKqXFoTWIr-HNYD5Uaz_T8K6j_SN-Mtnh9ckIu66-56BaOIeTW1sBIjVr4JhD4jUAeVvYDfa0t3g8EhgPusSLBrorNk32llyk2wZLB2wbwEAn_JytQkJTCcfVRPnb6KEShld1AXVeLfcSu4q_QBdAkV33Op9R_-UN6MxtbWhCD5AnIE3Ppro_WGLI-lTTRuu0dkNQYAQ&sig=AOD64_1zSncaOpsPL24R88CYG-nBWwtzjQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CT4pmzVoEaouoN-v4kPIPnKyyYJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCOjC0O-TCgz6oAwHIA8sEqgTjAU_QiyDfQBMasJYPVrRaL3PdiJgBABCm2qp_MluMVLW9TYQIvLeH9JZPmEP4qA1dWXwrGnj_GVg12pylfJhpx1XFc9DB4zR-QBDCu14mJQmoFTnzHIzuw3Ha34AlbkRQ-FhQUX0a8MRccIZP5K1LioQBXZFO6vKNcaeGnHS5XR1Q0UcrEDFSoFZFmOsMSO-cmXSqAHIW3jjbvT8q3Y2LF1jaSOTLFwu0YqDzX0LC7eAlRsReZ9BcJiaJ7ltykJ7i_qR9Q9ask5aOPz5IVI24lbVInCKGpcLiv0SXSXYLEslyMYkVwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4KHBlI-2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMItNTBlI-2lAMVazxECB0clgwM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE&num=1&cid=CAQS0gEABaugfainyK5MGG6V_AZiar0OD7GrFEEqi1NCaZcTaI1R3JCDaD971PpnGsA6ZM5K4kMMHEAZtpiwzsIke5zKqXFoTWIr-HNYD5Uaz_T8K6j_SN-Mtnh9ckIu66-56BaOIeTW1sBIjVr4JhD4jUAeVvYDfa0t3g8EhgPusSLBrorNk32llyk2wZLB2wbwEAn_JytQkJTCcfVRPnb6KEShld1AXVeLfcSu4q_QBdAkV33Op9R_-UN6MxtbWhCD5AnIE3Ppro_WGLI-lTTRuu0dkNQYAQ&sig=AOD64_1zSncaOpsPL24R88CYG-nBWwtzjQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CT4pmzVoEaouoN-v4kPIPnKyyYJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCOjC0O-TCgz6oAwHIA8sEqgTjAU_QiyDfQBMasJYPVrRaL3PdiJgBABCm2qp_MluMVLW9TYQIvLeH9JZPmEP4qA1dWXwrGnj_GVg12pylfJhpx1XFc9DB4zR-QBDCu14mJQmoFTnzHIzuw3Ha34AlbkRQ-FhQUX0a8MRccIZP5K1LioQBXZFO6vKNcaeGnHS5XR1Q0UcrEDFSoFZFmOsMSO-cmXSqAHIW3jjbvT8q3Y2LF1jaSOTLFwu0YqDzX0LC7eAlRsReZ9BcJiaJ7ltykJ7i_qR9Q9ask5aOPz5IVI24lbVInCKGpcLiv0SXSXYLEslyMYkVwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4KHBlI-2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMItNTBlI-2lAMVazxECB0clgwM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE&num=1&cid=CAQS0gEABaugfainyK5MGG6V_AZiar0OD7GrFEEqi1NCaZcTaI1R3JCDaD971PpnGsA6ZM5K4kMMHEAZtpiwzsIke5zKqXFoTWIr-HNYD5Uaz_T8K6j_SN-Mtnh9ckIu66-56BaOIeTW1sBIjVr4JhD4jUAeVvYDfa0t3g8EhgPusSLBrorNk32llyk2wZLB2wbwEAn_JytQkJTCcfVRPnb6KEShld1AXVeLfcSu4q_QBdAkV33Op9R_-UN6MxtbWhCD5AnIE3Ppro_WGLI-lTTRuu0dkNQYAQ&sig=AOD64_1zSncaOpsPL24R88CYG-nBWwtzjQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CT4pmzVoEaouoN-v4kPIPnKyyYJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCOjC0O-TCgz6oAwHIA8sEqgTjAU_QiyDfQBMasJYPVrRaL3PdiJgBABCm2qp_MluMVLW9TYQIvLeH9JZPmEP4qA1dWXwrGnj_GVg12pylfJhpx1XFc9DB4zR-QBDCu14mJQmoFTnzHIzuw3Ha34AlbkRQ-FhQUX0a8MRccIZP5K1LioQBXZFO6vKNcaeGnHS5XR1Q0UcrEDFSoFZFmOsMSO-cmXSqAHIW3jjbvT8q3Y2LF1jaSOTLFwu0YqDzX0LC7eAlRsReZ9BcJiaJ7ltykJ7i_qR9Q9ask5aOPz5IVI24lbVInCKGpcLiv0SXSXYLEslyMYkVwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4KHBlI-2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMItNTBlI-2lAMVazxECB0clgwM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE&num=1&cid=CAQS0gEABaugfainyK5MGG6V_AZiar0OD7GrFEEqi1NCaZcTaI1R3JCDaD971PpnGsA6ZM5K4kMMHEAZtpiwzsIke5zKqXFoTWIr-HNYD5Uaz_T8K6j_SN-Mtnh9ckIu66-56BaOIeTW1sBIjVr4JhD4jUAeVvYDfa0t3g8EhgPusSLBrorNk32llyk2wZLB2wbwEAn_JytQkJTCcfVRPnb6KEShld1AXVeLfcSu4q_QBdAkV33Op9R_-UN6MxtbWhCD5AnIE3Ppro_WGLI-lTTRuu0dkNQYAQ&sig=AOD64_1zSncaOpsPL24R88CYG-nBWwtzjQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CT4pmzVoEaouoN-v4kPIPnKyyYJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCOjC0O-TCgz6oAwHIA8sEqgTjAU_QiyDfQBMasJYPVrRaL3PdiJgBABCm2qp_MluMVLW9TYQIvLeH9JZPmEP4qA1dWXwrGnj_GVg12pylfJhpx1XFc9DB4zR-QBDCu14mJQmoFTnzHIzuw3Ha34AlbkRQ-FhQUX0a8MRccIZP5K1LioQBXZFO6vKNcaeGnHS5XR1Q0UcrEDFSoFZFmOsMSO-cmXSqAHIW3jjbvT8q3Y2LF1jaSOTLFwu0YqDzX0LC7eAlRsReZ9BcJiaJ7ltykJ7i_qR9Q9ask5aOPz5IVI24lbVInCKGpcLiv0SXSXYLEslyMYkVwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4KHBlI-2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMItNTBlI-2lAMVazxECB0clgwM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE&num=1&cid=CAQS0gEABaugfainyK5MGG6V_AZiar0OD7GrFEEqi1NCaZcTaI1R3JCDaD971PpnGsA6ZM5K4kMMHEAZtpiwzsIke5zKqXFoTWIr-HNYD5Uaz_T8K6j_SN-Mtnh9ckIu66-56BaOIeTW1sBIjVr4JhD4jUAeVvYDfa0t3g8EhgPusSLBrorNk32llyk2wZLB2wbwEAn_JytQkJTCcfVRPnb6KEShld1AXVeLfcSu4q_QBdAkV33Op9R_-UN6MxtbWhCD5AnIE3Ppro_WGLI-lTTRuu0dkNQYAQ&sig=AOD64_1zSncaOpsPL24R88CYG-nBWwtzjQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CT4pmzVoEaouoN-v4kPIPnKyyYJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCOjC0O-TCgz6oAwHIA8sEqgTjAU_QiyDfQBMasJYPVrRaL3PdiJgBABCm2qp_MluMVLW9TYQIvLeH9JZPmEP4qA1dWXwrGnj_GVg12pylfJhpx1XFc9DB4zR-QBDCu14mJQmoFTnzHIzuw3Ha34AlbkRQ-FhQUX0a8MRccIZP5K1LioQBXZFO6vKNcaeGnHS5XR1Q0UcrEDFSoFZFmOsMSO-cmXSqAHIW3jjbvT8q3Y2LF1jaSOTLFwu0YqDzX0LC7eAlRsReZ9BcJiaJ7ltykJ7i_qR9Q9ask5aOPz5IVI24lbVInCKGpcLiv0SXSXYLEslyMYkVwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4KHBlI-2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMItNTBlI-2lAMVazxECB0clgwM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE&num=1&cid=CAQS0gEABaugfainyK5MGG6V_AZiar0OD7GrFEEqi1NCaZcTaI1R3JCDaD971PpnGsA6ZM5K4kMMHEAZtpiwzsIke5zKqXFoTWIr-HNYD5Uaz_T8K6j_SN-Mtnh9ckIu66-56BaOIeTW1sBIjVr4JhD4jUAeVvYDfa0t3g8EhgPusSLBrorNk32llyk2wZLB2wbwEAn_JytQkJTCcfVRPnb6KEShld1AXVeLfcSu4q_QBdAkV33Op9R_-UN6MxtbWhCD5AnIE3Ppro_WGLI-lTTRuu0dkNQYAQ&sig=AOD64_1zSncaOpsPL24R88CYG-nBWwtzjQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy8LBlI-2lAMVazxECB0clgwMEAEYASAAEgK3nfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWnApWY1yMXZ2RdOn_pTHMCJnjGGMjA75z4LQDUWE4avW156rpVDwKqVUvcKSBt3b5c3CllZ9Gof2AjPdZXhaQorUG9YjMAn93TUf0vEMnRiyyCCyjEf5p7OyGgdMhpVZMjMUAbcfC_JlDxt2dtojJIEfvUE0vEN9mA5kkRLtLI0iEVlT1ceOIbf2yu5-d829WRVtVyhzyIzKY1s0nkswP7RqvtUe8_SzOYiKh1O6FqEz7r2X9moRSYOhEbh6VFlCJJUMs61w0v2DYjwR2Os-3g_ehxYUOjHeZOATcp121A1GXXaB0kZstP9o-My82VLFC0FCka1i46jJ5pH39BHGB484xp7KiBqBE5EOV9FXy5jQ73fCFyw2b_2scGgjXoI05WkhejS7G_dxsH7UrjAD3JU4yLYTJz3VSQsye-OPdaMrri-5arThIlKThEA9zdbeiF31Iq4ssYv7_gF2mIpZn293Hm1uQKvv5vaYVwabdr7ttCz_7Y6sOS5CYdh1USQaF1RJH6VmK9fdJ6s03RTkWHQtFdh5yOMt9CuAW71fA_O7nfUzysdF8lmFSnHpo40HwUYnxR_nt-2DfGOoh7ZFXO8UtCinZgyKQxRYAdN6BKgwsPQY7ZpnzPyhemGvbZkgxDb7yRWMD4CrqUx_CC3ZgtoYjn6VVHigXieO3km53ILj7ok8k1qeb3OIHOTpEIfGlIWelvJoXXU3OZIaKDqyBIdcSlpllyBvSHp168go5pbj-G2YboOBaXyPvacab0hGwW8HXVa7w9X3V33b_Z_JV7wjwzmQl6s4jTmh6Oqv0tsW39qWOi2Q9radQ-NA9-8znH2kbOHjx4HsXq5EdCCXkIeJwduEjTlOXKil4Nnch_2WE8taSz7_cvTCZYjo6U_33oxLnG6l3YpKMPx2bkB6jVB4y4VP2FDz3BpJfowN9g-Qfuk0aWp07IDw4c_kKG-9J-LYGpMQghDy0u8RI_HEUVarugkgWUhX04eDOX98wUEqcqnLInLlf6arEn_uz28PQXvdsr7TePl4xcIRHyCZPKpiaSYGKeeFkKLRc2vwuT4dd5Yp7eS_OquaKFDYlePRh74HTN-fb3JYk5OrA0IzsxTRfashIyHkmNYBCW10tJIeDfmx5bvGG9eEa5JVVwj9xIoJdiiCn7rZ4Gvd7t-f7kpfrvOQHzP4ZE2c4C-7bCw6DRL__3ZW0_MgnWSTtoETUuBUo5Tun9zSmxN0EqU4QlPS1L5Ab3jwNsjfIC2EsEQmZV67nr424cQ5tLf2HYkcO95DiypIGzF1Rs3INLAc3o1O6oPU_Z8ODsTsSMoK_ffgAWjYEEfOjwvkAwJdtZqvG7aXddzTKjWWauxIfYP8wjcm2cHmYZLEx3sXdDvrbhLnklDMxvyW4FX3u6vHwQdvfe2Ul6iaj_3TlvsyQaCgJBbe0ACDAW1AOpaKIg0D2Mkq15Oxo-dfLuYP-PU29gtGwiLZ_cIII1YyegI7cgk3ujV-RvtVJlLN4YIBUDFSx_mGKRVAkMZPbHomFMGNQKH2wVp4TFTdfla4l0rmpC00BWQhfwGicT4WBBuc6E6PILmagrZ5_oFkYMsEX4t8TH2XoVnxoNCALK0LCfBLyXduMUBbxZl8wR3AAGwX3J3WKfczjvwnNOc5nvNJyLy-vnNwXvitQRgyYP7dyNCMIZdf5yBxG2F_IfB3UNs0dXt90DUhBlwp15uRFSRvcvR2a67HbowQ2_ovCfjlA0r9eGMWj8HacyYUKERCcxAFGfxYds2eQfNbyxm80A9_4lgIeW998tLgnwUAVO8juqWULn2cDH1JhCodFIjJXVUKd55i1pzTxU_rtnCCRJgT1h46KVo8eSiGcPvA10S1z6TR1iZzP3EauBMZvHlEM24IjCXa-vBhGfdiINnSwsJIs9cJdLwbcuU6hhiW7bTI_8XI56CgWYzWK5YDsl1AsXVED2VCJIlFAx_4PfCUpkr58YCybTwfhiMt8yS9xY_Yw2I6HUjbangrNcKGmoNHJe1UZMiSDwBhWirSWcwaXrXOrua-2vi3foXH9SkbhGejWPle8x-V5I_69x_W4I-m7yry5SOxvsNKPQVsFS7VwqM0c7wYHSzYbEHY-_ZVIRmdoi0MTInNWs8qG-IS2ykqE7Ng39mbYl-70wxOwS9B9-GRTg0no3eY2EIL7ZiK_CxVEykkfCv3PGptW8qAo_N3yQsS-Hf0Tbt0izj-uExJhYug-fspIkupcBHt6IVIRsGVe0tTxO55O6Tx3MRwlkQoCuvi2IAtZg_lgtrXWGyFuuGIeb9NcLCknYH2gJmmTgY8ZOWM0LnSniiNgOhiOF33I7l38-_hGAbWbZIrK_ai-lGSjIB6G9Bj9Kh6VCd6awMVX4Bfak3BFmQqmMAncBIh5-Xz2MmBxtUU7YXH-FKW3AXR0WKRE&opi=122715837)

**#include <[pthread.h](https://linux.die.net/include/pthread.h)>  
**

int pthread_cond_timedwait(pthread_cond_t *restrict *cond* **,  
** pthread_mutex_t *restrict *mutex* **,  
** const struct timespec *restrict *abstime* **);  
** int pthread_cond_wait(pthread_cond_t *restrict *cond* **,  
** pthread_mutex_t *restrict *mutex* **);  
**

## Description

The *pthread_cond_timedwait* () and *pthread_cond_wait* () functions shall block on a condition variable. They shall be called with *mutex* locked by the calling thread or undefined behavior results.

These functions atomically release *mutex* and cause the calling thread to block on the condition variable *cond* ; atomically here means "atomically with respect to access by another thread to the mutex and then the condition variable". That is, if another thread is able to acquire the mutex after the about-to-block thread has released it, then a subsequent call to *pthread_cond_broadcast* () or *pthread_cond_signal* () in that thread shall behave as if it were issued after the about-to-block thread has blocked.

Upon successful return, the mutex shall have been locked and shall be owned by the calling thread.

When using condition variables there is always a Boolean predicate involving shared variables associated with each condition wait that is true if the thread should proceed. Spurious wakeups from the *pthread_cond_timedwait* () or *pthread_cond_wait* () functions may occur. Since the return from *pthread_cond_timedwait* () or *pthread_cond_wait* () does not imply anything about the value of this predicate, the predicate should be re-evaluated upon such return.

The effect of using more than one mutex for concurrent *pthread_cond_timedwait* () or *pthread_cond_wait* () operations on the same condition variable is undefined; that is, a condition variable becomes bound to a unique mutex when a thread waits on the condition variable, and this (dynamic) binding shall end when the wait returns.

A condition wait (whether timed or not) is a cancellation point. When the cancelability enable state of a thread is set to PTHREAD_CANCEL_DEFERRED, a side effect of acting upon a cancellation request while in a condition wait is that the mutex is (in effect) re-acquired before calling the first cancellation cleanup handler. The effect is as if the thread were unblocked, allowed to execute up to the point of returning from the call to *pthread_cond_timedwait* () or *pthread_cond_wait* (), but at that point notices the cancellation request and instead of returning to the caller of *pthread_cond_timedwait* () or *pthread_cond_wait* (), starts the thread cancellation activities, which includes calling cancellation cleanup handlers.

A thread that has been unblocked because it has been canceled while blocked in a call to *pthread_cond_timedwait* () or *pthread_cond_wait* () shall not consume any condition signal that may be directed concurrently at the condition variable if there are other threads blocked on the condition variable.

The *pthread_cond_timedwait* () function shall be equivalent to *pthread_cond_wait* (), except that an error is returned if the absolute time specified by *abstime* passes (that is, system time equals or exceeds *abstime* ) before the condition *cond* is signaled or broadcasted, or if the absolute time specified by *abstime* has already been passed at the time of the call.

If the Clock Selection option is supported, the condition variable shall have a clock attribute which specifies the clock that shall be used to measure the time specified by the *abstime* argument. When such timeouts occur, *pthread_cond_timedwait* () shall nonetheless release and re-acquire the mutex referenced by *mutex* . The *pthread_cond_timedwait* () function is also a cancellation point.

If a signal is delivered to a thread waiting for a condition variable, upon return from the signal handler the thread resumes waiting for the condition variable as if it was not interrupted, or it shall return zero due to spurious wakeup.

## Return Value

Except in the case of [ETIMEDOUT], all these error checks shall act as if they were performed immediately at the beginning of processing for the function and shall cause an error return, in effect, prior to modifying the state of the mutex specified by *mutex* or the condition variable specified by *cond* .

Upon successful completion, a value of zero shall be returned; otherwise, an error number shall be returned to indicate the error.

## Errors

The *pthread_cond_timedwait* () function shall fail if:

**ETIMEDOUT**
: The time specified by *abstime* to *pthread_cond_timedwait* () has passed.

The *pthread_cond_timedwait* () and *pthread_cond_wait* () functions may fail if:

**EINVAL**
: The value specified by *cond* , *mutex* , or *abstime* is invalid.

**EINVAL**
: Different mutexes were supplied for concurrent *pthread_cond_timedwait* () or *pthread_cond_wait* () operations on the same condition variable.

**EPERM**
: The mutex was not owned by the current thread at the time of the call.

These functions shall not return an error code of [EINTR].

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

### Condition Wait Semantics

It is important to note that when *pthread_cond_wait* () and *pthread_cond_timedwait* () return without error, the associated predicate may still be false. Similarly, when *pthread_cond_timedwait* () returns with the timeout error, the associated predicate may be true due to an unavoidable race between the expiration of the timeout and the predicate state change.

Some implementations, particularly on a multi-processor, may sometimes cause multiple threads to wake up when the condition variable is signaled simultaneously on different processors.

In general, whenever a condition wait returns, the thread has to re-evaluate the predicate associated with the condition wait to determine whether it can safely proceed, should wait again, or should declare a timeout. A return from the wait does not imply that the associated predicate is either true or false.

It is thus recommended that a condition wait be enclosed in the equivalent of a "while loop" that checks the predicate.

### Timed Wait Semantics

An absolute time measure was chosen for specifying the timeout parameter for two reasons. First, a relative time measure can be easily implemented on top of a function that specifies absolute time, but there is a race condition associated with specifying an absolute timeout on top of a function that specifies relative timeouts. For example, assume that *clock_gettime* () returns the current time and *cond_relative_timed_wait* () uses relative timeouts:

> ```
> clock_gettime(CLOCK_REALTIME, &now)
> reltime = sleep_til_this_absolute_time -now;
> cond_relative_timed_wait(c, m, &reltime);
> ```

If the thread is preempted between the first statement and the last statement, the thread blocks for too long. Blocking, however, is irrelevant if an absolute timeout is used. An absolute timeout also need not be recomputed if it is used multiple times in a loop, such as that enclosing a condition wait.

For cases when the system clock is advanced discontinuously by an operator, it is expected that implementations process any timed wait expiring at an intervening time as if that time had actually occurred.

### Cancellation and Condition Wait

A condition wait, whether timed or not, is a cancellation point. That is, the functions *pthread_cond_wait* () or *pthread_cond_timedwait* () are points where a pending (or concurrent) cancellation request is noticed. The reason for this is that an indefinite wait is possible at these points-whatever event is being waited for, even if the program is totally correct, might never occur; for example, some input data being awaited might never be sent. By making condition wait a cancellation point, the thread can be canceled and perform its cancellation cleanup handler even though it may be stuck in some indefinite wait.

A side effect of acting on a cancellation request while a thread is blocked on a condition variable is to re-acquire the mutex before calling any of the cancellation cleanup handlers. This is done in order to ensure that the cancellation cleanup handler is executed in the same state as the critical code that lies both before and after the call to the condition wait function. This rule is also required when interfacing to POSIX threads from languages, such as Ada or C++, which may choose to map cancellation onto a language exception; this rule ensures that each exception handler guarding a critical section can always safely depend upon the fact that the associated mutex has already been locked regardless of exactly where within the critical section the exception was raised. Without this rule, there would not be a uniform rule that exception handlers could follow regarding the lock, and so coding would become very cumbersome.

Therefore, since *some* statement has to be made regarding the state of the lock when a cancellation is delivered during a wait, a definition has been chosen that makes application coding most convenient and error free.

When acting on a cancellation request while a thread is blocked on a condition variable, the implementation is required to ensure that the thread does not consume any condition signals directed at that condition variable if there are any other threads waiting on that condition variable. This rule is specified in order to avoid deadlock conditions that could occur if these two independent requests (one acting on a thread and the other acting on the condition variable) were not processed independently.

### Performance of Mutexes and Condition Variables

Mutexes are expected to be locked only for a few instructions. This practice is almost automatically enforced by the desire of programmers to avoid long serial regions of execution (which would reduce total effective parallelism).

When using mutexes and condition variables, one tries to ensure that the usual case is to lock the mutex, access shared data, and unlock the mutex. Waiting on a condition variable should be a relatively rare situation. For example, when implementing a read-write lock, code that acquires a read-lock typically needs only to increment the count of readers (under mutual-exclusion) and return. The calling thread would actually wait on the condition variable only when there is already an active writer. So the efficiency of a synchronization operation is bounded by the cost of mutex lock/unlock and not by condition wait. Note that in the usual case there is no context switch.

This is not to say that the efficiency of condition waiting is unimportant. Since there needs to be at least one context switch per Ada rendezvous, the efficiency of waiting on a condition variable is important. The cost of waiting on a condition variable should be little more than the minimal cost for a context switch plus the time to unlock and lock the mutex.

### Features of Mutexes and Condition Variables

It had been suggested that the mutex acquisition and release be decoupled from condition wait. This was rejected because it is the combined nature of the operation that, in fact, facilitates realtime implementations. Those implementations can atomically move a high-priority thread between the condition variable and the mutex in a manner that is transparent to the caller. This can prevent extra context switches and provide more deterministic acquisition of a mutex when the waiting thread is signaled. Thus, fairness and priority issues can be dealt with directly by the scheduling discipline. Furthermore, the current condition wait operation matches existing practice.

### Scheduling Behavior of Mutexes and Condition Variables

Synchronization primitives that attempt to interfere with scheduling policy by specifying an ordering rule are considered undesirable. Threads waiting on mutexes and condition variables are selected to proceed in an order dependent upon the scheduling policy rather than in some fixed order (for example, FIFO or priority). Thus, the scheduling policy determines which **thread** (s) are awakened and allowed to proceed.

### Timed Condition Wait

The *pthread_cond_timedwait* () function allows an application to give up waiting for a particular condition after a given amount of time. An example of its use follows:

> ```
> (void) pthread_mutex_lock(&t.mn);
>         t.waiters++;
>     clock_gettime(CLOCK_REALTIME, &ts);
>     ts.tv_sec += 5;
>     rc = 0;
>     while (! mypredicate(&t) && rc == 0)
>         rc = pthread_cond_timedwait(&t.cond, &t.mn, &ts);
>     t.waiters--;
>     if (rc == 0) setmystate(&t);
> (void) pthread_mutex_unlock(&t.mn);
> ```

By making the timeout parameter absolute, it does not need to be recomputed each time the program checks its blocking predicate. If the timeout was relative, it would have to be recomputed before each call. This would be especially difficult since such code would need to take into account the possibility of extra wakeups that result from extra broadcasts or signals on the condition variable that occur before either the predicate is true or the timeout is due.

## Future Directions

None.

## See Also

*pthread_cond_signal* (), *pthread_cond_broadcast* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[pthread.h](https://linux.die.net/include/pthread.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[pthreads](https://linux.die.net/man/7/pthreads)** (7)