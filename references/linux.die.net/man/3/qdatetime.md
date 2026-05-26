---
title: "qdatetime(3): Date/time functions - Linux man page"
source: "https://linux.die.net/man/3/qdatetime"
---

# qdatetime(3) - Linux man page

## Name

QDateTime - Date and time functions

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNKN1IwT0tpdHBRREZYLUg3Z0VkeU5jb1RRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES1xEKyBFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0bnRyX0d4S3ZCWW1HMms2a3FUeUlZQUw0dGdadDZpWmJSdUlRMTBCRXUtb1NWSGhuQTN5WmsteGVWT2t1NUdKUFp1azhORHkzYmd4U2pnSmpjZXlqNkwyNVMzV1FqU21hYU0xVVVGcGE2OHNDcnBZS3RQaTQ5Y0s0b3YtSEN0SUZuMUFUZjduSVlZN1BqY2tGZzNTTnYwZFdUQXVFbUxkWThfUFJYd1JidU53R3gtWENTUE92SGRMbUlRWlVOSk04WlVhQTlGbi1zcDBLUFNiYUVyOThqSzJVUGNDNGM5MXYtR1dIcFZmQjhQQ0pUMVM3b2JCNk1ySVJQajNlZ2x4NXhfQnNYeGhhR2J3YlVYQ21kd0x3OHh1YkROajhNUWFCMjRhUnlNMEFJWFNTYjJJakg3cHA0VlRkYXhsWmlJWlNQN28xaHJhNEVTM0JUb0NsaTJIUXZnb05GeEhRclpJOE9OUjQtQnpOVTl0NlRKVWRpTjZtSnFpMmJYQ2s4U1Z5RFF6MmFTT0ZYdm1qUFhBR0JJXzljQUdaY29HdnU4U3doeXJ1eGhSMUFJcE4wUWc3WkFFbWF5Rk50YV9tZl9EM09iY3l6UTdFVEhNMzAyOGt6bWtKUUx0UU9UbGNNamhmb1dKWWNYVUFrelpUaHBDLUU1RDBmQldvS2dKVUE2Ujl1WXpVUVk5Y3kweWdEWnBlY01TR25ybHZKRHVyS2FSTnpYc1h5OHFFQUowOTlSMjRTOHVtOEc0R1lrNVpHNkVWeWJ5M0xyaTZmVEQ3STIyMkJGTHZiWjR2em1XSFRiR09oWmtqVjBNWk1VY1RPSHpoRGlsUnIyRldHUUtpWlZabmx2d2NpbExtWkVQaFNSWF8tNkhPNlZmbzZyZWs3d1Mwd1paMXVNU1k3VGR1cko5UXVnRUJ0b2Y5a2gxNTlmMkdsNmUxVTdNSkJPbFlTa2VnRnVqWDJWQzMzdHB0bUpWSmROUEV1SDJCTEtjTzJGWUZEaTVhZWcweHJfbVhLWDdfb3lSVXNhUEdVWERHVVpXOGhNTS0yV0Z0Z1dvWG5qOGpVM2dWemVDN2hUZGJuOGpvaldESjFwOTZVQ2Nwczc2czBoZC0wWnZNajM5ejMza1NuSTNjRFFVQndraU1ZZmN1Q3VsQk5KZ0M2WE02WE0xME9Cak82WnBzOExMZzl1eDg1N0FWM25ZVkljQXZ6MVJoN3NKdjdsOUp5cUJnWVFtNVplVkpXaVF4cEJ0WWsyMXBhcmZobEVkZXZUN1RDV196QWJZSVUtYzNSTlRXbERVZHJ4enlCU2VnMnR2YW1fakJiRW1jRmR0TXBuUlR0ckhXdnZGU0wyZVhwb081cFVMeUFOb2dXbWZEa3hHRlIyQTMxQ3RCY0xZNnVVejN6NWRocTh0dm1leTRobUpPb0haZU5KV0FHSVd0M2FnWXJxVFdyUjVrQzVzY2NYRFZ6VEstT1ZaSWszRzVsZ0NWMDFpdllhZXVsTzlIVm1raHgtREFtaTVYcWdVTUhaUnBmSWFJZ3VPZDljVVFybzRPZmVEYVBXclp6SG1vemFVM2NGc0ppRUNVSXVKQ3hmVUZId2p4SWVKYW11U1ZCUm11YTctSDI2SmF2SVAzZVA3WWZ5dUh2Mzlndmw0dmxSa3Yxc0xORlpWWUMwdFU4emdBOU9MT2o4MjlVNHFGbWhZUVNCYjNvTHBqNVREdXBNcF9DeFFBaF9kSXFKbG9zVjZGTFFnUmtrVjl6cVpIbW9RMVItbHpteGIwUGJGZEpmanRNT1NTcWstTEhCeXBqTlEtMC1jVXhYYlh4THFTR0lrek4xajhsVk12RjZzZUs1V1N2bTNNUDZsOGF4QlREUnlIZGd5Zl9KMzB4VUEmc2FpPUFNZmwtWVNIdkF4WkhlX0dEVnpHclBaQm5lTnptbmRIZUVlVEdBOFRTa0hIbTc5SU4wRnlEbFFYeEtSQUVaZzA3Wk1kQnhoUkJOeVJocTQ0TzNMb0RsSjdPQ2JTNkxkN0g1QnpxTUhLclBERWJ6N18xZmwwaGVsMXd1cDJYRGU2VGRKc3o4TXdxZTZYajBZZTlfMFdBdVRpbUt1OE5SR01fSEFoVVVnc0FTUS14ME0zcXcycXJaMnl6RnZ4MXByMDlOSlBrMUhHb2gzQTJHSjVXbVdodzlMMC1Xa3gxTlV0QjFncmk5aklTcURTWnZ5NnV2V0FRcHpCT3ZpcHNoX0dOMkNCeE9sc0xERUNUSlh5bDFKWE4xMzYzNzhMVURBUGR6UUxQWjBrN2l3dm5hVjl3MGNNV3doU3R5QTBqd3VRZTk2dkItLTl5UWo0R1FLYzdMaDFrZGpFVk9BWlFWOEdFMDJNSjIwMFN4dUNsRkJPekZFRENGSUJQRnpkTGxodFF5a2dkeUVEWklLciZzaWc9Q2cwQXJLSlN6STM5UE1qWFpoRWtFQUUmY2lkPUNBUVM5QUVBQmF1Z2ZmSEMwU0Ixand5NnNhRG9KRENHNHVXZEhNRThIVjN0MjJxYXRPbjRWVVRGakdVYTk4dmFhUnFueWIyM2Q2OGRXeEVhTXhpckhSeTNDdTRha1dXZzZoWFpHMF9QWktGS1JIZ09zZnRudHQtRXYxZi1vb1ctOFJ3OW9iZWEzblhYRXZQQUFGYVpmSUNZNllJenVWYnhjbXFPNFVZdUMxY1FPNXZ5QUFXN1pmU0lBS1Jkd1Q4U0NsdjNYdjdMeFVqUG92MnFkalluTVJwLU1UZmJvYUtMTEJhMUV1WXFxWDNoYVZFODVHSFhtbzBYNlpHTnZBVXRoLXRJT3dtbFBIY1VSZW9IbTlISTUzakRXNnc1MGtNSlp3VTZkNk13U25vNmpVM0ttWDZRVE5lVXNFWV9BYkZydnFWV01oejRjN19wR0FFEgAaACABKAAwBDgAGh4KGkNKN1IwT0tpdHBRREZYLUg3Z0VkeU5jb1RREAU" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CRPpZXm8Eap4q_466vw_Ir6PpBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEJqQJZPn3wosODPqgDAcgDywSqBNsBT9BMiDxaLPyEThiLTS5LeF0aB0g89pI6BZ9CUOYYkvBCWtJcCZifSSNcrI_DNjlCYv4Sa3Wn82gYNO3qgJp-joIh2Wr3dB3hQve96d-OLugDWlyT37gM2hN56AX5R6p2COnZQp7Tzri9Mf2R_4iNzd_EBy4bWGe8LQjck2c5dZXGXWtB_MqwB3JKEs2XUpvZDeuYFzuIobr7a2aKI9nwM7unxG8TUfkpq52Wh8N6GmYzpOnA5aGI3A9UqR5pn2XLrSe2m7JSYkhcy5420YnYwFGLsDJazIrNOCyBwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0bTQ4qK2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMImtnQ4qK2lAMVf4fuAR3I1yhN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE&num=1&cid=CAQS9AEABaugffHC0SB1jwy6saDoJDCG4uWdHME8HV3t22qatOn4VUTFjGUa98vaaRqnyb23d68dWxEaMxirHRy3Cu4akWWg6hXZG0_PZKFKRHgOsftntt-Ev1f-ooW-8Rw9obea3nXXEvPAAFaZfICY6YIzuVbxcmqO4UYuC1cQO5vyAAW7ZfSIAKRdwT8SClv3Xv7LxUjPov2qdjYnMRp-MTfboaKLLBa1EuYqqX3haVE85GHXmo0X6ZGNvAUth-tIOwmlPHcUReoHm9HI53jDW6w50kMJZwU6d6MwSno6jU3KmX6QTNeUsEY_AbFrvqVWMhz4c7_pGAE&sig=AOD64_2ydQAAZaIOBEnxFBLnBKPmyNlKHQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE)[OpenClaw一键部署，开箱即用](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CRPpZXm8Eap4q_466vw_Ir6PpBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEJqQJZPn3wosODPqgDAcgDywSqBNsBT9BMiDxaLPyEThiLTS5LeF0aB0g89pI6BZ9CUOYYkvBCWtJcCZifSSNcrI_DNjlCYv4Sa3Wn82gYNO3qgJp-joIh2Wr3dB3hQve96d-OLugDWlyT37gM2hN56AX5R6p2COnZQp7Tzri9Mf2R_4iNzd_EBy4bWGe8LQjck2c5dZXGXWtB_MqwB3JKEs2XUpvZDeuYFzuIobr7a2aKI9nwM7unxG8TUfkpq52Wh8N6GmYzpOnA5aGI3A9UqR5pn2XLrSe2m7JSYkhcy5420YnYwFGLsDJazIrNOCyBwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0bTQ4qK2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMImtnQ4qK2lAMVf4fuAR3I1yhN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE&num=1&cid=CAQS9AEABaugffHC0SB1jwy6saDoJDCG4uWdHME8HV3t22qatOn4VUTFjGUa98vaaRqnyb23d68dWxEaMxirHRy3Cu4akWWg6hXZG0_PZKFKRHgOsftntt-Ev1f-ooW-8Rw9obea3nXXEvPAAFaZfICY6YIzuVbxcmqO4UYuC1cQO5vyAAW7ZfSIAKRdwT8SClv3Xv7LxUjPov2qdjYnMRp-MTfboaKLLBa1EuYqqX3haVE85GHXmo0X6ZGNvAUth-tIOwmlPHcUReoHm9HI53jDW6w50kMJZwU6d6MwSno6jU3KmX6QTNeUsEY_AbFrvqVWMhz4c7_pGAE&sig=AOD64_2ydQAAZaIOBEnxFBLnBKPmyNlKHQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CRPpZXm8Eap4q_466vw_Ir6PpBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEJqQJZPn3wosODPqgDAcgDywSqBNsBT9BMiDxaLPyEThiLTS5LeF0aB0g89pI6BZ9CUOYYkvBCWtJcCZifSSNcrI_DNjlCYv4Sa3Wn82gYNO3qgJp-joIh2Wr3dB3hQve96d-OLugDWlyT37gM2hN56AX5R6p2COnZQp7Tzri9Mf2R_4iNzd_EBy4bWGe8LQjck2c5dZXGXWtB_MqwB3JKEs2XUpvZDeuYFzuIobr7a2aKI9nwM7unxG8TUfkpq52Wh8N6GmYzpOnA5aGI3A9UqR5pn2XLrSe2m7JSYkhcy5420YnYwFGLsDJazIrNOCyBwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0bTQ4qK2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMImtnQ4qK2lAMVf4fuAR3I1yhN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE&num=1&cid=CAQS9AEABaugffHC0SB1jwy6saDoJDCG4uWdHME8HV3t22qatOn4VUTFjGUa98vaaRqnyb23d68dWxEaMxirHRy3Cu4akWWg6hXZG0_PZKFKRHgOsftntt-Ev1f-ooW-8Rw9obea3nXXEvPAAFaZfICY6YIzuVbxcmqO4UYuC1cQO5vyAAW7ZfSIAKRdwT8SClv3Xv7LxUjPov2qdjYnMRp-MTfboaKLLBa1EuYqqX3haVE85GHXmo0X6ZGNvAUth-tIOwmlPHcUReoHm9HI53jDW6w50kMJZwU6d6MwSno6jU3KmX6QTNeUsEY_AbFrvqVWMhz4c7_pGAE&sig=AOD64_2ydQAAZaIOBEnxFBLnBKPmyNlKHQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CRPpZXm8Eap4q_466vw_Ir6PpBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEJqQJZPn3wosODPqgDAcgDywSqBNsBT9BMiDxaLPyEThiLTS5LeF0aB0g89pI6BZ9CUOYYkvBCWtJcCZifSSNcrI_DNjlCYv4Sa3Wn82gYNO3qgJp-joIh2Wr3dB3hQve96d-OLugDWlyT37gM2hN56AX5R6p2COnZQp7Tzri9Mf2R_4iNzd_EBy4bWGe8LQjck2c5dZXGXWtB_MqwB3JKEs2XUpvZDeuYFzuIobr7a2aKI9nwM7unxG8TUfkpq52Wh8N6GmYzpOnA5aGI3A9UqR5pn2XLrSe2m7JSYkhcy5420YnYwFGLsDJazIrNOCyBwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0bTQ4qK2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMImtnQ4qK2lAMVf4fuAR3I1yhN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE&num=1&cid=CAQS9AEABaugffHC0SB1jwy6saDoJDCG4uWdHME8HV3t22qatOn4VUTFjGUa98vaaRqnyb23d68dWxEaMxirHRy3Cu4akWWg6hXZG0_PZKFKRHgOsftntt-Ev1f-ooW-8Rw9obea3nXXEvPAAFaZfICY6YIzuVbxcmqO4UYuC1cQO5vyAAW7ZfSIAKRdwT8SClv3Xv7LxUjPov2qdjYnMRp-MTfboaKLLBa1EuYqqX3haVE85GHXmo0X6ZGNvAUth-tIOwmlPHcUReoHm9HI53jDW6w50kMJZwU6d6MwSno6jU3KmX6QTNeUsEY_AbFrvqVWMhz4c7_pGAE&sig=AOD64_2ydQAAZaIOBEnxFBLnBKPmyNlKHQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE)[天翼云](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CRPpZXm8Eap4q_466vw_Ir6PpBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEJqQJZPn3wosODPqgDAcgDywSqBNsBT9BMiDxaLPyEThiLTS5LeF0aB0g89pI6BZ9CUOYYkvBCWtJcCZifSSNcrI_DNjlCYv4Sa3Wn82gYNO3qgJp-joIh2Wr3dB3hQve96d-OLugDWlyT37gM2hN56AX5R6p2COnZQp7Tzri9Mf2R_4iNzd_EBy4bWGe8LQjck2c5dZXGXWtB_MqwB3JKEs2XUpvZDeuYFzuIobr7a2aKI9nwM7unxG8TUfkpq52Wh8N6GmYzpOnA5aGI3A9UqR5pn2XLrSe2m7JSYkhcy5420YnYwFGLsDJazIrNOCyBwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0bTQ4qK2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMImtnQ4qK2lAMVf4fuAR3I1yhN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE&num=1&cid=CAQS9AEABaugffHC0SB1jwy6saDoJDCG4uWdHME8HV3t22qatOn4VUTFjGUa98vaaRqnyb23d68dWxEaMxirHRy3Cu4akWWg6hXZG0_PZKFKRHgOsftntt-Ev1f-ooW-8Rw9obea3nXXEvPAAFaZfICY6YIzuVbxcmqO4UYuC1cQO5vyAAW7ZfSIAKRdwT8SClv3Xv7LxUjPov2qdjYnMRp-MTfboaKLLBa1EuYqqX3haVE85GHXmo0X6ZGNvAUth-tIOwmlPHcUReoHm9HI53jDW6w50kMJZwU6d6MwSno6jU3KmX6QTNeUsEY_AbFrvqVWMhz4c7_pGAE&sig=AOD64_2ydQAAZaIOBEnxFBLnBKPmyNlKHQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE)[查看详情](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CRPpZXm8Eap4q_466vw_Ir6PpBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEJqQJZPn3wosODPqgDAcgDywSqBNsBT9BMiDxaLPyEThiLTS5LeF0aB0g89pI6BZ9CUOYYkvBCWtJcCZifSSNcrI_DNjlCYv4Sa3Wn82gYNO3qgJp-joIh2Wr3dB3hQve96d-OLugDWlyT37gM2hN56AX5R6p2COnZQp7Tzri9Mf2R_4iNzd_EBy4bWGe8LQjck2c5dZXGXWtB_MqwB3JKEs2XUpvZDeuYFzuIobr7a2aKI9nwM7unxG8TUfkpq52Wh8N6GmYzpOnA5aGI3A9UqR5pn2XLrSe2m7JSYkhcy5420YnYwFGLsDJazIrNOCyBwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0bTQ4qK2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMImtnQ4qK2lAMVf4fuAR3I1yhN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE&num=1&cid=CAQS9AEABaugffHC0SB1jwy6saDoJDCG4uWdHME8HV3t22qatOn4VUTFjGUa98vaaRqnyb23d68dWxEaMxirHRy3Cu4akWWg6hXZG0_PZKFKRHgOsftntt-Ev1f-ooW-8Rw9obea3nXXEvPAAFaZfICY6YIzuVbxcmqO4UYuC1cQO5vyAAW7ZfSIAKRdwT8SClv3Xv7LxUjPov2qdjYnMRp-MTfboaKLLBa1EuYqqX3haVE85GHXmo0X6ZGNvAUth-tIOwmlPHcUReoHm9HI53jDW6w50kMJZwU6d6MwSno6jU3KmX6QTNeUsEY_AbFrvqVWMhz4c7_pGAE&sig=AOD64_2ydQAAZaIOBEnxFBLnBKPmyNlKHQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CRPpZXm8Eap4q_466vw_Ir6PpBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEJqQJZPn3wosODPqgDAcgDywSqBNsBT9BMiDxaLPyEThiLTS5LeF0aB0g89pI6BZ9CUOYYkvBCWtJcCZifSSNcrI_DNjlCYv4Sa3Wn82gYNO3qgJp-joIh2Wr3dB3hQve96d-OLugDWlyT37gM2hN56AX5R6p2COnZQp7Tzri9Mf2R_4iNzd_EBy4bWGe8LQjck2c5dZXGXWtB_MqwB3JKEs2XUpvZDeuYFzuIobr7a2aKI9nwM7unxG8TUfkpq52Wh8N6GmYzpOnA5aGI3A9UqR5pn2XLrSe2m7JSYkhcy5420YnYwFGLsDJazIrNOCyBwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0bTQ4qK2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMImtnQ4qK2lAMVf4fuAR3I1yhN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE&num=1&cid=CAQS9AEABaugffHC0SB1jwy6saDoJDCG4uWdHME8HV3t22qatOn4VUTFjGUa98vaaRqnyb23d68dWxEaMxirHRy3Cu4akWWg6hXZG0_PZKFKRHgOsftntt-Ev1f-ooW-8Rw9obea3nXXEvPAAFaZfICY6YIzuVbxcmqO4UYuC1cQO5vyAAW7ZfSIAKRdwT8SClv3Xv7LxUjPov2qdjYnMRp-MTfboaKLLBa1EuYqqX3haVE85GHXmo0X6ZGNvAUth-tIOwmlPHcUReoHm9HI53jDW6w50kMJZwU6d6MwSno6jU3KmX6QTNeUsEY_AbFrvqVWMhz4c7_pGAE&sig=AOD64_2ydQAAZaIOBEnxFBLnBKPmyNlKHQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIntHQ4qK2lAMVf4fuAR3I1yhNEAEYASAAEgI57_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUji1rjfbSo4VQ12-xoFFlGouGLT0xMPFWWZQvyO3a1O-ccTIV44rpPfTN7h5O3AuPA53xKEjIOcwEFG2VHya0DiRwancAGFXej1LOxa1IsSzIWzMb3iUTHFzjVP_L80UwqhtvbhweaWbSI68hciMQ6GrQwo7yJIeCIqBj_fC-hDMcLNIPU_vyuokgiFd5tsZU2BDKf54dR-udUkRgekPtWQMcWjHRpgz5C7CZBPnlyhhKFxQBlfBLlq_tB7fwffZNQqhjaIrLEtqXn1pCQ1wsAlFZymJCTJhX_WcyXFkZcNoOT7nVtd2yHZLnI1ZvNRTQGgLzgRR2VJkZ_SrlnENftvtl1ZnJe54VBoVbrzouu0Jt0yetmJH0iiY71S4ssTdAJIGoBaMxrp0ftRQwHeh7ULaWBeW4GP0pEOw0AGNqRYhpYTfpABDR2UsKKqzJ-Jozkmtzd9VwzDiD4Fs1EilvF5A0yRb54mWU5v_i9lAfdBUmIFFqreSGZezAwfwtuVwOWcaiZGpxAMSCEFc-whZYyMCt1ElLW999agzHsJfpi8ve1yTVrQssIwuCsqkS07mU4z5_o2HDJyjxKPyq_No3N_poh3tjT_-9pENtCwLsMhXFJ6Xj3wRgbx4YHQ4o01CeImj8GCtx7_Z3WrwBHoHZbW-NcYvNwd951RPcnFhKJQdcZkpNOffofENmQoFwB6NXqF7wRBfRy-yDxUtpngEnyaUmz0VqZSv52_MvZdpk-cgTMPqRsGXn2jnjVODbtfjCU7foo1tjkFEWS9_L8Hc1yjJxsPu-gIaVoHmnmjS-8ER1stoB39FL4hkhQvWgbnp-OoyDz02SgRf8jjk5yVXp7hyEbRLQTT4GtIzg-Wp1dT_ktqut9PMPJitD4hq0RBkiPb6ltTUvU57Sp4XDfT884E7ZHWkYrw4li-ZNz6PlQi4OyCZKl7Z-BtXihegTNh9YlwOeSH39gdOOcS35gESHZXXCVwTOmDN3HS9MtVhH8cbnSrMQP1TkytDq9wfuLiyQb2AURvzDBZign5Xe_cwenkwm4kSLfzhVX0P1wSQD9EX_JBa8C1UltjEJbmdrqIhhWDeOaIlcgP3mXtNhrsnOSrMlkD8SS6b-p4PNruW7b3J5PTRugxny0zNXuvNzu0uDfNMMQOLIca5fs1_HaNtdfWgQ8Hmlfhl5LO-kHerPnEZCuxRqkWx4684mM30GtqRxG3XEy-Zd4AKl8ix2cfuaOYm36ACNYT9hHFPKXQp78vQQQuWnZaUiXfVqMVuxQeM9ABo6cjLgp1BlGBLlopSx3sKnlQ3VL8MjmllpADLigWyzvWe_JKkliJeLnICJil9ngBXg2AutY1cV_01wybADOPERIyMyAhBY7IgtELdGyRNUo1cCHcz7cHhdS4Wk788oaSLtG1WuMArVmAsL63o88Gydvp0579m-yua-atBG-k1yiYaKFvj-mAYIgzsl_JnxqqnKkAdxHZ2-Fiy2cj1Cw4VzMFEBE3h0BN4WjCivDkg_bdX917uwxTxSmLy7wTQDvmCILmdgqXqmUeiSMAmKEY8WKWQONlVY7V_MgXuGRMyXu_qjEQ13iqGS3QjnY-ObfzZ-iIEpf6ZqPTqQGbdabUY_uxa-AeCLpWxnw-I-nmULJstsIKl6zZnI1lL6ZQjLFWUtnT4KwbQUD_S4bB7AZor4B4WjffSwGC1JKRzIPLnbEwIE5d6fml05Sh2SClLeuTp5NiB7XG9y5HmlBor1-qMqIqnfrAoSOI8KahaNGAH09V-DAuRrmEpiuhZizm5WGcvxHdl8aIkGNeJ91f4vl1FgWAHN2piTFRL8jxAbyNtDhIn_SgWAF7zFhYVqvSlISycskejMtgqDPS8LcIjO0NL8oncEgotNhE2hgj3WKH15F6dAfbUbgGhXF87a-Lxdd1Nxbpsqq5QIogUoZhQTN_NCS61LzIdiDVG3fCFtu1yubiFLKJ92ZrQHZyKa1k0nerHY8NRJGHRoXmcfphJ0OyAtE4Z51KCfisP45OWHgSmZTW7RDfdyU_1T1RbkW0l0PAPUugxZsiqFWAHRPDMeVMCx51E1MwFkhvvwVYnVzMHCUkcdheTsTaMYIAFi0ONhY0I_itXNj5tSNgeIKNR47ZFrtGxB9Z4XfWkLNT3gUSn2yWhg5bd3bUk84lBf6qIibgj9DBZr_6hQCn8nqHgygWHsJ7SRqb7Y-XQW_jmqKI9JCq-V5GrFnBTp0S50WEZoHB3j_Z8bhva_Gzc2nmCaM_x6Nc4kgt4J5qAm60TAm7P3lLHIZo9DYwWCBetiyRgDqsiR5Of295KCnB4oKB4BmJ9ANuAiTeS98xbIpjG1n_LmkvRyJ-eDXDvO9KnWZ_zrlnRxI5-K8Om_bO13Sbg1NObGLOKbkT-mkXW6vPDxelYOjyvqXofHR7EHRaXoAUDlF2mzXbBmuEX7_5Xv26bYYXAMnq4ZmsaPOIGXUzqSlnv9PtmAipU81c5KHfoLo89b9qkWl8JU&opi=122715837)

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qdatetime.h>

