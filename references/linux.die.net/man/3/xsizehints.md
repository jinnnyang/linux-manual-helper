---
title: xsizehints(3) - Linux man page
source: "https://linux.die.net/man/3/xsizehints"
---

# xsizehints(3) - Linux man page

## Name

XAllocSizeHints, XSetWMNormalHints, XGetWMNormalHints, XSetWMSizeHints, XGetWMSizeHints, XSizeHints - allocate size hints structure and set or read a window's WM_NORMAL_HINTS property

## Syntax

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJYWI5NVNEczVRREZWVTlSQWdkMVU4MjFRGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARLiEArTEGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3VqeUo0WE13Uzc5clNfdlMtcW9RLUNMUnBwcU9GeXRVdTBOODk3VG9iQWNIdGNjZUxtWVd0NndBaDVCa0tuMkRnZ1RaNHpVMF9BLVBEakw4Z2VyTFh1bFUzaFc1MTNTbGE1SHR5S1hJUUUtc1E2VU1HY3FoLUt3RmFhMmRkeXFRYmxlY082N21rOTl4TVZGMVB6SEZhb3BWeGtXcDczUEZ1MHFocUNReTJVM0RUWEI3bFg3TzZmVUlySVhPS1JfUDIyNXoxa2FEa3J5cXA3WmxSOUVmaElZN1lFQkt4LXk0c2tMMHhNS2YzZ1Q1U0Q0czMyOWRTVEdKeWZuNzR1VGlIcGpDTm5HQUdHQURuSXFfaS10T1hJQWlaRHNxNGRXN2plX1FkelM0dEszZ1ZtcTVYeUV2NzNjU3lFX2VCUk01bjY4QWoxYlJCc1lvUmh5U0lGVjM2T295MHdZNjZYLThxMkFWNDE5T2g0TWhiQTIzMFU4eW1mdElKQTM5TXNVS2VZX2s4QWJwT3BvQkNCRDVoWVlmMVctbGg3ZVU1N0xGdkdUYjN1dkRyRnZ3NjlMbEdyZHJyU3Q3QWlOWVZ4RkpaODFpdlgtdUJlSGtZR3lUMVVSb2FvREVXNTVYd2dnVWJCVld6R01XZDdmV1JNWk5XZnYzYzFiUXJXQ04wU0Fzd0UtQzZpN3FvZWRrUlZYVklNbDVrVDlORzhxd3k5VjNXR3I1WHVYUDFMalUxSkl3aEc5TWdyd05tSG4yR1ZqWUlFdmpacFdueDlGckxNbUdZLXBtMjk2SF9NaURrVlFUQU42VzFmbmZxRjYzYVV5TFA5S3U5RWgySmVxYXlwNjRwVjVtTmluRGtsVUE5OWFIRHNFVmxfZWNLT3ZhYWR0TnA0cUdGSWRKMnk5UDFzeHZvUjktX2NLelJ1YkZ0ZC1rdmRacVhOTG9WeEs0c09Nc0xFWGY3d2dvdzh4eEk1azl4U2NkWnY4SVJaZXJzS045cnR6ME5ISFlZYjlPa0pyR3lQTENMN3hzX2ctSHFhOGpuSzA0cHc3MnJqV3RJTmluTnpvTE45ZnA2QWl5dEh4UlhMR29KWk5yV0dYYTE2UWE4clRVRzBrdXlSSEFJTE44U0JOYWNtY2RzX2g2UTh4VzBwU1NOSWtnWktJSVh5YUZhLWo3VXg0YWdDcm90aWstY3JyN2lIakRMeXh0ZHlFSU1xZVZyWGNEWEI3MFZ6bmw4d19TWU9pUGhyWGdVWUdSS3NuTGhvR1p2RmI3YVA4MzJIemVMUTlrZTA5U2w0elVXbGJ1dk9Ra1BsSkdVclFscUxwWG1CbXhBajJzNl9JQU9sYTlzdldYTGVNSGlWNFhJc1ZEd0ZrbmQ5OUZaVzdmZkhxUU11TXNVckF3Ync5S1lveG9qdzNwOWVQWXVvbG1wb0ZUX2FlTjhTQmFJOGJmcjNDcFZUZGo3eEpGNUV4YnV5Uk9QU1RtTXF3VFBmdktNQWgyOTVyQWVZZThBaEhxSk1DZDJQaXY4Q3hGOXo4LTZoMk9ZcVhjWktqd0pCX3NsV05BcEl0QmtjVDlDSHJLaklKeGRISlAxMFNhUG5RekE0bVRiNTg1OUhFZzJWT1VSUlE0UE1pQzdnRTEzbmY4Mmh1MGg2dUQxUDB1R3RRek1keUwwVlVZZGVxVWFMZVRsdUM4c3FKb2Ewd1VQV0JIdlRtUGh0ZXpEdkVyaVdPU20zd1Z2RnBfNmc1NlM1N2xXT2p2TU42SkdiMHpoZDhGd2VoSWJyRkhaNzAxWkNGU21Ld0lYVEZUWUh5TWNWaVBFWEwwWEtMeGk5dzdFUkRGeWt0dGN2QUNHMjNOQSZzYWk9QU1mbC1ZUWY2UGZNaGhhVDlqMlJZTDlzdEdXVUVsd1Fxa0JBU3ppSFBmVl91MGpOM20wM2ZkRWFUbThza095alVYWXRESFFVcWNYTE01WTB3cTVuTlpaSWM0Ym9vZXVaeDdBTkl4Q2ZMVkVPSExYQktNYnBYa0t4SE5nSnFxRzNRZWh4YkdwcGlMRW82RmtVWFptRl9WSmVSRDVjYkhqOWZFOFJsaXlSV1VoYzJ3RTRlcjdsNjJrM1l6bVNMak1RaFg0MGgtRUdLUUZEclJTanhDU2RNYTVESjgyTlhIeVZUdnJqOXdvbGlvTmNTaXVQUTNLMEU4ZUpQTXFjby1VVE15MVVaN1BNMG9vdjhNY3VSZndISmRJRXJXMXFtcVFOcEp2a0VsOG5yb0w1ckRySThLRWtPTDBIOUg4VjFWYzBaRl94R0l6VEhpVnctdGU3TXBEdHpLX3VmZHFQZHhRJnNpZz1DZzBBcktKU3pEZkxWeUh0REZxSkVBRSZjaWQ9Q0FRUzBnRUFCYXVnZmVlM3p2MXdMUGNFM3pQNWhJb0FxZEt1eFMtN1lIczlsamFRNlBvMnZfQWZKYmp6bkp4VUxyeXpSZUItZkY5YjM0ZXF1bGM5SHJ0TTg4WnlTekJEbkVWVFBzal9yOEpDQU42Qk4wZExCZW1tTjBramJRRWhncWRYeDJ2d0dJT2xZZEswcTRRZ1lyS21YTW10ckRqc0s0ZnV3UzlrM3MxMUN1Y05iZG5mVExvOWhkdzdBUERhNFpYblcyaDlPSHN6d0ZSSXBqS3JNc0NyYkM3RVFDUEVCRTFZRTNHblBOQnVhckZMeUtPLUpCNmpFWGY3NndvVTFoSXI5MHo3RS1WUTZHb3N2cEw4NVVISkItU0k5NVVZQVESABoAIAEoADAEOAAaHgoaQ0lhYjk1U0RzNVFERlZVOVJBZ2QxVTgyMVEQBQ" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CTL9ukrsCaoaKFdX6kPIP1Z_ZqQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE3AFP0CdbkgdsovhmER91R0ZQbBz1jwxaiMqK5YvLqECWXnfVCQGmTI0voV9MZk-knEGfX8E4Pap83QSsaqd4kTcXeOdas7dtBoNDmNDjSXHn0o94-A4aH69H-lyzv_inkno0CtVuPH4m21LUja7P_sCYS-4ewtSxdzlK3zzXDMAmTdV0yLWlGrpvU4hKfGHrx2QPLhpIOLgDOgd1IK64vgdwCAGEmbBguJRN3tca6rINHzkDKqAbzxudQ_uA4UHEtvxHikgAu4OOCOJ-u3iSmCe24l4AutKdyaXBRCjQwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYv4H3lIOzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIo5_3lIOzlAMVVT1ECB3VTzbV8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE&num=1&cid=CAQS0gEABaugfee3zv1wLPcE3zP5hIoAqdKuxS-7YHs9ljaQ6Po2v_AfJbjznJxULryzReB-fF9b34equlc9HrtM88ZySzBDnEVTPsj_r8JCAN6BN0dLBemmN0kjbQEhgqdXx2vwGIOlYdK0q4QgYrKmXMmtrDjsK4fuwS9k3s11CucNbdnfTLo9hdw7APDa4ZXnW2h9OHszwFRIpjKrMsCrbC7EQCPEBE1YE3GnPNBuarFLyKO-JB6jEXf76woU1hIr90z7E-VQ6GosvpL85UHJB-SI95UYAQ&sig=AOD64_3dRxBjjjiIN_R6J7GrCO7nyzAMxg&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CTL9ukrsCaoaKFdX6kPIP1Z_ZqQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE3AFP0CdbkgdsovhmER91R0ZQbBz1jwxaiMqK5YvLqECWXnfVCQGmTI0voV9MZk-knEGfX8E4Pap83QSsaqd4kTcXeOdas7dtBoNDmNDjSXHn0o94-A4aH69H-lyzv_inkno0CtVuPH4m21LUja7P_sCYS-4ewtSxdzlK3zzXDMAmTdV0yLWlGrpvU4hKfGHrx2QPLhpIOLgDOgd1IK64vgdwCAGEmbBguJRN3tca6rINHzkDKqAbzxudQ_uA4UHEtvxHikgAu4OOCOJ-u3iSmCe24l4AutKdyaXBRCjQwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYv4H3lIOzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIo5_3lIOzlAMVVT1ECB3VTzbV8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE&num=1&cid=CAQS0gEABaugfee3zv1wLPcE3zP5hIoAqdKuxS-7YHs9ljaQ6Po2v_AfJbjznJxULryzReB-fF9b34equlc9HrtM88ZySzBDnEVTPsj_r8JCAN6BN0dLBemmN0kjbQEhgqdXx2vwGIOlYdK0q4QgYrKmXMmtrDjsK4fuwS9k3s11CucNbdnfTLo9hdw7APDa4ZXnW2h9OHszwFRIpjKrMsCrbC7EQCPEBE1YE3GnPNBuarFLyKO-JB6jEXf76woU1hIr90z7E-VQ6GosvpL85UHJB-SI95UYAQ&sig=AOD64_3dRxBjjjiIN_R6J7GrCO7nyzAMxg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE)[天翼云-安全隔离版OpenClaw部署服务,低至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CTL9ukrsCaoaKFdX6kPIP1Z_ZqQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE3AFP0CdbkgdsovhmER91R0ZQbBz1jwxaiMqK5YvLqECWXnfVCQGmTI0voV9MZk-knEGfX8E4Pap83QSsaqd4kTcXeOdas7dtBoNDmNDjSXHn0o94-A4aH69H-lyzv_inkno0CtVuPH4m21LUja7P_sCYS-4ewtSxdzlK3zzXDMAmTdV0yLWlGrpvU4hKfGHrx2QPLhpIOLgDOgd1IK64vgdwCAGEmbBguJRN3tca6rINHzkDKqAbzxudQ_uA4UHEtvxHikgAu4OOCOJ-u3iSmCe24l4AutKdyaXBRCjQwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYv4H3lIOzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIo5_3lIOzlAMVVT1ECB3VTzbV8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE&num=1&cid=CAQS0gEABaugfee3zv1wLPcE3zP5hIoAqdKuxS-7YHs9ljaQ6Po2v_AfJbjznJxULryzReB-fF9b34equlc9HrtM88ZySzBDnEVTPsj_r8JCAN6BN0dLBemmN0kjbQEhgqdXx2vwGIOlYdK0q4QgYrKmXMmtrDjsK4fuwS9k3s11CucNbdnfTLo9hdw7APDa4ZXnW2h9OHszwFRIpjKrMsCrbC7EQCPEBE1YE3GnPNBuarFLyKO-JB6jEXf76woU1hIr90z7E-VQ6GosvpL85UHJB-SI95UYAQ&sig=AOD64_3dRxBjjjiIN_R6J7GrCO7nyzAMxg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CTL9ukrsCaoaKFdX6kPIP1Z_ZqQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE3AFP0CdbkgdsovhmER91R0ZQbBz1jwxaiMqK5YvLqECWXnfVCQGmTI0voV9MZk-knEGfX8E4Pap83QSsaqd4kTcXeOdas7dtBoNDmNDjSXHn0o94-A4aH69H-lyzv_inkno0CtVuPH4m21LUja7P_sCYS-4ewtSxdzlK3zzXDMAmTdV0yLWlGrpvU4hKfGHrx2QPLhpIOLgDOgd1IK64vgdwCAGEmbBguJRN3tca6rINHzkDKqAbzxudQ_uA4UHEtvxHikgAu4OOCOJ-u3iSmCe24l4AutKdyaXBRCjQwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYv4H3lIOzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIo5_3lIOzlAMVVT1ECB3VTzbV8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE&num=1&cid=CAQS0gEABaugfee3zv1wLPcE3zP5hIoAqdKuxS-7YHs9ljaQ6Po2v_AfJbjznJxULryzReB-fF9b34equlc9HrtM88ZySzBDnEVTPsj_r8JCAN6BN0dLBemmN0kjbQEhgqdXx2vwGIOlYdK0q4QgYrKmXMmtrDjsK4fuwS9k3s11CucNbdnfTLo9hdw7APDa4ZXnW2h9OHszwFRIpjKrMsCrbC7EQCPEBE1YE3GnPNBuarFLyKO-JB6jEXf76woU1hIr90z7E-VQ6GosvpL85UHJB-SI95UYAQ&sig=AOD64_3dRxBjjjiIN_R6J7GrCO7nyzAMxg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CTL9ukrsCaoaKFdX6kPIP1Z_ZqQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE3AFP0CdbkgdsovhmER91R0ZQbBz1jwxaiMqK5YvLqECWXnfVCQGmTI0voV9MZk-knEGfX8E4Pap83QSsaqd4kTcXeOdas7dtBoNDmNDjSXHn0o94-A4aH69H-lyzv_inkno0CtVuPH4m21LUja7P_sCYS-4ewtSxdzlK3zzXDMAmTdV0yLWlGrpvU4hKfGHrx2QPLhpIOLgDOgd1IK64vgdwCAGEmbBguJRN3tca6rINHzkDKqAbzxudQ_uA4UHEtvxHikgAu4OOCOJ-u3iSmCe24l4AutKdyaXBRCjQwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYv4H3lIOzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIo5_3lIOzlAMVVT1ECB3VTzbV8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE&num=1&cid=CAQS0gEABaugfee3zv1wLPcE3zP5hIoAqdKuxS-7YHs9ljaQ6Po2v_AfJbjznJxULryzReB-fF9b34equlc9HrtM88ZySzBDnEVTPsj_r8JCAN6BN0dLBemmN0kjbQEhgqdXx2vwGIOlYdK0q4QgYrKmXMmtrDjsK4fuwS9k3s11CucNbdnfTLo9hdw7APDa4ZXnW2h9OHszwFRIpjKrMsCrbC7EQCPEBE1YE3GnPNBuarFLyKO-JB6jEXf76woU1hIr90z7E-VQ6GosvpL85UHJB-SI95UYAQ&sig=AOD64_3dRxBjjjiIN_R6J7GrCO7nyzAMxg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CTL9ukrsCaoaKFdX6kPIP1Z_ZqQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE3AFP0CdbkgdsovhmER91R0ZQbBz1jwxaiMqK5YvLqECWXnfVCQGmTI0voV9MZk-knEGfX8E4Pap83QSsaqd4kTcXeOdas7dtBoNDmNDjSXHn0o94-A4aH69H-lyzv_inkno0CtVuPH4m21LUja7P_sCYS-4ewtSxdzlK3zzXDMAmTdV0yLWlGrpvU4hKfGHrx2QPLhpIOLgDOgd1IK64vgdwCAGEmbBguJRN3tca6rINHzkDKqAbzxudQ_uA4UHEtvxHikgAu4OOCOJ-u3iSmCe24l4AutKdyaXBRCjQwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYv4H3lIOzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIo5_3lIOzlAMVVT1ECB3VTzbV8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE&num=1&cid=CAQS0gEABaugfee3zv1wLPcE3zP5hIoAqdKuxS-7YHs9ljaQ6Po2v_AfJbjznJxULryzReB-fF9b34equlc9HrtM88ZySzBDnEVTPsj_r8JCAN6BN0dLBemmN0kjbQEhgqdXx2vwGIOlYdK0q4QgYrKmXMmtrDjsK4fuwS9k3s11CucNbdnfTLo9hdw7APDa4ZXnW2h9OHszwFRIpjKrMsCrbC7EQCPEBE1YE3GnPNBuarFLyKO-JB6jEXf76woU1hIr90z7E-VQ6GosvpL85UHJB-SI95UYAQ&sig=AOD64_3dRxBjjjiIN_R6J7GrCO7nyzAMxg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CTL9ukrsCaoaKFdX6kPIP1Z_ZqQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE3AFP0CdbkgdsovhmER91R0ZQbBz1jwxaiMqK5YvLqECWXnfVCQGmTI0voV9MZk-knEGfX8E4Pap83QSsaqd4kTcXeOdas7dtBoNDmNDjSXHn0o94-A4aH69H-lyzv_inkno0CtVuPH4m21LUja7P_sCYS-4ewtSxdzlK3zzXDMAmTdV0yLWlGrpvU4hKfGHrx2QPLhpIOLgDOgd1IK64vgdwCAGEmbBguJRN3tca6rINHzkDKqAbzxudQ_uA4UHEtvxHikgAu4OOCOJ-u3iSmCe24l4AutKdyaXBRCjQwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYv4H3lIOzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIo5_3lIOzlAMVVT1ECB3VTzbV8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE&num=1&cid=CAQS0gEABaugfee3zv1wLPcE3zP5hIoAqdKuxS-7YHs9ljaQ6Po2v_AfJbjznJxULryzReB-fF9b34equlc9HrtM88ZySzBDnEVTPsj_r8JCAN6BN0dLBemmN0kjbQEhgqdXx2vwGIOlYdK0q4QgYrKmXMmtrDjsK4fuwS9k3s11CucNbdnfTLo9hdw7APDa4ZXnW2h9OHszwFRIpjKrMsCrbC7EQCPEBE1YE3GnPNBuarFLyKO-JB6jEXf76woU1hIr90z7E-VQ6GosvpL85UHJB-SI95UYAQ&sig=AOD64_3dRxBjjjiIN_R6J7GrCO7nyzAMxg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIhpv3lIOzlAMVVT1ECB3VTzbVEAEYASAAEgL2J_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVdY2d4FnrHf9hnm2d3KbSvREbmiy9OOHPpb16TuhKbF0yIwNLPBpS4SxBK_cVamvVgc8F-PB-mHGMJuty4iBNo4pjm0iARbetufXMQ8jtNz54yo8Ig3ctk5GJ_MJUvDxgXNUHTNVgcl3UyCDQ5R0Sr5gHQQQL138VdlVtzrMFyO9bFSuIKyWUETRT3f0hLTGi2-mPLaQmgR0reZS9dkKbzSmyz_7MtiIVJ9zQc4gL5JldMMo4Wd13D8estvldgzpg2wtwYHCmrDCyAeNcuHXP7eO5bZrkWpCERZEhZvCRRQbp4qYwklG88QG0UNmGI_7dVVrsyEHBRaTHDmsdXhEF9QSK1O3XZ-_rCx6fwq_uu3mXfUybixfVecYh8zgmSteM0lxjqhC1Sk9tuRA4OPyBGq-gFF1OlMYtkZuzDTskH28KSWzd8eoh93rmnyV0EMiDKcfYyN9MSy8vKw4c0AB12dykrQDp72PRebcp97Y17cSnFWE-5-rsaZO0OBGk9fLQxmn2pa2_t3hDRxAiy-ojr17SkY1OWzJ3oRlIt78Dtm4732JWdGIjuSIyXMZWWTIVVkpUg1JcjukjVEtFVRbBLe0iCRVdWIvcwfxKSe8c5HESs-72VZXX8wUaOfPXg1nJQvHMItM-DOacYrZHgqFCCZLITybVSONckOncoEsTEaO1ReZteFdTfcBAMnNFxoNO_k0LKjQKAEOWbi_P8MAF7--ckJa3PolspZr1RlE0hvuWnZLZx-3HuhaI0dhomLpoLIJhqC-mkOm6FrcF41VkTOEFAaAqZKlgG3L7xEuxnMX3QFmNg_QQkr2KL7aotZu9Oh5egiHrnQoC8jZRWTiDAukqBznM-iE7UquLtFvvI-I-gxdBq0FpTqjclqHEineJUUYwY2f2OTz3vWXYMFz6daoNUTYpCLsK5e6v8MOCnXYmL14RLw22GIRs5jn2_FndEWGM-hMbt1vY-EVvlSINn0HqWf8l-cbIfb506c0ZQ8rlvsLmDW9iTEKn2Wutelm_rjNbmec-DHvXozXghRgMsNqM2uwOP5kD3mJcPNjlFBmYuuhWH9cgANp7K_O4pyCi9MX7LTFnPC41LpIPopsheEDckUvCRc4YAZ5lrE8rN_8XK-2Z-LY4er5HdbiFamsrTYu0HCOdVTNXhMZu2W2BYRru_Y11HLs2SDeXTZMqfL0yNKcCKEuaBrrGJo1sYGzqghmLwLMbnO_p_-SMJj35EXI9IAWa1ZhoNWD9Op28yU0D8OSHQ57C4QLLQ1FoplyaLYjmna46UtM0slTF_p3cmiHt20tOi99UQ12lasGYCSqYiRYl4UJKaxU0tNBpeM169xpi4N4OiIUdNczY8NWtp95eupcc6GLPEXYDMusQt8nYr9A6VYHlVQ2ABmE_4EIGyx_Z3fs0ipbP2hjoWp85dAJvGzmsbBPcOHZvKmGqHvtbXPtwejRf-GRYNAko91NV2KlgrCsriNu6XIsXoTdRiKdhbOehFh4UOLloe9DV_wsH18g4jmeKfBHdVUa77hRnaL32Sqt_VvfAJAf2MtlrODMIIOEAULkjhVpva3Q0gwXL9acS-dL8tFFi7oYcU18hDE14tUTpXSLFS3lOjjfll2iilubP__qo3lsfa9m593nk96U_ST4ob4hg44IN0Qz25S11P0WS_ZZfyrDL6jifk4qO4D5XoRVhd8Ksj42zd0JUF4ViJZdsXXEW8FtpGm4ORt77L9uhyi3Z9C4AGuh9yLfJs0Vyw0VNCEtoYsn6aGeRc0TRiZbj8pX6UXjiDQgXYqcUX40ovh-N01HuzFFwG_Q57xvxF47RrAMTnQk0rOlEqDen9mxAirN4iqmKsYm4NxTRn9hb76AYCuZkAoAZ5rQ0gJwsv3PzOGaTX3E9I1drIzs-Vhf4xHsmtPZIlfzoTivXhsU3bH61FeOxZjlrccexPbxz2vE5onAGyEp8ZNl_918TUsICfImsH8MWAQVKsSGj2wxC2nwqluril6sminQw40FlOg-PBh8K4TaIB5-KsTVDyJOkAzbC2hthM2T2hA6jcbLh0J85HUZosJR0-fx8b1A5Bp7WWneGxg8zWToYxuzl8bbcUiLYOIXbBzT1ZtVAJaLt8dns_AmTniP9uYq5jv-TQ52fb_ReNCuXGJDxQvobMU1mbPjOKNIsMVznuV9Ddt4kgKfuDqCHkdUn4NQsIfOn8vZUDeNPy-DSI9askRdXODZCAdeAYSUkkuxIpMmeIs0WC5KnycCSkmzdUcbG2q_o9edh11fS6doWEaXnh1ahogMM9hBZ_Lsls7QXo0UBwEFdYTJBTJeFllFuZj0tqa5aZ-vZtYEueEeBpA-o8NkkhJu_B9LVNYnkwvfU7DAv4vL8uH1-HC90gHeulYUvCMD3H0Q-ka0Rzjfm-nveiVjT0&opi=122715837)

