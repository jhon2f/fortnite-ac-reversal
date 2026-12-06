# Devirtualized pseudocode — chain driver_14041661a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041661a` |
| seed | `0xa4eec005b211bff0` |
| insns_emulated | `3427` |
| expected_insns | `1169` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb7ba0adc37bbb48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1092 |
| raw mem_writes | 5693 |
| stmts after lifting | 2477 |
| constant-only writes before fold | 1221 |
| constant-only writes after fold  | 1221 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 627 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.95 |

## Final register state (meta.final_regs)

```
   rax = 0xbb7ba0adc37baa20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbb7ba0adc37bbb4a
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
   t59 = concat(v5640, v5641, v5642, v5643, v5644, v5645, v5813, v5814)
   t60 = (v6267 ^ v6263)
   t61 = (v6269 * v6263)
   t62 = (v6280 >> 0x3c)
   t63 = (v6289 >> 0x20)
   t64 = (v6291 >> (zext<64>(extract<7:0>(v6282)) & 0x3f))
   t65 = (v6305 - v4626)
   t66 = (v6298 ^ v6276)
   t67 = (v6315 * v6263)
   t68 = (v6328 ^ v6326)
   t69 = (v6330 * v6326)
   t70 = (v6341 >> 0x3c)
   t71 = (v6350 >> 0x20)
   t72 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
   t73 = (v6359 ^ v6337)
   t74 = (v6366 * v6326)
   t75 = (v6373 ^ v6322)
   t76 = (v6386 ^ v6384)
   t77 = (v6390 * v6384)
   t78 = (v6401 >> 0x3c)
   t79 = (v6410 >> 0x20)
   t80 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
   t81 = (v6426 ^ v6377)
   t82 = (v6419 ^ v6397)
   t83 = (v6435 * v6384)
   t84 = (v6442 ^ v6322)
   t85 = (v6453 ^ v6446)
   t86 = (v6455 | v6428)
   t87 = concat(extract<63:8>(v6501), ((v6506 == 1) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v6501), (((v6506 == 1) ? 0x1 : 0x0) & 0x1))
   t89 = (v6519 ^ v6517)
   t90 = (v6521 * v6517)
   t91 = (v6532 >> 0x3c)
   t92 = (v6541 >> 0x20)
   t93 = (v6543 >> (zext<64>(extract<7:0>(v6534)) & 0x3f))
   t94 = (v6550 ^ v6528)
   t95 = (v6557 * v6517)
   t96 = (v6564 ^ v6322)
   t97 = concat(0x0, ((v6583 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6590)
   t99 = zext<?>(v6593)
  t100 = (v6603 ^ v6601)
  t101 = (v6605 * v6601)
  t102 = (v6616 >> 0x3c)
  t103 = (v6625 >> 0x20)
  t104 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
  t105 = (v6634 ^ v6612)
  t106 = (v6641 * v6601)
  t107 = (v6648 ^ v6322)
  t108 = (v6652 - v4163)
  t109 = (v6659 - v4452)
  t110 = (v6675 - v6497)
  t111 = (v6691 + v6683)
  t112 = (v6497 + v4649)
  t113 = (v6709 + v6701)
  t114 = (v6693 * v6594)
  t115 = (v6711 + v6719)
  t116 = (v6783 >> 0x3a)
  t117 = (v6809 >> 0x3a)
  t118 = (v6840 - v6832)
  t119 = (v6850 * v6852)
  t120 = (v6858 - v6832)
  t121 = (v6860 - v6854)
  t122 = (v6854 + v6878)
  t123 = (v6842 - v6882)
  t124 = (v6882 + v6832)
  t125 = -(v6832)
  t126 = (v6904 - v6854)
  t127 = (v6912 - v6878)
  t128 = (v6594 | v6484)
  t129 = (v6942 * v6950)
  t130 = (v6957 + v6934)
  t131 = (v7017 - v7011)
  t132 = (v7041 - v7033)
  t133 = (v7051 * v6852)
  t134 = (v7033 + v7053)
  t135 = (v7025 - v7053)
  t136 = (v7043 - v7053)
  t137 = (v7057 + v7081)
  t138 = (v7073 - v7081)
  t139 = (v7093 * v7114)
  t140 = (v7132 + v7085)
  t141 = (v7155 | v3832)
  t142 = concat(extract<63:8>(v7053), 0x0)
  t143 = -(v7193)
  t144 = (v7157 | v3752)
  t145 = concat(extract<63:8>(v7203), ((v7208 == 0) ? 0x1 : 0x0))
  t146 = concat(extract<63:8>(v7203), (((v7208 == 0) ? 0x1 : 0x0) & 0x5c))
  t147 = concat(extract<63:8>(v7053), 0x1)
  t148 = zext<?>(v7254)
  t149 = zext<?>(v7257)
  t150 = (v7258 | v6950)
  t151 = (v7265 * v7195)
  t152 = (v7272 + v7193)
  t153 = (v7295 | v7297)
  t154 = (v7297 + v5844)
  t155 = (v7306 - v7299)
  t156 = (v7318 & v7320)
  t157 = (v7308 & v7320)
  t158 = (v7336 >> 0x28)
  t159 = (v5844 >> 0x28)
  t160 = zext<?>(v7352)
  t161 = zext<?>(v7355)
  t162 = zext<?>(v7371)
  t163 = (v7310 & v7320)
  t164 = zext<?>(v7395)
  t165 = (v7396 << 0x28)
  t166 = (v7404 | v7380)
  t167 = zext<?>(v7431)
  t168 = zext<?>(v7434)
  t169 = zext<?>(v7442)
  t170 = zext<?>(v7447)
  t171 = zext<?>(v7458)
  t172 = zext<?>(v7461)
  t173 = zext<?>(v7469)
  t174 = zext<?>(v7477)
  t175 = (v7485 >> 0x15)
  t176 = zext<?>(v7494)
  t177 = zext<?>(v7497)
  t178 = (v7505 >> 0x15)
  t179 = zext<?>(v7514)
  t180 = zext<?>(v7517)
  t181 = concat(0x0, (((~(v7534) & ~(v7538)) == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (((~(v7551) & ~(v7555)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v7566)
  t184 = zext<?>(v7577)
  t185 = zext<?>(v7586)
  t186 = (v7587 << 0x15)
  t187 = (v7478 | v7597)
  t188 = zext<?>(v7611)
  t189 = zext<?>(v7619)
  t190 = (v7629 >> 0x2a)
  t191 = (v7429 >> 0x2a)
  t192 = zext<?>(v7645)
  t193 = zext<?>(v7648)
  t194 = zext<?>(v7663)
  t195 = zext<?>(v7666)
  t196 = concat(0x0, (((~(v7683) & ~(v7687)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7698)
  t198 = concat(0x0, ((v7719 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v7723)
  t200 = zext<?>(v7726)
  t201 = zext<?>(v7734)
  t202 = concat(0x0, (((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7759)
  t204 = zext<?>(v7762)
  t205 = zext<?>(v7771)
  t206 = concat(0x0, ((v7792 == 1) ? 0x1 : 0x0))
  t207 = (v7796 & v7604)
  t208 = zext<?>(v7805)
  t209 = zext<?>(v7808)
  t210 = zext<?>(v7816)
  t211 = zext<?>(v7824)
  t212 = zext<?>(v7835)
  t213 = zext<?>(v7843)
  t214 = zext<?>(v7852)
  t215 = zext<?>(v7861)
  t216 = (v7853 << 0x2a)
  t217 = (v7798 | v7869)
  t218 = (v7883 >> 0x3f)
  t219 = (v7297 >> 0x3f)
  t220 = zext<?>(v7899)
  t221 = concat(extract<63:8>(v7900), (extract<7:0>(v7892) ^ extract<7:0>(v7885)))
  t222 = concat(extract<63:8>(v7892), (extract<7:0>(v7892) | extract<7:0>(v7885)))
  t223 = concat(extract<63:8>(v7892), ((extract<7:0>(v7892) | extract<7:0>(v7885)) ^ (extract<7:0>(v7892) ^ extract<7:0>(v7885))))
  t224 = concat(extract<63:8>(v7900), (((~(v7925) & ~(v7929)) == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, (((v7719 == 1) ? 0x1 : 0x0) & v7695))
  t226 = concat(0x0, ((((~(v7683) & ~(v7687)) == 1) ? 0x1 : 0x0) | (((v7719 == 1) ? 0x1 : 0x0) & v7695)))
  t227 = zext<?>(v7947)
  t228 = concat(extract<63:8>(v7885), ((v7961 == 1) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v7885), (((v7961 == 1) ? 0x1 : 0x0) & ((((~(v7683) & ~(v7687)) == 1) ? 0x1 : 0x0) | (((v7719 == 1) ? 0x1 : 0x0) & v7695))))
  t230 = concat(extract<63:8>(v7885), ((((v7961 == 1) ? 0x1 : 0x0) & ((((~(v7683) & ~(v7687)) == 1) ? 0x1 : 0x0) | (((v7719 == 1) ? 0x1 : 0x0) & v7695))) | (((~(v7925) & ~(v7929)) == 1) ? 0x1 : 0x0)))
  t231 = concat(extract<63:8>(v7885), (((((v7961 == 1) ? 0x1 : 0x0) & ((((~(v7683) & ~(v7687)) == 1) ? 0x1 : 0x0) | (((v7719 == 1) ? 0x1 : 0x0) & v7695))) | (((~(v7925) & ~(v7929)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v7892) | extract<7:0>(v7885)) ^ (extract<7:0>(v7892) ^ extract<7:0>(v7885)))))
  t232 = concat(extract<63:8>(v8022), (((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((v7792 == 1) ? 0x1 : 0x0) & v7563))
  t234 = concat(0x0, ((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | (((v7792 == 1) ? 0x1 : 0x0) & v7563)))
  t235 = zext<?>(v8064)
  t236 = zext<?>(v8073)
  t237 = concat(0x0, ((v8087 == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, (((v8087 == 1) ? 0x1 : 0x0) & ((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | (((v7792 == 1) ? 0x1 : 0x0) & v7563))))
  t239 = concat(0x0, ((((v8087 == 1) ? 0x1 : 0x0) & ((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | (((v7792 == 1) ? 0x1 : 0x0) & v7563))) | (((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0)))
  t240 = concat(0x0, (((((v8087 == 1) ? 0x1 : 0x0) & ((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | (((v7792 == 1) ? 0x1 : 0x0) & v7563))) | (((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0)) ^ (((((v7961 == 1) ? 0x1 : 0x0) & ((((~(v7683) & ~(v7687)) == 1) ? 0x1 : 0x0) | (((v7719 == 1) ? 0x1 : 0x0) & v7695))) | (((~(v7925) & ~(v7929)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v7892) | extract<7:0>(v7885)) ^ (extract<7:0>(v7892) ^ extract<7:0>(v7885))))))
  t241 = zext<?>(v8113)
  t242 = (v8114 << 0x3f)
  t243 = ((extract<0:0>((v7876 >> 0x3f)) == 0) ? v7876 : (v7876 & (v7876 - 0x8000000000000000)))
  t244 = (v8124 - v8126)
  t245 = (v8128 + v8116)
  t246 = (v8150 - v8126)
  t247 = (v8126 + v8146)
  t248 = (v8168 - v8160)
  t249 = (v8178 * v8180)
  t250 = (v8152 - v8182)
  t251 = (v8186 - v8146)
  t252 = (v8170 - v8182)
  t253 = (v8182 + v8160)
  t254 = (v8202 - v8220)
  t255 = (v8210 + v8220)
  t256 = (v8224 * v7114)
  t257 = (v8232 + v8240)
  t258 = (v8275 | v8144)
  t259 = (v8286 * v8267)
  t260 = (v8265 + v8288)
  t261 = (v8267 - v8288)
  t262 = (v8308 - v8292)
  t263 = (v8322 - v8292)
  t264 = (v8292 + v8318)
  t265 = (v8300 - v8318)
  t266 = (v8324 - v8318)
  t267 = (v8364 * v6950)
  t268 = (v8372 + v8356)
  t269 = (v8492 * v8277)
  t270 = (v8482 - v8500)
  t271 = (v8462 + v8504)
  t272 = (v8504 - v8520)
  t273 = (v8532 + v8524)
  t274 = (v8556 + v8548)
  t275 = (v8579 | v8279)
  t276 = (v8593 - v8439)
  t277 = (v8586 | v8603)
  t278 = (v8595 * v8605)
  t279 = (v8612 + v8439)
  t280 = (v8637 * v8605)
  t281 = (v8643 + v8639)
  t282 = (v8645 * v5607)
  t283 = -(v8670)
  t284 = (v8680 + v8670)
  t285 = (v8688 - v8684)
  t286 = (v8698 * v4091)
  t287 = (v8704 - v8670)
  t288 = (v8706 - v8686)
  t289 = (v8714 - v8700)
  t290 = (v8684 + v8700)
  t291 = (v8690 - v8700)
  t292 = (v8734 + v8730)
  t293 = (v8742 - v8730)
  t294 = (v8758 * v7114)
  t295 = (v8766 + v8750)
  t296 = (v8548 - v8568)
  t297 = (v8799 + v8791)
  t298 = (v8801 * v8603)
  t299 = (v8821 + v8500)
  t300 = (v8829 + v8520)
  t301 = (v8845 + v8568)
  t302 = (v8853 + v8809)
  t303 = (v8869 + v8861)
  t304 = (v8871 + v6734)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = extract<63:56>(v3478)
  t390 = extract<55:48>(v3478)
  t391 = extract<47:40>(v3478)
  t392 = extract<39:32>(v3478)
  t393 = extract<31:24>(v3478)
  t394 = extract<23:16>(v3478)
  t395 = extract<15:8>(v3478)
  t396 = extract<63:56>(v3514)
  t397 = extract<55:48>(v3514)
  t398 = extract<47:40>(v3514)
  t399 = extract<39:32>(v3514)
  t400 = extract<31:24>(v3514)
  t401 = extract<23:16>(v3514)
  t402 = extract<15:8>(v3514)
  t403 = extract<63:56>(v3752)
  t404 = extract<55:48>(v3752)
  t405 = extract<47:40>(v3752)
  t406 = extract<39:32>(v3752)
  t407 = extract<31:24>(v3752)
  t408 = extract<23:16>(v3752)
  t409 = extract<15:8>(v3752)
  t410 = extract<63:56>(v3832)
  t411 = extract<55:48>(v3832)
  t412 = extract<47:40>(v3832)
  t413 = extract<39:32>(v3832)
  t414 = extract<31:24>(v3832)
  t415 = extract<23:16>(v3832)
  t416 = extract<15:8>(v3832)
  t417 = extract<63:56>(v3639)
  t418 = extract<55:48>(v3639)
  t419 = extract<47:40>(v3639)
  t420 = extract<39:32>(v3639)
  t421 = extract<31:24>(v3639)
  t422 = extract<23:16>(v3639)
  t423 = extract<15:8>(v3639)
  t424 = extract<63:56>(v3923)
  t425 = extract<55:48>(v3923)
  t426 = extract<47:40>(v3923)
  t427 = extract<39:32>(v3923)
  t428 = extract<31:24>(v3923)
  t429 = extract<23:16>(v3923)
  t430 = extract<15:8>(v3923)
  t431 = (extract<31:0>(v4004) & 0x1)
  t432 = extract<63:56>(v4091)
  t433 = extract<55:48>(v4091)
  t434 = extract<47:40>(v4091)
  t435 = extract<39:32>(v4091)
  t436 = extract<31:24>(v4090)
  t437 = extract<23:16>(v4090)
  t438 = extract<15:8>(v4090)
  t439 = extract<63:56>(v4163)
  t440 = extract<55:48>(v4163)
  t441 = extract<47:40>(v4163)
  t442 = extract<39:32>(v4163)
  t443 = extract<31:24>(v4163)
  t444 = extract<23:16>(v4163)
  t445 = extract<15:8>(v4163)
  t446 = extract<63:56>(v4452)
  t447 = extract<55:48>(v4452)
  t448 = extract<47:40>(v4452)
  t449 = extract<39:32>(v4452)
  t450 = extract<31:24>(v4452)
  t451 = extract<23:16>(v4452)
  t452 = extract<15:8>(v4452)
  t453 = extract<63:56>(v4626)
  t454 = extract<55:48>(v4626)
  t455 = extract<47:40>(v4626)
  t456 = extract<39:32>(v4626)
  t457 = extract<31:24>(v4626)
  t458 = extract<23:16>(v4626)
  t459 = extract<15:8>(v4626)
  t460 = extract<63:56>(v4649)
  t461 = extract<55:48>(v4649)
  t462 = extract<47:40>(v4649)
  t463 = extract<39:32>(v4649)
  t464 = extract<31:24>(v4649)
  t465 = extract<23:16>(v4649)
  t466 = extract<15:8>(v4649)
  t467 = extract<63:56>(v5542)
  t468 = extract<55:48>(v5542)
  t469 = extract<47:40>(v5542)
  t470 = extract<39:32>(v5542)
  t471 = extract<31:24>(v5542)
  t472 = extract<23:16>(v5542)
  t473 = extract<15:8>(v5542)
  t474 = extract<63:56>(v5555)
  t475 = extract<55:48>(v5555)
  t476 = extract<47:40>(v5555)
  t477 = extract<39:32>(v5555)
  t478 = extract<31:24>(v5555)
  t479 = extract<23:16>(v5555)
  t480 = extract<15:8>(v5555)
  t481 = extract<63:56>(v5568)
  t482 = extract<55:48>(v5568)
  t483 = extract<47:40>(v5568)
  t484 = extract<39:32>(v5568)
  t485 = extract<31:24>(v5568)
  t486 = extract<23:16>(v5568)
  t487 = extract<15:8>(v5568)
  t488 = extract<63:56>(v5581)
  t489 = extract<55:48>(v5581)
  t490 = extract<47:40>(v5581)
  t491 = extract<39:32>(v5581)
  t492 = extract<31:24>(v5581)
  t493 = extract<23:16>(v5581)
  t494 = extract<15:8>(v5581)
  t495 = extract<63:56>(v5594)
  t496 = extract<55:48>(v5594)
  t497 = extract<47:40>(v5594)
  t498 = extract<39:32>(v5594)
  t499 = extract<31:24>(v5594)
  t500 = extract<23:16>(v5594)
  t501 = extract<15:8>(v5594)
  t502 = extract<63:56>(v5607)
  t503 = extract<55:48>(v5607)
  t504 = extract<47:40>(v5607)
  t505 = extract<39:32>(v5607)
  t506 = extract<31:24>(v5607)
  t507 = extract<23:16>(v5607)
  t508 = extract<15:8>(v5607)
  t509 = extract<63:56>(v5620)
  t510 = extract<55:48>(v5620)
  t511 = extract<47:40>(v5620)
  t512 = extract<39:32>(v5620)
  t513 = extract<31:24>(v5620)
  t514 = extract<23:16>(v5620)
  t515 = extract<15:8>(v5620)
  t516 = extract<63:56>(v5637)
  t517 = extract<55:48>(v5637)
  t518 = extract<47:40>(v5637)
  t519 = extract<39:32>(v5637)
  t520 = extract<31:24>(v5637)
  t521 = extract<23:16>(v5637)
  t522 = extract<15:8>(v5637)
  t523 = (v6568 - v6575)
  t524 = (((v6506 == 1) ? 0x1 : 0x0) & 0x1)
  t525 = zext<?>(v6589)
  t526 = (extract<31:0>(v6587) & v6590)
  t527 = extract<63:56>(v6594)
  t528 = extract<55:48>(v6594)
  t529 = extract<47:40>(v6594)
  t530 = extract<39:32>(v6594)
  t531 = extract<31:24>(v6593)
  t532 = extract<23:16>(v6593)
  t533 = extract<15:8>(v6593)
  t534 = extract<63:56>(v6734)
  t535 = extract<55:48>(v6734)
  t536 = extract<47:40>(v6734)
  t537 = extract<39:32>(v6734)
  t538 = extract<31:24>(v6734)
  t539 = extract<23:16>(v6734)
  t540 = extract<15:8>(v6734)
  t541 = extract<63:56>(v6961)
  t542 = extract<55:48>(v6961)
  t543 = extract<47:40>(v6961)
  t544 = extract<39:32>(v6961)
  t545 = extract<31:24>(v6961)
  t546 = extract<23:16>(v6961)
  t547 = extract<15:8>(v6961)
  t548 = extract<63:56>(v6950)
  t549 = extract<55:48>(v6950)
  t550 = extract<47:40>(v6950)
  t551 = extract<39:32>(v6950)
  t552 = extract<31:24>(v6950)
  t553 = extract<23:16>(v6950)
  t554 = extract<15:8>(v6950)
  t555 = extract<63:56>(v7114)
  t556 = extract<55:48>(v7114)
  t557 = extract<47:40>(v7114)
  t558 = extract<39:32>(v7114)
  t559 = extract<31:24>(v7114)
  t560 = extract<23:16>(v7114)
  t561 = extract<15:8>(v7114)
  t562 = extract<63:56>(v7136)
  t563 = extract<55:48>(v7136)
  t564 = extract<47:40>(v7136)
  t565 = extract<39:32>(v7136)
  t566 = extract<31:24>(v7136)
  t567 = extract<23:16>(v7136)
  t568 = extract<15:8>(v7136)
  t569 = (((v7208 == 0) ? 0x1 : 0x0) & 0x5c)
  t570 = zext<?>(v7253)
  t571 = (v7254 & 0x1)
  t572 = extract<63:56>(v7276)
  t573 = extract<55:48>(v7276)
  t574 = extract<47:40>(v7276)
  t575 = extract<39:32>(v7276)
  t576 = extract<31:24>(v7276)
  t577 = extract<23:16>(v7276)
  t578 = extract<15:8>(v7276)
  t579 = extract<31:0>(v7345)
  t580 = (v7352 | extract<31:0>(v7338))
  t581 = (v7329 - v7322)
  t582 = ((extract<31:0>(v7345) + extract<31:0>(v7338)) + zext<?>(v7365))
  t583 = (v7329 - v7380)
  t584 = (v7371 - (v7355 + zext<?>(v7389)))
  t585 = extract<63:56>(v7411)
  t586 = extract<55:48>(v7411)
  t587 = extract<47:40>(v7411)
  t588 = extract<39:32>(v7411)
  t589 = extract<31:24>(v7411)
  t590 = extract<23:16>(v7411)
  t591 = extract<15:8>(v7411)
  t592 = extract<31:0>(v7429)
  t593 = (v7431 | extract<31:0>(v7297))
  t594 = extract<31:0>((v7429 + v7297))
  t595 = (v7442 - v7434)
  t596 = (v7458 & 0x1fffff)
  t597 = (v7442 & 0x1fffff)
  t598 = (v7447 & 0x1fffff)
  t599 = extract<31:0>(v7487)
  t600 = (v7494 & 0x1fffff)
  t601 = extract<31:0>((v7487 + v7507))
  t602 = (extract<31:0>(v7487) | extract<31:0>(v7507))
  t603 = (v7461 - v7469)
  t604 = (v7477 - v7469)
  t605 = (((~(v7551) & ~(v7555)) == 1) ? 0x1 : 0x0)
  t606 = extract<31:0>(v7557)
  t607 = (v7514 + extract<31:0>(v7540))
  t608 = (v7566 - v7517)
  t609 = (v7577 - extract<31:0>(v7557))
  t610 = (v7566 & 0x1fffff)
  t611 = (v7586 & 0x1fffff)
  t612 = extract<31:0>(v7638)
  t613 = (v7645 & 0x1fffff)
  t614 = extract<31:24>(v7648)
  t615 = extract<23:16>(v7648)
  t616 = extract<15:8>(v7648)
  t617 = extract<31:0>((v7638 + v7631))
  t618 = (extract<31:0>(v7638) | extract<31:0>(v7631))
  t619 = (v7497 - v7611)
  t620 = extract<31:0>(v7540)
  t621 = (extract<31:0>(v7507) + extract<31:0>(v7540))
  t622 = (v7698 & 0x1fffff)
  t623 = extract<31:0>(v7721)
  t624 = (v7723 & extract<31:0>(v7540))
  t625 = (v7726 | extract<31:0>(v7689))
  t626 = (v7619 - v7611)
  t627 = (v7517 + v7759)
  t628 = -(v7762)
  t629 = (v7771 & 0x1fffff)
  t630 = extract<31:0>(v7794)
  t631 = (v7805 & v7759)
  t632 = (v7808 | extract<31:0>(v7757))
  t633 = (v7663 + v7734)
  t634 = (v7824 & 0x1fffff)
  t635 = (v7824 - v7666)
  t636 = (v7843 - v7816)
  t637 = (0x1fffff & v7852)
  t638 = extract<31:0>(v7892)
  t639 = (v7648 - v7835)
  t640 = (v7734 + extract<31:0>(v7631))
  t641 = (v7947 & 0x1fffff)
  t642 = (v7861 - v7835)
  t643 = extract<63:56>(v7996)
  t644 = extract<55:48>(v7996)
  t645 = extract<47:40>(v7996)
  t646 = extract<39:32>(v7996)
  t647 = extract<31:24>(v7996)
  t648 = extract<23:16>(v7996)
  t649 = extract<15:8>(v7996)
  t650 = extract<63:56>(v8009)
  t651 = extract<55:48>(v8009)
  t652 = extract<47:40>(v8009)
  t653 = extract<39:32>(v8009)
  t654 = extract<31:24>(v8009)
  t655 = extract<23:16>(v8009)
  t656 = extract<15:8>(v8009)
  t657 = extract<63:56>(v8022)
  t658 = extract<55:48>(v8022)
  t659 = extract<47:40>(v8022)
  t660 = extract<39:32>(v8022)
  t661 = extract<31:24>(v8022)
  t662 = extract<23:16>(v8022)
  t663 = extract<15:8>(v8022)
  t664 = extract<63:56>(v8037)
  t665 = extract<55:48>(v8037)
  t666 = extract<47:40>(v8037)
  t667 = extract<39:32>(v8037)
  t668 = extract<31:24>(v8037)
  t669 = extract<23:16>(v8037)
  t670 = extract<15:8>(v8037)
  t671 = (v7816 + v7666)
  t672 = -(v8064)
  t673 = (v8073 & 0x1fffff)
  t674 = (((((v8087 == 1) ? 0x1 : 0x0) & ((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | (((v7792 == 1) ? 0x1 : 0x0) & v7563))) | (((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0)) ^ (((((v7961 == 1) ? 0x1 : 0x0) & ((((~(v7683) & ~(v7687)) == 1) ? 0x1 : 0x0) | (((v7719 == 1) ? 0x1 : 0x0) & v7695))) | (((~(v7925) & ~(v7929)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v7892) | extract<7:0>(v7885)) ^ (extract<7:0>(v7892) ^ extract<7:0>(v7885)))))
  t675 = zext<?>(v8112)
  t676 = extract<63:56>(v8244)
  t677 = extract<55:48>(v8244)
  t678 = extract<47:40>(v8244)
  t679 = extract<39:32>(v8244)
  t680 = extract<31:24>(v8244)
  t681 = extract<23:16>(v8244)
  t682 = extract<15:8>(v8244)
  t683 = extract<63:56>(v8376)
  t684 = extract<55:48>(v8376)
  t685 = extract<47:40>(v8376)
  t686 = extract<39:32>(v8376)
  t687 = extract<31:24>(v8376)
  t688 = extract<23:16>(v8376)
  t689 = extract<15:8>(v8376)
  t690 = extract<63:56>(v8616)
  t691 = extract<55:48>(v8616)
  t692 = extract<47:40>(v8616)
  t693 = extract<39:32>(v8616)
  t694 = extract<31:24>(v8616)
  t695 = extract<23:16>(v8616)
  t696 = extract<15:8>(v8616)
  t697 = extract<63:56>(v8653)
  t698 = extract<55:48>(v8653)
  t699 = extract<47:40>(v8653)
  t700 = extract<39:32>(v8653)
  t701 = extract<31:24>(v8653)
  t702 = extract<23:16>(v8653)
  t703 = extract<15:8>(v8653)
  t704 = extract<63:56>(v8770)
  t705 = extract<55:48>(v8770)
  t706 = extract<47:40>(v8770)
  t707 = extract<39:32>(v8770)
  t708 = extract<31:24>(v8770)
  t709 = extract<23:16>(v8770)
  t710 = extract<15:8>(v8770)
  t711 = extract<7:0>(v8947)
  t712 = (0x2 * extract<7:0>(v8947))
  t713 = (0x3 * extract<7:0>(v8947))
  t714 = (0x4 * extract<7:0>(v8947))
  t715 = (0x5 * extract<7:0>(v8947))
  t716 = (0x6 * extract<7:0>(v8947))
  t717 = (0x7 * extract<7:0>(v8947))
  t718 = (0x8 * extract<7:0>(v8947))
  t719 = (0x9 * extract<7:0>(v8947))
  t720 = (0xa * extract<7:0>(v8947))
  t721 = (0xb * extract<7:0>(v8947))
  t722 = (0xc * extract<7:0>(v8947))
  t723 = (0xd * extract<7:0>(v8947))
  t724 = (0xe * extract<7:0>(v8947))
  t725 = (0xf * extract<7:0>(v8947))
  t726 = (0x10 * extract<7:0>(v8947))
  t727 = (0x11 * extract<7:0>(v8947))
  t728 = (0x12 * extract<7:0>(v8947))
  t729 = (0x13 * extract<7:0>(v8947))
  t730 = (0x14 * extract<7:0>(v8947))
  t731 = (0x15 * extract<7:0>(v8947))
  t732 = (0x16 * extract<7:0>(v8947))
  t733 = (0x17 * extract<7:0>(v8947))
  t734 = (0x18 * extract<7:0>(v8947))
  t735 = (0x19 * extract<7:0>(v8947))
  t736 = (0x1a * extract<7:0>(v8947))
  t737 = (0x1b * extract<7:0>(v8947))
  t738 = (0x1c * extract<7:0>(v8947))
  t739 = (0x1d * extract<7:0>(v8947))
  t740 = (0x1e * extract<7:0>(v8947))
  t741 = (0x1f * extract<7:0>(v8947))
  t742 = (0x20 * extract<7:0>(v8947))
  t743 = (0x21 * extract<7:0>(v8947))
  t744 = (0x22 * extract<7:0>(v8947))
  t745 = (0x23 * extract<7:0>(v8947))
  t746 = (0x24 * extract<7:0>(v8947))
  t747 = (0x25 * extract<7:0>(v8947))
  t748 = (0x26 * extract<7:0>(v8947))
  t749 = (0x27 * extract<7:0>(v8947))
  t750 = (0x28 * extract<7:0>(v8947))
  t751 = (0x29 * extract<7:0>(v8947))
  t752 = (0x2a * extract<7:0>(v8947))
  t753 = (0x2b * extract<7:0>(v8947))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419720f5: mov rax, qword ptr [r12]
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

    // 0x1404ecb55: imul rcx, rax
    rcx = v3056;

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

    // 0x1404ed1a8: imul rdi, rax
    rdi = v5037;

    // 0x1404ed1d9: imul r14, r10
    r14 = v5103;

    // 0x1404ed1fd: imul rsi, r13
    rsi = v5142;

    // 0x1404ed227: imul rdi, rax
    rdi = v5181;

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

    // 0x1404ed421: mov r13, qword ptr [rsi + rdi]
    r13 = t59;

    // 0x1404ed42f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4899;

    // 0x1404ed433: mov rsi, qword ptr [rsi + rdi]
    rsi = t59;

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

    // 0x1404ed56a: imul rbx, r11
    rbx = v6210;

    // 0x1404ed589: mov r9, qword ptr [rbp - 0x50]
    r9 = v5607;

    // 0x1404ed58d: mov rsi, r9
    rsi = v6265;

    // 0x1404ed590: xor rsi, rdx
    rsi = t60;

    // 0x1404ed593: imul rsi, rdx
    rsi = t61;

    // 0x1404ed597: mov rcx, rsi
    rcx = v6276;

    // 0x1404ed59a: shr rcx, 0x3c
    rcx = t62;

    // 0x1404ed59e: mov rax, rsi
    rax = v6276;

    // 0x1404ed5a1: shr rax, 0x20
    rax = t63;

    // 0x1404ed5a5: shr rax, cl
    rax = t64;

    // 0x1404ed5b2: sub rdi, qword ptr [rbp - 0x58]
    rdi = t65;

    // 0x1404ed5b6: xor rax, rsi
    rax = t66;

    // 0x1404ed5b9: imul rax, rdx
    rax = t67;

    // 0x1404ed5c7: mov r8, r9
    r8 = v6265;

    // 0x1404ed5ca: xor r8, rsi
    r8 = t68;

    // 0x1404ed5cd: imul r8, rsi
    r8 = t69;

    // 0x1404ed5d1: mov rcx, r8
    rcx = v6337;

    // 0x1404ed5d4: shr rcx, 0x3c
    rcx = t70;

    // 0x1404ed5d8: mov rdx, r8
    rdx = v6337;

    // 0x1404ed5db: shr rdx, 0x20
    rdx = t71;

    // 0x1404ed5df: shr rdx, cl
    rdx = t72;

    // 0x1404ed5e2: xor rdx, r8
    rdx = t73;

    // 0x1404ed5e5: imul rdx, rsi
    rdx = t74;

    // 0x1404ed5e9: xor rdx, rax
    rdx = t75;

    // 0x1404ed5f6: mov r8, r9
    r8 = v6265;

    // 0x1404ed5f9: mov r14, r9
    r14 = v6265;

    // 0x1404ed5fc: xor r8, rsi
    r8 = t76;

    // 0x1404ed5ff: imul r8, rsi
    r8 = t77;

    // 0x1404ed603: mov rcx, r8
    rcx = v6397;

    // 0x1404ed606: shr rcx, 0x3c
    rcx = t78;

    // 0x1404ed60a: mov r9, r8
    r9 = v6397;

    // 0x1404ed60d: shr r9, 0x20
    r9 = t79;

    // 0x1404ed611: shr r9, cl
    r9 = t80;

    // 0x1404ed61e: xor rcx, rdx
    rcx = t81;

    // 0x1404ed621: xor r9, r8
    r9 = t82;

    // 0x1404ed624: imul r9, rsi
    r9 = t83;

    // 0x1404ed628: xor r9, rax
    r9 = t84;

    // 0x1404ed635: xor rdx, r9
    rdx = t85;

    // 0x1404ed638: mov r10, qword ptr [rbp - 0x110]
    r10 = v4827;

    // 0x1404ed646: mov r8, r11
    r8 = v6236;

    // 0x1404ed657: imul rdi, rsi
    rdi = v6307;

    // 0x1404ed65b: or rdx, rcx
    rdx = t86;

    // 0x1404ed65e: sete dl
    rdx = t87;

    // 0x1404ed661: and dl, r8b
    rdx = t88;

    // 0x1404ed66e: mov r8, r14
    r8 = v6388;

    // 0x1404ed671: xor r8, rsi
    r8 = t89;

    // 0x1404ed674: imul r8, rsi
    r8 = t90;

    // 0x1404ed678: mov rcx, r8
    rcx = v6528;

    // 0x1404ed67b: shr rcx, 0x3c
    rcx = t91;

    // 0x1404ed67f: mov r9, r8
    r9 = v6528;

    // 0x1404ed682: shr r9, 0x20
    r9 = t92;

    // 0x1404ed686: shr r9, cl
    r9 = t93;

    // 0x1404ed689: xor r9, r8
    r9 = t94;

    // 0x1404ed68c: imul r9, rsi
    r9 = t95;

    // 0x1404ed690: xor r9, rax
    r9 = t96;

    // 0x1404ed6a6: sete r15b
    r15 = t97;

    // 0x1404ed6aa: movzx ecx, dl
    rcx = t98;

    // 0x1404ed6ad: and r15d, ecx
    r15 = t99;

    // 0x1404ed6ba: mov rsi, r14
    rsi = v6388;

    // 0x1404ed6bd: xor rsi, rdx
    rsi = t100;

    // 0x1404ed6c0: imul rsi, rdx
    rsi = t101;

    // 0x1404ed6c4: mov rcx, rsi
    rcx = v6612;

    // 0x1404ed6c7: shr rcx, 0x3c
    rcx = t102;

    // 0x1404ed6cb: mov r8, rsi
    r8 = v6612;

    // 0x1404ed6ce: shr r8, 0x20
    r8 = t103;

    // 0x1404ed6d2: shr r8, cl
    r8 = t104;

    // 0x1404ed6d5: xor r8, rsi
    r8 = t105;

    // 0x1404ed6d8: imul r8, rdx
    r8 = t106;

    // 0x1404ed6dc: xor r8, rax
    r8 = t107;

    // 0x1404ed6df: sub r8, qword ptr [rbp - 0x120]
    r8 = t108;

    // 0x1404ed6e6: sub r8, qword ptr [rbp - 0x128]
    r8 = t109;

    // 0x1404ed6ed: sub r8, qword ptr [rbp - 0x60]
    r8 = v6667;

    // 0x1404ed6f1: sub r8, rdi
    r8 = t110;

    // 0x1404ed6fe: add rax, r8
    rax = t111;

    // 0x1404ed701: add rdi, qword ptr [rbp - 0x68]
    rdi = t112;

    // 0x1404ed70f: add rcx, rdi
    rcx = t113;

    // 0x1404ed712: imul rax, r15
    rax = t114;

    // 0x1404ed71a: add rcx, rax
    rcx = t115;

    // 0x1404ed72b: mov rdx, r10
    rdx = v6462;

    // 0x1404ed733: mov rsi, r10
    rsi = v6462;

    // 0x1404ed73c: mov rdx, r13
    rdx = v5844;

    // 0x1404ed73f: shr rdx, cl
    rdx = t116;

    // 0x1404ed74a: mov rsi, qword ptr [rbp - 8]
    rsi = v5850;

    // 0x1404ed74e: shr rsi, cl
    rsi = t117;

    // 0x1404ed754: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3951;

    // 0x1404ed75f: add rsi, rdx
    rsi = v6785;

    // 0x1404ed762: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5542;

    // 0x1404ed769: sub rcx, rsi
    rcx = t118;

    // 0x1404ed76c: mov rax, rcx
    rax = v6842;

    // 0x1404ed76f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4091;

    // 0x1404ed776: imul rax, r10
    rax = t119;

    // 0x1404ed77a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5568;

    // 0x1404ed781: sub rdx, rsi
    rdx = t120;

    // 0x1404ed784: sub rdx, rax
    rdx = t121;

    // 0x1404ed787: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4435;

    // 0x1404ed78e: imul rdx, rbx
    rdx = v6868;

    // 0x1404ed792: lea rdi, [rax + rdx]
    rdi = t122;

    // 0x1404ed796: sub rcx, rdi
    rcx = t123;

    // 0x1404ed799: add rdi, rsi
    rdi = t124;

    // 0x1404ed79c: mov r8, qword ptr [rbp - 0x38]
    r8 = v6025;

    // 0x1404ed7a0: mov r11, r8
    r11 = v6900;

    // 0x1404ed7a3: sub r11, rsi
    r11 = t125;

    // 0x1404ed7a6: sub r11, rax
    r11 = t126;

    // 0x1404ed7a9: sub r11, rdx
    r11 = t127;

    // 0x1404ed7ac: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4585;

    // 0x1404ed7b7: add rdi, rcx
    rdi = v6892;

    // 0x1404ed7ba: sub r11, rcx
    r11 = v6920;

    // 0x1404ed7bd: or r15, qword ptr [rbp - 0x48]
    r15 = t128;

    // 0x1404ed7c1: imul r11, r15
    r11 = t129;

    // 0x1404ed7c5: add r11, rdi
    r11 = t130;

    // 0x1404ed7dd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3478;

    // 0x1404ed7e1: sub rcx, r8
    rcx = v7001;

    // 0x1404ed7e4: imul rcx, r9
    rcx = v7003;

    // 0x1404ed7e8: mov rax, rdx
    rax = v6982;

    // 0x1404ed7eb: sub rax, r8
    rax = v7015;

    // 0x1404ed7ee: sub rax, rcx
    rax = t131;

    // 0x1404ed7f1: add rcx, r8
    rcx = v7011;

    // 0x1404ed7f4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5555;

    // 0x1404ed7f8: sub rdi, rcx
    rdi = t132;

    // 0x1404ed7fb: mov rdx, rdi
    rdx = v7043;

    // 0x1404ed7fe: imul rdx, r10
    rdx = t133;

    // 0x1404ed802: add rcx, rdx
    rcx = t134;

    // 0x1404ed805: sub rax, rdx
    rax = t135;

    // 0x1404ed808: sub rdi, rdx
    rdi = t136;

    // 0x1404ed80b: imul rax, rbx
    rax = v7065;

    // 0x1404ed80f: add rcx, rax
    rcx = t137;

    // 0x1404ed812: sub rdi, rax
    rdi = t138;

    // 0x1404ed819: mov rax, r15
    rax = v6950;

    // 0x1404ed81c: or rax, rsi
    rax = v7112;

    // 0x1404ed823: imul rdi, rax
    rdi = t139;

    // 0x1404ed827: add rdi, rcx
    rdi = t140;

    // 0x1404ed82e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3923;

    // 0x1404ed832: or rcx, qword ptr [rbp - 0x88]
    rcx = t141;

    // 0x1404ed845: mov dl, byte ptr [rbp - 0xc]
    rdx = t142;

    // 0x1404ed84e: mov rax, r8
    rax = v6900;

    // 0x1404ed851: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3639;

    // 0x1404ed858: sub rax, rdi
    rax = t143;

    // 0x1404ed85b: or rcx, qword ptr [rbp - 0x90]
    rcx = t144;

    // 0x1404ed862: setne cl
    rcx = t145;

    // 0x1404ed865: mov r8, qword ptr [rbp - 0x138]
    r8 = v4394;

    // 0x1404ed873: or cl, dl
    rcx = t145;

    // 0x1404ed875: and cl, r12b
    rcx = t146;

    // 0x1404ed87f: setne dl
    rdx = t147;

    // 0x1404ed882: or dl, sil
    rdx = t147;

    // 0x1404ed888: movzx ecx, cl
    rcx = t148;

    // 0x1404ed88b: and ecx, edx
    rcx = t149;

    // 0x1404ed88d: or rcx, r15
    rcx = t150;

    // 0x1404ed890: imul rcx, rax
    rcx = t151;

    // 0x1404ed894: add rcx, rdi
    rcx = t152;

    // 0x1404ed89e: mov rax, r13
    rax = v5844;

    // 0x1404ed8a1: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5568;

    // 0x1404ed8a8: or rax, r14
    rax = t153;

    // 0x1404ed8ab: lea rcx, [r14 + r13]
    rcx = t154;

    // 0x1404ed8af: mov rdx, rcx
    rdx = v7306;

    // 0x1404ed8b2: sub rcx, rax
    rcx = t155;

    // 0x1404ed8b5: mov rax, r13
    rax = v5844;

    // 0x1404ed8c2: and rax, r8
    rax = t156;

    // 0x1404ed8c5: and rdx, r8
    rdx = t157;

    // 0x1404ed8c8: mov rsi, r14
    rsi = v7297;

    // 0x1404ed8cb: shr rsi, 0x28
    rsi = t158;

    // 0x1404ed8cf: shr r13, 0x28
    r13 = t159;

    // 0x1404ed8d3: mov edi, r13d
    rdi = t160;

    // 0x1404ed8d6: or edi, esi
    rdi = t161;

    // 0x1404ed8db: adc r13d, esi
    r13 = t162;

    // 0x1404ed8de: and rcx, r8
    rcx = t163;

    // 0x1404ed8e4: sbb r13d, edi
    r13 = t164;

    // 0x1404ed8e7: shl r13, 0x28
    r13 = t165;

    // 0x1404ed8eb: or r13, rcx
    r13 = t166;

    // 0x1404ed8f5: mov r10, qword ptr [rbp - 8]
    r10 = v5850;

    // 0x1404ed8f9: mov eax, r10d
    rax = t167;

    // 0x1404ed8fc: or eax, r14d
    rax = t168;

    // 0x1404ed8ff: lea esi, [r10 + r14]
    rsi = t169;

    // 0x1404ed903: mov ebx, esi
    rbx = t169;

    // 0x1404ed905: sub esi, eax
    rsi = t170;

    // 0x1404ed90d: mov eax, r10d
    rax = t171;

    // 0x1404ed910: and eax, r15d
    rax = t172;

    // 0x1404ed913: and ebx, r15d
    rbx = t173;

    // 0x1404ed916: and esi, r15d
    rsi = t174;

    // 0x1404ed919: mov rcx, r10
    rcx = v7429;

    // 0x1404ed91c: shr rcx, 0x15
    rcx = t175;

    // 0x1404ed920: mov edi, ecx
    rdi = t176;

    // 0x1404ed922: and edi, r15d
    rdi = t177;

    // 0x1404ed925: mov rdx, r14
    rdx = v7297;

    // 0x1404ed928: shr rdx, 0x15
    rdx = t178;

    // 0x1404ed92c: lea r8d, [rcx + rdx]
    r8 = t179;

    // 0x1404ed930: or ecx, edx
    rcx = t180;

    // 0x1404ed937: seta r13b
    r13 = t181;

    // 0x1404ed93f: seta al
    rax = t182;

    // 0x1404ed945: add r8d, r13d
    r8 = t183;

    // 0x1404ed948: mov r9d, r8d
    r9 = t183;

    // 0x1404ed94b: sub r8d, ecx
    r8 = t184;

    // 0x1404ed94e: sub r8d, eax
    r8 = t185;

    // 0x1404ed951: mov eax, r8d
    rax = t185;

    // 0x1404ed954: shl r8, 0x15
    r8 = t186;

    // 0x1404ed958: or rsi, r8
    rsi = t187;

    // 0x1404ed95b: and r9d, r15d
    r9 = t188;

    // 0x1404ed95e: and eax, r15d
    rax = t189;

    // 0x1404ed961: mov r8d, eax
    r8 = t189;

    // 0x1404ed964: mov r12, r14
    r12 = v7297;

    // 0x1404ed967: shr r12, 0x2a
    r12 = t190;

    // 0x1404ed96b: shr r10, 0x2a
    r10 = t191;

    // 0x1404ed96f: mov eax, r10d
    rax = t192;

    // 0x1404ed972: and eax, r15d
    rax = t193;

    // 0x1404ed97b: lea eax, [r10 + r12]
    rax = t194;

    // 0x1404ed97f: or r10d, r12d
    r10 = t195;

    // 0x1404ed988: seta r11b
    r11 = t196;

    // 0x1404ed990: add edx, r13d
    rdx = t197;

    // 0x1404ed99b: sete bl
    rbx = t198;

    // 0x1404ed99e: mov edi, ebx
    rdi = t199;

    // 0x1404ed9a0: and edi, r13d
    rdi = t200;

    // 0x1404ed9a3: or edi, r11d
    rdi = t201;

    // 0x1404ed9ac: seta r13b
    r13 = t202;

    // 0x1404ed9b0: mov r9d, dword ptr [rbp - 0xc]
    r9 = t203;

    // 0x1404ed9b4: add ecx, r9d
    rcx = t204;

    // 0x1404ed9b7: neg ecx
    rcx = t205;

    // 0x1404ed9c2: sete r8b
    r8 = t206;

    // 0x1404ed9d0: and rdx, rsi
    rdx = t207;

    // 0x1404ed9d3: mov esi, r8d
    rsi = t208;

    // 0x1404ed9d6: and esi, r9d
    rsi = t209;

    // 0x1404ed9d9: or esi, r13d
    rsi = t210;

    // 0x1404ed9dc: add eax, edi
    rax = t211;

    // 0x1404ed9de: mov r9d, eax
    r9 = t211;

    // 0x1404ed9e1: and r9d, r15d
    r9 = t212;

    // 0x1404ed9e4: sub eax, r10d
    rax = t213;

    // 0x1404ed9e7: sub eax, esi
    rax = t214;

    // 0x1404ed9e9: and r15d, eax
    r15 = t215;

    // 0x1404ed9ec: shl rax, 0x2a
    rax = t216;

    // 0x1404ed9f0: or rdx, rax
    rdx = t217;

    // 0x1404ed9f3: mov rax, qword ptr [rbp - 8]
    rax = v5850;

    // 0x1404ed9f7: shr rax, 0x3f
    rax = t218;

    // 0x1404ed9fb: shr r14, 0x3f
    r14 = t219;

    // 0x1404ed9ff: mov ecx, r14d
    rcx = t220;

    // 0x1404eda02: xor cl, al
    rcx = t221;

    // 0x1404eda04: or r14b, al
    r14 = t222;

    // 0x1404eda07: xor r14b, cl
    r14 = t223;

    // 0x1404eda11: seta cl
    rcx = t224;

    // 0x1404eda14: and bl, byte ptr [rbp - 0x80]
    rbx = t225;

    // 0x1404eda17: or r11b, bl
    r11 = t226;

    // 0x1404eda1a: add edi, r12d
    rdi = t227;

    // 0x1404eda23: sete al
    rax = t228;

    // 0x1404eda26: and al, r11b
    rax = t229;

    // 0x1404eda29: or al, cl
    rax = t230;

    // 0x1404eda2b: xor al, r14b
    rax = t231;

    // 0x1404eda31: mov r12, qword ptr [rbp - 0x30]
    r12 = v3052;

    // 0x1404eda35: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6734;

    // 0x1404eda3d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6961;

    // 0x1404eda46: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7136;

    // 0x1404eda4f: seta cl
    rcx = t232;

    // 0x1404eda52: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7276;

    // 0x1404eda61: and r8b, byte ptr [rbp - 0xc]
    r8 = t233;

    // 0x1404eda65: or r13b, r8b
    r13 = t234;

    // 0x1404eda68: add esi, r10d
    rsi = t235;

    // 0x1404eda6b: neg esi
    rsi = t236;

    // 0x1404eda73: sete bl
    rbx = t237;

    // 0x1404eda76: and bl, r13b
    rbx = t238;

    // 0x1404eda79: or bl, cl
    rbx = t239;

    // 0x1404eda7b: xor bl, al
    rbx = t240;

    // 0x1404eda7d: movzx eax, bl
    rax = t241;

    // 0x1404eda80: shl rax, 0x3f
    rax = t242;

    // 0x1404eda84: btr rdx, 0x3f
    rdx = t243;

    // 0x1404eda89: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7411;

    // 0x1404eda90: sub rdx, rcx
    rdx = t244;

    // 0x1404eda93: add rdx, rax
    rdx = t245;

    // 0x1404eda96: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3951;

    // 0x1404eda9d: imul rdx, r13
    rdx = v8136;

    // 0x1404edaa1: mov rax, qword ptr [rbp - 0x18]
    rax = v6982;

    // 0x1404edaa5: sub rax, rcx
    rax = t246;

    // 0x1404edaa8: add rcx, rdx
    rcx = t247;

    // 0x1404edaab: mov r8, qword ptr [rbp - 0x130]
    r8 = v5581;

    // 0x1404edab2: sub r8, rcx
    r8 = t248;

    // 0x1404edab5: mov rsi, r8
    rsi = v8170;

    // 0x1404edab8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4091;

    // 0x1404edabf: imul rsi, rdi
    rsi = t249;

    // 0x1404edac3: sub rax, rsi
    rax = t250;

    // 0x1404edac6: sub rax, rdx
    rax = t251;

    // 0x1404edac9: sub r8, rsi
    r8 = t252;

    // 0x1404edacc: add rsi, rcx
    rsi = t253;

    // 0x1404edacf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4435;

    // 0x1404edad6: imul rax, rbx
    rax = v8194;

    // 0x1404edada: sub r8, rax
    r8 = t254;

    // 0x1404edadd: add rsi, rax
    rsi = t255;

    // 0x1404edae0: imul r8, qword ptr [rbp - 0x40]
    r8 = t256;

    // 0x1404edae5: add rsi, r8
    rsi = t257;

    // 0x1404edaf0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3183;

    // 0x1404edaf7: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3239;

    // 0x1404edb01: mov r10, rdi
    r10 = v8180;

    // 0x1404edb04: mov r9, rdi
    r9 = v8180;

    // 0x1404edb07: or r10, r13
    r10 = t258;

    // 0x1404edb0a: mov rax, r10
    rax = v8279;

    // 0x1404edb0d: imul rax, rcx
    rax = t259;

    // 0x1404edb11: add rdx, rax
    rdx = t260;

    // 0x1404edb14: sub rcx, rax
    rcx = t261;

    // 0x1404edb17: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5903;

    // 0x1404edb1b: sub rsi, rdx
    rsi = t262;

    // 0x1404edb1e: imul rsi, rbx
    rsi = v8310;

    // 0x1404edb22: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6184;

    // 0x1404edb26: sub rdi, rdx
    rdi = t263;

    // 0x1404edb29: lea rax, [rdx + rsi]
    rax = t264;

    // 0x1404edb2d: sub rcx, rsi
    rcx = t265;

    // 0x1404edb30: sub rdi, rsi
    rdi = t266;

    // 0x1404edb33: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4585;

    // 0x1404edb3e: add rax, rcx
    rax = v8332;

    // 0x1404edb41: sub rdi, rcx
    rdi = v8342;

    // 0x1404edb44: imul rdi, qword ptr [rbp - 0x68]
    rdi = t267;

    // 0x1404edb49: add rdi, rax
    rdi = t268;

    // 0x1404edb54: mov rax, qword ptr [rbp - 0xd0]
    rax = v3054;

    // 0x1404edb75: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3130;

    // 0x1404edb98: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3621;

    // 0x1404edbbb: add r15, r14
    r15 = v8468;

    // 0x1404edbbe: imul r15, r13
    r15 = v8470;

    // 0x1404edbd2: imul rsi, r9
    rsi = t269;

    // 0x1404edbd6: sub r14, rsi
    r14 = t270;

    // 0x1404edbd9: add rcx, r14
    rcx = t271;

    // 0x1404edbdc: imul rcx, rbx
    rcx = v8512;

    // 0x1404edbe0: sub r14, rcx
    r14 = t272;

    // 0x1404edbed: add rdi, r14
    rdi = t273;

    // 0x1404edbf0: mov rax, r8
    rax = v8350;

    // 0x1404edbf7: sub r14, rdi
    r14 = v8524;

    // 0x1404edc04: add r8, r14
    r8 = t274;

    // 0x1404edc07: mov r9, qword ptr [rbp - 0x48]
    r9 = v6484;

    // 0x1404edc0b: imul r8, r9
    r8 = v8558;

    // 0x1404edc0f: or r9, rbx
    r9 = v8566;

    // 0x1404edc12: or r9, rax
    r9 = v8572;

    // 0x1404edc15: or r9, r10
    r9 = t275;

    // 0x1404edc18: mov r10, qword ptr [rbp - 0x158]
    r10 = v5594;

    // 0x1404edc1f: sub r10, r11
    r10 = t276;

    // 0x1404edc22: mov r12, qword ptr [rbp - 0x58]
    r12 = v6594;

    // 0x1404edc26: or r9, r12
    r9 = t277;

    // 0x1404edc29: imul r10, r9
    r10 = t278;

    // 0x1404edc2d: add r10, r11
    r10 = t279;

    // 0x1404edc30: mov rax, qword ptr [rbp - 0x30]
    rax = v3052;

    // 0x1404edc45: imul r10, r9
    r10 = t280;

    // 0x1404edc53: add r9, r10
    r9 = t281;

    // 0x1404edc56: imul r9, qword ptr [rbp - 0x50]
    r9 = t282;

    // 0x1404edc62: mov r10, qword ptr [rbp - 0x38]
    r10 = v6025;

    // 0x1404edc66: mov rbx, qword ptr [rbp - 8]
    rbx = v5850;

    // 0x1404edc6a: sub r10, rbx
    r10 = t283;

    // 0x1404edc6d: imul r10, r13
    r10 = v8672;

    // 0x1404edc71: lea r9, [r10 + rbx]
    r9 = t284;

    // 0x1404edc75: mov r13, r10
    r13 = v8680;

    // 0x1404edc78: mov r11, qword ptr [rbp - 0x160]
    r11 = v5620;

    // 0x1404edc7f: sub r11, r9
    r11 = t285;

    // 0x1404edc82: mov r10, r11
    r10 = v8690;

    // 0x1404edc85: imul r10, qword ptr [rbp - 0xb0]
    r10 = t286;

    // 0x1404edc8d: mov rax, qword ptr [rbp - 0x18]
    rax = v6982;

    // 0x1404edc91: sub rax, rbx
    rax = t287;

    // 0x1404edc94: sub rax, r13
    rax = t288;

    // 0x1404edc97: sub rax, r10
    rax = t289;

    // 0x1404edc9a: imul rax, qword ptr [rbp - 0xa8]
    rax = v8722;

    // 0x1404edca2: add r9, r10
    r9 = t290;

    // 0x1404edca5: sub r11, r10
    r11 = t291;

    // 0x1404edca8: add r9, rax
    r9 = t292;

    // 0x1404edcab: sub r11, rax
    r11 = t293;

    // 0x1404edcae: imul r11, qword ptr [rbp - 0x40]
    r11 = t294;

    // 0x1404edcb3: add r11, r9
    r11 = t295;

    // 0x1404edcb6: mov rax, qword ptr [rbp - 0x30]
    rax = v3052;

    // 0x1404edcc1: sub r14, r8
    r14 = t296;

    // 0x1404edcce: add r9, r14
    r9 = t297;

    // 0x1404edcd1: imul r9, r12
    r9 = t298;

    // 0x1404edcd5: add rdx, qword ptr [rbp - 0xe0]
    rdx = v4733;

    // 0x1404edcdf: add rdx, rsi
    rdx = t299;

    // 0x1404edce2: add rdx, rcx
    rdx = t300;

    // 0x1404edce5: add rdx, rdi
    rdx = v8837;

    // 0x1404edce8: add rdx, r8
    rdx = t301;

    // 0x1404edceb: add rdx, r9
    rdx = t302;

    // 0x1404edcf8: add rcx, rdx
    rcx = t303;

    // 0x1404edcfb: add rcx, qword ptr [rbp - 0x20]
    rcx = t304;

    // 0x1404edcff: mov r12, rax
    r12 = v8778;

    // 0x1404edd09: pop rbp
    rbp = v2057;

    // 0x1403904f3: mov rsp, r12
    rsp = v8887;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8009;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8022;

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
    rsi = v8037;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8244;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8376;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8616;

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
    rbx = v8653;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8770;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140390503: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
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
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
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

    // 0x140416631: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141972106: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141972117: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfb;
    *(uint8_t*)0x7fff001fefde = 0x75;
    *(uint8_t*)0x7fff001fefdd = 0x48;
    *(uint8_t*)0x7fff001fefdc = 0xd;
    *(uint8_t*)0x7fff001fefdb = 0x6b;
    *(uint8_t*)0x7fff001fefda = 0xc3;
    *(uint8_t*)0x7fff001fefd9 = 0x29;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404eca57: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404eca8c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb846c81e879987ad;

    // 0x1404eca9f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb846c81e879987ae;

    // 0x1404ecaa8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2838;

    // 0x1404ecab9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2857;

    // 0x1404ecabd: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1404ecae5: cmp r13, r9
    *(bytes<0>*)<sym> = 0x7a00cfde2de7d64f;

    // 0x1404ecafb: cmp r13, r9
    *(bytes<0>*)<sym> = 0x7a00cfde2de7d650;

    // 0x1404ecb28: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2944;

    // 0x1404ecb38: cmp r13, r9
    *(bytes<0>*)<sym> = 0x4d3ff225bec3d38;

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
    *(uint8_t*)0x7fff001fedf7 = t389;
    *(uint8_t*)0x7fff001fedf6 = t390;
    *(uint8_t*)0x7fff001fedf5 = t391;
    *(uint8_t*)0x7fff001fedf4 = t392;
    *(uint8_t*)0x7fff001fedf3 = t393;
    *(uint8_t*)0x7fff001fedf2 = t394;
    *(uint8_t*)0x7fff001fedf1 = t395;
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
    *(uint8_t*)0x7fff001fedff = t396;
    *(uint8_t*)0x7fff001fedfe = t397;
    *(uint8_t*)0x7fff001fedfd = t398;
    *(uint8_t*)0x7fff001fedfc = t399;
    *(uint8_t*)0x7fff001fedfb = t400;
    *(uint8_t*)0x7fff001fedfa = t401;
    *(uint8_t*)0x7fff001fedf9 = t402;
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
    *(uint8_t*)0x7fff001feda7 = t403;
    *(uint8_t*)0x7fff001feda6 = t404;
    *(uint8_t*)0x7fff001feda5 = t405;
    *(uint8_t*)0x7fff001feda4 = t406;
    *(uint8_t*)0x7fff001feda3 = t407;
    *(uint8_t*)0x7fff001feda2 = t408;
    *(uint8_t*)0x7fff001feda1 = t409;
    *(uint64_t*)0x7fff001feda0 = v3752;

    // 0x1404ecdcd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t410;
    *(uint8_t*)0x7fff001fedae = t411;
    *(uint8_t*)0x7fff001fedad = t412;
    *(uint8_t*)0x7fff001fedac = t413;
    *(uint8_t*)0x7fff001fedab = t414;
    *(uint8_t*)0x7fff001fedaa = t415;
    *(uint8_t*)0x7fff001feda9 = t416;
    *(uint64_t*)0x7fff001feda8 = v3832;

    // 0x1404ecde4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t417;
    *(uint8_t*)0x7fff001fece6 = t418;
    *(uint8_t*)0x7fff001fece5 = t419;
    *(uint8_t*)0x7fff001fece4 = t420;
    *(uint8_t*)0x7fff001fece3 = t421;
    *(uint8_t*)0x7fff001fece2 = t422;
    *(uint8_t*)0x7fff001fece1 = t423;
    *(uint64_t*)0x7fff001fece0 = v3639;

    // 0x1404ece1d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t424;
    *(uint8_t*)0x7fff001fedb6 = t425;
    *(uint8_t*)0x7fff001fedb5 = t426;
    *(uint8_t*)0x7fff001fedb4 = t427;
    *(uint8_t*)0x7fff001fedb3 = t428;
    *(uint8_t*)0x7fff001fedb2 = t429;
    *(uint8_t*)0x7fff001fedb1 = t430;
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
    *(bytes<0>*)<sym> = t431;

    // 0x1404ece95: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t432;
    *(uint8_t*)0x7fff001fed86 = t433;
    *(uint8_t*)0x7fff001fed85 = t434;
    *(uint8_t*)0x7fff001fed84 = t435;
    *(uint8_t*)0x7fff001fed83 = t436;
    *(uint8_t*)0x7fff001fed82 = t437;
    *(uint8_t*)0x7fff001fed81 = t438;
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
    *(uint8_t*)0x7fff001fed17 = t439;
    *(uint8_t*)0x7fff001fed16 = t440;
    *(uint8_t*)0x7fff001fed15 = t441;
    *(uint8_t*)0x7fff001fed14 = t442;
    *(uint8_t*)0x7fff001fed13 = t443;
    *(uint8_t*)0x7fff001fed12 = t444;
    *(uint8_t*)0x7fff001fed11 = t445;
    *(uint64_t*)0x7fff001fed10 = v4163;

    // 0x1404ed016: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t446;
    *(uint8_t*)0x7fff001fed0e = t447;
    *(uint8_t*)0x7fff001fed0d = t448;
    *(uint8_t*)0x7fff001fed0c = t449;
    *(uint8_t*)0x7fff001fed0b = t450;
    *(uint8_t*)0x7fff001fed0a = t451;
    *(uint8_t*)0x7fff001fed09 = t452;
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
    *(uint8_t*)0x7fff001feddf = t453;
    *(uint8_t*)0x7fff001fedde = t454;
    *(uint8_t*)0x7fff001feddd = t455;
    *(uint8_t*)0x7fff001feddc = t456;
    *(uint8_t*)0x7fff001feddb = t457;
    *(uint8_t*)0x7fff001fedda = t458;
    *(uint8_t*)0x7fff001fedd9 = t459;
    *(uint64_t*)0x7fff001fedd8 = v4626;

    // 0x1404ed052: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t460;
    *(uint8_t*)0x7fff001fedce = t461;
    *(uint8_t*)0x7fff001fedcd = t462;
    *(uint8_t*)0x7fff001fedcc = t463;
    *(uint8_t*)0x7fff001fedcb = t464;
    *(uint8_t*)0x7fff001fedca = t465;
    *(uint8_t*)0x7fff001fedc9 = t466;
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
    *(uint8_t*)0x7fff001fed2f = 0x18;
    *(uint8_t*)0x7fff001fed2e = 0x31;
    *(uint8_t*)0x7fff001fed2d = 0x12;
    *(uint8_t*)0x7fff001fed2c = 0xc3;
    *(uint8_t*)0x7fff001fed2b = 0xc9;
    *(uint8_t*)0x7fff001fed2a = 0x94;
    *(uint8_t*)0x7fff001fed29 = 0x7c;
    *(uint64_t*)0x7fff001fed28 = v5219;

    // 0x1404ed24f: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xfb;
    *(uint8_t*)0x7fff001fed26 = 0x75;
    *(uint8_t*)0x7fff001fed25 = 0x48;
    *(uint8_t*)0x7fff001fed24 = 0xd;
    *(uint8_t*)0x7fff001fed23 = 0x6b;
    *(uint8_t*)0x7fff001fed22 = 0xc3;
    *(uint8_t*)0x7fff001fed21 = 0x29;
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
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0x23;
    *(uint8_t*)0x7fff001fed35 = 0xd;
    *(uint8_t*)0x7fff001fed34 = 0xfe;
    *(uint8_t*)0x7fff001fed33 = 0xcd;
    *(uint8_t*)0x7fff001fed32 = 0x3;
    *(uint8_t*)0x7fff001fed31 = 0x44;
    *(uint64_t*)0x7fff001fed30 = v5298;

    // 0x1404ed31f: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1404ed331: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed33b: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t467;
    *(uint8_t*)0x7fff001fed1e = t468;
    *(uint8_t*)0x7fff001fed1d = t469;
    *(uint8_t*)0x7fff001fed1c = t470;
    *(uint8_t*)0x7fff001fed1b = t471;
    *(uint8_t*)0x7fff001fed1a = t472;
    *(uint8_t*)0x7fff001fed19 = t473;
    *(uint64_t*)0x7fff001fed18 = v5542;

    // 0x1404ed346: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t474;
    *(uint8_t*)0x7fff001fee0e = t475;
    *(uint8_t*)0x7fff001fee0d = t476;
    *(uint8_t*)0x7fff001fee0c = t477;
    *(uint8_t*)0x7fff001fee0b = t478;
    *(uint8_t*)0x7fff001fee0a = t479;
    *(uint8_t*)0x7fff001fee09 = t480;
    *(uint64_t*)0x7fff001fee08 = v5555;

    // 0x1404ed34e: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t481;
    *(uint8_t*)0x7fff001fed7e = t482;
    *(uint8_t*)0x7fff001fed7d = t483;
    *(uint8_t*)0x7fff001fed7c = t484;
    *(uint8_t*)0x7fff001fed7b = t485;
    *(uint8_t*)0x7fff001fed7a = t486;
    *(uint8_t*)0x7fff001fed79 = t487;
    *(uint64_t*)0x7fff001fed78 = v5568;

    // 0x1404ed35c: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t488;
    *(uint8_t*)0x7fff001fed06 = t489;
    *(uint8_t*)0x7fff001fed05 = t490;
    *(uint8_t*)0x7fff001fed04 = t491;
    *(uint8_t*)0x7fff001fed03 = t492;
    *(uint8_t*)0x7fff001fed02 = t493;
    *(uint8_t*)0x7fff001fed01 = t494;
    *(uint64_t*)0x7fff001fed00 = v5581;

    // 0x1404ed36a: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t495;
    *(uint8_t*)0x7fff001fecde = t496;
    *(uint8_t*)0x7fff001fecdd = t497;
    *(uint8_t*)0x7fff001fecdc = t498;
    *(uint8_t*)0x7fff001fecdb = t499;
    *(uint8_t*)0x7fff001fecda = t500;
    *(uint8_t*)0x7fff001fecd9 = t501;
    *(uint64_t*)0x7fff001fecd8 = v5594;

    // 0x1404ed378: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t502;
    *(uint8_t*)0x7fff001fede6 = t503;
    *(uint8_t*)0x7fff001fede5 = t504;
    *(uint8_t*)0x7fff001fede4 = t505;
    *(uint8_t*)0x7fff001fede3 = t506;
    *(uint8_t*)0x7fff001fede2 = t507;
    *(uint8_t*)0x7fff001fede1 = t508;
    *(uint64_t*)0x7fff001fede0 = v5607;

    // 0x1404ed383: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t509;
    *(uint8_t*)0x7fff001fecd6 = t510;
    *(uint8_t*)0x7fff001fecd5 = t511;
    *(uint8_t*)0x7fff001fecd4 = t512;
    *(uint8_t*)0x7fff001fecd3 = t513;
    *(uint8_t*)0x7fff001fecd2 = t514;
    *(uint8_t*)0x7fff001fecd1 = t515;
    *(uint64_t*)0x7fff001fecd0 = v5620;

    // 0x1404ed39c: mov qword ptr [r9 + r13], r12
    *(uint8_t*)0x7fff001fecbf = t516;
    *(uint8_t*)0x7fff001fecbe = t517;
    *(uint8_t*)0x7fff001fecbd = t518;
    *(uint8_t*)0x7fff001fecbc = t519;
    *(uint8_t*)0x7fff001fecbb = t520;
    *(uint8_t*)0x7fff001fecba = t521;
    *(uint8_t*)0x7fff001fecb9 = t522;
    *(uint64_t*)0x7fff001fecb8 = v5637;

    // 0x1404ed3a0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xd2424a;

    // 0x1404ed3e3: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed3f2: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed406: mov word ptr [r10 + r9], r15w
    *(uint8_t*)0x7fff001fecb9 = 0x2a;
    *(uint16_t*)0x7fff001fecb8 = 0x2a37;

    // 0x1404ed410: cmp edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x1aa8f1c;

    // 0x1404ed437: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = v5640;
    *(uint8_t*)0x7fff001fee2e = v5641;
    *(uint8_t*)0x7fff001fee2d = v5642;
    *(uint8_t*)0x7fff001fee2c = v5643;
    *(uint8_t*)0x7fff001fee2b = v5644;
    *(uint8_t*)0x7fff001fee2a = v5645;
    *(uint8_t*)0x7fff001fee29 = v5813;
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
    *(uint8_t*)0x7fff001fedf9 = 0x0;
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
    *(uint8_t*)0x7fff001ff00f = 0xbb;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0xc3;
    *(uint8_t*)0x7fff001ff00a = 0x7b;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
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
    *(bytes<0>*)<sym> = t523;

    // 0x1404ed6aa: movzx ecx, dl
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x1404ed6ad: and r15d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x1404ed716: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t527;
    *(uint8_t*)0x7fff001fedde = t528;
    *(uint8_t*)0x7fff001feddd = t529;
    *(uint8_t*)0x7fff001feddc = t530;
    *(uint8_t*)0x7fff001feddb = t531;
    *(uint8_t*)0x7fff001fedda = t532;
    *(uint8_t*)0x7fff001fedd9 = t533;
    *(uint64_t*)0x7fff001fedd8 = v6594;

    // 0x1404ed71d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t534;
    *(uint8_t*)0x7fff001fee16 = t535;
    *(uint8_t*)0x7fff001fee15 = t536;
    *(uint8_t*)0x7fff001fee14 = t537;
    *(uint8_t*)0x7fff001fee13 = t538;
    *(uint8_t*)0x7fff001fee12 = t539;
    *(uint8_t*)0x7fff001fee11 = t540;
    *(uint64_t*)0x7fff001fee10 = v6734;

    // 0x1404ed7c8: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t541;
    *(uint8_t*)0x7fff001fedd6 = t542;
    *(uint8_t*)0x7fff001fedd5 = t543;
    *(uint8_t*)0x7fff001fedd4 = t544;
    *(uint8_t*)0x7fff001fedd3 = t545;
    *(uint8_t*)0x7fff001fedd2 = t546;
    *(uint8_t*)0x7fff001fedd1 = t547;
    *(uint64_t*)0x7fff001fedd0 = v6961;

    // 0x1404ed7d9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x91;
    *(uint8_t*)0x7fff001fee1e = 0xe9;
    *(uint8_t*)0x7fff001fee1d = 0xa2;
    *(uint8_t*)0x7fff001fee1c = 0xb2;
    *(uint8_t*)0x7fff001fee1b = 0x7b;
    *(uint8_t*)0x7fff001fee1a = 0x8;
    *(uint8_t*)0x7fff001fee19 = 0x86;
    *(uint64_t*)0x7fff001fee18 = v6982;

    // 0x1404ed815: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t548;
    *(uint8_t*)0x7fff001fedce = t549;
    *(uint8_t*)0x7fff001fedcd = t550;
    *(uint8_t*)0x7fff001fedcc = t551;
    *(uint8_t*)0x7fff001fedcb = t552;
    *(uint8_t*)0x7fff001fedca = t553;
    *(uint8_t*)0x7fff001fedc9 = t554;
    *(uint64_t*)0x7fff001fedc8 = v6950;

    // 0x1404ed81f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t555;
    *(uint8_t*)0x7fff001fedf6 = t556;
    *(uint8_t*)0x7fff001fedf5 = t557;
    *(uint8_t*)0x7fff001fedf4 = t558;
    *(uint8_t*)0x7fff001fedf3 = t559;
    *(uint8_t*)0x7fff001fedf2 = t560;
    *(uint8_t*)0x7fff001fedf1 = t561;
    *(uint64_t*)0x7fff001fedf0 = v7114;

    // 0x1404ed82a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t562;
    *(uint8_t*)0x7fff001fee0e = t563;
    *(uint8_t*)0x7fff001fee0d = t564;
    *(uint8_t*)0x7fff001fee0c = t565;
    *(uint8_t*)0x7fff001fee0b = t566;
    *(uint8_t*)0x7fff001fee0a = t567;
    *(uint8_t*)0x7fff001fee09 = t568;
    *(uint64_t*)0x7fff001fee08 = v7136;

    // 0x1404ed888: movzx ecx, cl
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x1404ed88b: and ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1404ed897: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t572;
    *(uint8_t*)0x7fff001fed9e = t573;
    *(uint8_t*)0x7fff001fed9d = t574;
    *(uint8_t*)0x7fff001fed9c = t575;
    *(uint8_t*)0x7fff001fed9b = t576;
    *(uint8_t*)0x7fff001fed9a = t577;
    *(uint8_t*)0x7fff001fed99 = t578;
    *(uint64_t*)0x7fff001fed98 = v7276;

    // 0x1404ed8d3: mov edi, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x1404ed8d6: or edi, esi
    *(bytes<0>*)<sym> = t580;

    // 0x1404ed8d8: cmp rdx, rax
    *(bytes<0>*)<sym> = t581;

    // 0x1404ed8db: adc r13d, esi
    *(bytes<0>*)<sym> = t582;

    // 0x1404ed8e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t583;

    // 0x1404ed8e4: sbb r13d, edi
    *(bytes<0>*)<sym> = t584;

    // 0x1404ed8ee: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t585;
    *(uint8_t*)0x7fff001feda6 = t586;
    *(uint8_t*)0x7fff001feda5 = t587;
    *(uint8_t*)0x7fff001feda4 = t588;
    *(uint8_t*)0x7fff001feda3 = t589;
    *(uint8_t*)0x7fff001feda2 = t590;
    *(uint8_t*)0x7fff001feda1 = t591;
    *(uint64_t*)0x7fff001feda0 = v7411;

    // 0x1404ed8f9: mov eax, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x1404ed8fc: or eax, r14d
    *(bytes<0>*)<sym> = t593;

    // 0x1404ed8ff: lea esi, [r10 + r14]
    *(bytes<0>*)<sym> = t594;

    // 0x1404ed905: sub esi, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1404ed90d: mov eax, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x1404ed910: and eax, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x1404ed913: and ebx, r15d
    *(bytes<0>*)<sym> = t597;

    // 0x1404ed916: and esi, r15d
    *(bytes<0>*)<sym> = t598;

    // 0x1404ed920: mov edi, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x1404ed922: and edi, r15d
    *(bytes<0>*)<sym> = t600;

    // 0x1404ed92c: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t601;

    // 0x1404ed930: or ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x1404ed935: cmp eax, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x1404ed93d: cmp esi, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x1404ed942: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t605;
    *(uint32_t*)0x7fff001fee24 = t606;

    // 0x1404ed945: add r8d, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x1404ed94b: sub r8d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x1404ed94e: sub r8d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x1404ed95b: and r9d, r15d
    *(bytes<0>*)<sym> = t610;

    // 0x1404ed95e: and eax, r15d
    *(bytes<0>*)<sym> = t611;

    // 0x1404ed96f: mov eax, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x1404ed972: and eax, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x1404ed975: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = t614;
    *(uint8_t*)0x7fff001fedaa = t615;
    *(uint8_t*)0x7fff001feda9 = t616;
    *(uint32_t*)0x7fff001feda8 = v7648;

    // 0x1404ed97b: lea eax, [r10 + r12]
    *(bytes<0>*)<sym> = t617;

    // 0x1404ed97f: or r10d, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x1404ed985: cmp edi, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x1404ed98c: mov dword ptr [rbp - 0x80], r13d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t620;

    // 0x1404ed990: add edx, r13d
    *(bytes<0>*)<sym> = t621;

    // 0x1404ed995: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t622;

    // 0x1404ed99e: mov edi, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x1404ed9a0: and edi, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x1404ed9a3: or edi, r11d
    *(bytes<0>*)<sym> = t625;

    // 0x1404ed9a9: cmp r8d, r9d
    *(bytes<0>*)<sym> = t626;

    // 0x1404ed9b0: mov r9d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t606;

    // 0x1404ed9b4: add ecx, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x1404ed9b7: neg ecx
    *(bytes<0>*)<sym> = t628;

    // 0x1404ed9bc: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t629;

    // 0x1404ed9d3: mov esi, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x1404ed9d6: and esi, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x1404ed9d9: or esi, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x1404ed9dc: add eax, edi
    *(bytes<0>*)<sym> = t633;

    // 0x1404ed9e1: and r9d, r15d
    *(bytes<0>*)<sym> = t634;

    // 0x1404ed9e4: sub eax, r10d
    *(bytes<0>*)<sym> = t635;

    // 0x1404ed9e7: sub eax, esi
    *(bytes<0>*)<sym> = t636;

    // 0x1404ed9e9: and r15d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x1404ed9ff: mov ecx, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x1404eda0a: cmp dword ptr [rbp - 0x88], r9d
    *(bytes<0>*)<sym> = t639;

    // 0x1404eda1a: add edi, r12d
    *(bytes<0>*)<sym> = t640;

    // 0x1404eda1d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t641;

    // 0x1404eda2e: cmp r15d, r9d
    *(bytes<0>*)<sym> = t642;

    // 0x1404eda39: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t643;
    *(uint8_t*)0x7fff001fee46 = t644;
    *(uint8_t*)0x7fff001fee45 = t645;
    *(uint8_t*)0x7fff001fee44 = t646;
    *(uint8_t*)0x7fff001fee43 = t647;
    *(uint8_t*)0x7fff001fee42 = t648;
    *(uint8_t*)0x7fff001fee41 = t649;
    *(uint64_t*)0x7fff001fee40 = v7996;

    // 0x1404eda41: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t650;
    *(uint8_t*)0x7fff001fee4e = t651;
    *(uint8_t*)0x7fff001fee4d = t652;
    *(uint8_t*)0x7fff001fee4c = t653;
    *(uint8_t*)0x7fff001fee4b = t654;
    *(uint8_t*)0x7fff001fee4a = t655;
    *(uint8_t*)0x7fff001fee49 = t656;
    *(uint64_t*)0x7fff001fee48 = v8009;

    // 0x1404eda4a: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t657;
    *(uint8_t*)0x7fff001fee76 = t658;
    *(uint8_t*)0x7fff001fee75 = t659;
    *(uint8_t*)0x7fff001fee74 = t660;
    *(uint8_t*)0x7fff001fee73 = t661;
    *(uint8_t*)0x7fff001fee72 = t662;
    *(uint8_t*)0x7fff001fee71 = t663;
    *(uint64_t*)0x7fff001fee70 = v8022;

    // 0x1404eda59: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t664;
    *(uint8_t*)0x7fff001feece = t665;
    *(uint8_t*)0x7fff001feecd = t666;
    *(uint8_t*)0x7fff001feecc = t667;
    *(uint8_t*)0x7fff001feecb = t668;
    *(uint8_t*)0x7fff001feeca = t669;
    *(uint8_t*)0x7fff001feec9 = t670;
    *(uint64_t*)0x7fff001feec8 = v8037;

    // 0x1404eda68: add esi, r10d
    *(bytes<0>*)<sym> = t671;

    // 0x1404eda6b: neg esi
    *(bytes<0>*)<sym> = t672;

    // 0x1404eda6d: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t673;

    // 0x1404eda7d: movzx eax, bl
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x1404edae8: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t676;
    *(uint8_t*)0x7fff001fef2e = t677;
    *(uint8_t*)0x7fff001fef2d = t678;
    *(uint8_t*)0x7fff001fef2c = t679;
    *(uint8_t*)0x7fff001fef2b = t680;
    *(uint8_t*)0x7fff001fef2a = t681;
    *(uint8_t*)0x7fff001fef29 = t682;
    *(uint64_t*)0x7fff001fef28 = v8244;

    // 0x1404edb4c: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t683;
    *(uint8_t*)0x7fff001fef36 = t684;
    *(uint8_t*)0x7fff001fef35 = t685;
    *(uint8_t*)0x7fff001fef34 = t686;
    *(uint8_t*)0x7fff001fef33 = t687;
    *(uint8_t*)0x7fff001fef32 = t688;
    *(uint8_t*)0x7fff001fef31 = t689;
    *(uint64_t*)0x7fff001fef30 = v8376;

    // 0x1404edb6e: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0xa0;

    // 0x1404edc34: mov qword ptr [rax + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t690;
    *(uint8_t*)0x7fff001fef46 = t691;
    *(uint8_t*)0x7fff001fef45 = t692;
    *(uint8_t*)0x7fff001fef44 = t693;
    *(uint8_t*)0x7fff001fef43 = t694;
    *(uint8_t*)0x7fff001fef42 = t695;
    *(uint8_t*)0x7fff001fef41 = t696;
    *(uint64_t*)0x7fff001fef40 = v8616;

    // 0x1404edc5b: mov qword ptr [rax + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t697;
    *(uint8_t*)0x7fff001fef96 = t698;
    *(uint8_t*)0x7fff001fef95 = t699;
    *(uint8_t*)0x7fff001fef94 = t700;
    *(uint8_t*)0x7fff001fef93 = t701;
    *(uint8_t*)0x7fff001fef92 = t702;
    *(uint8_t*)0x7fff001fef91 = t703;
    *(uint64_t*)0x7fff001fef90 = v8653;

    // 0x1404edcba: mov qword ptr [rax + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t704;
    *(uint8_t*)0x7fff001fefb6 = t705;
    *(uint8_t*)0x7fff001fefb5 = t706;
    *(uint8_t*)0x7fff001fefb4 = t707;
    *(uint8_t*)0x7fff001fefb3 = t708;
    *(uint8_t*)0x7fff001fefb2 = t709;
    *(uint8_t*)0x7fff001fefb1 = t710;
    *(uint64_t*)0x7fff001fefb0 = v8770;

    // 0x1403904f6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1403904fb;

    // 0x140390503: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x140390507;

    // 0xbb7ba0adc37baa20: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t711;
    *(uint8_t*)0xbb7ba0adc37baa20 = t711;

    // 0xbb7ba0adc37baa22: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t712;
    *(uint8_t*)0xbb7ba0adc37baa20 = t712;

    // 0xbb7ba0adc37baa24: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t713;
    *(uint8_t*)0xbb7ba0adc37baa20 = t713;

    // 0xbb7ba0adc37baa26: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t714;
    *(uint8_t*)0xbb7ba0adc37baa20 = t714;

    // 0xbb7ba0adc37baa28: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t715;
    *(uint8_t*)0xbb7ba0adc37baa20 = t715;

    // 0xbb7ba0adc37baa2a: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t716;
    *(uint8_t*)0xbb7ba0adc37baa20 = t716;

    // 0xbb7ba0adc37baa2c: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t717;
    *(uint8_t*)0xbb7ba0adc37baa20 = t717;

    // 0xbb7ba0adc37baa2e: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t718;
    *(uint8_t*)0xbb7ba0adc37baa20 = t718;

    // 0xbb7ba0adc37baa30: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t719;
    *(uint8_t*)0xbb7ba0adc37baa20 = t719;

    // 0xbb7ba0adc37baa32: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t720;
    *(uint8_t*)0xbb7ba0adc37baa20 = t720;

    // 0xbb7ba0adc37baa34: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t721;
    *(uint8_t*)0xbb7ba0adc37baa20 = t721;

    // 0xbb7ba0adc37baa36: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t722;
    *(uint8_t*)0xbb7ba0adc37baa20 = t722;

    // 0xbb7ba0adc37baa38: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t723;
    *(uint8_t*)0xbb7ba0adc37baa20 = t723;

    // 0xbb7ba0adc37baa3a: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t724;
    *(uint8_t*)0xbb7ba0adc37baa20 = t724;

    // 0xbb7ba0adc37baa3c: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t725;
    *(uint8_t*)0xbb7ba0adc37baa20 = t725;

    // 0xbb7ba0adc37baa3e: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t726;
    *(uint8_t*)0xbb7ba0adc37baa20 = t726;

    // 0xbb7ba0adc37baa40: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t727;
    *(uint8_t*)0xbb7ba0adc37baa20 = t727;

    // 0xbb7ba0adc37baa42: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t728;
    *(uint8_t*)0xbb7ba0adc37baa20 = t728;

    // 0xbb7ba0adc37baa44: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t729;
    *(uint8_t*)0xbb7ba0adc37baa20 = t729;

    // 0xbb7ba0adc37baa46: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t730;
    *(uint8_t*)0xbb7ba0adc37baa20 = t730;

    // 0xbb7ba0adc37baa48: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t731;
    *(uint8_t*)0xbb7ba0adc37baa20 = t731;

    // 0xbb7ba0adc37baa4a: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t732;
    *(uint8_t*)0xbb7ba0adc37baa20 = t732;

    // 0xbb7ba0adc37baa4c: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t733;
    *(uint8_t*)0xbb7ba0adc37baa20 = t733;

    // 0xbb7ba0adc37baa4e: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t734;
    *(uint8_t*)0xbb7ba0adc37baa20 = t734;

    // 0xbb7ba0adc37baa50: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t735;
    *(uint8_t*)0xbb7ba0adc37baa20 = t735;

    // 0xbb7ba0adc37baa52: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t736;
    *(uint8_t*)0xbb7ba0adc37baa20 = t736;

    // 0xbb7ba0adc37baa54: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t737;
    *(uint8_t*)0xbb7ba0adc37baa20 = t737;

    // 0xbb7ba0adc37baa56: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t738;
    *(uint8_t*)0xbb7ba0adc37baa20 = t738;

    // 0xbb7ba0adc37baa58: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t739;
    *(uint8_t*)0xbb7ba0adc37baa20 = t739;

    // 0xbb7ba0adc37baa5a: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t740;
    *(uint8_t*)0xbb7ba0adc37baa20 = t740;

    // 0xbb7ba0adc37baa5c: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t741;
    *(uint8_t*)0xbb7ba0adc37baa20 = t741;

    // 0xbb7ba0adc37baa5e: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t742;
    *(uint8_t*)0xbb7ba0adc37baa20 = t742;

    // 0xbb7ba0adc37baa60: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t743;
    *(uint8_t*)0xbb7ba0adc37baa20 = t743;

    // 0xbb7ba0adc37baa62: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t744;
    *(uint8_t*)0xbb7ba0adc37baa20 = t744;

    // 0xbb7ba0adc37baa64: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t745;
    *(uint8_t*)0xbb7ba0adc37baa20 = t745;

    // 0xbb7ba0adc37baa66: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t746;
    *(uint8_t*)0xbb7ba0adc37baa20 = t746;

    // 0xbb7ba0adc37baa68: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t747;
    *(uint8_t*)0xbb7ba0adc37baa20 = t747;

    // 0xbb7ba0adc37baa6a: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t748;
    *(uint8_t*)0xbb7ba0adc37baa20 = t748;

    // 0xbb7ba0adc37baa6c: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t749;
    *(uint8_t*)0xbb7ba0adc37baa20 = t749;

    // 0xbb7ba0adc37baa6e: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t750;
    *(uint8_t*)0xbb7ba0adc37baa20 = t750;

    // 0xbb7ba0adc37baa70: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t751;
    *(uint8_t*)0xbb7ba0adc37baa20 = t751;

    // 0xbb7ba0adc37baa72: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t752;
    *(uint8_t*)0xbb7ba0adc37baa20 = t752;

    // 0xbb7ba0adc37baa74: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = t753;
    *(uint8_t*)0xbb7ba0adc37baa20 = t753;
```