**Public Members**

**QDateTime** ()
**QDateTime** ( const QDate & date )
**QDateTime** ( const QDate & date, const QTime & time )
**bool isNull** () const
**bool isValid** () const
**QDate date** () const
**QTime time** () const
**uint toTime_t** () const
**void setDate** ( const QDate & date )
**void setTime** ( const QTime & time )
**void setTime_t** ( uint secsSince1Jan1970UTC )
**void setTime_t** ( uint secsSince1Jan1970UTC, Qt::TimeSpec ts )
**QString toString** ( Qt::DateFormat f = Qt::TextDate ) const
**QString toString** ( const QString & format ) const
**QDateTime addDays** ( int ndays ) const
**QDateTime addMonths** ( int nmonths ) const
**QDateTime addYears** ( int nyears ) const
**QDateTime addSecs** ( int nsecs ) const
**int daysTo** ( const QDateTime & dt ) const
**int secsTo** ( const QDateTime & dt ) const
**bool operator==** ( const QDateTime & dt ) const
**bool operator!=** ( const QDateTime & dt ) const
**bool operator<** ( const QDateTime & dt ) const
**bool operator<=** ( const QDateTime & dt ) const
**bool operator>** ( const QDateTime & dt ) const
**bool operator>=** ( const QDateTime & dt ) const

