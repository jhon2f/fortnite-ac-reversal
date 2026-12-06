# Devirtualized pseudocode — chain driver_14041630e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041630e` |
| seed | `0x4a3dd895b5ebc8f4` |
| insns_emulated | `3446` |
| expected_insns | `1169` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25398` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1092 |
| raw mem_writes | 5720 |
| stmts after lifting | 2466 |
| constant-only writes before fold | 1291 |
| constant-only writes after fold  | 1291 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 660 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.05 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d2539a
```

## CSE common sub-expressions

```
    t1 = (v3478 - v3239)
    t2 = (v3510 + v3239)
    t3 = (v3643 ^ v3641)
    t4 = (v3645 * v3641)
    t5 = (v3656 >> 0x3c)
    t6 = (v3665 >> 0x20)
    t7 = (v3667 >> (zext<64>(extract<7:0>(v3658)) & 0x3f))
    t8 = (v3683 ^ v3681)
    t9 = (v3685 * v3681)
   t10 = (v3696 >> 0x3c)
   t11 = (v3705 >> 0x20)
   t12 = (v3707 >> (zext<64>(extract<7:0>(v3698)) & 0x3f))
   t13 = (v3674 ^ v3652)
   t14 = (v3721 * v3641)
   t15 = (v3714 ^ v3692)
   t16 = (v3732 * v3681)
   t17 = (v3739 ^ v3728)
   t18 = (v3750 ^ v3743)
   t19 = (v3774 ^ v3772)
   t20 = (v3776 * v3772)
   t21 = (v3787 >> 0x3c)
   t22 = (v3796 >> 0x20)
   t23 = (v3798 >> (zext<64>(extract<7:0>(v3789)) & 0x3f))
   t24 = (v3805 ^ v3783)
   t25 = (v3812 * v3772)
   t26 = (v3819 ^ v3728)
   t27 = (v3830 ^ v3823)
   t28 = (v3852 ^ v3850)
   t29 = (v3867 * v3850)
   t30 = (v3878 >> 0x3c)
   t31 = (v3887 >> 0x20)
   t32 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t33 = (v3896 ^ v3874)
   t34 = (v3903 * v3850)
   t35 = (v3910 ^ v3728)
   t36 = (v3921 ^ v3914)
   t37 = (v3832 | v3759)
   t38 = (v3983 | v3930)
   t39 = concat(0x0, ((v4002 == 1) ? 0x1 : 0x0))
   t40 = (v4008 ^ v4006)
   t41 = (v4010 * v4006)
   t42 = (v4021 >> 0x3c)
   t43 = (v4030 >> 0x20)
   t44 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t45 = (v4039 ^ v4017)
   t46 = (v4046 * v4006)
   t47 = (v4053 ^ v3728)
   t48 = (v4057 - v4064)
   t49 = (v4080 + v4072)
   t50 = zext<?>(v4090)
   t51 = (v4082 * v4091)
   t52 = (v4151 + v4064)
   t53 = (v4425 - v4163)
   t54 = (v4530 - v4163)
   t55 = (v4548 - v4452)
   t56 = (v4575 + v4567)
   t57 = (v4618 + v4163)
   t58 = (v4647 + v4626)
   t59 = (v6267 ^ v6263)
   t60 = (v6269 * v6263)
   t61 = (v6280 >> 0x3c)
   t62 = (v6289 >> 0x20)
   t63 = (v6291 >> (zext<64>(extract<7:0>(v6282)) & 0x3f))
   t64 = (v6305 - v4626)
   t65 = (v6298 ^ v6276)
   t66 = (v6315 * v6263)
   t67 = (v6328 ^ v6326)
   t68 = (v6330 * v6326)
   t69 = (v6341 >> 0x3c)
   t70 = (v6350 >> 0x20)
   t71 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
   t72 = (v6359 ^ v6337)
   t73 = (v6366 * v6326)
   t74 = (v6373 ^ v6322)
   t75 = (v6386 ^ v6384)
   t76 = (v6390 * v6384)
   t77 = (v6401 >> 0x3c)
   t78 = (v6410 >> 0x20)
   t79 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
   t80 = (v6426 ^ v6377)
   t81 = (v6419 ^ v6397)
   t82 = (v6435 * v6384)
   t83 = (v6442 ^ v6322)
   t84 = (v6453 ^ v6446)
   t85 = (v6455 | v6428)
   t86 = concat(extract<63:8>(v6501), ((v6506 == 1) ? 0x1 : 0x0))
   t87 = concat(extract<63:8>(v6501), 0x0)
   t88 = (v6519 ^ v6517)
   t89 = (v6521 * v6517)
   t90 = (v6532 >> 0x3c)
   t91 = (v6541 >> 0x20)
   t92 = (v6543 >> (zext<64>(extract<7:0>(v6534)) & 0x3f))
   t93 = (v6550 ^ v6528)
   t94 = (v6557 * v6517)
   t95 = (v6564 ^ v6322)
   t96 = concat(0x0, ((v6583 == 1) ? 0x1 : 0x0))
   t97 = (v6600 ^ v6598)
   t98 = (v6602 * v6598)
   t99 = (v6613 >> 0x3c)
  t100 = (v6622 >> 0x20)
  t101 = (v6624 >> (zext<64>(extract<7:0>(v6615)) & 0x3f))
  t102 = (v6631 ^ v6609)
  t103 = (v6638 * v6598)
  t104 = (v6645 ^ v6322)
  t105 = (v6649 - v4163)
  t106 = (v6656 - v4452)
  t107 = (v6688 + v6680)
  t108 = (v6706 + v6698)
  t109 = (v6837 - v6829)
  t110 = (v6847 * v6849)
  t111 = (v6855 - v6829)
  t112 = (v6857 - v6851)
  t113 = (v6851 + v6875)
  t114 = (v6839 - v6879)
  t115 = (v6879 + v6829)
  t116 = (v6901 - v6851)
  t117 = (v6909 - v6875)
  t118 = (v6998 - v6897)
  t119 = (v7014 - v7008)
  t120 = (v7008 + v6897)
  t121 = (v7038 - v7030)
  t122 = (v7048 * v6849)
  t123 = (v7030 + v7050)
  t124 = (v7022 - v7050)
  t125 = (v7040 - v7050)
  t126 = (v7054 + v7078)
  t127 = (v7070 - v7078)
  t128 = (v7152 | v3832)
  t129 = concat(extract<63:8>(v7050), 0x0)
  t130 = (v7188 - v7190)
  t131 = (v7154 | v3752)
  t132 = concat(extract<63:8>(v7200), ((v7205 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v7200), (((v7205 == 0) ? 0x1 : 0x0) & 0x68))
  t134 = concat(extract<63:8>(v7050), 0x1)
  t135 = zext<?>(v7251)
  t136 = zext<?>(v7254)
  t137 = (v7262 * v7192)
  t138 = (v7269 + v7190)
  t139 = (v7292 | v7294)
  t140 = (v7294 + v5844)
  t141 = (v7303 - v7296)
  t142 = (v7305 & v7317)
  t143 = (v7333 >> 0x28)
  t144 = zext<?>(v7351)
  t145 = zext<?>(v7367)
  t146 = (v7307 & v7317)
  t147 = zext<?>(v7391)
  t148 = (v7392 << 0x28)
  t149 = (v7400 | v7376)
  t150 = zext<?>(v7429)
  t151 = zext<?>(v7437)
  t152 = zext<?>(v7442)
  t153 = zext<?>(v7462)
  t154 = zext<?>(v7470)
  t155 = (v7496 >> 0x15)
  t156 = zext<?>(v7505)
  t157 = zext<?>(v7508)
  t158 = concat(0x0, (((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, (((~(v7542) & ~(v7546)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7557)
  t161 = zext<?>(v7568)
  t162 = zext<?>(v7577)
  t163 = (v7578 << 0x15)
  t164 = (v7471 | v7588)
  t165 = zext<?>(v7602)
  t166 = zext<?>(v7610)
  t167 = (v7620 >> 0x2a)
  t168 = zext<?>(v7652)
  t169 = zext<?>(v7655)
  t170 = concat(0x0, (((~(v7672) & ~(v7676)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7687)
  t172 = concat(0x0, ((v7708 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7712)
  t174 = zext<?>(v7715)
  t175 = zext<?>(v7723)
  t176 = concat(0x0, (((~(v7740) & ~(v7744)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7748)
  t178 = zext<?>(v7751)
  t179 = zext<?>(v7760)
  t180 = concat(0x0, ((v7781 == 1) ? 0x1 : 0x0))
  t181 = (v7785 & v7595)
  t182 = zext<?>(v7794)
  t183 = zext<?>(v7797)
  t184 = zext<?>(v7805)
  t185 = zext<?>(v7813)
  t186 = zext<?>(v7824)
  t187 = zext<?>(v7832)
  t188 = zext<?>(v7841)
  t189 = zext<?>(v7850)
  t190 = (v7842 << 0x2a)
  t191 = (v7787 | v7858)
  t192 = (v7294 >> 0x3f)
  t193 = zext<?>(v7888)
  t194 = concat(extract<63:8>(v7889), extract<7:0>(v7881))
  t195 = concat(extract<63:8>(v7898), (extract<7:0>(v7898) ^ extract<7:0>(v7881)))
  t196 = concat(extract<63:8>(v7889), (((~(v7914) & ~(v7918)) == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, (((v7708 == 1) ? 0x1 : 0x0) & v7684))
  t198 = concat(0x0, ((((~(v7672) & ~(v7676)) == 1) ? 0x1 : 0x0) | (((v7708 == 1) ? 0x1 : 0x0) & v7684)))
  t199 = zext<?>(v7936)
  t200 = concat(0x0, ((v7950 == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, (((v7950 == 1) ? 0x1 : 0x0) & ((((~(v7672) & ~(v7676)) == 1) ? 0x1 : 0x0) | (((v7708 == 1) ? 0x1 : 0x0) & v7684))))
  t202 = concat(0x0, ((((v7950 == 1) ? 0x1 : 0x0) & ((((~(v7672) & ~(v7676)) == 1) ? 0x1 : 0x0) | (((v7708 == 1) ? 0x1 : 0x0) & v7684))) | (((~(v7914) & ~(v7918)) == 1) ? 0x1 : 0x0)))
  t203 = concat(0x0, (((((v7950 == 1) ? 0x1 : 0x0) & ((((~(v7672) & ~(v7676)) == 1) ? 0x1 : 0x0) | (((v7708 == 1) ? 0x1 : 0x0) & v7684))) | (((~(v7914) & ~(v7918)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7898) ^ extract<7:0>(v7881))))
  t204 = concat(extract<63:8>(v8011), (((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((v7781 == 1) ? 0x1 : 0x0) & v7554))
  t206 = concat(0x0, ((((~(v7740) & ~(v7744)) == 1) ? 0x1 : 0x0) | (((v7781 == 1) ? 0x1 : 0x0) & v7554)))
  t207 = zext<?>(v8053)
  t208 = zext<?>(v8062)
  t209 = concat(0x0, ((v8076 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((v8076 == 1) ? 0x1 : 0x0) & ((((~(v7740) & ~(v7744)) == 1) ? 0x1 : 0x0) | (((v7781 == 1) ? 0x1 : 0x0) & v7554))))
  t211 = concat(0x0, ((((v8076 == 1) ? 0x1 : 0x0) & ((((~(v7740) & ~(v7744)) == 1) ? 0x1 : 0x0) | (((v7781 == 1) ? 0x1 : 0x0) & v7554))) | (((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, (((((v8076 == 1) ? 0x1 : 0x0) & ((((~(v7740) & ~(v7744)) == 1) ? 0x1 : 0x0) | (((v7781 == 1) ? 0x1 : 0x0) & v7554))) | (((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0)) ^ (((((v7950 == 1) ? 0x1 : 0x0) & ((((~(v7672) & ~(v7676)) == 1) ? 0x1 : 0x0) | (((v7708 == 1) ? 0x1 : 0x0) & v7684))) | (((~(v7914) & ~(v7918)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7898) ^ extract<7:0>(v7881)))))
  t213 = zext<?>(v8102)
  t214 = (v8103 << 0x3f)
  t215 = ((extract<0:0>((v7865 >> 0x3f)) == 0) ? v7865 : (v7865 & (v7865 - 0x8000000000000000)))
  t216 = (v8113 - v8115)
  t217 = (v8117 + v8105)
  t218 = -(v8115)
  t219 = (v8115 + v8135)
  t220 = (v8157 - v8149)
  t221 = (v8167 * v8169)
  t222 = (v8141 - v8171)
  t223 = (v8175 - v8135)
  t224 = (v8159 - v8171)
  t225 = (v8171 + v8149)
  t226 = (v8191 - v8209)
  t227 = (v8199 + v8209)
  t228 = (v8264 | v8133)
  t229 = (v8275 * v8256)
  t230 = (v8254 + v8277)
  t231 = (v8256 - v8277)
  t232 = (v8297 - v8281)
  t233 = (v8311 - v8281)
  t234 = (v8281 + v8307)
  t235 = (v8289 - v8307)
  t236 = (v8313 - v8307)
  t237 = (v8481 * v8266)
  t238 = (v8471 - v8489)
  t239 = (v8451 + v8493)
  t240 = (v8493 - v8509)
  t241 = (v8521 + v8513)
  t242 = (v8545 + v8537)
  t243 = (v8568 | v8268)
  t244 = (v8582 - v8428)
  t245 = (v8584 * v8594)
  t246 = (v8601 + v8428)
  t247 = (v8626 * v8594)
  t248 = (v8632 + v8628)
  t249 = (v8634 * v5607)
  t250 = (v8677 - v8673)
  t251 = (v8687 * v4091)
  t252 = (v8703 - v8689)
  t253 = (v8673 + v8689)
  t254 = (v8679 - v8689)
  t255 = (v8723 + v8719)
  t256 = (v8731 - v8719)
  t257 = (v8788 + v8780)
  t258 = (v8810 + v8489)
  t259 = (v8818 + v8509)
  t260 = (v8858 + v8850)
  t261 = (v8860 + v6731)
  t262 = extract<63:56>(v2048)
  t263 = extract<55:48>(v2048)
  t264 = extract<47:40>(v2048)
  t265 = extract<39:32>(v2048)
  t266 = extract<31:24>(v2048)
  t267 = extract<23:16>(v2048)
  t268 = extract<15:8>(v2048)
  t269 = extract<63:56>(v2050)
  t270 = extract<55:48>(v2050)
  t271 = extract<47:40>(v2050)
  t272 = extract<39:32>(v2050)
  t273 = extract<31:24>(v2050)
  t274 = extract<23:16>(v2050)
  t275 = extract<15:8>(v2050)
  t276 = extract<63:56>(v2054)
  t277 = extract<55:48>(v2054)
  t278 = extract<47:40>(v2054)
  t279 = extract<39:32>(v2054)
  t280 = extract<31:24>(v2054)
  t281 = extract<23:16>(v2054)
  t282 = extract<15:8>(v2054)
  t283 = extract<63:56>(v2058)
  t284 = extract<55:48>(v2058)
  t285 = extract<47:40>(v2058)
  t286 = extract<39:32>(v2058)
  t287 = extract<31:24>(v2058)
  t288 = extract<23:16>(v2058)
  t289 = extract<15:8>(v2058)
  t290 = extract<63:56>(v2056)
  t291 = extract<55:48>(v2056)
  t292 = extract<47:40>(v2056)
  t293 = extract<39:32>(v2056)
  t294 = extract<31:24>(v2056)
  t295 = extract<23:16>(v2056)
  t296 = extract<15:8>(v2056)
  t297 = extract<63:56>(v2051)
  t298 = extract<55:48>(v2051)
  t299 = extract<47:40>(v2051)
  t300 = extract<39:32>(v2051)
  t301 = extract<31:24>(v2051)
  t302 = extract<23:16>(v2051)
  t303 = extract<15:8>(v2051)
  t304 = extract<63:56>(v2053)
  t305 = extract<55:48>(v2053)
  t306 = extract<47:40>(v2053)
  t307 = extract<39:32>(v2053)
  t308 = extract<31:24>(v2053)
  t309 = extract<23:16>(v2053)
  t310 = extract<15:8>(v2053)
  t311 = extract<63:56>(v2055)
  t312 = extract<55:48>(v2055)
  t313 = extract<47:40>(v2055)
  t314 = extract<39:32>(v2055)
  t315 = extract<31:24>(v2055)
  t316 = extract<23:16>(v2055)
  t317 = extract<15:8>(v2055)
  t318 = extract<63:56>(v2057)
  t319 = extract<55:48>(v2057)
  t320 = extract<47:40>(v2057)
  t321 = extract<39:32>(v2057)
  t322 = extract<31:24>(v2057)
  t323 = extract<23:16>(v2057)
  t324 = extract<15:8>(v2057)
  t325 = extract<63:56>(v2403)
  t326 = extract<55:48>(v2403)
  t327 = extract<47:40>(v2403)
  t328 = extract<39:32>(v2403)
  t329 = extract<31:24>(v2403)
  t330 = extract<23:16>(v2403)
  t331 = extract<15:8>(v2403)
  t332 = extract<63:56>(v2059)
  t333 = extract<55:48>(v2059)
  t334 = extract<47:40>(v2059)
  t335 = extract<39:32>(v2059)
  t336 = extract<31:24>(v2059)
  t337 = extract<23:16>(v2059)
  t338 = extract<15:8>(v2059)
  t339 = extract<63:56>(v2049)
  t340 = extract<55:48>(v2049)
  t341 = extract<47:40>(v2049)
  t342 = extract<39:32>(v2049)
  t343 = extract<31:24>(v2049)
  t344 = extract<23:16>(v2049)
  t345 = extract<15:8>(v2049)
  t346 = extract<63:56>(v3478)
  t347 = extract<55:48>(v3478)
  t348 = extract<47:40>(v3478)
  t349 = extract<39:32>(v3478)
  t350 = extract<31:24>(v3478)
  t351 = extract<23:16>(v3478)
  t352 = extract<15:8>(v3478)
  t353 = extract<63:56>(v3514)
  t354 = extract<55:48>(v3514)
  t355 = extract<47:40>(v3514)
  t356 = extract<39:32>(v3514)
  t357 = extract<31:24>(v3514)
  t358 = extract<23:16>(v3514)
  t359 = extract<15:8>(v3514)
  t360 = extract<63:56>(v3752)
  t361 = extract<55:48>(v3752)
  t362 = extract<47:40>(v3752)
  t363 = extract<39:32>(v3752)
  t364 = extract<31:24>(v3752)
  t365 = extract<23:16>(v3752)
  t366 = extract<15:8>(v3752)
  t367 = extract<63:56>(v3832)
  t368 = extract<55:48>(v3832)
  t369 = extract<47:40>(v3832)
  t370 = extract<39:32>(v3832)
  t371 = extract<31:24>(v3832)
  t372 = extract<23:16>(v3832)
  t373 = extract<15:8>(v3832)
  t374 = extract<63:56>(v3639)
  t375 = extract<55:48>(v3639)
  t376 = extract<47:40>(v3639)
  t377 = extract<39:32>(v3639)
  t378 = extract<31:24>(v3639)
  t379 = extract<23:16>(v3639)
  t380 = extract<15:8>(v3639)
  t381 = extract<63:56>(v3923)
  t382 = extract<55:48>(v3923)
  t383 = extract<47:40>(v3923)
  t384 = extract<39:32>(v3923)
  t385 = extract<31:24>(v3923)
  t386 = extract<23:16>(v3923)
  t387 = extract<15:8>(v3923)
  t388 = (extract<31:0>(v4004) & 0x1)
  t389 = extract<63:56>(v4091)
  t390 = extract<55:48>(v4091)
  t391 = extract<47:40>(v4091)
  t392 = extract<39:32>(v4091)
  t393 = extract<31:24>(v4090)
  t394 = extract<23:16>(v4090)
  t395 = extract<15:8>(v4090)
  t396 = extract<63:56>(v4163)
  t397 = extract<55:48>(v4163)
  t398 = extract<47:40>(v4163)
  t399 = extract<39:32>(v4163)
  t400 = extract<31:24>(v4163)
  t401 = extract<23:16>(v4163)
  t402 = extract<15:8>(v4163)
  t403 = extract<63:56>(v4452)
  t404 = extract<55:48>(v4452)
  t405 = extract<47:40>(v4452)
  t406 = extract<39:32>(v4452)
  t407 = extract<31:24>(v4452)
  t408 = extract<23:16>(v4452)
  t409 = extract<15:8>(v4452)
  t410 = extract<63:56>(v4626)
  t411 = extract<55:48>(v4626)
  t412 = extract<47:40>(v4626)
  t413 = extract<39:32>(v4626)
  t414 = extract<31:24>(v4626)
  t415 = extract<23:16>(v4626)
  t416 = extract<15:8>(v4626)
  t417 = extract<63:56>(v4649)
  t418 = extract<55:48>(v4649)
  t419 = extract<47:40>(v4649)
  t420 = extract<39:32>(v4649)
  t421 = extract<31:24>(v4649)
  t422 = extract<23:16>(v4649)
  t423 = extract<15:8>(v4649)
  t424 = extract<63:56>(v5542)
  t425 = extract<55:48>(v5542)
  t426 = extract<47:40>(v5542)
  t427 = extract<39:32>(v5542)
  t428 = extract<31:24>(v5542)
  t429 = extract<23:16>(v5542)
  t430 = extract<15:8>(v5542)
  t431 = extract<63:56>(v5555)
  t432 = extract<55:48>(v5555)
  t433 = extract<47:40>(v5555)
  t434 = extract<39:32>(v5555)
  t435 = extract<31:24>(v5555)
  t436 = extract<23:16>(v5555)
  t437 = extract<15:8>(v5555)
  t438 = extract<63:56>(v5568)
  t439 = extract<55:48>(v5568)
  t440 = extract<47:40>(v5568)
  t441 = extract<39:32>(v5568)
  t442 = extract<31:24>(v5568)
  t443 = extract<23:16>(v5568)
  t444 = extract<15:8>(v5568)
  t445 = extract<63:56>(v5581)
  t446 = extract<55:48>(v5581)
  t447 = extract<47:40>(v5581)
  t448 = extract<39:32>(v5581)
  t449 = extract<31:24>(v5581)
  t450 = extract<23:16>(v5581)
  t451 = extract<15:8>(v5581)
  t452 = extract<63:56>(v5594)
  t453 = extract<55:48>(v5594)
  t454 = extract<47:40>(v5594)
  t455 = extract<39:32>(v5594)
  t456 = extract<31:24>(v5594)
  t457 = extract<23:16>(v5594)
  t458 = extract<15:8>(v5594)
  t459 = extract<63:56>(v5607)
  t460 = extract<55:48>(v5607)
  t461 = extract<47:40>(v5607)
  t462 = extract<39:32>(v5607)
  t463 = extract<31:24>(v5607)
  t464 = extract<23:16>(v5607)
  t465 = extract<15:8>(v5607)
  t466 = extract<63:56>(v5620)
  t467 = extract<55:48>(v5620)
  t468 = extract<47:40>(v5620)
  t469 = extract<39:32>(v5620)
  t470 = extract<31:24>(v5620)
  t471 = extract<23:16>(v5620)
  t472 = extract<15:8>(v5620)
  t473 = extract<63:56>(v5637)
  t474 = extract<55:48>(v5637)
  t475 = extract<47:40>(v5637)
  t476 = extract<39:32>(v5637)
  t477 = extract<31:24>(v5637)
  t478 = extract<23:16>(v5637)
  t479 = extract<15:8>(v5637)
  t480 = (v6568 - v6575)
  t481 = extract<63:56>(v6731)
  t482 = extract<55:48>(v6731)
  t483 = extract<47:40>(v6731)
  t484 = extract<39:32>(v6731)
  t485 = extract<31:24>(v6731)
  t486 = extract<23:16>(v6731)
  t487 = extract<15:8>(v6731)
  t488 = extract<63:56>(v6958)
  t489 = extract<55:48>(v6958)
  t490 = extract<47:40>(v6958)
  t491 = extract<39:32>(v6958)
  t492 = extract<31:24>(v6958)
  t493 = extract<23:16>(v6958)
  t494 = extract<15:8>(v6958)
  t495 = extract<63:56>(v7133)
  t496 = extract<55:48>(v7133)
  t497 = extract<47:40>(v7133)
  t498 = extract<39:32>(v7133)
  t499 = extract<31:24>(v7133)
  t500 = extract<23:16>(v7133)
  t501 = extract<15:8>(v7133)
  t502 = (((v7205 == 0) ? 0x1 : 0x0) & 0x68)
  t503 = zext<?>(v7250)
  t504 = (v7251 & 0x1)
  t505 = extract<63:56>(v7273)
  t506 = extract<55:48>(v7273)
  t507 = extract<47:40>(v7273)
  t508 = extract<39:32>(v7273)
  t509 = extract<31:24>(v7273)
  t510 = extract<23:16>(v7273)
  t511 = extract<15:8>(v7273)
  t512 = extract<31:0>(v7335)
  t513 = (v7326 - v7319)
  t514 = (extract<31:0>(v7335) + zext<?>(v7361))
  t515 = (v7326 - v7376)
  t516 = (v7367 - (v7351 + zext<?>(v7385)))
  t517 = extract<63:56>(v7407)
  t518 = extract<55:48>(v7407)
  t519 = extract<47:40>(v7407)
  t520 = extract<39:32>(v7407)
  t521 = extract<31:24>(v7407)
  t522 = extract<23:16>(v7407)
  t523 = extract<15:8>(v7407)
  t524 = (0xc363 | extract<31:0>(v7294))
  t525 = extract<31:0>((v7425 + v7294))
  t526 = (v7437 - v7429)
  t527 = (v7437 & 0x1fffff)
  t528 = (v7442 & 0x1fffff)
  t529 = extract<31:0>(v7498)
  t530 = (0xc363 - v7462)
  t531 = (v7470 - v7462)
  t532 = (((~(v7542) & ~(v7546)) == 1) ? 0x1 : 0x0)
  t533 = extract<31:0>(v7548)
  t534 = (v7505 + extract<31:0>(v7531))
  t535 = (v7557 - v7508)
  t536 = (v7568 - extract<31:0>(v7548))
  t537 = (v7557 & 0x1fffff)
  t538 = (v7577 & 0x1fffff)
  t539 = extract<31:0>(v7622)
  t540 = -(v7602)
  t541 = extract<31:0>(v7531)
  t542 = (extract<31:0>(v7498) + extract<31:0>(v7531))
  t543 = (v7687 & 0x1fffff)
  t544 = extract<31:0>(v7710)
  t545 = (v7712 & extract<31:0>(v7531))
  t546 = (v7715 | extract<31:0>(v7678))
  t547 = (v7610 - v7602)
  t548 = (v7508 + v7748)
  t549 = -(v7751)
  t550 = (v7760 & 0x1fffff)
  t551 = extract<31:0>(v7783)
  t552 = (v7794 & v7748)
  t553 = (v7797 | extract<31:0>(v7746))
  t554 = (v7652 + v7723)
  t555 = (v7813 & 0x1fffff)
  t556 = (v7813 - v7655)
  t557 = (v7832 - v7805)
  t558 = (0x1fffff & v7841)
  t559 = extract<31:0>(v7881)
  t560 = -(v7824)
  t561 = (v7723 + extract<31:0>(v7622))
  t562 = (v7936 & 0x1fffff)
  t563 = (v7850 - v7824)
  t564 = extract<63:56>(v7985)
  t565 = extract<55:48>(v7985)
  t566 = extract<47:40>(v7985)
  t567 = extract<39:32>(v7985)
  t568 = extract<31:24>(v7985)
  t569 = extract<23:16>(v7985)
  t570 = extract<15:8>(v7985)
  t571 = extract<63:56>(v7998)
  t572 = extract<55:48>(v7998)
  t573 = extract<47:40>(v7998)
  t574 = extract<39:32>(v7998)
  t575 = extract<31:24>(v7998)
  t576 = extract<23:16>(v7998)
  t577 = extract<15:8>(v7998)
  t578 = extract<63:56>(v8011)
  t579 = extract<55:48>(v8011)
  t580 = extract<47:40>(v8011)
  t581 = extract<39:32>(v8011)
  t582 = extract<31:24>(v8011)
  t583 = extract<23:16>(v8011)
  t584 = extract<15:8>(v8011)
  t585 = extract<63:56>(v8026)
  t586 = extract<55:48>(v8026)
  t587 = extract<47:40>(v8026)
  t588 = extract<39:32>(v8026)
  t589 = extract<31:24>(v8026)
  t590 = extract<23:16>(v8026)
  t591 = extract<15:8>(v8026)
  t592 = (v7805 + v7655)
  t593 = -(v8053)
  t594 = (v8062 & 0x1fffff)
  t595 = (((((v8076 == 1) ? 0x1 : 0x0) & ((((~(v7740) & ~(v7744)) == 1) ? 0x1 : 0x0) | (((v7781 == 1) ? 0x1 : 0x0) & v7554))) | (((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0)) ^ (((((v7950 == 1) ? 0x1 : 0x0) & ((((~(v7672) & ~(v7676)) == 1) ? 0x1 : 0x0) | (((v7708 == 1) ? 0x1 : 0x0) & v7684))) | (((~(v7914) & ~(v7918)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7898) ^ extract<7:0>(v7881))))
  t596 = zext<?>(v8101)
  t597 = extract<63:56>(v8233)
  t598 = extract<55:48>(v8233)
  t599 = extract<47:40>(v8233)
  t600 = extract<39:32>(v8233)
  t601 = extract<31:24>(v8233)
  t602 = extract<23:16>(v8233)
  t603 = extract<15:8>(v8233)
  t604 = extract<63:56>(v8365)
  t605 = extract<55:48>(v8365)
  t606 = extract<47:40>(v8365)
  t607 = extract<39:32>(v8365)
  t608 = extract<31:24>(v8365)
  t609 = extract<23:16>(v8365)
  t610 = extract<15:8>(v8365)
  t611 = extract<63:56>(v8605)
  t612 = extract<55:48>(v8605)
  t613 = extract<47:40>(v8605)
  t614 = extract<39:32>(v8605)
  t615 = extract<31:24>(v8605)
  t616 = extract<23:16>(v8605)
  t617 = extract<15:8>(v8605)
  t618 = extract<63:56>(v8642)
  t619 = extract<55:48>(v8642)
  t620 = extract<47:40>(v8642)
  t621 = extract<39:32>(v8642)
  t622 = extract<31:24>(v8642)
  t623 = extract<23:16>(v8642)
  t624 = extract<15:8>(v8642)
  t625 = extract<63:56>(v8759)
  t626 = extract<55:48>(v8759)
  t627 = extract<47:40>(v8759)
  t628 = extract<39:32>(v8759)
  t629 = extract<31:24>(v8759)
  t630 = extract<23:16>(v8759)
  t631 = extract<15:8>(v8759)
  t632 = extract<7:0>(v8936)
  t633 = (0x2 * extract<7:0>(v8936))
  t634 = (0x3 * extract<7:0>(v8936))
  t635 = (0x4 * extract<7:0>(v8936))
  t636 = (0x5 * extract<7:0>(v8936))
  t637 = (0x6 * extract<7:0>(v8936))
  t638 = (0x7 * extract<7:0>(v8936))
  t639 = (0x8 * extract<7:0>(v8936))
  t640 = (0x9 * extract<7:0>(v8936))
  t641 = (0xa * extract<7:0>(v8936))
  t642 = (0xb * extract<7:0>(v8936))
  t643 = (0xc * extract<7:0>(v8936))
  t644 = (0xd * extract<7:0>(v8936))
  t645 = (0xe * extract<7:0>(v8936))
  t646 = (0xf * extract<7:0>(v8936))
  t647 = (0x10 * extract<7:0>(v8936))
  t648 = (0x11 * extract<7:0>(v8936))
  t649 = (0x12 * extract<7:0>(v8936))
  t650 = (0x13 * extract<7:0>(v8936))
  t651 = (0x14 * extract<7:0>(v8936))
  t652 = (0x15 * extract<7:0>(v8936))
  t653 = (0x16 * extract<7:0>(v8936))
  t654 = (0x17 * extract<7:0>(v8936))
  t655 = (0x18 * extract<7:0>(v8936))
  t656 = (0x19 * extract<7:0>(v8936))
  t657 = (0x1a * extract<7:0>(v8936))
  t658 = (0x1b * extract<7:0>(v8936))
  t659 = (0x1c * extract<7:0>(v8936))
  t660 = (0x1d * extract<7:0>(v8936))
  t661 = (0x1e * extract<7:0>(v8936))
  t662 = (0x1f * extract<7:0>(v8936))
  t663 = (0x20 * extract<7:0>(v8936))
  t664 = (0x21 * extract<7:0>(v8936))
  t665 = (0x22 * extract<7:0>(v8936))
  t666 = (0x23 * extract<7:0>(v8936))
  t667 = (0x24 * extract<7:0>(v8936))
  t668 = (0x25 * extract<7:0>(v8936))
  t669 = (0x26 * extract<7:0>(v8936))
  t670 = (0x27 * extract<7:0>(v8936))
  t671 = (0x28 * extract<7:0>(v8936))
  t672 = (0x29 * extract<7:0>(v8936))
  t673 = (0x2a * extract<7:0>(v8936))
  t674 = (0x2b * extract<7:0>(v8936))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412b6a49: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404eca58: mov rbp, rsp
    rbp = v2770;

    // 0x1404eca62: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1404eca6a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1404eca72: mov r11, r12
    r11 = v2673;

    // 0x1404ecaa5: mov rdi, rax
    rdi = v2838;

    // 0x1404ecab3: mov rax, r12
    rax = v2853;

    // 0x1404ecac1: mov r8, rax
    r8 = v2857;

    // 0x1404ecad4: mov r8, rcx
    r8 = v2899;

    // 0x1404ecad7: imul r8, rdi
    r8 = v2907;

    // 0x1404ecb21: imul r10, rax
    r10 = v2973;

    // 0x1404ecb25: mov rdi, rax
    rdi = v2944;

    // 0x1404ecb4b: mov rsi, r11
    rsi = v2796;

    // 0x1404ecb5c: add rdx, rcx
    rdx = v3068;

    // 0x1404ecb74: mov rcx, r8
    rcx = v3054;

    // 0x1404ecb81: mov r10, r8
    r10 = v3054;

    // 0x1404ecba3: mov rax, qword ptr [r11 + 0xf0]
    rax = v2406;

    // 0x1404ecbb4: mov r11, rax
    r11 = v3183;

    // 0x1404ecbb7: xor r11, r10
    r11 = v3185;

    // 0x1404ecbbe: mov rcx, r11
    rcx = v3196;

    // 0x1404ecbc5: mov r9, r11
    r9 = v3196;

    // 0x1404ecbd6: mov r15, rbx
    r15 = v3232;

    // 0x1404ecbea: mov r10, rax
    r10 = v3183;

    // 0x1404ecbed: xor r10, r8
    r10 = v3252;

    // 0x1404ecbf4: mov rcx, r10
    rcx = v3263;

    // 0x1404ecbfb: mov r11, r10
    r11 = v3263;

    // 0x1404ecc02: shr r11, cl
    r11 = v3278;

    // 0x1404ecc19: mov r14, rax
    r14 = v3183;

    // 0x1404ecc1c: xor r14, rbx
    r14 = v3310;

    // 0x1404ecc23: mov rcx, r14
    rcx = v3321;

    // 0x1404ecc2a: mov r10, r14
    r10 = v3321;

    // 0x1404ecc55: mov rbx, rax
    rbx = v3183;

    // 0x1404ecc58: mov rdx, rax
    rdx = v3183;

    // 0x1404ecc62: xor rbx, r11
    rbx = v3378;

    // 0x1404ecc69: mov rcx, rbx
    rcx = v3402;

    // 0x1404ecc70: mov r14, rbx
    r14 = v3402;

    // 0x1404ecca2: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x1404eccb4: sub rax, r15
    rax = t1;

    // 0x1404eccb7: imul rax, rdi
    rax = v3502;

    // 0x1404eccbb: add rax, r15
    rax = t2;

    // 0x1404eccd4: mov r11, rdx
    r11 = v3382;

    // 0x1404eccd7: xor r11, r10
    r11 = v3549;

    // 0x1404eccde: mov rcx, r11
    rcx = v3560;

    // 0x1404ecce5: mov r14, r11
    r14 = v3560;

    // 0x1404ecd18: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x1404ecd29: mov r11, rax
    r11 = v3639;

    // 0x1404ecd2c: xor r11, r10
    r11 = t3;

    // 0x1404ecd2f: imul r11, r10
    r11 = t4;

    // 0x1404ecd33: mov rcx, r11
    rcx = v3652;

    // 0x1404ecd36: shr rcx, 0x3c
    rcx = t5;

    // 0x1404ecd3a: mov r9, r11
    r9 = v3652;

    // 0x1404ecd3d: shr r9, 0x20
    r9 = t6;

    // 0x1404ecd41: shr r9, cl
    r9 = t7;

    // 0x1404ecd4e: mov r14, rax
    r14 = v3639;

    // 0x1404ecd51: xor r14, rbx
    r14 = t8;

    // 0x1404ecd54: imul r14, rbx
    r14 = t9;

    // 0x1404ecd58: mov rcx, r14
    rcx = v3692;

    // 0x1404ecd5b: shr rcx, 0x3c
    rcx = t10;

    // 0x1404ecd5f: mov r15, r14
    r15 = v3692;

    // 0x1404ecd62: shr r15, 0x20
    r15 = t11;

    // 0x1404ecd66: shr r15, cl
    r15 = t12;

    // 0x1404ecd69: xor r9, r11
    r9 = t13;

    // 0x1404ecd6c: imul r9, r10
    r9 = t14;

    // 0x1404ecd70: xor r15, r14
    r15 = t15;

    // 0x1404ecd73: imul r15, rbx
    r15 = t16;

    // 0x1404ecd77: xor r15, r9
    r15 = t17;

    // 0x1404ecd84: xor rcx, r15
    rcx = t18;

    // 0x1404ecd87: mov r14, rcx
    r14 = v3752;

    // 0x1404ecd9b: mov r11, rax
    r11 = v3639;

    // 0x1404ecd9e: xor r11, r10
    r11 = t19;

    // 0x1404ecda1: imul r11, r10
    r11 = t20;

    // 0x1404ecda5: mov rcx, r11
    rcx = v3783;

    // 0x1404ecda8: shr rcx, 0x3c
    rcx = t21;

    // 0x1404ecdac: mov rbx, r11
    rbx = v3783;

    // 0x1404ecdaf: shr rbx, 0x20
    rbx = t22;

    // 0x1404ecdb3: shr rbx, cl
    rbx = t23;

    // 0x1404ecdb6: xor rbx, r11
    rbx = t24;

    // 0x1404ecdb9: imul rbx, r10
    rbx = t25;

    // 0x1404ecdbd: xor rbx, r9
    rbx = t26;

    // 0x1404ecdca: xor rdx, rbx
    rdx = t27;

    // 0x1404ecdde: mov r11, rax
    r11 = v3639;

    // 0x1404ecde1: mov r15, rax
    r15 = v3639;

    // 0x1404ecdeb: xor r11, r10
    r11 = t28;

    // 0x1404ecdee: imul r11, r10
    r11 = t29;

    // 0x1404ecdf2: mov rcx, r11
    rcx = v3874;

    // 0x1404ecdf5: shr rcx, 0x3c
    rcx = t30;

    // 0x1404ecdf9: mov rbx, r11
    rbx = v3874;

    // 0x1404ecdfc: shr rbx, 0x20
    rbx = t31;

    // 0x1404ece00: shr rbx, cl
    rbx = t32;

    // 0x1404ece03: xor rbx, r11
    rbx = t33;

    // 0x1404ece06: imul rbx, r10
    rbx = t34;

    // 0x1404ece0a: xor rbx, r9
    rbx = t35;

    // 0x1404ece17: xor rax, rbx
    rax = t36;

    // 0x1404ece1a: mov r11, rax
    r11 = v3923;

    // 0x1404ece28: mov rsi, qword ptr [rbp - 8]
    rsi = v2838;

    // 0x1404ece3f: sub r10, r8
    r10 = v3969;

    // 0x1404ece42: imul r10, rax
    r10 = v3971;

    // 0x1404ece46: or rdx, r14
    rdx = t37;

    // 0x1404ece4b: or rdx, r11
    rdx = t38;

    // 0x1404ece4e: sete al
    rax = t39;

    // 0x1404ece5b: mov rbx, r15
    rbx = v3854;

    // 0x1404ece5e: xor rbx, r11
    rbx = t40;

    // 0x1404ece61: imul rbx, r11
    rbx = t41;

    // 0x1404ece65: mov rcx, rbx
    rcx = v4017;

    // 0x1404ece68: shr rcx, 0x3c
    rcx = t42;

    // 0x1404ece6c: mov r14, rbx
    r14 = v4017;

    // 0x1404ece6f: shr r14, 0x20
    r14 = t43;

    // 0x1404ece73: shr r14, cl
    r14 = t44;

    // 0x1404ece76: xor r14, rbx
    r14 = t45;

    // 0x1404ece79: imul r14, r11
    r14 = t46;

    // 0x1404ece7d: xor r14, r9
    r14 = t47;

    // 0x1404ece80: add r10, r8
    r10 = v3979;

    // 0x1404ece83: sub r14, r10
    r14 = t48;

    // 0x1404ece90: add rdx, r14
    rdx = t49;

    // 0x1404ece93: and eax, esi
    rax = t50;

    // 0x1404ecea6: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3054;

    // 0x1404ecead: mov r11, rbx
    r11 = v4111;

    // 0x1404eceb7: mov rcx, r11
    rcx = v4122;

    // 0x1404ecebe: mov r9, r11
    r9 = v4122;

    // 0x1404ecec8: imul rdx, rax
    rdx = t51;

    // 0x1404ececc: add rdx, r10
    rdx = t52;

    // 0x1404ececf: mov r15, rdx
    r15 = v4155;

    // 0x1404ecee3: mov r11, rbx
    r11 = v4111;

    // 0x1404eceed: mov rcx, r11
    rcx = v4187;

    // 0x1404ecef4: mov r8, r11
    r8 = v4187;

    // 0x1404ecf12: mov r14, rbx
    r14 = v4111;

    // 0x1404ecf1c: mov rcx, rbx
    rcx = v4245;

    // 0x1404ecf23: mov r10, rbx
    r10 = v4245;

    // 0x1404ecf55: mov r11, r14
    r11 = v4236;

    // 0x1404ecf5f: mov rcx, r11
    rcx = v4323;

    // 0x1404ecf66: mov rbx, r11
    rbx = v4323;

    // 0x1404ecf7d: mov rsi, rax
    rsi = v4354;

    // 0x1404ecf9e: mov r9, rax
    r9 = v4394;

    // 0x1404ecfa8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2944;

    // 0x1404ecfbb: sub r10, r15
    r10 = t53;

    // 0x1404ecfc8: imul r10, rax
    r10 = v4427;

    // 0x1404ecfcc: mov rbx, r10
    rbx = v4448;

    // 0x1404ecfcf: mov rcx, rsi
    rcx = v4361;

    // 0x1404ecfe7: mov r10, r14
    r10 = v4236;

    // 0x1404ecff1: mov rcx, r10
    rcx = v4490;

    // 0x1404ecff8: mov r11, r10
    r11 = v4490;

    // 0x1404ecfff: shr r11, cl
    r11 = v4505;

    // 0x1404ed013: sub r11, r15
    r11 = t54;

    // 0x1404ed01d: sub r11, rbx
    r11 = t55;

    // 0x1404ed02a: add rcx, r11
    rcx = t56;

    // 0x1404ed03e: add rcx, rbx
    rcx = v4452;

    // 0x1404ed041: add rcx, r15
    rcx = t57;

    // 0x1404ed048: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3052;

    // 0x1404ed04c: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x1404ed04f: add rax, rcx
    rax = t58;

    // 0x1404ed06e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3130;

    // 0x1404ed080: mov r15, r8
    r15 = v4704;

    // 0x1404ed097: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x1404ed09e: mov r9, r12
    r9 = v2853;

    // 0x1404ed0a4: mov rcx, r12
    rcx = v4737;

    // 0x1404ed0b7: mov r10, qword ptr [rbp - 8]
    r10 = v2838;

    // 0x1404ed0bb: imul r8, r10
    r8 = v4757;

    // 0x1404ed0ea: mov rbx, r13
    rbx = v2794;

    // 0x1404ed0fd: imul r8, r10
    r8 = v4839;

    // 0x1404ed11a: mov r13, rdx
    r13 = v4414;

    // 0x1404ed11d: imul rcx, rdx
    rcx = v4869;

    // 0x1404ed135: mov rdi, rax
    rdi = v4733;

    // 0x1404ed138: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2792;

    // 0x1404ed15f: imul r11, r10
    r11 = v4966;

    // 0x1404ed166: mov rax, qword ptr [rbp - 0x28]
    rax = v2857;

    // 0x1404ed17a: imul rcx, r13
    rcx = v4998;

    // 0x1404ed1a4: mov rax, qword ptr [rbp - 0x20]
    rax = v3015;

    // 0x1404ed1ac: add r11, rdi
    r11 = v5053;

    // 0x1404ed1d9: imul r14, r10
    r14 = v5103;

    // 0x1404ed1fd: imul rsi, r13
    rsi = v5142;

    // 0x1404ed22b: add r14, rdi
    r14 = v5197;

    // 0x1404ed269: imul r9, r10
    r9 = v5275;

    // 0x1404ed274: imul rdx, r10
    rdx = v5267;

    // 0x1404ed27f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3183;

    // 0x1404ed286: mov rsi, r8
    rsi = v5313;

    // 0x1404ed297: mov rax, rsi
    rax = v5317;

    // 0x1404ed29d: mov rdi, rax
    rdi = v5328;

    // 0x1404ed2a0: mov rcx, rdx
    rcx = v5329;

    // 0x1404ed2c9: mov rax, r8
    rax = v5313;

    // 0x1404ed2dc: mov r10, rdx
    r10 = v5388;

    // 0x1404ed2df: mov rsi, rax
    rsi = v5387;

    // 0x1404ed2e2: add rsi, rdi
    rsi = v5333;

    // 0x1404ed310: mov rdi, rsi
    rdi = v5396;

    // 0x1404ed317: mov r9, qword ptr [rbp - 0x30]
    r9 = v3052;

    // 0x1404ed322: mov rdx, rsi
    rdx = v5396;

    // 0x1404ed337: mov r12, qword ptr [r9 + 8]
    r12 = v2048;

    // 0x1404ed342: mov r12, qword ptr [r9 + 0x30]
    r12 = v2050;

    // 0x1404ed34a: mov r12, qword ptr [r9 + 0x50]
    r12 = v2054;

    // 0x1404ed355: mov r13, qword ptr [r9 + 0xe8]
    r13 = v2051;

    // 0x1404ed363: mov r13, qword ptr [r9 + 0x100]
    r13 = v2055;

    // 0x1404ed371: mov r12, qword ptr [r9 + 0x150]
    r12 = v2403;

    // 0x1404ed37c: mov r13, qword ptr [r9 + 0x170]
    r13 = v2049;

    // 0x1404ed394: mov r13, qword ptr [rbp - 0x48]
    r13 = v3076;

    // 0x1404ed398: mov r12, qword ptr [rbp - 0x38]
    r12 = v3514;

    // 0x1404ed3bc: mov rax, rsi
    rax = v5396;

    // 0x1404ed3f8: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4704;

    // 0x1404ed3ff: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5283;

    // 0x1404ed41d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4790;

    // 0x1404ed42f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4899;

    // 0x1404ed45e: mov r8, qword ptr [rbp - 0x108]
    r8 = v5219;

    // 0x1404ed484: imul r10, qword ptr [rbp - 0x18]
    r10 = v5949;

    // 0x1404ed489: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3183;

    // 0x1404ed490: mov rcx, rdi
    rcx = v5955;

    // 0x1404ed4a1: mov rax, rcx
    rax = v5959;

    // 0x1404ed4a7: mov rsi, rax
    rsi = v5970;

    // 0x1404ed4b2: mov rax, rdi
    rax = v5955;

    // 0x1404ed4cf: add rax, rsi
    rax = v5975;

    // 0x1404ed4f0: add rcx, rax
    rcx = v6038;

    // 0x1404ed500: add rdi, rdi
    rdi = v6050;

    // 0x1404ed503: mov rsi, rcx
    rsi = v6040;

    // 0x1404ed506: sub rcx, rdi
    rcx = v6040;

    // 0x1404ed509: mov rdi, rax
    rdi = v6007;

    // 0x1404ed515: mov rdi, rax
    rdi = v6007;

    // 0x1404ed566: mov r11, qword ptr [rbp - 0x20]
    r11 = v3015;

    // 0x1404ed56e: add rax, rbx
    rax = v6228;

    // 0x1404ed589: mov r9, qword ptr [rbp - 0x50]
    r9 = v5607;

    // 0x1404ed58d: mov rsi, r9
    rsi = v6265;

    // 0x1404ed590: xor rsi, rdx
    rsi = t59;

    // 0x1404ed593: imul rsi, rdx
    rsi = t60;

    // 0x1404ed597: mov rcx, rsi
    rcx = v6276;

    // 0x1404ed59a: shr rcx, 0x3c
    rcx = t61;

    // 0x1404ed59e: mov rax, rsi
    rax = v6276;

    // 0x1404ed5a1: shr rax, 0x20
    rax = t62;

    // 0x1404ed5a5: shr rax, cl
    rax = t63;

    // 0x1404ed5b2: sub rdi, qword ptr [rbp - 0x58]
    rdi = t64;

    // 0x1404ed5b6: xor rax, rsi
    rax = t65;

    // 0x1404ed5b9: imul rax, rdx
    rax = t66;

    // 0x1404ed5c7: mov r8, r9
    r8 = v6265;

    // 0x1404ed5ca: xor r8, rsi
    r8 = t67;

    // 0x1404ed5cd: imul r8, rsi
    r8 = t68;

    // 0x1404ed5d1: mov rcx, r8
    rcx = v6337;

    // 0x1404ed5d4: shr rcx, 0x3c
    rcx = t69;

    // 0x1404ed5d8: mov rdx, r8
    rdx = v6337;

    // 0x1404ed5db: shr rdx, 0x20
    rdx = t70;

    // 0x1404ed5df: shr rdx, cl
    rdx = t71;

    // 0x1404ed5e2: xor rdx, r8
    rdx = t72;

    // 0x1404ed5e5: imul rdx, rsi
    rdx = t73;

    // 0x1404ed5e9: xor rdx, rax
    rdx = t74;

    // 0x1404ed5f6: mov r8, r9
    r8 = v6265;

    // 0x1404ed5f9: mov r14, r9
    r14 = v6265;

    // 0x1404ed5fc: xor r8, rsi
    r8 = t75;

    // 0x1404ed5ff: imul r8, rsi
    r8 = t76;

    // 0x1404ed603: mov rcx, r8
    rcx = v6397;

    // 0x1404ed606: shr rcx, 0x3c
    rcx = t77;

    // 0x1404ed60a: mov r9, r8
    r9 = v6397;

    // 0x1404ed60d: shr r9, 0x20
    r9 = t78;

    // 0x1404ed611: shr r9, cl
    r9 = t79;

    // 0x1404ed61e: xor rcx, rdx
    rcx = t80;

    // 0x1404ed621: xor r9, r8
    r9 = t81;

    // 0x1404ed624: imul r9, rsi
    r9 = t82;

    // 0x1404ed628: xor r9, rax
    r9 = t83;

    // 0x1404ed635: xor rdx, r9
    rdx = t84;

    // 0x1404ed638: mov r10, qword ptr [rbp - 0x110]
    r10 = v4827;

    // 0x1404ed646: mov r8, r11
    r8 = v6236;

    // 0x1404ed65b: or rdx, rcx
    rdx = t85;

    // 0x1404ed65e: sete dl
    rdx = t86;

    // 0x1404ed661: and dl, r8b
    rdx = t87;

    // 0x1404ed66e: mov r8, r14
    r8 = v6388;

    // 0x1404ed671: xor r8, rsi
    r8 = t88;

    // 0x1404ed674: imul r8, rsi
    r8 = t89;

    // 0x1404ed678: mov rcx, r8
    rcx = v6528;

    // 0x1404ed67b: shr rcx, 0x3c
    rcx = t90;

    // 0x1404ed67f: mov r9, r8
    r9 = v6528;

    // 0x1404ed682: shr r9, 0x20
    r9 = t91;

    // 0x1404ed686: shr r9, cl
    r9 = t92;

    // 0x1404ed689: xor r9, r8
    r9 = t93;

    // 0x1404ed68c: imul r9, rsi
    r9 = t94;

    // 0x1404ed690: xor r9, rax
    r9 = t95;

    // 0x1404ed6a6: sete r15b
    r15 = t96;

    // 0x1404ed6ba: mov rsi, r14
    rsi = v6388;

    // 0x1404ed6bd: xor rsi, rdx
    rsi = t97;

    // 0x1404ed6c0: imul rsi, rdx
    rsi = t98;

    // 0x1404ed6c4: mov rcx, rsi
    rcx = v6609;

    // 0x1404ed6c7: shr rcx, 0x3c
    rcx = t99;

    // 0x1404ed6cb: mov r8, rsi
    r8 = v6609;

    // 0x1404ed6ce: shr r8, 0x20
    r8 = t100;

    // 0x1404ed6d2: shr r8, cl
    r8 = t101;

    // 0x1404ed6d5: xor r8, rsi
    r8 = t102;

    // 0x1404ed6d8: imul r8, rdx
    r8 = t103;

    // 0x1404ed6dc: xor r8, rax
    r8 = t104;

    // 0x1404ed6df: sub r8, qword ptr [rbp - 0x120]
    r8 = t105;

    // 0x1404ed6e6: sub r8, qword ptr [rbp - 0x128]
    r8 = t106;

    // 0x1404ed6ed: sub r8, qword ptr [rbp - 0x60]
    r8 = v6664;

    // 0x1404ed6f1: sub r8, rdi
    r8 = v6672;

    // 0x1404ed6fe: add rax, r8
    rax = t107;

    // 0x1404ed701: add rdi, qword ptr [rbp - 0x68]
    rdi = v4649;

    // 0x1404ed70f: add rcx, rdi
    rcx = t108;

    // 0x1404ed71a: add rcx, rax
    rcx = v6708;

    // 0x1404ed72b: mov rdx, r10
    rdx = v6462;

    // 0x1404ed733: mov rsi, r10
    rsi = v6462;

    // 0x1404ed73c: mov rdx, r13
    rdx = v5844;

    // 0x1404ed74a: mov rsi, qword ptr [rbp - 8]
    rsi = v5850;

    // 0x1404ed754: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3951;

    // 0x1404ed75b: imul rsi, r9
    rsi = v6815;

    // 0x1404ed762: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5542;

    // 0x1404ed769: sub rcx, rsi
    rcx = t109;

    // 0x1404ed76c: mov rax, rcx
    rax = v6839;

    // 0x1404ed76f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4091;

    // 0x1404ed776: imul rax, r10
    rax = t110;

    // 0x1404ed77a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5568;

    // 0x1404ed781: sub rdx, rsi
    rdx = t111;

    // 0x1404ed784: sub rdx, rax
    rdx = t112;

    // 0x1404ed787: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4435;

    // 0x1404ed78e: imul rdx, rbx
    rdx = v6865;

    // 0x1404ed792: lea rdi, [rax + rdx]
    rdi = t113;

    // 0x1404ed796: sub rcx, rdi
    rcx = t114;

    // 0x1404ed799: add rdi, rsi
    rdi = t115;

    // 0x1404ed79c: mov r8, qword ptr [rbp - 0x38]
    r8 = v6025;

    // 0x1404ed7a0: mov r11, r8
    r11 = v6897;

    // 0x1404ed7a6: sub r11, rax
    r11 = t116;

    // 0x1404ed7a9: sub r11, rdx
    r11 = t117;

    // 0x1404ed7ac: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4585;

    // 0x1404ed7b7: add rdi, rcx
    rdi = v6889;

    // 0x1404ed7ba: sub r11, rcx
    r11 = v6917;

    // 0x1404ed7bd: or r15, qword ptr [rbp - 0x48]
    r15 = v6484;

    // 0x1404ed7c5: add r11, rdi
    r11 = v6931;

    // 0x1404ed7dd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3478;

    // 0x1404ed7e1: sub rcx, r8
    rcx = t118;

    // 0x1404ed7e4: imul rcx, r9
    rcx = v7000;

    // 0x1404ed7e8: mov rax, rdx
    rax = v6979;

    // 0x1404ed7ee: sub rax, rcx
    rax = t119;

    // 0x1404ed7f1: add rcx, r8
    rcx = t120;

    // 0x1404ed7f4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5555;

    // 0x1404ed7f8: sub rdi, rcx
    rdi = t121;

    // 0x1404ed7fb: mov rdx, rdi
    rdx = v7040;

    // 0x1404ed7fe: imul rdx, r10
    rdx = t122;

    // 0x1404ed802: add rcx, rdx
    rcx = t123;

    // 0x1404ed805: sub rax, rdx
    rax = t124;

    // 0x1404ed808: sub rdi, rdx
    rdi = t125;

    // 0x1404ed80b: imul rax, rbx
    rax = v7062;

    // 0x1404ed80f: add rcx, rax
    rcx = t126;

    // 0x1404ed812: sub rdi, rax
    rdi = t127;

    // 0x1404ed819: mov rax, r15
    rax = v6947;

    // 0x1404ed81c: or rax, rsi
    rax = v6925;

    // 0x1404ed827: add rdi, rcx
    rdi = v7082;

    // 0x1404ed82e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3923;

    // 0x1404ed832: or rcx, qword ptr [rbp - 0x88]
    rcx = t128;

    // 0x1404ed845: mov dl, byte ptr [rbp - 0xc]
    rdx = t129;

    // 0x1404ed84e: mov rax, r8
    rax = v6897;

    // 0x1404ed851: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3639;

    // 0x1404ed858: sub rax, rdi
    rax = t130;

    // 0x1404ed85b: or rcx, qword ptr [rbp - 0x90]
    rcx = t131;

    // 0x1404ed862: setne cl
    rcx = t132;

    // 0x1404ed865: mov r8, qword ptr [rbp - 0x138]
    r8 = v4394;

    // 0x1404ed873: or cl, dl
    rcx = t132;

    // 0x1404ed875: and cl, r12b
    rcx = t133;

    // 0x1404ed87f: setne dl
    rdx = t134;

    // 0x1404ed882: or dl, sil
    rdx = t134;

    // 0x1404ed888: movzx ecx, cl
    rcx = t135;

    // 0x1404ed88b: and ecx, edx
    rcx = t136;

    // 0x1404ed88d: or rcx, r15
    rcx = v7255;

    // 0x1404ed890: imul rcx, rax
    rcx = t137;

    // 0x1404ed894: add rcx, rdi
    rcx = t138;

    // 0x1404ed89e: mov rax, r13
    rax = v5844;

    // 0x1404ed8a1: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5568;

    // 0x1404ed8a8: or rax, r14
    rax = t139;

    // 0x1404ed8ab: lea rcx, [r14 + r13]
    rcx = t140;

    // 0x1404ed8af: mov rdx, rcx
    rdx = v7303;

    // 0x1404ed8b2: sub rcx, rax
    rcx = t141;

    // 0x1404ed8b5: mov rax, r13
    rax = v5844;

    // 0x1404ed8c5: and rdx, r8
    rdx = t142;

    // 0x1404ed8c8: mov rsi, r14
    rsi = v7294;

    // 0x1404ed8cb: shr rsi, 0x28
    rsi = t143;

    // 0x1404ed8d6: or edi, esi
    rdi = t144;

    // 0x1404ed8db: adc r13d, esi
    r13 = t145;

    // 0x1404ed8de: and rcx, r8
    rcx = t146;

    // 0x1404ed8e4: sbb r13d, edi
    r13 = t147;

    // 0x1404ed8e7: shl r13, 0x28
    r13 = t148;

    // 0x1404ed8eb: or r13, rcx
    r13 = t149;

    // 0x1404ed8f5: mov r10, qword ptr [rbp - 8]
    r10 = v5850;

    // 0x1404ed8fc: or eax, r14d
    rax = t150;

    // 0x1404ed8ff: lea esi, [r10 + r14]
    rsi = t151;

    // 0x1404ed903: mov ebx, esi
    rbx = t151;

    // 0x1404ed905: sub esi, eax
    rsi = t152;

    // 0x1404ed913: and ebx, r15d
    rbx = t153;

    // 0x1404ed916: and esi, r15d
    rsi = t154;

    // 0x1404ed919: mov rcx, r10
    rcx = v7425;

    // 0x1404ed925: mov rdx, r14
    rdx = v7294;

    // 0x1404ed928: shr rdx, 0x15
    rdx = t155;

    // 0x1404ed92c: lea r8d, [rcx + rdx]
    r8 = t156;

    // 0x1404ed930: or ecx, edx
    rcx = t157;

    // 0x1404ed937: seta r13b
    r13 = t158;

    // 0x1404ed93f: seta al
    rax = t159;

    // 0x1404ed945: add r8d, r13d
    r8 = t160;

    // 0x1404ed948: mov r9d, r8d
    r9 = t160;

    // 0x1404ed94b: sub r8d, ecx
    r8 = t161;

    // 0x1404ed94e: sub r8d, eax
    r8 = t162;

    // 0x1404ed951: mov eax, r8d
    rax = t162;

    // 0x1404ed954: shl r8, 0x15
    r8 = t163;

    // 0x1404ed958: or rsi, r8
    rsi = t164;

    // 0x1404ed95b: and r9d, r15d
    r9 = t165;

    // 0x1404ed95e: and eax, r15d
    rax = t166;

    // 0x1404ed961: mov r8d, eax
    r8 = t166;

    // 0x1404ed964: mov r12, r14
    r12 = v7294;

    // 0x1404ed967: shr r12, 0x2a
    r12 = t167;

    // 0x1404ed97b: lea eax, [r10 + r12]
    rax = t168;

    // 0x1404ed97f: or r10d, r12d
    r10 = t169;

    // 0x1404ed988: seta r11b
    r11 = t170;

    // 0x1404ed990: add edx, r13d
    rdx = t171;

    // 0x1404ed99b: sete bl
    rbx = t172;

    // 0x1404ed99e: mov edi, ebx
    rdi = t173;

    // 0x1404ed9a0: and edi, r13d
    rdi = t174;

    // 0x1404ed9a3: or edi, r11d
    rdi = t175;

    // 0x1404ed9ac: seta r13b
    r13 = t176;

    // 0x1404ed9b0: mov r9d, dword ptr [rbp - 0xc]
    r9 = t177;

    // 0x1404ed9b4: add ecx, r9d
    rcx = t178;

    // 0x1404ed9b7: neg ecx
    rcx = t179;

    // 0x1404ed9c2: sete r8b
    r8 = t180;

    // 0x1404ed9d0: and rdx, rsi
    rdx = t181;

    // 0x1404ed9d3: mov esi, r8d
    rsi = t182;

    // 0x1404ed9d6: and esi, r9d
    rsi = t183;

    // 0x1404ed9d9: or esi, r13d
    rsi = t184;

    // 0x1404ed9dc: add eax, edi
    rax = t185;

    // 0x1404ed9de: mov r9d, eax
    r9 = t185;

    // 0x1404ed9e1: and r9d, r15d
    r9 = t186;

    // 0x1404ed9e4: sub eax, r10d
    rax = t187;

    // 0x1404ed9e7: sub eax, esi
    rax = t188;

    // 0x1404ed9e9: and r15d, eax
    r15 = t189;

    // 0x1404ed9ec: shl rax, 0x2a
    rax = t190;

    // 0x1404ed9f0: or rdx, rax
    rdx = t191;

    // 0x1404ed9f3: mov rax, qword ptr [rbp - 8]
    rax = v5850;

    // 0x1404ed9fb: shr r14, 0x3f
    r14 = t192;

    // 0x1404ed9ff: mov ecx, r14d
    rcx = t193;

    // 0x1404eda02: xor cl, al
    rcx = t194;

    // 0x1404eda04: or r14b, al
    r14 = v7881;

    // 0x1404eda07: xor r14b, cl
    r14 = t195;

    // 0x1404eda11: seta cl
    rcx = t196;

    // 0x1404eda14: and bl, byte ptr [rbp - 0x80]
    rbx = t197;

    // 0x1404eda17: or r11b, bl
    r11 = t198;

    // 0x1404eda1a: add edi, r12d
    rdi = t199;

    // 0x1404eda23: sete al
    rax = t200;

    // 0x1404eda26: and al, r11b
    rax = t201;

    // 0x1404eda29: or al, cl
    rax = t202;

    // 0x1404eda2b: xor al, r14b
    rax = t203;

    // 0x1404eda31: mov r12, qword ptr [rbp - 0x30]
    r12 = v3052;

    // 0x1404eda35: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6731;

    // 0x1404eda3d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6958;

    // 0x1404eda46: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7133;

    // 0x1404eda4f: seta cl
    rcx = t204;

    // 0x1404eda52: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7273;

    // 0x1404eda61: and r8b, byte ptr [rbp - 0xc]
    r8 = t205;

    // 0x1404eda65: or r13b, r8b
    r13 = t206;

    // 0x1404eda68: add esi, r10d
    rsi = t207;

    // 0x1404eda6b: neg esi
    rsi = t208;

    // 0x1404eda73: sete bl
    rbx = t209;

    // 0x1404eda76: and bl, r13b
    rbx = t210;

    // 0x1404eda79: or bl, cl
    rbx = t211;

    // 0x1404eda7b: xor bl, al
    rbx = t212;

    // 0x1404eda7d: movzx eax, bl
    rax = t213;

    // 0x1404eda80: shl rax, 0x3f
    rax = t214;

    // 0x1404eda84: btr rdx, 0x3f
    rdx = t215;

    // 0x1404eda89: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7407;

    // 0x1404eda90: sub rdx, rcx
    rdx = t216;

    // 0x1404eda93: add rdx, rax
    rdx = t217;

    // 0x1404eda96: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3951;

    // 0x1404eda9d: imul rdx, r13
    rdx = v8125;

    // 0x1404edaa1: mov rax, qword ptr [rbp - 0x18]
    rax = v6979;

    // 0x1404edaa5: sub rax, rcx
    rax = t218;

    // 0x1404edaa8: add rcx, rdx
    rcx = t219;

    // 0x1404edaab: mov r8, qword ptr [rbp - 0x130]
    r8 = v5581;

    // 0x1404edab2: sub r8, rcx
    r8 = t220;

    // 0x1404edab5: mov rsi, r8
    rsi = v8159;

    // 0x1404edab8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4091;

    // 0x1404edabf: imul rsi, rdi
    rsi = t221;

    // 0x1404edac3: sub rax, rsi
    rax = t222;

    // 0x1404edac6: sub rax, rdx
    rax = t223;

    // 0x1404edac9: sub r8, rsi
    r8 = t224;

    // 0x1404edacc: add rsi, rcx
    rsi = t225;

    // 0x1404edacf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4435;

    // 0x1404edad6: imul rax, rbx
    rax = v8183;

    // 0x1404edada: sub r8, rax
    r8 = t226;

    // 0x1404edadd: add rsi, rax
    rsi = t227;

    // 0x1404edae5: add rsi, r8
    rsi = v8221;

    // 0x1404edaf0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3183;

    // 0x1404edaf7: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3239;

    // 0x1404edb01: mov r10, rdi
    r10 = v8169;

    // 0x1404edb04: mov r9, rdi
    r9 = v8169;

    // 0x1404edb07: or r10, r13
    r10 = t228;

    // 0x1404edb0a: mov rax, r10
    rax = v8268;

    // 0x1404edb0d: imul rax, rcx
    rax = t229;

    // 0x1404edb11: add rdx, rax
    rdx = t230;

    // 0x1404edb14: sub rcx, rax
    rcx = t231;

    // 0x1404edb17: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5903;

    // 0x1404edb1b: sub rsi, rdx
    rsi = t232;

    // 0x1404edb1e: imul rsi, rbx
    rsi = v8299;

    // 0x1404edb22: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6184;

    // 0x1404edb26: sub rdi, rdx
    rdi = t233;

    // 0x1404edb29: lea rax, [rdx + rsi]
    rax = t234;

    // 0x1404edb2d: sub rcx, rsi
    rcx = t235;

    // 0x1404edb30: sub rdi, rsi
    rdi = t236;

    // 0x1404edb33: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4585;

    // 0x1404edb3e: add rax, rcx
    rax = v8321;

    // 0x1404edb41: sub rdi, rcx
    rdi = v8331;

    // 0x1404edb49: add rdi, rax
    rdi = v8345;

    // 0x1404edb54: mov rax, qword ptr [rbp - 0xd0]
    rax = v3054;

    // 0x1404edb75: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3130;

    // 0x1404edb98: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3621;

    // 0x1404edbbb: add r15, r14
    r15 = v8457;

    // 0x1404edbbe: imul r15, r13
    r15 = v8459;

    // 0x1404edbd2: imul rsi, r9
    rsi = t237;

    // 0x1404edbd6: sub r14, rsi
    r14 = t238;

    // 0x1404edbd9: add rcx, r14
    rcx = t239;

    // 0x1404edbdc: imul rcx, rbx
    rcx = v8501;

    // 0x1404edbe0: sub r14, rcx
    r14 = t240;

    // 0x1404edbed: add rdi, r14
    rdi = t241;

    // 0x1404edbf0: mov rax, r8
    rax = v8339;

    // 0x1404edbf7: sub r14, rdi
    r14 = v8513;

    // 0x1404edc04: add r8, r14
    r8 = t242;

    // 0x1404edc07: mov r9, qword ptr [rbp - 0x48]
    r9 = v6484;

    // 0x1404edc0f: or r9, rbx
    r9 = v8207;

    // 0x1404edc12: or r9, rax
    r9 = v8561;

    // 0x1404edc15: or r9, r10
    r9 = t243;

    // 0x1404edc18: mov r10, qword ptr [rbp - 0x158]
    r10 = v5594;

    // 0x1404edc1f: sub r10, r11
    r10 = t244;

    // 0x1404edc22: mov r12, qword ptr [rbp - 0x58]
    r12 = v6591;

    // 0x1404edc26: or r9, r12
    r9 = v8575;

    // 0x1404edc29: imul r10, r9
    r10 = t245;

    // 0x1404edc2d: add r10, r11
    r10 = t246;

    // 0x1404edc30: mov rax, qword ptr [rbp - 0x30]
    rax = v3052;

    // 0x1404edc45: imul r10, r9
    r10 = t247;

    // 0x1404edc53: add r9, r10
    r9 = t248;

    // 0x1404edc56: imul r9, qword ptr [rbp - 0x50]
    r9 = t249;

    // 0x1404edc62: mov r10, qword ptr [rbp - 0x38]
    r10 = v6025;

    // 0x1404edc66: mov rbx, qword ptr [rbp - 8]
    rbx = v5850;

    // 0x1404edc71: lea r9, [r10 + rbx]
    r9 = v8659;

    // 0x1404edc75: mov r13, r10
    r13 = v8669;

    // 0x1404edc78: mov r11, qword ptr [rbp - 0x160]
    r11 = v5620;

    // 0x1404edc7f: sub r11, r9
    r11 = t250;

    // 0x1404edc82: mov r10, r11
    r10 = v8679;

    // 0x1404edc85: imul r10, qword ptr [rbp - 0xb0]
    r10 = t251;

    // 0x1404edc8d: mov rax, qword ptr [rbp - 0x18]
    rax = v6979;

    // 0x1404edc94: sub rax, r13
    rax = v8695;

    // 0x1404edc97: sub rax, r10
    rax = t252;

    // 0x1404edc9a: imul rax, qword ptr [rbp - 0xa8]
    rax = v8711;

    // 0x1404edca2: add r9, r10
    r9 = t253;

    // 0x1404edca5: sub r11, r10
    r11 = t254;

    // 0x1404edca8: add r9, rax
    r9 = t255;

    // 0x1404edcab: sub r11, rax
    r11 = t256;

    // 0x1404edcb3: add r11, r9
    r11 = v8739;

    // 0x1404edcb6: mov rax, qword ptr [rbp - 0x30]
    rax = v3052;

    // 0x1404edcc1: sub r14, r8
    r14 = v8537;

    // 0x1404edcce: add r9, r14
    r9 = t257;

    // 0x1404edcd5: add rdx, qword ptr [rbp - 0xe0]
    rdx = v4733;

    // 0x1404edcdf: add rdx, rsi
    rdx = t258;

    // 0x1404edce2: add rdx, rcx
    rdx = t259;

    // 0x1404edce5: add rdx, rdi
    rdx = v8826;

    // 0x1404edce8: add rdx, r8
    rdx = v8834;

    // 0x1404edceb: add rdx, r9
    rdx = v8842;

    // 0x1404edcf8: add rcx, rdx
    rcx = t260;

    // 0x1404edcfb: add rcx, qword ptr [rbp - 0x20]
    rcx = t261;

    // 0x1404edcff: mov r12, rax
    r12 = v8767;

    // 0x1404edd09: pop rbp
    rbp = v2057;

    // 0x14039463e: mov rsp, r12
    rsp = v8876;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7998;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8011;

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
    rsi = v8026;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8233;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8365;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8605;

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
    rbx = v8642;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8759;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039464e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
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
    *(uint8_t*)0x7fff001fee77 = t269;
    *(uint8_t*)0x7fff001fee76 = t270;
    *(uint8_t*)0x7fff001fee75 = t271;
    *(uint8_t*)0x7fff001fee74 = t272;
    *(uint8_t*)0x7fff001fee73 = t273;
    *(uint8_t*)0x7fff001fee72 = t274;
    *(uint8_t*)0x7fff001fee71 = t275;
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
    *(uint8_t*)0x7fff001fee97 = t276;
    *(uint8_t*)0x7fff001fee96 = t277;
    *(uint8_t*)0x7fff001fee95 = t278;
    *(uint8_t*)0x7fff001fee94 = t279;
    *(uint8_t*)0x7fff001fee93 = t280;
    *(uint8_t*)0x7fff001fee92 = t281;
    *(uint8_t*)0x7fff001fee91 = t282;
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
    *(uint8_t*)0x7fff001feecf = t283;
    *(uint8_t*)0x7fff001feece = t284;
    *(uint8_t*)0x7fff001feecd = t285;
    *(uint8_t*)0x7fff001feecc = t286;
    *(uint8_t*)0x7fff001feecb = t287;
    *(uint8_t*)0x7fff001feeca = t288;
    *(uint8_t*)0x7fff001feec9 = t289;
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
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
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
    *(uint8_t*)0x7fff001fef2f = t297;
    *(uint8_t*)0x7fff001fef2e = t298;
    *(uint8_t*)0x7fff001fef2d = t299;
    *(uint8_t*)0x7fff001fef2c = t300;
    *(uint8_t*)0x7fff001fef2b = t301;
    *(uint8_t*)0x7fff001fef2a = t302;
    *(uint8_t*)0x7fff001fef29 = t303;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t304;
    *(uint8_t*)0x7fff001fef3e = t305;
    *(uint8_t*)0x7fff001fef3d = t306;
    *(uint8_t*)0x7fff001fef3c = t307;
    *(uint8_t*)0x7fff001fef3b = t308;
    *(uint8_t*)0x7fff001fef3a = t309;
    *(uint8_t*)0x7fff001fef39 = t310;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t311;
    *(uint8_t*)0x7fff001fef46 = t312;
    *(uint8_t*)0x7fff001fef45 = t313;
    *(uint8_t*)0x7fff001fef44 = t314;
    *(uint8_t*)0x7fff001fef43 = t315;
    *(uint8_t*)0x7fff001fef42 = t316;
    *(uint8_t*)0x7fff001fef41 = t317;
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
    *(uint8_t*)0x7fff001fef67 = t318;
    *(uint8_t*)0x7fff001fef66 = t319;
    *(uint8_t*)0x7fff001fef65 = t320;
    *(uint8_t*)0x7fff001fef64 = t321;
    *(uint8_t*)0x7fff001fef63 = t322;
    *(uint8_t*)0x7fff001fef62 = t323;
    *(uint8_t*)0x7fff001fef61 = t324;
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
    *(uint8_t*)0x7fff001fef97 = t325;
    *(uint8_t*)0x7fff001fef96 = t326;
    *(uint8_t*)0x7fff001fef95 = t327;
    *(uint8_t*)0x7fff001fef94 = t328;
    *(uint8_t*)0x7fff001fef93 = t329;
    *(uint8_t*)0x7fff001fef92 = t330;
    *(uint8_t*)0x7fff001fef91 = t331;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t332;
    *(uint8_t*)0x7fff001fef9e = t333;
    *(uint8_t*)0x7fff001fef9d = t334;
    *(uint8_t*)0x7fff001fef9c = t335;
    *(uint8_t*)0x7fff001fef9b = t336;
    *(uint8_t*)0x7fff001fef9a = t337;
    *(uint8_t*)0x7fff001fef99 = t338;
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
    *(uint8_t*)0x7fff001fefb7 = t339;
    *(uint8_t*)0x7fff001fefb6 = t340;
    *(uint8_t*)0x7fff001fefb5 = t341;
    *(uint8_t*)0x7fff001fefb4 = t342;
    *(uint8_t*)0x7fff001fefb3 = t343;
    *(uint8_t*)0x7fff001fefb2 = t344;
    *(uint8_t*)0x7fff001fefb1 = t345;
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

    // 0x140416325: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412b6a5a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412b6a6b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x8a;
    *(uint8_t*)0x7fff001fefde = 0x9f;
    *(uint8_t*)0x7fff001fefdd = 0xeb;
    *(uint8_t*)0x7fff001fefdc = 0x43;
    *(uint8_t*)0x7fff001fefdb = 0xf0;
    *(uint8_t*)0x7fff001fefda = 0xfb;
    *(uint8_t*)0x7fff001fefd9 = 0xd0;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404eca57: push rbp
    *(uint8_t*)0x7fff001fee37 = t318;
    *(uint8_t*)0x7fff001fee36 = t319;
    *(uint8_t*)0x7fff001fee35 = t320;
    *(uint8_t*)0x7fff001fee34 = t321;
    *(uint8_t*)0x7fff001fee33 = t322;
    *(uint8_t*)0x7fff001fee32 = t323;
    *(uint8_t*)0x7fff001fee31 = t324;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404eca8c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x47716b550cd22eb9;

    // 0x1404eca9f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x47716b550cd22eba;

    // 0x1404ecaa8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2838;

    // 0x1404ecab9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2857;

    // 0x1404ecabd: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1404ecae5: cmp r13, r9
    *(bytes<0>*)<sym> = 0x92b7314b3207d5b;

    // 0x1404ecafb: cmp r13, r9
    *(bytes<0>*)<sym> = 0x92b7314b3207d5c;

    // 0x1404ecb28: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2944;

    // 0x1404ecb38: cmp r13, r9
    *(bytes<0>*)<sym> = 0x93fea258e124e444;

    // 0x1404ecb3e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3015;

    // 0x1404ecb5f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3076;

    // 0x1404ecb6d: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3054;

    // 0x1404ecb7a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3110;

    // 0x1404ecb88: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3130;

    // 0x1404ecb9a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1404ecc5b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3183;

    // 0x1404ecc9e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v3052;

    // 0x1404ecca9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t346;
    *(uint8_t*)0x7fff001fedf6 = t347;
    *(uint8_t*)0x7fff001fedf5 = t348;
    *(uint8_t*)0x7fff001fedf4 = t349;
    *(uint8_t*)0x7fff001fedf3 = t350;
    *(uint8_t*)0x7fff001fedf2 = t351;
    *(uint8_t*)0x7fff001fedf1 = t352;
    *(uint64_t*)0x7fff001fedf0 = v3478;

    // 0x1404eccad: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3239;

    // 0x1404eccbe: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t353;
    *(uint8_t*)0x7fff001fedfe = t354;
    *(uint8_t*)0x7fff001fedfd = t355;
    *(uint8_t*)0x7fff001fedfc = t356;
    *(uint8_t*)0x7fff001fedfb = t357;
    *(uint8_t*)0x7fff001fedfa = t358;
    *(uint8_t*)0x7fff001fedf9 = t359;
    *(uint64_t*)0x7fff001fedf8 = v3514;

    // 0x1404ecd03: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb311fa9834190def;

    // 0x1404ecd11: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3621;

    // 0x1404ecd8a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t360;
    *(uint8_t*)0x7fff001feda6 = t361;
    *(uint8_t*)0x7fff001feda5 = t362;
    *(uint8_t*)0x7fff001feda4 = t363;
    *(uint8_t*)0x7fff001feda3 = t364;
    *(uint8_t*)0x7fff001feda2 = t365;
    *(uint8_t*)0x7fff001feda1 = t366;
    *(uint64_t*)0x7fff001feda0 = v3752;

    // 0x1404ecdcd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t367;
    *(uint8_t*)0x7fff001fedae = t368;
    *(uint8_t*)0x7fff001fedad = t369;
    *(uint8_t*)0x7fff001fedac = t370;
    *(uint8_t*)0x7fff001fedab = t371;
    *(uint8_t*)0x7fff001fedaa = t372;
    *(uint8_t*)0x7fff001feda9 = t373;
    *(uint64_t*)0x7fff001feda8 = v3832;

    // 0x1404ecde4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t374;
    *(uint8_t*)0x7fff001fece6 = t375;
    *(uint8_t*)0x7fff001fece5 = t376;
    *(uint8_t*)0x7fff001fece4 = t377;
    *(uint8_t*)0x7fff001fece3 = t378;
    *(uint8_t*)0x7fff001fece2 = t379;
    *(uint8_t*)0x7fff001fece1 = t380;
    *(uint64_t*)0x7fff001fece0 = v3639;

    // 0x1404ece1d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t381;
    *(uint8_t*)0x7fff001fedb6 = t382;
    *(uint8_t*)0x7fff001fedb5 = t383;
    *(uint8_t*)0x7fff001fedb4 = t384;
    *(uint8_t*)0x7fff001fedb3 = t385;
    *(uint8_t*)0x7fff001fedb2 = t386;
    *(uint8_t*)0x7fff001fedb1 = t387;
    *(uint64_t*)0x7fff001fedb0 = v3923;

    // 0x1404ece2e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3951;

    // 0x1404ece93: and eax, esi
    *(bytes<0>*)<sym> = t388;

    // 0x1404ece95: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t389;
    *(uint8_t*)0x7fff001fed86 = t390;
    *(uint8_t*)0x7fff001fed85 = t391;
    *(uint8_t*)0x7fff001fed84 = t392;
    *(uint8_t*)0x7fff001fed83 = t393;
    *(uint8_t*)0x7fff001fed82 = t394;
    *(uint8_t*)0x7fff001fed81 = t395;
    *(uint64_t*)0x7fff001fed80 = v4091;

    // 0x1404ecf3a: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xba;
    *(uint8_t*)0x7fff001fecf6 = 0x2f;
    *(uint8_t*)0x7fff001fecf5 = 0x55;
    *(uint8_t*)0x7fff001fecf4 = 0xb4;
    *(uint8_t*)0x7fff001fecf3 = 0xd0;
    *(uint8_t*)0x7fff001fecf2 = 0xad;
    *(uint8_t*)0x7fff001fecf1 = 0x73;
    *(uint64_t*)0x7fff001fecf0 = v4276;

    // 0x1404ecf80: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x52;
    *(uint8_t*)0x7fff001fecee = 0xd5;
    *(uint8_t*)0x7fff001feced = 0xae;
    *(uint8_t*)0x7fff001fecec = 0x83;
    *(uint8_t*)0x7fff001feceb = 0x5a;
    *(uint8_t*)0x7fff001fecea = 0xbd;
    *(uint8_t*)0x7fff001fece9 = 0xc2;
    *(uint64_t*)0x7fff001fece8 = v4354;

    // 0x1404ecfa1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x2c;
    *(uint8_t*)0x7fff001fecfe = 0xa8;
    *(uint8_t*)0x7fff001fecfd = 0x2d;
    *(uint8_t*)0x7fff001fecfc = 0x61;
    *(uint8_t*)0x7fff001fecfb = 0x9b;
    *(uint8_t*)0x7fff001fecfa = 0x4f;
    *(uint8_t*)0x7fff001fecf9 = 0x92;
    *(uint64_t*)0x7fff001fecf8 = v4394;

    // 0x1404ecfc1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4435;

    // 0x1404ed00c: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t396;
    *(uint8_t*)0x7fff001fed16 = t397;
    *(uint8_t*)0x7fff001fed15 = t398;
    *(uint8_t*)0x7fff001fed14 = t399;
    *(uint8_t*)0x7fff001fed13 = t400;
    *(uint8_t*)0x7fff001fed12 = t401;
    *(uint8_t*)0x7fff001fed11 = t402;
    *(uint64_t*)0x7fff001fed10 = v4163;

    // 0x1404ed016: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t403;
    *(uint8_t*)0x7fff001fed0e = t404;
    *(uint8_t*)0x7fff001fed0d = t405;
    *(uint8_t*)0x7fff001fed0c = t406;
    *(uint8_t*)0x7fff001fed0b = t407;
    *(uint8_t*)0x7fff001fed0a = t408;
    *(uint8_t*)0x7fff001fed09 = t409;
    *(uint64_t*)0x7fff001fed08 = v4452;

    // 0x1404ed02f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4585;

    // 0x1404ed03a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4603;

    // 0x1404ed044: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t410;
    *(uint8_t*)0x7fff001fedde = t411;
    *(uint8_t*)0x7fff001feddd = t412;
    *(uint8_t*)0x7fff001feddc = t413;
    *(uint8_t*)0x7fff001feddb = t414;
    *(uint8_t*)0x7fff001fedda = t415;
    *(uint8_t*)0x7fff001fedd9 = t416;
    *(uint64_t*)0x7fff001fedd8 = v4626;

    // 0x1404ed052: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t417;
    *(uint8_t*)0x7fff001fedce = t418;
    *(uint8_t*)0x7fff001fedcd = t419;
    *(uint8_t*)0x7fff001fedcc = t420;
    *(uint8_t*)0x7fff001fedcb = t421;
    *(uint8_t*)0x7fff001fedca = t422;
    *(uint8_t*)0x7fff001fedc9 = t423;
    *(uint64_t*)0x7fff001fedc8 = v4649;

    // 0x1404ed067: cmp rcx, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x58;

    // 0x1404ed083: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4704;

    // 0x1404ed0c2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v4733;

    // 0x1404ed0cc: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4790;

    // 0x1404ed124: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4899;

    // 0x1404ed23b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x69;
    *(uint8_t*)0x7fff001fed2e = 0xdb;
    *(uint8_t*)0x7fff001fed2d = 0xb1;
    *(uint8_t*)0x7fff001fed2c = 0x8d;
    *(uint8_t*)0x7fff001fed2b = 0x52;
    *(uint8_t*)0x7fff001fed2a = 0xac;
    *(uint8_t*)0x7fff001fed29 = 0x85;
    *(uint64_t*)0x7fff001fed28 = v5219;

    // 0x1404ed24f: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x8a;
    *(uint8_t*)0x7fff001fed26 = 0x9f;
    *(uint8_t*)0x7fff001fed25 = 0xeb;
    *(uint8_t*)0x7fff001fed24 = 0x43;
    *(uint8_t*)0x7fff001fed23 = 0xf0;
    *(uint8_t*)0x7fff001fed22 = 0xfb;
    *(uint8_t*)0x7fff001fed21 = 0xd0;
    *(uint64_t*)0x7fff001fed20 = v4827;

    // 0x1404ed26d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x1f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xe8;
    *(uint64_t*)0x7fff001fed40 = v5283;

    // 0x1404ed278: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x41;
    *(uint8_t*)0x7fff001fed36 = 0x52;
    *(uint8_t*)0x7fff001fed35 = 0x10;
    *(uint8_t*)0x7fff001fed34 = 0x83;
    *(uint8_t*)0x7fff001fed33 = 0xc8;
    *(uint8_t*)0x7fff001fed32 = 0xc2;
    *(uint8_t*)0x7fff001fed31 = 0x52;
    *(uint64_t*)0x7fff001fed30 = v5298;

    // 0x1404ed31f: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1404ed331: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed33b: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t424;
    *(uint8_t*)0x7fff001fed1e = t425;
    *(uint8_t*)0x7fff001fed1d = t426;
    *(uint8_t*)0x7fff001fed1c = t427;
    *(uint8_t*)0x7fff001fed1b = t428;
    *(uint8_t*)0x7fff001fed1a = t429;
    *(uint8_t*)0x7fff001fed19 = t430;
    *(uint64_t*)0x7fff001fed18 = v5542;

    // 0x1404ed346: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t431;
    *(uint8_t*)0x7fff001fee0e = t432;
    *(uint8_t*)0x7fff001fee0d = t433;
    *(uint8_t*)0x7fff001fee0c = t434;
    *(uint8_t*)0x7fff001fee0b = t435;
    *(uint8_t*)0x7fff001fee0a = t436;
    *(uint8_t*)0x7fff001fee09 = t437;
    *(uint64_t*)0x7fff001fee08 = v5555;

    // 0x1404ed34e: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t438;
    *(uint8_t*)0x7fff001fed7e = t439;
    *(uint8_t*)0x7fff001fed7d = t440;
    *(uint8_t*)0x7fff001fed7c = t441;
    *(uint8_t*)0x7fff001fed7b = t442;
    *(uint8_t*)0x7fff001fed7a = t443;
    *(uint8_t*)0x7fff001fed79 = t444;
    *(uint64_t*)0x7fff001fed78 = v5568;

    // 0x1404ed35c: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t445;
    *(uint8_t*)0x7fff001fed06 = t446;
    *(uint8_t*)0x7fff001fed05 = t447;
    *(uint8_t*)0x7fff001fed04 = t448;
    *(uint8_t*)0x7fff001fed03 = t449;
    *(uint8_t*)0x7fff001fed02 = t450;
    *(uint8_t*)0x7fff001fed01 = t451;
    *(uint64_t*)0x7fff001fed00 = v5581;

    // 0x1404ed36a: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t452;
    *(uint8_t*)0x7fff001fecde = t453;
    *(uint8_t*)0x7fff001fecdd = t454;
    *(uint8_t*)0x7fff001fecdc = t455;
    *(uint8_t*)0x7fff001fecdb = t456;
    *(uint8_t*)0x7fff001fecda = t457;
    *(uint8_t*)0x7fff001fecd9 = t458;
    *(uint64_t*)0x7fff001fecd8 = v5594;

    // 0x1404ed378: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t459;
    *(uint8_t*)0x7fff001fede6 = t460;
    *(uint8_t*)0x7fff001fede5 = t461;
    *(uint8_t*)0x7fff001fede4 = t462;
    *(uint8_t*)0x7fff001fede3 = t463;
    *(uint8_t*)0x7fff001fede2 = t464;
    *(uint8_t*)0x7fff001fede1 = t465;
    *(uint64_t*)0x7fff001fede0 = v5607;

    // 0x1404ed383: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t466;
    *(uint8_t*)0x7fff001fecd6 = t467;
    *(uint8_t*)0x7fff001fecd5 = t468;
    *(uint8_t*)0x7fff001fecd4 = t469;
    *(uint8_t*)0x7fff001fecd3 = t470;
    *(uint8_t*)0x7fff001fecd2 = t471;
    *(uint8_t*)0x7fff001fecd1 = t472;
    *(uint64_t*)0x7fff001fecd0 = v5620;

    // 0x1404ed39c: mov qword ptr [r9 + r13], r12
    *(uint8_t*)0x7fff001ff027 = t473;
    *(uint8_t*)0x7fff001ff026 = t474;
    *(uint8_t*)0x7fff001ff025 = t475;
    *(uint8_t*)0x7fff001ff024 = t476;
    *(uint8_t*)0x7fff001ff023 = t477;
    *(uint8_t*)0x7fff001ff022 = t478;
    *(uint8_t*)0x7fff001ff021 = t479;
    *(uint64_t*)0x7fff001ff020 = v5637;

    // 0x1404ed3a0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xd2424a;

    // 0x1404ed3e3: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed3f2: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed406: mov word ptr [r10 + r9], r15w
    *(uint8_t*)0x7fff001fecb9 = 0xc3;
    *(uint8_t*)0x7fff001fecb8 = 0x63;
    *(uint16_t*)0x7fff001fecb8 = 0xc363;

    // 0x1404ed410: cmp edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x1aa8f1c;

    // 0x1404ed437: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = v5850;

    // 0x1404ed45a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x13;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0x55;
    *(uint8_t*)0x7fff001fedbc = 0x1e;
    *(uint8_t*)0x7fff001fedbb = 0x38;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0x42;
    *(uint64_t*)0x7fff001fedb8 = v5903;

    // 0x1404ed4e2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0xc3;
    *(uint64_t*)0x7fff001fedf8 = v6025;

    // 0x1404ed531: cmp rsi, rdi
    *(bytes<0>*)<sym> = v6109;

    // 0x1404ed53a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed54c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xbb;
    *(uint8_t*)0x7fff001fedc6 = 0x7b;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0xad;
    *(uint8_t*)0x7fff001fedc3 = 0xc3;
    *(uint8_t*)0x7fff001fedc2 = 0x7b;
    *(uint8_t*)0x7fff001fedc1 = 0xaa;
    *(uint64_t*)0x7fff001fedc0 = v6184;

    // 0x1404ed57b: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v6242;

    // 0x1404ed653: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6484;

    // 0x1404ed69d: cmp r9, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x1404ed716: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6591;

    // 0x1404ed71d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t481;
    *(uint8_t*)0x7fff001fee16 = t482;
    *(uint8_t*)0x7fff001fee15 = t483;
    *(uint8_t*)0x7fff001fee14 = t484;
    *(uint8_t*)0x7fff001fee13 = t485;
    *(uint8_t*)0x7fff001fee12 = t486;
    *(uint8_t*)0x7fff001fee11 = t487;
    *(uint64_t*)0x7fff001fee10 = v6731;

    // 0x1404ed7c8: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t488;
    *(uint8_t*)0x7fff001fedd6 = t489;
    *(uint8_t*)0x7fff001fedd5 = t490;
    *(uint8_t*)0x7fff001fedd4 = t491;
    *(uint8_t*)0x7fff001fedd3 = t492;
    *(uint8_t*)0x7fff001fedd2 = t493;
    *(uint8_t*)0x7fff001fedd1 = t494;
    *(uint64_t*)0x7fff001fedd0 = v6958;

    // 0x1404ed7d9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6979;

    // 0x1404ed815: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6947;

    // 0x1404ed81f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7111;

    // 0x1404ed82a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t495;
    *(uint8_t*)0x7fff001fee0e = t496;
    *(uint8_t*)0x7fff001fee0d = t497;
    *(uint8_t*)0x7fff001fee0c = t498;
    *(uint8_t*)0x7fff001fee0b = t499;
    *(uint8_t*)0x7fff001fee0a = t500;
    *(uint8_t*)0x7fff001fee09 = t501;
    *(uint64_t*)0x7fff001fee08 = v7133;

    // 0x1404ed888: movzx ecx, cl
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x1404ed88b: and ecx, edx
    *(bytes<0>*)<sym> = t504;

    // 0x1404ed897: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t505;
    *(uint8_t*)0x7fff001fed9e = t506;
    *(uint8_t*)0x7fff001fed9d = t507;
    *(uint8_t*)0x7fff001fed9c = t508;
    *(uint8_t*)0x7fff001fed9b = t509;
    *(uint8_t*)0x7fff001fed9a = t510;
    *(uint8_t*)0x7fff001fed99 = t511;
    *(uint64_t*)0x7fff001fed98 = v7273;

    // 0x1404ed8d6: or edi, esi
    *(bytes<0>*)<sym> = t512;

    // 0x1404ed8d8: cmp rdx, rax
    *(bytes<0>*)<sym> = t513;

    // 0x1404ed8db: adc r13d, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1404ed8e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x1404ed8e4: sbb r13d, edi
    *(bytes<0>*)<sym> = t516;

    // 0x1404ed8ee: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t517;
    *(uint8_t*)0x7fff001feda6 = t518;
    *(uint8_t*)0x7fff001feda5 = t519;
    *(uint8_t*)0x7fff001feda4 = t520;
    *(uint8_t*)0x7fff001feda3 = t521;
    *(uint8_t*)0x7fff001feda2 = t522;
    *(uint8_t*)0x7fff001feda1 = t523;
    *(uint64_t*)0x7fff001feda0 = v7407;

    // 0x1404ed8fc: or eax, r14d
    *(bytes<0>*)<sym> = t524;

    // 0x1404ed8ff: lea esi, [r10 + r14]
    *(bytes<0>*)<sym> = t525;

    // 0x1404ed905: sub esi, eax
    *(bytes<0>*)<sym> = t526;

    // 0x1404ed913: and ebx, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x1404ed916: and esi, r15d
    *(bytes<0>*)<sym> = t528;

    // 0x1404ed92c: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t529;

    // 0x1404ed930: or ecx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x1404ed935: cmp eax, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1404ed93d: cmp esi, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x1404ed942: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint32_t*)0x7fff001fee24 = t533;

    // 0x1404ed945: add r8d, r13d
    *(bytes<0>*)<sym> = t534;

    // 0x1404ed94b: sub r8d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x1404ed94e: sub r8d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x1404ed95b: and r9d, r15d
    *(bytes<0>*)<sym> = t537;

    // 0x1404ed95e: and eax, r15d
    *(bytes<0>*)<sym> = t538;

    // 0x1404ed975: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1404ed97b: lea eax, [r10 + r12]
    *(bytes<0>*)<sym> = t539;

    // 0x1404ed97f: or r10d, r12d
    *(bytes<0>*)<sym> = t539;

    // 0x1404ed985: cmp edi, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x1404ed98c: mov dword ptr [rbp - 0x80], r13d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t541;

    // 0x1404ed990: add edx, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x1404ed995: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t543;

    // 0x1404ed99e: mov edi, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x1404ed9a0: and edi, r13d
    *(bytes<0>*)<sym> = t545;

    // 0x1404ed9a3: or edi, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x1404ed9a9: cmp r8d, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x1404ed9b0: mov r9d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t533;

    // 0x1404ed9b4: add ecx, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x1404ed9b7: neg ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1404ed9bc: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t550;

    // 0x1404ed9d3: mov esi, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x1404ed9d6: and esi, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x1404ed9d9: or esi, r13d
    *(bytes<0>*)<sym> = t553;

    // 0x1404ed9dc: add eax, edi
    *(bytes<0>*)<sym> = t554;

    // 0x1404ed9e1: and r9d, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x1404ed9e4: sub eax, r10d
    *(bytes<0>*)<sym> = t556;

    // 0x1404ed9e7: sub eax, esi
    *(bytes<0>*)<sym> = t557;

    // 0x1404ed9e9: and r15d, eax
    *(bytes<0>*)<sym> = t558;

    // 0x1404ed9ff: mov ecx, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x1404eda0a: cmp dword ptr [rbp - 0x88], r9d
    *(bytes<0>*)<sym> = t560;

    // 0x1404eda1a: add edi, r12d
    *(bytes<0>*)<sym> = t561;

    // 0x1404eda1d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t562;

    // 0x1404eda2e: cmp r15d, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x1404eda39: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v7985;

    // 0x1404eda41: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v7998;

    // 0x1404eda4a: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t578;
    *(uint8_t*)0x7fff001fee76 = t579;
    *(uint8_t*)0x7fff001fee75 = t580;
    *(uint8_t*)0x7fff001fee74 = t581;
    *(uint8_t*)0x7fff001fee73 = t582;
    *(uint8_t*)0x7fff001fee72 = t583;
    *(uint8_t*)0x7fff001fee71 = t584;
    *(uint64_t*)0x7fff001fee70 = v8011;

    // 0x1404eda59: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t585;
    *(uint8_t*)0x7fff001feece = t586;
    *(uint8_t*)0x7fff001feecd = t587;
    *(uint8_t*)0x7fff001feecc = t588;
    *(uint8_t*)0x7fff001feecb = t589;
    *(uint8_t*)0x7fff001feeca = t590;
    *(uint8_t*)0x7fff001feec9 = t591;
    *(uint64_t*)0x7fff001feec8 = v8026;

    // 0x1404eda68: add esi, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x1404eda6b: neg esi
    *(bytes<0>*)<sym> = t593;

    // 0x1404eda6d: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t594;

    // 0x1404eda7d: movzx eax, bl
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x1404edae8: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t597;
    *(uint8_t*)0x7fff001fef2e = t598;
    *(uint8_t*)0x7fff001fef2d = t599;
    *(uint8_t*)0x7fff001fef2c = t600;
    *(uint8_t*)0x7fff001fef2b = t601;
    *(uint8_t*)0x7fff001fef2a = t602;
    *(uint8_t*)0x7fff001fef29 = t603;
    *(uint64_t*)0x7fff001fef28 = v8233;

    // 0x1404edb4c: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t604;
    *(uint8_t*)0x7fff001fef36 = t605;
    *(uint8_t*)0x7fff001fef35 = t606;
    *(uint8_t*)0x7fff001fef34 = t607;
    *(uint8_t*)0x7fff001fef33 = t608;
    *(uint8_t*)0x7fff001fef32 = t609;
    *(uint8_t*)0x7fff001fef31 = t610;
    *(uint64_t*)0x7fff001fef30 = v8365;

    // 0x1404edb6e: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0xa0;

    // 0x1404edc34: mov qword ptr [rax + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t611;
    *(uint8_t*)0x7fff001fef46 = t612;
    *(uint8_t*)0x7fff001fef45 = t613;
    *(uint8_t*)0x7fff001fef44 = t614;
    *(uint8_t*)0x7fff001fef43 = t615;
    *(uint8_t*)0x7fff001fef42 = t616;
    *(uint8_t*)0x7fff001fef41 = t617;
    *(uint64_t*)0x7fff001fef40 = v8605;

    // 0x1404edc5b: mov qword ptr [rax + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t618;
    *(uint8_t*)0x7fff001fef96 = t619;
    *(uint8_t*)0x7fff001fef95 = t620;
    *(uint8_t*)0x7fff001fef94 = t621;
    *(uint8_t*)0x7fff001fef93 = t622;
    *(uint8_t*)0x7fff001fef92 = t623;
    *(uint8_t*)0x7fff001fef91 = t624;
    *(uint64_t*)0x7fff001fef90 = v8642;

    // 0x1404edcba: mov qword ptr [rax + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t625;
    *(uint8_t*)0x7fff001fefb6 = t626;
    *(uint8_t*)0x7fff001fefb5 = t627;
    *(uint8_t*)0x7fff001fefb4 = t628;
    *(uint8_t*)0x7fff001fefb3 = t629;
    *(uint8_t*)0x7fff001fefb2 = t630;
    *(uint8_t*)0x7fff001fefb1 = t631;
    *(uint64_t*)0x7fff001fefb0 = v8759;

    // 0x140394641: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x140394646;

    // 0x14039464e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x140394652;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t632;
    *(uint8_t*)0x13d7551e38d2424a = t632;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t633;
    *(uint8_t*)0x13d7551e38d2424a = t633;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t634;
    *(uint8_t*)0x13d7551e38d2424a = t634;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t635;
    *(uint8_t*)0x13d7551e38d2424a = t635;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t636;
    *(uint8_t*)0x13d7551e38d2424a = t636;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t637;
    *(uint8_t*)0x13d7551e38d2424a = t637;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t638;
    *(uint8_t*)0x13d7551e38d2424a = t638;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t639;
    *(uint8_t*)0x13d7551e38d2424a = t639;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t640;
    *(uint8_t*)0x13d7551e38d2424a = t640;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t641;
    *(uint8_t*)0x13d7551e38d2424a = t641;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t642;
    *(uint8_t*)0x13d7551e38d2424a = t642;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t643;
    *(uint8_t*)0x13d7551e38d2424a = t643;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t644;
    *(uint8_t*)0x13d7551e38d2424a = t644;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t645;
    *(uint8_t*)0x13d7551e38d2424a = t645;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t646;
    *(uint8_t*)0x13d7551e38d2424a = t646;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t647;
    *(uint8_t*)0x13d7551e38d2424a = t647;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t648;
    *(uint8_t*)0x13d7551e38d2424a = t648;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t649;
    *(uint8_t*)0x13d7551e38d2424a = t649;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t650;
    *(uint8_t*)0x13d7551e38d2424a = t650;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t651;
    *(uint8_t*)0x13d7551e38d2424a = t651;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t652;
    *(uint8_t*)0x13d7551e38d2424a = t652;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t653;
    *(uint8_t*)0x13d7551e38d2424a = t653;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t654;
    *(uint8_t*)0x13d7551e38d2424a = t654;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t655;
    *(uint8_t*)0x13d7551e38d2424a = t655;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t656;
    *(uint8_t*)0x13d7551e38d2424a = t656;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t657;
    *(uint8_t*)0x13d7551e38d2424a = t657;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t658;
    *(uint8_t*)0x13d7551e38d2424a = t658;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t659;
    *(uint8_t*)0x13d7551e38d2424a = t659;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t660;
    *(uint8_t*)0x13d7551e38d2424a = t660;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t661;
    *(uint8_t*)0x13d7551e38d2424a = t661;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t662;
    *(uint8_t*)0x13d7551e38d2424a = t662;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t663;
    *(uint8_t*)0x13d7551e38d2424a = t663;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t664;
    *(uint8_t*)0x13d7551e38d2424a = t664;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t665;
    *(uint8_t*)0x13d7551e38d2424a = t665;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t666;
    *(uint8_t*)0x13d7551e38d2424a = t666;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t667;
    *(uint8_t*)0x13d7551e38d2424a = t667;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t668;
    *(uint8_t*)0x13d7551e38d2424a = t668;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t669;
    *(uint8_t*)0x13d7551e38d2424a = t669;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t670;
    *(uint8_t*)0x13d7551e38d2424a = t670;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t671;
    *(uint8_t*)0x13d7551e38d2424a = t671;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t672;
    *(uint8_t*)0x13d7551e38d2424a = t672;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t673;
    *(uint8_t*)0x13d7551e38d2424a = t673;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t674;
    *(uint8_t*)0x13d7551e38d2424a = t674;
```