XSizeHints *XAllocSizeHints(void);

void XSetWMNormalHints(Display * *display* , Window *w* , XSizeHints * *hints* );
Status XGetWMNormalHints(Display * *display* , Window *w* , XSizeHints * *hints_return* , long * *supplied_return* );
void XSetWMSizeHints(Display * *display* , Window *w* , XSizeHints * *hints* , Atom *property* );
Status XGetWMSizeHints(Display * *display* , Window *w* , XSizeHints * *hints_return* , long * *supplied_return* , Atom *property* );

## Arguments

*display*

Specifies the connection to the X server.

*hints*

Specifies the size hints for the window in its normal state.

*hints*

Specifies the *XSizeHints* structure to be used.
*hints_return*
: Returns the size hints for the window in its normal state.

*property*

Specifies the property name.
*supplied_return*
: Returns the hints that were supplied by the user.

*w*

Specifies the window.

## Description

The *XAllocSizeHints* function allocates and returns a pointer to a *XSizeHints* structure. Note that all fields in the *XSizeHints* structure are initially set to zero. If insufficient memory is available, *XAllocSizeHints* returns NULL. To free the memory allocated to this structure, use *XFree* .

The *XSetWMNormalHints* function replaces the size hints for the WM_NORMAL_HINTS property on the specified window. If the property does not already exist, *XSetWMNormalHints* sets the size hints for the WM_NORMAL_HINTS property on the specified window. The property is stored with a type of WM_SIZE_HINTS and a format of 32.

