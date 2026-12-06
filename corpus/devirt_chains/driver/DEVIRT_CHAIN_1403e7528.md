# Devirtualized pseudocode — chain driver_1403e7528

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e7528` |
| seed | `0xfc2d8e3cdd0e544f` |
| insns_emulated | `1572` |
| expected_insns | `1428` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1369 |
| raw mem_writes | 1970 |
| stmts after lifting | 3339 |
| constant-only writes before fold | 2075 |
| constant-only writes after fold  | 2075 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1267 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2792)
    t2 = (v2894 + v2886)
    t3 = (v4651 ^ v4647)
    t4 = (v4653 * v4647)
    t5 = (v4664 >> 0x3c)
    t6 = (v4673 >> 0x20)
    t7 = (v4675 >> (zext<64>(extract<7:0>(v4666)) & 0x3f))
    t8 = (v4682 ^ v4660)
    t9 = (v4703 * v4647)
   t10 = (v4716 ^ v4714)
   t11 = (v4718 * v4714)
   t12 = (v4729 >> 0x3c)
   t13 = (v4738 >> 0x20)
   t14 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t15 = (v4747 ^ v4725)
   t16 = (v4754 * v4714)
   t17 = (v4761 ^ v4710)
   t18 = concat(0x0, ((v4812 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4816)
   t20 = (v4828 ^ v4826)
   t21 = (v4830 * v4826)
   t22 = (v4841 >> 0x3c)
   t23 = (v4850 >> 0x20)
   t24 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t25 = (v4859 ^ v4837)
   t26 = (v4866 * v4826)
   t27 = (v4873 ^ v4710)
   t28 = concat(0x0, ((v4912 == 1) ? 0x1 : 0x0))
   t29 = (v4929 ^ v4927)
   t30 = (v4931 * v4927)
   t31 = (v4942 >> 0x3c)
   t32 = (v4951 >> 0x20)
   t33 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
   t34 = (v4960 ^ v4938)
   t35 = (v4967 * v4927)
   t36 = concat(extract<63:8>(v4978), (((v4812 == 1) ? 0x1 : 0x0) & ((v4912 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, (0x1 & (((v4812 == 1) ? 0x1 : 0x0) & ((v4912 == 1) ? 0x1 : 0x0))))
   t38 = (v4974 ^ v4884)
   t39 = concat(0x0, ((v5011 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v5025)
   t41 = zext<?>(v5028)
   t42 = (v5077 * v4649)
   t43 = (v5062 * v5083)
   t44 = (v5079 + v5085)
   t45 = (v5089 * v5029)
   t46 = (v5114 * v4649)
   t47 = (v5085 - v5097)
   t48 = (v5121 + v5125)
   t49 = (v5389 * v5372)
   t50 = (v5374 * v5395)
   t51 = (v5391 + v5397)
   t52 = (v5401 * v5029)
   t53 = (v5426 * v5372)
   t54 = (v5397 - v5409)
   t55 = (v5433 + v5437)
   t56 = (v6822 ^ v6820)
   t57 = (v6824 * v6820)
   t58 = (v6835 >> 0x3c)
   t59 = (v6844 >> 0x20)
   t60 = (v6846 >> (zext<64>(extract<7:0>(v6837)) & 0x3f))
   t61 = (v6853 ^ v6831)
   t62 = (v6864 * v6820)
   t63 = (v6871 ^ v4710)
   t64 = (v6882 - v6917)
   t65 = (v6933 + v6925)
   t66 = (v6935 * v5029)
   t67 = (v6943 + v6917)
   t68 = -(v7068)
   t69 = (v7078 - v6947)
   t70 = (v7436 + v7416)
   t71 = (v7452 + v7444)
   t72 = (v7506 ^ v7502)
   t73 = (v7508 * v7502)
   t74 = (v7519 >> 0x3c)
   t75 = (v7528 >> 0x20)
   t76 = (v7530 >> (zext<64>(extract<7:0>(v7521)) & 0x3f))
   t77 = (v7544 + v7494)
   t78 = (v7537 ^ v7515)
   t79 = (v7554 * v7502)
   t80 = (v7567 ^ v7565)
   t81 = (v7569 * v7565)
   t82 = (v7580 >> 0x3c)
   t83 = (v7589 >> 0x20)
   t84 = (v7591 >> (zext<64>(extract<7:0>(v7582)) & 0x3f))
   t85 = (v7598 ^ v7576)
   t86 = (v7605 * v7565)
   t87 = (v7612 ^ v7561)
   t88 = (v7625 ^ v7623)
   t89 = (v7627 * v7623)
   t90 = (v7638 >> 0x3c)
   t91 = (v7647 >> 0x20)
   t92 = (v7649 >> (zext<64>(extract<7:0>(v7640)) & 0x3f))
   t93 = (v7663 ^ v7616)
   t94 = (v7656 ^ v7634)
   t95 = (v7672 * v7623)
   t96 = (v7679 ^ v7561)
   t97 = (v7690 ^ v7683)
   t98 = (v7692 | v7665)
   t99 = (v7708 ^ v7706)
  t100 = (v7710 * v7706)
  t101 = (v7721 >> 0x3c)
  t102 = (v7730 >> 0x20)
  t103 = (v7732 >> (zext<64>(extract<7:0>(v7723)) & 0x3f))
  t104 = (v7739 ^ v7717)
  t105 = (v7746 * v7706)
  t106 = (v7753 ^ v7561)
  t107 = (v7764 ^ v7757)
  t108 = (v7766 | v7699)
  t109 = concat(0x0, ((v7811 == 1) ? 0x1 : 0x0))
  t110 = (v7828 * v7504)
  t111 = (v7836 * v7834)
  t112 = (v7842 * v7504)
  t113 = (v7848 * v7504)
  t114 = (v7504 ^ v7859)
  t115 = (v7861 * v7859)
  t116 = (v7872 >> 0x3c)
  t117 = (v7881 >> 0x20)
  t118 = (v7883 >> (zext<64>(extract<7:0>(v7874)) & 0x3f))
  t119 = (v7890 ^ v7868)
  t120 = (v7897 * v7859)
  t121 = (v7904 ^ v7561)
  t122 = (v7926 - v6947)
  t123 = (v7960 + v7952)
  t124 = (v6947 + v3200)
  t125 = (v7994 + v8026)
  t126 = (v8067 + v7838)
  t127 = (v8085 + v7838)
  t128 = (v8089 - v8099)
  t129 = (v8111 + v8103)
  t130 = (v8113 * v8121)
  t131 = (v8123 + v8099)
  t132 = (v7830 + v8127)
  t133 = (v7844 - v8127)
  t134 = (v7855 - v8127)
  t135 = (v8253 - v8055)
  t136 = (v8255 - v8249)
  t137 = (v8313 * v8263)
  t138 = (v8324 + v8320)
  t139 = concat(extract<63:8>(v8214), 0x1)
  t140 = zext<?>(v8619)
  t141 = (v8793 | v8795)
  t142 = (v8813 * v8783)
  t143 = (v8797 * v8861)
  t144 = (v8879 - v8887)
  t145 = (v8861 - v8887)
  t146 = (v8887 + v4082)
  t147 = (v9133 * v9140)
  t148 = (v9148 * v9150)
  t149 = (v9152 + v9146)
  t150 = (v9156 + v5097)
  t151 = (v9140 * v9150)
  t152 = (v9172 + v5125)
  t153 = (v9231 * v9238)
  t154 = (v9246 * v9248)
  t155 = (v9250 + v9244)
  t156 = (v9254 + v5409)
  t157 = (v9238 * v9248)
  t158 = (v9270 + v5437)
  t159 = zext<?>(v9366)
  t160 = zext<?>(v9369)
  t161 = zext<?>(v9379)
  t162 = zext<?>(v9387)
  t163 = zext<?>(v9395)
  t164 = (v9403 * v9347)
  t165 = (v9396 * v9333)
  t166 = (v9413 + v9331)
  t167 = (v9425 + zext<?>(v9419))
  t168 = (v9513 - v9415)
  t169 = (v9521 - (v9405 + zext<?>(v9531)))
  t170 = (v9427 + zext<?>(v9555))
  t171 = (v9333 - v9415)
  t172 = (v9347 - (v9405 + zext<?>(v9584)))
  t173 = (v9590 - zext<?>(v9600))
  t174 = (v9561 + zext<?>(v9626))
  t175 = (v9675 * v9677)
  t176 = (v9693 * v9695)
  t177 = (v9701 - v9697)
  t178 = (v9685 - v9697)
  t179 = (v9782 + v9780)
  t180 = -(v9784)
  t181 = (v9802 + v9792)
  t182 = (v9820 - v9800)
  t183 = (v9843 + v9835)
  t184 = (v9861 + v9853)
  t185 = (v9925 + v7908)
  t186 = (v9963 + v9955)
  t187 = (v10071 * v9695)
  t188 = (v10057 - v10079)
  t189 = (v10091 + v10083)
  t190 = (v10113 + v10105)
  t191 = (v10127 + v10079)
  t192 = (v10151 + v8036)
  t193 = (v10167 + v10159)
  t194 = zext<?>(v10259)
  t195 = (v10262 * v10477)
  t196 = (v10483 >> 0x20)
  t197 = (v10492 >> 0x3c)
  t198 = (v10485 >> (zext<64>(extract<7:0>(v10494)) & 0x3f))
  t199 = (v10501 ^ v10479)
  t200 = (v10510 * v10477)
  t201 = (v10517 ^ v10473)
  t202 = (v10528 * v10521)
  t203 = (v10534 ^ v10530)
  t204 = concat(extract<63:8>(v10536), 0x0)
  t205 = concat(extract<63:8>(v10536), 0x8)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v2792)
  t291 = extract<55:48>(v2792)
  t292 = extract<47:40>(v2792)
  t293 = extract<39:32>(v2792)
  t294 = extract<31:24>(v2792)
  t295 = extract<23:16>(v2792)
  t296 = extract<15:8>(v2792)
  t297 = extract<63:56>(v2896)
  t298 = extract<55:48>(v2896)
  t299 = extract<47:40>(v2896)
  t300 = extract<39:32>(v2896)
  t301 = extract<31:24>(v2896)
  t302 = extract<23:16>(v2896)
  t303 = extract<15:8>(v2896)
  t304 = extract<63:56>(v3213)
  t305 = extract<55:48>(v3213)
  t306 = extract<47:40>(v3213)
  t307 = extract<39:32>(v3213)
  t308 = extract<31:24>(v3213)
  t309 = extract<23:16>(v3213)
  t310 = extract<15:8>(v3213)
  t311 = extract<63:56>(v3239)
  t312 = extract<55:48>(v3239)
  t313 = extract<47:40>(v3239)
  t314 = extract<39:32>(v3239)
  t315 = extract<31:24>(v3239)
  t316 = extract<23:16>(v3239)
  t317 = extract<15:8>(v3239)
  t318 = extract<63:56>(v3317)
  t319 = extract<55:48>(v3317)
  t320 = extract<47:40>(v3317)
  t321 = extract<39:32>(v3317)
  t322 = extract<31:24>(v3317)
  t323 = extract<23:16>(v3317)
  t324 = extract<15:8>(v3317)
  t325 = extract<63:56>(v3343)
  t326 = extract<55:48>(v3343)
  t327 = extract<47:40>(v3343)
  t328 = extract<39:32>(v3343)
  t329 = extract<31:24>(v3343)
  t330 = extract<23:16>(v3343)
  t331 = extract<15:8>(v3343)
  t332 = extract<63:56>(v3356)
  t333 = extract<55:48>(v3356)
  t334 = extract<47:40>(v3356)
  t335 = extract<39:32>(v3356)
  t336 = extract<31:24>(v3356)
  t337 = extract<23:16>(v3356)
  t338 = extract<15:8>(v3356)
  t339 = extract<63:56>(v3382)
  t340 = extract<55:48>(v3382)
  t341 = extract<47:40>(v3382)
  t342 = extract<39:32>(v3382)
  t343 = extract<31:24>(v3382)
  t344 = extract<23:16>(v3382)
  t345 = extract<15:8>(v3382)
  t346 = extract<63:56>(v3395)
  t347 = extract<55:48>(v3395)
  t348 = extract<47:40>(v3395)
  t349 = extract<39:32>(v3395)
  t350 = extract<31:24>(v3395)
  t351 = extract<23:16>(v3395)
  t352 = extract<15:8>(v3395)
  t353 = extract<63:56>(v3434)
  t354 = extract<55:48>(v3434)
  t355 = extract<47:40>(v3434)
  t356 = extract<39:32>(v3434)
  t357 = extract<31:24>(v3434)
  t358 = extract<23:16>(v3434)
  t359 = extract<15:8>(v3434)
  t360 = (v4790 - v4797)
  t361 = extract<31:0>(v4814)
  t362 = ((v4812 == 1) ? 0x1 : 0x0)
  t363 = extract<63:56>(v4710)
  t364 = extract<55:48>(v4710)
  t365 = extract<47:40>(v4710)
  t366 = extract<39:32>(v4710)
  t367 = extract<31:24>(v4710)
  t368 = extract<23:16>(v4710)
  t369 = extract<15:8>(v4710)
  t370 = (v4877 - v4897)
  t371 = (v4996 - v5003)
  t372 = ((v5011 == 1) ? 0x1 : 0x0)
  t373 = extract<31:0>(v5015)
  t374 = (0x1 & (((v4812 == 1) ? 0x1 : 0x0) & ((v4912 == 1) ? 0x1 : 0x0)))
  t375 = zext<?>(v5024)
  t376 = (v5025 & extract<31:0>(v5015))
  t377 = extract<63:56>(v5029)
  t378 = extract<55:48>(v5029)
  t379 = extract<47:40>(v5029)
  t380 = extract<39:32>(v5029)
  t381 = extract<31:24>(v5028)
  t382 = extract<23:16>(v5028)
  t383 = extract<15:8>(v5028)
  t384 = extract<63:56>(v5062)
  t385 = extract<55:48>(v5062)
  t386 = extract<47:40>(v5062)
  t387 = extract<39:32>(v5062)
  t388 = extract<31:24>(v5062)
  t389 = extract<23:16>(v5062)
  t390 = extract<15:8>(v5062)
  t391 = extract<63:56>(v5097)
  t392 = extract<55:48>(v5097)
  t393 = extract<47:40>(v5097)
  t394 = extract<39:32>(v5097)
  t395 = extract<31:24>(v5097)
  t396 = extract<23:16>(v5097)
  t397 = extract<15:8>(v5097)
  t398 = extract<63:56>(v5125)
  t399 = extract<55:48>(v5125)
  t400 = extract<47:40>(v5125)
  t401 = extract<39:32>(v5125)
  t402 = extract<31:24>(v5125)
  t403 = extract<23:16>(v5125)
  t404 = extract<15:8>(v5125)
  t405 = extract<63:56>(v5154)
  t406 = extract<55:48>(v5154)
  t407 = extract<47:40>(v5154)
  t408 = extract<39:32>(v5154)
  t409 = extract<31:24>(v5154)
  t410 = extract<23:16>(v5154)
  t411 = extract<15:8>(v5154)
  t412 = extract<63:56>(v5374)
  t413 = extract<55:48>(v5374)
  t414 = extract<47:40>(v5374)
  t415 = extract<39:32>(v5374)
  t416 = extract<31:24>(v5374)
  t417 = extract<23:16>(v5374)
  t418 = extract<15:8>(v5374)
  t419 = extract<63:56>(v5409)
  t420 = extract<55:48>(v5409)
  t421 = extract<47:40>(v5409)
  t422 = extract<39:32>(v5409)
  t423 = extract<31:24>(v5409)
  t424 = extract<23:16>(v5409)
  t425 = extract<15:8>(v5409)
  t426 = extract<63:56>(v5437)
  t427 = extract<55:48>(v5437)
  t428 = extract<47:40>(v5437)
  t429 = extract<39:32>(v5437)
  t430 = extract<31:24>(v5437)
  t431 = extract<23:16>(v5437)
  t432 = extract<15:8>(v5437)
  t433 = extract<63:56>(v5464)
  t434 = extract<55:48>(v5464)
  t435 = extract<47:40>(v5464)
  t436 = extract<39:32>(v5464)
  t437 = extract<31:24>(v5464)
  t438 = extract<23:16>(v5464)
  t439 = extract<15:8>(v5464)
  t440 = extract<63:56>(v6875)
  t441 = extract<55:48>(v6875)
  t442 = extract<47:40>(v6875)
  t443 = extract<39:32>(v6875)
  t444 = extract<31:24>(v6875)
  t445 = extract<23:16>(v6875)
  t446 = extract<15:8>(v6875)
  t447 = extract<63:56>(v7908)
  t448 = extract<55:48>(v7908)
  t449 = extract<47:40>(v7908)
  t450 = extract<39:32>(v7908)
  t451 = extract<31:24>(v7908)
  t452 = extract<23:16>(v7908)
  t453 = extract<15:8>(v7908)
  t454 = extract<63:56>(v8036)
  t455 = extract<55:48>(v8036)
  t456 = extract<47:40>(v8036)
  t457 = extract<39:32>(v8036)
  t458 = extract<31:24>(v8036)
  t459 = extract<23:16>(v8036)
  t460 = extract<15:8>(v8036)
  t461 = extract<63:56>(v8214)
  t462 = extract<55:48>(v8214)
  t463 = extract<47:40>(v8214)
  t464 = extract<39:32>(v8214)
  t465 = extract<31:24>(v8214)
  t466 = extract<23:16>(v8214)
  t467 = extract<15:8>(v8214)
  t468 = extract<63:56>(v8332)
  t469 = extract<55:48>(v8332)
  t470 = extract<47:40>(v8332)
  t471 = extract<39:32>(v8332)
  t472 = extract<31:24>(v8332)
  t473 = extract<23:16>(v8332)
  t474 = extract<15:8>(v8332)
  t475 = extract<63:56>(v8484)
  t476 = extract<55:48>(v8484)
  t477 = extract<47:40>(v8484)
  t478 = extract<39:32>(v8484)
  t479 = extract<31:24>(v8484)
  t480 = extract<23:16>(v8484)
  t481 = extract<15:8>(v8484)
  t482 = extract<63:56>(v8519)
  t483 = extract<55:48>(v8519)
  t484 = extract<47:40>(v8519)
  t485 = extract<39:32>(v8519)
  t486 = extract<31:24>(v8519)
  t487 = extract<23:16>(v8519)
  t488 = extract<15:8>(v8519)
  t489 = (extract<31:0>(v8617) | 0xc17c35a3)
  t490 = extract<63:56>(v8824)
  t491 = extract<55:48>(v8824)
  t492 = extract<47:40>(v8824)
  t493 = extract<39:32>(v8824)
  t494 = extract<31:24>(v8824)
  t495 = extract<23:16>(v8824)
  t496 = extract<15:8>(v8824)
  t497 = extract<63:56>(v8943)
  t498 = extract<55:48>(v8943)
  t499 = extract<47:40>(v8943)
  t500 = extract<39:32>(v8943)
  t501 = extract<31:24>(v8943)
  t502 = extract<23:16>(v8943)
  t503 = extract<15:8>(v8943)
  t504 = extract<63:56>(v8978)
  t505 = extract<55:48>(v8978)
  t506 = extract<47:40>(v8978)
  t507 = extract<39:32>(v8978)
  t508 = extract<31:24>(v8978)
  t509 = extract<23:16>(v8978)
  t510 = extract<15:8>(v8978)
  t511 = extract<63:56>(v9013)
  t512 = extract<55:48>(v9013)
  t513 = extract<47:40>(v9013)
  t514 = extract<39:32>(v9013)
  t515 = extract<31:24>(v9013)
  t516 = extract<23:16>(v9013)
  t517 = extract<15:8>(v9013)
  t518 = extract<63:56>(v9210)
  t519 = extract<55:48>(v9210)
  t520 = extract<47:40>(v9210)
  t521 = extract<39:32>(v9210)
  t522 = extract<31:24>(v9210)
  t523 = extract<23:16>(v9210)
  t524 = extract<15:8>(v9210)
  t525 = extract<63:56>(v9308)
  t526 = extract<55:48>(v9308)
  t527 = extract<47:40>(v9308)
  t528 = extract<39:32>(v9308)
  t529 = extract<31:24>(v9308)
  t530 = extract<23:16>(v9308)
  t531 = extract<15:8>(v9308)
  t532 = (v9366 & 0x1)
  t533 = (extract<31:0>(v9377) & extract<31:0>(v5015))
  t534 = (v9379 & v9369)
  t535 = (v9387 | 0x1)
  t536 = extract<63:56>(v9569)
  t537 = extract<55:48>(v9569)
  t538 = extract<47:40>(v9569)
  t539 = extract<39:32>(v9569)
  t540 = extract<31:24>(v9569)
  t541 = extract<23:16>(v9569)
  t542 = extract<15:8>(v9569)
  t543 = extract<63:56>(v9640)
  t544 = extract<55:48>(v9640)
  t545 = extract<47:40>(v9640)
  t546 = extract<39:32>(v9640)
  t547 = extract<31:24>(v9640)
  t548 = extract<23:16>(v9640)
  t549 = extract<15:8>(v9640)
  t550 = extract<63:56>(v9624)
  t551 = extract<55:48>(v9624)
  t552 = extract<47:40>(v9624)
  t553 = extract<39:32>(v9624)
  t554 = extract<31:24>(v9624)
  t555 = extract<23:16>(v9624)
  t556 = extract<15:8>(v9624)
  t557 = extract<63:56>(v9632)
  t558 = extract<55:48>(v9632)
  t559 = extract<47:40>(v9632)
  t560 = extract<39:32>(v9632)
  t561 = extract<31:24>(v9632)
  t562 = extract<23:16>(v9632)
  t563 = extract<15:8>(v9632)
  t564 = extract<63:56>(v9761)
  t565 = extract<55:48>(v9761)
  t566 = extract<47:40>(v9761)
  t567 = extract<39:32>(v9761)
  t568 = extract<31:24>(v9761)
  t569 = extract<23:16>(v9761)
  t570 = extract<15:8>(v9761)
  t571 = extract<63:56>(v9875)
  t572 = extract<55:48>(v9875)
  t573 = extract<47:40>(v9875)
  t574 = extract<39:32>(v9875)
  t575 = extract<31:24>(v9875)
  t576 = extract<23:16>(v9875)
  t577 = extract<15:8>(v9875)
  t578 = concat(v9665, v9666, v9667, v9668, v9669, v9670, v9671, v9672, v9654, v9655, v9656, v9657, v9658, v9659, v9660, v9661)
  t579 = extract<63:56>(v10241)
  t580 = extract<55:48>(v10241)
  t581 = extract<47:40>(v10241)
  t582 = extract<39:32>(v10241)
  t583 = extract<31:24>(v10241)
  t584 = extract<23:16>(v10241)
  t585 = extract<15:8>(v10241)
  t586 = extract<63:56>(v10217)
  t587 = extract<55:48>(v10217)
  t588 = extract<47:40>(v10217)
  t589 = extract<39:32>(v10217)
  t590 = extract<31:24>(v10217)
  t591 = extract<23:16>(v10217)
  t592 = extract<15:8>(v10217)
  t593 = extract<63:56>(v10239)
  t594 = extract<55:48>(v10239)
  t595 = extract<47:40>(v10239)
  t596 = extract<39:32>(v10239)
  t597 = extract<31:24>(v10239)
  t598 = extract<23:16>(v10239)
  t599 = extract<15:8>(v10239)
  t600 = extract<63:56>(v10225)
  t601 = extract<55:48>(v10225)
  t602 = extract<47:40>(v10225)
  t603 = extract<39:32>(v10225)
  t604 = extract<31:24>(v10225)
  t605 = extract<23:16>(v10225)
  t606 = extract<15:8>(v10225)
  t607 = extract<63:56>(v10257)
  t608 = extract<55:48>(v10257)
  t609 = extract<47:40>(v10257)
  t610 = extract<39:32>(v10257)
  t611 = extract<31:24>(v10257)
  t612 = extract<23:16>(v10257)
  t613 = extract<15:8>(v10257)
  t614 = extract<63:56>(v10255)
  t615 = extract<55:48>(v10255)
  t616 = extract<47:40>(v10255)
  t617 = extract<39:32>(v10255)
  t618 = extract<31:24>(v10255)
  t619 = extract<23:16>(v10255)
  t620 = extract<15:8>(v10255)
  t621 = (v10536 - 0x40)
  t622 = (v10536 - 0x320)
  t623 = extract<63:56>(v10475)
  t624 = extract<55:48>(v10475)
  t625 = extract<47:40>(v10475)
  t626 = extract<39:32>(v10475)
  t627 = extract<31:24>(v10475)
  t628 = extract<23:16>(v10475)
  t629 = extract<15:8>(v10475)
  t630 = extract<63:56>(v10536)
  t631 = extract<55:48>(v10536)
  t632 = extract<47:40>(v10536)
  t633 = extract<39:32>(v10536)
  t634 = extract<31:24>(v10536)
  t635 = extract<23:16>(v10536)
  t636 = extract<15:8>(v10536)
  t637 = extract<63:56>(v10473)
  t638 = extract<55:48>(v10473)
  t639 = extract<47:40>(v10473)
  t640 = extract<39:32>(v10473)
  t641 = extract<31:24>(v10473)
  t642 = extract<23:16>(v10473)
  t643 = extract<15:8>(v10473)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423e3f7d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142231e09: mov rbp, rsp
    rbp = v2770;

    // 0x142231e13: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x142231e1b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142231e3c: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142231e52: sub rsi, rbx
    rsi = t1;

    // 0x142231e5c: imul rsi, rcx
    rsi = v2841;

    // 0x142231e7e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142231e83: add rax, r13
    rax = t2;

    // 0x142231e9b: mov r10, r12
    r10 = v2673;

    // 0x142231eb9: mov r8, rdx
    r8 = v2917;

    // 0x142231ebc: mov r14, rdx
    r14 = v2917;

    // 0x142231edb: mov r8, rax
    r8 = v3007;

    // 0x142231ee5: mov rdi, r14
    rdi = v2954;

    // 0x142231f1e: mov r12, r11
    r12 = v2794;

    // 0x142231f27: mov rcx, rdx
    rcx = v3107;

    // 0x142231f85: mov rdx, qword ptr [r10]
    rdx = v2710;

    // 0x142231f8f: mov rdx, qword ptr [r10 + 8]
    rdx = v2048;

    // 0x142231fa2: mov rdx, qword ptr [r10 + 0x50]
    rdx = v2054;

    // 0x142231fc9: mov r8, qword ptr [r10 + 0xc0]
    r8 = v2390;

    // 0x142231ff3: mov rdx, qword ptr [r10 + 0xe8]
    rdx = v2051;

    // 0x142232001: mov rdx, qword ptr [r10 + 0xf0]
    rdx = v2406;

    // 0x14223200f: mov rdx, qword ptr [r10 + 0xf8]
    rdx = v2053;

    // 0x14223201d: mov rdx, qword ptr [r10 + 0x120]
    rdx = v2057;

    // 0x142232039: mov rdx, qword ptr [r10 + 0x150]
    rdx = v2403;

    // 0x142232044: mov rdx, qword ptr [r10 + 0x158]
    rdx = v2059;

    // 0x14223206b: mov rdx, qword ptr [r10 + 0x170]
    rdx = v2049;

    // 0x14223208f: mov rsi, r10
    rsi = v3469;

    // 0x142232098: imul rsi, rdx
    rsi = v3473;

    // 0x14223209c: mov r11, rdx
    r11 = v3481;

    // 0x1422320a7: mov rcx, r14
    rcx = v2954;

    // 0x1422320bf: mov r14, qword ptr [rbp - 0x28]
    r14 = v2956;

    // 0x1422320d7: mov r15, rdi
    r15 = v3027;

    // 0x1422320f8: mov rdx, r10
    rdx = v3469;

    // 0x1422320fe: imul rdx, r11
    rdx = v3634;

    // 0x142232117: mov rsi, r10
    rsi = v3469;

    // 0x14223212a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2813;

    // 0x142232131: mov r10, r11
    r10 = v3685;

    // 0x142232134: imul r10, rsi
    r10 = v3677;

    // 0x142232150: mov r14, r8
    r14 = v3721;

    // 0x14223218f: sub rsi, rax
    rsi = v3816;

    // 0x142232192: add r10, rax
    r10 = v3824;

    // 0x14223219a: add r10, rsi
    r10 = v3844;

    // 0x1422321b4: mov rdx, r9
    rdx = v3868;

    // 0x1422321b7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2826;

    // 0x1422321c4: mov rdi, rdx
    rdi = v3874;

    // 0x1422321c7: imul r13, r11
    r13 = v3882;

    // 0x1422321f7: mov rcx, rdi
    rcx = v3890;

    // 0x14223220a: imul rdx, r11
    rdx = v3965;

    // 0x14223225e: imul rax, r11
    rax = v4068;

    // 0x142232287: mov rcx, rdi
    rcx = v3890;

    // 0x14223229a: imul rdx, r11
    rdx = v4141;

    // 0x1422322bf: mov rcx, rdi
    rcx = v3890;

    // 0x1422322d2: imul rdx, r11
    rdx = v4211;

    // 0x1422322f7: mov rcx, rdi
    rcx = v3890;

    // 0x142232311: imul rdx, r11
    rdx = v4292;

    // 0x142232336: mov r13, r12
    r13 = v3097;

    // 0x14223233d: mov rcx, rdi
    rcx = v3890;

    // 0x142232350: imul rdx, r11
    rdx = v4375;

    // 0x142232354: mov r8, r11
    r8 = v3685;

    // 0x142232370: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2954;

    // 0x142232388: mov r12, qword ptr [rbp - 0x28]
    r12 = v2956;

    // 0x142232390: mov rdx, rax
    rdx = v4460;

    // 0x1422323a6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3027;

    // 0x1422323c0: mov r11, r9
    r11 = v3868;

    // 0x1422323c3: mov rax, r9
    rax = v3868;

    // 0x1422323c9: mov r9, qword ptr [rbp - 0x30]
    r9 = v3481;

    // 0x1422323cd: imul rax, r9
    rax = v4538;

    // 0x1422323ed: mov rax, rdx
    rax = v4591;

    // 0x142232414: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3382;

    // 0x142232418: mov rsi, rbx
    rsi = v4649;

    // 0x14223241b: xor rsi, rdx
    rsi = t3;

    // 0x14223241e: imul rsi, rdx
    rsi = t4;

    // 0x142232422: mov rcx, rsi
    rcx = v4660;

    // 0x142232425: shr rcx, 0x3c
    rcx = t5;

    // 0x142232429: mov rdi, rsi
    rdi = v4660;

    // 0x14223242c: shr rdi, 0x20
    rdi = t6;

    // 0x142232430: shr rdi, cl
    rdi = t7;

    // 0x142232439: xor rdi, rsi
    rdi = t8;

    // 0x14223243c: imul rdi, rdx
    rdi = t9;

    // 0x14223244a: mov rdx, rbx
    rdx = v4649;

    // 0x14223244d: xor rdx, rax
    rdx = t10;

    // 0x142232450: imul rdx, rax
    rdx = t11;

    // 0x142232454: mov rcx, rdx
    rcx = v4725;

    // 0x142232457: shr rcx, 0x3c
    rcx = t12;

    // 0x14223245b: mov rsi, rdx
    rsi = v4725;

    // 0x14223245e: shr rsi, 0x20
    rsi = t13;

    // 0x142232462: shr rsi, cl
    rsi = t14;

    // 0x142232465: xor rsi, rdx
    rsi = t15;

    // 0x142232468: imul rsi, rax
    rsi = t16;

    // 0x14223246c: mov r15, r11
    r15 = v4534;

    // 0x142232472: imul r15, r9
    r15 = v4767;

    // 0x142232479: mov r13, r8
    r13 = v4387;

    // 0x14223247f: xor rsi, rdi
    rsi = t17;

    // 0x142232491: sete cl
    rcx = t18;

    // 0x142232494: mov r11d, ecx
    r11 = t19;

    // 0x1422324a7: mov rdx, rbx
    rdx = v4649;

    // 0x1422324aa: xor rdx, rax
    rdx = t20;

    // 0x1422324ad: imul rdx, rax
    rdx = t21;

    // 0x1422324b1: mov rcx, rdx
    rcx = v4837;

    // 0x1422324b4: shr rcx, 0x3c
    rcx = t22;

    // 0x1422324b8: mov rsi, rdx
    rsi = v4837;

    // 0x1422324bb: shr rsi, 0x20
    rsi = t23;

    // 0x1422324bf: shr rsi, cl
    rsi = t24;

    // 0x1422324c2: xor rsi, rdx
    rsi = t25;

    // 0x1422324c5: imul rsi, rax
    rsi = t26;

    // 0x1422324c9: xor rsi, rdi
    rsi = t27;

    // 0x1422324cc: mov r8, rdi
    r8 = v4710;

    // 0x1422324e5: sete dil
    rdi = t28;

    // 0x1422324fa: mov rdx, rbx
    rdx = v4649;

    // 0x1422324fd: xor rdx, rax
    rdx = t29;

    // 0x142232500: imul rdx, rax
    rdx = t30;

    // 0x142232504: mov rcx, rdx
    rcx = v4938;

    // 0x142232507: shr rcx, 0x3c
    rcx = t31;

    // 0x14223250b: mov rsi, rdx
    rsi = v4938;

    // 0x14223250e: shr rsi, 0x20
    rsi = t32;

    // 0x142232512: shr rsi, cl
    rsi = t33;

    // 0x142232515: xor rsi, rdx
    rsi = t34;

    // 0x142232518: imul rsi, rax
    rsi = t35;

    // 0x14223251c: mov eax, r11d
    rax = t19;

    // 0x14223251f: and al, dil
    rax = t36;

    // 0x142232525: and cl, al
    rcx = t37;

    // 0x142232527: xor rsi, r8
    rsi = t38;

    // 0x14223253c: sete dl
    rdx = t39;

    // 0x142232545: movzx eax, cl
    rax = t40;

    // 0x142232548: and eax, edx
    rax = t41;

    // 0x14223254e: mov rdi, r9
    rdi = v4783;

    // 0x142232555: mov rcx, r9
    rcx = v4783;

    // 0x142232558: imul rcx, rbx
    rcx = v4649;

    // 0x14223256d: imul rdx, rbx
    rdx = t42;

    // 0x14223257b: imul rcx, rsi
    rcx = t43;

    // 0x14223257f: add rdx, rcx
    rdx = t44;

    // 0x142232582: imul rdx, rax
    rdx = t45;

    // 0x14223259a: imul rax, rbx
    rax = t46;

    // 0x14223259e: sub rcx, rdx
    rcx = t47;

    // 0x1422325a8: add rax, rcx
    rax = t48;

    // 0x1422325ab: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4548;

    // 0x1422325af: add rax, qword ptr [rcx + r10]
    rax = v5144;

    // 0x1422325c7: mov r8, qword ptr [rbp - 0x20]
    r8 = v2954;

    // 0x1422325e4: mov rdx, rax
    rdx = v5218;

    // 0x1422325fa: mov r15, qword ptr [rbp - 0x10]
    r15 = v3027;

    // 0x14223261f: mov r9, qword ptr [rbp - 0x30]
    r9 = v3481;

    // 0x142232623: imul rbx, r9
    rbx = v5294;

    // 0x14223263f: mov rcx, rdx
    rcx = v5336;

    // 0x142232654: mov rdx, rdi
    rdx = v5047;

    // 0x142232657: mov r13, qword ptr [rbp - 0x78]
    r13 = v3395;

    // 0x14223265b: imul rdx, r13
    rdx = v5372;

    // 0x142232670: imul r11, r13
    r11 = t49;

    // 0x14223267e: imul rdx, rdi
    rdx = t50;

    // 0x142232682: add r11, rdx
    r11 = t51;

    // 0x142232685: imul r11, qword ptr [rbp - 0x48]
    r11 = t52;

    // 0x14223269e: imul rdi, r13
    rdi = t53;

    // 0x1422326a2: sub rdx, r11
    rdx = t54;

    // 0x1422326ac: add rdi, rdx
    rdi = t55;

    // 0x1422326af: add rdi, qword ptr [rbx + r10]
    rdi = v5456;

    // 0x1422326bc: mov rdi, r15
    rdi = v5259;

    // 0x1422326d2: mov rax, r10
    rax = v5521;

    // 0x1422326d8: imul rax, r9
    rax = v5525;

    // 0x1422326fe: mov rdx, rax
    rdx = v5578;

    // 0x142232716: mov r13, r15
    r13 = v5259;

    // 0x142232726: imul r10, r9
    r10 = v5650;

    // 0x14223272a: mov r11, r9
    r11 = v5302;

    // 0x14223272d: mov rdx, r8
    rdx = v5188;

    // 0x14223274a: mov rdi, r12
    rdi = v4458;

    // 0x142232766: mov rsi, r13
    rsi = v5627;

    // 0x14223278a: imul r13, r11
    r13 = v5769;

    // 0x1422327d5: imul r9, r11
    r9 = v5876;

    // 0x1422327e3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3097;

    // 0x142232807: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2813;

    // 0x14223280e: imul r8, r12
    r8 = v5918;

    // 0x142232812: mov rax, qword ptr [rbp - 0x20]
    rax = v2954;

    // 0x142232835: mov rax, qword ptr [rbp - 0x98]
    rax = v5533;

    // 0x142232869: mov r9, qword ptr [rbp - 0x10]
    r9 = v3027;

    // 0x14223288b: mov rsi, rcx
    rsi = v6065;

    // 0x14223288e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2826;

    // 0x14223289b: mov rax, r9
    rax = v6046;

    // 0x1422328a8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3890;

    // 0x1422328bb: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3139;

    // 0x1422328c6: sub rcx, rsi
    rcx = v6128;

    // 0x1422328c9: add r11, rsi
    r11 = v6144;

    // 0x1422328d1: add r11, rcx
    r11 = v6166;

    // 0x1422328f3: mov r11, qword ptr [rbp - 0x40]
    r11 = v3097;

    // 0x1422328fa: mov rcx, rdx
    rcx = v6118;

    // 0x1422328fd: mov r8, rdx
    r8 = v6118;

    // 0x142232910: imul rdx, r12
    rdx = v6226;

    // 0x14223296f: imul rcx, r12
    rcx = v6314;

    // 0x142232973: mov rax, r8
    rax = v6214;

    // 0x14223297c: mov r8, rax
    r8 = v6336;

    // 0x142232996: add r15, rax
    r15 = v6364;

    // 0x1422329b3: mov rdi, r11
    rdi = v6203;

    // 0x1422329da: imul rdx, r12
    rdx = v6414;

    // 0x1422329ef: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3330;

    // 0x1422329f6: mov r10, rsi
    r10 = v6465;

    // 0x1422329f9: xor r10, rdx
    r10 = v6463;

    // 0x142232a00: mov rcx, r10
    rcx = v6476;

    // 0x142232a07: mov r8, r10
    r8 = v6476;

    // 0x142232a1b: mov rbx, rsi
    rbx = v6465;

    // 0x142232a1e: mov r9, rsi
    r9 = v6465;

    // 0x142232a21: xor rbx, r11
    rbx = v6505;

    // 0x142232a28: mov rcx, rbx
    rcx = v6518;

    // 0x142232a2f: mov rsi, rbx
    rsi = v6518;

    // 0x142232a61: mov r10, r9
    r10 = v6509;

    // 0x142232a64: xor r10, r8
    r10 = v6586;

    // 0x142232a6b: mov rcx, r10
    rcx = v6597;

    // 0x142232a72: mov r11, r10
    r11 = v6597;

    // 0x142232a9d: mov r11, r9
    r11 = v6509;

    // 0x142232aa0: xor r11, r10
    r11 = v6653;

    // 0x142232aa7: mov rcx, r11
    rcx = v6664;

    // 0x142232aae: mov rbx, r11
    rbx = v6664;

    // 0x142232ae1: mov r10, r9
    r10 = v6509;

    // 0x142232ae4: xor r10, r8
    r10 = v6736;

    // 0x142232aeb: mov rcx, r10
    rcx = v6747;

    // 0x142232af2: mov r11, r10
    r11 = v6747;

    // 0x142232b25: mov r10, qword ptr [rbp - 0x50]
    r10 = v3382;

    // 0x142232b29: xor r10, r8
    r10 = t56;

    // 0x142232b2c: imul r10, r8
    r10 = t57;

    // 0x142232b30: mov rcx, r10
    rcx = v6831;

    // 0x142232b33: shr rcx, 0x3c
    rcx = t58;

    // 0x142232b37: mov r9, r10
    r9 = v6831;

    // 0x142232b3a: shr r9, 0x20
    r9 = t59;

    // 0x142232b3e: shr r9, cl
    r9 = t60;

    // 0x142232b45: xor r9, r10
    r9 = t61;

    // 0x142232b48: imul r9, r8
    r9 = t62;

    // 0x142232b4c: xor r9, qword ptr [rbp - 0x90]
    r9 = t63;

    // 0x142232b53: mov rdx, r9
    rdx = v6875;

    // 0x142232b67: sub rcx, rsi
    rcx = v6895;

    // 0x142232b71: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6905;

    // 0x142232b76: add rcx, rsi
    rcx = v6913;

    // 0x142232b79: sub rdx, rcx
    rdx = t64;

    // 0x142232b86: add r11, rdx
    r11 = t65;

    // 0x142232b89: imul r11, qword ptr [rbp - 0x48]
    r11 = t66;

    // 0x142232b8e: add r11, rcx
    r11 = t67;

    // 0x142232b9b: mov rax, qword ptr [rbp - 0x60]
    rax = v5173;

    // 0x142232b9f: mov r8, rax
    r8 = v6957;

    // 0x142232ba2: xor r8, rsi
    r8 = v6955;

    // 0x142232ba9: mov rcx, r8
    rcx = v6968;

    // 0x142232bb0: mov rdx, r8
    rdx = v6968;

    // 0x142232bc4: mov r10, rax
    r10 = v6957;

    // 0x142232bc7: xor r10, r9
    r10 = v6997;

    // 0x142232bce: mov rcx, r10
    rcx = v7008;

    // 0x142232bd5: mov r12, r10
    r12 = v7008;

    // 0x142232bf3: mov rbx, r11
    rbx = v6947;

    // 0x142232bf6: neg rbx
    rbx = t68;

    // 0x142232c03: sub r13, r11
    r13 = t69;

    // 0x142232c3a: mov r8, rax
    r8 = v6957;

    // 0x142232c3d: xor r8, rsi
    r8 = v7138;

    // 0x142232c44: mov rcx, r8
    rcx = v7149;

    // 0x142232c4b: mov r9, r8
    r9 = v7149;

    // 0x142232c78: mov r12, rcx
    r12 = v7223;

    // 0x142232c8c: mov r8, rax
    r8 = v6957;

    // 0x142232c8f: mov rsi, rax
    rsi = v6957;

    // 0x142232c92: xor r8, rdi
    r8 = v7238;

    // 0x142232c99: mov rcx, r8
    rcx = v7251;

    // 0x142232ca0: mov r9, r8
    r9 = v7251;

    // 0x142232ca7: shr r9, cl
    r9 = v7266;

    // 0x142232cb4: mov rax, qword ptr [rbp - 0x10]
    rax = v6444;

    // 0x142232cfb: xor rsi, r10
    rsi = v7367;

    // 0x142232d02: mov rcx, rsi
    rcx = v7376;

    // 0x142232d09: mov r8, rsi
    r8 = v7376;

    // 0x142232d24: mov rcx, rbx
    rcx = v7070;

    // 0x142232d27: sub rcx, r13
    rcx = v7434;

    // 0x142232d2a: add rcx, r8
    rcx = t70;

    // 0x142232d37: add r10, rcx
    r10 = t71;

    // 0x142232d48: sub rbx, r13
    rbx = v7070;

    // 0x142232d4b: sub rbx, r10
    rbx = v7486;

    // 0x142232d58: mov r12, qword ptr [rbp - 0x58]
    r12 = v3213;

    // 0x142232d5c: mov rdx, r12
    rdx = v7504;

    // 0x142232d5f: xor rdx, rax
    rdx = t72;

    // 0x142232d62: imul rdx, rax
    rdx = t73;

    // 0x142232d66: mov rcx, rdx
    rcx = v7515;

    // 0x142232d69: shr rcx, 0x3c
    rcx = t74;

    // 0x142232d6d: mov rdi, rdx
    rdi = v7515;

    // 0x142232d70: shr rdi, 0x20
    rdi = t75;

    // 0x142232d74: shr rdi, cl
    rdi = t76;

    // 0x142232d81: add r14, rbx
    r14 = t77;

    // 0x142232d84: xor rdi, rdx
    rdi = t78;

    // 0x142232d87: imul rdi, rax
    rdi = t79;

    // 0x142232d95: mov rsi, r12
    rsi = v7504;

    // 0x142232d98: xor rsi, rdx
    rsi = t80;

    // 0x142232d9b: imul rsi, rdx
    rsi = t81;

    // 0x142232d9f: mov rcx, rsi
    rcx = v7576;

    // 0x142232da2: shr rcx, 0x3c
    rcx = t82;

    // 0x142232da6: mov rax, rsi
    rax = v7576;

    // 0x142232da9: shr rax, 0x20
    rax = t83;

    // 0x142232dad: shr rax, cl
    rax = t84;

    // 0x142232db0: xor rax, rsi
    rax = t85;

    // 0x142232db3: imul rax, rdx
    rax = t86;

    // 0x142232db7: xor rax, rdi
    rax = t87;

    // 0x142232dc4: mov rsi, r12
    rsi = v7504;

    // 0x142232dc7: xor rsi, rdx
    rsi = t88;

    // 0x142232dca: imul rsi, rdx
    rsi = t89;

    // 0x142232dce: mov rcx, rsi
    rcx = v7634;

    // 0x142232dd1: shr rcx, 0x3c
    rcx = t90;

    // 0x142232dd5: mov r8, rsi
    r8 = v7634;

    // 0x142232dd8: shr r8, 0x20
    r8 = t91;

    // 0x142232ddc: shr r8, cl
    r8 = t92;

    // 0x142232de9: xor rcx, rax
    rcx = t93;

    // 0x142232dec: xor r8, rsi
    r8 = t94;

    // 0x142232def: imul r8, rdx
    r8 = t95;

    // 0x142232df3: xor r8, rdi
    r8 = t96;

    // 0x142232e00: xor rax, r8
    rax = t97;

    // 0x142232e03: or rax, rcx
    rax = t98;

    // 0x142232e10: mov rsi, r12
    rsi = v7504;

    // 0x142232e13: xor rsi, rdx
    rsi = t99;

    // 0x142232e16: imul rsi, rdx
    rsi = t100;

    // 0x142232e1a: mov rcx, rsi
    rcx = v7717;

    // 0x142232e1d: shr rcx, 0x3c
    rcx = t101;

    // 0x142232e21: mov r8, rsi
    r8 = v7717;

    // 0x142232e24: shr r8, 0x20
    r8 = t102;

    // 0x142232e28: shr r8, cl
    r8 = t103;

    // 0x142232e2b: xor r8, rsi
    r8 = t104;

    // 0x142232e2e: imul r8, rdx
    r8 = t105;

    // 0x142232e32: xor r8, rdi
    r8 = t106;

    // 0x142232e3f: xor rcx, r8
    rcx = t107;

    // 0x142232e42: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3097;

    // 0x142232e56: or rcx, rax
    rcx = t108;

    // 0x142232e59: sete dl
    rdx = t109;

    // 0x142232e5c: mov r15, rdx
    r15 = v7813;

    // 0x142232e6d: imul rsi, r12
    rsi = t110;

    // 0x142232e7b: mov r9, r12
    r9 = v7504;

    // 0x142232e7e: imul r9, rdx
    r9 = t111;

    // 0x142232e8c: imul rax, r12
    rax = t112;

    // 0x142232e93: imul rdx, r12
    rdx = t113;

    // 0x142232ea1: xor r12, r8
    r12 = t114;

    // 0x142232ea4: imul r12, r8
    r12 = t115;

    // 0x142232ea8: mov rcx, r12
    rcx = v7868;

    // 0x142232eab: shr rcx, 0x3c
    rcx = t116;

    // 0x142232eaf: mov rbx, r12
    rbx = v7868;

    // 0x142232eb2: shr rbx, 0x20
    rbx = t117;

    // 0x142232eb6: shr rbx, cl
    rbx = t118;

    // 0x142232eb9: xor rbx, r12
    rbx = t119;

    // 0x142232ebc: imul rbx, r8
    rbx = t120;

    // 0x142232ec0: xor rbx, rdi
    rbx = t121;

    // 0x142232eca: mov rcx, rbx
    rcx = v7908;

    // 0x142232ecd: sub rcx, r11
    rcx = t122;

    // 0x142232ed0: sub rcx, r13
    rcx = v7928;

    // 0x142232ed3: sub rcx, r14
    rcx = v7936;

    // 0x142232ed6: sub rcx, r10
    rcx = v7944;

    // 0x142232ee3: add rdi, rcx
    rdi = t123;

    // 0x142232ee6: add r11, qword ptr [rbp - 0xf0]
    r11 = t124;

    // 0x142232eed: add r11, r13
    r11 = v7970;

    // 0x142232ef0: add r11, r10
    r11 = v7978;

    // 0x142232ef3: add r11, r14
    r11 = v7986;

    // 0x142232ef6: mov r14, qword ptr [rbp - 0x80]
    r14 = v3107;

    // 0x142232f12: add r11, rcx
    r11 = t125;

    // 0x142232f15: add r11, rdi
    r11 = v8028;

    // 0x142232f22: mov r13, qword ptr [rbp - 0x40]
    r13 = v3097;

    // 0x142232f29: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2826;

    // 0x142232f40: add rdi, r9
    rdi = t126;

    // 0x142232f51: add rcx, r9
    rcx = t127;

    // 0x142232f54: mov r9, qword ptr [rbp - 0x70]
    r9 = v4783;

    // 0x142232f58: imul rdi, r9
    rdi = v8075;

    // 0x142232f5c: sub rcx, rdi
    rcx = t128;

    // 0x142232f69: add r8, rcx
    r8 = t129;

    // 0x142232f6c: mov r10, qword ptr [rbp - 0x48]
    r10 = v5029;

    // 0x142232f70: imul r8, r10
    r8 = t130;

    // 0x142232f74: add r8, rdi
    r8 = t131;

    // 0x142232f77: add rsi, r8
    rsi = t132;

    // 0x142232f7a: sub rax, r8
    rax = t133;

    // 0x142232f7d: sub rdx, r8
    rdx = t134;

    // 0x142232f80: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7464;

    // 0x142232f84: mov rcx, rbx
    rcx = v8159;

    // 0x142232f87: mov r8, qword ptr [rbp - 0x18]
    r8 = v7088;

    // 0x142232f8b: or rcx, r8
    rcx = v8163;

    // 0x142232f96: add rsi, rax
    rsi = v8135;

    // 0x142232f99: sub rdx, rax
    rdx = v8151;

    // 0x142232f9c: or r15, qword ptr [rbp - 0x38]
    r15 = v7782;

    // 0x142232fa4: add rdx, rsi
    rdx = v8187;

    // 0x142232fc5: imul rax, r9
    rax = v8241;

    // 0x142232fc9: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v2896;

    // 0x142232fd0: sub rcx, r12
    rcx = t135;

    // 0x142232fd3: sub rcx, rax
    rcx = t136;

    // 0x142232fd6: mov rsi, r8
    rsi = v8163;

    // 0x142232fd9: or rsi, r15
    rsi = v8203;

    // 0x142232fe4: mov r8, rbx
    r8 = v8159;

    // 0x142232fe7: or r8, rsi
    r8 = v8273;

    // 0x142232fea: mov rsi, r8
    rsi = v8304;

    // 0x142232fed: or rsi, r10
    rsi = v8121;

    // 0x142232ff0: imul rsi, rcx
    rsi = t137;

    // 0x142232ffb: add rax, rsi
    rax = t138;

    // 0x142232ffe: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7338;

    // 0x14223300c: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3226;

    // 0x142233013: mov r10, qword ptr [rbp - 0x128]
    r10 = v6005;

    // 0x14223301a: sub rdi, r10
    rdi = v8349;

    // 0x142233024: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v2921;

    // 0x14223303b: setne dl
    rdx = t139;

    // 0x142233041: or dl, cl
    rdx = t139;

    // 0x14223304a: mov rsi, rax
    rsi = v8432;

    // 0x14223304d: or rsi, r15
    rsi = v8434;

    // 0x142233050: mov rcx, rdi
    rcx = v8353;

    // 0x142233053: imul rcx, rsi
    rcx = v8443;

    // 0x142233057: add rcx, r10
    rcx = v8445;

    // 0x14223305e: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3239;

    // 0x142233065: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6031;

    // 0x14223306c: sub rcx, rdx
    rcx = v8468;

    // 0x14223306f: imul rcx, rsi
    rcx = v8472;

    // 0x142233073: add rcx, rdx
    rcx = v8480;

    // 0x14223307a: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v2792;

    // 0x142233081: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5992;

    // 0x142233088: sub rcx, rdx
    rcx = v8503;

    // 0x14223308b: imul rcx, rsi
    rcx = v8507;

    // 0x14223308f: add rcx, rdx
    rcx = v8515;

    // 0x1422330a7: imul rdx, rsi
    rdx = v8540;

    // 0x1422330c0: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v3265;

    // 0x1422330d3: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3252;

    // 0x1422330e1: mov rdi, r13
    rdi = v8046;

    // 0x1422330e4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7813;

    // 0x1422330e8: or edx, edi
    rdx = t140;

    // 0x1422330f8: imul rcx, rdx
    rcx = v8596;

    // 0x1422330fc: imul r11, rdx
    r11 = v8573;

    // 0x14223311e: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v3291;

    // 0x14223312d: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3304;

    // 0x142233137: imul rcx, rdx
    rcx = v8725;

    // 0x14223313b: imul r13, rdx
    r13 = v8713;

    // 0x142233153: mov rcx, qword ptr [rbp - 0x208]
    rcx = v3317;

    // 0x14223315a: mov r11, qword ptr [rbp - 0x200]
    r11 = v3447;

    // 0x142233161: sub rcx, r11
    rcx = v8779;

    // 0x142233164: mov r10, qword ptr [rbp - 0x70]
    r10 = v4783;

    // 0x142233168: mov rdx, r10
    rdx = v8791;

    // 0x14223316b: mov r13, qword ptr [rbp - 0x48]
    r13 = v5029;

    // 0x14223316f: or rdx, r13
    rdx = t141;

    // 0x142233172: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8273;

    // 0x142233176: or rdi, rdx
    rdi = v8797;

    // 0x142233179: or rdi, rbx
    rdi = v8806;

    // 0x14223317c: imul rdi, rcx
    rdi = t142;

    // 0x142233180: add rdi, r11
    rdi = v8820;

    // 0x142233194: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3330;

    // 0x1422331b3: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4030;

    // 0x1422331bd: add rcx, r11
    rcx = v8871;

    // 0x1422331c0: imul rdx, r14
    rdx = t143;

    // 0x1422331c4: sub rcx, rdx
    rcx = t144;

    // 0x1422331c7: sub r14, rdx
    r14 = t145;

    // 0x1422331ca: add rdx, qword ptr [rbp - 0x1b0]
    rdx = t146;

    // 0x1422331d1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8165;

    // 0x1422331d9: sub r14, rcx
    r14 = v8899;

    // 0x1422331dc: add rdx, rcx
    rdx = v8907;

    // 0x1422331df: mov r15, qword ptr [rbp - 0x58]
    r15 = v8203;

    // 0x1422331e7: add rdx, r14
    rdx = v8929;

    // 0x1422331f1: mov rcx, qword ptr [rbp - 0x210]
    rcx = v3343;

    // 0x1422331f8: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6018;

    // 0x1422331ff: sub rcx, rdx
    rcx = v8962;

    // 0x142233202: imul rcx, rsi
    rcx = v8966;

    // 0x142233206: add rcx, rdx
    rcx = v8974;

    // 0x142233210: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3356;

    // 0x142233217: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5173;

    // 0x14223321b: sub rcx, rdx
    rcx = v8997;

    // 0x14223321e: imul rcx, rsi
    rcx = v9001;

    // 0x142233222: add rcx, rdx
    rcx = v9009;

    // 0x14223322c: mov rsi, r10
    rsi = v8791;

    // 0x14223322f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3369;

    // 0x142233244: mov rdx, rsi
    rdx = v9036;

    // 0x14223324b: add rdx, qword ptr [rbp - 0x140]
    rdx = v6258;

    // 0x142233272: add r14, rsi
    r14 = v9058;

    // 0x142233275: add rcx, rsi
    rcx = v9058;

    // 0x14223327c: add rdx, r14
    rdx = v9088;

    // 0x14223327f: sub rcx, r14
    rcx = v9080;

    // 0x142233286: add rcx, rdx
    rcx = v9092;

    // 0x14223329d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3382;

    // 0x1422332a1: imul rcx, rdx
    rcx = t147;

    // 0x1422332a5: mov rsi, rcx
    rsi = v9142;

    // 0x1422332a8: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5062;

    // 0x1422332b9: imul rcx, rdi
    rcx = t148;

    // 0x1422332bd: add rcx, rsi
    rcx = t149;

    // 0x1422332c0: add rcx, qword ptr [rbp - 0x170]
    rcx = t150;

    // 0x1422332c7: imul rdx, rdi
    rdx = t151;

    // 0x1422332cb: add rdx, qword ptr [rbp - 0x180]
    rdx = t152;

    // 0x1422332d2: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5154;

    // 0x1422332dd: add rcx, rsi
    rcx = v9164;

    // 0x1422332e0: sub rdx, rsi
    rdx = v9176;

    // 0x1422332e7: add rdx, rcx
    rdx = v9190;

    // 0x1422332fb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3395;

    // 0x1422332ff: imul rcx, rdx
    rcx = t153;

    // 0x142233303: mov rsi, rcx
    rsi = v9240;

    // 0x142233306: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5374;

    // 0x142233317: imul rcx, rdi
    rcx = t154;

    // 0x14223331b: add rcx, rsi
    rcx = t155;

    // 0x14223331e: add rcx, qword ptr [rbp - 0x150]
    rcx = t156;

    // 0x142233325: imul rdx, rdi
    rdx = t157;

    // 0x142233329: add rdx, qword ptr [rbp - 0x160]
    rdx = t158;

    // 0x142233330: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5464;

    // 0x14223333b: add rcx, rsi
    rcx = v9262;

    // 0x14223333e: sub rdx, rsi
    rdx = v9274;

    // 0x142233345: add rdx, rcx
    rdx = v9288;

    // 0x14223334c: mov r13, qword ptr [rbp - 0x220]
    r13 = v3421;

    // 0x142233353: mov rsi, r13
    rsi = v9327;

    // 0x142233356: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8569;

    // 0x14223335d: mov r10, qword ptr [rbp - 0x228]
    r10 = v3408;

    // 0x142233364: mov r8, r10
    r8 = v9341;

    // 0x142233367: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8592;

    // 0x142233370: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2813;

    // 0x14223337a: mov edi, dword ptr [rbp - 0xbc]
    rdi = t159;

    // 0x142233380: and edi, r11d
    rdi = t160;

    // 0x142233383: mov r14, qword ptr [rbp - 0x190]
    r14 = v4914;

    // 0x14223338a: and r14d, dword ptr [rbp - 0xb8]
    r14 = t161;

    // 0x142233391: and r14d, edi
    r14 = t162;

    // 0x142233394: or r14d, edx
    r14 = t163;

    // 0x142233397: mov r15, r14
    r15 = v9396;

    // 0x14223339a: imul r15, r8
    r15 = t164;

    // 0x14223339e: imul r14, rsi
    r14 = t165;

    // 0x1422333a2: mov r11, r14
    r11 = v9409;

    // 0x1422333a5: mov rdi, r14
    rdi = v9409;

    // 0x1422333a8: add r11, rbx
    r11 = t166;

    // 0x1422333ab: mov r14, r15
    r14 = v9405;

    // 0x1422333ae: adc r14, rcx
    r14 = t167;

    // 0x1422333ba: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3139;

    // 0x1422333c8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7223;

    // 0x1422333dd: mov rax, r13
    rax = v9327;

    // 0x1422333f1: add rdx, r12
    rdx = v9482;

    // 0x1422333f8: add r10, rdx
    r10 = v9493;

    // 0x142233402: sub rax, rdi
    rax = t168;

    // 0x142233405: sbb r10, r15
    r10 = t169;

    // 0x142233410: add r11, rax
    r11 = v9417;

    // 0x142233413: adc r14, r10
    r14 = t170;

    // 0x142233416: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9210;

    // 0x142233421: sub rsi, rdi
    rsi = t171;

    // 0x142233424: sbb r8, r15
    r8 = t172;

    // 0x142233427: sub rsi, rax
    rsi = v9582;

    // 0x14223342a: sbb r8, r10
    r8 = t173;

    // 0x14223342d: mov rax, qword ptr [rbp - 0x10]
    rax = v8627;

    // 0x142233439: add rsi, r11
    rsi = v9553;

    // 0x14223343c: adc r8, r14
    r8 = t174;

    // 0x14223343f: mov rax, qword ptr [rbp - 0x78]
    rax = v9308;

    // 0x142233462: mov rdx, qword ptr [rbp - 0x230]
    rdx = v3434;

    // 0x142233469: imul rax, rdx
    rax = t175;

    // 0x14223346d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6188;

    // 0x142233474: sub rdx, rcx
    rdx = v9677;

    // 0x142233477: mov rsi, rdx
    rsi = v9685;

    // 0x14223347a: mov r14, qword ptr [rbp - 0x48]
    r14 = v5029;

    // 0x14223347e: imul rsi, r14
    rsi = t176;

    // 0x142233482: sub rax, rcx
    rax = v9679;

    // 0x142233485: sub rax, rsi
    rax = t177;

    // 0x142233488: sub rdx, rsi
    rdx = t178;

    // 0x14223348b: add rsi, rcx
    rsi = v9697;

    // 0x14223348e: mov r11, qword ptr [rbp - 0x28]
    r11 = v8165;

    // 0x142233496: add rsi, rax
    rsi = v9725;

    // 0x142233499: sub rdx, rax
    rdx = v9717;

    // 0x14223349c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8203;

    // 0x1422334a4: add rdx, rsi
    rdx = v9739;

    // 0x1422334ae: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3200;

    // 0x1422334b5: mov rax, qword ptr [rbp - 0x90]
    rax = v6875;

    // 0x1422334bc: add rax, rdi
    rax = t179;

    // 0x1422334bf: sub rcx, rax
    rcx = t180;

    // 0x1422334c2: mov r8, rax
    r8 = v9784;

    // 0x1422334cf: add rax, rcx
    rax = t181;

    // 0x1422334e0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3097;

    // 0x1422334e7: sub rdx, r8
    rdx = t182;

    // 0x1422334ea: sub rdx, rax
    rdx = v9827;

    // 0x1422334f7: add rsi, rdx
    rsi = t183;

    // 0x1422334fa: add rax, r8
    rax = v9800;

    // 0x142233507: add rdx, rax
    rdx = t184;

    // 0x14223350e: add rdx, rsi
    rdx = v9863;

    // 0x142233525: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3278;

    // 0x14223352f: mov rsi, rdi
    rsi = v9905;

    // 0x142233554: add rsi, qword ptr [rbp - 0xf8]
    rsi = t185;

    // 0x14223355b: sub rsi, rdi
    rsi = v9947;

    // 0x142233568: add r8, rsi
    r8 = t186;

    // 0x142233573: add rdi, rax
    rdi = v9896;

    // 0x142233583: add rax, r8
    rax = v9987;

    // 0x1422335a3: add rdx, rax
    rdx = v9917;

    // 0x1422335b7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4783;

    // 0x1422335bb: imul rax, rcx
    rax = v10047;

    // 0x1422335c9: imul rcx, rdx
    rcx = v10055;

    // 0x1422335e1: imul rdx, r14
    rdx = t187;

    // 0x1422335e5: sub rcx, rdx
    rcx = t188;

    // 0x1422335f2: add rsi, rcx
    rsi = t189;

    // 0x1422335f9: sub rcx, rsi
    rcx = v10083;

    // 0x142233606: add rdi, rcx
    rdi = t190;

    // 0x142233610: add rax, rdx
    rax = t191;

    // 0x142233613: add rax, rsi
    rax = v10135;

    // 0x142233616: add rax, rdi
    rax = v10143;

    // 0x142233619: add rax, qword ptr [r9]
    rax = t192;

    // 0x142233626: add rcx, rax
    rcx = t193;

    // 0x142233629: mov r12, r9
    r12 = v8368;

    // 0x142233633: pop rbp
    rbp = v2057;

    // 0x140480f42: mov rsp, r12
    rsp = v10177;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8214;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8332;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8449;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8484;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8519;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8824;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8943;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8978;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9013;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9112;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9569;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9640;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t194;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9761;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v10211;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v10262;

    // 0x14001ac30: mov rdi, rcx
    rdi = v10205;

    // 0x14001ac3d: imul rdx, rax
    rdx = t195;

    // 0x14001ac41: mov r15, rdx
    r15 = v10479;

    // 0x14001ac44: shr r15, 0x20
    r15 = t196;

    // 0x14001ac48: mov rcx, rdx
    rcx = v10479;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t197;

    // 0x14001ac4f: shr r15, cl
    r15 = t198;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t199;

    // 0x14001ac5f: imul r15, rax
    r15 = t200;

    // 0x14001ac63: xor r15, rbx
    r15 = t201;

    // 0x14001ac70: imul rax, r15
    rax = t202;

    // 0x14001ac7e: xor r8, rax
    r8 = t203;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v10550;

    // 0x14027c200: mov rax, rcx
    rax = v10552;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t204;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t205;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e753f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423e3f8e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423e3f9f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142231e08: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142231e2f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd2adb4a50df5688;

    // 0x142231e35: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2813;

    // 0x142231e44: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2826;

    // 0x142231e55: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = t290;
    *(uint8_t*)0x7fff001fec6e = t291;
    *(uint8_t*)0x7fff001fec6d = t292;
    *(uint8_t*)0x7fff001fec6c = t293;
    *(uint8_t*)0x7fff001fec6b = t294;
    *(uint8_t*)0x7fff001fec6a = t295;
    *(uint8_t*)0x7fff001fec69 = t296;
    *(uint64_t*)0x7fff001fec68 = v2792;

    // 0x142231e6d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2866;

    // 0x142231e86: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t297;
    *(uint8_t*)0x7fff001fec4e = t298;
    *(uint8_t*)0x7fff001fec4d = t299;
    *(uint8_t*)0x7fff001fec4c = t300;
    *(uint8_t*)0x7fff001fec4b = t301;
    *(uint8_t*)0x7fff001fec4a = t302;
    *(uint8_t*)0x7fff001fec49 = t303;
    *(uint64_t*)0x7fff001fec48 = v2896;

    // 0x142231ea9: mov dword ptr [rbp - 0x38], r15d
    *(uint32_t*)0x7fff001fedf8 = 0x42d000;

    // 0x142231ec6: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2956;

    // 0x142231ed1: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x42d000;

    // 0x142231eef: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x41c368;

    // 0x142231f21: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7c1b7b5d2563add4;

    // 0x142231f2a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3107;

    // 0x142231f3a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe5d881b8ff8dffe4;

    // 0x142231f40: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3139;

    // 0x142231f51: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe5d881b8ff8dffe3;

    // 0x142231f76: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2921;

    // 0x142231f88: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xbc;
    *(uint8_t*)0x7fff001fed46 = 0xc8;
    *(uint8_t*)0x7fff001fed45 = 0x1e;
    *(uint8_t*)0x7fff001fed44 = 0x60;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0xd6;
    *(uint8_t*)0x7fff001fed41 = 0x81;
    *(uint64_t*)0x7fff001fed40 = v3200;

    // 0x142231f93: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t304;
    *(uint8_t*)0x7fff001fedde = t305;
    *(uint8_t*)0x7fff001feddd = t306;
    *(uint8_t*)0x7fff001feddc = t307;
    *(uint8_t*)0x7fff001feddb = t308;
    *(uint8_t*)0x7fff001fedda = t309;
    *(uint8_t*)0x7fff001fedd9 = t310;
    *(uint64_t*)0x7fff001fedd8 = v3213;

    // 0x142231f9b: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v3226;

    // 0x142231fa6: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t311;
    *(uint8_t*)0x7fff001fec66 = t312;
    *(uint8_t*)0x7fff001fec65 = t313;
    *(uint8_t*)0x7fff001fec64 = t314;
    *(uint8_t*)0x7fff001fec63 = t315;
    *(uint8_t*)0x7fff001fec62 = t316;
    *(uint8_t*)0x7fff001fec61 = t317;
    *(uint64_t*)0x7fff001fec60 = v3239;

    // 0x142231fb4: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3252;

    // 0x142231fc2: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3265;

    // 0x142231fd0: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3278;

    // 0x142231fde: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3291;

    // 0x142231fec: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3304;

    // 0x142231ffa: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t318;
    *(uint8_t*)0x7fff001fec2e = t319;
    *(uint8_t*)0x7fff001fec2d = t320;
    *(uint8_t*)0x7fff001fec2c = t321;
    *(uint8_t*)0x7fff001fec2b = t322;
    *(uint8_t*)0x7fff001fec2a = t323;
    *(uint8_t*)0x7fff001fec29 = t324;
    *(uint64_t*)0x7fff001fec28 = v3317;

    // 0x142232008: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3330;

    // 0x142232016: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t325;
    *(uint8_t*)0x7fff001fec26 = t326;
    *(uint8_t*)0x7fff001fec25 = t327;
    *(uint8_t*)0x7fff001fec24 = t328;
    *(uint8_t*)0x7fff001fec23 = t329;
    *(uint8_t*)0x7fff001fec22 = t330;
    *(uint8_t*)0x7fff001fec21 = t331;
    *(uint64_t*)0x7fff001fec20 = v3343;

    // 0x142232024: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t332;
    *(uint8_t*)0x7fff001fec1e = t333;
    *(uint8_t*)0x7fff001fec1d = t334;
    *(uint8_t*)0x7fff001fec1c = t335;
    *(uint8_t*)0x7fff001fec1b = t336;
    *(uint8_t*)0x7fff001fec1a = t337;
    *(uint8_t*)0x7fff001fec19 = t338;
    *(uint64_t*)0x7fff001fec18 = v3356;

    // 0x142232032: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3369;

    // 0x142232040: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t339;
    *(uint8_t*)0x7fff001fede6 = t340;
    *(uint8_t*)0x7fff001fede5 = t341;
    *(uint8_t*)0x7fff001fede4 = t342;
    *(uint8_t*)0x7fff001fede3 = t343;
    *(uint8_t*)0x7fff001fede2 = t344;
    *(uint8_t*)0x7fff001fede1 = t345;
    *(uint64_t*)0x7fff001fede0 = v3382;

    // 0x14223204b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t346;
    *(uint8_t*)0x7fff001fedbe = t347;
    *(uint8_t*)0x7fff001fedbd = t348;
    *(uint8_t*)0x7fff001fedbc = t349;
    *(uint8_t*)0x7fff001fedbb = t350;
    *(uint8_t*)0x7fff001fedba = t351;
    *(uint8_t*)0x7fff001fedb9 = t352;
    *(uint64_t*)0x7fff001fedb8 = v3395;

    // 0x142232056: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3408;

    // 0x142232064: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3421;

    // 0x142232072: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = t353;
    *(uint8_t*)0x7fff001fec06 = t354;
    *(uint8_t*)0x7fff001fec05 = t355;
    *(uint8_t*)0x7fff001fec04 = t356;
    *(uint8_t*)0x7fff001fec03 = t357;
    *(uint8_t*)0x7fff001fec02 = t358;
    *(uint8_t*)0x7fff001fec01 = t359;
    *(uint64_t*)0x7fff001fec00 = v3434;

    // 0x14223207c: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3447;

    // 0x14223209f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3481;

    // 0x1422320a3: mov qword ptr [rsi + r9], rax
    *(uint64_t*)0x7fff001fed60 = v3179;

    // 0x1422320aa: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2954;

    // 0x1422320bc: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x160;

    // 0x1422320d4: cmp esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422320da: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3027;

    // 0x142232146: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x42d000;

    // 0x14223215d: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x41c368;

    // 0x1422321dc: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x17;
    *(uint8_t*)0x7fff001fec9e = 0xa8;
    *(uint8_t*)0x7fff001fec9d = 0xc7;
    *(uint8_t*)0x7fff001fec9c = 0x1a;
    *(uint8_t*)0x7fff001fec9b = 0x5f;
    *(uint8_t*)0x7fff001fec9a = 0x7e;
    *(uint8_t*)0x7fff001fec99 = 0x58;
    *(uint64_t*)0x7fff001fec98 = v3906;

    // 0x14223222d: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed60 = 0x23714d5c;

    // 0x14223224a: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x17;
    *(uint8_t*)0x7fff001fec8e = 0xd9;
    *(uint8_t*)0x7fff001fec8d = 0xb8;
    *(uint8_t*)0x7fff001fec8c = 0xd8;
    *(uint8_t*)0x7fff001fec8b = 0x9f;
    *(uint8_t*)0x7fff001fec8a = 0xa2;
    *(uint8_t*)0x7fff001fec89 = 0x5a;
    *(uint64_t*)0x7fff001fec88 = v4030;

    // 0x142232254: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x91;
    *(uint8_t*)0x7fff001fec96 = 0xe6;
    *(uint8_t*)0x7fff001fec95 = 0xaa;
    *(uint8_t*)0x7fff001fec94 = 0xfc;
    *(uint8_t*)0x7fff001fec93 = 0x8b;
    *(uint8_t*)0x7fff001fec92 = 0xed;
    *(uint8_t*)0x7fff001fec91 = 0x18;
    *(uint64_t*)0x7fff001fec90 = v4049;

    // 0x14223226f: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xe8;
    *(uint8_t*)0x7fff001fec86 = 0x26;
    *(uint8_t*)0x7fff001fec85 = 0xc7;
    *(uint8_t*)0x7fff001fec84 = 0x26;
    *(uint8_t*)0x7fff001fec83 = 0x60;
    *(uint8_t*)0x7fff001fec82 = 0x7d;
    *(uint8_t*)0x7fff001fec81 = 0x95;
    *(uint64_t*)0x7fff001fec80 = v4082;

    // 0x1422322fa: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3890;

    // 0x142232339: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x6a;
    *(uint8_t*)0x7fff001fedf6 = 0x17;
    *(uint8_t*)0x7fff001fedf5 = 0xa0;
    *(uint8_t*)0x7fff001fedf4 = 0x9d;
    *(uint8_t*)0x7fff001fedf3 = 0xc1;
    *(uint8_t*)0x7fff001fedf2 = 0x7c;
    *(uint8_t*)0x7fff001fedf1 = 0x35;
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x142232367: movups xmmword ptr [rcx + rax], xmm2
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x142232382: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x42d000;

    // 0x14223239c: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x41c368;

    // 0x1422323d1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4548;

    // 0x1422323e3: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x42d000;

    // 0x1422323f9: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x41c368;

    // 0x14223248e: cmp rsi, rax
    *(bytes<0>*)<sym> = t360;

    // 0x142232494: mov r11d, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x142232497: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint32_t*)0x7fff001fed74 = t361;

    // 0x1422324cf: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t363;
    *(uint8_t*)0x7fff001feda6 = t364;
    *(uint8_t*)0x7fff001feda5 = t365;
    *(uint8_t*)0x7fff001feda4 = t366;
    *(uint8_t*)0x7fff001feda3 = t367;
    *(uint8_t*)0x7fff001feda2 = t368;
    *(uint8_t*)0x7fff001feda1 = t369;
    *(uint64_t*)0x7fff001feda0 = v4710;

    // 0x1422324e2: cmp rsi, rax
    *(bytes<0>*)<sym> = t370;

    // 0x1422324e9: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4914;

    // 0x142232534: cmp rsi, rax
    *(bytes<0>*)<sym> = t371;

    // 0x14223253f: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t372;
    *(uint32_t*)0x7fff001fed78 = t373;

    // 0x142232545: movzx eax, cl
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x142232548: and eax, edx
    *(bytes<0>*)<sym> = t376;

    // 0x14223254a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t377;
    *(uint8_t*)0x7fff001fedee = t378;
    *(uint8_t*)0x7fff001feded = t379;
    *(uint8_t*)0x7fff001fedec = t380;
    *(uint8_t*)0x7fff001fedeb = t381;
    *(uint8_t*)0x7fff001fedea = t382;
    *(uint8_t*)0x7fff001fede9 = t383;
    *(uint64_t*)0x7fff001fede8 = v5029;

    // 0x142232551: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4783;

    // 0x14223255c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t384;
    *(uint8_t*)0x7fff001fecae = t385;
    *(uint8_t*)0x7fff001fecad = t386;
    *(uint8_t*)0x7fff001fecac = t387;
    *(uint8_t*)0x7fff001fecab = t388;
    *(uint8_t*)0x7fff001fecaa = t389;
    *(uint8_t*)0x7fff001feca9 = t390;
    *(uint64_t*)0x7fff001feca8 = v5062;

    // 0x142232586: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t391;
    *(uint8_t*)0x7fff001fecc6 = t392;
    *(uint8_t*)0x7fff001fecc5 = t393;
    *(uint8_t*)0x7fff001fecc4 = t394;
    *(uint8_t*)0x7fff001fecc3 = t395;
    *(uint8_t*)0x7fff001fecc2 = t396;
    *(uint8_t*)0x7fff001fecc1 = t397;
    *(uint64_t*)0x7fff001fecc0 = v5097;

    // 0x1422325a1: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t398;
    *(uint8_t*)0x7fff001fecb6 = t399;
    *(uint8_t*)0x7fff001fecb5 = t400;
    *(uint8_t*)0x7fff001fecb4 = t401;
    *(uint8_t*)0x7fff001fecb3 = t402;
    *(uint8_t*)0x7fff001fecb2 = t403;
    *(uint8_t*)0x7fff001fecb1 = t404;
    *(uint64_t*)0x7fff001fecb0 = v5125;

    // 0x1422325b3: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t405;
    *(uint8_t*)0x7fff001fecbe = t406;
    *(uint8_t*)0x7fff001fecbd = t407;
    *(uint8_t*)0x7fff001fecbc = t408;
    *(uint8_t*)0x7fff001fecbb = t409;
    *(uint8_t*)0x7fff001fecba = t410;
    *(uint8_t*)0x7fff001fecb9 = t411;
    *(uint64_t*)0x7fff001fecb8 = v5154;

    // 0x1422325be: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5173;

    // 0x1422325da: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x42d000;

    // 0x1422325f0: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x41c368;

    // 0x142232635: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x42d000;

    // 0x14223264b: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x41c368;

    // 0x14223265f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t412;
    *(uint8_t*)0x7fff001fecce = t413;
    *(uint8_t*)0x7fff001feccd = t414;
    *(uint8_t*)0x7fff001feccc = t415;
    *(uint8_t*)0x7fff001feccb = t416;
    *(uint8_t*)0x7fff001fecca = t417;
    *(uint8_t*)0x7fff001fecc9 = t418;
    *(uint64_t*)0x7fff001fecc8 = v5374;

    // 0x14223268a: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t419;
    *(uint8_t*)0x7fff001fece6 = t420;
    *(uint8_t*)0x7fff001fece5 = t421;
    *(uint8_t*)0x7fff001fece4 = t422;
    *(uint8_t*)0x7fff001fece3 = t423;
    *(uint8_t*)0x7fff001fece2 = t424;
    *(uint8_t*)0x7fff001fece1 = t425;
    *(uint64_t*)0x7fff001fece0 = v5409;

    // 0x1422326a5: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t426;
    *(uint8_t*)0x7fff001fecd6 = t427;
    *(uint8_t*)0x7fff001fecd5 = t428;
    *(uint8_t*)0x7fff001fecd4 = t429;
    *(uint8_t*)0x7fff001fecd3 = t430;
    *(uint8_t*)0x7fff001fecd2 = t431;
    *(uint8_t*)0x7fff001fecd1 = t432;
    *(uint64_t*)0x7fff001fecd0 = v5437;

    // 0x1422326b3: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t433;
    *(uint8_t*)0x7fff001fecde = t434;
    *(uint8_t*)0x7fff001fecdd = t435;
    *(uint8_t*)0x7fff001fecdc = t436;
    *(uint8_t*)0x7fff001fecdb = t437;
    *(uint8_t*)0x7fff001fecda = t438;
    *(uint8_t*)0x7fff001fecd9 = t439;
    *(uint64_t*)0x7fff001fecd8 = v5464;

    // 0x1422326dc: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5533;

    // 0x1422326f5: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x42d000;

    // 0x14223270a: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x41c368;

    // 0x142232744: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x1b0;

    // 0x142232760: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14223279b: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x1b8;

    // 0x1422327af: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142232823: cmp edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x1c0;

    // 0x142232832: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142232840: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5992;

    // 0x14223284b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6005;

    // 0x142232857: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6018;

    // 0x142232862: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6031;

    // 0x1422328e2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6188;

    // 0x142232930: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6258;

    // 0x142232941: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6258;

    // 0x1422329e1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6444;

    // 0x142232b12: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x98fac08a5d4ffe4c;

    // 0x142232b56: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t440;
    *(uint8_t*)0x7fff001feda6 = t441;
    *(uint8_t*)0x7fff001feda5 = t442;
    *(uint8_t*)0x7fff001feda4 = t443;
    *(uint8_t*)0x7fff001feda3 = t444;
    *(uint8_t*)0x7fff001feda2 = t445;
    *(uint8_t*)0x7fff001feda1 = t446;
    *(uint64_t*)0x7fff001feda0 = v6875;

    // 0x142232c09: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7088;

    // 0x142232c21: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x1f;
    *(uint8_t*)0x7fff001fed26 = 0xe3;
    *(uint8_t*)0x7fff001fed25 = 0x2d;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x36;
    *(uint8_t*)0x7fff001fed22 = 0x63;
    *(uint8_t*)0x7fff001fed21 = 0xa8;
    *(uint64_t*)0x7fff001fed20 = v7114;

    // 0x142232c6e: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x45;
    *(uint8_t*)0x7fff001fed2e = 0xf4;
    *(uint8_t*)0x7fff001fed2d = 0xe7;
    *(uint8_t*)0x7fff001fed2c = 0xa5;
    *(uint8_t*)0x7fff001fed2b = 0xce;
    *(uint8_t*)0x7fff001fed2a = 0xd8;
    *(uint8_t*)0x7fff001fed29 = 0x72;
    *(uint64_t*)0x7fff001fed28 = v7205;

    // 0x142232c7b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7223;

    // 0x142232cb8: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v7282;

    // 0x142232cde: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x97;
    *(uint8_t*)0x7fff001fed36 = 0x93;
    *(uint8_t*)0x7fff001fed35 = 0x18;
    *(uint8_t*)0x7fff001fed34 = 0x58;
    *(uint8_t*)0x7fff001fed33 = 0xc3;
    *(uint8_t*)0x7fff001fed32 = 0xf0;
    *(uint8_t*)0x7fff001fed31 = 0x7b;
    *(uint64_t*)0x7fff001fed30 = v7338;

    // 0x142232ceb: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x142232d1d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x79;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0xd0;
    *(uint8_t*)0x7fff001fedac = 0xb1;
    *(uint8_t*)0x7fff001fedab = 0x46;
    *(uint8_t*)0x7fff001fedaa = 0x6f;
    *(uint8_t*)0x7fff001feda9 = 0xa6;
    *(uint64_t*)0x7fff001feda8 = v7416;

    // 0x142232d40: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7464;

    // 0x142232e4c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7782;

    // 0x142232e5f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7813;

    // 0x142232ec3: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t447;
    *(uint8_t*)0x7fff001fed3e = t448;
    *(uint8_t*)0x7fff001fed3d = t449;
    *(uint8_t*)0x7fff001fed3c = t450;
    *(uint8_t*)0x7fff001fed3b = t451;
    *(uint8_t*)0x7fff001fed3a = t452;
    *(uint8_t*)0x7fff001fed39 = t453;
    *(uint64_t*)0x7fff001fed38 = v7908;

    // 0x142232f01: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8004;

    // 0x142232f8e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8165;

    // 0x142232fdc: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8273;

    // 0x142232fe0: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8203;

    // 0x14223302b: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v8036;

    // 0x14223302e: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v8214;

    // 0x142233032: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t468;
    *(uint8_t*)0x7fff001fee76 = t469;
    *(uint8_t*)0x7fff001fee75 = t470;
    *(uint8_t*)0x7fff001fee74 = t471;
    *(uint8_t*)0x7fff001fee73 = t472;
    *(uint8_t*)0x7fff001fee72 = t473;
    *(uint8_t*)0x7fff001fee71 = t474;
    *(uint64_t*)0x7fff001fee70 = v8332;

    // 0x14223305a: mov qword ptr [r9 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v8449;

    // 0x142233076: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t475;
    *(uint8_t*)0x7fff001fee96 = t476;
    *(uint8_t*)0x7fff001fee95 = t477;
    *(uint8_t*)0x7fff001fee94 = t478;
    *(uint8_t*)0x7fff001fee93 = t479;
    *(uint8_t*)0x7fff001fee92 = t480;
    *(uint8_t*)0x7fff001fee91 = t481;
    *(uint64_t*)0x7fff001fee90 = v8484;

    // 0x142233092: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t482;
    *(uint8_t*)0x7fff001feece = t483;
    *(uint8_t*)0x7fff001feecd = t484;
    *(uint8_t*)0x7fff001feecc = t485;
    *(uint8_t*)0x7fff001feecb = t486;
    *(uint8_t*)0x7fff001feeca = t487;
    *(uint8_t*)0x7fff001feec9 = t488;
    *(uint64_t*)0x7fff001feec8 = v8519;

    // 0x1422330af: mov qword ptr [r9 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8548;

    // 0x1422330ca: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xc7;
    *(uint8_t*)0x7fff001fedce = 0x49;
    *(uint8_t*)0x7fff001fedcd = 0x7d;
    *(uint8_t*)0x7fff001fedcc = 0xe2;
    *(uint8_t*)0x7fff001fedcb = 0x21;
    *(uint8_t*)0x7fff001fedca = 0x3c;
    *(uint8_t*)0x7fff001fedc9 = 0xb7;
    *(uint64_t*)0x7fff001fedc8 = v8569;

    // 0x1422330dd: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v8592;

    // 0x1422330e8: or edx, edi
    *(bytes<0>*)<sym> = t489;

    // 0x1422330ed: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8627;

    // 0x142233103: mov qword ptr [r9 + 0xb0], r11
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8669;

    // 0x14223310d: mov qword ptr [r9 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8688;

    // 0x142233145: mov qword ptr [r9 + 0xd8], r13
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8741;

    // 0x14223314c: mov qword ptr [r9 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8749;

    // 0x142233183: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t490;
    *(uint8_t*)0x7fff001fef2e = t491;
    *(uint8_t*)0x7fff001fef2d = t492;
    *(uint8_t*)0x7fff001fef2c = t493;
    *(uint8_t*)0x7fff001fef2b = t494;
    *(uint8_t*)0x7fff001fef2a = t495;
    *(uint8_t*)0x7fff001fef29 = t496;
    *(uint64_t*)0x7fff001fef28 = v8824;

    // 0x1422331ea: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t497;
    *(uint8_t*)0x7fff001fef36 = t498;
    *(uint8_t*)0x7fff001fef35 = t499;
    *(uint8_t*)0x7fff001fef34 = t500;
    *(uint8_t*)0x7fff001fef33 = t501;
    *(uint8_t*)0x7fff001fef32 = t502;
    *(uint8_t*)0x7fff001fef31 = t503;
    *(uint64_t*)0x7fff001fef30 = v8943;

    // 0x142233209: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t504;
    *(uint8_t*)0x7fff001fef3e = t505;
    *(uint8_t*)0x7fff001fef3d = t506;
    *(uint8_t*)0x7fff001fef3c = t507;
    *(uint8_t*)0x7fff001fef3b = t508;
    *(uint8_t*)0x7fff001fef3a = t509;
    *(uint8_t*)0x7fff001fef39 = t510;
    *(uint64_t*)0x7fff001fef38 = v8978;

    // 0x142233225: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
    *(uint64_t*)0x7fff001fef60 = v9013;

    // 0x142233289: mov qword ptr [r9 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9112;

    // 0x1422332ea: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t518;
    *(uint8_t*)0x7fff001fede6 = t519;
    *(uint8_t*)0x7fff001fede5 = t520;
    *(uint8_t*)0x7fff001fede4 = t521;
    *(uint8_t*)0x7fff001fede3 = t522;
    *(uint8_t*)0x7fff001fede2 = t523;
    *(uint8_t*)0x7fff001fede1 = t524;
    *(uint64_t*)0x7fff001fede0 = v9210;

    // 0x142233348: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t525;
    *(uint8_t*)0x7fff001fedbe = t526;
    *(uint8_t*)0x7fff001fedbd = t527;
    *(uint8_t*)0x7fff001fedbc = t528;
    *(uint8_t*)0x7fff001fedbb = t529;
    *(uint8_t*)0x7fff001fedba = t530;
    *(uint8_t*)0x7fff001fedb9 = t531;
    *(uint64_t*)0x7fff001fedb8 = v9308;

    // 0x14223337a: mov edi, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t361;

    // 0x142233380: and edi, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x14223338a: and r14d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t533;

    // 0x142233391: and r14d, edi
    *(bytes<0>*)<sym> = t534;

    // 0x142233394: or r14d, edx
    *(bytes<0>*)<sym> = t535;

    // 0x14223341a: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t536;
    *(uint8_t*)0x7fff001fef96 = t537;
    *(uint8_t*)0x7fff001fef95 = t538;
    *(uint8_t*)0x7fff001fef94 = t539;
    *(uint8_t*)0x7fff001fef93 = t540;
    *(uint8_t*)0x7fff001fef92 = t541;
    *(uint8_t*)0x7fff001fef91 = t542;
    *(uint64_t*)0x7fff001fef90 = v9569;

    // 0x142233443: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t543;
    *(uint8_t*)0x7fff001fef9e = t544;
    *(uint8_t*)0x7fff001fef9d = t545;
    *(uint8_t*)0x7fff001fef9c = t546;
    *(uint8_t*)0x7fff001fef9b = t547;
    *(uint8_t*)0x7fff001fef9a = t548;
    *(uint8_t*)0x7fff001fef99 = t549;
    *(uint64_t*)0x7fff001fef98 = v9640;

    // 0x14223344a: mov qword ptr [r9 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = t550;
    *(uint8_t*)0x7fff001fefa6 = t551;
    *(uint8_t*)0x7fff001fefa5 = t552;
    *(uint8_t*)0x7fff001fefa4 = t553;
    *(uint8_t*)0x7fff001fefa3 = t554;
    *(uint8_t*)0x7fff001fefa2 = t555;
    *(uint8_t*)0x7fff001fefa1 = t556;
    *(uint64_t*)0x7fff001fefa0 = v9624;

    // 0x142233451: mov qword ptr [r9 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t557;
    *(uint8_t*)0x7fff001fefae = t558;
    *(uint8_t*)0x7fff001fefad = t559;
    *(uint8_t*)0x7fff001fefac = t560;
    *(uint8_t*)0x7fff001fefab = t561;
    *(uint8_t*)0x7fff001fefaa = t562;
    *(uint8_t*)0x7fff001fefa9 = t563;
    *(uint64_t*)0x7fff001fefa8 = v9632;

    // 0x1422334a7: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t564;
    *(uint8_t*)0x7fff001fefb6 = t565;
    *(uint8_t*)0x7fff001fefb5 = t566;
    *(uint8_t*)0x7fff001fefb4 = t567;
    *(uint8_t*)0x7fff001fefb3 = t568;
    *(uint8_t*)0x7fff001fefb2 = t569;
    *(uint8_t*)0x7fff001fefb1 = t570;
    *(uint64_t*)0x7fff001fefb0 = v9761;

    // 0x142233511: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t571;
    *(uint8_t*)0x7fff001fefde = t572;
    *(uint8_t*)0x7fff001fefdd = t573;
    *(uint8_t*)0x7fff001fefdc = t574;
    *(uint8_t*)0x7fff001fefdb = t575;
    *(uint8_t*)0x7fff001fefda = t576;
    *(uint8_t*)0x7fff001fefd9 = t577;
    *(uint64_t*)0x7fff001fefd8 = v9875;

    // 0x142233586: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9995;

    // 0x1422335a6: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10028;

    // 0x140480f45: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140480f4a;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t578;

    // 0x140480f52: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140480f56;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t579;
    *(uint8_t*)0x7fff001feff6 = t580;
    *(uint8_t*)0x7fff001feff5 = t581;
    *(uint8_t*)0x7fff001feff4 = t582;
    *(uint8_t*)0x7fff001feff3 = t583;
    *(uint8_t*)0x7fff001feff2 = t584;
    *(uint8_t*)0x7fff001feff1 = t585;
    *(uint64_t*)0x7fff001feff0 = v10241;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t586;
    *(uint8_t*)0x7fff001fefee = t587;
    *(uint8_t*)0x7fff001fefed = t588;
    *(uint8_t*)0x7fff001fefec = t589;
    *(uint8_t*)0x7fff001fefeb = t590;
    *(uint8_t*)0x7fff001fefea = t591;
    *(uint8_t*)0x7fff001fefe9 = t592;
    *(uint64_t*)0x7fff001fefe8 = v10217;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t593;
    *(uint8_t*)0x7fff001fefe6 = t594;
    *(uint8_t*)0x7fff001fefe5 = t595;
    *(uint8_t*)0x7fff001fefe4 = t596;
    *(uint8_t*)0x7fff001fefe3 = t597;
    *(uint8_t*)0x7fff001fefe2 = t598;
    *(uint8_t*)0x7fff001fefe1 = t599;
    *(uint64_t*)0x7fff001fefe0 = v10239;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10215;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t600;
    *(uint8_t*)0x7fff001fefd6 = t601;
    *(uint8_t*)0x7fff001fefd5 = t602;
    *(uint8_t*)0x7fff001fefd4 = t603;
    *(uint8_t*)0x7fff001fefd3 = t604;
    *(uint8_t*)0x7fff001fefd2 = t605;
    *(uint8_t*)0x7fff001fefd1 = t606;
    *(uint64_t*)0x7fff001fefd0 = v10225;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t607;
    *(uint8_t*)0x7fff001fefce = t608;
    *(uint8_t*)0x7fff001fefcd = t609;
    *(uint8_t*)0x7fff001fefcc = t610;
    *(uint8_t*)0x7fff001fefcb = t611;
    *(uint8_t*)0x7fff001fefca = t612;
    *(uint8_t*)0x7fff001fefc9 = t613;
    *(uint64_t*)0x7fff001fefc8 = v10257;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t614;
    *(uint8_t*)0x7fff001fefc6 = t615;
    *(uint8_t*)0x7fff001fefc5 = t616;
    *(uint8_t*)0x7fff001fefc4 = t617;
    *(uint8_t*)0x7fff001fefc3 = t618;
    *(uint8_t*)0x7fff001fefc2 = t619;
    *(uint8_t*)0x7fff001fefc1 = t620;
    *(uint64_t*)0x7fff001fefc0 = v10255;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t621;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t622;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t623;
    *(uint8_t*)0x7fff001fee96 = t624;
    *(uint8_t*)0x7fff001fee95 = t625;
    *(uint8_t*)0x7fff001fee94 = t626;
    *(uint8_t*)0x7fff001fee93 = t627;
    *(uint8_t*)0x7fff001fee92 = t628;
    *(uint8_t*)0x7fff001fee91 = t629;
    *(uint64_t*)0x7fff001fee90 = v10475;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v10577;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t630;
    *(uint8_t*)0x7fff001fee7e = t631;
    *(uint8_t*)0x7fff001fee7d = t632;
    *(uint8_t*)0x7fff001fee7c = t633;
    *(uint8_t*)0x7fff001fee7b = t634;
    *(uint8_t*)0x7fff001fee7a = t635;
    *(uint8_t*)0x7fff001fee79 = t636;
    *(uint64_t*)0x7fff001fee78 = v10536;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10579;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v10552;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v10573;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v10473;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