**Static Public Members**

**QDateTime currentDateTime** ()
**QDateTime currentDateTime** ( Qt::TimeSpec ts )
**QDateTime fromString** ( const QString & s, Qt::DateFormat f = Qt::TextDate )

## Related Function Documentation

**QDataStream & operator<<** ( QDataStream & s, const QDateTime & dt )

**QDataStream & operator>>** ( QDataStream & s, QDateTime & dt )

## Description

The QDateTime class provides date and time functions.

A QDateTime object contains a calendar date and a clock time (a" datetime"). It is a combination of the QDate and QTime classes. It can read the current datetime from the system clock. It provides functions for comparing datetimes and for manipulating a datetime by adding a number of seconds, days, months or years.

A QDateTime object is typically created either by giving a date and time explicitly in the constructor, or by using the static function currentDateTime(), which returns a QDateTime object set to the system clock's time. The date and time can be changed with setDate() and setTime(). A datetime can also be set using the setTime_t() function, which takes a POSIX-standard "number of seconds since 00:00:00 on January 1, 1970" value. The fromString() function returns a QDateTime given a string and a date format which is used to interpret the date within the string.

The date() and time() functions provide access to the date and time parts of the datetime. The same information is provided in textual format by the toString() function.

QDateTime provides a full set of operators to compare two QDateTime objects where smaller means earlier and larger means later.