*XSetWMNormalHints* can generate *BadAlloc* and *BadWindow* errors.

The *XGetWMNormalHints* function returns the size hints stored in the WM_NORMAL_HINTS property on the specified window. If the property is of type WM_SIZE_HINTS, is of format 32, and is long enough to contain either an old (pre-ICCCM) or new size hints structure, *XGetWMNormalHints* sets the various fields of the *XSizeHints* structure, sets the supplied_return argument to the list of fields that were supplied by the user (whether or not they contained defined values), and returns a nonzero status. Otherwise, it returns a zero status.

If *XGetWMNormalHints* returns successfully and a pre-ICCCM size hints property is read, the supplied_return argument will contain the following bits:

```
(USPosition|USSize|PPosition|PSize|PMinSize|
 PMaxSize|PResizeInc|PAspect)
```

If the property is large enough to contain the base size and window gravity fields as well, the supplied_return argument will also contain the following bits:

```
PBaseSize|PWinGravity
```

*XGetWMNormalHints* can generate a PN BadWindow error.

The *XSetWMSizeHints* function replaces the size hints for the specified property on the named window. If the specified property does not already exist, *XSetWMSizeHints* sets the size hints for the specified property on the named window. The property is stored with a type of WM_SIZE_HINTS and a format of 32. To set a window's normal size hints, you can use the *XSetWMNormalHints* function.

