---
title: "ss(8): another utility to investigate sockets - Linux man page"
source: "https://linux.die.net/man/8/ss"
---

# ss(8) - Linux man page

## Name

ss - another utility to investigate sockets

## Synopsis

**ss** [ *options* ] *[ FILTER ]*

## Description

**ss** is used to dump socket statistics. It allows showing information similar to *netstat* . It can display more TCP and state informations than other tools.

## Options

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CokBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMUGUtNEQxc3BRREZaOUx3d1lkamtRV2xnGAEiFgjsECDsECgCMAI4AV1mZiY_6gECCCgoy4Xm-Pj_____ATDLheZ4OAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2LWxCZDNaYkYzXzJLcS1uVWpDQXN2Vi1ydHlyTnNvLUdHNHFENjV6X3h6OHp0M0pVQ1loWE5QLU4xN29ISFJlZWNlSGtZVjFzYld3dXR0N0lBS09ORnVGUVJDd3pkSHE5MzdjMGxEMmoyTVBldW96R296S2VXMEcxX3l5c1FjZ3BYZGxJbFpMSXFUV2I5V0M3LUdnX3V4cEJ1d0c5OEZxNDdPeUp2NkszVHVZQXZLLTlYb3NPRDlRRk04dFBnZ0dGSXg2dENTNTJ4Z2pzdkt4S0RmN0Umc2FpPUFNZmwtWVNpc3ZHc2prNUVIMEh4bldoeHlSTWxBdDlfSjEzdGJma3lyWE1hcWJxWXFiWWp3aVVTMEZqYXJnOWpUWk9JOTFxdEZWOEZzVlg1b3NrUWlxSzN3bGdGWWo1Z0RSdE9ncVBYdUZBVktHY1RmVFlfYVAyc3hyVmYwT1hPRnUxbG9Da2tMU01TQXZrQ055VHZpRzdQRzF0bHI3NURuSE5qWkJIMXdWM3N3bEpNZ3hmYnRRbnhuOHdKMjVWbWZtbUpxM2FxYVRhSjhYYlNrcTY2cEdqT3Y5dEJsT29VRkVJRnVBTUJCWXhZUUJlN1dyRi1aTnpQc0F4VFdhcmExTEVLT3ZXeERoOXd4T1hZNENta2xpLXpUbkQ1VjlxaUlaMUpadmV1SUxWdDhJMFpVUFlRdjRIdGg0TW5GdlE3ZHhGclVBQ3BnVWZiJnNpZz1DZzBBcktKU3pGb08wenJzS1V3REVBRSZjaWQ9Q0FRUzBRRUFCYXVnZmIxbG8zSkstYzJqWllRZGZ3dW9XeVJ4WmZUNktHUWNIYUVNX0JUQW9aSVVOejlwY25mYTlXVjRqSHZUNnBHVU4xck9qVTdiWlN3MVRESzhtaHJuU1R1SmgwQUV1SllrQVVqdFpmaE1JSExudXlEcnZPT2VMam82SkxXaThHQ1hiUHhkbHlQWWdjejJkMTZkZVFYdl9LNC1nZlYzS25LS1cwd1JtRjMzYzVXS1oyRUl6ZWdZcWNzNWQ3M2ppODNHdXJrMnBEZTN3dThFZTlXckZEUEdKb05vVTJJYlhCeGtxUFhGaE51TjNiZWxzXy1iZ0RzZXhkOWdRVEhfSmI0Q2VPUUkzRjBlcjE2TmQ3d25meGdCEgAaACABKAAwBDgAGh4KGkNMUGUtNEQxc3BRREZaOUx3d1lkamtRV2xnEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-eta-vanilla" lang="zh-cn" data-creative-load-listener="">[全球住宅代理服务](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CFrr8uqwCarOZF5-XjeYPjonZsAnanePYhQGSio6SyRWRlO2Bkw4QASCHifUBYJ0BoAG-w_CBQ8gBAagDAcgDwwSqBOwBT9DJJ4xmRd38pcsHLP5wge2eZVa4bHCQUGjK82_mgyRgDqWJfgya4EwJfaQhLddTMzRjECZIEK_kayLPQ9M77zFrQanGKtMOj6uB5MjZ2oeB_fr3AP7Owjk3kLG-TRD_9Q1dmCxrnBLHvPml6tOS2o1EeWpVJfmlE9vPz1WIcnmzQ1ShsVVK80YC9odAjt5AOGhJg-yd9hDBimGShu74HJME0LTvP8GLoFCIsXogdoMvhiGQMAh2xTluhYoNbdugObRfyTIeBeyilOGdxplIK7qL1Une9RvfhtJBTROOQANYvzE3bwFX--0hKWvABIXfkfvQBYgFnoD8_FegBmaAB777wOEdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliryfuA9bKUA7EJab9VnIiOJYKACgGYCwHICwGqDQJDTsgNAeoNEwie4_uA9bKUAxWfS8MGHY5EFpbwDQKIDgnYEwyIFAHQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsC_yQBIKMTg2Mjc3OTY0MhgBshgJEgLybBhmIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE&num=1&cid=CAQS0QEABaugfb1lo3JK-c2jZYQdfwuoWyRxZfT6KGQcHaEM_BTAoZIUNz9pcnfa9WV4jHvT6pGUN1rOjU7bZSw1TDK8mhrnSTuJh0AEuJYkAUjtZfhMIHLnuyDrvOOeLjo6JLWi8GCXbPxdlyPYgcz2d16deQXv_K4-gfV3KnKKW0wRmF33c5WKZ2EIzegYqcs5d73ji83Gurk2pDe3wu8Ee9WrFDPGJoNoU2IbXBxkqPXFhNuN3bels_-bgDsexd9gQTH_Jb4CeOQI3F0er16Nd7wnfxgB&sig=AOD64_1r0S_E5os6kwoKIJJySqoEt07mEQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://cliproxy.com/%3Fkwd%3Dggnew-1%26gad_source%3D5%26gad_campaignid%3D23615963166%26gclid%3DEAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE)[正规http代理，安全稳定可信赖](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CFrr8uqwCarOZF5-XjeYPjonZsAnanePYhQGSio6SyRWRlO2Bkw4QASCHifUBYJ0BoAG-w_CBQ8gBAagDAcgDwwSqBOwBT9DJJ4xmRd38pcsHLP5wge2eZVa4bHCQUGjK82_mgyRgDqWJfgya4EwJfaQhLddTMzRjECZIEK_kayLPQ9M77zFrQanGKtMOj6uB5MjZ2oeB_fr3AP7Owjk3kLG-TRD_9Q1dmCxrnBLHvPml6tOS2o1EeWpVJfmlE9vPz1WIcnmzQ1ShsVVK80YC9odAjt5AOGhJg-yd9hDBimGShu74HJME0LTvP8GLoFCIsXogdoMvhiGQMAh2xTluhYoNbdugObRfyTIeBeyilOGdxplIK7qL1Une9RvfhtJBTROOQANYvzE3bwFX--0hKWvABIXfkfvQBYgFnoD8_FegBmaAB777wOEdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliryfuA9bKUA7EJab9VnIiOJYKACgGYCwHICwGqDQJDTsgNAeoNEwie4_uA9bKUAxWfS8MGHY5EFpbwDQKIDgnYEwyIFAHQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsC_yQBIKMTg2Mjc3OTY0MhgBshgJEgLybBhmIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE&num=1&cid=CAQS0QEABaugfb1lo3JK-c2jZYQdfwuoWyRxZfT6KGQcHaEM_BTAoZIUNz9pcnfa9WV4jHvT6pGUN1rOjU7bZSw1TDK8mhrnSTuJh0AEuJYkAUjtZfhMIHLnuyDrvOOeLjo6JLWi8GCXbPxdlyPYgcz2d16deQXv_K4-gfV3KnKKW0wRmF33c5WKZ2EIzegYqcs5d73ji83Gurk2pDe3wu8Ee9WrFDPGJoNoU2IbXBxkqPXFhNuN3bels_-bgDsexd9gQTH_Jb4CeOQI3F0er16Nd7wnfxgB&sig=AOD64_1r0S_E5os6kwoKIJJySqoEt07mEQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://cliproxy.com/%3Fkwd%3Dggnew-1%26gad_source%3D5%26gad_campaignid%3D23615963166%26gclid%3DEAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE)[起价 0.032 美元/IP，未使用不扣费，无限  
带宽](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CFrr8uqwCarOZF5-XjeYPjonZsAnanePYhQGSio6SyRWRlO2Bkw4QASCHifUBYJ0BoAG-w_CBQ8gBAagDAcgDwwSqBOwBT9DJJ4xmRd38pcsHLP5wge2eZVa4bHCQUGjK82_mgyRgDqWJfgya4EwJfaQhLddTMzRjECZIEK_kayLPQ9M77zFrQanGKtMOj6uB5MjZ2oeB_fr3AP7Owjk3kLG-TRD_9Q1dmCxrnBLHvPml6tOS2o1EeWpVJfmlE9vPz1WIcnmzQ1ShsVVK80YC9odAjt5AOGhJg-yd9hDBimGShu74HJME0LTvP8GLoFCIsXogdoMvhiGQMAh2xTluhYoNbdugObRfyTIeBeyilOGdxplIK7qL1Une9RvfhtJBTROOQANYvzE3bwFX--0hKWvABIXfkfvQBYgFnoD8_FegBmaAB777wOEdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliryfuA9bKUA7EJab9VnIiOJYKACgGYCwHICwGqDQJDTsgNAeoNEwie4_uA9bKUAxWfS8MGHY5EFpbwDQKIDgnYEwyIFAHQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsC_yQBIKMTg2Mjc3OTY0MhgBshgJEgLybBhmIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE&num=1&cid=CAQS0QEABaugfb1lo3JK-c2jZYQdfwuoWyRxZfT6KGQcHaEM_BTAoZIUNz9pcnfa9WV4jHvT6pGUN1rOjU7bZSw1TDK8mhrnSTuJh0AEuJYkAUjtZfhMIHLnuyDrvOOeLjo6JLWi8GCXbPxdlyPYgcz2d16deQXv_K4-gfV3KnKKW0wRmF33c5WKZ2EIzegYqcs5d73ji83Gurk2pDe3wu8Ee9WrFDPGJoNoU2IbXBxkqPXFhNuN3bels_-bgDsexd9gQTH_Jb4CeOQI3F0er16Nd7wnfxgB&sig=AOD64_1r0S_E5os6kwoKIJJySqoEt07mEQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://cliproxy.com/%3Fkwd%3Dggnew-1%26gad_source%3D5%26gad_campaignid%3D23615963166%26gclid%3DEAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE)[cliproxy.com](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CFrr8uqwCarOZF5-XjeYPjonZsAnanePYhQGSio6SyRWRlO2Bkw4QASCHifUBYJ0BoAG-w_CBQ8gBAagDAcgDwwSqBOwBT9DJJ4xmRd38pcsHLP5wge2eZVa4bHCQUGjK82_mgyRgDqWJfgya4EwJfaQhLddTMzRjECZIEK_kayLPQ9M77zFrQanGKtMOj6uB5MjZ2oeB_fr3AP7Owjk3kLG-TRD_9Q1dmCxrnBLHvPml6tOS2o1EeWpVJfmlE9vPz1WIcnmzQ1ShsVVK80YC9odAjt5AOGhJg-yd9hDBimGShu74HJME0LTvP8GLoFCIsXogdoMvhiGQMAh2xTluhYoNbdugObRfyTIeBeyilOGdxplIK7qL1Une9RvfhtJBTROOQANYvzE3bwFX--0hKWvABIXfkfvQBYgFnoD8_FegBmaAB777wOEdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliryfuA9bKUA7EJab9VnIiOJYKACgGYCwHICwGqDQJDTsgNAeoNEwie4_uA9bKUAxWfS8MGHY5EFpbwDQKIDgnYEwyIFAHQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsC_yQBIKMTg2Mjc3OTY0MhgBshgJEgLybBhmIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE&num=1&cid=CAQS0QEABaugfb1lo3JK-c2jZYQdfwuoWyRxZfT6KGQcHaEM_BTAoZIUNz9pcnfa9WV4jHvT6pGUN1rOjU7bZSw1TDK8mhrnSTuJh0AEuJYkAUjtZfhMIHLnuyDrvOOeLjo6JLWi8GCXbPxdlyPYgcz2d16deQXv_K4-gfV3KnKKW0wRmF33c5WKZ2EIzegYqcs5d73ji83Gurk2pDe3wu8Ee9WrFDPGJoNoU2IbXBxkqPXFhNuN3bels_-bgDsexd9gQTH_Jb4CeOQI3F0er16Nd7wnfxgB&sig=AOD64_1r0S_E5os6kwoKIJJySqoEt07mEQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://cliproxy.com/%3Fkwd%3Dggnew-1%26gad_source%3D5%26gad_campaignid%3D23615963166%26gclid%3DEAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE)[打开](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CFrr8uqwCarOZF5-XjeYPjonZsAnanePYhQGSio6SyRWRlO2Bkw4QASCHifUBYJ0BoAG-w_CBQ8gBAagDAcgDwwSqBOwBT9DJJ4xmRd38pcsHLP5wge2eZVa4bHCQUGjK82_mgyRgDqWJfgya4EwJfaQhLddTMzRjECZIEK_kayLPQ9M77zFrQanGKtMOj6uB5MjZ2oeB_fr3AP7Owjk3kLG-TRD_9Q1dmCxrnBLHvPml6tOS2o1EeWpVJfmlE9vPz1WIcnmzQ1ShsVVK80YC9odAjt5AOGhJg-yd9hDBimGShu74HJME0LTvP8GLoFCIsXogdoMvhiGQMAh2xTluhYoNbdugObRfyTIeBeyilOGdxplIK7qL1Une9RvfhtJBTROOQANYvzE3bwFX--0hKWvABIXfkfvQBYgFnoD8_FegBmaAB777wOEdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliryfuA9bKUA7EJab9VnIiOJYKACgGYCwHICwGqDQJDTsgNAeoNEwie4_uA9bKUAxWfS8MGHY5EFpbwDQKIDgnYEwyIFAHQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsC_yQBIKMTg2Mjc3OTY0MhgBshgJEgLybBhmIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE&num=1&cid=CAQS0QEABaugfb1lo3JK-c2jZYQdfwuoWyRxZfT6KGQcHaEM_BTAoZIUNz9pcnfa9WV4jHvT6pGUN1rOjU7bZSw1TDK8mhrnSTuJh0AEuJYkAUjtZfhMIHLnuyDrvOOeLjo6JLWi8GCXbPxdlyPYgcz2d16deQXv_K4-gfV3KnKKW0wRmF33c5WKZ2EIzegYqcs5d73ji83Gurk2pDe3wu8Ee9WrFDPGJoNoU2IbXBxkqPXFhNuN3bels_-bgDsexd9gQTH_Jb4CeOQI3F0er16Nd7wnfxgB&sig=AOD64_1r0S_E5os6kwoKIJJySqoEt07mEQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://cliproxy.com/%3Fkwd%3Dggnew-1%26gad_source%3D5%26gad_campaignid%3D23615963166%26gclid%3DEAIaIQobChMIs977gPWylAMVn0vDBh2ORBaWEAEYASAAEgI5C_D_BwE "cliproxy.com")[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVmwPlTAYMwqtAL5gobb572Dy3G0wVLqeNog_HE5X7GYuoDaXFXDPQiWUfKOJ_HnzntPXKT1KZ36Cd6uKLC0sjLZPrc531F8cBsLOJd2NOar-NZJziAbt85v4rmr2QRBIgj1Ch2cnW9yNd7r2zaf8nOpnG21JOMBmMDdAj5LtshEyGwrrvuNlwxGg_eqw4m38xzPk-5EiUe8J0HFR9W1gswmKjogtPbDiV2apIUE6u8x9CHzgZPSq2EqCyEOdjjS4U7rNbOMf4WAHsq7veJArz0bMPAYjX_6i9kdrnPqa9C2o_PeG-pQTSum3sFU7SBslPlR13fR2u2uPcJ78K9cqpDDuHBa1mMtRJIU68f1Bh-vjATxJU12S3unlC8ZLmZs38TXgGji65tUWlzxxhjuFQXItKXrXqy56ifeto4sJTQ1HwcoCJz74upM1VIrP8kVbj_wJ6E7RikWYUKKvt5hn1Nm-VlnnNBYcNbAtUL37ZkOkGt-sGctGEh6nDxoJkQbec7LFnLNgyjlmafjv2YXqX4DOSMjVs-6dxUzmogrsGUIIwpRw-iPSCEtf-fswysBFmTzlSbdMy7yAIw9Ym-pL5gQB3F1zxQyJ4tuxCRCM7vyLacUeIaI-O66IzlsuIWWeT3lY-9G0IwinHeRnNcffaIZI_by2Bq43k0HzOnUFVA1rIliZaqVaA3YON_vK6vWPILiqHzzOvdCUiTYmlq0LkkMjBMRlE7uVrigks8CM_4ifRkYY6-z2zSaGmzLncBGAsW5c7JydrBudZm8Fc4pntvBaceSxSG_IxpxAc72Hmor0tkCvB-pFib53B_HHJXQxLVKztjGIX9OLjwe4B8P5fO0ladBxJw27GABxctIUBLK1EH2FpnkZbcWMNy9sk0ZfWlwsqhVGTWcGZuLOpBpElQ9OhcVxasGUWIlnrPD6-XwuxY4iueeSBhr1_-D9w7mGYn0nKE8zr1Kxheh28cLZ_nJ9gm_hF8eZOWHYMqlXoCfO_RalHUrjjBfO9UPNFA-t2qyhy2VjJf9XJlYA51qMDVuXeASTtrcume8pnpvDdiYVgmHR_vr2kpAV7eT7wUezFS9YO2oB8huJ1luV9RiHfKpb2RPiNvSVS7heRlOGnlcxxX-v8_GgCaXcaLJ0G_mWVv58TX9tmP4JlrzWzaAcO-impXFKshJMpolVQSvNABIdzLvEwXd8cYul8YyWRDclcVc8zFiN3e9YiyvbZxNGo-ms95IhoWDUgTlxm8FTcT2iucelpMTNSi7VFuVYIs2TnzSz0OoWKqMId1eeG2PbeR0dvSd4AYKC-H6MBdNJ2DHo86Oyd13YA9_vcpJONqnhERhPifMrsWve57HqKM0K0TxRC_cGsOHIdQ0WIkZaeS927coy5zz5smdYhcipScdG6J1S37KRoJb-3wDBb9BLh_nmPNzc1BavOdo4QDsRD5egCpOBwW0QgD5fKvYDWCrHeoS2D74Njtv1R8uINyNWWp7axURuOVeoyoiI9xUMR6sAOeyWlivFoVPd8vn4PUpGZRqKjY1wCCEDrKKSQmUn2Hfyukz6e8OBGobyZYTVz_t_M6ppOGHqlVnJdqsCHGEgTzEklzj_7SBJoqr_q_BqAuKnWrUjWLnhNlAYtHYPLq2LcMF9BogW3yiGWtkhMdYgW2-xR-2k_XPIVezF8efNjhqxAWCuM_QtJf0oMPU4KGrAcNdLx7zT3z5ezGZgJixBYmczTM-bT8avPNWxp-rs56nSF8eA1_NTfqCyPoprT-WuRabMnPdGydCDZGYidsshMngMrepK20ehdtfRfMCCMOWSR0VoxraI3nr5yK5EqMCCIbQZAi_WOcOmqiGA5xkRWBVIe6O5jQbPuDHvjNuVegy7t8czNK_znrfltdh73DPob53VJphtYwrMVrFXXDMN9fYFPVfOc2sgpEJFTTkgaaxd-ZO7bF08wnXodr6BopFuExKezHnXaPd9D81bv5_FjoOtJXUr3blvEOF0P3QNl4F7VV6rKJkSQoDM6czBf69KabbiMDHrdHAR9R2ZaNcy3XRdyeDHYR9Qnm7SetYAEk0rNmhhVLot2vGY1dVTWsJOpLPSDCIx2c5Qu9fzFwYj9yhd6cXYKFnfGDgk_nXxJ4rqIScTPFQR51hAmf6rIA2Aj8tKKaueMvdkd0Ytj2wvK6fJ1piP-XG6h_VeTDN8fxkf2URjMIgFJ_neCpyg0kBHbpsmhsSCgMtP0x4X7kKUffQK5538KJW9rcn8MiW32z1fuMgf56gW14lXFQUk8HRB_SJa9PbRlHxgE5RgQWY9UWtH4HdfYvxkcM8IStyFhNZngmLHemtuYUhlOP-z-aORU1UMbaaI6aKpxdNbtEo0VYSc48qyyGejMoeAqRcvJOhDhWurCSrf_yQTXqRGzP0DZzjStidnsWGgXh619-nAobak40xeov-VrV2f8&opi=122715837) These programs follow the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-h, --help**
: Show summary of options.

**-V, --version**
: Output version information.

**-n, --numeric**
: Do now try to resolve service names.

**-r, --resolve**
: Try to resolve numeric address/ports.

**-a, --all**
: Display all sockets.

**-l, --listening**
: Display listening sockets.

**-o, --options**
: Show timer information.

**-e, --extended**
: Show detailed socket information

**-m, --memory**
: Show socket memory usage.

**-p, --processes**
: Show process using socket.

**-i, --info**
: Show internal TCP information.

**-s, --summary**
: Print summary statistics. This option does not parse socket lists obtaining summary from various sources. It is useful when amount of sockets is so huge that parsing /proc/net/tcp is painful.

**-4, --ipv4**
: Display only IP version 4 sockets (alias for -f inet).

**-6, --ipv6**
: Display only IP version 6 sockets (alias for -f inet6).

**-0, --packet**
: Display PACKET sockets.

**-t, --tcp**
: Display only TCP sockets.

**-u, --udp**
: Display only UDP sockets.

**-d, --dccp**
: Display only DCCP sockets.

**-w, --raw**
: Display only RAW sockets.

**-x, --unix**
: Display only Unix domain sockets.

**-f FAMILY, --family=FAMILY**
: Display sockets of type FAMILY. Currently the following families are supported: unix, inet, inet6, link, netlink.

**-A QUERY, --query=QUERY, --socket=QUERY**
: List of socket tables to dump, separated by commas. The following identifiers are understood: all, inet, tcp, udp, raw, unix, packet, netlink, unix_dgram, unix_stream, packet_raw, packet_dgram.

**-D FILE, --diag=FILE**
: Do not display anything, just dump raw information about TCP sockets to FILE after applying filters. If FILE is - stdout is used.

**-F FILE, --filter=FILE**
: Read filter information from FILE. Each line of FILE is interpreted like single command line option. If FILE is - stdin is used.

**FILTER := [ state TCP-STATE ] [ EXPRESSION ]**
: Please take a look at the official documentation (Debian package iproute-doc) for details regarding filters.

## Usage Examples

**ss -t -a**
: Display all TCP sockets.

**ss -u -a**
: Display all UDP sockets.

**ss -o state established '( dport = :ssh or sport = :ssh )'**
: Display all established ssh connections.

**ss -x src /tmp/.X11-unix/***
: Find all local processes connected to X server.

**ss -o state fin-wait-1 '( sport = : *http* or sport = :https )' dst 193.233.7/24**
: List all the tcp sockets in state FIN-WAIT-1 for our apache to network 193.233.7/24 and look at their timers.

## See Also

***[ip](https://linux.die.net/man/8/ip)** (8)* , **/usr/share/doc/iproute-doc-2.6.32/ss.ps** (package iproute-doc)

## Author

*ss* was written by Alexey Kuznetosv, <[kuznet@ms2.inr.ac.ru](mailto:kuznet@ms2.inr.ac.ru)>.

This manual page was written by Michael Prokop <[mika@grml.org](mailto:mika@grml.org)> for the Debian project (but may be used by others).

## Referenced By

**[netstat](https://linux.die.net/man/8/netstat)** (8)