You can increment (or decrement) a datetime by a given number of seconds using addSecs() or days using addDays(). Similarly you can use addMonths() and addYears(). The daysTo() function returns the number of days between two datetimes, and secsTo() returns the number of seconds between two datetimes.

The range of a datetime object is constrained to the ranges of the QDate and QTime objects which it embodies.

See also QDate, QTime, QDateTimeEdit, and Time and Date.

## Member Function Documentation

## QDateTime::QDateTime ()

Constructs a null datetime (i.e. null date and null time). A null datetime is invalid, since the date is invalid.

See also isValid().

## QDateTime::QDateTime ( const QDate & date )

Constructs a datetime with date *date* and null (but valid) time (00:00:00.000).

## QDateTime::QDateTime ( const QDate & date, const QTime & time )

Constructs a datetime with date *date* and time *time* .

## QDateTime QDateTime::addDays ( int ndays ) const

Returns a QDateTime object containing a datetime *ndays* days later than the datetime of this object (or earlier if *ndays* is negative).

See also daysTo(), addMonths(), addYears(), and addSecs().

## QDateTime QDateTime::addMonths ( int nmonths ) const

Returns a QDateTime object containing a datetime *nmonths* months later than the datetime of this object (or earlier if *nmonths* is negative).

See also daysTo(), addDays(), addYears(), and addSecs().