*XSetWMSizeHints* can generate *BadAlloc* , *BadAtom* , and *BadWindow* errors.

The *XGetWMSizeHints* function returns the size hints stored in the specified property on the named window. If the property is of type WM_SIZE_HINTS, is of format 32, and is long enough to contain either an old (pre-ICCCM) or new size hints structure, *XGetWMSizeHints* sets the various fields of the *XSizeHints* structure, sets the supplied_return argument to the list of fields that were supplied by the user (whether or not they contained defined values), and returns a nonzero status. Otherwise, it returns a zero status. To get a window's normal size hints, you can use the *XGetWMNormalHints* function.

If *XGetWMSizeHints* returns successfully and a pre-ICCCM size hints property is read, the supplied_return argument will contain the following bits:

```
(USPosition|USSize|PPosition|PSize|PMinSize|
 PMaxSize|PResizeInc|PAspect)
```

If the property is large enough to contain the base size and window gravity fields as well, the supplied_return argument will also contain the following bits:

```
PBaseSize|PWinGravity
```

*XGetWMSizeHints* can generate *BadAtom* and *BadWindow* errors.

## Properties

WM_NORMAL_HINTS

: Size hints for a window in its normal state. The C type of this property is *XSizeHints* .

## Structures

The *XSizeHints* structure contains:

