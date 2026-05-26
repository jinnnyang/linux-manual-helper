---
title: "createablnotexpr(3): complements expression - Linux man page"
source: "https://linux.die.net/man/3/createablnotexpr"
---

# createablnotexpr(3) - Linux man page

## Name

createablnotexpr - complements an expression.

## Synopsys

```
#include "abl101.h"
chain_list ∗createablnotexpr( Expr )
  chain_list ∗Expr;
```

## Parameters

*Expr*

The expression to be complemented.

## Description

**createablnotexpr** complements the expression *Expr* and eventually does a simplification. The expression pointer *Expr* MUSTN'T be used after the call to this function.

## Return Value

**createablnotexpr** returns the new complemented expression.

## Example

```
#include "abl101.h"
   chain_list ∗ExprA;
   chain_list ∗ExprNotA;
   ExprA = createablatom( "a" );
   ExprNotA = createablnotexpr( ExprA );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1) ****[createablatom](https://linux.die.net/man/3/createablatom)** (3), **[createabloper](https://linux.die.net/man/3/createabloper)** (3), **[createablbinexpr](https://linux.die.net/man/3/createablbinexpr)** (3), **[createablunaryexpr](https://linux.die.net/man/3/createablunaryexpr)** (3), **[createablxorbinexpr](https://linux.die.net/man/3/createablxorbinexpr)** (3), **[addablhexpr](https://linux.die.net/man/3/addablhexpr)** (3), **[addablqexpr](https://linux.die.net/man/3/addablqexpr)** (3).**

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWTRgx-hCwGFAzQmXomrRAm8p4xK_oCaO6hQ-87hGayHEHQFBoBBsjDlCtDduFJ9JvML_KuS8IiqxeLpyMkVf2y1I-ruo7LbGC-1reeEP8LIxpSgqEGijoqcHcBSX2eClGeL3QCBQ9SFz1ylVY-gvNgAtHipsWGdb2W_jRT0ZNTRGlqAGn-uT7sbpu_iQNpnAJOrnbkzfM2q0r2H7B09pcLz18W3CcOk6vROzunvecGmBm6wWOgjIMYeHGs2u9KTF7vztuckCw2FCqlH_J4-UfvGQ8i557SWdqqfKNUaPypYeXaob5UWPrADRYQJZ9ZMbC_XAXIIny1iXq5ozixNd9PaLsm7hWTTbLDrv_mL70AWvQfh2FcbFrRO396p29rH5YNgx2k46S30Ta59Q2kAL95cTg7EWt65hjC3gnywCfa1py_GGRkFOhiFrzYZYD89GWKi8fdsujwWAP3uA1kPjhZz_LlJiZKkufwRTZhn5yyDLFAhhxTiXoIgrY3Ky99y0of9brilDwgGAT8NHyyQJypxyZFNqQ6j5pom2PV16woJCYCg2NLlQA6lV5FAutDm23F1gpb6_2de4KCPPuxdDmlMJz1wI39UcB4eW1_5b81FSbpIK8-qLLePpIs03jPYevc6eA-iptX41Qct5CxFcQYjwZXm-GAMqiDGFbMhyQ0ztbe1jNWYoEJxsejEETpVRjp8hvRAzUf_sCZghrtV78UGe7ZSdRmuQAkm7VXvpmUKV1QYpjA4m3A8twTl2vwU5sN-cVDBAOzPZNsER9IsGl8Un226lAxUaPSe8bS3HNrgBTU9aUJma3IMP_-zBMpY7_b8TOVLMrcGYy0Y4rBOqYQNizyydrNaO0z5p_tgke1FPAbnVot7pSvMgWDSwsEQXq4hkGYT6zQAUXjVz-AjB06cXqZguh0bHYYyAm7w0vvuSmiZ3xyJlEPvPogPE2wDzwZcJ251PVl4AtLM4zF8N5To1RuUM9tua_3er6SxlDHLGAOP3azKCn7ipVGIolaSlIykLfwLKZ9gI1ryMq48ot9Q-9P3uPI7RHtji7UYKu2fJxraRU8L1GyuHGQ_0PGGKO3vlLqdwIrnQ95Is1I4r1IEzKxn525k2d-LBvQwIIjhCyA9C3ltCbYAgHiV-EHRF54vN9kcGavmu1y9k_PgpnrNcANDYQx7aK5m_x70lUEYrhcJHlTYKuwG9jftExnyar4QaeD7apSQ1oZ08uWPciTEo7CKRaU_rHar9-i8mB96UnFXZVPfDOmyX_KaMNZhTVnGsK8qRzwyH93ojKDFNfmqHON1SUCIoRxkLjivq6SCcGmZama_nm1-NI2OK-BxIIQm6xBsRSXIrssNLoUwenMUh3GAs8oYbaeBXAPPH7S_QjPJm2cPcrvEC7ibKLG3SO91v59HGYNBswHCan_Zeoq9Ghce3g7fTMN3yo80cMHHPFrTYukm5_lTArJ3_kAWMkZe1RVVDRolzPhSYQM2g2h658aZR904oGuwIFKWjcQ8p1FlvZCSXUWNo56H2GeKhLrXTl4JL0Tte7KaincE50x1T9skPAsSX3uNFN3XEjEpssJWpb9UKB8VWawwe2rM8elDQIQfkMQkJ6QMT_N-QtZ5Xkizcf2lR66K5nprfUeZQ5o09SeLUqH2MdL_I0uxDwwDaK16eF_PDGx2WMcP38D7MZbfq_3hkWFawK48Bk6yrZbBoacS49USL4qSd-g0fxeIPWIcdaw5bti7P2KiEQbwMU6Qnm1MHrQeFr9IM3Fdh494bU4JVU_f8ERY8LPU4ySXztx1yQ8nV7FbzrR9vl-VIPJxDoNjudFGK4PxOW769RV0ouoeTC1VC6JfPBzUFJLMBO7vYirHj7gf79EzpmeVJoztqMo3MQqsIksMefr9d1CYzSlpUoBOWfrl1mkfOLt0PmlS6e639V8K5gP5zoGcL8oz-7MUYHFGCXlzR_1COXC63h8c4sTM7_PP3KP9OsEK33zHfM7ZPJCHNqAGBlO7RH-a50TeaZ8knjju-JOiNCSWdH9rsiy_mGCagb8jdHUoSRQJlX75ZMmhXFx0G_jpJO9_4x70TJQs3JKEdDO2-NSGvbIKGU7S8Kl6FzT1mMTVrgESwA7_DtCVRDq1-fJSDYQ1AUgwa7Ctog-xJGZVrG7-z7wspnRixjR8jpvqDHL4JjDA-NYExR3pOndl1hoBqIZXnYgl_Jc8BKFLt8fUssDtGEHXBbxvXdpVSg7s6Xeb8jc3TxvGFExPoVr40fdk5h7-Z0J1FP3I5QMELvfmMw7INu52J6nqB14jwpLeGN7aF0AXYBjiXFzKIfjMp5P55LMx-oZGHBP6j7-VMbDa7nTW0tHJVdn85uFt5J3uVXvNxUR_dT0NEVkL_WBzECke7h1Zx9RFMSg7OQ5zWoULCAgPGQIRpPfVfoyXDN4m08xbxxiNFNjiq7h5-NR0ro0uXJgquKWsjnMrFkaBFDiClLYBsOSeUWhTPaXUpMAtbziVeH0h-eslHJSy-wENVXrs11WvRIuoRwbXZwBiKlYPe-xKBWqTHjhcXSe0H6lJMRMmKr2L1MxffFnadSZmpqz6KNpIUDTSu91ICGNFICLoRS6mnB7v2XuKgy0HkhcqiaVUb7UIVcnfYou2EeeghEZpBSyT7WqQgj6sjhGp8nac7-7RrmLeCm2Ip_BriDnVjddR6FRXpHltV_VLWdVoBt_Ovk0KlUzPVTI2Nn9uRSTlO2-7fR9Z3RbftUMZ8wIu9LuuWP3cuuxMXTF9zXMOr-9Be6nLgcL914XbMK-Qw&opi=122715837)Learn moreReplayLearn more