## QDateTime QDateTime::addSecs ( int nsecs ) const

Returns a QDateTime object containing a datetime *nsecs* seconds later than the datetime of this object (or earlier if *nsecs* is negative).

See also secsTo(), addDays(), addMonths(), and addYears().

Example: listviews/listviews.cpp.

## QDateTime QDateTime::addYears ( int nyears ) const

Returns a QDateTime object containing a datetime *nyears* years later than the datetime of this object (or earlier if *nyears* is negative).

See also daysTo(), addDays(), addMonths(), and addSecs().

## QDateTime QDateTime::currentDateTime ( Qt::TimeSpec ts ) [static]

Returns the current datetime, as reported by the system clock, for the TimeSpec *ts* . The default TimeSpec is LocalTime.

See also QDate::currentDate(), QTime::currentTime(), and Qt::TimeSpec.

Example: listviews/listviews.cpp.

## QDateTime QDateTime::currentDateTime () [static]

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Returns the current datetime, as reported by the system clock.

See also QDate::currentDate() and QTime::currentTime().

## QDate QDateTime::date () const

Returns the date part of the datetime.

See also setDate() and time().

## int QDateTime::daysTo ( const QDateTime & dt ) const

Returns the number of days from this datetime to *dt* (which is negative if *dt* is earlier than this datetime).