/* Size hints mask bits */

```
/* Values */

typedef struct {
```

: 
  long flags;
  
  /* marks which fields in this structure are defined */
  
  int x, y;
  
  /* Obsolete */
  
  int width, height;
  
  /* Obsolete */
  
  int min_width, min_height;
  
  int max_width, max_height;
  
  int width_inc, height_inc;
  
  struct {
  
  int x;
  
  /* numerator */
  
  int y;
  
  /* denominator */
  
  } min_aspect, max_aspect;
  
  int base_width, base_height;
  
  int win_gravity;
  
  /* this structure may be extended in the future */

} XSizeHints;

The x, y, width, and height members are now obsolete and are left solely for compatibility reasons. The min_width and min_height members specify the minimum window size that still allows the application to be useful. The max_width and max_height members specify the maximum window size. The width_inc and height_inc members define an arithmetic progression of sizes (minimum to maximum) into which the window prefers to be resized. The min_aspect and max_aspect members are expressed as ratios of x and y, and they allow an application to specify the range of aspect ratios it prefers. The base_width and base_height members define the desired size of the window. The window manager will interpret the position of the window and its border width to position the point of the outer rectangle of the overall window specified by the win_gravity member. The outer rectangle of the window includes any borders or decorations supplied by the window manager. In other words, if the window manager decides to place the window where the client asked, the position on the parent window's border named by the win_gravity will be placed where the client window would have been placed in the absence of a window manager.

