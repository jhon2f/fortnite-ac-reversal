# Devirtualized pseudocode — chain driver_14042bc3c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042bc3c` |
| seed | `0xc3150bfb63a7645a` |
| insns_emulated | `3986` |
| expected_insns | `1333` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c598ded6301dc91` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1248 |
| raw mem_writes | 6499 |
| stmts after lifting | 2649 |
| constant-only writes before fold | 1096 |
| constant-only writes after fold  | 1096 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 611 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x1c598ded6301c853
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c598ded6301dc93
```

## CSE common sub-expressions

```
    t1 = (v2878 - v2794)
    t2 = (v2891 - v2811)
    t3 = (v2918 + v2910)
    t4 = (v2811 + v2794)
    t5 = (v2932 + v2928)
    t6 = zext<?>(v3073)
    t7 = zext<?>(v3076)
    t8 = zext<?>(v3084)
    t9 = zext<?>(v3095)
   t10 = zext<?>(v3106)
   t11 = zext<?>(v3120)
   t12 = zext<?>(v3158)
   t13 = zext<?>(v3168)
   t14 = zext<?>(v3178)
   t15 = zext<?>(v3187)
   t16 = (v3195 >> 0x1d)
   t17 = zext<?>(v3215)
   t18 = zext<?>(v3218)
   t19 = concat(0x0, (((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, (((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, ((v3278 == 1) ? 0x1 : 0x0))
   t22 = (v3436 >> 0x1c)
   t23 = zext<?>(v3456)
   t24 = zext<?>(v3464)
   t25 = zext<?>(v3475)
   t26 = zext<?>(v3480)
   t27 = zext<?>(v3489)
   t28 = zext<?>(v3500)
   t29 = zext<?>(v3511)
   t30 = (v3512 << 0x1d)
   t31 = (v3188 | v3516)
   t32 = zext<?>(v3541)
   t33 = zext<?>(v3556)
   t34 = (v3564 >> 0x3a)
   t35 = (v3434 >> 0x39)
   t36 = zext<?>(v3607)
   t37 = concat(extract<63:8>(v3582), ((v3620 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3624)
   t39 = concat(0x0, ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))
   t40 = zext<?>(v3642)
   t41 = concat(0x1fffff, (((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0))
   t42 = concat(0x1fffff, ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0))))
   t43 = concat(0x1f291e, ((v3671 == 1) ? 0x1 : 0x0))
   t44 = concat(extract<63:8>(v3557), ((v3684 == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, (((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)))
   t46 = concat(0x0, ((((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) | ((v3671 == 1) ? 0x1 : 0x0)))
   t47 = concat(0x1f291e, (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3712)
   t49 = concat(extract<63:8>(v3713), ((v3726 == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, ((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, (((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)) | (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, ((((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)) | (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3607)))
   t53 = concat(extract<63:8>(v3566), (extract<7:0>(v3566) + 0x31))
   t54 = concat(0xc48, (0xd8 + (extract<7:0>(v3566) + 0x31)))
   t55 = concat(0xc48, ((extract<7:0>(v3566) + ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))) + 0x9))
   t56 = concat(0xc48, (((extract<7:0>(v3566) + ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))) + 0x9) + ((((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) | ((v3671 == 1) ? 0x1 : 0x0))))
   t57 = concat(0xc48, ((((extract<7:0>(v3566) + ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))) + 0x9) + ((((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) | ((v3671 == 1) ? 0x1 : 0x0))) - ((((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)) | (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3607))))
   t58 = zext<?>(v3804)
   t59 = (v3805 << 0x3a)
   t60 = (v3523 & v3814)
   t61 = (v3816 | v3807)
   t62 = (v4005 + v4023)
   t63 = (v4015 + v4050)
   t64 = (v4067 - v4060)
   t65 = (v4077 + v4069)
   t66 = (v4060 + v4050)
   t67 = (v4091 + v4087)
   t68 = (v4142 - v4135)
   t69 = (v4152 + v4144)
   t70 = (v4135 + v4050)
   t71 = (v4166 + v4162)
   t72 = concat(v3982, v3983, v3984, v3985, v4127, v4128, v4129, v4202)
   t73 = (v4310 - v4259)
   t74 = (v4359 - v4352)
   t75 = (v4369 + v4361)
   t76 = (v4352 + v4050)
   t77 = (v4383 + v4379)
   t78 = (v4410 & v4412)
   t79 = (v4421 >> 0x17)
   t80 = (v4423 & v4412)
   t81 = (v4414 * 0x55ef9)
   t82 = (v4441 << 0x17)
   t83 = (v4430 * 0x4cc5fd)
   t84 = (v4454 << 0x17)
   t85 = (v4414 * 0x4cc5fd)
   t86 = (v4456 + v4463)
   t87 = (v4478 + v4443)
   t88 = (v4486 & v4496)
   t89 = (v4496 & v4488)
   t90 = zext<?>(v4525)
   t91 = zext<?>(v4528)
   t92 = zext<?>(v4536)
   t93 = zext<?>(v4547)
   t94 = zext<?>(v4558)
   t95 = zext<?>(v4568)
   t96 = zext<?>(v4578)
   t97 = zext<?>(v4587)
   t98 = concat(0x0, (((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4614)
  t100 = concat(0x0, (((~(v4632) & ~(v4636)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4642)
  t102 = concat(0x0, ((v4660 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4668)
  t104 = zext<?>(v4673)
  t105 = zext<?>(v4678)
  t106 = (v4437 >> 0x17)
  t107 = zext<?>(v4694)
  t108 = (v4450 >> 0x17)
  t109 = (v4335 >> 0x2e)
  t110 = zext<?>(v4717)
  t111 = zext<?>(v4722)
  t112 = zext<?>(v4731)
  t113 = (v4742 >> 0x1d)
  t114 = concat(0x0, (((~(v4760) & ~(v4764)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4776)
  t116 = zext<?>(v4787)
  t117 = zext<?>(v4795)
  t118 = (v4740 >> 0x1c)
  t119 = zext<?>(v4812)
  t120 = zext<?>(v4820)
  t121 = zext<?>(v4828)
  t122 = zext<?>(v4836)
  t123 = zext<?>(v4847)
  t124 = zext<?>(v4858)
  t125 = zext<?>(v4869)
  t126 = (v4870 << 0x1d)
  t127 = (v4588 | v4874)
  t128 = zext<?>(v4890)
  t129 = zext<?>(v4898)
  t130 = zext<?>(v4908)
  t131 = zext<?>(v4916)
  t132 = zext<?>(v4924)
  t133 = zext<?>(v4932)
  t134 = zext<?>(v4941)
  t135 = concat(0x1fffff, (((~(v4951) & ~(v4955)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v4959)
  t137 = concat(extract<63:8>(v4960), ((v4973 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, ((((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, (((((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)) | (((~(v4951) & ~(v4955)) == 1) ? 0x1 : 0x0)))
  t140 = concat(extract<63:8>(v4960), ((v4996 == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((v4660 == 1) ? 0x1 : 0x0) & ((v4996 == 1) ? 0x1 : 0x0)))
  t142 = concat(extract<63:8>(v4960), ((v5009 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v4960), (((v5009 == 1) ? 0x1 : 0x0) | (((v4660 == 1) ? 0x1 : 0x0) & ((v4996 == 1) ? 0x1 : 0x0))))
  t144 = concat(extract<63:8>(v4917), (((~(v5026) & ~(v5030)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v5034)
  t146 = zext<?>(v5043)
  t147 = concat(0x0, ((v5057 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((((~(v4632) & ~(v4636)) == 1) ? 0x1 : 0x0) & ((v5057 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v4632) & ~(v4636)) == 1) ? 0x1 : 0x0) & ((v5057 == 1) ? 0x1 : 0x0)) | (((~(v5026) & ~(v5030)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((~(v4632) & ~(v4636)) == 1) ? 0x1 : 0x0) & ((v5057 == 1) ? 0x1 : 0x0)) | (((~(v5026) & ~(v5030)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4898)))
  t151 = concat(extract<63:8>(v4925), (extract<7:0>(v4924) + v3768))
  t152 = concat(extract<63:8>(v4925), ((extract<7:0>(v4924) + v3768) + (((((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)) | (((~(v4951) & ~(v4955)) == 1) ? 0x1 : 0x0))))
  t153 = concat(extract<63:8>(v4925), (((extract<7:0>(v4924) + v3768) + (((((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)) | (((~(v4951) & ~(v4955)) == 1) ? 0x1 : 0x0))) + (((v5009 == 1) ? 0x1 : 0x0) | (((v4660 == 1) ? 0x1 : 0x0) & ((v4996 == 1) ? 0x1 : 0x0)))))
  t154 = concat(extract<63:8>(v4925), ((((extract<7:0>(v4924) + v3768) + (((((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)) | (((~(v4951) & ~(v4955)) == 1) ? 0x1 : 0x0))) + (((v5009 == 1) ? 0x1 : 0x0) | (((v4660 == 1) ? 0x1 : 0x0) & ((v4996 == 1) ? 0x1 : 0x0)))) - ((((((~(v4632) & ~(v4636)) == 1) ? 0x1 : 0x0) & ((v5057 == 1) ? 0x1 : 0x0)) | (((~(v5026) & ~(v5030)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4898))))
  t155 = zext<?>(v5116)
  t156 = (v5117 << 0x3a)
  t157 = (v4881 & v5126)
  t158 = (v5128 | v5119)
  t159 = (v5630 & v5643)
  t160 = (v5643 >> 0x27)
  t161 = (v6245 ^ v6241)
  t162 = (v6247 * v6241)
  t163 = (v6258 >> 0x3c)
  t164 = (v6267 >> 0x20)
  t165 = (v6269 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
  t166 = (v6285 ^ v6283)
  t167 = (v6287 * v6283)
  t168 = (v6298 >> 0x3c)
  t169 = (v6307 >> 0x20)
  t170 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
  t171 = (v6276 ^ v6254)
  t172 = (v6323 * v6241)
  t173 = (v6316 ^ v6294)
  t174 = (v6334 * v6283)
  t175 = (v6347 ^ v6345)
  t176 = (v6349 * v6345)
  t177 = (v6360 >> 0x3c)
  t178 = (v6369 >> 0x20)
  t179 = (v6371 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t180 = (v6378 ^ v6356)
  t181 = (v6385 * v6345)
  t182 = (v6392 ^ v6341)
  t183 = (v6405 ^ v6403)
  t184 = (v6407 * v6403)
  t185 = (v6418 >> 0x3c)
  t186 = (v6427 >> 0x20)
  t187 = (v6429 >> (zext<64>(extract<7:0>(v6420)) & 0x3f))
  t188 = (v6443 ^ v6396)
  t189 = (v6436 ^ v6414)
  t190 = (v6452 * v6403)
  t191 = (v6459 ^ v6341)
  t192 = (v6470 ^ v6463)
  t193 = (v6330 ^ v6341)
  t194 = (v6497 + v6479)
  t195 = (v6472 | v6445)
  t196 = concat(0x0, ((v6519 == 1) ? 0x1 : 0x0))
  t197 = (v6525 ^ v6523)
  t198 = (v6527 * v6523)
  t199 = (v6538 >> 0x3c)
  t200 = (v6547 >> 0x20)
  t201 = (v6549 >> (zext<64>(extract<7:0>(v6540)) & 0x3f))
  t202 = (v6556 ^ v6534)
  t203 = (v6580 * v6523)
  t204 = (v6587 ^ v6341)
  t205 = concat(0x0, ((v6613 == 1) ? 0x1 : 0x0))
  t206 = (v6623 ^ v6619)
  t207 = (v6625 * v6619)
  t208 = (v6636 >> 0x3c)
  t209 = (v6645 >> 0x20)
  t210 = (v6647 >> (zext<64>(extract<7:0>(v6638)) & 0x3f))
  t211 = zext<?>(v6661)
  t212 = (v6654 ^ v6632)
  t213 = (v6680 * v6619)
  t214 = (v6693 ^ v6691)
  t215 = (v6697 * v6691)
  t216 = (v6708 >> 0x3c)
  t217 = (v6717 >> 0x20)
  t218 = (v6719 >> (zext<64>(extract<7:0>(v6710)) & 0x3f))
  t219 = (v6726 ^ v6704)
  t220 = (v6733 * v6691)
  t221 = (v6740 ^ v6687)
  t222 = (v6751 ^ v6744)
  t223 = (v6762 ^ v6760)
  t224 = (v6764 * v6760)
  t225 = (v6775 >> 0x3c)
  t226 = (v6784 >> 0x20)
  t227 = (v6786 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
  t228 = (v6793 ^ v6771)
  t229 = (v6800 * v6760)
  t230 = (v6807 ^ v6687)
  t231 = (v6818 ^ v6811)
  t232 = (v6499 * v6662)
  t233 = (v6853 - v6827)
  t234 = (v6820 | v6753)
  t235 = zext<?>(v6910)
  t236 = concat(0x19b287d3495bd7, ((v6872 == 1) ? 0x1 : 0x0))
  t237 = (v6928 ^ v6926)
  t238 = (v6930 * v6926)
  t239 = (v6941 >> 0x3c)
  t240 = (v6950 >> 0x20)
  t241 = (v6952 >> (zext<64>(extract<7:0>(v6943)) & 0x3f))
  t242 = (v6959 ^ v6937)
  t243 = (v6979 * v6926)
  t244 = concat(0x0, (0x1 & ((v6872 == 1) ? 0x1 : 0x0)))
  t245 = (v6986 ^ v6687)
  t246 = concat(0x0, ((v7014 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v7021)
  t248 = zext<?>(v7024)
  t249 = (v7047 ^ v7045)
  t250 = (v7049 * v7045)
  t251 = (v7060 >> 0x3c)
  t252 = (v7069 >> 0x20)
  t253 = (v7071 >> (zext<64>(extract<7:0>(v7062)) & 0x3f))
  t254 = (v7078 ^ v7056)
  t255 = (v7085 * v7045)
  t256 = (v7092 ^ v6687)
  t257 = (v6863 + v6827)
  t258 = (v7096 - v7103)
  t259 = (v7119 + v7111)
  t260 = (v7121 * v7032)
  t261 = (v7129 + v7103)
  t262 = -(v7343)
  t263 = (v7353 - v7133)
  t264 = (v7550 - v7376)
  t265 = (v7562 + v7552)
  t266 = (v7345 - v7582)
  t267 = (v7602 ^ v7598)
  t268 = (v7604 * v7598)
  t269 = (v7615 >> 0x3c)
  t270 = (v7624 >> 0x20)
  t271 = (v7626 >> (zext<64>(extract<7:0>(v7617)) & 0x3f))
  t272 = (v7640 + v7590)
  t273 = (v7633 ^ v7611)
  t274 = (v7650 * v7598)
  t275 = (v7663 ^ v7661)
  t276 = (v7665 * v7661)
  t277 = (v7676 >> 0x3c)
  t278 = (v7685 >> 0x20)
  t279 = (v7687 >> (zext<64>(extract<7:0>(v7678)) & 0x3f))
  t280 = (v7694 ^ v7672)
  t281 = (v7701 * v7661)
  t282 = (v7657 ^ v7708)
  t283 = (v7719 ^ v7712)
  t284 = (v7730 ^ v7728)
  t285 = (v7732 * v7728)
  t286 = (v7743 >> 0x3c)
  t287 = (v7752 >> 0x20)
  t288 = (v7754 >> (zext<64>(extract<7:0>(v7745)) & 0x3f))
  t289 = (v7761 ^ v7739)
  t290 = (v7768 * v7728)
  t291 = (v7775 ^ v7708)
  t292 = (v7786 ^ v7779)
  t293 = (v7788 | v7721)
  t294 = concat(extract<63:8>(v7721), ((v7828 == 1) ? 0x1 : 0x0))
  t295 = concat(extract<63:8>(v7721), 0x0)
  t296 = (v7841 ^ v7839)
  t297 = (v7843 * v7839)
  t298 = (v7854 >> 0x3c)
  t299 = (v7863 >> 0x20)
  t300 = (v7865 >> (zext<64>(extract<7:0>(v7856)) & 0x3f))
  t301 = (v7872 ^ v7850)
  t302 = (v7879 * v7839)
  t303 = (v7886 ^ v7708)
  t304 = concat(0x0, ((v7912 == 1) ? 0x1 : 0x0))
  t305 = (v7920 ^ v7918)
  t306 = (v7922 * v7918)
  t307 = (v7933 >> 0x3c)
  t308 = (v7942 >> 0x20)
  t309 = (v7944 >> (zext<64>(extract<7:0>(v7935)) & 0x3f))
  t310 = (v7951 ^ v7929)
  t311 = (v7978 * v7918)
  t312 = (v7985 ^ v7708)
  t313 = (v7552 + v7989)
  t314 = (v8031 + v8023)
  t315 = (v7133 + v3832)
  t316 = (v8041 + v7582)
  t317 = (v8057 + v8069)
  t318 = (v8111 >> 0x14)
  t319 = (v8120 - v8113)
  t320 = (v8130 * v8132)
  t321 = (v8113 + v8134)
  t322 = (v8146 - v8138)
  t323 = (v8134 + v8160)
  t324 = (v8122 - v8164)
  t325 = (v8180 * v8182)
  t326 = (v8148 - v8160)
  t327 = (v8188 - v8184)
  t328 = (v8138 + v8160)
  t329 = (v8184 + v8206)
  t330 = (v8210 + v8212)
  t331 = (v8172 - v8212)
  t332 = (v8230 - v8138)
  t333 = (v8232 + v8242)
  t334 = (v8249 - v8160)
  t335 = (v8257 - v8184)
  t336 = (v8265 - v8206)
  t337 = (v8297 + v8289)
  t338 = (v8372 - v8374)
  t339 = (v8384 | v8132)
  t340 = (v8411 | v8393)
  t341 = (v8425 * v8376)
  t342 = (v8433 - v8374)
  t343 = (v8374 + v8427)
  t344 = (v8435 - v8427)
  t345 = (v8431 - v8427)
  t346 = zext<?>(v8503)
  t347 = zext<?>(v8508)
  t348 = (v8516 >> 0x1d)
  t349 = zext<?>(v8527)
  t350 = zext<?>(v8530)
  t351 = zext<?>(v8538)
  t352 = zext<?>(v8541)
  t353 = concat(0x0, ((v8562 == 0) ? 0x1 : 0x0))
  t354 = concat(0x0, (((~(v8577) & ~(v8581)) == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v8585)
  t356 = zext<?>(v8594)
  t357 = zext<?>(v8599)
  t358 = zext<?>(v8607)
  t359 = zext<?>(v8616)
  t360 = zext<?>(v8625)
  t361 = (v8617 << 0x1d)
  t362 = zext<?>(v8640)
  t363 = (v8641 | v8633)
  t364 = concat(extract<63:8>(v8633), ((v8657 == 1) ? 0x1 : 0x0))
  t365 = concat(extract<63:8>(v8586), ((v8670 == 1) ? 0x1 : 0x0))
  t366 = concat(0x0, (((v8562 == 0) ? 0x1 : 0x0) & ((v8670 == 1) ? 0x1 : 0x0)))
  t367 = concat(0x0, ((((v8562 == 0) ? 0x1 : 0x0) & ((v8670 == 1) ? 0x1 : 0x0)) | ((v8657 == 1) ? 0x1 : 0x0)))
  t368 = zext<?>(v8688)
  t369 = zext<?>(v8697)
  t370 = concat(extract<63:8>(v8698), ((v8711 == 1) ? 0x1 : 0x0))
  t371 = concat(0x0, ((((~(v8577) & ~(v8581)) == 1) ? 0x1 : 0x0) & ((v8711 == 1) ? 0x1 : 0x0)))
  t372 = concat(extract<63:8>(v8745), (((~(v8724) & ~(v8728)) == 1) ? 0x1 : 0x0))
  t373 = concat(extract<63:8>(v8745), ((((~(v8724) & ~(v8728)) == 1) ? 0x1 : 0x0) | ((((~(v8577) & ~(v8581)) == 1) ? 0x1 : 0x0) & ((v8711 == 1) ? 0x1 : 0x0))))
  t374 = (v8648 & v8778)
  t375 = concat(0x0, (((((v8562 == 0) ? 0x1 : 0x0) & ((v8670 == 1) ? 0x1 : 0x0)) | ((v8657 == 1) ? 0x1 : 0x0)) - ((((~(v8724) & ~(v8728)) == 1) ? 0x1 : 0x0) | ((((~(v8577) & ~(v8581)) == 1) ? 0x1 : 0x0) & ((v8711 == 1) ? 0x1 : 0x0)))))
  t376 = zext<?>(v8796)
  t377 = (v8797 << 0x3a)
  t378 = (v8780 | v8799)
  t379 = (v8838 - v8806)
  t380 = (v8840 * v8820)
  t381 = (v8848 + v8806)
  t382 = (v8892 * v8894)
  t383 = (v8873 + v8896)
  t384 = (v8882 - v8896)
  t385 = (v8916 - v8900)
  t386 = (v8926 + v8918)
  t387 = (v8908 - v8938)
  t388 = (v8942 + v8890)
  t389 = (v8918 + v6122)
  t390 = (v7543 - v6479)
  t391 = (v8976 + v8968)
  t392 = (v8986 * v8988)
  t393 = (v8994 * v8894)
  t394 = (v9000 + v8996)
  t395 = (v8996 - v9010)
  t396 = (v9033 + v9025)
  t397 = (v9035 * v8988)
  t398 = (v8960 - v8950)
  t399 = (v9049 - v8990)
  t400 = (v9025 - v9043)
  t401 = (v9085 + v9077)
  t402 = (v9077 - v9095)
  t403 = (v9107 + v9099)
  t404 = (v9109 + 0x59b49)
  t405 = (v8952 - v8990)
  t406 = (v9147 - v9067)
  t407 = (v9167 + v8900)
  t408 = (v9169 + v8990)
  t409 = (v9177 + v9067)
  t410 = (v9195 + v9193)
  t411 = (v9237 - v9230)
  t412 = (v9247 + v9239)
  t413 = (v9284 | v9291)
  t414 = (v9300 * v9249)
  t415 = (v9313 + v9307)
  t416 = (v9342 - v9344)
  t417 = (v9346 * v8820)
  t418 = (v9354 + v9344)
  t419 = (v9377 & 0xffffffffffffff00)
  t420 = (v9381 - v9388)
  t421 = (v9390 + v6911)
  t422 = (v9379 - v9388)
  t423 = (v9414 * v9416)
  t424 = (v9398 - v9418)
  t425 = (v9430 + v9418)
  t426 = (v9291 | v9065)
  t427 = (v9388 + v9434)
  t428 = (v9406 - v9434)
  t429 = (v9442 * v9457)
  t430 = (v9449 + v9465)
  t431 = (v9434 + v9465)
  t432 = (v9457 - v9465)
  t433 = -(v9477)
  t434 = (v9554 - v9546)
  t435 = (v9564 + v9556)
  t436 = (v9546 + v3832)
  t437 = (v9582 + v9574)
  t438 = (v9615 * v9416)
  t439 = (v9629 + v9621)
  t440 = (v9651 + v9643)
  t441 = (v9617 + v3886)
  t442 = (v9665 + v9010)
  t443 = (v9673 + v9043)
  t444 = (v9681 + v9095)
  t445 = (v9721 + v9713)
  t446 = (v9723 + v8079)
  t447 = extract<63:56>(v2048)
  t448 = extract<55:48>(v2048)
  t449 = extract<47:40>(v2048)
  t450 = extract<39:32>(v2048)
  t451 = extract<31:24>(v2048)
  t452 = extract<23:16>(v2048)
  t453 = extract<15:8>(v2048)
  t454 = extract<63:56>(v2050)
  t455 = extract<55:48>(v2050)
  t456 = extract<47:40>(v2050)
  t457 = extract<39:32>(v2050)
  t458 = extract<31:24>(v2050)
  t459 = extract<23:16>(v2050)
  t460 = extract<15:8>(v2050)
  t461 = extract<63:56>(v2054)
  t462 = extract<55:48>(v2054)
  t463 = extract<47:40>(v2054)
  t464 = extract<39:32>(v2054)
  t465 = extract<31:24>(v2054)
  t466 = extract<23:16>(v2054)
  t467 = extract<15:8>(v2054)
  t468 = extract<63:56>(v2058)
  t469 = extract<55:48>(v2058)
  t470 = extract<47:40>(v2058)
  t471 = extract<39:32>(v2058)
  t472 = extract<31:24>(v2058)
  t473 = extract<23:16>(v2058)
  t474 = extract<15:8>(v2058)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2051)
  t483 = extract<55:48>(v2051)
  t484 = extract<47:40>(v2051)
  t485 = extract<39:32>(v2051)
  t486 = extract<31:24>(v2051)
  t487 = extract<23:16>(v2051)
  t488 = extract<15:8>(v2051)
  t489 = extract<63:56>(v2053)
  t490 = extract<55:48>(v2053)
  t491 = extract<47:40>(v2053)
  t492 = extract<39:32>(v2053)
  t493 = extract<31:24>(v2053)
  t494 = extract<23:16>(v2053)
  t495 = extract<15:8>(v2053)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2057)
  t504 = extract<55:48>(v2057)
  t505 = extract<47:40>(v2057)
  t506 = extract<39:32>(v2057)
  t507 = extract<31:24>(v2057)
  t508 = extract<23:16>(v2057)
  t509 = extract<15:8>(v2057)
  t510 = extract<63:56>(v2403)
  t511 = extract<55:48>(v2403)
  t512 = extract<47:40>(v2403)
  t513 = extract<39:32>(v2403)
  t514 = extract<31:24>(v2403)
  t515 = extract<23:16>(v2403)
  t516 = extract<15:8>(v2403)
  t517 = extract<63:56>(v2059)
  t518 = extract<55:48>(v2059)
  t519 = extract<47:40>(v2059)
  t520 = extract<39:32>(v2059)
  t521 = extract<31:24>(v2059)
  t522 = extract<23:16>(v2059)
  t523 = extract<15:8>(v2059)
  t524 = extract<63:56>(v2049)
  t525 = extract<55:48>(v2049)
  t526 = extract<47:40>(v2049)
  t527 = extract<39:32>(v2049)
  t528 = extract<31:24>(v2049)
  t529 = extract<23:16>(v2049)
  t530 = extract<15:8>(v2049)
  t531 = extract<63:56>(v2794)
  t532 = extract<55:48>(v2794)
  t533 = extract<47:40>(v2794)
  t534 = extract<39:32>(v2794)
  t535 = extract<31:24>(v2794)
  t536 = extract<23:16>(v2794)
  t537 = extract<15:8>(v2794)
  t538 = extract<63:56>(v2891)
  t539 = extract<55:48>(v2891)
  t540 = extract<47:40>(v2891)
  t541 = extract<39:32>(v2891)
  t542 = extract<31:24>(v2891)
  t543 = extract<23:16>(v2891)
  t544 = extract<15:8>(v2891)
  t545 = extract<63:56>(v2940)
  t546 = extract<55:48>(v2940)
  t547 = extract<47:40>(v2940)
  t548 = extract<39:32>(v2940)
  t549 = extract<31:24>(v2940)
  t550 = extract<23:16>(v2940)
  t551 = extract<15:8>(v2940)
  t552 = extract<31:0>((v3067 + v3059))
  t553 = (0x3317f400 & extract<31:0>(v3067))
  t554 = (v3076 + v3076)
  t555 = (v3073 - v3084)
  t556 = extract<31:0>(v3067)
  t557 = extract<63:56>(v3067)
  t558 = extract<55:48>(v3067)
  t559 = extract<47:40>(v3067)
  t560 = extract<39:32>(v3067)
  t561 = extract<31:24>(v3067)
  t562 = extract<23:16>(v3067)
  t563 = extract<15:8>(v3067)
  t564 = (v3106 & 0x1fffffff)
  t565 = extract<31:24>(v3120)
  t566 = extract<23:16>(v3120)
  t567 = extract<15:8>(v3120)
  t568 = (v3073 & 0x1fffffff)
  t569 = (v3095 & 0x1fffffff)
  t570 = (v3095 + 0x19950e3d)
  t571 = (v3178 & 0x1fffffff)
  t572 = extract<63:56>(v3197)
  t573 = extract<55:48>(v3197)
  t574 = extract<47:40>(v3197)
  t575 = extract<39:32>(v3197)
  t576 = extract<31:24>(v3197)
  t577 = extract<23:16>(v3197)
  t578 = extract<15:8>(v3197)
  t579 = extract<31:0>(v3197)
  t580 = (v3215 & 0x1fffffff)
  t581 = extract<31:24>(v3218)
  t582 = extract<23:16>(v3218)
  t583 = extract<15:8>(v3218)
  t584 = (0x1317f400 - v3158)
  t585 = (v3168 - v3158)
  t586 = (v3187 - 0x19950e3d)
  t587 = extract<63:56>(v3438)
  t588 = extract<55:48>(v3438)
  t589 = extract<47:40>(v3438)
  t590 = extract<39:32>(v3438)
  t591 = extract<31:24>(v3438)
  t592 = extract<23:16>(v3438)
  t593 = extract<15:8>(v3438)
  t594 = (0x2499df33 & extract<31:0>(v3438))
  t595 = (v3456 + extract<31:0>(v3265))
  t596 = extract<31:0>((v3248 + v3473))
  t597 = (v3475 - v3464)
  t598 = (v3480 + 0x124cef99)
  t599 = (v3489 + extract<31:0>(v3284))
  t600 = extract<31:0>((v3501 + v3509))
  t601 = (v3489 & 0x1fffffff)
  t602 = extract<31:24>(v3541)
  t603 = extract<23:16>(v3541)
  t604 = extract<15:8>(v3541)
  t605 = (v3511 & 0x1fffffff)
  t606 = extract<63:56>(v3582)
  t607 = extract<55:48>(v3582)
  t608 = extract<47:40>(v3582)
  t609 = extract<39:32>(v3582)
  t610 = extract<31:24>(v3582)
  t611 = extract<23:16>(v3582)
  t612 = extract<15:8>(v3582)
  t613 = (0x1891b1 & extract<31:0>(v3582))
  t614 = (v3475 & 0x1fffffff)
  t615 = (0x124cef99 + v3475)
  t616 = (v3624 & 0x1fffffff)
  t617 = (0x124cef99 - v3642)
  t618 = (v3556 - 0x1f291e2d)
  t619 = (v3500 & 0x1fffffff)
  t620 = (v3541 - v3642)
  t621 = -(v3464)
  t622 = (v3712 & 0x1fffffff)
  t623 = extract<63:56>(v3566)
  t624 = extract<55:48>(v3566)
  t625 = extract<47:40>(v3566)
  t626 = extract<39:32>(v3566)
  t627 = extract<31:24>(v3566)
  t628 = extract<23:16>(v3566)
  t629 = extract<15:8>(v3566)
  t630 = ((((extract<7:0>(v3566) + ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))) + 0x9) + ((((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) | ((v3671 == 1) ? 0x1 : 0x0))) - ((((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)) | (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3607)))
  t631 = zext<?>(v3803)
  t632 = extract<63:56>(v3845)
  t633 = extract<55:48>(v3845)
  t634 = extract<47:40>(v3845)
  t635 = extract<39:32>(v3845)
  t636 = extract<31:24>(v3845)
  t637 = extract<23:16>(v3845)
  t638 = extract<15:8>(v3845)
  t639 = extract<63:56>(v3858)
  t640 = extract<55:48>(v3858)
  t641 = extract<47:40>(v3858)
  t642 = extract<39:32>(v3858)
  t643 = extract<31:24>(v3858)
  t644 = extract<23:16>(v3858)
  t645 = extract<15:8>(v3858)
  t646 = extract<63:56>(v3871)
  t647 = extract<55:48>(v3871)
  t648 = extract<47:40>(v3871)
  t649 = extract<39:32>(v3871)
  t650 = extract<31:24>(v3871)
  t651 = extract<23:16>(v3871)
  t652 = extract<15:8>(v3871)
  t653 = extract<63:56>(v3899)
  t654 = extract<55:48>(v3899)
  t655 = extract<47:40>(v3899)
  t656 = extract<39:32>(v3899)
  t657 = extract<31:24>(v3899)
  t658 = extract<23:16>(v3899)
  t659 = extract<15:8>(v3899)
  t660 = extract<63:56>(v3925)
  t661 = extract<55:48>(v3925)
  t662 = extract<47:40>(v3925)
  t663 = extract<39:32>(v3925)
  t664 = extract<31:24>(v3925)
  t665 = extract<23:16>(v3925)
  t666 = extract<15:8>(v3925)
  t667 = extract<63:56>(v3938)
  t668 = extract<55:48>(v3938)
  t669 = extract<47:40>(v3938)
  t670 = extract<39:32>(v3938)
  t671 = extract<31:24>(v3938)
  t672 = extract<23:16>(v3938)
  t673 = extract<15:8>(v3938)
  t674 = extract<63:56>(v3951)
  t675 = extract<55:48>(v3951)
  t676 = extract<47:40>(v3951)
  t677 = extract<39:32>(v3951)
  t678 = extract<31:24>(v3951)
  t679 = extract<23:16>(v3951)
  t680 = extract<15:8>(v3951)
  t681 = extract<63:56>(v3964)
  t682 = extract<55:48>(v3964)
  t683 = extract<47:40>(v3964)
  t684 = extract<39:32>(v3964)
  t685 = extract<31:24>(v3964)
  t686 = extract<23:16>(v3964)
  t687 = extract<15:8>(v3964)
  t688 = extract<63:56>(v3823)
  t689 = extract<55:48>(v3823)
  t690 = extract<47:40>(v3823)
  t691 = extract<39:32>(v3823)
  t692 = extract<31:24>(v3823)
  t693 = extract<23:16>(v3823)
  t694 = extract<15:8>(v3823)
  t695 = extract<63:56>(v4391)
  t696 = extract<55:48>(v4391)
  t697 = extract<47:40>(v4391)
  t698 = extract<39:32>(v4391)
  t699 = extract<31:24>(v4391)
  t700 = extract<23:16>(v4391)
  t701 = extract<15:8>(v4391)
  t702 = extract<63:56>(v4463)
  t703 = extract<55:48>(v4463)
  t704 = extract<47:40>(v4463)
  t705 = extract<39:32>(v4463)
  t706 = extract<31:24>(v4463)
  t707 = extract<23:16>(v4463)
  t708 = extract<15:8>(v4463)
  t709 = extract<63:56>(v4505)
  t710 = extract<55:48>(v4505)
  t711 = extract<47:40>(v4505)
  t712 = extract<39:32>(v4505)
  t713 = extract<31:24>(v4505)
  t714 = extract<23:16>(v4505)
  t715 = extract<15:8>(v4505)
  t716 = extract<31:0>((v4488 + v4523))
  t717 = (extract<31:0>(v4488) & extract<31:0>(v4523))
  t718 = (v4528 + v4528)
  t719 = (v4525 - v4536)
  t720 = (v4525 & 0x1fffffff)
  t721 = (v4547 & 0x1fffffff)
  t722 = (v4547 + 0x19950e3d)
  t723 = (v4578 & 0x1fffffff)
  t724 = (v3120 - v4558)
  t725 = (extract<31:0>(v4612) + extract<31:0>(v4610))
  t726 = (v4568 - v4558)
  t727 = (v4614 - extract<31:0>(v4638))
  t728 = (v4587 - 0x19950e3d)
  t729 = (extract<31:0>(v4430) * 0x55ef9)
  t730 = (extract<31:0>(v4414) * 0x17698)
  t731 = (v4673 + v4668)
  t732 = (extract<31:0>(v4687) + v4678)
  t733 = (extract<31:0>(v4710) * 0x4cc5fd)
  t734 = (v4717 + extract<31:0>(v4703))
  t735 = (v4722 + v4694)
  t736 = (v4463 - v4498)
  t737 = (v4740 - v4498)
  t738 = ((extract<31:0>(v4766) + v4731) + zext<?>(v4770))
  t739 = (v4776 << 0x11)
  t740 = (extract<31:0>(v4744) | v4787)
  t741 = (v4776 << 0x12)
  t742 = (extract<31:0>(v4803) | v4812)
  t743 = (v4820 & extract<31:0>(v3438))
  t744 = (v4642 - v4828)
  t745 = (v4836 + v4795)
  t746 = (v4847 + extract<31:0>(v4666))
  t747 = extract<31:0>((v4859 + v4867))
  t748 = (v4776 >> 0xb)
  t749 = (v4890 & extract<31:0>(v3582))
  t750 = (v4847 & 0x1fffffff)
  t751 = (v4869 & 0x1fffffff)
  t752 = (v4776 >> 0xc)
  t753 = (v4614 + v4795)
  t754 = (v4932 & 0x1fffffff)
  t755 = (v3218 - v4941)
  t756 = (v4795 + extract<31:0>(v4610))
  t757 = (v4959 & 0x1fffffff)
  t758 = (v4858 & 0x1fffffff)
  t759 = (v4916 - 0x1f291e2d)
  t760 = (v4908 - v4941)
  t761 = (v4828 + extract<31:0>(v4638))
  t762 = -(v5034)
  t763 = (v5043 & 0x1fffffff)
  t764 = ((((extract<7:0>(v4924) + v3768) + (((((~(v4604) & ~(v4608)) == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)) | (((~(v4951) & ~(v4955)) == 1) ? 0x1 : 0x0))) + (((v5009 == 1) ? 0x1 : 0x0) | (((v4660 == 1) ? 0x1 : 0x0) & ((v4996 == 1) ? 0x1 : 0x0)))) - ((((((~(v4632) & ~(v4636)) == 1) ? 0x1 : 0x0) & ((v5057 == 1) ? 0x1 : 0x0)) | (((~(v5026) & ~(v5030)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4898)))
  t765 = zext<?>(v5115)
  t766 = extract<63:56>(v5135)
  t767 = extract<55:48>(v5135)
  t768 = extract<47:40>(v5135)
  t769 = extract<39:32>(v5135)
  t770 = extract<31:24>(v5135)
  t771 = extract<23:16>(v5135)
  t772 = extract<15:8>(v5135)
  t773 = extract<63:56>(v6479)
  t774 = extract<55:48>(v6479)
  t775 = extract<47:40>(v6479)
  t776 = extract<39:32>(v6479)
  t777 = extract<31:24>(v6479)
  t778 = extract<23:16>(v6479)
  t779 = extract<15:8>(v6479)
  t780 = extract<63:56>(v6567)
  t781 = extract<55:48>(v6567)
  t782 = extract<47:40>(v6567)
  t783 = extract<39:32>(v6567)
  t784 = extract<31:24>(v6567)
  t785 = extract<23:16>(v6567)
  t786 = extract<15:8>(v6567)
  t787 = (v6591 - v6598)
  t788 = (extract<31:0>(v6617) & extract<31:0>(v6521))
  t789 = extract<63:56>(v6662)
  t790 = extract<55:48>(v6662)
  t791 = extract<47:40>(v6662)
  t792 = extract<39:32>(v6662)
  t793 = extract<31:24>(v6661)
  t794 = extract<23:16>(v6661)
  t795 = extract<15:8>(v6661)
  t796 = extract<63:56>(v6878)
  t797 = extract<55:48>(v6878)
  t798 = extract<47:40>(v6878)
  t799 = extract<39:32>(v6878)
  t800 = extract<31:24>(v6878)
  t801 = extract<23:16>(v6878)
  t802 = extract<15:8>(v6878)
  t803 = extract<63:56>(v6895)
  t804 = extract<55:48>(v6895)
  t805 = extract<47:40>(v6895)
  t806 = extract<39:32>(v6895)
  t807 = extract<31:24>(v6895)
  t808 = extract<23:16>(v6895)
  t809 = extract<15:8>(v6895)
  t810 = zext<?>(v6577)
  t811 = extract<63:56>(v6911)
  t812 = extract<55:48>(v6911)
  t813 = extract<47:40>(v6911)
  t814 = extract<39:32>(v6911)
  t815 = extract<31:24>(v6910)
  t816 = extract<23:16>(v6910)
  t817 = extract<15:8>(v6910)
  t818 = (v6999 - v7006)
  t819 = (0x1 & ((v6872 == 1) ? 0x1 : 0x0))
  t820 = zext<?>(v7020)
  t821 = (extract<31:0>(v7018) & v7021)
  t822 = extract<63:56>(v7025)
  t823 = extract<55:48>(v7025)
  t824 = extract<47:40>(v7025)
  t825 = extract<39:32>(v7025)
  t826 = extract<31:24>(v7024)
  t827 = extract<23:16>(v7024)
  t828 = extract<15:8>(v7024)
  t829 = (v7890 - v7897)
  t830 = extract<63:56>(v7989)
  t831 = extract<55:48>(v7989)
  t832 = extract<47:40>(v7989)
  t833 = extract<39:32>(v7989)
  t834 = extract<31:24>(v7989)
  t835 = extract<23:16>(v7989)
  t836 = extract<15:8>(v7989)
  t837 = extract<63:56>(v8079)
  t838 = extract<55:48>(v8079)
  t839 = extract<47:40>(v8079)
  t840 = extract<39:32>(v8079)
  t841 = extract<31:24>(v8079)
  t842 = extract<23:16>(v8079)
  t843 = extract<15:8>(v8079)
  t844 = extract<63:56>(v8353)
  t845 = extract<55:48>(v8353)
  t846 = extract<47:40>(v8353)
  t847 = extract<39:32>(v8353)
  t848 = extract<31:24>(v8353)
  t849 = extract<23:16>(v8353)
  t850 = extract<15:8>(v8353)
  t851 = extract<63:56>(v8393)
  t852 = extract<55:48>(v8393)
  t853 = extract<47:40>(v8393)
  t854 = extract<39:32>(v8393)
  t855 = extract<31:0>(v8501)
  t856 = (v8503 & 0x1fffffff)
  t857 = extract<31:0>(v8518)
  t858 = (v8527 | 0x7ffff)
  t859 = extract<31:0>((0xffffffffffffffff + v8109))
  t860 = (v8538 & 0x1fffffff)
  t861 = (v8541 - 0x1fffffff)
  t862 = (v8508 - v8541)
  t863 = (extract<31:0>(v8518) + extract<31:0>(v8566))
  t864 = extract<31:0>((v8586 + v8525))
  t865 = (v8594 & 0x1fffffff)
  t866 = (v8594 - v8530)
  t867 = (v8607 - extract<31:0>(v8583))
  t868 = (0x1fffffff & v8616)
  t869 = (extract<31:0>(v8109) & 0x1fffffff)
  t870 = (v8599 - 0x7ffff)
  t871 = (v8585 & 0x1fffffff)
  t872 = (v8530 + extract<31:0>(v8583))
  t873 = -(v8688)
  t874 = (v8697 & 0x1ff80001)
  t875 = (v8625 - v8599)
  t876 = extract<63:56>(v8732)
  t877 = extract<55:48>(v8732)
  t878 = extract<47:40>(v8732)
  t879 = extract<39:32>(v8732)
  t880 = extract<31:24>(v8732)
  t881 = extract<23:16>(v8732)
  t882 = extract<15:8>(v8732)
  t883 = extract<63:56>(v8745)
  t884 = extract<55:48>(v8745)
  t885 = extract<47:40>(v8745)
  t886 = extract<39:32>(v8745)
  t887 = extract<31:24>(v8745)
  t888 = extract<23:16>(v8745)
  t889 = extract<15:8>(v8745)
  t890 = extract<63:56>(v8493)
  t891 = extract<55:48>(v8493)
  t892 = extract<47:40>(v8493)
  t893 = extract<39:32>(v8493)
  t894 = extract<31:24>(v8493)
  t895 = extract<23:16>(v8493)
  t896 = extract<15:8>(v8493)
  t897 = (((((v8562 == 0) ? 0x1 : 0x0) & ((v8670 == 1) ? 0x1 : 0x0)) | ((v8657 == 1) ? 0x1 : 0x0)) - ((((~(v8724) & ~(v8728)) == 1) ? 0x1 : 0x0) | ((((~(v8577) & ~(v8581)) == 1) ? 0x1 : 0x0) & ((v8711 == 1) ? 0x1 : 0x0))))
  t898 = zext<?>(v8795)
  t899 = extract<63:56>(v8820)
  t900 = extract<55:48>(v8820)
  t901 = extract<47:40>(v8820)
  t902 = extract<39:32>(v8820)
  t903 = extract<31:24>(v8820)
  t904 = extract<23:16>(v8820)
  t905 = extract<15:8>(v8820)
  t906 = extract<63:56>(v8852)
  t907 = extract<55:48>(v8852)
  t908 = extract<47:40>(v8852)
  t909 = extract<39:32>(v8852)
  t910 = extract<31:24>(v8852)
  t911 = extract<23:16>(v8852)
  t912 = extract<15:8>(v8852)
  t913 = extract<63:56>(v9010)
  t914 = extract<55:48>(v9010)
  t915 = extract<47:40>(v9010)
  t916 = extract<39:32>(v9010)
  t917 = extract<31:24>(v9010)
  t918 = extract<23:16>(v9010)
  t919 = extract<15:8>(v9010)
  t920 = extract<63:56>(v9205)
  t921 = extract<55:48>(v9205)
  t922 = extract<47:40>(v9205)
  t923 = extract<39:32>(v9205)
  t924 = extract<31:24>(v9205)
  t925 = extract<23:16>(v9205)
  t926 = extract<15:8>(v9205)
  t927 = extract<63:56>(v9321)
  t928 = extract<55:48>(v9321)
  t929 = extract<47:40>(v9321)
  t930 = extract<39:32>(v9321)
  t931 = extract<31:24>(v9321)
  t932 = extract<23:16>(v9321)
  t933 = extract<15:8>(v9321)
  t934 = extract<63:56>(v9358)
  t935 = extract<55:48>(v9358)
  t936 = extract<47:40>(v9358)
  t937 = extract<39:32>(v9358)
  t938 = extract<31:24>(v9358)
  t939 = extract<23:16>(v9358)
  t940 = extract<15:8>(v9358)
  t941 = extract<63:56>(v9527)
  t942 = extract<55:48>(v9527)
  t943 = extract<47:40>(v9527)
  t944 = extract<39:32>(v9527)
  t945 = extract<31:24>(v9527)
  t946 = extract<23:16>(v9527)
  t947 = extract<15:8>(v9527)
  t948 = extract<63:56>(v9596)
  t949 = extract<55:48>(v9596)
  t950 = extract<47:40>(v9596)
  t951 = extract<39:32>(v9596)
  t952 = extract<31:24>(v9596)
  t953 = extract<23:16>(v9596)
  t954 = extract<15:8>(v9596)
  t955 = extract<7:0>(v9797)
  t956 = (0x2 * extract<7:0>(v9797))
  t957 = (0x3 * extract<7:0>(v9797))
  t958 = (0x4 * extract<7:0>(v9797))
  t959 = (0x5 * extract<7:0>(v9797))
  t960 = (0x6 * extract<7:0>(v9797))
  t961 = (0x7 * extract<7:0>(v9797))
  t962 = (0x8 * extract<7:0>(v9797))
  t963 = (0x9 * extract<7:0>(v9797))
  t964 = (0xa * extract<7:0>(v9797))
  t965 = (0xb * extract<7:0>(v9797))
  t966 = (0xc * extract<7:0>(v9797))
  t967 = (0xd * extract<7:0>(v9797))
  t968 = (0xe * extract<7:0>(v9797))
  t969 = (0xf * extract<7:0>(v9797))
  t970 = (0x10 * extract<7:0>(v9797))
  t971 = (0x11 * extract<7:0>(v9797))
  t972 = (0x12 * extract<7:0>(v9797))
  t973 = (0x13 * extract<7:0>(v9797))
  t974 = (0x14 * extract<7:0>(v9797))
  t975 = (0x15 * extract<7:0>(v9797))
  t976 = (0x16 * extract<7:0>(v9797))
  t977 = (0x17 * extract<7:0>(v9797))
  t978 = (0x18 * extract<7:0>(v9797))
  t979 = (0x19 * extract<7:0>(v9797))
  t980 = (0x1a * extract<7:0>(v9797))
  t981 = (0x1b * extract<7:0>(v9797))
  t982 = (0x1c * extract<7:0>(v9797))
  t983 = (0x1d * extract<7:0>(v9797))
  t984 = (0x1e * extract<7:0>(v9797))
  t985 = (0x1f * extract<7:0>(v9797))
  t986 = (0x20 * extract<7:0>(v9797))
  t987 = (0x21 * extract<7:0>(v9797))
  t988 = (0x22 * extract<7:0>(v9797))
  t989 = (0x23 * extract<7:0>(v9797))
  t990 = (0x24 * extract<7:0>(v9797))
  t991 = (0x25 * extract<7:0>(v9797))
  t992 = (0x26 * extract<7:0>(v9797))
  t993 = (0x27 * extract<7:0>(v9797))
  t994 = (0x28 * extract<7:0>(v9797))
  t995 = (0x29 * extract<7:0>(v9797))
  t996 = (0x2a * extract<7:0>(v9797))
  t997 = (0x2b * extract<7:0>(v9797))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141651920: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14280e2e1: mov rbp, rsp
    rbp = v2770;

    // 0x14280e2f0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14280e2f8: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14280e34e: sub rax, rsi
    rax = t1;

    // 0x14280e355: sub rax, r8
    rax = t2;

    // 0x14280e362: add rcx, rax
    rcx = t3;

    // 0x14280e365: imul rcx, rdx
    rcx = v2920;

    // 0x14280e369: add r8, rsi
    r8 = t4;

    // 0x14280e36c: add r8, rcx
    r8 = t5;

    // 0x14280e37b: mov rax, rdi
    rax = v2792;

    // 0x14280e393: mov rcx, rsi
    rcx = v2995;

    // 0x14280e39a: mov rdx, r12
    rdx = v2673;

    // 0x14280e3ab: mov r9, r12
    r9 = v3021;

    // 0x14280e3c0: mov r10, r9
    r10 = v3049;

    // 0x14280e3c6: mov r15, qword ptr [rdx + 0x120]
    r15 = v2057;

    // 0x14280e3cd: mov rcx, r9
    rcx = v3059;

    // 0x14280e3d3: lea r11d, [r15 + r9]
    r11 = t6;

    // 0x14280e3d7: and r9d, r15d
    r9 = t7;

    // 0x14280e3da: add r9d, r9d
    r9 = t8;

    // 0x14280e3dd: mov r8d, r11d
    r8 = t6;

    // 0x14280e3e0: sub r11d, r9d
    r11 = t9;

    // 0x14280e3e8: mov r9d, r15d
    r9 = t10;

    // 0x14280e3ef: and r9d, edx
    r9 = t11;

    // 0x14280e408: and r8d, edx
    r8 = t12;

    // 0x14280e40b: mov r13d, r11d
    r13 = t9;

    // 0x14280e40e: and r13d, edx
    r13 = t13;

    // 0x14280e417: add r11d, r9d
    r11 = t14;

    // 0x14280e41a: and r11d, edx
    r11 = t15;

    // 0x14280e41d: mov r9, r15
    r9 = v3067;

    // 0x14280e420: shr r9, 0x1d
    r9 = t16;

    // 0x14280e428: mov r15d, r9d
    r15 = t17;

    // 0x14280e42b: and r15d, edx
    r15 = t18;

    // 0x14280e438: seta r14b
    r14 = t19;

    // 0x14280e442: seta r9b
    r9 = t20;

    // 0x14280e451: setb r13b
    r13 = t21;

    // 0x14280e46d: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x14280e480: mov r12, rcx
    r12 = v3144;

    // 0x14280e4a8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3067;

    // 0x14280e4ac: mov rdx, rbx
    rdx = v3434;

    // 0x14280e4af: shr rdx, 0x1c
    rdx = t22;

    // 0x14280e4b7: and ecx, edx
    rcx = t23;

    // 0x14280e4b9: add ecx, r9d
    rcx = t24;

    // 0x14280e4bc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3197;

    // 0x14280e4c0: lea r8d, [r14 + rdx]
    r8 = t25;

    // 0x14280e4c4: mov r10d, r8d
    r10 = t25;

    // 0x14280e4c7: sub r10d, ecx
    r10 = t26;

    // 0x14280e4ca: add r10d, r12d
    r10 = t27;

    // 0x14280e4cd: mov r15d, r10d
    r15 = t27;

    // 0x14280e4d0: add r10d, r13d
    r10 = t28;

    // 0x14280e4d8: lea edi, [r10 + rdx]
    rdi = t29;

    // 0x14280e4dc: mov esi, edi
    rsi = t29;

    // 0x14280e4de: shl rdi, 0x1d
    rdi = t30;

    // 0x14280e4e2: or r11, rdi
    r11 = t31;

    // 0x14280e4ef: and r15d, edi
    r15 = t32;

    // 0x14280e4f6: and esi, edi
    rsi = t33;

    // 0x14280e4f8: mov r15, rbx
    r15 = v3434;

    // 0x14280e4fb: shr r15, 0x3a
    r15 = t34;

    // 0x14280e504: shr rbx, 0x39
    rbx = t35;

    // 0x14280e50f: and eax, ebx
    rax = t36;

    // 0x14280e518: sete bl
    rbx = t37;

    // 0x14280e51b: add r12d, r8d
    r12 = t38;

    // 0x14280e51e: and r14b, bl
    r14 = t39;

    // 0x14280e526: and r12d, ebx
    r12 = t40;

    // 0x14280e52c: seta bl
    rbx = t41;

    // 0x14280e52f: or bl, r14b
    rbx = t42;

    // 0x14280e539: setb dl
    rdx = t43;

    // 0x14280e543: sete sil
    rsi = t44;

    // 0x14280e547: and r13b, sil
    r13 = t45;

    // 0x14280e54a: or r13b, dl
    r13 = t46;

    // 0x14280e551: seta dl
    rdx = t47;

    // 0x14280e554: neg ecx
    rcx = t48;

    // 0x14280e55c: sete cl
    rcx = t49;

    // 0x14280e55f: and r9b, cl
    r9 = t50;

    // 0x14280e562: or r9b, dl
    r9 = t51;

    // 0x14280e565: add r9b, al
    r9 = t52;

    // 0x14280e568: add r15b, 0x31
    r15 = t53;

    // 0x14280e570: add dil, r15b
    rdi = t54;

    // 0x14280e573: add dil, bl
    rdi = t55;

    // 0x14280e576: add dil, r13b
    rdi = t56;

    // 0x14280e579: sub dil, r9b
    rdi = t57;

    // 0x14280e57c: movzx eax, dil
    rax = t58;

    // 0x14280e580: shl rax, 0x3a
    rax = t59;

    // 0x14280e58e: and r11, rcx
    r11 = t60;

    // 0x14280e591: or r11, rax
    r11 = t61;

    // 0x14280e594: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x14280e59b: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14280e5a5: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14280e5ad: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14280e5b8: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14280e5c3: mov r9, qword ptr [rax + 0xa8]
    r9 = v2315;

    // 0x14280e5ca: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x14280e5d8: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14280e5e6: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x14280e5f1: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14280e5ff: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14280e60d: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14280e61b: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14280e633: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2940;

    // 0x14280e648: mov r11, qword ptr [rbp - 0x58]
    r11 = v2796;

    // 0x14280e669: mov r14, qword ptr [rbp - 0x48]
    r14 = v2891;

    // 0x14280e66d: lea rdx, [rax + r14]
    rdx = t62;

    // 0x14280e671: mov r15, qword ptr [rbp - 0x18]
    r15 = v2865;

    // 0x14280e675: imul rdx, r15
    rdx = v4025;

    // 0x14280e682: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2794;

    // 0x14280e689: lea rsi, [rcx + r8]
    rsi = t63;

    // 0x14280e69d: mov rsi, r14
    rsi = v4023;

    // 0x14280e6a0: sub rsi, rdx
    rsi = t64;

    // 0x14280e6ad: add rdi, rsi
    rdi = t65;

    // 0x14280e6b0: imul rdi, r15
    rdi = v4079;

    // 0x14280e6b4: add rdx, r8
    rdx = t66;

    // 0x14280e6b7: add rdx, rdi
    rdx = t67;

    // 0x14280e6e3: mov rsi, r14
    rsi = v4023;

    // 0x14280e6e6: sub rsi, rdx
    rsi = t68;

    // 0x14280e6f3: add rdi, rsi
    rdi = t69;

    // 0x14280e6f6: imul rdi, r15
    rdi = v4154;

    // 0x14280e6fa: add rdx, r8
    rdx = t70;

    // 0x14280e6fd: add rdx, rdi
    rdx = t71;

    // 0x14280e71d: mov rdx, r10
    rdx = v4205;

    // 0x14280e72d: imul rax, r15
    rax = v4217;

    // 0x14280e73b: mov rsi, qword ptr [rax + rcx]
    rsi = t72;

    // 0x14280e74c: mov rcx, rdx
    rcx = v4209;

    // 0x14280e75f: imul rdx, r15
    rdx = v4282;

    // 0x14280e769: mov rcx, r10
    rcx = v4205;

    // 0x14280e773: sub rcx, rsi
    rcx = t73;

    // 0x14280e776: imul rcx, r15
    rcx = v4323;

    // 0x14280e77a: mov rcx, qword ptr [rcx + rsi]
    rcx = t72;

    // 0x14280e799: mov rsi, r14
    rsi = v4023;

    // 0x14280e79c: sub rsi, rdx
    rsi = t74;

    // 0x14280e7a9: add rax, rsi
    rax = t75;

    // 0x14280e7ac: imul rax, r15
    rax = v4371;

    // 0x14280e7b0: add rdx, r8
    rdx = t76;

    // 0x14280e7b3: add rdx, rax
    rdx = t77;

    // 0x14280e7ba: mov rdx, rcx
    rdx = v4335;

    // 0x14280e7c2: and rdx, rsi
    rdx = t78;

    // 0x14280e7c5: mov rax, rcx
    rax = v4335;

    // 0x14280e7c8: shr rax, 0x17
    rax = t79;

    // 0x14280e7cc: and rax, rsi
    rax = t80;

    // 0x14280e7cf: imul r10, rdx, 0x55ef9
    r10 = t81;

    // 0x14280e7d6: mov rsi, r10
    rsi = v4437;

    // 0x14280e7d9: shl rsi, 0x17
    rsi = t82;

    // 0x14280e7dd: imul r9, rax, 0x4cc5fd
    r9 = t83;

    // 0x14280e7e4: mov rdi, r9
    rdi = v4450;

    // 0x14280e7e7: shl rdi, 0x17
    rdi = t84;

    // 0x14280e7eb: imul r8, rdx, 0x4cc5fd
    r8 = t85;

    // 0x14280e7f6: add rdi, r8
    rdi = t86;

    // 0x14280e7f9: mov r14, rdi
    r14 = v4478;

    // 0x14280e7fc: add rdi, rsi
    rdi = t87;

    // 0x14280e809: and r14, rsi
    r14 = t88;

    // 0x14280e80c: and rsi, rdi
    rsi = t89;

    // 0x14280e813: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3067;

    // 0x14280e817: lea r15d, [rdi + rsi]
    r15 = t90;

    // 0x14280e81b: and edi, esi
    rdi = t91;

    // 0x14280e81d: add edi, edi
    rdi = t92;

    // 0x14280e81f: mov ebx, r15d
    rbx = t90;

    // 0x14280e822: sub r15d, edi
    r15 = t93;

    // 0x14280e82a: and ebx, esi
    rbx = t94;

    // 0x14280e82c: mov edi, r15d
    rdi = t93;

    // 0x14280e82f: and edi, esi
    rdi = t95;

    // 0x14280e837: add r15d, r13d
    r15 = t96;

    // 0x14280e83a: and r15d, esi
    r15 = t97;

    // 0x14280e843: seta r11b
    r11 = t98;

    // 0x14280e847: mov r12, qword ptr [rbp - 0x10]
    r12 = v3197;

    // 0x14280e84b: add r12d, r11d
    r12 = t99;

    // 0x14280e853: seta r8b
    r8 = t100;

    // 0x14280e857: mov esi, r12d
    rsi = t99;

    // 0x14280e85a: sub esi, r8d
    rsi = t101;

    // 0x14280e862: setb dil
    rdi = t102;

    // 0x14280e866: imul eax, eax, 0x55ef9
    rax = t103;

    // 0x14280e86c: imul edx, edx, 0x17698
    rdx = t104;

    // 0x14280e872: add edx, eax
    rdx = t105;

    // 0x14280e874: shr r10, 0x17
    r10 = t106;

    // 0x14280e878: add r10d, edx
    r10 = t107;

    // 0x14280e87b: shr r9, 0x17
    r9 = t108;

    // 0x14280e87f: shr rcx, 0x2e
    rcx = t109;

    // 0x14280e883: imul ecx, ecx, 0x4cc5fd
    rcx = t110;

    // 0x14280e889: add ecx, r9d
    rcx = t111;

    // 0x14280e88c: add ecx, r10d
    rcx = t112;

    // 0x14280e88f: mov r9, qword ptr [rbp - 0x78]
    r9 = v4505;

    // 0x14280e893: mov rax, r9
    rax = v4740;

    // 0x14280e896: shr rax, 0x1d
    rax = t113;

    // 0x14280e8a0: seta dl
    rdx = t114;

    // 0x14280e8a6: adc edx, ecx
    rdx = t115;

    // 0x14280e8a8: mov ecx, edx
    rcx = t115;

    // 0x14280e8aa: shl ecx, 0x11
    rcx = t116;

    // 0x14280e8ad: or eax, ecx
    rax = t117;

    // 0x14280e8af: shr r9, 0x1c
    r9 = t118;

    // 0x14280e8b3: mov ecx, edx
    rcx = t115;

    // 0x14280e8b5: shl ecx, 0x12
    rcx = t119;

    // 0x14280e8b8: or r9d, ecx
    r9 = t120;

    // 0x14280e8bb: and r9d, dword ptr [rbp - 0x20]
    r9 = t121;

    // 0x14280e8bf: sub esi, r9d
    rsi = t122;

    // 0x14280e8c2: mov r14, r9
    r14 = v4829;

    // 0x14280e8c5: add esi, eax
    rsi = t123;

    // 0x14280e8c7: mov r9d, esi
    r9 = t123;

    // 0x14280e8ca: add esi, edi
    rsi = t124;

    // 0x14280e8d2: lea ecx, [rsi + r13]
    rcx = t125;

    // 0x14280e8d6: mov ebx, ecx
    rbx = t125;

    // 0x14280e8d8: shl rcx, 0x1d
    rcx = t126;

    // 0x14280e8dc: or r15, rcx
    r15 = t127;

    // 0x14280e8df: mov ecx, edx
    rcx = t115;

    // 0x14280e8e1: shr edx, 0xb
    rdx = t128;

    // 0x14280e8e4: and edx, dword ptr [rbp - 0x38]
    rdx = t129;

    // 0x14280e8ed: and r9d, r10d
    r9 = t130;

    // 0x14280e8f0: and ebx, r10d
    rbx = t131;

    // 0x14280e8f3: shr ecx, 0xc
    rcx = t132;

    // 0x14280e8f6: add r12d, eax
    r12 = t133;

    // 0x14280e8f9: and r12d, r10d
    r12 = t134;

    // 0x14280e900: seta r10b
    r10 = t135;

    // 0x14280e904: add eax, r11d
    rax = t136;

    // 0x14280e90c: sete al
    rax = t137;

    // 0x14280e90f: and r11b, al
    r11 = t138;

    // 0x14280e912: or r11b, r10b
    r11 = t139;

    // 0x14280e91b: sete al
    rax = t140;

    // 0x14280e91e: and dil, al
    rdi = t141;

    // 0x14280e924: setb al
    rax = t142;

    // 0x14280e927: or al, dil
    rax = t143;

    // 0x14280e92d: seta bl
    rbx = t144;

    // 0x14280e930: add r14d, r8d
    r14 = t145;

    // 0x14280e933: neg r14d
    r14 = t146;

    // 0x14280e93d: sete dil
    rdi = t147;

    // 0x14280e941: and r8b, dil
    r8 = t148;

    // 0x14280e944: or r8b, bl
    r8 = t149;

    // 0x14280e947: add r8b, dl
    r8 = t150;

    // 0x14280e94a: add cl, byte ptr [rbp - 0x40]
    rcx = t151;

    // 0x14280e94d: add cl, r11b
    rcx = t152;

    // 0x14280e950: add cl, al
    rcx = t153;

    // 0x14280e952: sub cl, r8b
    rcx = t154;

    // 0x14280e955: movzx eax, cl
    rax = t155;

    // 0x14280e958: shl rax, 0x3a
    rax = t156;

    // 0x14280e966: and r15, rcx
    r15 = t157;

    // 0x14280e969: or r15, rax
    r15 = t158;

    // 0x14280e97a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2796;

    // 0x14280e981: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3886;

    // 0x14280e992: mov rax, rcx
    rax = v5168;

    // 0x14280e995: mov rdx, rcx
    rdx = v5168;

    // 0x14280e9a8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2865;

    // 0x14280e9ac: imul rcx, r10
    rcx = v5190;

    // 0x14280e9d7: imul rax, r10
    rax = v5250;

    // 0x14280e9ed: mov r8, rdx
    r8 = v5279;

    // 0x14280e9fd: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3884;

    // 0x14280ea04: mov rdx, rsi
    rdx = v5292;

    // 0x14280ea20: mov rdx, rdi
    rdx = v5233;

    // 0x14280ea26: mov rdi, r15
    rdi = v5164;

    // 0x14280ea34: add rdx, rcx
    rdx = v5350;

    // 0x14280ea45: mov rcx, r9
    rcx = v5155;

    // 0x14280ea5b: mov rdx, rcx
    rdx = v5394;

    // 0x14280ea62: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4209;

    // 0x14280ea79: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2835;

    // 0x14280ea80: or rcx, r9
    rcx = v5422;

    // 0x14280ea83: mov r11, r9
    r11 = v5422;

    // 0x14280ea8a: imul rax, rcx
    rax = v5436;

    // 0x14280eabe: imul r9, r10
    r9 = v5514;

    // 0x14280eae2: imul rcx, r11
    rcx = v5553;

    // 0x14280eaf3: mov r11, rdx
    r11 = v5420;

    // 0x14280eb13: add r9, rdx
    r9 = v5610;

    // 0x14280eb20: mov r15, qword ptr [rbp - 0x50]
    r15 = v3912;

    // 0x14280eb24: mov rcx, r15
    rcx = v5632;

    // 0x14280eb2a: mov r14, qword ptr [rbp - 0x30]
    r14 = v3067;

    // 0x14280eb2e: and rax, r14
    rax = t159;

    // 0x14280eb31: mov rdx, r15
    rdx = v5632;

    // 0x14280eb3c: shr r14, 0x27
    r14 = t160;

    // 0x14280eb44: add r14, rdx
    r14 = v5661;

    // 0x14280eb57: mov rcx, r14
    rcx = v5676;

    // 0x14280eb62: add r14, rax
    r14 = v5693;

    // 0x14280eb7a: add rax, r14
    rax = v5739;

    // 0x14280eb7d: add rdx, rdx
    rdx = v5732;

    // 0x14280eb80: mov rsi, rax
    rsi = v5741;

    // 0x14280eb83: sub rax, rdx
    rax = v5741;

    // 0x14280eb89: mov rbx, r14
    rbx = v5714;

    // 0x14280ebaa: mov rdx, rsi
    rdx = v5792;

    // 0x14280ebd0: mov r12, rbx
    r12 = v5876;

    // 0x14280ebda: mov rax, r15
    rax = v5632;

    // 0x14280ebf5: mov r8, rax
    r8 = v5924;

    // 0x14280ebf8: mov rsi, rdx
    rsi = v5925;

    // 0x14280ec2c: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5969;

    // 0x14280ec31: add rax, r8
    rax = v5929;

    // 0x14280ec43: add r15, r15
    r15 = v5993;

    // 0x14280ec50: lea rsi, [rax + r12]
    rsi = v6008;

    // 0x14280ec54: mov rcx, rsi
    rcx = v6010;

    // 0x14280ec57: sub rsi, r15
    rsi = v6010;

    // 0x14280ec5d: mov r15, rax
    r15 = v5975;

    // 0x14280ecb5: imul rbx, qword ptr [rbp - 0x28]
    rbx = v6165;

    // 0x14280ece5: add rax, rcx
    rax = v6221;

    // 0x14280ecf2: mov r15, qword ptr [rbp - 0x60]
    r15 = v3871;

    // 0x14280ecf6: mov r8, r15
    r8 = v6243;

    // 0x14280ecf9: xor r8, rdx
    r8 = t161;

    // 0x14280ecfc: imul r8, rdx
    r8 = t162;

    // 0x14280ed00: mov rcx, r8
    rcx = v6254;

    // 0x14280ed03: shr rcx, 0x3c
    rcx = t163;

    // 0x14280ed07: mov r14, r8
    r14 = v6254;

    // 0x14280ed0a: shr r14, 0x20
    r14 = t164;

    // 0x14280ed0e: shr r14, cl
    r14 = t165;

    // 0x14280ed1b: mov rbx, r15
    rbx = v6243;

    // 0x14280ed1e: xor rbx, rdi
    rbx = t166;

    // 0x14280ed21: imul rbx, rdi
    rbx = t167;

    // 0x14280ed25: mov rcx, rbx
    rcx = v6294;

    // 0x14280ed28: shr rcx, 0x3c
    rcx = t168;

    // 0x14280ed2c: mov rsi, rbx
    rsi = v6294;

    // 0x14280ed2f: shr rsi, 0x20
    rsi = t169;

    // 0x14280ed33: shr rsi, cl
    rsi = t170;

    // 0x14280ed36: xor r14, r8
    r14 = t171;

    // 0x14280ed39: imul r14, rdx
    r14 = t172;

    // 0x14280ed3d: xor rsi, rbx
    rsi = t173;

    // 0x14280ed40: imul rsi, rdi
    rsi = t174;

    // 0x14280ed4e: mov r8, r15
    r8 = v6243;

    // 0x14280ed51: xor r8, rdi
    r8 = t175;

    // 0x14280ed54: imul r8, rdi
    r8 = t176;

    // 0x14280ed58: mov rcx, r8
    rcx = v6356;

    // 0x14280ed5b: shr rcx, 0x3c
    rcx = t177;

    // 0x14280ed5f: mov rdx, r8
    rdx = v6356;

    // 0x14280ed62: shr rdx, 0x20
    rdx = t178;

    // 0x14280ed66: shr rdx, cl
    rdx = t179;

    // 0x14280ed69: xor rdx, r8
    rdx = t180;

    // 0x14280ed6c: imul rdx, rdi
    rdx = t181;

    // 0x14280ed70: xor rdx, rsi
    rdx = t182;

    // 0x14280ed7d: mov r8, r15
    r8 = v6243;

    // 0x14280ed80: xor r8, rdi
    r8 = t183;

    // 0x14280ed83: imul r8, rdi
    r8 = t184;

    // 0x14280ed87: mov rcx, r8
    rcx = v6414;

    // 0x14280ed8a: shr rcx, 0x3c
    rcx = t185;

    // 0x14280ed8e: mov rbx, r8
    rbx = v6414;

    // 0x14280ed91: shr rbx, 0x20
    rbx = t186;

    // 0x14280ed95: shr rbx, cl
    rbx = t187;

    // 0x14280eda2: xor rcx, rdx
    rcx = t188;

    // 0x14280eda5: xor rbx, r8
    rbx = t189;

    // 0x14280eda8: imul rbx, rdi
    rbx = t190;

    // 0x14280edac: xor rbx, rsi
    rbx = t191;

    // 0x14280edb9: xor rdi, rbx
    rdi = t192;

    // 0x14280edbc: xor r14, rsi
    r14 = t193;

    // 0x14280edcd: add rdx, r14
    rdx = t194;

    // 0x14280edd2: or rdi, rcx
    rdi = t195;

    // 0x14280edd5: sete bl
    rbx = t196;

    // 0x14280ede2: mov r14, r15
    r14 = v6243;

    // 0x14280ede5: xor r14, rdi
    r14 = t197;

    // 0x14280ede8: imul r14, rdi
    r14 = t198;

    // 0x14280edec: mov rcx, r14
    rcx = v6534;

    // 0x14280edef: shr rcx, 0x3c
    rcx = t199;

    // 0x14280edf3: mov r8, r14
    r8 = v6534;

    // 0x14280edf6: shr r8, 0x20
    r8 = t200;

    // 0x14280edfa: shr r8, cl
    r8 = t201;

    // 0x14280ee07: mov r15, qword ptr [rbp - 0x48]
    r15 = v4391;

    // 0x14280ee0b: mov r10, qword ptr [rbp - 0x10]
    r10 = v5135;

    // 0x14280ee13: xor r8, r14
    r8 = t202;

    // 0x14280ee16: imul r8, rdi
    r8 = t203;

    // 0x14280ee1a: xor r8, rsi
    r8 = t204;

    // 0x14280ee2c: sete sil
    rsi = t205;

    // 0x14280ee30: mov r15, rsi
    r15 = v6615;

    // 0x14280ee3d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3951;

    // 0x14280ee44: mov r8, r14
    r8 = v6621;

    // 0x14280ee47: xor r8, rdi
    r8 = t206;

    // 0x14280ee4a: imul r8, rdi
    r8 = t207;

    // 0x14280ee4e: mov rcx, r8
    rcx = v6632;

    // 0x14280ee51: shr rcx, 0x3c
    rcx = t208;

    // 0x14280ee55: mov rsi, r8
    rsi = v6632;

    // 0x14280ee58: shr rsi, 0x20
    rsi = t209;

    // 0x14280ee5c: shr rsi, cl
    rsi = t210;

    // 0x14280ee5f: and r15d, ebx
    r15 = t211;

    // 0x14280ee66: xor rsi, r8
    rsi = t212;

    // 0x14280ee69: imul rsi, rdi
    rsi = t213;

    // 0x14280ee77: mov r8, r14
    r8 = v6621;

    // 0x14280ee7a: mov r12, r14
    r12 = v6621;

    // 0x14280ee7d: xor r8, rdi
    r8 = t214;

    // 0x14280ee80: imul r8, rdi
    r8 = t215;

    // 0x14280ee84: mov rcx, r8
    rcx = v6704;

    // 0x14280ee87: shr rcx, 0x3c
    rcx = t216;

    // 0x14280ee8b: mov r14, r8
    r14 = v6704;

    // 0x14280ee8e: shr r14, 0x20
    r14 = t217;

    // 0x14280ee92: shr r14, cl
    r14 = t218;

    // 0x14280ee95: xor r14, r8
    r14 = t219;

    // 0x14280ee98: imul r14, rdi
    r14 = t220;

    // 0x14280ee9c: xor r14, rsi
    r14 = t221;

    // 0x14280eea9: xor rbx, r14
    rbx = t222;

    // 0x14280eeb6: mov r8, r12
    r8 = v6695;

    // 0x14280eeb9: xor r8, rdi
    r8 = t223;

    // 0x14280eebc: imul r8, rdi
    r8 = t224;

    // 0x14280eec0: mov rcx, r8
    rcx = v6771;

    // 0x14280eec3: shr rcx, 0x3c
    rcx = t225;

    // 0x14280eec7: mov r14, r8
    r14 = v6771;

    // 0x14280eeca: shr r14, 0x20
    r14 = t226;

    // 0x14280eece: shr r14, cl
    r14 = t227;

    // 0x14280eed1: xor r14, r8
    r14 = t228;

    // 0x14280eed4: imul r14, rdi
    r14 = t229;

    // 0x14280eed8: xor r14, rsi
    r14 = t230;

    // 0x14280eee5: xor rcx, r14
    rcx = t231;

    // 0x14280eee8: imul rdx, r15
    rdx = t232;

    // 0x14280eeef: mov r15, qword ptr [rbp - 0x18]
    r15 = v2865;

    // 0x14280ef04: sub r8, rdx
    r8 = t233;

    // 0x14280ef07: imul r8, rdi
    r8 = v6855;

    // 0x14280ef0b: or rcx, rbx
    rcx = t234;

    // 0x14280ef18: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5212;

    // 0x14280ef1c: mov rcx, qword ptr [rcx + rdi]
    rcx = v6567;

    // 0x14280ef31: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5373;

    // 0x14280ef35: mov rcx, qword ptr [rcx + rdi]
    rcx = v6567;

    // 0x14280ef47: movzx ecx, byte ptr [rcx + r13]
    rcx = t235;

    // 0x14280ef50: sete dil
    rdi = t236;

    // 0x14280ef5e: mov r11, r12
    r11 = v6695;

    // 0x14280ef61: xor r11, r10
    r11 = t237;

    // 0x14280ef64: imul r11, r10
    r11 = t238;

    // 0x14280ef68: mov rcx, r11
    rcx = v6937;

    // 0x14280ef6b: shr rcx, 0x3c
    rcx = t239;

    // 0x14280ef6f: mov r14, r11
    r14 = v6937;

    // 0x14280ef72: shr r14, 0x20
    r14 = t240;

    // 0x14280ef76: shr r14, cl
    r14 = t241;

    // 0x14280ef87: xor r14, r11
    r14 = t242;

    // 0x14280ef8a: imul r14, r10
    r14 = t243;

    // 0x14280ef8e: mov r9, r15
    r9 = v6833;

    // 0x14280ef91: and r9b, dil
    r9 = t244;

    // 0x14280ef94: xor r14, rsi
    r14 = t245;

    // 0x14280efa9: sete cl
    rcx = t246;

    // 0x14280efac: movzx eax, r9b
    rax = t247;

    // 0x14280efb0: and ecx, eax
    rcx = t248;

    // 0x14280efb2: mov r10, rcx
    r10 = v7025;

    // 0x14280efc3: mov rdi, r12
    rdi = v6695;

    // 0x14280efc6: xor rdi, rax
    rdi = t249;

    // 0x14280efc9: imul rdi, rax
    rdi = t250;

    // 0x14280efcd: mov rcx, rdi
    rcx = v7056;

    // 0x14280efd0: shr rcx, 0x3c
    rcx = t251;

    // 0x14280efd4: mov r9, rdi
    r9 = v7056;

    // 0x14280efd7: shr r9, 0x20
    r9 = t252;

    // 0x14280efdb: shr r9, cl
    r9 = t253;

    // 0x14280efde: xor r9, rdi
    r9 = t254;

    // 0x14280efe1: imul r9, rax
    r9 = t255;

    // 0x14280efe5: xor r9, rsi
    r9 = t256;

    // 0x14280efe8: add r8, rdx
    r8 = t257;

    // 0x14280efeb: sub r9, r8
    r9 = t258;

    // 0x14280eff8: add r12, r9
    r12 = t259;

    // 0x14280effb: imul r12, r10
    r12 = t260;

    // 0x14280efff: add r12, r8
    r12 = t261;

    // 0x14280f00c: mov r13, qword ptr [rbp - 0x50]
    r13 = v3912;

    // 0x14280f010: mov rsi, r13
    rsi = v7143;

    // 0x14280f013: xor rsi, rdx
    rsi = v7141;

    // 0x14280f01a: mov rcx, rsi
    rcx = v7154;

    // 0x14280f021: mov rax, rsi
    rax = v7154;

    // 0x14280f035: mov r8, r13
    r8 = v7143;

    // 0x14280f038: mov r10, r13
    r10 = v7143;

    // 0x14280f03b: xor r8, rdi
    r8 = v7183;

    // 0x14280f042: mov rcx, r8
    rcx = v7196;

    // 0x14280f049: mov r9, r8
    r9 = v7196;

    // 0x14280f07b: mov rdi, r13
    rdi = v7143;

    // 0x14280f07e: xor rdi, rsi
    rdi = v7263;

    // 0x14280f085: mov rcx, rdi
    rcx = v7274;

    // 0x14280f08c: mov r8, rdi
    r8 = v7274;

    // 0x14280f0ad: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5422;

    // 0x14280f0b3: mov r13, qword ptr [rbp - 0x58]
    r13 = v2796;

    // 0x14280f0ba: mov r9, r12
    r9 = v7133;

    // 0x14280f0bd: neg r9
    r9 = t262;

    // 0x14280f0ca: sub rbx, r12
    rbx = t263;

    // 0x14280f0d5: imul rbx, rsi
    rbx = v7355;

    // 0x14280f0ec: mov rdi, r10
    rdi = v7187;

    // 0x14280f0ef: mov r8, r10
    r8 = v7187;

    // 0x14280f0f2: xor r8, rsi
    r8 = v7396;

    // 0x14280f0f9: mov rcx, r8
    rcx = v7409;

    // 0x14280f100: mov r10, r8
    r10 = v7409;

    // 0x14280f12f: mov r8, rsi
    r8 = v7472;

    // 0x14280f140: mov rsi, rdi
    rsi = v7398;

    // 0x14280f143: xor rsi, rdx
    rsi = v7492;

    // 0x14280f14a: mov rcx, rsi
    rcx = v7503;

    // 0x14280f151: mov r15, rsi
    r15 = v7503;

    // 0x14280f165: mov rsi, r9
    rsi = v7345;

    // 0x14280f168: sub rsi, rbx
    rsi = t264;

    // 0x14280f178: add rdi, rsi
    rdi = t265;

    // 0x14280f17f: add rbx, rdi
    rbx = v7376;

    // 0x14280f182: sub r9, rbx
    r9 = t266;

    // 0x14280f18f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6895;

    // 0x14280f193: mov r14, rdx
    r14 = v7600;

    // 0x14280f196: xor r14, r8
    r14 = t267;

    // 0x14280f199: imul r14, r8
    r14 = t268;

    // 0x14280f19d: mov rcx, r14
    rcx = v7611;

    // 0x14280f1a0: shr rcx, 0x3c
    rcx = t269;

    // 0x14280f1a4: mov r11, r14
    r11 = v7611;

    // 0x14280f1a7: shr r11, 0x20
    r11 = t270;

    // 0x14280f1ab: shr r11, cl
    r11 = t271;

    // 0x14280f1b8: add r10, r9
    r10 = t272;

    // 0x14280f1bb: xor r11, r14
    r11 = t273;

    // 0x14280f1be: imul r11, r8
    r11 = t274;

    // 0x14280f1cc: mov r14, rdx
    r14 = v7600;

    // 0x14280f1cf: xor r14, r9
    r14 = t275;

    // 0x14280f1d2: imul r14, r9
    r14 = t276;

    // 0x14280f1d6: mov rcx, r14
    rcx = v7672;

    // 0x14280f1d9: shr rcx, 0x3c
    rcx = t277;

    // 0x14280f1dd: mov r8, r14
    r8 = v7672;

    // 0x14280f1e0: shr r8, 0x20
    r8 = t278;

    // 0x14280f1e4: shr r8, cl
    r8 = t279;

    // 0x14280f1e7: xor r8, r14
    r8 = t280;

    // 0x14280f1ea: imul r8, r9
    r8 = t281;

    // 0x14280f1ee: xor r11, r8
    r11 = t282;

    // 0x14280f1fb: xor r9, r11
    r9 = t283;

    // 0x14280f208: mov rax, rdx
    rax = v7600;

    // 0x14280f20b: xor rax, r11
    rax = t284;

    // 0x14280f20e: imul rax, r11
    rax = t285;

    // 0x14280f212: mov rcx, rax
    rcx = v7739;

    // 0x14280f215: shr rcx, 0x3c
    rcx = t286;

    // 0x14280f219: mov r14, rax
    r14 = v7739;

    // 0x14280f21c: shr r14, 0x20
    r14 = t287;

    // 0x14280f220: shr r14, cl
    r14 = t288;

    // 0x14280f223: xor r14, rax
    r14 = t289;

    // 0x14280f226: imul r14, r11
    r14 = t290;

    // 0x14280f22a: xor r14, r8
    r14 = t291;

    // 0x14280f237: xor rax, r14
    rax = t292;

    // 0x14280f23d: mov r11, qword ptr [rbp - 0x20]
    r11 = v5281;

    // 0x14280f24f: or rax, r9
    rax = t293;

    // 0x14280f252: sete r9b
    r9 = t294;

    // 0x14280f256: and r9b, r11b
    r9 = t295;

    // 0x14280f263: mov r11, rdx
    r11 = v7600;

    // 0x14280f266: xor r11, rax
    r11 = t296;

    // 0x14280f269: imul r11, rax
    r11 = t297;

    // 0x14280f26d: mov rcx, r11
    rcx = v7850;

    // 0x14280f270: shr rcx, 0x3c
    rcx = t298;

    // 0x14280f274: mov r14, r11
    r14 = v7850;

    // 0x14280f277: shr r14, 0x20
    r14 = t299;

    // 0x14280f27b: shr r14, cl
    r14 = t300;

    // 0x14280f27e: xor r14, r11
    r14 = t301;

    // 0x14280f281: imul r14, rax
    r14 = t302;

    // 0x14280f285: xor r14, r8
    r14 = t303;

    // 0x14280f297: sete cl
    rcx = t304;

    // 0x14280f29a: mov r14, rcx
    r14 = v7914;

    // 0x14280f2a7: mov r11, rdx
    r11 = v7600;

    // 0x14280f2aa: xor r11, rax
    r11 = t305;

    // 0x14280f2ad: imul r11, rax
    r11 = t306;

    // 0x14280f2b1: mov rcx, r11
    rcx = v7929;

    // 0x14280f2b4: shr rcx, 0x3c
    rcx = t307;

    // 0x14280f2b8: mov rdx, r11
    rdx = v7929;

    // 0x14280f2bb: shr rdx, 0x20
    rdx = t308;

    // 0x14280f2bf: shr rdx, cl
    rdx = t309;

    // 0x14280f2cd: xor rdx, r11
    rdx = t310;

    // 0x14280f2d0: imul rdx, rax
    rdx = t311;

    // 0x14280f2d4: xor rdx, r8
    rdx = t312;

    // 0x14280f2de: add rsi, rdx
    rsi = t313;

    // 0x14280f2e1: sub rsi, rdi
    rsi = v8007;

    // 0x14280f2e4: sub rsi, r10
    rsi = v8015;

    // 0x14280f2f1: add rax, rsi
    rax = t314;

    // 0x14280f2f4: add r12, qword ptr [rbp - 0xc0]
    r12 = t315;

    // 0x14280f2fb: add r12, rbx
    r12 = t316;

    // 0x14280f2fe: add r12, r10
    r12 = v8049;

    // 0x14280f30f: add r12, rcx
    r12 = t317;

    // 0x14280f312: add r12, rax
    r12 = v8071;

    // 0x14280f319: mov r9, r13
    r9 = v7334;

    // 0x14280f322: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6878;

    // 0x14280f329: mov rdx, r10
    rdx = v8109;

    // 0x14280f32c: shr rdx, cl
    rdx = t318;

    // 0x14280f32f: mov r11, qword ptr [rbp - 8]
    r11 = v3845;

    // 0x14280f333: sub r11, rdx
    r11 = t319;

    // 0x14280f336: mov rax, r11
    rax = v8122;

    // 0x14280f339: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6662;

    // 0x14280f33d: imul rax, rbx
    rax = t320;

    // 0x14280f341: add rdx, rax
    rdx = t321;

    // 0x14280f344: mov r8, qword ptr [rbp - 0x70]
    r8 = v2792;

    // 0x14280f348: sub r8, rdx
    r8 = t322;

    // 0x14280f34b: mov rcx, r8
    rcx = v8148;

    // 0x14280f34e: mov r12, qword ptr [rbp - 0x30]
    r12 = v6835;

    // 0x14280f352: imul rcx, r12
    rcx = v8156;

    // 0x14280f356: add rax, rcx
    rax = t323;

    // 0x14280f359: sub r11, rax
    r11 = t324;

    // 0x14280f35c: mov rsi, r11
    rsi = v8172;

    // 0x14280f35f: mov r14, qword ptr [rbp - 0x48]
    r14 = v7025;

    // 0x14280f363: imul rsi, r14
    rsi = t325;

    // 0x14280f367: sub r8, rcx
    r8 = t326;

    // 0x14280f36a: sub r8, rsi
    r8 = t327;

    // 0x14280f36d: mov r13, qword ptr [rbp - 0x40]
    r13 = v7363;

    // 0x14280f371: imul r8, r13
    r8 = v8196;

    // 0x14280f375: lea rax, [rdx + rcx]
    rax = t328;

    // 0x14280f379: lea rdi, [rsi + r8]
    rdi = t329;

    // 0x14280f37d: add rax, rdi
    rax = t330;

    // 0x14280f380: sub r11, rdi
    r11 = t331;

    // 0x14280f383: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3884;

    // 0x14280f38a: sub rdi, rdx
    rdi = t332;

    // 0x14280f39a: add rdi, rdx
    rdi = t333;

    // 0x14280f39d: sub rdi, rcx
    rdi = t334;

    // 0x14280f3a0: sub rdi, rsi
    rdi = t335;

    // 0x14280f3a3: sub rdi, r8
    rdi = t336;

    // 0x14280f3a6: mov rcx, r11
    rcx = v8222;

    // 0x14280f3a9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7472;

    // 0x14280f3b1: sub rdi, rcx
    rdi = v8273;

    // 0x14280f3be: add rdx, rdi
    rdx = t337;

    // 0x14280f3c1: add rax, rcx
    rax = v8214;

    // 0x14280f3c4: sub r11, rcx
    r11 = v8222;

    // 0x14280f3c7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7806;

    // 0x14280f3cf: add rax, rdx
    rax = v8307;

    // 0x14280f3d2: mov rcx, r11
    rcx = v8315;

    // 0x14280f3d5: sub rcx, rdx
    rcx = v8337;

    // 0x14280f3d8: mov r11, qword ptr [rbp - 0x20]
    r11 = v7960;

    // 0x14280f3e0: add rcx, rax
    rcx = v8329;

    // 0x14280f3e7: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3858;

    // 0x14280f3ee: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3938;

    // 0x14280f3f5: sub r9, rcx
    r9 = t338;

    // 0x14280f3f8: or r13, r12
    r13 = v8204;

    // 0x14280f3fb: mov rax, r14
    rax = v8182;

    // 0x14280f3fe: or rax, rsi
    rax = v8391;

    // 0x14280f405: or r13, rbx
    r13 = t339;

    // 0x14280f408: or r13, rax
    r13 = t340;

    // 0x14280f40b: mov rax, r13
    rax = v8418;

    // 0x14280f40e: imul rax, r9
    rax = t341;

    // 0x14280f412: mov r12, r9
    r12 = v8376;

    // 0x14280f415: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2794;

    // 0x14280f41c: sub rdx, rcx
    rdx = t342;

    // 0x14280f41f: add rcx, rax
    rcx = t343;

    // 0x14280f422: sub rdx, rax
    rdx = t344;

    // 0x14280f425: sub r12, rax
    r12 = t345;

    // 0x14280f42c: mov r14, rdi
    r14 = v8323;

    // 0x14280f42f: add rcx, rdx
    rcx = v8443;

    // 0x14280f432: sub r12, rdx
    r12 = v8459;

    // 0x14280f439: add r12, rcx
    r12 = v8473;

    // 0x14280f43c: mov rax, r10
    rax = v8109;

    // 0x14280f43f: mov ebx, eax
    rbx = t346;

    // 0x14280f446: and ebx, ecx
    rbx = t347;

    // 0x14280f448: mov rsi, r10
    rsi = v8109;

    // 0x14280f44b: shr rsi, 0x1d
    rsi = t348;

    // 0x14280f455: mov edx, esi
    rdx = t349;

    // 0x14280f457: or edx, r9d
    rdx = t350;

    // 0x14280f45a: lea r8d, [r10 - 1]
    r8 = t351;

    // 0x14280f45e: and r8d, ecx
    r8 = t352;

    // 0x14280f46b: setne al
    rax = t353;

    // 0x14280f473: seta cl
    rcx = t354;

    // 0x14280f476: add esi, eax
    rsi = t355;

    // 0x14280f478: lea ebx, [rsi + r9]
    rbx = t356;

    // 0x14280f47c: mov r8d, ebx
    r8 = t356;

    // 0x14280f47f: and r8d, edi
    r8 = t357;

    // 0x14280f482: sub ebx, edx
    rbx = t358;

    // 0x14280f484: sub ebx, ecx
    rbx = t359;

    // 0x14280f486: and edi, ebx
    rdi = t360;

    // 0x14280f488: shl rbx, 0x1d
    rbx = t361;

    // 0x14280f48c: and r10d, 0x1fffffff
    r10 = t362;

    // 0x14280f493: or r10, rbx
    r10 = t363;

    // 0x14280f499: setb bl
    rbx = t364;

    // 0x14280f4a2: sete sil
    rsi = t365;

    // 0x14280f4a6: and al, sil
    rax = t366;

    // 0x14280f4a9: or al, bl
    rax = t367;

    // 0x14280f4ab: add edx, ecx
    rdx = t368;

    // 0x14280f4ad: neg edx
    rdx = t369;

    // 0x14280f4b5: sete dl
    rdx = t370;

    // 0x14280f4b8: and cl, dl
    rcx = t371;

    // 0x14280f4bd: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x14280f4c4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8079;

    // 0x14280f4cb: mov rdx, qword ptr [rbp - 8]
    rdx = v8353;

    // 0x14280f4d3: seta dl
    rdx = t372;

    // 0x14280f4da: or dl, cl
    rdx = t373;

    // 0x14280f4e6: and r10, rcx
    r10 = t374;

    // 0x14280f4e9: sub al, dl
    rax = t375;

    // 0x14280f4eb: movzx eax, al
    rax = t376;

    // 0x14280f4ee: shl rax, 0x3a
    rax = t377;

    // 0x14280f4f2: or r10, rax
    r10 = t378;

    // 0x14280f4f5: or r13, r14
    r13 = v8418;

    // 0x14280f4f8: or r13, r11
    r13 = v8813;

    // 0x14280f4ff: mov rax, qword ptr [rbp - 0xf8]
    rax = v3899;

    // 0x14280f506: sub rax, r10
    rax = t379;

    // 0x14280f509: imul rax, r13
    rax = t380;

    // 0x14280f50d: add rax, r10
    rax = t381;

    // 0x14280f525: mov r9, qword ptr [rbp - 0x50]
    r9 = v3912;

    // 0x14280f53a: mov r11, qword ptr [rbp - 0x10]
    r11 = v6662;

    // 0x14280f53e: imul rcx, r11
    rcx = t382;

    // 0x14280f542: add rbx, rcx
    rbx = t383;

    // 0x14280f545: sub r9, rcx
    r9 = t384;

    // 0x14280f548: mov rdx, rax
    rdx = v8890;

    // 0x14280f54b: sub rdx, rbx
    rdx = t385;

    // 0x14280f54e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5876;

    // 0x14280f555: add rcx, rdx
    rcx = t386;

    // 0x14280f558: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6835;

    // 0x14280f55c: imul rcx, rdi
    rcx = v8928;

    // 0x14280f560: sub r9, rcx
    r9 = t387;

    // 0x14280f563: mov r8, rcx
    r8 = v8938;

    // 0x14280f566: add r9, rax
    r9 = t388;

    // 0x14280f569: add rdx, qword ptr [rbp - 0x80]
    rdx = t389;

    // 0x14280f56d: sub r15, qword ptr [rbp - 0x68]
    r15 = t390;

    // 0x14280f57b: add rsi, r15
    rsi = t391;

    // 0x14280f57e: mov rcx, r9
    rcx = v8952;

    // 0x14280f581: mov rax, qword ptr [rbp - 0x48]
    rax = v7025;

    // 0x14280f585: imul rcx, rax
    rcx = t392;

    // 0x14280f593: imul r10, r11
    r10 = t393;

    // 0x14280f5a1: add r11, r10
    r11 = t394;

    // 0x14280f5a4: imul r11, rdi
    r11 = v9002;

    // 0x14280f5ac: sub r10, r11
    r10 = t395;

    // 0x14280f5b9: add r15, r10
    r15 = t396;

    // 0x14280f5bc: imul r15, rax
    r15 = t397;

    // 0x14280f5c0: mov rdi, r8
    rdi = v8950;

    // 0x14280f5c3: sub rdx, r8
    rdx = t398;

    // 0x14280f5c6: sub rdx, rcx
    rdx = t399;

    // 0x14280f5c9: mov r14, qword ptr [rbp - 0x40]
    r14 = v7363;

    // 0x14280f5cd: imul rdx, r14
    rdx = v9057;

    // 0x14280f5d1: mov rax, qword ptr [rbp - 0x38]
    rax = v7472;

    // 0x14280f5d9: sub r10, r15
    r10 = t400;

    // 0x14280f5e6: add r8, r10
    r8 = t401;

    // 0x14280f5e9: imul r8, r14
    r8 = v9087;

    // 0x14280f5ed: sub r10, r8
    r10 = t402;

    // 0x14280f5fa: add r11, r10
    r11 = t403;

    // 0x14280f5fd: add r11, 0x59b49
    r11 = t404;

    // 0x14280f608: mov r12, qword ptr [rbp - 0x18]
    r12 = v7806;

    // 0x14280f60c: or rax, r12
    rax = v9129;

    // 0x14280f60f: mov r13, qword ptr [rbp - 0x20]
    r13 = v7960;

    // 0x14280f613: or rax, r13
    rax = v9138;

    // 0x14280f616: sub r9, rcx
    r9 = t405;

    // 0x14280f619: sub r9, rdx
    r9 = t406;

    // 0x14280f620: mov rax, rdi
    rax = v9047;

    // 0x14280f623: add rax, rbx
    rax = t407;

    // 0x14280f626: add rax, rcx
    rax = t408;

    // 0x14280f629: add rax, rdx
    rax = t409;

    // 0x14280f62c: mov rcx, rax
    rcx = v9185;

    // 0x14280f639: add rax, rcx
    rax = t410;

    // 0x14280f63c: add rax, r9
    rax = v9197;

    // 0x14280f63f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x14280f657: mov r9, qword ptr [rbp - 0x58]
    r9 = v2796;

    // 0x14280f65e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3925;

    // 0x14280f665: sub rdx, rax
    rdx = t411;

    // 0x14280f672: add rcx, rdx
    rcx = t412;

    // 0x14280f680: or rdx, qword ptr [rbp - 0xc8]
    rdx = v2835;

    // 0x14280f687: or rdx, r14
    rdx = v9065;

    // 0x14280f68a: or rdx, r12
    rdx = v9277;

    // 0x14280f68d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8393;

    // 0x14280f691: or rdx, rdi
    rdx = t413;

    // 0x14280f694: or rdx, r13
    rdx = v9293;

    // 0x14280f697: imul rdx, rcx
    rdx = t414;

    // 0x14280f6a8: add rcx, rdx
    rcx = t415;

    // 0x14280f6ab: mov r12, rbx
    r12 = v9213;

    // 0x14280f6b5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3951;

    // 0x14280f6bc: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4259;

    // 0x14280f6c3: sub rax, rcx
    rax = t416;

    // 0x14280f6c6: imul rax, qword ptr [rbp - 8]
    rax = t417;

    // 0x14280f6cb: add rax, rcx
    rax = t418;

    // 0x14280f6d5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3964;

    // 0x14280f6dc: mov rax, rdx
    rax = v9377;

    // 0x14280f6df: and rdx, 0xffffffffffffff00
    rdx = t419;

    // 0x14280f6e6: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6895;

    // 0x14280f6ea: sub rdx, rbx
    rdx = t420;

    // 0x14280f6ed: add rdx, qword ptr [rbp - 0x78]
    rdx = t421;

    // 0x14280f6f1: sub rax, rbx
    rax = t422;

    // 0x14280f6f4: mov rcx, rax
    rcx = v9406;

    // 0x14280f6f7: mov r9, qword ptr [rbp - 0x10]
    r9 = v6662;

    // 0x14280f6fb: imul rcx, r9
    rcx = t423;

    // 0x14280f6ff: sub rdx, rcx
    rdx = t424;

    // 0x14280f702: imul rdx, qword ptr [rbp - 0x30]
    rdx = v9422;

    // 0x14280f707: add rdx, rcx
    rdx = t425;

    // 0x14280f70a: or rdi, r14
    rdi = t426;

    // 0x14280f70d: add rbx, rdx
    rbx = t427;

    // 0x14280f710: sub rax, rdx
    rax = t428;

    // 0x14280f713: imul rdi, rax
    rdi = t429;

    // 0x14280f717: add rbx, rdi
    rbx = t430;

    // 0x14280f71a: add rdx, rdi
    rdx = t431;

    // 0x14280f71d: sub rax, rdi
    rax = t432;

    // 0x14280f720: neg rdx
    rdx = t433;

    // 0x14280f723: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7806;

    // 0x14280f72b: add rbx, rdx
    rbx = v9469;

    // 0x14280f72e: sub rax, rdx
    rax = v9485;

    // 0x14280f735: add rax, rbx
    rax = v9507;

    // 0x14280f740: add rsi, qword ptr [rbp - 0x68]
    rsi = v6479;

    // 0x14280f744: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7989;

    // 0x14280f74b: sub rcx, rsi
    rcx = t434;

    // 0x14280f758: add rax, rcx
    rax = t435;

    // 0x14280f75b: add rsi, qword ptr [rbp - 0xc0]
    rsi = t436;

    // 0x14280f76c: add rcx, rsi
    rcx = t437;

    // 0x14280f773: add rcx, rax
    rcx = v9584;

    // 0x14280f788: imul rax, r9
    rax = t438;

    // 0x14280f78c: sub r10, r11
    r10 = v9099;

    // 0x14280f799: add rcx, r10
    rcx = t439;

    // 0x14280f7a0: sub r10, rcx
    r10 = v9621;

    // 0x14280f7ad: add rdx, r10
    rdx = t440;

    // 0x14280f7b4: add rax, qword ptr [rbp - 0xb0]
    rax = t441;

    // 0x14280f7bb: add rax, qword ptr [rbp - 0x50]
    rax = t442;

    // 0x14280f7bf: add rax, r15
    rax = t443;

    // 0x14280f7c2: add rax, r8
    rax = t444;

    // 0x14280f7c5: add rax, r11
    rax = v9689;

    // 0x14280f7c8: add rax, rcx
    rax = v9697;

    // 0x14280f7cb: add rax, rdx
    rax = v9705;

    // 0x14280f7d8: add rcx, rax
    rcx = t445;

    // 0x14280f7db: add rcx, qword ptr [rbp - 0x28]
    rcx = t446;

    // 0x14280f7e6: pop rbp
    rbp = v2057;

    // 0x14041c6c4: mov rsp, r12
    rsp = v9329;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8745;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8493;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8852;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9205;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9321;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9358;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9527;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041c6d4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t468;
    *(uint8_t*)0x7fff001feece = t469;
    *(uint8_t*)0x7fff001feecd = t470;
    *(uint8_t*)0x7fff001feecc = t471;
    *(uint8_t*)0x7fff001feecb = t472;
    *(uint8_t*)0x7fff001feeca = t473;
    *(uint8_t*)0x7fff001feec9 = t474;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t489;
    *(uint8_t*)0x7fff001fef3e = t490;
    *(uint8_t*)0x7fff001fef3d = t491;
    *(uint8_t*)0x7fff001fef3c = t492;
    *(uint8_t*)0x7fff001fef3b = t493;
    *(uint8_t*)0x7fff001fef3a = t494;
    *(uint8_t*)0x7fff001fef39 = t495;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042bc53: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141651931: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141651942: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14280e2e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t503;
    *(uint8_t*)0x7fff001fee36 = t504;
    *(uint8_t*)0x7fff001fee35 = t505;
    *(uint8_t*)0x7fff001fee34 = t506;
    *(uint8_t*)0x7fff001fee33 = t507;
    *(uint8_t*)0x7fff001fee32 = t508;
    *(uint8_t*)0x7fff001fee31 = t509;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14280e300: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xab;
    *(uint8_t*)0x7fff001fedde = 0xe9;
    *(uint8_t*)0x7fff001feddd = 0xa7;
    *(uint8_t*)0x7fff001feddc = 0x28;
    *(uint8_t*)0x7fff001feddb = 0xac;
    *(uint8_t*)0x7fff001fedda = 0x66;
    *(uint8_t*)0x7fff001fedd9 = 0x3b;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x14280e31d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4bd19896d738921f;

    // 0x14280e323: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2835;

    // 0x14280e336: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4bd19896d7389220;

    // 0x14280e33c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x14280e347: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t531;
    *(uint8_t*)0x7fff001fed7e = t532;
    *(uint8_t*)0x7fff001fed7d = t533;
    *(uint8_t*)0x7fff001fed7c = t534;
    *(uint8_t*)0x7fff001fed7b = t535;
    *(uint8_t*)0x7fff001fed7a = t536;
    *(uint8_t*)0x7fff001fed79 = t537;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x14280e351: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t538;
    *(uint8_t*)0x7fff001fedee = t539;
    *(uint8_t*)0x7fff001feded = t540;
    *(uint8_t*)0x7fff001fedec = t541;
    *(uint8_t*)0x7fff001fedeb = t542;
    *(uint8_t*)0x7fff001fedea = t543;
    *(uint8_t*)0x7fff001fede9 = t544;
    *(uint64_t*)0x7fff001fede8 = v2891;

    // 0x14280e36f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t545;
    *(uint8_t*)0x7fff001feda6 = t546;
    *(uint8_t*)0x7fff001feda5 = t547;
    *(uint8_t*)0x7fff001feda4 = t548;
    *(uint8_t*)0x7fff001feda3 = t549;
    *(uint8_t*)0x7fff001feda2 = t550;
    *(uint8_t*)0x7fff001feda1 = t551;
    *(uint64_t*)0x7fff001feda0 = v2940;

    // 0x14280e37e: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x14280e39d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x14280e3b9: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3034;

    // 0x14280e3d3: lea r11d, [r15 + r9]
    *(bytes<0>*)<sym> = t552;

    // 0x14280e3d7: and r9d, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x14280e3da: add r9d, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x14280e3e0: sub r11d, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x14280e3e8: mov r9d, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x14280e3eb: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t557;
    *(uint8_t*)0x7fff001fee06 = t558;
    *(uint8_t*)0x7fff001fee05 = t559;
    *(uint8_t*)0x7fff001fee04 = t560;
    *(uint8_t*)0x7fff001fee03 = t561;
    *(uint8_t*)0x7fff001fee02 = t562;
    *(uint8_t*)0x7fff001fee01 = t563;
    *(uint64_t*)0x7fff001fee00 = v3067;

    // 0x14280e3ef: and r9d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x14280e3f2: mov dword ptr [rbp - 0x28], r9d
    *(uint8_t*)0x7fff001fee0b = t565;
    *(uint8_t*)0x7fff001fee0a = t566;
    *(uint8_t*)0x7fff001fee09 = t567;
    *(uint32_t*)0x7fff001fee08 = v3120;

    // 0x14280e408: and r8d, edx
    *(bytes<0>*)<sym> = t568;

    // 0x14280e40e: and r13d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x14280e417: add r11d, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x14280e41a: and r11d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x14280e424: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t572;
    *(uint8_t*)0x7fff001fee26 = t573;
    *(uint8_t*)0x7fff001fee25 = t574;
    *(uint8_t*)0x7fff001fee24 = t575;
    *(uint8_t*)0x7fff001fee23 = t576;
    *(uint8_t*)0x7fff001fee22 = t577;
    *(uint8_t*)0x7fff001fee21 = t578;
    *(uint64_t*)0x7fff001fee20 = v3197;

    // 0x14280e428: mov r15d, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x14280e42b: and r15d, edx
    *(bytes<0>*)<sym> = t580;

    // 0x14280e42e: mov dword ptr [rbp - 0x68], r15d
    *(uint8_t*)0x7fff001fedcb = t581;
    *(uint8_t*)0x7fff001fedca = t582;
    *(uint8_t*)0x7fff001fedc9 = t583;
    *(uint32_t*)0x7fff001fedc8 = v3218;

    // 0x14280e435: cmp ebx, r8d
    *(bytes<0>*)<sym> = t584;

    // 0x14280e43f: cmp r13d, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x14280e44e: cmp r11d, edx
    *(bytes<0>*)<sym> = t586;

    // 0x14280e489: cmp qword ptr [rbp - 8], r10
    *(bytes<0>*)<sym> = 0xffffc20e00000000;

    // 0x14280e490: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xffffe00000000000;

    // 0x14280e4b3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t587;
    *(uint8_t*)0x7fff001fee16 = t588;
    *(uint8_t*)0x7fff001fee15 = t589;
    *(uint8_t*)0x7fff001fee14 = t590;
    *(uint8_t*)0x7fff001fee13 = t591;
    *(uint8_t*)0x7fff001fee12 = t592;
    *(uint8_t*)0x7fff001fee11 = t593;
    *(uint64_t*)0x7fff001fee10 = v3438;

    // 0x14280e4b7: and ecx, edx
    *(bytes<0>*)<sym> = t594;

    // 0x14280e4b9: add ecx, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x14280e4c0: lea r8d, [r14 + rdx]
    *(bytes<0>*)<sym> = t596;

    // 0x14280e4c7: sub r10d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x14280e4ca: add r10d, r12d
    *(bytes<0>*)<sym> = t598;

    // 0x14280e4d0: add r10d, r13d
    *(bytes<0>*)<sym> = t599;

    // 0x14280e4d8: lea edi, [r10 + rdx]
    *(bytes<0>*)<sym> = t600;

    // 0x14280e4ef: and r15d, edi
    *(bytes<0>*)<sym> = t601;

    // 0x14280e4f2: mov dword ptr [rbp - 8], r15d
    *(uint8_t*)0x7fff001fee2b = t602;
    *(uint8_t*)0x7fff001fee2a = t603;
    *(uint8_t*)0x7fff001fee29 = t604;
    *(uint32_t*)0x7fff001fee28 = v3541;

    // 0x14280e4f6: and esi, edi
    *(bytes<0>*)<sym> = t605;

    // 0x14280e508: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t606;
    *(uint8_t*)0x7fff001fedfe = t607;
    *(uint8_t*)0x7fff001fedfd = t608;
    *(uint8_t*)0x7fff001fedfc = t609;
    *(uint8_t*)0x7fff001fedfb = t610;
    *(uint8_t*)0x7fff001fedfa = t611;
    *(uint8_t*)0x7fff001fedf9 = t612;
    *(uint64_t*)0x7fff001fedf8 = v3582;

    // 0x14280e50f: and eax, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x14280e511: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t614;

    // 0x14280e51b: add r12d, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x14280e526: and r12d, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x14280e529: cmp edx, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x14280e537: cmp esi, edx
    *(bytes<0>*)<sym> = t618;

    // 0x14280e53c: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t619;

    // 0x14280e54d: cmp dword ptr [rbp - 8], r12d
    *(bytes<0>*)<sym> = t620;

    // 0x14280e554: neg ecx
    *(bytes<0>*)<sym> = t621;

    // 0x14280e556: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t622;

    // 0x14280e56c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t623;
    *(uint8_t*)0x7fff001fedf6 = t624;
    *(uint8_t*)0x7fff001fedf5 = t625;
    *(uint8_t*)0x7fff001fedf4 = t626;
    *(uint8_t*)0x7fff001fedf3 = t627;
    *(uint8_t*)0x7fff001fedf2 = t628;
    *(uint8_t*)0x7fff001fedf1 = t629;
    *(uint64_t*)0x7fff001fedf0 = v3752;

    // 0x14280e57c: movzx eax, dil
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x14280e59e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x83;
    *(uint8_t*)0x7fff001fed76 = 0xf1;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x64;
    *(uint8_t*)0x7fff001fed73 = 0x45;
    *(uint8_t*)0x7fff001fed72 = 0xb9;
    *(uint8_t*)0x7fff001fed71 = 0x33;
    *(uint64_t*)0x7fff001fed70 = v3832;

    // 0x14280e5a9: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t632;
    *(uint8_t*)0x7fff001fee2e = t633;
    *(uint8_t*)0x7fff001fee2d = t634;
    *(uint8_t*)0x7fff001fee2c = t635;
    *(uint8_t*)0x7fff001fee2b = t636;
    *(uint8_t*)0x7fff001fee2a = t637;
    *(uint8_t*)0x7fff001fee29 = t638;
    *(uint64_t*)0x7fff001fee28 = v3845;

    // 0x14280e5b1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t639;
    *(uint8_t*)0x7fff001fed46 = t640;
    *(uint8_t*)0x7fff001fed45 = t641;
    *(uint8_t*)0x7fff001fed44 = t642;
    *(uint8_t*)0x7fff001fed43 = t643;
    *(uint8_t*)0x7fff001fed42 = t644;
    *(uint8_t*)0x7fff001fed41 = t645;
    *(uint64_t*)0x7fff001fed40 = v3858;

    // 0x14280e5bf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t646;
    *(uint8_t*)0x7fff001fedd6 = t647;
    *(uint8_t*)0x7fff001fedd5 = t648;
    *(uint8_t*)0x7fff001fedd4 = t649;
    *(uint8_t*)0x7fff001fedd3 = t650;
    *(uint8_t*)0x7fff001fedd2 = t651;
    *(uint8_t*)0x7fff001fedd1 = t652;
    *(uint64_t*)0x7fff001fedd0 = v3871;

    // 0x14280e5d1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3886;

    // 0x14280e5df: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t653;
    *(uint8_t*)0x7fff001fed3e = t654;
    *(uint8_t*)0x7fff001fed3d = t655;
    *(uint8_t*)0x7fff001fed3c = t656;
    *(uint8_t*)0x7fff001fed3b = t657;
    *(uint8_t*)0x7fff001fed3a = t658;
    *(uint8_t*)0x7fff001fed39 = t659;
    *(uint64_t*)0x7fff001fed38 = v3899;

    // 0x14280e5ed: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3912;

    // 0x14280e5f8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t660;
    *(uint8_t*)0x7fff001fed36 = t661;
    *(uint8_t*)0x7fff001fed35 = t662;
    *(uint8_t*)0x7fff001fed34 = t663;
    *(uint8_t*)0x7fff001fed33 = t664;
    *(uint8_t*)0x7fff001fed32 = t665;
    *(uint8_t*)0x7fff001fed31 = t666;
    *(uint64_t*)0x7fff001fed30 = v3925;

    // 0x14280e606: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t667;
    *(uint8_t*)0x7fff001fed4e = t668;
    *(uint8_t*)0x7fff001fed4d = t669;
    *(uint8_t*)0x7fff001fed4c = t670;
    *(uint8_t*)0x7fff001fed4b = t671;
    *(uint8_t*)0x7fff001fed4a = t672;
    *(uint8_t*)0x7fff001fed49 = t673;
    *(uint64_t*)0x7fff001fed48 = v3938;

    // 0x14280e614: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t674;
    *(uint8_t*)0x7fff001fed96 = t675;
    *(uint8_t*)0x7fff001fed95 = t676;
    *(uint8_t*)0x7fff001fed94 = t677;
    *(uint8_t*)0x7fff001fed93 = t678;
    *(uint8_t*)0x7fff001fed92 = t679;
    *(uint8_t*)0x7fff001fed91 = t680;
    *(uint64_t*)0x7fff001fed90 = v3951;

    // 0x14280e622: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t681;
    *(uint8_t*)0x7fff001fed2e = t682;
    *(uint8_t*)0x7fff001fed2d = t683;
    *(uint8_t*)0x7fff001fed2c = t684;
    *(uint8_t*)0x7fff001fed2b = t685;
    *(uint8_t*)0x7fff001fed2a = t686;
    *(uint8_t*)0x7fff001fed29 = t687;
    *(uint64_t*)0x7fff001fed28 = v3964;

    // 0x14280e63a: mov qword ptr [rax + rcx], r11
    *(uint8_t*)0x7fff001fed67 = t688;
    *(uint8_t*)0x7fff001fed66 = t689;
    *(uint8_t*)0x7fff001fed65 = t690;
    *(uint8_t*)0x7fff001fed64 = t691;
    *(uint8_t*)0x7fff001fed63 = t692;
    *(uint8_t*)0x7fff001fed62 = t693;
    *(uint8_t*)0x7fff001fed61 = t694;
    *(uint64_t*)0x7fff001fed60 = v3823;

    // 0x14280e6d3: mov dword ptr [rdi + rdx], esi
    *(uint32_t*)0x7fff001fed60 = 0xacdb528b;

    // 0x14280e726: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4209;

    // 0x14280e734: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3884;

    // 0x14280e76c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = v3982;
    *(uint8_t*)0x7fff001feda6 = v3983;
    *(uint8_t*)0x7fff001feda5 = v3984;
    *(uint8_t*)0x7fff001feda4 = v3985;
    *(uint8_t*)0x7fff001feda3 = v4127;
    *(uint8_t*)0x7fff001feda2 = v4128;
    *(uint8_t*)0x7fff001feda1 = v4129;
    *(uint64_t*)0x7fff001feda0 = v4259;

    // 0x14280e788: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed67 = v3982;
    *(uint8_t*)0x7fff001fed66 = v3983;
    *(uint8_t*)0x7fff001fed65 = v3984;
    *(uint8_t*)0x7fff001fed64 = v3985;
    *(uint8_t*)0x7fff001fed63 = v4127;
    *(uint8_t*)0x7fff001fed62 = v4128;
    *(uint8_t*)0x7fff001fed61 = v4129;
    *(uint64_t*)0x7fff001fed60 = v4335;

    // 0x14280e7b6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t695;
    *(uint8_t*)0x7fff001fedee = t696;
    *(uint8_t*)0x7fff001feded = t697;
    *(uint8_t*)0x7fff001fedec = t698;
    *(uint8_t*)0x7fff001fedeb = t699;
    *(uint8_t*)0x7fff001fedea = t700;
    *(uint8_t*)0x7fff001fede9 = t701;
    *(uint64_t*)0x7fff001fede8 = v4391;

    // 0x14280e7f2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t702;
    *(uint8_t*)0x7fff001fedb6 = t703;
    *(uint8_t*)0x7fff001fedb5 = t704;
    *(uint8_t*)0x7fff001fedb4 = t705;
    *(uint8_t*)0x7fff001fedb3 = t706;
    *(uint8_t*)0x7fff001fedb2 = t707;
    *(uint8_t*)0x7fff001fedb1 = t708;
    *(uint64_t*)0x7fff001fedb0 = v4463;

    // 0x14280e80f: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t709;
    *(uint8_t*)0x7fff001fedbe = t710;
    *(uint8_t*)0x7fff001fedbd = t711;
    *(uint8_t*)0x7fff001fedbc = t712;
    *(uint8_t*)0x7fff001fedbb = t713;
    *(uint8_t*)0x7fff001fedba = t714;
    *(uint8_t*)0x7fff001fedb9 = t715;
    *(uint64_t*)0x7fff001fedb8 = v4505;

    // 0x14280e817: lea r15d, [rdi + rsi]
    *(bytes<0>*)<sym> = t716;

    // 0x14280e81b: and edi, esi
    *(bytes<0>*)<sym> = t717;

    // 0x14280e81d: add edi, edi
    *(bytes<0>*)<sym> = t718;

    // 0x14280e822: sub r15d, edi
    *(bytes<0>*)<sym> = t719;

    // 0x14280e82a: and ebx, esi
    *(bytes<0>*)<sym> = t720;

    // 0x14280e82f: and edi, esi
    *(bytes<0>*)<sym> = t721;

    // 0x14280e837: add r15d, r13d
    *(bytes<0>*)<sym> = t722;

    // 0x14280e83a: and r15d, esi
    *(bytes<0>*)<sym> = t723;

    // 0x14280e840: cmp dword ptr [rbp - 0x28], ebx
    *(bytes<0>*)<sym> = t724;

    // 0x14280e84b: add r12d, r11d
    *(bytes<0>*)<sym> = t725;

    // 0x14280e851: cmp edi, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x14280e85a: sub esi, r8d
    *(bytes<0>*)<sym> = t727;

    // 0x14280e85f: cmp r15d, r13d
    *(bytes<0>*)<sym> = t728;

    // 0x14280e866: imul eax, eax, 0x55ef9
    *(bytes<0>*)<sym> = t729;

    // 0x14280e86c: imul edx, edx, 0x17698
    *(bytes<0>*)<sym> = t730;

    // 0x14280e872: add edx, eax
    *(bytes<0>*)<sym> = t731;

    // 0x14280e878: add r10d, edx
    *(bytes<0>*)<sym> = t732;

    // 0x14280e883: imul ecx, ecx, 0x4cc5fd
    *(bytes<0>*)<sym> = t733;

    // 0x14280e889: add ecx, r9d
    *(bytes<0>*)<sym> = t734;

    // 0x14280e88c: add ecx, r10d
    *(bytes<0>*)<sym> = t735;

    // 0x14280e89c: cmp qword ptr [rbp - 0x80], r14
    *(bytes<0>*)<sym> = t736;

    // 0x14280e8a3: cmp r9, r14
    *(bytes<0>*)<sym> = t737;

    // 0x14280e8a6: adc edx, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x14280e8aa: shl ecx, 0x11
    *(bytes<0>*)<sym> = t739;

    // 0x14280e8ad: or eax, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x14280e8b5: shl ecx, 0x12
    *(bytes<0>*)<sym> = t741;

    // 0x14280e8b8: or r9d, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x14280e8bb: and r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t743;

    // 0x14280e8bf: sub esi, r9d
    *(bytes<0>*)<sym> = t744;

    // 0x14280e8c5: add esi, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14280e8ca: add esi, edi
    *(bytes<0>*)<sym> = t746;

    // 0x14280e8d2: lea ecx, [rsi + r13]
    *(bytes<0>*)<sym> = t747;

    // 0x14280e8e1: shr edx, 0xb
    *(bytes<0>*)<sym> = t748;

    // 0x14280e8e4: and edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t749;

    // 0x14280e8ed: and r9d, r10d
    *(bytes<0>*)<sym> = t750;

    // 0x14280e8f0: and ebx, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x14280e8f3: shr ecx, 0xc
    *(bytes<0>*)<sym> = t752;

    // 0x14280e8f6: add r12d, eax
    *(bytes<0>*)<sym> = t753;

    // 0x14280e8f9: and r12d, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x14280e8fc: cmp dword ptr [rbp - 0x68], r12d
    *(bytes<0>*)<sym> = t755;

    // 0x14280e904: add eax, r11d
    *(bytes<0>*)<sym> = t756;

    // 0x14280e907: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t757;

    // 0x14280e915: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t758;

    // 0x14280e921: cmp ebx, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x14280e92a: cmp r9d, r12d
    *(bytes<0>*)<sym> = t760;

    // 0x14280e930: add r14d, r8d
    *(bytes<0>*)<sym> = t761;

    // 0x14280e933: neg r14d
    *(bytes<0>*)<sym> = t762;

    // 0x14280e936: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t763;

    // 0x14280e955: movzx eax, cl
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x14280e96c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t766;
    *(uint8_t*)0x7fff001fee26 = t767;
    *(uint8_t*)0x7fff001fee25 = t768;
    *(uint8_t*)0x7fff001fee24 = t769;
    *(uint8_t*)0x7fff001fee23 = t770;
    *(uint8_t*)0x7fff001fee22 = t771;
    *(uint8_t*)0x7fff001fee21 = t772;
    *(uint64_t*)0x7fff001fee20 = v5135;

    // 0x14280e9b6: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5212;

    // 0x14280e9e7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdbcfd86b4cb10c8e;

    // 0x14280ea30: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5281;

    // 0x14280ea37: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5373;

    // 0x14280ea58: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x11623dbd1521f21a;

    // 0x14280ea86: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5422;

    // 0x14280ebb1: cmp edx, 0xd3b06cf
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280ebbd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280ebd3: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x95;
    *(uint8_t*)0x7fff001fedae = 0x37;
    *(uint8_t*)0x7fff001fedad = 0x66;
    *(uint8_t*)0x7fff001fedac = 0x91;
    *(uint8_t*)0x7fff001fedab = 0xa7;
    *(uint8_t*)0x7fff001fedaa = 0x60;
    *(uint8_t*)0x7fff001feda9 = 0xd9;
    *(uint64_t*)0x7fff001feda8 = v5876;

    // 0x14280ec7d: cmp rcx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280ec87: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280ec9b: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x1c;
    *(uint8_t*)0x7fff001fedb6 = 0x59;
    *(uint8_t*)0x7fff001fedb5 = 0x8d;
    *(uint8_t*)0x7fff001fedb4 = 0xed;
    *(uint8_t*)0x7fff001fedb3 = 0x63;
    *(uint8_t*)0x7fff001fedb2 = 0x1;
    *(uint8_t*)0x7fff001fedb1 = 0xc8;
    *(uint64_t*)0x7fff001fedb0 = v6122;

    // 0x14280edbf: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t773;
    *(uint8_t*)0x7fff001fedce = t774;
    *(uint8_t*)0x7fff001fedcd = t775;
    *(uint8_t*)0x7fff001fedcc = t776;
    *(uint8_t*)0x7fff001fedcb = t777;
    *(uint8_t*)0x7fff001fedca = t778;
    *(uint8_t*)0x7fff001fedc9 = t779;
    *(uint64_t*)0x7fff001fedc8 = v6479;

    // 0x14280ee0f: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fed67 = t780;
    *(uint8_t*)0x7fff001fed66 = t781;
    *(uint8_t*)0x7fff001fed65 = t782;
    *(uint8_t*)0x7fff001fed64 = t783;
    *(uint8_t*)0x7fff001fed63 = t784;
    *(uint8_t*)0x7fff001fed62 = t785;
    *(uint8_t*)0x7fff001fed61 = t786;
    *(uint64_t*)0x7fff001fed60 = v6567;

    // 0x14280ee29: cmp r8, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x14280ee5f: and r15d, ebx
    *(bytes<0>*)<sym> = t788;

    // 0x14280ee62: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t789;
    *(uint8_t*)0x7fff001fee26 = t790;
    *(uint8_t*)0x7fff001fee25 = t791;
    *(uint8_t*)0x7fff001fee24 = t792;
    *(uint8_t*)0x7fff001fee23 = t793;
    *(uint8_t*)0x7fff001fee22 = t794;
    *(uint8_t*)0x7fff001fee21 = t795;
    *(uint64_t*)0x7fff001fee20 = v6662;

    // 0x14280eef6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6835;

    // 0x14280ef20: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t796;
    *(uint8_t*)0x7fff001fed5e = t797;
    *(uint8_t*)0x7fff001fed5d = t798;
    *(uint8_t*)0x7fff001fed5c = t799;
    *(uint8_t*)0x7fff001fed5b = t800;
    *(uint8_t*)0x7fff001fed5a = t801;
    *(uint8_t*)0x7fff001fed59 = t802;
    *(uint64_t*)0x7fff001fed58 = v6878;

    // 0x14280ef39: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t803;
    *(uint8_t*)0x7fff001fedd6 = t804;
    *(uint8_t*)0x7fff001fedd5 = t805;
    *(uint8_t*)0x7fff001fedd4 = t806;
    *(uint8_t*)0x7fff001fedd3 = t807;
    *(uint8_t*)0x7fff001fedd2 = t808;
    *(uint8_t*)0x7fff001fedd1 = t809;
    *(uint64_t*)0x7fff001fedd0 = v6895;

    // 0x14280ef47: movzx ecx, byte ptr [rcx + r13]
    *(bytes<0>*)<sym> = t810;

    // 0x14280ef4c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t811;
    *(uint8_t*)0x7fff001fedbe = t812;
    *(uint8_t*)0x7fff001fedbd = t813;
    *(uint8_t*)0x7fff001fedbc = t814;
    *(uint8_t*)0x7fff001fedbb = t815;
    *(uint8_t*)0x7fff001fedba = t816;
    *(uint8_t*)0x7fff001fedb9 = t817;
    *(uint64_t*)0x7fff001fedb8 = v6911;

    // 0x14280ef83: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x59;
    *(uint8_t*)0x7fff001ff00d = 0x8d;
    *(uint8_t*)0x7fff001ff00c = 0xed;
    *(uint8_t*)0x7fff001ff00b = 0x63;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xc8;
    *(uint64_t*)0x7fff001ff008 = v6233;

    // 0x14280efa1: cmp r14, rax
    *(bytes<0>*)<sym> = t818;

    // 0x14280efac: movzx eax, r9b
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x14280efb0: and ecx, eax
    *(bytes<0>*)<sym> = t821;

    // 0x14280efb5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t822;
    *(uint8_t*)0x7fff001fedee = t823;
    *(uint8_t*)0x7fff001feded = t824;
    *(uint8_t*)0x7fff001fedec = t825;
    *(uint8_t*)0x7fff001fedeb = t826;
    *(uint8_t*)0x7fff001fedea = t827;
    *(uint8_t*)0x7fff001fede9 = t828;
    *(uint64_t*)0x7fff001fede8 = v7025;

    // 0x14280f0d1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7363;

    // 0x14280f11e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x39167e37b0706026;

    // 0x14280f132: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7472;

    // 0x14280f247: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7806;

    // 0x14280f294: cmp r14, rax
    *(bytes<0>*)<sym> = t829;

    // 0x14280f2c9: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7960;

    // 0x14280f2d7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t830;
    *(uint8_t*)0x7fff001fed56 = t831;
    *(uint8_t*)0x7fff001fed55 = t832;
    *(uint8_t*)0x7fff001fed54 = t833;
    *(uint8_t*)0x7fff001fed53 = t834;
    *(uint8_t*)0x7fff001fed52 = t835;
    *(uint8_t*)0x7fff001fed51 = t836;
    *(uint64_t*)0x7fff001fed50 = v7989;

    // 0x14280f315: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t837;
    *(uint8_t*)0x7fff001fee0e = t838;
    *(uint8_t*)0x7fff001fee0d = t839;
    *(uint8_t*)0x7fff001fee0c = t840;
    *(uint8_t*)0x7fff001fee0b = t841;
    *(uint8_t*)0x7fff001fee0a = t842;
    *(uint8_t*)0x7fff001fee09 = t843;
    *(uint64_t*)0x7fff001fee08 = v8079;

    // 0x14280f3e3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t844;
    *(uint8_t*)0x7fff001fee2e = t845;
    *(uint8_t*)0x7fff001fee2d = t846;
    *(uint8_t*)0x7fff001fee2c = t847;
    *(uint8_t*)0x7fff001fee2b = t848;
    *(uint8_t*)0x7fff001fee2a = t849;
    *(uint8_t*)0x7fff001fee29 = t850;
    *(uint64_t*)0x7fff001fee28 = v8353;

    // 0x14280f401: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t851;
    *(uint8_t*)0x7fff001fedc6 = t852;
    *(uint8_t*)0x7fff001fedc5 = t853;
    *(uint8_t*)0x7fff001fedc4 = t854;
    *(uint8_t*)0x7fff001fedc3 = t826;
    *(uint8_t*)0x7fff001fedc2 = t827;
    *(uint8_t*)0x7fff001fedc1 = t828;
    *(uint64_t*)0x7fff001fedc0 = v8393;

    // 0x14280f43f: mov ebx, eax
    *(bytes<0>*)<sym> = t855;

    // 0x14280f446: and ebx, ecx
    *(bytes<0>*)<sym> = t856;

    // 0x14280f455: mov edx, esi
    *(bytes<0>*)<sym> = t857;

    // 0x14280f457: or edx, r9d
    *(bytes<0>*)<sym> = t858;

    // 0x14280f45a: lea r8d, [r10 - 1]
    *(bytes<0>*)<sym> = t859;

    // 0x14280f45e: and r8d, ecx
    *(bytes<0>*)<sym> = t860;

    // 0x14280f463: cmp r8d, ecx
    *(bytes<0>*)<sym> = t861;

    // 0x14280f470: cmp ebx, r8d
    *(bytes<0>*)<sym> = t862;

    // 0x14280f476: add esi, eax
    *(bytes<0>*)<sym> = t863;

    // 0x14280f478: lea ebx, [rsi + r9]
    *(bytes<0>*)<sym> = t864;

    // 0x14280f47f: and r8d, edi
    *(bytes<0>*)<sym> = t865;

    // 0x14280f482: sub ebx, edx
    *(bytes<0>*)<sym> = t866;

    // 0x14280f484: sub ebx, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x14280f486: and edi, ebx
    *(bytes<0>*)<sym> = t868;

    // 0x14280f48c: and r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t869;

    // 0x14280f496: cmp r8d, r9d
    *(bytes<0>*)<sym> = t870;

    // 0x14280f49c: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t871;

    // 0x14280f4ab: add edx, ecx
    *(bytes<0>*)<sym> = t872;

    // 0x14280f4ad: neg edx
    *(bytes<0>*)<sym> = t873;

    // 0x14280f4af: test edx, 0x1ff80001
    *(bytes<0>*)<sym> = t874;

    // 0x14280f4ba: cmp edi, r8d
    *(bytes<0>*)<sym> = t875;

    // 0x14280f4c8: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t876;
    *(uint8_t*)0x7fff001fee46 = t877;
    *(uint8_t*)0x7fff001fee45 = t878;
    *(uint8_t*)0x7fff001fee44 = t879;
    *(uint8_t*)0x7fff001fee43 = t880;
    *(uint8_t*)0x7fff001fee42 = t881;
    *(uint8_t*)0x7fff001fee41 = t882;
    *(uint64_t*)0x7fff001fee40 = v8732;

    // 0x14280f4cf: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t883;
    *(uint8_t*)0x7fff001fee4e = t884;
    *(uint8_t*)0x7fff001fee4d = t885;
    *(uint8_t*)0x7fff001fee4c = t886;
    *(uint8_t*)0x7fff001fee4b = t887;
    *(uint8_t*)0x7fff001fee4a = t888;
    *(uint8_t*)0x7fff001fee49 = t889;
    *(uint64_t*)0x7fff001fee48 = v8745;

    // 0x14280f4d6: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t890;
    *(uint8_t*)0x7fff001fee76 = t891;
    *(uint8_t*)0x7fff001fee75 = t892;
    *(uint8_t*)0x7fff001fee74 = t893;
    *(uint8_t*)0x7fff001fee73 = t894;
    *(uint8_t*)0x7fff001fee72 = t895;
    *(uint8_t*)0x7fff001fee71 = t896;
    *(uint64_t*)0x7fff001fee70 = v8493;

    // 0x14280f4eb: movzx eax, al
    *(bytes<0>*)<sym> = t897;
    *(bytes<0>*)<sym> = t898;

    // 0x14280f4fb: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t899;
    *(uint8_t*)0x7fff001fee2e = t900;
    *(uint8_t*)0x7fff001fee2d = t901;
    *(uint8_t*)0x7fff001fee2c = t902;
    *(uint8_t*)0x7fff001fee2b = t903;
    *(uint8_t*)0x7fff001fee2a = t904;
    *(uint8_t*)0x7fff001fee29 = t905;
    *(uint64_t*)0x7fff001fee28 = v8820;

    // 0x14280f510: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t906;
    *(uint8_t*)0x7fff001fef2e = t907;
    *(uint8_t*)0x7fff001fef2d = t908;
    *(uint8_t*)0x7fff001fef2c = t909;
    *(uint8_t*)0x7fff001fef2b = t910;
    *(uint8_t*)0x7fff001fef2a = t911;
    *(uint8_t*)0x7fff001fef29 = t912;
    *(uint64_t*)0x7fff001fef28 = v8852;

    // 0x14280f5a8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t913;
    *(uint8_t*)0x7fff001fede6 = t914;
    *(uint8_t*)0x7fff001fede5 = t915;
    *(uint8_t*)0x7fff001fede4 = t916;
    *(uint8_t*)0x7fff001fede3 = t917;
    *(uint8_t*)0x7fff001fede2 = t918;
    *(uint8_t*)0x7fff001fede1 = t919;
    *(uint64_t*)0x7fff001fede0 = v9010;

    // 0x14280f646: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t920;
    *(uint8_t*)0x7fff001fef36 = t921;
    *(uint8_t*)0x7fff001fef35 = t922;
    *(uint8_t*)0x7fff001fef34 = t923;
    *(uint8_t*)0x7fff001fef33 = t924;
    *(uint8_t*)0x7fff001fef32 = t925;
    *(uint8_t*)0x7fff001fef31 = t926;
    *(uint64_t*)0x7fff001fef30 = v9205;

    // 0x14280f6ae: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t927;
    *(uint8_t*)0x7fff001fef46 = t928;
    *(uint8_t*)0x7fff001fef45 = t929;
    *(uint8_t*)0x7fff001fef44 = t930;
    *(uint8_t*)0x7fff001fef43 = t931;
    *(uint8_t*)0x7fff001fef42 = t932;
    *(uint8_t*)0x7fff001fef41 = t933;
    *(uint64_t*)0x7fff001fef40 = v9321;

    // 0x14280f6ce: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t934;
    *(uint8_t*)0x7fff001fef9e = t935;
    *(uint8_t*)0x7fff001fef9d = t936;
    *(uint8_t*)0x7fff001fef9c = t937;
    *(uint8_t*)0x7fff001fef9b = t938;
    *(uint8_t*)0x7fff001fef9a = t939;
    *(uint8_t*)0x7fff001fef99 = t940;
    *(uint64_t*)0x7fff001fef98 = v9358;

    // 0x14280f738: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t941;
    *(uint8_t*)0x7fff001fefb6 = t942;
    *(uint8_t*)0x7fff001fefb5 = t943;
    *(uint8_t*)0x7fff001fefb4 = t944;
    *(uint8_t*)0x7fff001fefb3 = t945;
    *(uint8_t*)0x7fff001fefb2 = t946;
    *(uint8_t*)0x7fff001fefb1 = t947;
    *(uint64_t*)0x7fff001fefb0 = v9527;

    // 0x14280f776: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t948;
    *(uint8_t*)0x7fff001fefde = t949;
    *(uint8_t*)0x7fff001fefdd = t950;
    *(uint8_t*)0x7fff001fefdc = t951;
    *(uint8_t*)0x7fff001fefdb = t952;
    *(uint8_t*)0x7fff001fefda = t953;
    *(uint8_t*)0x7fff001fefd9 = t954;
    *(uint64_t*)0x7fff001fefd8 = v9596;

    // 0x14041c6c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14041c6cc;

    // 0x14041c6d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x14041c6d8;

    // 0x1c598ded6301c853: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t955;
    *(uint8_t*)0x1c598ded6301c853 = t955;

    // 0x1c598ded6301c855: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t956;
    *(uint8_t*)0x1c598ded6301c853 = t956;

    // 0x1c598ded6301c857: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t957;
    *(uint8_t*)0x1c598ded6301c853 = t957;

    // 0x1c598ded6301c859: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t958;
    *(uint8_t*)0x1c598ded6301c853 = t958;

    // 0x1c598ded6301c85b: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t959;
    *(uint8_t*)0x1c598ded6301c853 = t959;

    // 0x1c598ded6301c85d: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t960;
    *(uint8_t*)0x1c598ded6301c853 = t960;

    // 0x1c598ded6301c85f: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t961;
    *(uint8_t*)0x1c598ded6301c853 = t961;

    // 0x1c598ded6301c861: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t962;
    *(uint8_t*)0x1c598ded6301c853 = t962;

    // 0x1c598ded6301c863: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t963;
    *(uint8_t*)0x1c598ded6301c853 = t963;

    // 0x1c598ded6301c865: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t964;
    *(uint8_t*)0x1c598ded6301c853 = t964;

    // 0x1c598ded6301c867: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t965;
    *(uint8_t*)0x1c598ded6301c853 = t965;

    // 0x1c598ded6301c869: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t966;
    *(uint8_t*)0x1c598ded6301c853 = t966;

    // 0x1c598ded6301c86b: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t967;
    *(uint8_t*)0x1c598ded6301c853 = t967;

    // 0x1c598ded6301c86d: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t968;
    *(uint8_t*)0x1c598ded6301c853 = t968;

    // 0x1c598ded6301c86f: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t969;
    *(uint8_t*)0x1c598ded6301c853 = t969;

    // 0x1c598ded6301c871: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t970;
    *(uint8_t*)0x1c598ded6301c853 = t970;

    // 0x1c598ded6301c873: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t971;
    *(uint8_t*)0x1c598ded6301c853 = t971;

    // 0x1c598ded6301c875: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t972;
    *(uint8_t*)0x1c598ded6301c853 = t972;

    // 0x1c598ded6301c877: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t973;
    *(uint8_t*)0x1c598ded6301c853 = t973;

    // 0x1c598ded6301c879: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t974;
    *(uint8_t*)0x1c598ded6301c853 = t974;

    // 0x1c598ded6301c87b: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t975;
    *(uint8_t*)0x1c598ded6301c853 = t975;

    // 0x1c598ded6301c87d: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t976;
    *(uint8_t*)0x1c598ded6301c853 = t976;

    // 0x1c598ded6301c87f: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t977;
    *(uint8_t*)0x1c598ded6301c853 = t977;

    // 0x1c598ded6301c881: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t978;
    *(uint8_t*)0x1c598ded6301c853 = t978;

    // 0x1c598ded6301c883: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t979;
    *(uint8_t*)0x1c598ded6301c853 = t979;

    // 0x1c598ded6301c885: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t980;
    *(uint8_t*)0x1c598ded6301c853 = t980;

    // 0x1c598ded6301c887: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t981;
    *(uint8_t*)0x1c598ded6301c853 = t981;

    // 0x1c598ded6301c889: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t982;
    *(uint8_t*)0x1c598ded6301c853 = t982;

    // 0x1c598ded6301c88b: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t983;
    *(uint8_t*)0x1c598ded6301c853 = t983;

    // 0x1c598ded6301c88d: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t984;
    *(uint8_t*)0x1c598ded6301c853 = t984;

    // 0x1c598ded6301c88f: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t985;
    *(uint8_t*)0x1c598ded6301c853 = t985;

    // 0x1c598ded6301c891: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t986;
    *(uint8_t*)0x1c598ded6301c853 = t986;

    // 0x1c598ded6301c893: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t987;
    *(uint8_t*)0x1c598ded6301c853 = t987;

    // 0x1c598ded6301c895: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t988;
    *(uint8_t*)0x1c598ded6301c853 = t988;

    // 0x1c598ded6301c897: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t989;
    *(uint8_t*)0x1c598ded6301c853 = t989;

    // 0x1c598ded6301c899: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t990;
    *(uint8_t*)0x1c598ded6301c853 = t990;

    // 0x1c598ded6301c89b: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t991;
    *(uint8_t*)0x1c598ded6301c853 = t991;

    // 0x1c598ded6301c89d: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t992;
    *(uint8_t*)0x1c598ded6301c853 = t992;

    // 0x1c598ded6301c89f: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t993;
    *(uint8_t*)0x1c598ded6301c853 = t993;

    // 0x1c598ded6301c8a1: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t994;
    *(uint8_t*)0x1c598ded6301c853 = t994;

    // 0x1c598ded6301c8a3: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t995;
    *(uint8_t*)0x1c598ded6301c853 = t995;

    // 0x1c598ded6301c8a5: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t996;
    *(uint8_t*)0x1c598ded6301c853 = t996;

    // 0x1c598ded6301c8a7: add byte ptr [rax], al
    *(uint8_t*)0x1c598ded6301c853 = t997;
    *(uint8_t*)0x1c598ded6301c853 = t997;
```