See also addDays() and secsTo().

## QDateTime QDateTime::fromString ( const QString & s, Qt::DateFormat f = Qt::TextDate ) [static]

Returns the QDateTime represented by the string *s* , using the format *f* , or an invalid datetime if this is not possible.

Note for Qt::TextDate: It is recommended that you use the English short month names (e.g. "Jan"). Although localized month names can also be used, they depend on the user's locale settings.

**Warning:** Note that Qt::LocalDate cannot be used here.

## bool QDateTime::isNull () const

Returns TRUE if both the date and the time are null; otherwise returns FALSE. A null datetime is invalid.

See also QDate::isNull() and QTime::isNull().

## bool QDateTime::isValid () const

Returns TRUE if both the date and the time are valid; otherwise returns FALSE.

See also QDate::isValid() and QTime::isValid().

## bool QDateTime::operator!= ( const QDateTime & dt ) const

Returns TRUE if this datetime is different from *dt* ; otherwise returns FALSE.

See also operator==().

## bool QDateTime::operator< ( const QDateTime & dt ) const

Returns TRUE if this datetime is earlier than *dt* ; otherwise returns FALSE.

## bool QDateTime::operator<= ( const QDateTime & dt ) const

Returns TRUE if this datetime is earlier than or equal to *dt* ; otherwise returns FALSE.