Note that use of the *PAllHints* macro is highly discouraged.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadAtom*

A value for an Atom argument does not name a defined Atom.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xallocclasshint](https://linux.die.net/man/3/xallocclasshint)** (3), **[xallociconsize](https://linux.die.net/man/3/xallociconsize)** (3), **[xallocwmhints](https://linux.die.net/man/3/xallocwmhints)** (3), **[xfree](https://linux.die.net/man/3/xfree)** (3), **[xsetcommand](https://linux.die.net/man/3/xsetcommand)** (3), **[xsettransientforhint](https://linux.die.net/man/3/xsettransientforhint)** (3), **[xsettextproperty](https://linux.die.net/man/3/xsettextproperty)** (3), **[xsetwmclientmachine](https://linux.die.net/man/3/xsetwmclientmachine)** (3), **[xsetwmcolormapwindows](https://linux.die.net/man/3/xsetwmcolormapwindows)** (3), **[xsetwmiconname](https://linux.die.net/man/3/xsetwmiconname)** (3), **[xsetwmname](https://linux.die.net/man/3/xsetwmname)** (3), **[xsetwmproperties](https://linux.die.net/man/3/xsetwmproperties)** (3), **[xsetwmprotocols](https://linux.die.net/man/3/xsetwmprotocols)** (3), **[xstringlisttotextproperty](https://linux.die.net/man/3/xstringlisttotextproperty)** (3) *  
Xlib - C Language X Interface,* O'Reilly and Associates,