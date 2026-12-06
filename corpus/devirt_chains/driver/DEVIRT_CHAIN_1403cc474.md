# Devirtualized pseudocode — chain driver_1403cc474

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cc474` |
| seed | `0xa3b0aa320230ca1f` |
| insns_emulated | `3822` |
| expected_insns | `1333` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1285 |
| raw mem_writes | 6096 |
| stmts after lifting | 2685 |
| constant-only writes before fold | 1357 |
| constant-only writes after fold  | 1357 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 783 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258c0
```

## CSE common sub-expressions

```
    t1 = (v2878 - v2794)
    t2 = (v2891 - v2811)
    t3 = (v2918 + v2910)
    t4 = (v2811 + v2794)
    t5 = zext<?>(v3073)
    t6 = zext<?>(v3076)
    t7 = zext<?>(v3084)
    t8 = zext<?>(v3095)
    t9 = zext<?>(v3106)
   t10 = zext<?>(v3120)
   t11 = zext<?>(v3158)
   t12 = zext<?>(v3168)
   t13 = zext<?>(v3178)
   t14 = zext<?>(v3187)
   t15 = (v3195 >> 0x1d)
   t16 = zext<?>(v3215)
   t17 = zext<?>(v3218)
   t18 = concat(0x0, (((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, (((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3278 == 1) ? 0x1 : 0x0))
   t21 = (v3436 >> 0x1c)
   t22 = zext<?>(v3456)
   t23 = zext<?>(v3464)
   t24 = zext<?>(v3475)
   t25 = zext<?>(v3480)
   t26 = zext<?>(v3489)
   t27 = zext<?>(v3500)
   t28 = zext<?>(v3511)
   t29 = (v3512 << 0x1d)
   t30 = (v3188 | v3516)
   t31 = zext<?>(v3541)
   t32 = zext<?>(v3556)
   t33 = (v3564 >> 0x3a)
   t34 = (v3434 >> 0x39)
   t35 = zext<?>(v3607)
   t36 = concat(extract<63:8>(v3582), ((v3620 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3624)
   t38 = concat(0x0, ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))
   t39 = zext<?>(v3642)
   t40 = concat(0x1fffff, (((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0))
   t41 = concat(0x1fffff, ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0))))
   t42 = concat(0x1f291e, ((v3671 == 1) ? 0x1 : 0x0))
   t43 = concat(extract<63:8>(v3557), ((v3684 == 1) ? 0x1 : 0x0))
   t44 = concat(0x0, (((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) | ((v3671 == 1) ? 0x1 : 0x0)))
   t46 = concat(0x1f291e, (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3712)
   t48 = concat(extract<63:8>(v3713), ((v3726 == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, ((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)))
   t50 = concat(0x0, (((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)) | (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, ((((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)) | (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3607)))
   t52 = concat(extract<63:8>(v3566), (extract<7:0>(v3566) + 0x31))
   t53 = concat(0xc48, (0xd8 + (extract<7:0>(v3566) + 0x31)))
   t54 = concat(0xc48, ((extract<7:0>(v3566) + ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))) + 0x9))
   t55 = concat(0xc48, (((extract<7:0>(v3566) + ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))) + 0x9) + ((((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) | ((v3671 == 1) ? 0x1 : 0x0))))
   t56 = concat(0xc48, ((((extract<7:0>(v3566) + ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))) + 0x9) + ((((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) | ((v3671 == 1) ? 0x1 : 0x0))) - ((((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)) | (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3607))))
   t57 = zext<?>(v3804)
   t58 = (v3805 << 0x3a)
   t59 = (v3523 & v3814)
   t60 = (v3816 | v3807)
   t61 = (v4005 + v4023)
   t62 = (v4015 + v4050)
   t63 = (v4067 - v4060)
   t64 = (v4077 + v4069)
   t65 = (v4060 + v4050)
   t66 = (v4142 - v4135)
   t67 = (v4152 + v4144)
   t68 = (v4135 + v4050)
   t69 = (v4359 - v4352)
   t70 = (v4369 + v4361)
   t71 = (v4352 + v4050)
   t72 = zext<?>(v4525)
   t73 = zext<?>(v4555)
   t74 = zext<?>(v4565)
   t75 = zext<?>(v4575)
   t76 = zext<?>(v4584)
   t77 = concat(0x0, (((~(v4601) & ~(v4605)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4611)
   t79 = concat(0x0, ((v4656 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4839)
   t81 = zext<?>(v4850)
   t82 = (v4851 << 0x1d)
   t83 = (v4585 | v4855)
   t84 = zext<?>(v4887)
   t85 = zext<?>(v4895)
   t86 = zext<?>(v4918)
   t87 = concat(0x1fffff, (((~(v4928) & ~(v4932)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4936)
   t89 = concat(extract<63:8>(v4937), ((v4950 == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, ((((~(v4601) & ~(v4605)) == 1) ? 0x1 : 0x0) & ((v4950 == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, (((((~(v4601) & ~(v4605)) == 1) ? 0x1 : 0x0) & ((v4950 == 1) ? 0x1 : 0x0)) | (((~(v4928) & ~(v4932)) == 1) ? 0x1 : 0x0)))
   t92 = concat(extract<63:8>(v4937), ((v4973 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (((v4656 == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)))
   t94 = concat(extract<63:8>(v4937), ((v4986 == 1) ? 0x1 : 0x0))
   t95 = concat(extract<63:8>(v4937), (((v4986 == 1) ? 0x1 : 0x0) | (((v4656 == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0))))
   t96 = concat(extract<63:8>(v4896), 0x0)
   t97 = concat(0x0, v3768)
   t98 = concat(0x0, (v3768 + (((((~(v4601) & ~(v4605)) == 1) ? 0x1 : 0x0) & ((v4950 == 1) ? 0x1 : 0x0)) | (((~(v4928) & ~(v4932)) == 1) ? 0x1 : 0x0))))
   t99 = concat(0x0, ((v3768 + (((((~(v4601) & ~(v4605)) == 1) ? 0x1 : 0x0) & ((v4950 == 1) ? 0x1 : 0x0)) | (((~(v4928) & ~(v4932)) == 1) ? 0x1 : 0x0))) + (((v4986 == 1) ? 0x1 : 0x0) | (((v4656 == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)))))
  t100 = zext<?>(v5091)
  t101 = (v5092 << 0x3a)
  t102 = (v4862 & v5101)
  t103 = (v5103 | v5094)
  t104 = (v5605 & v5618)
  t105 = (v5618 >> 0x27)
  t106 = (v6220 ^ v6216)
  t107 = (v6222 * v6216)
  t108 = (v6233 >> 0x3c)
  t109 = (v6242 >> 0x20)
  t110 = (v6244 >> (zext<64>(extract<7:0>(v6235)) & 0x3f))
  t111 = (v6260 ^ v6258)
  t112 = (v6262 * v6258)
  t113 = (v6273 >> 0x3c)
  t114 = (v6282 >> 0x20)
  t115 = (v6284 >> (zext<64>(extract<7:0>(v6275)) & 0x3f))
  t116 = (v6251 ^ v6229)
  t117 = (v6298 * v6216)
  t118 = (v6291 ^ v6269)
  t119 = (v6309 * v6258)
  t120 = (v6322 ^ v6320)
  t121 = (v6324 * v6320)
  t122 = (v6335 >> 0x3c)
  t123 = (v6344 >> 0x20)
  t124 = (v6346 >> (zext<64>(extract<7:0>(v6337)) & 0x3f))
  t125 = (v6353 ^ v6331)
  t126 = (v6360 * v6320)
  t127 = (v6367 ^ v6316)
  t128 = (v6380 ^ v6378)
  t129 = (v6382 * v6378)
  t130 = (v6393 >> 0x3c)
  t131 = (v6402 >> 0x20)
  t132 = (v6404 >> (zext<64>(extract<7:0>(v6395)) & 0x3f))
  t133 = (v6418 ^ v6371)
  t134 = (v6411 ^ v6389)
  t135 = (v6427 * v6378)
  t136 = (v6434 ^ v6316)
  t137 = (v6445 ^ v6438)
  t138 = (v6305 ^ v6316)
  t139 = (v6472 + v6454)
  t140 = (v6447 | v6420)
  t141 = concat(0x0, ((v6494 == 1) ? 0x1 : 0x0))
  t142 = (v6500 ^ v6498)
  t143 = (v6502 * v6498)
  t144 = (v6513 >> 0x3c)
  t145 = (v6522 >> 0x20)
  t146 = (v6524 >> (zext<64>(extract<7:0>(v6515)) & 0x3f))
  t147 = (v6531 ^ v6509)
  t148 = (v6555 * v6498)
  t149 = (v6562 ^ v6316)
  t150 = concat(0x0, ((v6588 == 1) ? 0x1 : 0x0))
  t151 = (v6598 ^ v6594)
  t152 = (v6600 * v6594)
  t153 = (v6611 >> 0x3c)
  t154 = (v6620 >> 0x20)
  t155 = (v6622 >> (zext<64>(extract<7:0>(v6613)) & 0x3f))
  t156 = zext<?>(v6636)
  t157 = (v6629 ^ v6607)
  t158 = (v6655 * v6594)
  t159 = (v6668 ^ v6666)
  t160 = (v6672 * v6666)
  t161 = (v6683 >> 0x3c)
  t162 = (v6692 >> 0x20)
  t163 = (v6694 >> (zext<64>(extract<7:0>(v6685)) & 0x3f))
  t164 = (v6701 ^ v6679)
  t165 = (v6708 * v6666)
  t166 = (v6715 ^ v6662)
  t167 = (v6726 ^ v6719)
  t168 = (v6737 ^ v6735)
  t169 = (v6739 * v6735)
  t170 = (v6750 >> 0x3c)
  t171 = (v6759 >> 0x20)
  t172 = (v6761 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
  t173 = (v6768 ^ v6746)
  t174 = (v6775 * v6735)
  t175 = (v6782 ^ v6662)
  t176 = (v6793 ^ v6786)
  t177 = (v6474 * v6637)
  t178 = (v6828 - v6802)
  t179 = (v6795 | v6728)
  t180 = concat(0x19b207d5896f63, ((v6847 == 1) ? 0x1 : 0x0))
  t181 = (v6902 ^ v6900)
  t182 = (v6904 * v6900)
  t183 = (v6915 >> 0x3c)
  t184 = (v6924 >> 0x20)
  t185 = (v6926 >> (zext<64>(extract<7:0>(v6917)) & 0x3f))
  t186 = (v6933 ^ v6911)
  t187 = (v6953 * v6900)
  t188 = (v6960 ^ v6662)
  t189 = concat(0x0, ((v6988 == 1) ? 0x1 : 0x0))
  t190 = (v7018 ^ v7016)
  t191 = (v7020 * v7016)
  t192 = (v7031 >> 0x3c)
  t193 = (v7040 >> 0x20)
  t194 = (v7042 >> (zext<64>(extract<7:0>(v7033)) & 0x3f))
  t195 = (v7049 ^ v7027)
  t196 = (v7056 * v7016)
  t197 = (v7063 ^ v6662)
  t198 = (v7067 - v7074)
  t199 = (v7090 + v7082)
  t200 = -(v7314)
  t201 = (v7324 - v7104)
  t202 = (v7533 + v7523)
  t203 = (v7611 + v7561)
  t204 = (v7523 + v7960)
  t205 = (v8002 + v7994)
  t206 = (v7104 + v3832)
  t207 = (v8028 + v8040)
  t208 = (v8101 * v8103)
  t209 = (v8117 - v8109)
  t210 = (v8093 - v8135)
  t211 = (v8201 - v8109)
  t212 = (v8203 + v8213)
  t213 = (v8268 + v8260)
  t214 = (v8343 - v8345)
  t215 = (v8396 * v8347)
  t216 = (v8404 - v8345)
  t217 = (v8345 + v8398)
  t218 = (v8406 - v8398)
  t219 = (v8402 - v8398)
  t220 = concat(extract<63:8>(v8701), 0x0)
  t221 = (v8794 * v8774)
  t222 = (v8846 * v8848)
  t223 = (v8827 + v8850)
  t224 = (v8836 - v8850)
  t225 = (v8870 - v8854)
  t226 = (v8880 + v8872)
  t227 = (v8896 + v8844)
  t228 = (v8872 + v6097)
  t229 = (v7514 - v6454)
  t230 = (v8930 + v8922)
  t231 = (v8948 * v8848)
  t232 = (v8954 + v8950)
  t233 = (v8987 + v8979)
  t234 = (v9039 + v9031)
  t235 = (v9061 + v9053)
  t236 = (v9063 + 0x59b49)
  t237 = (v9149 + v9147)
  t238 = (v9191 - v9184)
  t239 = (v9201 + v9193)
  t240 = (v9267 + v9261)
  t241 = (v9300 * v8774)
  t242 = (v9331 & 0xffffffffffffff00)
  t243 = (v9368 * v9370)
  t244 = (v9352 - v9372)
  t245 = (v9360 - v9388)
  t246 = -(v9431)
  t247 = (v9508 - v9500)
  t248 = (v9518 + v9510)
  t249 = (v9500 + v3832)
  t250 = (v9536 + v9528)
  t251 = (v9569 * v9370)
  t252 = (v9583 + v9575)
  t253 = (v9605 + v9597)
  t254 = (v9571 + v3886)
  t255 = (v9675 + v9667)
  t256 = (v9677 + v8050)
  t257 = (v9859 * v9857)
  t258 = (v9865 >> 0x20)
  t259 = (v9874 >> 0x3c)
  t260 = (v9867 >> (zext<64>(extract<7:0>(v9876)) & 0x3f))
  t261 = (v9883 ^ v9861)
  t262 = (v9892 * v9857)
  t263 = (v9899 ^ v9853)
  t264 = (v9855 << 0x30)
  t265 = (v9910 | v9749)
  t266 = (v9924 * v9903)
  t267 = -(v9926)
  t268 = (v9942 * v9903)
  t269 = (v9948 ^ v9853)
  t270 = (v9950 ^ v9944)
  t271 = (v9964 * v9903)
  t272 = (v9970 - v9966)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2794)
  t358 = extract<55:48>(v2794)
  t359 = extract<47:40>(v2794)
  t360 = extract<39:32>(v2794)
  t361 = extract<31:24>(v2794)
  t362 = extract<23:16>(v2794)
  t363 = extract<15:8>(v2794)
  t364 = extract<63:56>(v2891)
  t365 = extract<55:48>(v2891)
  t366 = extract<47:40>(v2891)
  t367 = extract<39:32>(v2891)
  t368 = extract<31:24>(v2891)
  t369 = extract<23:16>(v2891)
  t370 = extract<15:8>(v2891)
  t371 = extract<63:56>(v2940)
  t372 = extract<55:48>(v2940)
  t373 = extract<47:40>(v2940)
  t374 = extract<39:32>(v2940)
  t375 = extract<31:24>(v2940)
  t376 = extract<23:16>(v2940)
  t377 = extract<15:8>(v2940)
  t378 = extract<31:0>((v3067 + v3059))
  t379 = (0x3317f400 & extract<31:0>(v3067))
  t380 = (v3076 + v3076)
  t381 = (v3073 - v3084)
  t382 = extract<31:0>(v3067)
  t383 = extract<63:56>(v3067)
  t384 = extract<55:48>(v3067)
  t385 = extract<47:40>(v3067)
  t386 = extract<39:32>(v3067)
  t387 = extract<31:24>(v3067)
  t388 = extract<23:16>(v3067)
  t389 = extract<15:8>(v3067)
  t390 = (v3106 & 0x1fffffff)
  t391 = extract<31:24>(v3120)
  t392 = extract<23:16>(v3120)
  t393 = extract<15:8>(v3120)
  t394 = (v3073 & 0x1fffffff)
  t395 = (v3095 & 0x1fffffff)
  t396 = (v3095 + 0x19950e3d)
  t397 = (v3178 & 0x1fffffff)
  t398 = extract<63:56>(v3197)
  t399 = extract<55:48>(v3197)
  t400 = extract<47:40>(v3197)
  t401 = extract<39:32>(v3197)
  t402 = extract<31:24>(v3197)
  t403 = extract<23:16>(v3197)
  t404 = extract<15:8>(v3197)
  t405 = extract<31:0>(v3197)
  t406 = (v3215 & 0x1fffffff)
  t407 = extract<31:24>(v3218)
  t408 = extract<23:16>(v3218)
  t409 = extract<15:8>(v3218)
  t410 = (0x1317f400 - v3158)
  t411 = (v3168 - v3158)
  t412 = (v3187 - 0x19950e3d)
  t413 = extract<63:56>(v3438)
  t414 = extract<55:48>(v3438)
  t415 = extract<47:40>(v3438)
  t416 = extract<39:32>(v3438)
  t417 = extract<31:24>(v3438)
  t418 = extract<23:16>(v3438)
  t419 = extract<15:8>(v3438)
  t420 = (0x2499df33 & extract<31:0>(v3438))
  t421 = (v3456 + extract<31:0>(v3265))
  t422 = extract<31:0>((v3248 + v3473))
  t423 = (v3475 - v3464)
  t424 = (v3480 + 0x124cef99)
  t425 = (v3489 + extract<31:0>(v3284))
  t426 = extract<31:0>((v3501 + v3509))
  t427 = (v3489 & 0x1fffffff)
  t428 = extract<31:24>(v3541)
  t429 = extract<23:16>(v3541)
  t430 = extract<15:8>(v3541)
  t431 = (v3511 & 0x1fffffff)
  t432 = extract<63:56>(v3582)
  t433 = extract<55:48>(v3582)
  t434 = extract<47:40>(v3582)
  t435 = extract<39:32>(v3582)
  t436 = extract<31:24>(v3582)
  t437 = extract<23:16>(v3582)
  t438 = extract<15:8>(v3582)
  t439 = (0x1891b1 & extract<31:0>(v3582))
  t440 = (v3475 & 0x1fffffff)
  t441 = (0x124cef99 + v3475)
  t442 = (v3624 & 0x1fffffff)
  t443 = (0x124cef99 - v3642)
  t444 = (v3556 - 0x1f291e2d)
  t445 = (v3500 & 0x1fffffff)
  t446 = (v3541 - v3642)
  t447 = -(v3464)
  t448 = (v3712 & 0x1fffffff)
  t449 = extract<63:56>(v3566)
  t450 = extract<55:48>(v3566)
  t451 = extract<47:40>(v3566)
  t452 = extract<39:32>(v3566)
  t453 = extract<31:24>(v3566)
  t454 = extract<23:16>(v3566)
  t455 = extract<15:8>(v3566)
  t456 = ((((extract<7:0>(v3566) + ((((~(v3652) & ~(v3656)) == 1) ? 0x1 : 0x0) | ((((~(v3242) & ~(v3246)) == 1) ? 0x1 : 0x0) & ((v3620 == 1) ? 0x1 : 0x0)))) + 0x9) + ((((v3278 == 1) ? 0x1 : 0x0) & ((v3684 == 1) ? 0x1 : 0x0)) | ((v3671 == 1) ? 0x1 : 0x0))) - ((((((~(v3259) & ~(v3263)) == 1) ? 0x1 : 0x0) & ((v3726 == 1) ? 0x1 : 0x0)) | (((~(v3704) & ~(v3708)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3607)))
  t457 = zext<?>(v3803)
  t458 = extract<63:56>(v3845)
  t459 = extract<55:48>(v3845)
  t460 = extract<47:40>(v3845)
  t461 = extract<39:32>(v3845)
  t462 = extract<31:24>(v3845)
  t463 = extract<23:16>(v3845)
  t464 = extract<15:8>(v3845)
  t465 = extract<63:56>(v3858)
  t466 = extract<55:48>(v3858)
  t467 = extract<47:40>(v3858)
  t468 = extract<39:32>(v3858)
  t469 = extract<31:24>(v3858)
  t470 = extract<23:16>(v3858)
  t471 = extract<15:8>(v3858)
  t472 = extract<63:56>(v3871)
  t473 = extract<55:48>(v3871)
  t474 = extract<47:40>(v3871)
  t475 = extract<39:32>(v3871)
  t476 = extract<31:24>(v3871)
  t477 = extract<23:16>(v3871)
  t478 = extract<15:8>(v3871)
  t479 = extract<63:56>(v3899)
  t480 = extract<55:48>(v3899)
  t481 = extract<47:40>(v3899)
  t482 = extract<39:32>(v3899)
  t483 = extract<31:24>(v3899)
  t484 = extract<23:16>(v3899)
  t485 = extract<15:8>(v3899)
  t486 = extract<63:56>(v3925)
  t487 = extract<55:48>(v3925)
  t488 = extract<47:40>(v3925)
  t489 = extract<39:32>(v3925)
  t490 = extract<31:24>(v3925)
  t491 = extract<23:16>(v3925)
  t492 = extract<15:8>(v3925)
  t493 = extract<63:56>(v3938)
  t494 = extract<55:48>(v3938)
  t495 = extract<47:40>(v3938)
  t496 = extract<39:32>(v3938)
  t497 = extract<31:24>(v3938)
  t498 = extract<23:16>(v3938)
  t499 = extract<15:8>(v3938)
  t500 = extract<63:56>(v3951)
  t501 = extract<55:48>(v3951)
  t502 = extract<47:40>(v3951)
  t503 = extract<39:32>(v3951)
  t504 = extract<31:24>(v3951)
  t505 = extract<23:16>(v3951)
  t506 = extract<15:8>(v3951)
  t507 = extract<63:56>(v3964)
  t508 = extract<55:48>(v3964)
  t509 = extract<47:40>(v3964)
  t510 = extract<39:32>(v3964)
  t511 = extract<31:24>(v3964)
  t512 = extract<23:16>(v3964)
  t513 = extract<15:8>(v3964)
  t514 = extract<63:56>(v3823)
  t515 = extract<55:48>(v3823)
  t516 = extract<47:40>(v3823)
  t517 = extract<39:32>(v3823)
  t518 = extract<31:24>(v3823)
  t519 = extract<23:16>(v3823)
  t520 = extract<15:8>(v3823)
  t521 = extract<63:56>(v4391)
  t522 = extract<55:48>(v4391)
  t523 = extract<47:40>(v4391)
  t524 = extract<39:32>(v4391)
  t525 = extract<31:24>(v4391)
  t526 = extract<23:16>(v4391)
  t527 = extract<15:8>(v4391)
  t528 = extract<31:0>(v4523)
  t529 = (v4525 & 0x1fffffff)
  t530 = (v4525 + 0x19950e3d)
  t531 = (v4575 & 0x1fffffff)
  t532 = (v3120 - v4555)
  t533 = (extract<31:0>(v4609) + extract<31:0>(v4607))
  t534 = (v4584 - 0x19950e3d)
  t535 = (v4611 + extract<31:0>(v4662))
  t536 = extract<31:0>((v4840 + v4848))
  t537 = (v4611 & 0x1fffffff)
  t538 = (v4850 & 0x1fffffff)
  t539 = (v3218 - v4918)
  t540 = extract<31:0>(v4607)
  t541 = (v4936 & 0x1fffffff)
  t542 = (v4839 & 0x1fffffff)
  t543 = (v4895 - 0x1f291e2d)
  t544 = ((v3768 + (((((~(v4601) & ~(v4605)) == 1) ? 0x1 : 0x0) & ((v4950 == 1) ? 0x1 : 0x0)) | (((~(v4928) & ~(v4932)) == 1) ? 0x1 : 0x0))) + (((v4986 == 1) ? 0x1 : 0x0) | (((v4656 == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0))))
  t545 = zext<?>(v5090)
  t546 = extract<63:56>(v5110)
  t547 = extract<55:48>(v5110)
  t548 = extract<47:40>(v5110)
  t549 = extract<39:32>(v5110)
  t550 = extract<31:24>(v5110)
  t551 = extract<23:16>(v5110)
  t552 = extract<15:8>(v5110)
  t553 = extract<63:56>(v6454)
  t554 = extract<55:48>(v6454)
  t555 = extract<47:40>(v6454)
  t556 = extract<39:32>(v6454)
  t557 = extract<31:24>(v6454)
  t558 = extract<23:16>(v6454)
  t559 = extract<15:8>(v6454)
  t560 = extract<63:56>(v6542)
  t561 = extract<55:48>(v6542)
  t562 = extract<47:40>(v6542)
  t563 = extract<39:32>(v6542)
  t564 = extract<31:24>(v6542)
  t565 = extract<23:16>(v6542)
  t566 = extract<15:8>(v6542)
  t567 = (v6566 - v6573)
  t568 = (extract<31:0>(v6592) & extract<31:0>(v6496))
  t569 = extract<63:56>(v6637)
  t570 = extract<55:48>(v6637)
  t571 = extract<47:40>(v6637)
  t572 = extract<39:32>(v6637)
  t573 = extract<31:24>(v6636)
  t574 = extract<23:16>(v6636)
  t575 = extract<15:8>(v6636)
  t576 = (v6973 - v6980)
  t577 = extract<63:56>(v8050)
  t578 = extract<55:48>(v8050)
  t579 = extract<47:40>(v8050)
  t580 = extract<39:32>(v8050)
  t581 = extract<31:24>(v8050)
  t582 = extract<23:16>(v8050)
  t583 = extract<15:8>(v8050)
  t584 = extract<63:56>(v8324)
  t585 = extract<55:48>(v8324)
  t586 = extract<47:40>(v8324)
  t587 = extract<39:32>(v8324)
  t588 = extract<31:24>(v8324)
  t589 = extract<23:16>(v8324)
  t590 = extract<15:8>(v8324)
  t591 = extract<63:56>(v8688)
  t592 = extract<55:48>(v8688)
  t593 = extract<47:40>(v8688)
  t594 = extract<39:32>(v8688)
  t595 = extract<31:24>(v8688)
  t596 = extract<23:16>(v8688)
  t597 = extract<15:8>(v8688)
  t598 = extract<63:56>(v8701)
  t599 = extract<55:48>(v8701)
  t600 = extract<47:40>(v8701)
  t601 = extract<39:32>(v8701)
  t602 = extract<31:24>(v8701)
  t603 = extract<23:16>(v8701)
  t604 = extract<15:8>(v8701)
  t605 = extract<63:56>(v8464)
  t606 = extract<55:48>(v8464)
  t607 = extract<47:40>(v8464)
  t608 = extract<39:32>(v8464)
  t609 = extract<31:24>(v8464)
  t610 = extract<23:16>(v8464)
  t611 = extract<15:8>(v8464)
  t612 = extract<63:56>(v8774)
  t613 = extract<55:48>(v8774)
  t614 = extract<47:40>(v8774)
  t615 = extract<39:32>(v8774)
  t616 = extract<63:56>(v8806)
  t617 = extract<55:48>(v8806)
  t618 = extract<47:40>(v8806)
  t619 = extract<39:32>(v8806)
  t620 = extract<31:24>(v8806)
  t621 = extract<23:16>(v8806)
  t622 = extract<15:8>(v8806)
  t623 = extract<63:56>(v9159)
  t624 = extract<55:48>(v9159)
  t625 = extract<47:40>(v9159)
  t626 = extract<39:32>(v9159)
  t627 = extract<31:24>(v9159)
  t628 = extract<23:16>(v9159)
  t629 = extract<15:8>(v9159)
  t630 = extract<63:56>(v9275)
  t631 = extract<55:48>(v9275)
  t632 = extract<47:40>(v9275)
  t633 = extract<39:32>(v9275)
  t634 = extract<31:24>(v9275)
  t635 = extract<23:16>(v9275)
  t636 = extract<15:8>(v9275)
  t637 = extract<63:56>(v9312)
  t638 = extract<55:48>(v9312)
  t639 = extract<47:40>(v9312)
  t640 = extract<39:32>(v9312)
  t641 = extract<31:24>(v9312)
  t642 = extract<23:16>(v9312)
  t643 = extract<15:8>(v9312)
  t644 = extract<63:56>(v9481)
  t645 = extract<55:48>(v9481)
  t646 = extract<47:40>(v9481)
  t647 = extract<39:32>(v9481)
  t648 = extract<31:24>(v9481)
  t649 = extract<23:16>(v9481)
  t650 = extract<15:8>(v9481)
  t651 = extract<63:56>(v9550)
  t652 = extract<55:48>(v9550)
  t653 = extract<47:40>(v9550)
  t654 = extract<39:32>(v9550)
  t655 = extract<31:24>(v9550)
  t656 = extract<23:16>(v9550)
  t657 = extract<15:8>(v9550)
  t658 = extract<63:56>(v9731)
  t659 = extract<55:48>(v9731)
  t660 = extract<47:40>(v9731)
  t661 = extract<39:32>(v9731)
  t662 = extract<31:24>(v9731)
  t663 = extract<23:16>(v9731)
  t664 = extract<15:8>(v9731)
  t665 = extract<63:56>(v9739)
  t666 = extract<55:48>(v9739)
  t667 = extract<47:40>(v9739)
  t668 = extract<39:32>(v9739)
  t669 = extract<31:24>(v9739)
  t670 = extract<23:16>(v9739)
  t671 = extract<15:8>(v9739)
  t672 = extract<63:56>(v9771)
  t673 = extract<55:48>(v9771)
  t674 = extract<47:40>(v9771)
  t675 = extract<39:32>(v9771)
  t676 = extract<31:24>(v9771)
  t677 = extract<23:16>(v9771)
  t678 = extract<15:8>(v9771)
  t679 = extract<63:56>(v9769)
  t680 = extract<55:48>(v9769)
  t681 = extract<47:40>(v9769)
  t682 = extract<39:32>(v9769)
  t683 = extract<31:24>(v9769)
  t684 = extract<23:16>(v9769)
  t685 = extract<15:8>(v9769)
  t686 = extract<7:0>(v9917)
  t687 = (0x2 * extract<7:0>(v9917))
  t688 = (0x3 * extract<7:0>(v9917))
  t689 = (0x4 * extract<7:0>(v9917))
  t690 = (0x5 * extract<7:0>(v9917))
  t691 = (0x6 * extract<7:0>(v9917))
  t692 = (0x7 * extract<7:0>(v9917))
  t693 = (0x8 * extract<7:0>(v9917))
  t694 = (0x9 * extract<7:0>(v9917))
  t695 = (0xa * extract<7:0>(v9917))
  t696 = (0xb * extract<7:0>(v9917))
  t697 = (0xc * extract<7:0>(v9917))
  t698 = (0xd * extract<7:0>(v9917))
  t699 = (0xe * extract<7:0>(v9917))
  t700 = (0xf * extract<7:0>(v9917))
  t701 = (0x10 * extract<7:0>(v9917))
  t702 = (0x11 * extract<7:0>(v9917))
  t703 = (0x12 * extract<7:0>(v9917))
  t704 = (0x13 * extract<7:0>(v9917))
  t705 = (0x14 * extract<7:0>(v9917))
  t706 = (0x15 * extract<7:0>(v9917))
  t707 = (0x16 * extract<7:0>(v9917))
  t708 = (0x17 * extract<7:0>(v9917))
  t709 = (0x18 * extract<7:0>(v9917))
  t710 = (0x19 * extract<7:0>(v9917))
  t711 = (0x1a * extract<7:0>(v9917))
  t712 = (0x1b * extract<7:0>(v9917))
  t713 = (0x1c * extract<7:0>(v9917))
  t714 = (0x1d * extract<7:0>(v9917))
  t715 = (0x1e * extract<7:0>(v9917))
  t716 = (0x1f * extract<7:0>(v9917))
  t717 = (0x20 * extract<7:0>(v9917))
  t718 = (0x21 * extract<7:0>(v9917))
  t719 = (0x22 * extract<7:0>(v9917))
  t720 = (0x23 * extract<7:0>(v9917))
  t721 = (0x24 * extract<7:0>(v9917))
  t722 = (0x25 * extract<7:0>(v9917))
  t723 = (0x26 * extract<7:0>(v9917))
  t724 = (0x27 * extract<7:0>(v9917))
  t725 = (0x28 * extract<7:0>(v9917))
  t726 = (0x29 * extract<7:0>(v9917))
  t727 = (0x2a * extract<7:0>(v9917))
  t728 = (0x2b * extract<7:0>(v9917))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423d03ea: mov rax, qword ptr [r12]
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

    // 0x14280e369: add r8, rsi
    r8 = t4;

    // 0x14280e36c: add r8, rcx
    r8 = v2932;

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
    r11 = t5;

    // 0x14280e3d7: and r9d, r15d
    r9 = t6;

    // 0x14280e3da: add r9d, r9d
    r9 = t7;

    // 0x14280e3dd: mov r8d, r11d
    r8 = t5;

    // 0x14280e3e0: sub r11d, r9d
    r11 = t8;

    // 0x14280e3e8: mov r9d, r15d
    r9 = t9;

    // 0x14280e3ef: and r9d, edx
    r9 = t10;

    // 0x14280e408: and r8d, edx
    r8 = t11;

    // 0x14280e40b: mov r13d, r11d
    r13 = t8;

    // 0x14280e40e: and r13d, edx
    r13 = t12;

    // 0x14280e417: add r11d, r9d
    r11 = t13;

    // 0x14280e41a: and r11d, edx
    r11 = t14;

    // 0x14280e41d: mov r9, r15
    r9 = v3067;

    // 0x14280e420: shr r9, 0x1d
    r9 = t15;

    // 0x14280e428: mov r15d, r9d
    r15 = t16;

    // 0x14280e42b: and r15d, edx
    r15 = t17;

    // 0x14280e438: seta r14b
    r14 = t18;

    // 0x14280e442: seta r9b
    r9 = t19;

    // 0x14280e451: setb r13b
    r13 = t20;

    // 0x14280e46d: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x14280e480: mov r12, rcx
    r12 = v3144;

    // 0x14280e4a8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3067;

    // 0x14280e4ac: mov rdx, rbx
    rdx = v3434;

    // 0x14280e4af: shr rdx, 0x1c
    rdx = t21;

    // 0x14280e4b7: and ecx, edx
    rcx = t22;

    // 0x14280e4b9: add ecx, r9d
    rcx = t23;

    // 0x14280e4bc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3197;

    // 0x14280e4c0: lea r8d, [r14 + rdx]
    r8 = t24;

    // 0x14280e4c4: mov r10d, r8d
    r10 = t24;

    // 0x14280e4c7: sub r10d, ecx
    r10 = t25;

    // 0x14280e4ca: add r10d, r12d
    r10 = t26;

    // 0x14280e4cd: mov r15d, r10d
    r15 = t26;

    // 0x14280e4d0: add r10d, r13d
    r10 = t27;

    // 0x14280e4d8: lea edi, [r10 + rdx]
    rdi = t28;

    // 0x14280e4dc: mov esi, edi
    rsi = t28;

    // 0x14280e4de: shl rdi, 0x1d
    rdi = t29;

    // 0x14280e4e2: or r11, rdi
    r11 = t30;

    // 0x14280e4ef: and r15d, edi
    r15 = t31;

    // 0x14280e4f6: and esi, edi
    rsi = t32;

    // 0x14280e4f8: mov r15, rbx
    r15 = v3434;

    // 0x14280e4fb: shr r15, 0x3a
    r15 = t33;

    // 0x14280e504: shr rbx, 0x39
    rbx = t34;

    // 0x14280e50f: and eax, ebx
    rax = t35;

    // 0x14280e518: sete bl
    rbx = t36;

    // 0x14280e51b: add r12d, r8d
    r12 = t37;

    // 0x14280e51e: and r14b, bl
    r14 = t38;

    // 0x14280e526: and r12d, ebx
    r12 = t39;

    // 0x14280e52c: seta bl
    rbx = t40;

    // 0x14280e52f: or bl, r14b
    rbx = t41;

    // 0x14280e539: setb dl
    rdx = t42;

    // 0x14280e543: sete sil
    rsi = t43;

    // 0x14280e547: and r13b, sil
    r13 = t44;

    // 0x14280e54a: or r13b, dl
    r13 = t45;

    // 0x14280e551: seta dl
    rdx = t46;

    // 0x14280e554: neg ecx
    rcx = t47;

    // 0x14280e55c: sete cl
    rcx = t48;

    // 0x14280e55f: and r9b, cl
    r9 = t49;

    // 0x14280e562: or r9b, dl
    r9 = t50;

    // 0x14280e565: add r9b, al
    r9 = t51;

    // 0x14280e568: add r15b, 0x31
    r15 = t52;

    // 0x14280e570: add dil, r15b
    rdi = t53;

    // 0x14280e573: add dil, bl
    rdi = t54;

    // 0x14280e576: add dil, r13b
    rdi = t55;

    // 0x14280e579: sub dil, r9b
    rdi = t56;

    // 0x14280e57c: movzx eax, dil
    rax = t57;

    // 0x14280e580: shl rax, 0x3a
    rax = t58;

    // 0x14280e58e: and r11, rcx
    r11 = t59;

    // 0x14280e591: or r11, rax
    r11 = t60;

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
    rdx = t61;

    // 0x14280e671: mov r15, qword ptr [rbp - 0x18]
    r15 = v2865;

    // 0x14280e682: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2794;

    // 0x14280e689: lea rsi, [rcx + r8]
    rsi = t62;

    // 0x14280e69d: mov rsi, r14
    rsi = v4023;

    // 0x14280e6a0: sub rsi, rdx
    rsi = t63;

    // 0x14280e6ad: add rdi, rsi
    rdi = t64;

    // 0x14280e6b4: add rdx, r8
    rdx = t65;

    // 0x14280e6b7: add rdx, rdi
    rdx = v4091;

    // 0x14280e6e3: mov rsi, r14
    rsi = v4023;

    // 0x14280e6e6: sub rsi, rdx
    rsi = t66;

    // 0x14280e6f3: add rdi, rsi
    rdi = t67;

    // 0x14280e6fa: add rdx, r8
    rdx = t68;

    // 0x14280e6fd: add rdx, rdi
    rdx = v4166;

    // 0x14280e71d: mov rdx, r10
    rdx = v4205;

    // 0x14280e74c: mov rcx, rdx
    rcx = v4209;

    // 0x14280e766: add rax, rdx
    rax = v4294;

    // 0x14280e769: mov rcx, r10
    rcx = v4205;

    // 0x14280e773: sub rcx, rsi
    rcx = v4310;

    // 0x14280e799: mov rsi, r14
    rsi = v4023;

    // 0x14280e79c: sub rsi, rdx
    rsi = t69;

    // 0x14280e7a9: add rax, rsi
    rax = t70;

    // 0x14280e7b0: add rdx, r8
    rdx = t71;

    // 0x14280e7b3: add rdx, rax
    rdx = v4383;

    // 0x14280e7ba: mov rdx, rcx
    rdx = v4335;

    // 0x14280e7c5: mov rax, rcx
    rax = v4335;

    // 0x14280e7d6: mov rsi, r10
    rsi = v4437;

    // 0x14280e7e4: mov rdi, r9
    rdi = v4450;

    // 0x14280e7f6: add rdi, r8
    rdi = v4463;

    // 0x14280e7f9: mov r14, rdi
    r14 = v4478;

    // 0x14280e7fc: add rdi, rsi
    rdi = v4443;

    // 0x14280e813: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3067;

    // 0x14280e817: lea r15d, [rdi + rsi]
    r15 = t72;

    // 0x14280e81f: mov ebx, r15d
    rbx = t72;

    // 0x14280e822: sub r15d, edi
    r15 = t72;

    // 0x14280e82a: and ebx, esi
    rbx = t73;

    // 0x14280e82c: mov edi, r15d
    rdi = t72;

    // 0x14280e82f: and edi, esi
    rdi = t74;

    // 0x14280e837: add r15d, r13d
    r15 = t75;

    // 0x14280e83a: and r15d, esi
    r15 = t76;

    // 0x14280e843: seta r11b
    r11 = t77;

    // 0x14280e847: mov r12, qword ptr [rbp - 0x10]
    r12 = v3197;

    // 0x14280e84b: add r12d, r11d
    r12 = t78;

    // 0x14280e857: mov esi, r12d
    rsi = t78;

    // 0x14280e85a: sub esi, r8d
    rsi = t78;

    // 0x14280e862: setb dil
    rdi = t79;

    // 0x14280e88f: mov r9, qword ptr [rbp - 0x78]
    r9 = v4505;

    // 0x14280e893: mov rax, r9
    rax = v4729;

    // 0x14280e8bf: sub esi, r9d
    rsi = t78;

    // 0x14280e8c2: mov r14, r9
    r14 = v4812;

    // 0x14280e8c5: add esi, eax
    rsi = t78;

    // 0x14280e8c7: mov r9d, esi
    r9 = t78;

    // 0x14280e8ca: add esi, edi
    rsi = t80;

    // 0x14280e8d2: lea ecx, [rsi + r13]
    rcx = t81;

    // 0x14280e8d6: mov ebx, ecx
    rbx = t81;

    // 0x14280e8d8: shl rcx, 0x1d
    rcx = t82;

    // 0x14280e8dc: or r15, rcx
    r15 = t83;

    // 0x14280e8ed: and r9d, r10d
    r9 = t84;

    // 0x14280e8f0: and ebx, r10d
    rbx = t85;

    // 0x14280e8f6: add r12d, eax
    r12 = t78;

    // 0x14280e8f9: and r12d, r10d
    r12 = t86;

    // 0x14280e900: seta r10b
    r10 = t87;

    // 0x14280e904: add eax, r11d
    rax = t88;

    // 0x14280e90c: sete al
    rax = t89;

    // 0x14280e90f: and r11b, al
    r11 = t90;

    // 0x14280e912: or r11b, r10b
    r11 = t91;

    // 0x14280e91b: sete al
    rax = t92;

    // 0x14280e91e: and dil, al
    rdi = t93;

    // 0x14280e924: setb al
    rax = t94;

    // 0x14280e927: or al, dil
    rax = t95;

    // 0x14280e92d: seta bl
    rbx = t96;

    // 0x14280e94a: add cl, byte ptr [rbp - 0x40]
    rcx = t97;

    // 0x14280e94d: add cl, r11b
    rcx = t98;

    // 0x14280e950: add cl, al
    rcx = t99;

    // 0x14280e952: sub cl, r8b
    rcx = t99;

    // 0x14280e955: movzx eax, cl
    rax = t100;

    // 0x14280e958: shl rax, 0x3a
    rax = t101;

    // 0x14280e966: and r15, rcx
    r15 = t102;

    // 0x14280e969: or r15, rax
    r15 = t103;

    // 0x14280e97a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2796;

    // 0x14280e981: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3886;

    // 0x14280e992: mov rax, rcx
    rax = v5143;

    // 0x14280e995: mov rdx, rcx
    rdx = v5143;

    // 0x14280e9a8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2865;

    // 0x14280e9b3: add rsi, rcx
    rsi = v5179;

    // 0x14280e9ed: mov r8, rdx
    r8 = v5254;

    // 0x14280e9fd: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3884;

    // 0x14280ea04: mov rdx, rsi
    rdx = v5267;

    // 0x14280ea10: sub rdx, rax
    rdx = v5287;

    // 0x14280ea20: mov rdx, rdi
    rdx = v5208;

    // 0x14280ea26: mov rdi, r15
    rdi = v5139;

    // 0x14280ea29: add rdx, rax
    rdx = v5315;

    // 0x14280ea34: add rdx, rcx
    rdx = v5325;

    // 0x14280ea45: mov rcx, r9
    rcx = v5130;

    // 0x14280ea5b: mov rdx, rcx
    rdx = v5369;

    // 0x14280ea62: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4209;

    // 0x14280ea79: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2835;

    // 0x14280ea80: or rcx, r9
    rcx = v5419;

    // 0x14280ea83: mov r11, r9
    r11 = v5397;

    // 0x14280ea8a: imul rax, rcx
    rax = v5411;

    // 0x14280eac2: add r9, rax
    r9 = v5463;

    // 0x14280eaf3: mov r11, rdx
    r11 = v5395;

    // 0x14280eaf9: sub rax, rcx
    rax = v5551;

    // 0x14280eb0c: add r9, rcx
    r9 = v5577;

    // 0x14280eb13: add r9, rdx
    r9 = v5585;

    // 0x14280eb20: mov r15, qword ptr [rbp - 0x50]
    r15 = v3912;

    // 0x14280eb24: mov rcx, r15
    rcx = v5607;

    // 0x14280eb2a: mov r14, qword ptr [rbp - 0x30]
    r14 = v3067;

    // 0x14280eb2e: and rax, r14
    rax = t104;

    // 0x14280eb31: mov rdx, r15
    rdx = v5607;

    // 0x14280eb3c: shr r14, 0x27
    r14 = t105;

    // 0x14280eb44: add r14, rdx
    r14 = v5636;

    // 0x14280eb57: mov rcx, r14
    rcx = v5651;

    // 0x14280eb62: add r14, rax
    r14 = v5668;

    // 0x14280eb7a: add rax, r14
    rax = v5714;

    // 0x14280eb7d: add rdx, rdx
    rdx = v5707;

    // 0x14280eb80: mov rsi, rax
    rsi = v5716;

    // 0x14280eb83: sub rax, rdx
    rax = v5716;

    // 0x14280eb89: mov rbx, r14
    rbx = v5689;

    // 0x14280ebaa: mov rdx, rsi
    rdx = v5767;

    // 0x14280ebd0: mov r12, rbx
    r12 = v5851;

    // 0x14280ebda: mov rax, r15
    rax = v5607;

    // 0x14280ebf5: mov r8, rax
    r8 = v5899;

    // 0x14280ebf8: mov rsi, rdx
    rsi = v5900;

    // 0x14280ec31: add rax, r8
    rax = v5904;

    // 0x14280ec43: add r15, r15
    r15 = v5968;

    // 0x14280ec50: lea rsi, [rax + r12]
    rsi = v5983;

    // 0x14280ec54: mov rcx, rsi
    rcx = v5985;

    // 0x14280ec57: sub rsi, r15
    rsi = v5985;

    // 0x14280ec5d: mov r15, rax
    r15 = v5950;

    // 0x14280ecb2: sub rbx, rdi
    rbx = v6132;

    // 0x14280ecba: sub rax, rdi
    rax = v6124;

    // 0x14280ecbd: sub rax, rbx
    rax = v6152;

    // 0x14280eccd: add rdi, r14
    rdi = v5916;

    // 0x14280ecd0: add rdi, rbx
    rdi = v6178;

    // 0x14280ece5: add rax, rcx
    rax = v6196;

    // 0x14280ecf2: mov r15, qword ptr [rbp - 0x60]
    r15 = v3871;

    // 0x14280ecf6: mov r8, r15
    r8 = v6218;

    // 0x14280ecf9: xor r8, rdx
    r8 = t106;

    // 0x14280ecfc: imul r8, rdx
    r8 = t107;

    // 0x14280ed00: mov rcx, r8
    rcx = v6229;

    // 0x14280ed03: shr rcx, 0x3c
    rcx = t108;

    // 0x14280ed07: mov r14, r8
    r14 = v6229;

    // 0x14280ed0a: shr r14, 0x20
    r14 = t109;

    // 0x14280ed0e: shr r14, cl
    r14 = t110;

    // 0x14280ed1b: mov rbx, r15
    rbx = v6218;

    // 0x14280ed1e: xor rbx, rdi
    rbx = t111;

    // 0x14280ed21: imul rbx, rdi
    rbx = t112;

    // 0x14280ed25: mov rcx, rbx
    rcx = v6269;

    // 0x14280ed28: shr rcx, 0x3c
    rcx = t113;

    // 0x14280ed2c: mov rsi, rbx
    rsi = v6269;

    // 0x14280ed2f: shr rsi, 0x20
    rsi = t114;

    // 0x14280ed33: shr rsi, cl
    rsi = t115;

    // 0x14280ed36: xor r14, r8
    r14 = t116;

    // 0x14280ed39: imul r14, rdx
    r14 = t117;

    // 0x14280ed3d: xor rsi, rbx
    rsi = t118;

    // 0x14280ed40: imul rsi, rdi
    rsi = t119;

    // 0x14280ed4e: mov r8, r15
    r8 = v6218;

    // 0x14280ed51: xor r8, rdi
    r8 = t120;

    // 0x14280ed54: imul r8, rdi
    r8 = t121;

    // 0x14280ed58: mov rcx, r8
    rcx = v6331;

    // 0x14280ed5b: shr rcx, 0x3c
    rcx = t122;

    // 0x14280ed5f: mov rdx, r8
    rdx = v6331;

    // 0x14280ed62: shr rdx, 0x20
    rdx = t123;

    // 0x14280ed66: shr rdx, cl
    rdx = t124;

    // 0x14280ed69: xor rdx, r8
    rdx = t125;

    // 0x14280ed6c: imul rdx, rdi
    rdx = t126;

    // 0x14280ed70: xor rdx, rsi
    rdx = t127;

    // 0x14280ed7d: mov r8, r15
    r8 = v6218;

    // 0x14280ed80: xor r8, rdi
    r8 = t128;

    // 0x14280ed83: imul r8, rdi
    r8 = t129;

    // 0x14280ed87: mov rcx, r8
    rcx = v6389;

    // 0x14280ed8a: shr rcx, 0x3c
    rcx = t130;

    // 0x14280ed8e: mov rbx, r8
    rbx = v6389;

    // 0x14280ed91: shr rbx, 0x20
    rbx = t131;

    // 0x14280ed95: shr rbx, cl
    rbx = t132;

    // 0x14280eda2: xor rcx, rdx
    rcx = t133;

    // 0x14280eda5: xor rbx, r8
    rbx = t134;

    // 0x14280eda8: imul rbx, rdi
    rbx = t135;

    // 0x14280edac: xor rbx, rsi
    rbx = t136;

    // 0x14280edb9: xor rdi, rbx
    rdi = t137;

    // 0x14280edbc: xor r14, rsi
    r14 = t138;

    // 0x14280edcd: add rdx, r14
    rdx = t139;

    // 0x14280edd2: or rdi, rcx
    rdi = t140;

    // 0x14280edd5: sete bl
    rbx = t141;

    // 0x14280ede2: mov r14, r15
    r14 = v6218;

    // 0x14280ede5: xor r14, rdi
    r14 = t142;

    // 0x14280ede8: imul r14, rdi
    r14 = t143;

    // 0x14280edec: mov rcx, r14
    rcx = v6509;

    // 0x14280edef: shr rcx, 0x3c
    rcx = t144;

    // 0x14280edf3: mov r8, r14
    r8 = v6509;

    // 0x14280edf6: shr r8, 0x20
    r8 = t145;

    // 0x14280edfa: shr r8, cl
    r8 = t146;

    // 0x14280ee07: mov r15, qword ptr [rbp - 0x48]
    r15 = v4391;

    // 0x14280ee0b: mov r10, qword ptr [rbp - 0x10]
    r10 = v5110;

    // 0x14280ee13: xor r8, r14
    r8 = t147;

    // 0x14280ee16: imul r8, rdi
    r8 = t148;

    // 0x14280ee1a: xor r8, rsi
    r8 = t149;

    // 0x14280ee2c: sete sil
    rsi = t150;

    // 0x14280ee30: mov r15, rsi
    r15 = v6590;

    // 0x14280ee3d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3951;

    // 0x14280ee44: mov r8, r14
    r8 = v6596;

    // 0x14280ee47: xor r8, rdi
    r8 = t151;

    // 0x14280ee4a: imul r8, rdi
    r8 = t152;

    // 0x14280ee4e: mov rcx, r8
    rcx = v6607;

    // 0x14280ee51: shr rcx, 0x3c
    rcx = t153;

    // 0x14280ee55: mov rsi, r8
    rsi = v6607;

    // 0x14280ee58: shr rsi, 0x20
    rsi = t154;

    // 0x14280ee5c: shr rsi, cl
    rsi = t155;

    // 0x14280ee5f: and r15d, ebx
    r15 = t156;

    // 0x14280ee66: xor rsi, r8
    rsi = t157;

    // 0x14280ee69: imul rsi, rdi
    rsi = t158;

    // 0x14280ee77: mov r8, r14
    r8 = v6596;

    // 0x14280ee7a: mov r12, r14
    r12 = v6596;

    // 0x14280ee7d: xor r8, rdi
    r8 = t159;

    // 0x14280ee80: imul r8, rdi
    r8 = t160;

    // 0x14280ee84: mov rcx, r8
    rcx = v6679;

    // 0x14280ee87: shr rcx, 0x3c
    rcx = t161;

    // 0x14280ee8b: mov r14, r8
    r14 = v6679;

    // 0x14280ee8e: shr r14, 0x20
    r14 = t162;

    // 0x14280ee92: shr r14, cl
    r14 = t163;

    // 0x14280ee95: xor r14, r8
    r14 = t164;

    // 0x14280ee98: imul r14, rdi
    r14 = t165;

    // 0x14280ee9c: xor r14, rsi
    r14 = t166;

    // 0x14280eea9: xor rbx, r14
    rbx = t167;

    // 0x14280eeb6: mov r8, r12
    r8 = v6670;

    // 0x14280eeb9: xor r8, rdi
    r8 = t168;

    // 0x14280eebc: imul r8, rdi
    r8 = t169;

    // 0x14280eec0: mov rcx, r8
    rcx = v6746;

    // 0x14280eec3: shr rcx, 0x3c
    rcx = t170;

    // 0x14280eec7: mov r14, r8
    r14 = v6746;

    // 0x14280eeca: shr r14, 0x20
    r14 = t171;

    // 0x14280eece: shr r14, cl
    r14 = t172;

    // 0x14280eed1: xor r14, r8
    r14 = t173;

    // 0x14280eed4: imul r14, rdi
    r14 = t174;

    // 0x14280eed8: xor r14, rsi
    r14 = t175;

    // 0x14280eee5: xor rcx, r14
    rcx = t176;

    // 0x14280eee8: imul rdx, r15
    rdx = t177;

    // 0x14280eeef: mov r15, qword ptr [rbp - 0x18]
    r15 = v2865;

    // 0x14280ef04: sub r8, rdx
    r8 = t178;

    // 0x14280ef0b: or rcx, rbx
    rcx = t179;

    // 0x14280ef18: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5187;

    // 0x14280ef31: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5348;

    // 0x14280ef50: sete dil
    rdi = t180;

    // 0x14280ef5e: mov r11, r12
    r11 = v6670;

    // 0x14280ef61: xor r11, r10
    r11 = t181;

    // 0x14280ef64: imul r11, r10
    r11 = t182;

    // 0x14280ef68: mov rcx, r11
    rcx = v6911;

    // 0x14280ef6b: shr rcx, 0x3c
    rcx = t183;

    // 0x14280ef6f: mov r14, r11
    r14 = v6911;

    // 0x14280ef72: shr r14, 0x20
    r14 = t184;

    // 0x14280ef76: shr r14, cl
    r14 = t185;

    // 0x14280ef87: xor r14, r11
    r14 = t186;

    // 0x14280ef8a: imul r14, r10
    r14 = t187;

    // 0x14280ef8e: mov r9, r15
    r9 = v6808;

    // 0x14280ef94: xor r14, rsi
    r14 = t188;

    // 0x14280efa9: sete cl
    rcx = t189;

    // 0x14280efb2: mov r10, rcx
    r10 = v6996;

    // 0x14280efc3: mov rdi, r12
    rdi = v6670;

    // 0x14280efc6: xor rdi, rax
    rdi = t190;

    // 0x14280efc9: imul rdi, rax
    rdi = t191;

    // 0x14280efcd: mov rcx, rdi
    rcx = v7027;

    // 0x14280efd0: shr rcx, 0x3c
    rcx = t192;

    // 0x14280efd4: mov r9, rdi
    r9 = v7027;

    // 0x14280efd7: shr r9, 0x20
    r9 = t193;

    // 0x14280efdb: shr r9, cl
    r9 = t194;

    // 0x14280efde: xor r9, rdi
    r9 = t195;

    // 0x14280efe1: imul r9, rax
    r9 = t196;

    // 0x14280efe5: xor r9, rsi
    r9 = t197;

    // 0x14280efe8: add r8, rdx
    r8 = v6802;

    // 0x14280efeb: sub r9, r8
    r9 = t198;

    // 0x14280eff8: add r12, r9
    r12 = t199;

    // 0x14280efff: add r12, r8
    r12 = v7074;

    // 0x14280f00c: mov r13, qword ptr [rbp - 0x50]
    r13 = v3912;

    // 0x14280f010: mov rsi, r13
    rsi = v7114;

    // 0x14280f013: xor rsi, rdx
    rsi = v7112;

    // 0x14280f01a: mov rcx, rsi
    rcx = v7125;

    // 0x14280f021: mov rax, rsi
    rax = v7125;

    // 0x14280f035: mov r8, r13
    r8 = v7114;

    // 0x14280f038: mov r10, r13
    r10 = v7114;

    // 0x14280f03b: xor r8, rdi
    r8 = v7154;

    // 0x14280f042: mov rcx, r8
    rcx = v7167;

    // 0x14280f049: mov r9, r8
    r9 = v7167;

    // 0x14280f07b: mov rdi, r13
    rdi = v7114;

    // 0x14280f07e: xor rdi, rsi
    rdi = v7234;

    // 0x14280f085: mov rcx, rdi
    rcx = v7245;

    // 0x14280f08c: mov r8, rdi
    r8 = v7245;

    // 0x14280f0ad: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5397;

    // 0x14280f0b3: mov r13, qword ptr [rbp - 0x58]
    r13 = v2796;

    // 0x14280f0ba: mov r9, r12
    r9 = v7104;

    // 0x14280f0bd: neg r9
    r9 = t200;

    // 0x14280f0ca: sub rbx, r12
    rbx = t201;

    // 0x14280f0ec: mov rdi, r10
    rdi = v7158;

    // 0x14280f0ef: mov r8, r10
    r8 = v7158;

    // 0x14280f0f2: xor r8, rsi
    r8 = v7367;

    // 0x14280f0f9: mov rcx, r8
    rcx = v7380;

    // 0x14280f100: mov r10, r8
    r10 = v7380;

    // 0x14280f12f: mov r8, rsi
    r8 = v7443;

    // 0x14280f140: mov rsi, rdi
    rsi = v7369;

    // 0x14280f143: xor rsi, rdx
    rsi = v7463;

    // 0x14280f14a: mov rcx, rsi
    rcx = v7474;

    // 0x14280f151: mov r15, rsi
    r15 = v7474;

    // 0x14280f165: mov rsi, r9
    rsi = v7316;

    // 0x14280f168: sub rsi, rbx
    rsi = v7521;

    // 0x14280f178: add rdi, rsi
    rdi = t202;

    // 0x14280f17f: add rbx, rdi
    rbx = v7549;

    // 0x14280f182: sub r9, rbx
    r9 = v7316;

    // 0x14280f18f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6870;

    // 0x14280f193: mov r14, rdx
    r14 = v7571;

    // 0x14280f196: xor r14, r8
    r14 = v7569;

    // 0x14280f19d: mov rcx, r14
    rcx = v7582;

    // 0x14280f1a4: mov r11, r14
    r11 = v7582;

    // 0x14280f1b8: add r10, r9
    r10 = t203;

    // 0x14280f1cc: mov r14, rdx
    r14 = v7571;

    // 0x14280f1cf: xor r14, r9
    r14 = v7632;

    // 0x14280f1d6: mov rcx, r14
    rcx = v7643;

    // 0x14280f1dd: mov r8, r14
    r8 = v7643;

    // 0x14280f208: mov rax, rdx
    rax = v7571;

    // 0x14280f20b: xor rax, r11
    rax = v7699;

    // 0x14280f212: mov rcx, rax
    rcx = v7710;

    // 0x14280f219: mov r14, rax
    r14 = v7710;

    // 0x14280f23d: mov r11, qword ptr [rbp - 0x20]
    r11 = v5256;

    // 0x14280f263: mov r11, rdx
    r11 = v7571;

    // 0x14280f266: xor r11, rax
    r11 = v7810;

    // 0x14280f26d: mov rcx, r11
    rcx = v7821;

    // 0x14280f274: mov r14, r11
    r14 = v7821;

    // 0x14280f29a: mov r14, rcx
    r14 = v7885;

    // 0x14280f2a7: mov r11, rdx
    r11 = v7571;

    // 0x14280f2aa: xor r11, rax
    r11 = v7889;

    // 0x14280f2b1: mov rcx, r11
    rcx = v7900;

    // 0x14280f2b8: mov rdx, r11
    rdx = v7900;

    // 0x14280f2de: add rsi, rdx
    rsi = t204;

    // 0x14280f2e1: sub rsi, rdi
    rsi = v7978;

    // 0x14280f2e4: sub rsi, r10
    rsi = v7986;

    // 0x14280f2f1: add rax, rsi
    rax = t205;

    // 0x14280f2f4: add r12, qword ptr [rbp - 0xc0]
    r12 = t206;

    // 0x14280f2fb: add r12, rbx
    r12 = v8012;

    // 0x14280f2fe: add r12, r10
    r12 = v8020;

    // 0x14280f30f: add r12, rcx
    r12 = t207;

    // 0x14280f312: add r12, rax
    r12 = v8042;

    // 0x14280f319: mov r9, r13
    r9 = v7305;

    // 0x14280f322: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6853;

    // 0x14280f329: mov rdx, r10
    rdx = v8080;

    // 0x14280f32f: mov r11, qword ptr [rbp - 8]
    r11 = v3845;

    // 0x14280f333: sub r11, rdx
    r11 = v8091;

    // 0x14280f336: mov rax, r11
    rax = v8093;

    // 0x14280f339: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6637;

    // 0x14280f33d: imul rax, rbx
    rax = t208;

    // 0x14280f341: add rdx, rax
    rdx = v8105;

    // 0x14280f344: mov r8, qword ptr [rbp - 0x70]
    r8 = v2792;

    // 0x14280f348: sub r8, rdx
    r8 = t209;

    // 0x14280f34b: mov rcx, r8
    rcx = v8119;

    // 0x14280f34e: mov r12, qword ptr [rbp - 0x30]
    r12 = v6810;

    // 0x14280f356: add rax, rcx
    rax = v8105;

    // 0x14280f359: sub r11, rax
    r11 = t210;

    // 0x14280f35c: mov rsi, r11
    rsi = v8143;

    // 0x14280f35f: mov r14, qword ptr [rbp - 0x48]
    r14 = v6996;

    // 0x14280f367: sub r8, rcx
    r8 = v8119;

    // 0x14280f36a: sub r8, rsi
    r8 = v8159;

    // 0x14280f36d: mov r13, qword ptr [rbp - 0x40]
    r13 = v7334;

    // 0x14280f375: lea rax, [rdx + rcx]
    rax = v8109;

    // 0x14280f37d: add rax, rdi
    rax = v8181;

    // 0x14280f380: sub r11, rdi
    r11 = v8143;

    // 0x14280f383: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3884;

    // 0x14280f38a: sub rdi, rdx
    rdi = t211;

    // 0x14280f39a: add rdi, rdx
    rdi = t212;

    // 0x14280f39d: sub rdi, rcx
    rdi = v8220;

    // 0x14280f3a0: sub rdi, rsi
    rdi = v8228;

    // 0x14280f3a3: sub rdi, r8
    rdi = v8236;

    // 0x14280f3a6: mov rcx, r11
    rcx = v8193;

    // 0x14280f3a9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7443;

    // 0x14280f3b1: sub rdi, rcx
    rdi = v8244;

    // 0x14280f3be: add rdx, rdi
    rdx = t213;

    // 0x14280f3c1: add rax, rcx
    rax = v8185;

    // 0x14280f3c4: sub r11, rcx
    r11 = v8193;

    // 0x14280f3c7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7777;

    // 0x14280f3cf: add rax, rdx
    rax = v8278;

    // 0x14280f3d2: mov rcx, r11
    rcx = v8286;

    // 0x14280f3d5: sub rcx, rdx
    rcx = v8308;

    // 0x14280f3d8: mov r11, qword ptr [rbp - 0x20]
    r11 = v7931;

    // 0x14280f3e0: add rcx, rax
    rcx = v8300;

    // 0x14280f3e7: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3858;

    // 0x14280f3ee: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3938;

    // 0x14280f3f5: sub r9, rcx
    r9 = t214;

    // 0x14280f3f8: or r13, r12
    r13 = v8129;

    // 0x14280f3fb: mov rax, r14
    rax = v8153;

    // 0x14280f3fe: or rax, rsi
    rax = v8254;

    // 0x14280f405: or r13, rbx
    r13 = v8103;

    // 0x14280f408: or r13, rax
    r13 = v8382;

    // 0x14280f40b: mov rax, r13
    rax = v8389;

    // 0x14280f40e: imul rax, r9
    rax = t215;

    // 0x14280f412: mov r12, r9
    r12 = v8347;

    // 0x14280f415: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2794;

    // 0x14280f41c: sub rdx, rcx
    rdx = t216;

    // 0x14280f41f: add rcx, rax
    rcx = t217;

    // 0x14280f422: sub rdx, rax
    rdx = t218;

    // 0x14280f425: sub r12, rax
    r12 = t219;

    // 0x14280f42c: mov r14, rdi
    r14 = v8294;

    // 0x14280f42f: add rcx, rdx
    rcx = v8414;

    // 0x14280f432: sub r12, rdx
    r12 = v8430;

    // 0x14280f439: add r12, rcx
    r12 = v8444;

    // 0x14280f43c: mov rax, r10
    rax = v8080;

    // 0x14280f448: mov rsi, r10
    rsi = v8080;

    // 0x14280f493: or r10, rbx
    r10 = v8592;

    // 0x14280f4bd: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x14280f4c4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8050;

    // 0x14280f4cb: mov rdx, qword ptr [rbp - 8]
    rdx = v8324;

    // 0x14280f4d3: seta dl
    rdx = t220;

    // 0x14280f4da: or dl, cl
    rdx = t220;

    // 0x14280f4f2: or r10, rax
    r10 = v8753;

    // 0x14280f4f5: or r13, r14
    r13 = v8389;

    // 0x14280f4f8: or r13, r11
    r13 = v8767;

    // 0x14280f4ff: mov rax, qword ptr [rbp - 0xf8]
    rax = v3899;

    // 0x14280f506: sub rax, r10
    rax = v8792;

    // 0x14280f509: imul rax, r13
    rax = t221;

    // 0x14280f50d: add rax, r10
    rax = v8802;

    // 0x14280f525: mov r9, qword ptr [rbp - 0x50]
    r9 = v3912;

    // 0x14280f53a: mov r11, qword ptr [rbp - 0x10]
    r11 = v6637;

    // 0x14280f53e: imul rcx, r11
    rcx = t222;

    // 0x14280f542: add rbx, rcx
    rbx = t223;

    // 0x14280f545: sub r9, rcx
    r9 = t224;

    // 0x14280f548: mov rdx, rax
    rdx = v8844;

    // 0x14280f54b: sub rdx, rbx
    rdx = t225;

    // 0x14280f54e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5851;

    // 0x14280f555: add rcx, rdx
    rcx = t226;

    // 0x14280f558: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6810;

    // 0x14280f560: sub r9, rcx
    r9 = v8862;

    // 0x14280f563: mov r8, rcx
    r8 = v8892;

    // 0x14280f566: add r9, rax
    r9 = t227;

    // 0x14280f569: add rdx, qword ptr [rbp - 0x80]
    rdx = t228;

    // 0x14280f56d: sub r15, qword ptr [rbp - 0x68]
    r15 = t229;

    // 0x14280f57b: add rsi, r15
    rsi = t230;

    // 0x14280f57e: mov rcx, r9
    rcx = v8906;

    // 0x14280f581: mov rax, qword ptr [rbp - 0x48]
    rax = v6996;

    // 0x14280f593: imul r10, r11
    r10 = t231;

    // 0x14280f5a1: add r11, r10
    r11 = t232;

    // 0x14280f5ac: sub r10, r11
    r10 = v8950;

    // 0x14280f5b9: add r15, r10
    r15 = t233;

    // 0x14280f5c0: mov rdi, r8
    rdi = v8904;

    // 0x14280f5c3: sub rdx, r8
    rdx = v8914;

    // 0x14280f5c6: sub rdx, rcx
    rdx = v9003;

    // 0x14280f5c9: mov r14, qword ptr [rbp - 0x40]
    r14 = v7334;

    // 0x14280f5d1: mov rax, qword ptr [rbp - 0x38]
    rax = v7443;

    // 0x14280f5d9: sub r10, r15
    r10 = v8979;

    // 0x14280f5e6: add r8, r10
    r8 = t234;

    // 0x14280f5ed: sub r10, r8
    r10 = v9031;

    // 0x14280f5fa: add r11, r10
    r11 = t235;

    // 0x14280f5fd: add r11, 0x59b49
    r11 = t236;

    // 0x14280f608: mov r12, qword ptr [rbp - 0x18]
    r12 = v7777;

    // 0x14280f60c: or rax, r12
    rax = v9083;

    // 0x14280f60f: mov r13, qword ptr [rbp - 0x20]
    r13 = v7931;

    // 0x14280f613: or rax, r13
    rax = v9092;

    // 0x14280f616: sub r9, rcx
    r9 = v8906;

    // 0x14280f619: sub r9, rdx
    r9 = v9101;

    // 0x14280f620: mov rax, rdi
    rax = v9001;

    // 0x14280f623: add rax, rbx
    rax = v8854;

    // 0x14280f626: add rax, rcx
    rax = v9123;

    // 0x14280f629: add rax, rdx
    rax = v9131;

    // 0x14280f62c: mov rcx, rax
    rcx = v9139;

    // 0x14280f639: add rax, rcx
    rax = t237;

    // 0x14280f63c: add rax, r9
    rax = v9151;

    // 0x14280f63f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x14280f657: mov r9, qword ptr [rbp - 0x58]
    r9 = v2796;

    // 0x14280f65e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3925;

    // 0x14280f665: sub rdx, rax
    rdx = t238;

    // 0x14280f672: add rcx, rdx
    rcx = t239;

    // 0x14280f680: or rdx, qword ptr [rbp - 0xc8]
    rdx = v2835;

    // 0x14280f687: or rdx, r14
    rdx = v9224;

    // 0x14280f68a: or rdx, r12
    rdx = v9231;

    // 0x14280f68d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8364;

    // 0x14280f691: or rdx, rdi
    rdx = v9238;

    // 0x14280f694: or rdx, r13
    rdx = v9247;

    // 0x14280f697: imul rdx, rcx
    rdx = v9203;

    // 0x14280f6a8: add rcx, rdx
    rcx = t240;

    // 0x14280f6ab: mov r12, rbx
    r12 = v9167;

    // 0x14280f6b5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3951;

    // 0x14280f6bc: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4259;

    // 0x14280f6c3: sub rax, rcx
    rax = v9296;

    // 0x14280f6c6: imul rax, qword ptr [rbp - 8]
    rax = t241;

    // 0x14280f6cb: add rax, rcx
    rax = v9308;

    // 0x14280f6d5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3964;

    // 0x14280f6dc: mov rax, rdx
    rax = v9331;

    // 0x14280f6df: and rdx, 0xffffffffffffff00
    rdx = t242;

    // 0x14280f6e6: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6870;

    // 0x14280f6ea: sub rdx, rbx
    rdx = v9335;

    // 0x14280f6ed: add rdx, qword ptr [rbp - 0x78]
    rdx = v9344;

    // 0x14280f6f1: sub rax, rbx
    rax = v9333;

    // 0x14280f6f4: mov rcx, rax
    rcx = v9360;

    // 0x14280f6f7: mov r9, qword ptr [rbp - 0x10]
    r9 = v6637;

    // 0x14280f6fb: imul rcx, r9
    rcx = t243;

    // 0x14280f6ff: sub rdx, rcx
    rdx = t244;

    // 0x14280f707: add rdx, rcx
    rdx = v9372;

    // 0x14280f70a: or rdi, r14
    rdi = v9019;

    // 0x14280f70d: add rbx, rdx
    rbx = v9388;

    // 0x14280f710: sub rax, rdx
    rax = t245;

    // 0x14280f717: add rbx, rdi
    rbx = v9403;

    // 0x14280f71a: add rdx, rdi
    rdx = v9388;

    // 0x14280f71d: sub rax, rdi
    rax = v9411;

    // 0x14280f720: neg rdx
    rdx = t246;

    // 0x14280f723: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7777;

    // 0x14280f72b: add rbx, rdx
    rbx = v9423;

    // 0x14280f72e: sub rax, rdx
    rax = v9439;

    // 0x14280f735: add rax, rbx
    rax = v9461;

    // 0x14280f740: add rsi, qword ptr [rbp - 0x68]
    rsi = v6454;

    // 0x14280f744: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7960;

    // 0x14280f74b: sub rcx, rsi
    rcx = t247;

    // 0x14280f758: add rax, rcx
    rax = t248;

    // 0x14280f75b: add rsi, qword ptr [rbp - 0xc0]
    rsi = t249;

    // 0x14280f76c: add rcx, rsi
    rcx = t250;

    // 0x14280f773: add rcx, rax
    rcx = v9538;

    // 0x14280f788: imul rax, r9
    rax = t251;

    // 0x14280f78c: sub r10, r11
    r10 = v9053;

    // 0x14280f799: add rcx, r10
    rcx = t252;

    // 0x14280f7a0: sub r10, rcx
    r10 = v9575;

    // 0x14280f7ad: add rdx, r10
    rdx = t253;

    // 0x14280f7b4: add rax, qword ptr [rbp - 0xb0]
    rax = t254;

    // 0x14280f7bb: add rax, qword ptr [rbp - 0x50]
    rax = v9619;

    // 0x14280f7bf: add rax, r15
    rax = v9627;

    // 0x14280f7c2: add rax, r8
    rax = v9635;

    // 0x14280f7c5: add rax, r11
    rax = v9643;

    // 0x14280f7c8: add rax, rcx
    rax = v9651;

    // 0x14280f7cb: add rax, rdx
    rax = v9659;

    // 0x14280f7d8: add rcx, rax
    rcx = t255;

    // 0x14280f7db: add rcx, qword ptr [rbp - 0x28]
    rcx = t256;

    // 0x14280f7e6: pop rbp
    rbp = v2057;

    // 0x14042bc28: mov rsp, r12
    rsp = v9283;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8701;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8464;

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
    r9 = v8806;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9159;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9275;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9312;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9481;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9725;

    // 0x14014ff7b: mov rax, rcx
    rax = v9719;

    // 0x14014ff88: mov r10, rsi
    r10 = v9853;

    // 0x14014ff8b: imul r10, r8
    r10 = t257;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9861;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t258;

    // 0x14014ff96: mov rcx, r10
    rcx = v9861;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t259;

    // 0x14014ff9d: shr rbx, cl
    rbx = t260;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9775;

    // 0x14014ffa3: xor rbx, r10
    rbx = t261;

    // 0x14014ffa6: imul rbx, r8
    rbx = t262;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t263;

    // 0x14014ffad: shl rax, 0x30
    rax = t264;

    // 0x14014ffb1: or rax, r9
    rax = t265;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t266;

    // 0x14014ffc9: neg rcx
    rcx = t267;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t268;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t269;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t270;

    // 0x14014fff8: imul rdx, rbx
    rdx = t271;

    // 0x140150003: sub r9, rdx
    r9 = t272;

    // 0x140150006: mov rdx, rax
    rdx = v9917;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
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
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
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
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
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
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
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

    // 0x1403cc48b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423d03fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423d040c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14280e2e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14280e300: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x4d;
    *(uint8_t*)0x7fff001fedde = 0xdf;
    *(uint8_t*)0x7fff001feddd = 0x57;
    *(uint8_t*)0x7fff001feddc = 0xcc;
    *(uint8_t*)0x7fff001feddb = 0xfb;
    *(uint8_t*)0x7fff001fedda = 0xb2;
    *(uint8_t*)0x7fff001fedd9 = 0x68;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x14280e31d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xedc7493b2684bf3b;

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
    *(bytes<0>*)<sym> = 0xedc7493b2684bf3c;

    // 0x14280e33c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x14280e347: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t357;
    *(uint8_t*)0x7fff001fed7e = t358;
    *(uint8_t*)0x7fff001fed7d = t359;
    *(uint8_t*)0x7fff001fed7c = t360;
    *(uint8_t*)0x7fff001fed7b = t361;
    *(uint8_t*)0x7fff001fed7a = t362;
    *(uint8_t*)0x7fff001fed79 = t363;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x14280e351: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t364;
    *(uint8_t*)0x7fff001fedee = t365;
    *(uint8_t*)0x7fff001feded = t366;
    *(uint8_t*)0x7fff001fedec = t367;
    *(uint8_t*)0x7fff001fedeb = t368;
    *(uint8_t*)0x7fff001fedea = t369;
    *(uint8_t*)0x7fff001fede9 = t370;
    *(uint64_t*)0x7fff001fede8 = v2891;

    // 0x14280e36f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t371;
    *(uint8_t*)0x7fff001feda6 = t372;
    *(uint8_t*)0x7fff001feda5 = t373;
    *(uint8_t*)0x7fff001feda4 = t374;
    *(uint8_t*)0x7fff001feda3 = t375;
    *(uint8_t*)0x7fff001feda2 = t376;
    *(uint8_t*)0x7fff001feda1 = t377;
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
    *(bytes<0>*)<sym> = t378;

    // 0x14280e3d7: and r9d, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x14280e3da: add r9d, r9d
    *(bytes<0>*)<sym> = t380;

    // 0x14280e3e0: sub r11d, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x14280e3e8: mov r9d, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x14280e3eb: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t383;
    *(uint8_t*)0x7fff001fee06 = t384;
    *(uint8_t*)0x7fff001fee05 = t385;
    *(uint8_t*)0x7fff001fee04 = t386;
    *(uint8_t*)0x7fff001fee03 = t387;
    *(uint8_t*)0x7fff001fee02 = t388;
    *(uint8_t*)0x7fff001fee01 = t389;
    *(uint64_t*)0x7fff001fee00 = v3067;

    // 0x14280e3ef: and r9d, edx
    *(bytes<0>*)<sym> = t390;

    // 0x14280e3f2: mov dword ptr [rbp - 0x28], r9d
    *(uint8_t*)0x7fff001fee0b = t391;
    *(uint8_t*)0x7fff001fee0a = t392;
    *(uint8_t*)0x7fff001fee09 = t393;
    *(uint32_t*)0x7fff001fee08 = v3120;

    // 0x14280e408: and r8d, edx
    *(bytes<0>*)<sym> = t394;

    // 0x14280e40e: and r13d, edx
    *(bytes<0>*)<sym> = t395;

    // 0x14280e417: add r11d, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x14280e41a: and r11d, edx
    *(bytes<0>*)<sym> = t397;

    // 0x14280e424: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v3197;

    // 0x14280e428: mov r15d, r9d
    *(bytes<0>*)<sym> = t405;

    // 0x14280e42b: and r15d, edx
    *(bytes<0>*)<sym> = t406;

    // 0x14280e42e: mov dword ptr [rbp - 0x68], r15d
    *(uint8_t*)0x7fff001fedcb = t407;
    *(uint8_t*)0x7fff001fedca = t408;
    *(uint8_t*)0x7fff001fedc9 = t409;
    *(uint32_t*)0x7fff001fedc8 = v3218;

    // 0x14280e435: cmp ebx, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x14280e43f: cmp r13d, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x14280e44e: cmp r11d, edx
    *(bytes<0>*)<sym> = t412;

    // 0x14280e489: cmp qword ptr [rbp - 8], r10
    *(bytes<0>*)<sym> = 0xffffc20e00000000;

    // 0x14280e490: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xffffe00000000000;

    // 0x14280e4b3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t413;
    *(uint8_t*)0x7fff001fee16 = t414;
    *(uint8_t*)0x7fff001fee15 = t415;
    *(uint8_t*)0x7fff001fee14 = t416;
    *(uint8_t*)0x7fff001fee13 = t417;
    *(uint8_t*)0x7fff001fee12 = t418;
    *(uint8_t*)0x7fff001fee11 = t419;
    *(uint64_t*)0x7fff001fee10 = v3438;

    // 0x14280e4b7: and ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x14280e4b9: add ecx, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x14280e4c0: lea r8d, [r14 + rdx]
    *(bytes<0>*)<sym> = t422;

    // 0x14280e4c7: sub r10d, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x14280e4ca: add r10d, r12d
    *(bytes<0>*)<sym> = t424;

    // 0x14280e4d0: add r10d, r13d
    *(bytes<0>*)<sym> = t425;

    // 0x14280e4d8: lea edi, [r10 + rdx]
    *(bytes<0>*)<sym> = t426;

    // 0x14280e4ef: and r15d, edi
    *(bytes<0>*)<sym> = t427;

    // 0x14280e4f2: mov dword ptr [rbp - 8], r15d
    *(uint8_t*)0x7fff001fee2b = t428;
    *(uint8_t*)0x7fff001fee2a = t429;
    *(uint8_t*)0x7fff001fee29 = t430;
    *(uint32_t*)0x7fff001fee28 = v3541;

    // 0x14280e4f6: and esi, edi
    *(bytes<0>*)<sym> = t431;

    // 0x14280e508: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t432;
    *(uint8_t*)0x7fff001fedfe = t433;
    *(uint8_t*)0x7fff001fedfd = t434;
    *(uint8_t*)0x7fff001fedfc = t435;
    *(uint8_t*)0x7fff001fedfb = t436;
    *(uint8_t*)0x7fff001fedfa = t437;
    *(uint8_t*)0x7fff001fedf9 = t438;
    *(uint64_t*)0x7fff001fedf8 = v3582;

    // 0x14280e50f: and eax, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x14280e511: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t440;

    // 0x14280e51b: add r12d, r8d
    *(bytes<0>*)<sym> = t441;

    // 0x14280e526: and r12d, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x14280e529: cmp edx, r12d
    *(bytes<0>*)<sym> = t443;

    // 0x14280e537: cmp esi, edx
    *(bytes<0>*)<sym> = t444;

    // 0x14280e53c: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t445;

    // 0x14280e54d: cmp dword ptr [rbp - 8], r12d
    *(bytes<0>*)<sym> = t446;

    // 0x14280e554: neg ecx
    *(bytes<0>*)<sym> = t447;

    // 0x14280e556: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t448;

    // 0x14280e56c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t449;
    *(uint8_t*)0x7fff001fedf6 = t450;
    *(uint8_t*)0x7fff001fedf5 = t451;
    *(uint8_t*)0x7fff001fedf4 = t452;
    *(uint8_t*)0x7fff001fedf3 = t453;
    *(uint8_t*)0x7fff001fedf2 = t454;
    *(uint8_t*)0x7fff001fedf1 = t455;
    *(uint64_t*)0x7fff001fedf0 = v3752;

    // 0x14280e57c: movzx eax, dil
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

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
    *(uint8_t*)0x7fff001fee2f = t458;
    *(uint8_t*)0x7fff001fee2e = t459;
    *(uint8_t*)0x7fff001fee2d = t460;
    *(uint8_t*)0x7fff001fee2c = t461;
    *(uint8_t*)0x7fff001fee2b = t462;
    *(uint8_t*)0x7fff001fee2a = t463;
    *(uint8_t*)0x7fff001fee29 = t464;
    *(uint64_t*)0x7fff001fee28 = v3845;

    // 0x14280e5b1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t465;
    *(uint8_t*)0x7fff001fed46 = t466;
    *(uint8_t*)0x7fff001fed45 = t467;
    *(uint8_t*)0x7fff001fed44 = t468;
    *(uint8_t*)0x7fff001fed43 = t469;
    *(uint8_t*)0x7fff001fed42 = t470;
    *(uint8_t*)0x7fff001fed41 = t471;
    *(uint64_t*)0x7fff001fed40 = v3858;

    // 0x14280e5bf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t472;
    *(uint8_t*)0x7fff001fedd6 = t473;
    *(uint8_t*)0x7fff001fedd5 = t474;
    *(uint8_t*)0x7fff001fedd4 = t475;
    *(uint8_t*)0x7fff001fedd3 = t476;
    *(uint8_t*)0x7fff001fedd2 = t477;
    *(uint8_t*)0x7fff001fedd1 = t478;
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
    *(uint8_t*)0x7fff001fed3f = t479;
    *(uint8_t*)0x7fff001fed3e = t480;
    *(uint8_t*)0x7fff001fed3d = t481;
    *(uint8_t*)0x7fff001fed3c = t482;
    *(uint8_t*)0x7fff001fed3b = t483;
    *(uint8_t*)0x7fff001fed3a = t484;
    *(uint8_t*)0x7fff001fed39 = t485;
    *(uint64_t*)0x7fff001fed38 = v3899;

    // 0x14280e5ed: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3912;

    // 0x14280e5f8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t486;
    *(uint8_t*)0x7fff001fed36 = t487;
    *(uint8_t*)0x7fff001fed35 = t488;
    *(uint8_t*)0x7fff001fed34 = t489;
    *(uint8_t*)0x7fff001fed33 = t490;
    *(uint8_t*)0x7fff001fed32 = t491;
    *(uint8_t*)0x7fff001fed31 = t492;
    *(uint64_t*)0x7fff001fed30 = v3925;

    // 0x14280e606: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t493;
    *(uint8_t*)0x7fff001fed4e = t494;
    *(uint8_t*)0x7fff001fed4d = t495;
    *(uint8_t*)0x7fff001fed4c = t496;
    *(uint8_t*)0x7fff001fed4b = t497;
    *(uint8_t*)0x7fff001fed4a = t498;
    *(uint8_t*)0x7fff001fed49 = t499;
    *(uint64_t*)0x7fff001fed48 = v3938;

    // 0x14280e614: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t500;
    *(uint8_t*)0x7fff001fed96 = t501;
    *(uint8_t*)0x7fff001fed95 = t502;
    *(uint8_t*)0x7fff001fed94 = t503;
    *(uint8_t*)0x7fff001fed93 = t504;
    *(uint8_t*)0x7fff001fed92 = t505;
    *(uint8_t*)0x7fff001fed91 = t506;
    *(uint64_t*)0x7fff001fed90 = v3951;

    // 0x14280e622: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t507;
    *(uint8_t*)0x7fff001fed2e = t508;
    *(uint8_t*)0x7fff001fed2d = t509;
    *(uint8_t*)0x7fff001fed2c = t510;
    *(uint8_t*)0x7fff001fed2b = t511;
    *(uint8_t*)0x7fff001fed2a = t512;
    *(uint8_t*)0x7fff001fed29 = t513;
    *(uint64_t*)0x7fff001fed28 = v3964;

    // 0x14280e63a: mov qword ptr [rax + rcx], r11
    *(uint8_t*)0x17 = t514;
    *(uint8_t*)0x16 = t515;
    *(uint8_t*)0x15 = t516;
    *(uint8_t*)0x14 = t517;
    *(uint8_t*)0x13 = t518;
    *(uint8_t*)0x12 = t519;
    *(uint8_t*)0x11 = t520;
    *(uint64_t*)0x10 = v3823;

    // 0x14280e68d: mov byte ptr [rdx + rsi], bl
    *(uint8_t*)0x38 = 0x0;

    // 0x14280e6d3: mov dword ptr [rdi + rdx], esi
    *(uint8_t*)0x65 = 0x83;
    *(uint8_t*)0x64 = 0xaf;
    *(uint8_t*)0x63 = 0x83;
    *(uint8_t*)0x62 = 0xaf;
    *(uint32_t*)0x62 = 0x83af83af;

    // 0x14280e713: mov byte ptr [rsi + rdx], bl
    *(uint8_t*)0x90 = 0x1;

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
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4259;

    // 0x14280e788: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v4335;

    // 0x14280e7b6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t521;
    *(uint8_t*)0x7fff001fedee = t522;
    *(uint8_t*)0x7fff001feded = t523;
    *(uint8_t*)0x7fff001fedec = t524;
    *(uint8_t*)0x7fff001fedeb = t525;
    *(uint8_t*)0x7fff001fedea = t526;
    *(uint8_t*)0x7fff001fede9 = t527;
    *(uint64_t*)0x7fff001fede8 = v4391;

    // 0x14280e7f2: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4463;

    // 0x14280e80f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4505;

    // 0x14280e817: lea r15d, [rdi + rsi]
    *(bytes<0>*)<sym> = t528;

    // 0x14280e82a: and ebx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x14280e82f: and edi, esi
    *(bytes<0>*)<sym> = t529;

    // 0x14280e837: add r15d, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x14280e83a: and r15d, esi
    *(bytes<0>*)<sym> = t531;

    // 0x14280e840: cmp dword ptr [rbp - 0x28], ebx
    *(bytes<0>*)<sym> = t532;

    // 0x14280e84b: add r12d, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x14280e851: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280e85f: cmp r15d, r13d
    *(bytes<0>*)<sym> = t534;

    // 0x14280e89c: cmp qword ptr [rbp - 0x80], r14
    *(bytes<0>*)<sym> = v4463;

    // 0x14280e8a3: cmp r9, r14
    *(bytes<0>*)<sym> = v4729;

    // 0x14280e8ca: add esi, edi
    *(bytes<0>*)<sym> = t535;

    // 0x14280e8d2: lea ecx, [rsi + r13]
    *(bytes<0>*)<sym> = t536;

    // 0x14280e8ed: and r9d, r10d
    *(bytes<0>*)<sym> = t537;

    // 0x14280e8f0: and ebx, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x14280e8f9: and r12d, r10d
    *(bytes<0>*)<sym> = t537;

    // 0x14280e8fc: cmp dword ptr [rbp - 0x68], r12d
    *(bytes<0>*)<sym> = t539;

    // 0x14280e904: add eax, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14280e907: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t541;

    // 0x14280e915: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t542;

    // 0x14280e921: cmp ebx, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x14280e92a: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280e936: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280e955: movzx eax, cl
    *(bytes<0>*)<sym> = t544;
    *(bytes<0>*)<sym> = t545;

    // 0x14280e96c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t546;
    *(uint8_t*)0x7fff001fee26 = t547;
    *(uint8_t*)0x7fff001fee25 = t548;
    *(uint8_t*)0x7fff001fee24 = t549;
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
    *(uint64_t*)0x7fff001fee20 = v5110;

    // 0x14280e9b6: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5187;

    // 0x14280e9e7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7dc5890f9bfd39aa;

    // 0x14280ea30: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5256;

    // 0x14280ea37: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5348;

    // 0x14280ea58: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb357ee61646e1f36;

    // 0x14280ea86: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5397;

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
    *(uint64_t*)0x7fff001feda8 = v5851;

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
    *(uint64_t*)0x7fff001fedb0 = v6097;

    // 0x14280edbf: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t553;
    *(uint8_t*)0x7fff001fedce = t554;
    *(uint8_t*)0x7fff001fedcd = t555;
    *(uint8_t*)0x7fff001fedcc = t556;
    *(uint8_t*)0x7fff001fedcb = t557;
    *(uint8_t*)0x7fff001fedca = t558;
    *(uint8_t*)0x7fff001fedc9 = t559;
    *(uint64_t*)0x7fff001fedc8 = v6454;

    // 0x14280ee0f: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x27 = t560;
    *(uint8_t*)0x26 = t561;
    *(uint8_t*)0x25 = t562;
    *(uint8_t*)0x24 = t563;
    *(uint8_t*)0x23 = t564;
    *(uint8_t*)0x22 = t565;
    *(uint8_t*)0x21 = t566;
    *(uint64_t*)0x20 = v6542;

    // 0x14280ee29: cmp r8, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x14280ee5f: and r15d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x14280ee62: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
    *(uint64_t*)0x7fff001fee20 = v6637;

    // 0x14280eef6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6810;

    // 0x14280ef20: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6853;

    // 0x14280ef39: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6870;

    // 0x14280ef4c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6885;

    // 0x14280ef83: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6208;

    // 0x14280efa1: cmp r14, rax
    *(bytes<0>*)<sym> = t576;

    // 0x14280efb5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6996;

    // 0x14280f0d1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7334;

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
    *(uint64_t*)0x7fff001fedf8 = v7443;

    // 0x14280f247: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7777;

    // 0x14280f294: cmp r14, rax
    *(bytes<0>*)<sym> = 0x254b026af4125468;

    // 0x14280f2c9: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7931;

    // 0x14280f2d7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x1e;
    *(uint8_t*)0x7fff001fed56 = 0x13;
    *(uint8_t*)0x7fff001fed55 = 0xb5;
    *(uint8_t*)0x7fff001fed54 = 0x30;
    *(uint8_t*)0x7fff001fed53 = 0xeb;
    *(uint8_t*)0x7fff001fed52 = 0xd4;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v7960;

    // 0x14280f315: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t577;
    *(uint8_t*)0x7fff001fee0e = t578;
    *(uint8_t*)0x7fff001fee0d = t579;
    *(uint8_t*)0x7fff001fee0c = t580;
    *(uint8_t*)0x7fff001fee0b = t581;
    *(uint8_t*)0x7fff001fee0a = t582;
    *(uint8_t*)0x7fff001fee09 = t583;
    *(uint64_t*)0x7fff001fee08 = v8050;

    // 0x14280f3e3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t584;
    *(uint8_t*)0x7fff001fee2e = t585;
    *(uint8_t*)0x7fff001fee2d = t586;
    *(uint8_t*)0x7fff001fee2c = t587;
    *(uint8_t*)0x7fff001fee2b = t588;
    *(uint8_t*)0x7fff001fee2a = t589;
    *(uint8_t*)0x7fff001fee29 = t590;
    *(uint64_t*)0x7fff001fee28 = v8324;

    // 0x14280f401: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8364;

    // 0x14280f463: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280f470: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x14280f496: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280f49c: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280f4af: test edx, 0x1ff80001
    *(bytes<0>*)<sym> = 0x1ff80001;

    // 0x14280f4ba: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x14280f4c8: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t591;
    *(uint8_t*)0x7fff001fee46 = t592;
    *(uint8_t*)0x7fff001fee45 = t593;
    *(uint8_t*)0x7fff001fee44 = t594;
    *(uint8_t*)0x7fff001fee43 = t595;
    *(uint8_t*)0x7fff001fee42 = t596;
    *(uint8_t*)0x7fff001fee41 = t597;
    *(uint64_t*)0x7fff001fee40 = v8688;

    // 0x14280f4cf: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t598;
    *(uint8_t*)0x7fff001fee4e = t599;
    *(uint8_t*)0x7fff001fee4d = t600;
    *(uint8_t*)0x7fff001fee4c = t601;
    *(uint8_t*)0x7fff001fee4b = t602;
    *(uint8_t*)0x7fff001fee4a = t603;
    *(uint8_t*)0x7fff001fee49 = t604;
    *(uint64_t*)0x7fff001fee48 = v8701;

    // 0x14280f4d6: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t605;
    *(uint8_t*)0x7fff001fee76 = t606;
    *(uint8_t*)0x7fff001fee75 = t607;
    *(uint8_t*)0x7fff001fee74 = t608;
    *(uint8_t*)0x7fff001fee73 = t609;
    *(uint8_t*)0x7fff001fee72 = t610;
    *(uint8_t*)0x7fff001fee71 = t611;
    *(uint64_t*)0x7fff001fee70 = v8464;

    // 0x14280f4fb: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t612;
    *(uint8_t*)0x7fff001fee2e = t613;
    *(uint8_t*)0x7fff001fee2d = t614;
    *(uint8_t*)0x7fff001fee2c = t615;
    *(uint8_t*)0x7fff001fee2b = t573;
    *(uint8_t*)0x7fff001fee2a = t574;
    *(uint8_t*)0x7fff001fee29 = t575;
    *(uint64_t*)0x7fff001fee28 = v8774;

    // 0x14280f510: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t616;
    *(uint8_t*)0x7fff001fef2e = t617;
    *(uint8_t*)0x7fff001fef2d = t618;
    *(uint8_t*)0x7fff001fef2c = t619;
    *(uint8_t*)0x7fff001fef2b = t620;
    *(uint8_t*)0x7fff001fef2a = t621;
    *(uint8_t*)0x7fff001fef29 = t622;
    *(uint64_t*)0x7fff001fef28 = v8806;

    // 0x14280f5a8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8964;

    // 0x14280f646: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t623;
    *(uint8_t*)0x7fff001fef36 = t624;
    *(uint8_t*)0x7fff001fef35 = t625;
    *(uint8_t*)0x7fff001fef34 = t626;
    *(uint8_t*)0x7fff001fef33 = t627;
    *(uint8_t*)0x7fff001fef32 = t628;
    *(uint8_t*)0x7fff001fef31 = t629;
    *(uint64_t*)0x7fff001fef30 = v9159;

    // 0x14280f6ae: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t630;
    *(uint8_t*)0x7fff001fef46 = t631;
    *(uint8_t*)0x7fff001fef45 = t632;
    *(uint8_t*)0x7fff001fef44 = t633;
    *(uint8_t*)0x7fff001fef43 = t634;
    *(uint8_t*)0x7fff001fef42 = t635;
    *(uint8_t*)0x7fff001fef41 = t636;
    *(uint64_t*)0x7fff001fef40 = v9275;

    // 0x14280f6ce: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t637;
    *(uint8_t*)0x7fff001fef9e = t638;
    *(uint8_t*)0x7fff001fef9d = t639;
    *(uint8_t*)0x7fff001fef9c = t640;
    *(uint8_t*)0x7fff001fef9b = t641;
    *(uint8_t*)0x7fff001fef9a = t642;
    *(uint8_t*)0x7fff001fef99 = t643;
    *(uint64_t*)0x7fff001fef98 = v9312;

    // 0x14280f738: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v9481;

    // 0x14280f776: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t651;
    *(uint8_t*)0x7fff001fefde = t652;
    *(uint8_t*)0x7fff001fefdd = t653;
    *(uint8_t*)0x7fff001fefdc = t654;
    *(uint8_t*)0x7fff001fefdb = t655;
    *(uint8_t*)0x7fff001fefda = t656;
    *(uint8_t*)0x7fff001fefd9 = t657;
    *(uint64_t*)0x7fff001fefd8 = v9550;

    // 0x14042bc2b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14042bc30;

    // 0x14042bc38: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x14042bc3c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t658;
    *(uint8_t*)0x7fff001feff6 = t659;
    *(uint8_t*)0x7fff001feff5 = t660;
    *(uint8_t*)0x7fff001feff4 = t661;
    *(uint8_t*)0x7fff001feff3 = t662;
    *(uint8_t*)0x7fff001feff2 = t663;
    *(uint8_t*)0x7fff001feff1 = t664;
    *(uint64_t*)0x7fff001feff0 = v9731;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t665;
    *(uint8_t*)0x7fff001fefee = t666;
    *(uint8_t*)0x7fff001fefed = t667;
    *(uint8_t*)0x7fff001fefec = t668;
    *(uint8_t*)0x7fff001fefeb = t669;
    *(uint8_t*)0x7fff001fefea = t670;
    *(uint8_t*)0x7fff001fefe9 = t671;
    *(uint64_t*)0x7fff001fefe8 = v9739;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t672;
    *(uint8_t*)0x7fff001fefe6 = t673;
    *(uint8_t*)0x7fff001fefe5 = t674;
    *(uint8_t*)0x7fff001fefe4 = t675;
    *(uint8_t*)0x7fff001fefe3 = t676;
    *(uint8_t*)0x7fff001fefe2 = t677;
    *(uint8_t*)0x7fff001fefe1 = t678;
    *(uint64_t*)0x7fff001fefe0 = v9771;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v9769;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;
```