## bool QDateTime::operator== ( const QDateTime & dt ) const

Returns TRUE if this datetime is equal to *dt* ; otherwise returns FALSE.

See also operator!=().

## bool QDateTime::operator> ( const QDateTime & dt ) const

Returns TRUE if this datetime is later than *dt* ; otherwise returns FALSE.

## bool QDateTime::operator>= ( const QDateTime & dt ) const

Returns TRUE if this datetime is later than or equal to *dt* ; otherwise returns FALSE.

## int QDateTime::secsTo ( const QDateTime & dt ) const

Returns the number of seconds from this datetime to *dt* (which is negative if *dt* is earlier than this datetime).

Example:

```
QDateTime dt = QDateTime::currentDateTime();
QDateTime xmas( QDate(dt.date().year(),12,24), QTime(17,00) );
qDebug( "There are %d seconds to Christmas", dt.secsTo(xmas) );
```

See also addSecs(), daysTo(), and QTime::secsTo().

## void QDateTime::setDate ( const QDate & date )

Sets the date part of this datetime to *date* .

See also date() and setTime().

## void QDateTime::setTime ( const QTime & time )

Sets the time part of this datetime to *time* .

See also time() and setDate().

## void QDateTime::setTime_t ( uint secsSince1Jan1970UTC, Qt::TimeSpec ts )

Sets the date and time to *ts* time (Qt::LocalTime or Qt::UTC) given the number of seconds that have passed since 1970-01-01T00:00:00, Coordinated Universal Time (UTC). On systems that do not support timezones this function will behave as if local time were UTC.

On Windows, only a subset of *secsSince1Jan1970UTC* values are supported, as Windows starts counting from 1980.

See also toTime_t().

## void QDateTime::setTime_t ( uint secsSince1Jan1970UTC )

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Convenience function that sets the date and time to local time based on the given UTC time.

## QTime QDateTime::time () const

Returns the time part of the datetime.

See also setTime() and date().

## QString QDateTime::toString ( const QString & format ) const

Returns the datetime as a string. The *format* parameter determines the format of the result string.

These expressions may be used for the date:

<center>.nf

</center>

These expressions may be used for the time:

<center>.nf

</center>

All other input characters will be ignored.

Example format strings (assumed that the QDateTime is 21<small><sup>st</sup></small> May 2001 14:13:09)

<center>.nf

</center>

If the datetime is an invalid datetime, then QString::null will be returned.

See also QDate::toString() and QTime::toString().

## QString QDateTime::toString ( Qt::DateFormat f = Qt::TextDate ) const

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Returns the datetime as a string. The *f* parameter determines the format of the string.

If *f* is Qt::TextDate, the string format is "Wed May 20 03:40:13 1998" (using QDate::shortDayName(), QDate::shortMonthName(), and QTime::toString() to generate the string, so the day and month names will have localized names).

If *f* is Qt::ISODate, the string format corresponds to the ISO 8601 extended specification for representations of dates and times, which is YYYY-MM-DDTHH:MM:SS.

If *f* is Qt::LocalDate, the string format depends on the locale settings of the system.

If the format *f* is invalid or the datetime is invalid, toString() returns a null string.

See also QDate::toString() and QTime::toString().

## uint QDateTime::toTime_t () const

Returns the datetime as the number of seconds that have passed since 1970-01-01T00:00:00, Coordinated Universal Time (UTC).

On systems that do not support timezones, this function will behave as if local time were UTC.

See also setTime_t().

## Related Function Documentation

## QDataStream & operator<< ( QDataStream & s, const QDateTime & dt )

Writes the datetime *dt* to the stream *s* .

See also Format of the QDataStream operators.

## QDataStream & operator>> ( QDataStream & s, QDateTime & dt )

Reads a datetime from the stream *s* into *dt* .

See also Format of the QDataStream operators.

## See Also

**[http://doc.trolltech.com/qdatetime.html](http://doc.trolltech.com/qdatetime.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qdatetime.3qt) and the Qt version (3.3.8).