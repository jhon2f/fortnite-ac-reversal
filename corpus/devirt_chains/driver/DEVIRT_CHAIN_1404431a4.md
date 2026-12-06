# Devirtualized pseudocode — chain driver_1404431a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404431a4` |
| seed | `0x2749cad57c731061` |
| insns_emulated | `4000` |
| expected_insns | `1754` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf83d92477abab5ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1672 |
| raw mem_writes | 5799 |
| stmts after lifting | 3247 |
| constant-only writes before fold | 1699 |
| constant-only writes after fold  | 1699 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 1024 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.00 |

## Final register state (meta.final_regs)

```
   rax = 0x9732b2112b523654
   rcx = 0x4b35781b6da68c77
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xf83d92477abab5b0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = zext<?>(v2809)
    t4 = zext<?>(v2812)
    t5 = (v2820 >> 0x1a)
    t6 = zext<?>(v2831)
    t7 = zext<?>(v2834)
    t8 = zext<?>(v2861)
    t9 = zext<?>(v2866)
   t10 = zext<?>(v2877)
   t11 = (v2867 << 0x1a)
   t12 = (v2813 | v2885)
   t13 = (v2899 >> 0x34)
   t14 = zext<?>(v2931)
   t15 = concat(extract<63:16>(v2932), (extract<15:0>(v2914) + zext<?>(v2923)))
   t16 = zext<?>(v2969)
   t17 = (v2970 << 0x34)
   t18 = (v2892 & v2979)
   t19 = (v2981 | v2972)
   t20 = (v3080 - v2988)
   t21 = zext<?>(v3107)
   t22 = zext<?>(v3112)
   t23 = zext<?>(v3128)
   t24 = zext<?>(v3144)
   t25 = (v3145 << 0x1a)
   t26 = (v3113 | v3155)
   t27 = zext<?>(v3169)
   t28 = zext<?>(v3192)
   t29 = concat(extract<63:16>(v3193), (extract<15:0>(v2934) + zext<?>(v3179)))
   t30 = zext<?>(v3373)
   t31 = (v3374 << 0x34)
   t32 = (v3162 & v2979)
   t33 = (v3383 - v3390)
   t34 = (v3392 + v3376)
   t35 = (v3757 - v3751)
   t36 = (v3751 + v3390)
   t37 = zext<?>(v3789)
   t38 = zext<?>(v3800)
   t39 = zext<?>(v3818)
   t40 = zext<?>(v3821)
   t41 = (v3822 << 0x1a)
   t42 = (v3801 | v3832)
   t43 = zext<?>(v3846)
   t44 = zext<?>(v3864)
   t45 = concat(extract<63:16>(v3865), (extract<15:0>(v3862) + zext<?>(v3856)))
   t46 = zext<?>(v3876)
   t47 = (v3877 << 0x34)
   t48 = (v3839 & v3886)
   t49 = (v3888 | v3879)
   t50 = (v3902 - v3895)
   t51 = (v4243 - v3895)
   t52 = (v4237 + v3895)
   t53 = (v4245 - v4237)
   t54 = zext<?>(v4271)
   t55 = zext<?>(v4276)
   t56 = zext<?>(v4294)
   t57 = zext<?>(v4297)
   t58 = (v4298 << 0x1a)
   t59 = (v4277 | v4308)
   t60 = zext<?>(v4322)
   t61 = zext<?>(v4340)
   t62 = concat(extract<63:16>(v4341), (extract<15:0>(v4338) + zext<?>(v4332)))
   t63 = zext<?>(v4365)
   t64 = (v4366 << 0x34)
   t65 = (v4315 & v4375)
   t66 = (v4377 | v4368)
   t67 = (v4443 - v4384)
   t68 = (v4457 - v4384)
   t69 = (v4459 - v4453)
   t70 = zext<?>(v4481)
   t71 = zext<?>(v4486)
   t72 = concat(0x0, ((v4503 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4511)
   t74 = (v4514 << 0x1a)
   t75 = (v4487 | v4516)
   t76 = concat(0x0, ((v4542 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4546)
   t78 = zext<?>(v4554)
   t79 = (v4555 << 0x34)
   t80 = (v4523 & v4570)
   t81 = (v4572 | v4563)
   t82 = (v4586 - v4579)
   t83 = (v4600 - v4579)
   t84 = (v4602 - v4596)
   t85 = zext<?>(v4622)
   t86 = zext<?>(v4627)
   t87 = zext<?>(v4643)
   t88 = zext<?>(v4648)
   t89 = (v4649 << 0x1a)
   t90 = (v4628 | v4659)
   t91 = zext<?>(v4673)
   t92 = (v4453 + v4384)
   t93 = concat(extract<63:8>(v4689), 0x0)
   t94 = zext<?>(v4699)
   t95 = concat(extract<63:16>(v4700), (extract<15:0>(v4697) + zext<?>(v4683)))
   t96 = (v4596 + v4579)
   t97 = zext<?>(v4713)
   t98 = (v4714 << 0x34)
   t99 = (v4666 & v4723)
  t100 = (v4725 | v4716)
  t101 = zext<?>(v4741)
  t102 = zext<?>(v4746)
  t103 = (v4756 - v4732)
  t104 = (v4774 - v4732)
  t105 = (v4776 - v4768)
  t106 = concat(0x0, ((v4807 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v4815)
  t108 = (v4824 << 0x1a)
  t109 = (v4747 | v4826)
  t110 = concat(0x0, ((v4852 == 1) ? 0x1 : 0x0))
  t111 = (v4858 * v3253)
  t112 = concat(extract<63:8>(v4865), 0x0)
  t113 = (v4732 + v4768)
  t114 = concat(extract<63:8>(v4882), 0x0)
  t115 = zext<?>(v4896)
  t116 = zext<?>(v4904)
  t117 = (v4833 & v4913)
  t118 = (v4905 << 0x34)
  t119 = (v4915 | v4922)
  t120 = (v4936 - v4929)
  t121 = (v4965 - v4929)
  t122 = (v4929 + v4959)
  t123 = (v4967 - v4959)
  t124 = concat(extract<63:8>(v4975), 0x0)
  t125 = (v6635 ^ v6631)
  t126 = (v6637 * v6631)
  t127 = (v6648 >> 0x3c)
  t128 = (v6657 >> 0x20)
  t129 = (v6659 >> (zext<64>(extract<7:0>(v6650)) & 0x3f))
  t130 = (v6675 ^ v6673)
  t131 = (v6679 * v6673)
  t132 = (v6690 >> 0x3c)
  t133 = (v6699 >> 0x20)
  t134 = (v6701 >> (zext<64>(extract<7:0>(v6692)) & 0x3f))
  t135 = (v6666 ^ v6644)
  t136 = (v6715 * v6631)
  t137 = (v6708 ^ v6686)
  t138 = (v6726 * v6673)
  t139 = (v6739 ^ v6737)
  t140 = (v6741 * v6737)
  t141 = (v6752 >> 0x3c)
  t142 = (v6761 >> 0x20)
  t143 = (v6763 >> (zext<64>(extract<7:0>(v6754)) & 0x3f))
  t144 = (v6770 ^ v6748)
  t145 = (v6777 * v6737)
  t146 = (v6784 ^ v6722)
  t147 = (v6797 ^ v6795)
  t148 = (v6799 * v6795)
  t149 = (v6810 >> 0x3c)
  t150 = (v6819 >> 0x20)
  t151 = (v6821 >> (zext<64>(extract<7:0>(v6812)) & 0x3f))
  t152 = (v6835 ^ v6788)
  t153 = (v6828 ^ v6806)
  t154 = (v6844 * v6795)
  t155 = (v6851 ^ v6722)
  t156 = (v6862 ^ v6855)
  t157 = (v6733 ^ v6722)
  t158 = (v6889 + v6871)
  t159 = (v6864 | v6837)
  t160 = concat(0x0, ((v6911 == 1) ? 0x1 : 0x0))
  t161 = (v6917 ^ v6915)
  t162 = (v6919 * v6915)
  t163 = (v6930 >> 0x3c)
  t164 = (v6939 >> 0x20)
  t165 = (v6941 >> (zext<64>(extract<7:0>(v6932)) & 0x3f))
  t166 = (v6948 ^ v6926)
  t167 = (v6955 * v6915)
  t168 = (v6962 ^ v6722)
  t169 = concat(0x0, ((v6981 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6987)
  t171 = (v6891 * v6995)
  t172 = (v7128 - v7102)
  t173 = (v7130 + 0x76f25)
  t174 = (v7146 + v7102)
  t175 = (v7095 - v7150)
  t176 = (v7166 + v7158)
  t177 = (v7180 ^ v7176)
  t178 = (v7182 * v7176)
  t179 = (v7193 >> 0x3c)
  t180 = (v7202 >> 0x20)
  t181 = (v7204 >> (zext<64>(extract<7:0>(v7195)) & 0x3f))
  t182 = (v7220 ^ v7218)
  t183 = (v7224 * v7218)
  t184 = (v7235 >> 0x3c)
  t185 = (v7244 >> 0x20)
  t186 = (v7246 >> (zext<64>(extract<7:0>(v7237)) & 0x3f))
  t187 = (v7211 ^ v7189)
  t188 = (v7260 * v7176)
  t189 = (v7253 ^ v7231)
  t190 = (v7271 * v7218)
  t191 = (v7278 ^ v7267)
  t192 = (v7289 ^ v7282)
  t193 = (v7313 ^ v7311)
  t194 = (v7315 * v7311)
  t195 = (v7326 >> 0x3c)
  t196 = (v7335 >> 0x20)
  t197 = (v7337 >> (zext<64>(extract<7:0>(v7328)) & 0x3f))
  t198 = (v7344 ^ v7322)
  t199 = (v7351 * v7311)
  t200 = (v7358 ^ v7267)
  t201 = (v7369 ^ v7362)
  t202 = (v7393 | v7371)
  t203 = concat(extract<63:8>(v7371), ((v7400 == 1) ? 0x1 : 0x0))
  t204 = (v7406 ^ v7404)
  t205 = (v7410 * v7404)
  t206 = (v7421 >> 0x3c)
  t207 = (v7430 >> 0x20)
  t208 = (v7432 >> (zext<64>(extract<7:0>(v7423)) & 0x3f))
  t209 = (v7439 ^ v7417)
  t210 = (v7446 * v7404)
  t211 = concat(extract<63:8>(v7371), (((v7400 == 1) ? 0x1 : 0x0) & 0x1))
  t212 = (v7453 ^ v7267)
  t213 = (v7471 ^ v7464)
  t214 = concat(0x0, ((v7485 == 1) ? 0x1 : 0x0))
  t215 = (v7504 ^ v7502)
  t216 = (v7506 * v7502)
  t217 = (v7517 >> 0x3c)
  t218 = (v7526 >> 0x20)
  t219 = (v7528 >> (zext<64>(extract<7:0>(v7519)) & 0x3f))
  t220 = zext<?>(v7543)
  t221 = zext<?>(v7546)
  t222 = (v7535 ^ v7513)
  t223 = (v7567 * v7502)
  t224 = (v7574 ^ v7267)
  t225 = (v7604 - v7596)
  t226 = (v7614 + v7606)
  t227 = (v7616 * v7554)
  t228 = (v7825 + v7596)
  t229 = (v8037 - v8029)
  t230 = (v8047 + v8039)
  t231 = (v8057 + v8029)
  t232 = (v8082 - v8061)
  t233 = (v8109 - v8061)
  t234 = (v8111 - v8105)
  t235 = (v8178 - v8061)
  t236 = (v8211 - v8105)
  t237 = (v8277 + v8227)
  t238 = (v8623 - v8061)
  t239 = (v8630 - v8105)
  t240 = (v8646 - v8456)
  t241 = (v8662 + v8654)
  t242 = (v8061 + v3214)
  t243 = (v8672 + v8105)
  t244 = (v8688 + v8456)
  t245 = (v8704 + v8696)
  t246 = (v8757 * v8759)
  t247 = (v8761 - v8750)
  t248 = (v8765 + v8773)
  t249 = (v8773 - v8777)
  t250 = (v8781 + v8765)
  t251 = (v8799 * v3344)
  t252 = (v8789 - v8750)
  t253 = (v8816 + v8801)
  t254 = (v8844 * v8826)
  t255 = (v8791 - v8846)
  t256 = (v8816 - v8846)
  t257 = (v8862 - v8858)
  t258 = (v8878 + v8870)
  t259 = (v9253 + v8870)
  t260 = (v9260 - v9283)
  t261 = (v9285 + v9276)
  t262 = (v8777 + v8750)
  t263 = (v9301 + v8846)
  t264 = (v9309 + v8858)
  t265 = (v9317 + v9283)
  t266 = (v9333 + v9325)
  t267 = (v9335 + v9343)
  t268 = (v9366 | v7371)
  t269 = (v9368 | v7291)
  t270 = concat(0x0, ((v9424 == 0) ? 0x1 : 0x0))
  t271 = concat(0x0, (((v9424 == 0) ? 0x1 : 0x0) & 0x10))
  t272 = concat(0x0, (0x1 & (((v9424 == 0) ? 0x1 : 0x0) & 0x10)))
  t273 = zext<?>(v9493)
  t274 = (v9575 * v9571)
  t275 = (v9581 - v9569)
  t276 = (v9583 + v9591)
  t277 = (v9601 * v9591)
  t278 = (v9621 - v9569)
  t279 = (v9623 + v9603)
  t280 = (v9571 * v9639)
  t281 = (v9641 + v9569)
  t282 = (v9569 * v9639)
  t283 = (v9631 * v9667)
  t284 = (v9613 - v9669)
  t285 = (v9659 + v9669)
  t286 = (v9689 + v9673)
  t287 = (v9673 - v9701)
  t288 = (v9681 + v9701)
  t289 = (v9713 + v9721)
  t290 = concat(extract<63:8>(v9701), 0x0)
  t291 = concat(extract<63:8>(v9776), 0x0)
  t292 = (v9782 * v9780)
  t293 = (v9780 - v9774)
  t294 = (v9784 - v9800)
  t295 = (v9808 * v9667)
  t296 = (v9816 + v9800)
  t297 = -(v9820)
  t298 = (v10003 - v9828)
  t299 = (v10007 - v9995)
  t300 = (v10001 - v9828)
  t301 = (v10027 - v9995)
  t302 = (v10035 - v10023)
  t303 = (v10362 - v9828)
  t304 = (v10377 - v9995)
  t305 = (v9828 + v9995)
  t306 = (v10385 - v10023)
  t307 = (v10393 + v10023)
  t308 = (v10427 + v10435)
  t309 = (v10447 | v7110)
  t310 = (v10479 * v10449)
  t311 = (v10469 + v10481)
  t312 = -(v10485)
  t313 = (v10471 - v10523)
  t314 = -(v10521)
  t315 = (v10590 * v7547)
  t316 = (v10531 - v10600)
  t317 = (v10600 + v10598)
  t318 = -(v10598)
  t319 = (v10857 - v10600)
  t320 = (v10865 - v10614)
  t321 = (v10614 + v10905)
  t322 = (v10895 - v10905)
  t323 = (v10855 + v10909)
  t324 = (v10604 - v10909)
  t325 = (v10961 + v10945)
  t326 = -(v10984)
  t327 = (v10998 + v10984)
  t328 = concat(extract<63:8>(v10984), 0x0)
  t329 = concat(extract<63:8>(v11023), 0x0)
  t330 = (v11029 * v11027)
  t331 = (v11027 - v11021)
  t332 = (v11031 - v11049)
  t333 = (v11057 * v11065)
  t334 = -(v11049)
  t335 = (v11081 - v11067)
  t336 = (v11067 + v11049)
  t337 = -(v11071)
  t338 = (v11089 - v11115)
  t339 = (v11097 + v11115)
  t340 = (v11127 + v11135)
  t341 = concat(extract<63:8>(v11115), 0x0)
  t342 = concat(extract<63:8>(v11160), 0x0)
  t343 = (v11166 * v11164)
  t344 = (v11164 - v11158)
  t345 = (v11168 - v11158)
  t346 = (v11192 * v11065)
  t347 = (v11158 + v11204)
  t348 = -(v11204)
  t349 = (v11237 + v11212)
  t350 = (v11260 * v3344)
  t351 = (v11266 + v8801)
  t352 = (v11300 - v11293)
  t353 = (v11310 + v11302)
  t354 = (v11320 - v11322)
  t355 = (v11334 + v11322)
  t356 = (v11346 - v11338)
  t357 = (v11356 + v11348)
  t358 = (v11358 * v11065)
  t359 = (v11366 + v11338)
  t360 = (v11378 - v11370)
  t361 = (v11388 + v11380)
  t362 = (v11398 + v11370)
  t363 = (v11410 * v11414)
  t364 = (v11420 + v11416)
  t365 = (v11442 + v11434)
  t366 = (v11444 * v11065)
  t367 = (v11456 - v11402)
  t368 = (v11412 * v11472)
  t369 = (v11434 - v11452)
  t370 = (v11472 + v11478)
  t371 = (v11478 - v11494)
  t372 = (v11506 + v11498)
  t373 = (v11531 | v8826)
  t374 = (v11538 * v11312)
  t375 = (v11558 - v11545)
  t376 = (v11574 + v11566)
  t377 = (v11545 + v11293)
  t378 = (v11596 + v11588)
  t379 = (v11598 + v11584)
  t380 = (v11402 + v3214)
  t381 = (v11635 + v11627)
  t382 = (v11637 + v11468)
  t383 = (v11516 - v11518)
  t384 = (v11674 + v11666)
  t385 = (v11666 - v11684)
  t386 = (v11696 + v11688)
  t387 = (v11474 + v3292)
  t388 = (v11718 + v11452)
  t389 = (v11726 + v11494)
  t390 = (v11734 + v11518)
  t391 = (v11742 + v11684)
  t392 = (v11766 + v11758)
  t393 = (v11768 + v8729)
  t394 = (v11940 * v11938)
  t395 = (v11946 >> 0x20)
  t396 = (v11955 >> 0x3c)
  t397 = (v11948 >> (zext<64>(extract<7:0>(v11957)) & 0x3f))
  t398 = (v11964 ^ v11942)
  t399 = (v11971 * v11938)
  t400 = (v11978 ^ v11936)
  t401 = (v11989 * v11982)
  t402 = (v11995 ^ v11936)
  t403 = (v11997 ^ v11991)
  t404 = (v12011 * v11982)
  t405 = (v12017 ^ v12013)
  t406 = (v12026 * v11982)
  t407 = (v12032 - v12028)
  t408 = extract<63:56>(v2048)
  t409 = extract<55:48>(v2048)
  t410 = extract<47:40>(v2048)
  t411 = extract<39:32>(v2048)
  t412 = extract<31:24>(v2048)
  t413 = extract<23:16>(v2048)
  t414 = extract<15:8>(v2048)
  t415 = extract<63:56>(v2050)
  t416 = extract<55:48>(v2050)
  t417 = extract<47:40>(v2050)
  t418 = extract<39:32>(v2050)
  t419 = extract<31:24>(v2050)
  t420 = extract<23:16>(v2050)
  t421 = extract<15:8>(v2050)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2056)
  t437 = extract<55:48>(v2056)
  t438 = extract<47:40>(v2056)
  t439 = extract<39:32>(v2056)
  t440 = extract<31:24>(v2056)
  t441 = extract<23:16>(v2056)
  t442 = extract<15:8>(v2056)
  t443 = extract<63:56>(v2051)
  t444 = extract<55:48>(v2051)
  t445 = extract<47:40>(v2051)
  t446 = extract<39:32>(v2051)
  t447 = extract<31:24>(v2051)
  t448 = extract<23:16>(v2051)
  t449 = extract<15:8>(v2051)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2055)
  t458 = extract<55:48>(v2055)
  t459 = extract<47:40>(v2055)
  t460 = extract<39:32>(v2055)
  t461 = extract<31:24>(v2055)
  t462 = extract<23:16>(v2055)
  t463 = extract<15:8>(v2055)
  t464 = extract<63:56>(v2057)
  t465 = extract<55:48>(v2057)
  t466 = extract<47:40>(v2057)
  t467 = extract<39:32>(v2057)
  t468 = extract<31:24>(v2057)
  t469 = extract<23:16>(v2057)
  t470 = extract<15:8>(v2057)
  t471 = extract<63:56>(v2403)
  t472 = extract<55:48>(v2403)
  t473 = extract<47:40>(v2403)
  t474 = extract<39:32>(v2403)
  t475 = extract<31:24>(v2403)
  t476 = extract<23:16>(v2403)
  t477 = extract<15:8>(v2403)
  t478 = extract<63:56>(v2059)
  t479 = extract<55:48>(v2059)
  t480 = extract<47:40>(v2059)
  t481 = extract<39:32>(v2059)
  t482 = extract<31:24>(v2059)
  t483 = extract<23:16>(v2059)
  t484 = extract<15:8>(v2059)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<31:0>(v2792)
  t493 = (v2796 & 0x3ffffff)
  t494 = extract<31:0>((0x116c + v2792))
  t495 = (v2809 & 0x3ffffff)
  t496 = extract<31:0>(v2824)
  t497 = (v2831 & 0x3ffffff)
  t498 = (v2812 - v2799)
  t499 = extract<31:24>(v2799)
  t500 = extract<23:16>(v2799)
  t501 = extract<15:8>(v2799)
  t502 = (v2861 + zext<?>(v2846))
  t503 = (v2866 & 0x3ffffff)
  t504 = extract<63:56>(v2822)
  t505 = extract<55:48>(v2822)
  t506 = extract<47:40>(v2822)
  t507 = extract<39:32>(v2822)
  t508 = extract<31:24>(v2822)
  t509 = extract<23:16>(v2822)
  t510 = extract<15:8>(v2822)
  t511 = (v2877 - v2834)
  t512 = extract<31:0>(v2914)
  t513 = extract<63:56>(v2914)
  t514 = extract<55:48>(v2914)
  t515 = extract<47:40>(v2914)
  t516 = extract<39:32>(v2914)
  t517 = extract<31:24>(v2914)
  t518 = extract<23:16>(v2914)
  t519 = extract<15:8>(v2914)
  t520 = (extract<15:0>(v2914) + zext<?>(v2923))
  t521 = zext<?>(v2968)
  t522 = extract<31:0>((0x1120 + v2901))
  t523 = (v3107 & 0x3ffffff)
  t524 = (v3112 - v2799)
  t525 = extract<31:0>(v2864)
  t526 = extract<63:56>(v2864)
  t527 = extract<55:48>(v2864)
  t528 = extract<47:40>(v2864)
  t529 = extract<39:32>(v2864)
  t530 = extract<31:24>(v2864)
  t531 = extract<23:16>(v2864)
  t532 = extract<15:8>(v2864)
  t533 = (v3128 + zext<?>(v3122))
  t534 = (v3144 & 0x3ffffff)
  t535 = (v3169 - v2834)
  t536 = extract<31:24>(v2834)
  t537 = extract<23:16>(v2834)
  t538 = extract<15:8>(v2834)
  t539 = extract<31:0>(v2934)
  t540 = extract<63:56>(v3227)
  t541 = extract<55:48>(v3227)
  t542 = extract<47:40>(v3227)
  t543 = extract<39:32>(v3227)
  t544 = extract<31:24>(v3227)
  t545 = extract<23:16>(v3227)
  t546 = extract<15:8>(v3227)
  t547 = extract<63:56>(v3253)
  t548 = extract<55:48>(v3253)
  t549 = extract<47:40>(v3253)
  t550 = extract<39:32>(v3253)
  t551 = extract<31:24>(v3253)
  t552 = extract<23:16>(v3253)
  t553 = extract<15:8>(v3253)
  t554 = extract<63:56>(v3266)
  t555 = extract<55:48>(v3266)
  t556 = extract<47:40>(v3266)
  t557 = extract<39:32>(v3266)
  t558 = extract<31:24>(v3266)
  t559 = extract<23:16>(v3266)
  t560 = extract<15:8>(v3266)
  t561 = extract<63:56>(v3318)
  t562 = extract<55:48>(v3318)
  t563 = extract<47:40>(v3318)
  t564 = extract<39:32>(v3318)
  t565 = extract<31:24>(v3318)
  t566 = extract<23:16>(v3318)
  t567 = extract<15:8>(v3318)
  t568 = extract<63:56>(v3331)
  t569 = extract<55:48>(v3331)
  t570 = extract<47:40>(v3331)
  t571 = extract<39:32>(v3331)
  t572 = extract<31:24>(v3331)
  t573 = extract<23:16>(v3331)
  t574 = extract<15:8>(v3331)
  t575 = extract<63:56>(v3344)
  t576 = extract<55:48>(v3344)
  t577 = extract<47:40>(v3344)
  t578 = extract<39:32>(v3344)
  t579 = extract<31:24>(v3344)
  t580 = extract<23:16>(v3344)
  t581 = extract<15:8>(v3344)
  t582 = extract<63:56>(v3357)
  t583 = extract<55:48>(v3357)
  t584 = extract<47:40>(v3357)
  t585 = extract<39:32>(v3357)
  t586 = extract<31:24>(v3357)
  t587 = extract<23:16>(v3357)
  t588 = extract<15:8>(v3357)
  t589 = (extract<15:0>(v2934) + zext<?>(v3179))
  t590 = zext<?>(v3372)
  t591 = (extract<31:0>(v3787) + 0x1a)
  t592 = (v3789 & 0x3ffffff)
  t593 = (v3800 - v2799)
  t594 = extract<31:0>(v3131)
  t595 = (v3818 + zext<?>(v3812))
  t596 = (v3821 & 0x3ffffff)
  t597 = (v3846 - v2834)
  t598 = extract<31:0>(v3862)
  t599 = (extract<15:0>(v3862) + zext<?>(v3856))
  t600 = zext<?>(v3875)
  t601 = extract<31:0>((0x12 + v4269))
  t602 = (v4271 & 0x3ffffff)
  t603 = (v4276 - v2799)
  t604 = extract<31:0>(v4292)
  t605 = (v4294 + zext<?>(v4286))
  t606 = (v4297 & 0x3ffffff)
  t607 = (v4322 - v2834)
  t608 = extract<31:0>(v4338)
  t609 = (extract<15:0>(v4338) + zext<?>(v4332))
  t610 = zext<?>(v4364)
  t611 = extract<31:0>((0x10 + v4269))
  t612 = (v4481 & 0x3ffffff)
  t613 = (v4486 - 0x10)
  t614 = extract<31:0>((v4509 + v4292))
  t615 = (v4511 & 0x3ffffff)
  t616 = (extract<31:0>(v4544) & extract<31:0>(v4509))
  t617 = (v4546 + extract<31:0>(v4338))
  t618 = extract<31:0>((0x11 + v4269))
  t619 = (v4622 & 0x3ffffff)
  t620 = (v4627 - v2799)
  t621 = (v4643 + zext<?>(v4637))
  t622 = (v4648 & 0x3ffffff)
  t623 = (v4673 - v2834)
  t624 = extract<31:0>(v4697)
  t625 = (extract<15:0>(v4697) + zext<?>(v4683))
  t626 = zext<?>(v4712)
  t627 = extract<31:0>((v4269 + v4739))
  t628 = (v4741 & 0x3ffffff)
  t629 = (v4746 - 0x1014)
  t630 = (extract<31:0>(v4646) + extract<31:0>(v4813))
  t631 = (v4815 & 0x3ffffff)
  t632 = extract<63:56>(v4865)
  t633 = extract<55:48>(v4865)
  t634 = extract<47:40>(v4865)
  t635 = extract<39:32>(v4865)
  t636 = extract<31:24>(v4865)
  t637 = extract<23:16>(v4865)
  t638 = extract<15:8>(v4865)
  t639 = (extract<31:0>(v4854) & extract<31:0>(v4813))
  t640 = (v4896 + extract<31:0>(v4697))
  t641 = extract<63:56>(v6871)
  t642 = extract<55:48>(v6871)
  t643 = extract<47:40>(v6871)
  t644 = extract<39:32>(v6871)
  t645 = extract<31:24>(v6871)
  t646 = extract<23:16>(v6871)
  t647 = extract<15:8>(v6871)
  t648 = (v6966 - v6973)
  t649 = (extract<31:0>(v6985) & extract<31:0>(v6913))
  t650 = extract<63:56>(v6988)
  t651 = extract<55:48>(v6988)
  t652 = extract<47:40>(v6988)
  t653 = extract<39:32>(v6988)
  t654 = extract<31:24>(v6987)
  t655 = extract<23:16>(v6987)
  t656 = extract<15:8>(v6987)
  t657 = extract<63:56>(v7291)
  t658 = extract<55:48>(v7291)
  t659 = extract<47:40>(v7291)
  t660 = extract<39:32>(v7291)
  t661 = extract<31:24>(v7291)
  t662 = extract<23:16>(v7291)
  t663 = extract<15:8>(v7291)
  t664 = extract<63:56>(v7371)
  t665 = extract<55:48>(v7371)
  t666 = extract<47:40>(v7371)
  t667 = extract<39:32>(v7371)
  t668 = extract<31:24>(v7371)
  t669 = extract<23:16>(v7371)
  t670 = extract<15:8>(v7371)
  t671 = extract<63:56>(v7480)
  t672 = extract<55:48>(v7480)
  t673 = extract<47:40>(v7480)
  t674 = extract<39:32>(v7480)
  t675 = extract<31:24>(v7480)
  t676 = extract<23:16>(v7480)
  t677 = extract<15:8>(v7480)
  t678 = (((v7400 == 1) ? 0x1 : 0x0) & 0x1)
  t679 = zext<?>(v7542)
  t680 = (extract<31:0>(v7500) & v7543)
  t681 = extract<63:56>(v7547)
  t682 = extract<55:48>(v7547)
  t683 = extract<47:40>(v7547)
  t684 = extract<39:32>(v7547)
  t685 = extract<31:24>(v7546)
  t686 = extract<23:16>(v7546)
  t687 = extract<15:8>(v7546)
  t688 = extract<63:56>(v7578)
  t689 = extract<55:48>(v7578)
  t690 = extract<47:40>(v7578)
  t691 = extract<39:32>(v7578)
  t692 = extract<31:24>(v7578)
  t693 = extract<23:16>(v7578)
  t694 = extract<15:8>(v7578)
  t695 = extract<63:56>(v8729)
  t696 = extract<55:48>(v8729)
  t697 = extract<47:40>(v8729)
  t698 = extract<39:32>(v8729)
  t699 = extract<31:24>(v8729)
  t700 = extract<23:16>(v8729)
  t701 = extract<15:8>(v8729)
  t702 = extract<63:56>(v8801)
  t703 = extract<55:48>(v8801)
  t704 = extract<47:40>(v8801)
  t705 = extract<39:32>(v8801)
  t706 = extract<31:24>(v8801)
  t707 = extract<23:16>(v8801)
  t708 = extract<15:8>(v8801)
  t709 = extract<63:56>(v8826)
  t710 = extract<55:48>(v8826)
  t711 = extract<47:40>(v8826)
  t712 = extract<39:32>(v8826)
  t713 = extract<63:56>(v8888)
  t714 = extract<55:48>(v8888)
  t715 = extract<47:40>(v8888)
  t716 = extract<39:32>(v8888)
  t717 = extract<31:24>(v8888)
  t718 = extract<23:16>(v8888)
  t719 = extract<15:8>(v8888)
  t720 = extract<63:56>(v9347)
  t721 = extract<55:48>(v9347)
  t722 = extract<47:40>(v9347)
  t723 = extract<39:32>(v9347)
  t724 = extract<31:24>(v9347)
  t725 = extract<23:16>(v9347)
  t726 = extract<15:8>(v9347)
  t727 = (0x1 & (((v9424 == 0) ? 0x1 : 0x0) & 0x10))
  t728 = zext<?>(v9492)
  t729 = extract<63:56>(v10449)
  t730 = extract<55:48>(v10449)
  t731 = extract<47:40>(v10449)
  t732 = extract<39:32>(v10449)
  t733 = extract<31:24>(v10449)
  t734 = extract<23:16>(v10449)
  t735 = extract<15:8>(v10449)
  t736 = extract<63:56>(v10730)
  t737 = extract<55:48>(v10730)
  t738 = extract<47:40>(v10730)
  t739 = extract<39:32>(v10730)
  t740 = extract<31:24>(v10730)
  t741 = extract<23:16>(v10730)
  t742 = extract<15:8>(v10730)
  t743 = extract<63:56>(v10743)
  t744 = extract<55:48>(v10743)
  t745 = extract<47:40>(v10743)
  t746 = extract<39:32>(v10743)
  t747 = extract<31:24>(v10743)
  t748 = extract<23:16>(v10743)
  t749 = extract<15:8>(v10743)
  t750 = extract<63:56>(v9725)
  t751 = extract<55:48>(v9725)
  t752 = extract<47:40>(v9725)
  t753 = extract<39:32>(v9725)
  t754 = extract<31:24>(v9725)
  t755 = extract<23:16>(v9725)
  t756 = extract<15:8>(v9725)
  t757 = extract<63:56>(v10439)
  t758 = extract<55:48>(v10439)
  t759 = extract<47:40>(v10439)
  t760 = extract<39:32>(v10439)
  t761 = extract<31:24>(v10439)
  t762 = extract<23:16>(v10439)
  t763 = extract<15:8>(v10439)
  t764 = extract<63:56>(v10965)
  t765 = extract<55:48>(v10965)
  t766 = extract<47:40>(v10965)
  t767 = extract<39:32>(v10965)
  t768 = extract<31:24>(v10965)
  t769 = extract<23:16>(v10965)
  t770 = extract<15:8>(v10965)
  t771 = extract<63:56>(v11002)
  t772 = extract<55:48>(v11002)
  t773 = extract<47:40>(v11002)
  t774 = extract<39:32>(v11002)
  t775 = extract<31:24>(v11002)
  t776 = extract<23:16>(v11002)
  t777 = extract<15:8>(v11002)
  t778 = extract<63:56>(v11139)
  t779 = extract<55:48>(v11139)
  t780 = extract<47:40>(v11139)
  t781 = extract<39:32>(v11139)
  t782 = extract<31:24>(v11139)
  t783 = extract<23:16>(v11139)
  t784 = extract<15:8>(v11139)
  t785 = extract<63:56>(v11241)
  t786 = extract<55:48>(v11241)
  t787 = extract<47:40>(v11241)
  t788 = extract<39:32>(v11241)
  t789 = extract<31:24>(v11241)
  t790 = extract<23:16>(v11241)
  t791 = extract<15:8>(v11241)
  t792 = extract<63:56>(v11270)
  t793 = extract<55:48>(v11270)
  t794 = extract<47:40>(v11270)
  t795 = extract<39:32>(v11270)
  t796 = extract<31:24>(v11270)
  t797 = extract<23:16>(v11270)
  t798 = extract<15:8>(v11270)
  t799 = extract<63:56>(v11606)
  t800 = extract<55:48>(v11606)
  t801 = extract<47:40>(v11606)
  t802 = extract<39:32>(v11606)
  t803 = extract<31:24>(v11606)
  t804 = extract<23:16>(v11606)
  t805 = extract<15:8>(v11606)
  t806 = extract<63:56>(v11645)
  t807 = extract<55:48>(v11645)
  t808 = extract<47:40>(v11645)
  t809 = extract<39:32>(v11645)
  t810 = extract<31:24>(v11645)
  t811 = extract<23:16>(v11645)
  t812 = extract<15:8>(v11645)
  t813 = extract<63:56>(v11832)
  t814 = extract<55:48>(v11832)
  t815 = extract<47:40>(v11832)
  t816 = extract<39:32>(v11832)
  t817 = extract<31:24>(v11832)
  t818 = extract<23:16>(v11832)
  t819 = extract<15:8>(v11832)
  t820 = extract<63:56>(v11864)
  t821 = extract<55:48>(v11864)
  t822 = extract<47:40>(v11864)
  t823 = extract<39:32>(v11864)
  t824 = extract<31:24>(v11864)
  t825 = extract<23:16>(v11864)
  t826 = extract<15:8>(v11864)
  t827 = extract<63:56>(v11862)
  t828 = extract<55:48>(v11862)
  t829 = extract<47:40>(v11862)
  t830 = extract<39:32>(v11862)
  t831 = extract<31:24>(v11862)
  t832 = extract<23:16>(v11862)
  t833 = extract<15:8>(v11862)
  t834 = extract<7:0>(v12028)
  t835 = (0x2 * extract<7:0>(v12028))
  t836 = (0x3 * extract<7:0>(v12028))
  t837 = (0x4 * extract<7:0>(v12028))
  t838 = (0x5 * extract<7:0>(v12028))
  t839 = (0x6 * extract<7:0>(v12028))
  t840 = (0x7 * extract<7:0>(v12028))
  t841 = (0x8 * extract<7:0>(v12028))
  t842 = (0x9 * extract<7:0>(v12028))
  t843 = (0xa * extract<7:0>(v12028))
  t844 = (0xb * extract<7:0>(v12028))
  t845 = (0xc * extract<7:0>(v12028))
  t846 = (0xd * extract<7:0>(v12028))
  t847 = (0xe * extract<7:0>(v12028))
  t848 = (0xf * extract<7:0>(v12028))
  t849 = (0x10 * extract<7:0>(v12028))
  t850 = (0x11 * extract<7:0>(v12028))
  t851 = (0x12 * extract<7:0>(v12028))
  t852 = (0x13 * extract<7:0>(v12028))
  t853 = (0x14 * extract<7:0>(v12028))
  t854 = (0x15 * extract<7:0>(v12028))
  t855 = (0x16 * extract<7:0>(v12028))
  t856 = (0x17 * extract<7:0>(v12028))
  t857 = (0x18 * extract<7:0>(v12028))
  t858 = (0x19 * extract<7:0>(v12028))
  t859 = (0x1a * extract<7:0>(v12028))
  t860 = (0x1b * extract<7:0>(v12028))
  t861 = (0x1c * extract<7:0>(v12028))
  t862 = (0x1d * extract<7:0>(v12028))
  t863 = (0x1e * extract<7:0>(v12028))
  t864 = (0x1f * extract<7:0>(v12028))
  t865 = (0x20 * extract<7:0>(v12028))
  t866 = (0x21 * extract<7:0>(v12028))
  t867 = (0x22 * extract<7:0>(v12028))
  t868 = (0x23 * extract<7:0>(v12028))
  t869 = (0x24 * extract<7:0>(v12028))
  t870 = (0x25 * extract<7:0>(v12028))
  t871 = (0x26 * extract<7:0>(v12028))
  t872 = (0x27 * extract<7:0>(v12028))
  t873 = (0x28 * extract<7:0>(v12028))
  t874 = (0x29 * extract<7:0>(v12028))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bcf16c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ed3c90: mov rbp, rsp
    rbp = v2770;

    // 0x141ed3c9a: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141ed3ca7: mov ecx, eax
    rcx = t1;

    // 0x141ed3ca9: and ecx, edi
    rcx = t2;

    // 0x141ed3cab: mov r8d, ecx
    r8 = t2;

    // 0x141ed3cae: lea ecx, [rax + 0x116c]
    rcx = t3;

    // 0x141ed3cb4: and ecx, edi
    rcx = t4;

    // 0x141ed3cb6: mov rdx, rax
    rdx = v2792;

    // 0x141ed3cb9: mov rsi, rax
    rsi = v2792;

    // 0x141ed3cbc: shr rdx, 0x1a
    rdx = t5;

    // 0x141ed3cc0: mov eax, edx
    rax = t6;

    // 0x141ed3cc2: and eax, edi
    rax = t7;

    // 0x141ed3cc4: mov ebx, eax
    rbx = t7;

    // 0x141ed3cc9: mov r15d, r8d
    r15 = t2;

    // 0x141ed3cd0: mov eax, edx
    rax = t8;

    // 0x141ed3cd2: mov r8, rdx
    r8 = v2824;

    // 0x141ed3cd5: adc eax, 0
    rax = t9;

    // 0x141ed3cd8: mov edx, eax
    rdx = t9;

    // 0x141ed3cda: and edx, edi
    rdx = t10;

    // 0x141ed3cdc: shl rax, 0x1a
    rax = t11;

    // 0x141ed3ce0: or rcx, rax
    rcx = t12;

    // 0x141ed3ce3: mov rdi, rsi
    rdi = v2822;

    // 0x141ed3ce6: mov r9, rsi
    r9 = v2822;

    // 0x141ed3cf0: shr rdi, 0x34
    rdi = t13;

    // 0x141ed3cf6: mov r14d, ebx
    r14 = t7;

    // 0x141ed3cf9: mov eax, edi
    rax = t14;

    // 0x141ed3cfb: mov r10, rdi
    r10 = v2914;

    // 0x141ed3d02: adc ax, 0
    rax = t15;

    // 0x141ed3d06: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141ed3d12: movzx eax, ax
    rax = t16;

    // 0x141ed3d15: shl rax, 0x34
    rax = t17;

    // 0x141ed3d23: and rcx, r11
    rcx = t18;

    // 0x141ed3d26: or rcx, rax
    rcx = t19;

    // 0x141ed3d3b: mov rsi, rdx
    rsi = v3012;

    // 0x141ed3d75: sub rdx, rcx
    rdx = t20;

    // 0x141ed3d7f: imul rdx, rax
    rdx = v3082;

    // 0x141ed3d83: lea eax, [r9 + 0x1120]
    rax = t21;

    // 0x141ed3d8f: and eax, edi
    rax = t22;

    // 0x141ed3d94: mov esi, r8d
    rsi = t23;

    // 0x141ed3d97: mov r15, r8
    r15 = v2864;

    // 0x141ed3d9e: adc esi, 0
    rsi = t24;

    // 0x141ed3da1: mov ebx, esi
    rbx = t24;

    // 0x141ed3da3: shl rsi, 0x1a
    rsi = t25;

    // 0x141ed3da7: or rax, rsi
    rax = t26;

    // 0x141ed3daa: and ebx, edi
    rbx = t27;

    // 0x141ed3db3: mov esi, r10d
    rsi = t28;

    // 0x141ed3db6: adc si, 0
    rsi = t29;

    // 0x141ed3dc1: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x141ed3dcc: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x141ed3dde: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141ed3dea: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141ed3df9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141ed3e05: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141ed3e14: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141ed3e23: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x141ed3e32: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141ed3e41: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141ed3e50: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141ed3e64: movzx ecx, si
    rcx = t30;

    // 0x141ed3e67: shl rcx, 0x34
    rcx = t31;

    // 0x141ed3e6b: and rax, r11
    rax = t32;

    // 0x141ed3e75: sub rax, r8
    rax = t33;

    // 0x141ed3e78: add rax, rcx
    rax = t34;

    // 0x141ed3e85: mov rsi, r9
    rsi = v3370;

    // 0x141ed3e88: mov r11, r9
    r11 = v3370;

    // 0x141ed3e8b: xor rsi, rdx
    rsi = v3408;

    // 0x141ed3e92: mov rcx, rsi
    rcx = v3421;

    // 0x141ed3e99: mov r9, rsi
    r9 = v3421;

    // 0x141ed3eb0: mov r10, r11
    r10 = v3412;

    // 0x141ed3eb3: xor r10, rsi
    r10 = v3457;

    // 0x141ed3eba: mov rcx, r10
    rcx = v3468;

    // 0x141ed3ec1: mov rdi, r10
    rdi = v3468;

    // 0x141ed3ef5: mov r10, r11
    r10 = v3412;

    // 0x141ed3ef8: mov rbx, r11
    rbx = v3412;

    // 0x141ed3f02: xor r10, r9
    r10 = v3537;

    // 0x141ed3f09: mov rcx, r10
    rcx = v3561;

    // 0x141ed3f10: mov r11, r10
    r11 = v3561;

    // 0x141ed3f3c: mov r13, r9
    r13 = v3636;

    // 0x141ed3f51: mov r10, rbx
    r10 = v3541;

    // 0x141ed3f54: xor r10, r9
    r10 = v3646;

    // 0x141ed3f5b: mov rcx, r10
    rcx = v3657;

    // 0x141ed3f62: mov r11, r10
    r11 = v3657;

    // 0x141ed3f9e: imul r9, rax
    r9 = v3400;

    // 0x141ed3fa9: sub r10, r9
    r10 = t35;

    // 0x141ed3fac: add r9, r8
    r9 = t36;

    // 0x141ed3faf: mov rbx, r8
    rbx = v3390;

    // 0x141ed3fb2: imul r10, qword ptr [rbp - 0x10]
    r10 = v3765;

    // 0x141ed3fb7: mov rax, qword ptr [rbp - 0x98]
    rax = v2822;

    // 0x141ed3fbe: add eax, 0x1a
    rax = t37;

    // 0x141ed3fc6: and eax, edi
    rax = t38;

    // 0x141ed3fc8: mov r8d, dword ptr [rbp - 0x30]
    r8 = t2;

    // 0x141ed3fcf: mov edx, r15d
    rdx = t39;

    // 0x141ed3fd2: adc edx, 0
    rdx = t40;

    // 0x141ed3fd5: mov r11d, edx
    r11 = t40;

    // 0x141ed3fd8: shl rdx, 0x1a
    rdx = t41;

    // 0x141ed3fdc: or rax, rdx
    rax = t42;

    // 0x141ed3fdf: and r11d, edi
    r11 = t43;

    // 0x141ed3fe5: mov r14, qword ptr [rbp - 0x20]
    r14 = v2914;

    // 0x141ed3fe9: mov edx, r14d
    rdx = t44;

    // 0x141ed3fec: adc dx, 0
    rdx = t45;

    // 0x141ed3ff0: movzx edx, dx
    rdx = t46;

    // 0x141ed3ff3: shl rdx, 0x34
    rdx = t47;

    // 0x141ed4001: and rax, rdi
    rax = t48;

    // 0x141ed4004: or rax, rdx
    rax = t49;

    // 0x141ed4007: mov rdi, rbx
    rdi = v3781;

    // 0x141ed400a: sub rdi, rax
    rdi = t50;

    // 0x141ed400d: or rcx, rsi
    rcx = v3528;

    // 0x141ed4025: mov rsi, rdx
    rsi = v3919;

    // 0x141ed4028: xor rsi, r10
    rsi = v3927;

    // 0x141ed402f: mov rcx, rsi
    rcx = v3938;

    // 0x141ed4036: mov r9, rsi
    r9 = v3938;

    // 0x141ed404d: mov r13, rdx
    r13 = v3919;

    // 0x141ed4050: xor r13, r11
    r13 = v3974;

    // 0x141ed4057: mov rcx, r13
    rcx = v3985;

    // 0x141ed405e: mov rsi, r13
    rsi = v3985;

    // 0x141ed4080: mov r11, rdx
    r11 = v3919;

    // 0x141ed4087: xor r11, r10
    r11 = v4036;

    // 0x141ed408e: mov rcx, r11
    rcx = v4058;

    // 0x141ed4095: mov r13, r11
    r13 = v4058;

    // 0x141ed40c9: or r11, rcx
    r11 = v4089;

    // 0x141ed40da: xor rdx, r11
    rdx = v4146;

    // 0x141ed40e1: mov rcx, rdx
    rcx = v4155;

    // 0x141ed40e8: mov r13, rdx
    r13 = v4155;

    // 0x141ed4114: or rcx, rsi
    rcx = v4221;

    // 0x141ed4117: imul rdi, rcx
    rdi = v3904;

    // 0x141ed411f: mov rsi, r15
    rsi = v4241;

    // 0x141ed4122: sub rsi, rax
    rsi = t51;

    // 0x141ed4125: lea r9, [rdi + rax]
    r9 = t52;

    // 0x141ed4129: sub rsi, rdi
    rsi = t53;

    // 0x141ed412c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3090;

    // 0x141ed4130: imul rsi, r11
    rsi = v4255;

    // 0x141ed4134: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2822;

    // 0x141ed413b: lea eax, [rbx + 0x12]
    rax = t54;

    // 0x141ed4143: and eax, edi
    rax = t55;

    // 0x141ed4148: mov r8, qword ptr [rbp - 0x60]
    r8 = v2864;

    // 0x141ed414c: mov edx, r8d
    rdx = t56;

    // 0x141ed414f: adc edx, 0
    rdx = t57;

    // 0x141ed4152: mov r10d, edx
    r10 = t57;

    // 0x141ed4155: shl rdx, 0x1a
    rdx = t58;

    // 0x141ed4159: or rax, rdx
    rax = t59;

    // 0x141ed415c: and r10d, edi
    r10 = t60;

    // 0x141ed4163: mov rdi, r14
    rdi = v3862;

    // 0x141ed4166: mov edx, edi
    rdx = t61;

    // 0x141ed4168: adc dx, 0
    rdx = t62;

    // 0x141ed4178: movzx edx, dx
    rdx = t63;

    // 0x141ed417b: shl rdx, 0x34
    rdx = t64;

    // 0x141ed4189: and rax, r12
    rax = t65;

    // 0x141ed418c: or rax, rdx
    rax = t66;

    // 0x141ed41b6: mov r10, r12
    r10 = v4441;

    // 0x141ed41b9: sub r10, rax
    r10 = t67;

    // 0x141ed41bc: imul r10, r13
    r10 = v4445;

    // 0x141ed41c0: mov r14, r15
    r14 = v4241;

    // 0x141ed41c3: sub r14, rax
    r14 = t68;

    // 0x141ed41c6: sub r14, r10
    r14 = t69;

    // 0x141ed41c9: imul r14, r11
    r14 = v4467;

    // 0x141ed41cd: mov rsi, r11
    rsi = v4263;

    // 0x141ed41d0: lea r9d, [rbx + 0x10]
    r9 = t70;

    // 0x141ed41d9: and r9d, ecx
    r9 = t71;

    // 0x141ed41e2: setb cl
    rcx = t72;

    // 0x141ed41e5: lea edx, [rcx + r8]
    rdx = t73;

    // 0x141ed41e9: mov r11, rdx
    r11 = v4512;

    // 0x141ed41ec: shl r11, 0x1a
    r11 = t74;

    // 0x141ed41f0: or r9, r11
    r9 = t75;

    // 0x141ed41fc: sete r11b
    r11 = t76;

    // 0x141ed4200: and r11d, ecx
    r11 = t77;

    // 0x141ed4203: add r11d, edi
    r11 = t78;

    // 0x141ed4206: shl r11, 0x34
    r11 = t79;

    // 0x141ed4214: and r9, rcx
    r9 = t80;

    // 0x141ed4217: or r9, r11
    r9 = t81;

    // 0x141ed421a: mov rdx, r12
    rdx = v4441;

    // 0x141ed421d: sub rdx, r9
    rdx = t82;

    // 0x141ed4220: imul rdx, r13
    rdx = v4588;

    // 0x141ed4224: mov r11, r15
    r11 = v4241;

    // 0x141ed4227: sub r11, r9
    r11 = t83;

    // 0x141ed422a: sub r11, rdx
    r11 = t84;

    // 0x141ed422d: imul r11, rsi
    r11 = v4610;

    // 0x141ed4231: lea ecx, [rbx + 0x11]
    rcx = t85;

    // 0x141ed4239: and ecx, esi
    rcx = t86;

    // 0x141ed423e: mov r15d, r8d
    r15 = t87;

    // 0x141ed4241: mov rdi, r8
    rdi = v4292;

    // 0x141ed4244: adc r15d, 0
    r15 = t88;

    // 0x141ed4248: mov r12d, r15d
    r12 = t88;

    // 0x141ed424b: shl r15, 0x1a
    r15 = t89;

    // 0x141ed424f: or rcx, r15
    rcx = t90;

    // 0x141ed4252: and r12d, esi
    r12 = t91;

    // 0x141ed4259: lea rax, [r10 + rax]
    rax = t92;

    // 0x141ed425d: mov al, byte ptr [r14 + rax]
    rax = t93;

    // 0x141ed4264: mov r15, qword ptr [rbp - 0x20]
    r15 = v2914;

    // 0x141ed4268: mov eax, r15d
    rax = t94;

    // 0x141ed426b: adc ax, 0
    rax = t95;

    // 0x141ed426f: lea r8, [rdx + r9]
    r8 = t96;

    // 0x141ed4273: movzx eax, ax
    rax = t97;

    // 0x141ed4276: shl rax, 0x34
    rax = t98;

    // 0x141ed4284: and rcx, rdx
    rcx = t99;

    // 0x141ed4287: or rcx, rax
    rcx = t100;

    // 0x141ed428f: lea eax, [rbx + rsi]
    rax = t101;

    // 0x141ed4297: and eax, edx
    rax = t102;

    // 0x141ed42a0: mov r9, r12
    r9 = v4754;

    // 0x141ed42a3: sub r9, rcx
    r9 = t103;

    // 0x141ed42a6: mov rdx, r13
    rdx = v4434;

    // 0x141ed42a9: imul r9, r13
    r9 = v4758;

    // 0x141ed42b1: mov r10, r13
    r10 = v4772;

    // 0x141ed42b4: sub r10, rcx
    r10 = t104;

    // 0x141ed42b7: sub r10, r9
    r10 = t105;

    // 0x141ed42ba: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3090;

    // 0x141ed42be: imul r10, rbx
    r10 = v4784;

    // 0x141ed42c7: setb r14b
    r14 = t106;

    // 0x141ed42cb: add edi, r14d
    rdi = t107;

    // 0x141ed42ce: mov rsi, rdi
    rsi = v4816;

    // 0x141ed42d1: shl rsi, 0x1a
    rsi = t108;

    // 0x141ed42d5: or rax, rsi
    rax = t109;

    // 0x141ed42e0: sete sil
    rsi = t110;

    // 0x141ed42f1: imul rdi, qword ptr [rbp - 0x100]
    rdi = t111;

    // 0x141ed42f9: mov dil, byte ptr [r11 + r8]
    rdi = t112;

    // 0x141ed4304: add rcx, r9
    rcx = t113;

    // 0x141ed4307: mov cl, byte ptr [r10 + rcx]
    rcx = t114;

    // 0x141ed430e: and esi, r14d
    rsi = t115;

    // 0x141ed4311: add esi, r15d
    rsi = t116;

    // 0x141ed431e: and rax, rcx
    rax = t117;

    // 0x141ed4321: shl rsi, 0x34
    rsi = t118;

    // 0x141ed4325: or rax, rsi
    rax = t119;

    // 0x141ed4328: mov rcx, r12
    rcx = v4754;

    // 0x141ed432b: sub rcx, rax
    rcx = t120;

    // 0x141ed432e: mov rsi, rdx
    rsi = v4766;

    // 0x141ed4335: imul rcx, rdx
    rcx = v4938;

    // 0x141ed4339: mov r8, r13
    r8 = v4772;

    // 0x141ed433c: mov rdx, r13
    rdx = v4772;

    // 0x141ed433f: sub rdx, rax
    rdx = t121;

    // 0x141ed4342: add rax, rcx
    rax = t122;

    // 0x141ed4345: sub rdx, rcx
    rdx = t123;

    // 0x141ed4348: imul rdx, rbx
    rdx = v4983;

    // 0x141ed434c: mov al, byte ptr [rdx + rax]
    rax = t124;

    // 0x141ed4360: mov r13, r12
    r13 = v4754;

    // 0x141ed4363: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3279;

    // 0x141ed437b: imul rdx, rsi
    rdx = v5032;

    // 0x141ed4388: imul rcx, rbx
    rcx = v5054;

    // 0x141ed439f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4351;

    // 0x141ed43af: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3305;

    // 0x141ed43bc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3240;

    // 0x141ed43c0: mov rdx, rcx
    rdx = v5112;

    // 0x141ed43fb: mov r15, rax
    r15 = v5198;

    // 0x141ed4406: mov r10, rsi
    r10 = v5101;

    // 0x141ed4412: mov rax, rcx
    rax = v5112;

    // 0x141ed446a: or rdi, r14
    rdi = v5381;

    // 0x141ed44d2: mov r14, rcx
    r14 = v5556;

    // 0x141ed44f0: add rdi, rsi
    rdi = v5600;

    // 0x141ed44f3: mov r9, qword ptr [rbp - 0x18]
    r9 = v3279;

    // 0x141ed450b: mov r12, qword ptr [rbp - 0x80]
    r12 = v2955;

    // 0x141ed4515: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3240;

    // 0x141ed452c: mov r8, rcx
    r8 = v5656;

    // 0x141ed452f: mov r11, rcx
    r11 = v5656;

    // 0x141ed4532: xor r8, rdx
    r8 = v5663;

    // 0x141ed4539: mov rcx, r8
    rcx = v5676;

    // 0x141ed4540: mov r10, r8
    r10 = v5676;

    // 0x141ed4568: mov rdx, r11
    rdx = v5667;

    // 0x141ed456b: xor rdx, rax
    rdx = v5726;

    // 0x141ed4572: mov rcx, rdx
    rcx = v5737;

    // 0x141ed4579: mov rsi, rdx
    rsi = v5737;

    // 0x141ed45a4: mov r10, r11
    r10 = v5667;

    // 0x141ed45a7: mov r8, r11
    r8 = v5667;

    // 0x141ed45b1: xor r10, rax
    r10 = v5793;

    // 0x141ed45b8: mov rcx, r10
    rcx = v5817;

    // 0x141ed45bf: mov r11, r10
    r11 = v5817;

    // 0x141ed45f1: mov r15, qword ptr [rbp - 0x48]
    r15 = v3012;

    // 0x141ed45f5: imul rdi, r15
    rdi = v5608;

    // 0x141ed461d: or rcx, rdx
    rcx = v5786;

    // 0x141ed462e: mov r10, r8
    r10 = v5797;

    // 0x141ed4631: xor r10, rdx
    r10 = v5971;

    // 0x141ed4638: mov rcx, r10
    rcx = v5982;

    // 0x141ed463f: mov r11, r10
    r11 = v5982;

    // 0x141ed4670: imul rbx, rax
    rbx = v5707;

    // 0x141ed4681: mov r10, r12
    r10 = v5630;

    // 0x141ed4687: mov rcx, r13
    rcx = v5014;

    // 0x141ed469a: imul rdi, qword ptr [rbp - 0x68]
    rdi = v6103;

    // 0x141ed46dc: imul rdi, rax
    rdi = v6169;

    // 0x141ed46e6: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3044;

    // 0x141ed46ed: imul rcx, r12
    rcx = v6142;

    // 0x141ed4708: imul rax, r15
    rax = v6213;

    // 0x141ed4716: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3305;

    // 0x141ed471d: mov rcx, rdi
    rcx = v6260;

    // 0x141ed472e: mov rax, rcx
    rax = v6264;

    // 0x141ed4734: mov rsi, rax
    rsi = v6275;

    // 0x141ed473f: imul rbx, r15
    rbx = v6072;

    // 0x141ed4764: add rax, rsi
    rax = v6280;

    // 0x141ed4769: mov rcx, rax
    rcx = v6325;

    // 0x141ed477d: add rcx, rcx
    rcx = v6366;

    // 0x141ed4786: lea rsi, [rax + r9]
    rsi = v6381;

    // 0x141ed479a: add rcx, rax
    rcx = v6325;

    // 0x141ed47ea: mov rax, qword ptr [rbp - 0x118]
    rax = v3292;

    // 0x141ed47f4: mov rsi, rdx
    rsi = v6502;

    // 0x141ed480e: mov rbx, r10
    rbx = v6082;

    // 0x141ed4814: imul rcx, r12
    rcx = v6551;

    // 0x141ed4828: imul rdi, r15
    rdi = v6592;

    // 0x141ed4843: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3344;

    // 0x141ed484a: mov rsi, r10
    rsi = v6633;

    // 0x141ed484d: xor rsi, rdx
    rsi = t125;

    // 0x141ed4850: imul rsi, rdx
    rsi = t126;

    // 0x141ed4854: mov rcx, rsi
    rcx = v6644;

    // 0x141ed4857: shr rcx, 0x3c
    rcx = t127;

    // 0x141ed485b: mov rax, rsi
    rax = v6644;

    // 0x141ed485e: shr rax, 0x20
    rax = t128;

    // 0x141ed4862: shr rax, cl
    rax = t129;

    // 0x141ed486f: mov r9, r10
    r9 = v6633;

    // 0x141ed4872: mov r11, r10
    r11 = v6633;

    // 0x141ed4875: xor r9, rdi
    r9 = t130;

    // 0x141ed4878: imul r9, rdi
    r9 = t131;

    // 0x141ed487c: mov rcx, r9
    rcx = v6686;

    // 0x141ed487f: shr rcx, 0x3c
    rcx = t132;

    // 0x141ed4883: mov r10, r9
    r10 = v6686;

    // 0x141ed4886: shr r10, 0x20
    r10 = t133;

    // 0x141ed488a: shr r10, cl
    r10 = t134;

    // 0x141ed488d: xor rax, rsi
    rax = t135;

    // 0x141ed4890: imul rax, rdx
    rax = t136;

    // 0x141ed4894: xor r10, r9
    r10 = t137;

    // 0x141ed4897: imul r10, rdi
    r10 = t138;

    // 0x141ed48a5: mov rdi, r11
    rdi = v6677;

    // 0x141ed48a8: xor rdi, rsi
    rdi = t139;

    // 0x141ed48ab: imul rdi, rsi
    rdi = t140;

    // 0x141ed48af: mov rcx, rdi
    rcx = v6748;

    // 0x141ed48b2: shr rcx, 0x3c
    rcx = t141;

    // 0x141ed48b6: mov rdx, rdi
    rdx = v6748;

    // 0x141ed48b9: shr rdx, 0x20
    rdx = t142;

    // 0x141ed48bd: shr rdx, cl
    rdx = t143;

    // 0x141ed48c0: xor rdx, rdi
    rdx = t144;

    // 0x141ed48c3: imul rdx, rsi
    rdx = t145;

    // 0x141ed48c7: xor rdx, rax
    rdx = t146;

    // 0x141ed48d4: mov rdi, r11
    rdi = v6677;

    // 0x141ed48d7: xor rdi, rsi
    rdi = t147;

    // 0x141ed48da: imul rdi, rsi
    rdi = t148;

    // 0x141ed48de: mov rcx, rdi
    rcx = v6806;

    // 0x141ed48e1: shr rcx, 0x3c
    rcx = t149;

    // 0x141ed48e5: mov r9, rdi
    r9 = v6806;

    // 0x141ed48e8: shr r9, 0x20
    r9 = t150;

    // 0x141ed48ec: shr r9, cl
    r9 = t151;

    // 0x141ed48f9: xor rcx, rdx
    rcx = t152;

    // 0x141ed48fc: xor r9, rdi
    r9 = t153;

    // 0x141ed48ff: imul r9, rsi
    r9 = t154;

    // 0x141ed4903: xor r9, rax
    r9 = t155;

    // 0x141ed4910: xor rdi, r9
    rdi = t156;

    // 0x141ed4913: xor r10, rax
    r10 = t157;

    // 0x141ed4927: add rdx, r10
    rdx = t158;

    // 0x141ed492c: or rdi, rcx
    rdi = t159;

    // 0x141ed492f: sete sil
    rsi = t160;

    // 0x141ed493d: mov r9, r11
    r9 = v6677;

    // 0x141ed4940: xor r9, rdi
    r9 = t161;

    // 0x141ed4943: imul r9, rdi
    r9 = t162;

    // 0x141ed4947: mov rcx, r9
    rcx = v6926;

    // 0x141ed494a: shr rcx, 0x3c
    rcx = t163;

    // 0x141ed494e: mov r10, r9
    r10 = v6926;

    // 0x141ed4951: shr r10, 0x20
    r10 = t164;

    // 0x141ed4955: shr r10, cl
    r10 = t165;

    // 0x141ed4958: xor r10, r9
    r10 = t166;

    // 0x141ed495b: imul r10, rdi
    r10 = t167;

    // 0x141ed495f: xor r10, rax
    r10 = t168;

    // 0x141ed4974: sete al
    rax = t169;

    // 0x141ed4977: and eax, esi
    rax = t170;

    // 0x141ed4979: mov r8, rax
    r8 = v6988;

    // 0x141ed4980: mov r14, qword ptr [rbp - 0x38]
    r14 = v3686;

    // 0x141ed4998: mov r15, qword ptr [rbp - 0x90]
    r15 = v3412;

    // 0x141ed499f: mov rsi, r15
    rsi = v7026;

    // 0x141ed49a2: xor rsi, rax
    rsi = v7024;

    // 0x141ed49a9: mov rcx, rsi
    rcx = v7037;

    // 0x141ed49b0: mov rdi, rsi
    rdi = v7037;

    // 0x141ed49d0: imul rdx, r8
    rdx = t171;

    // 0x141ed49d6: mov r13, rbx
    r13 = v6568;

    // 0x141ed49ea: sub rax, rdx
    rax = t172;

    // 0x141ed49ed: add rax, 0x76f25
    rax = t173;

    // 0x141ed49f3: imul rax, rcx
    rax = v7138;

    // 0x141ed49f7: add rax, rdx
    rax = t174;

    // 0x141ed49fa: sub rdi, rax
    rdi = t175;

    // 0x141ed4a07: add r8, rdi
    r8 = t176;

    // 0x141ed4a14: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2822;

    // 0x141ed4a1b: mov r9, rbx
    r9 = v7178;

    // 0x141ed4a1e: xor r9, rdi
    r9 = t177;

    // 0x141ed4a21: imul r9, rdi
    r9 = t178;

    // 0x141ed4a25: mov rcx, r9
    rcx = v7189;

    // 0x141ed4a28: shr rcx, 0x3c
    rcx = t179;

    // 0x141ed4a2c: mov rsi, r9
    rsi = v7189;

    // 0x141ed4a2f: shr rsi, 0x20
    rsi = t180;

    // 0x141ed4a33: shr rsi, cl
    rsi = t181;

    // 0x141ed4a40: mov r11, rbx
    r11 = v7178;

    // 0x141ed4a43: mov rdx, rbx
    rdx = v7178;

    // 0x141ed4a46: xor r11, r10
    r11 = t182;

    // 0x141ed4a49: imul r11, r10
    r11 = t183;

    // 0x141ed4a4d: mov rcx, r11
    rcx = v7231;

    // 0x141ed4a50: shr rcx, 0x3c
    rcx = t184;

    // 0x141ed4a54: mov rbx, r11
    rbx = v7231;

    // 0x141ed4a57: shr rbx, 0x20
    rbx = t185;

    // 0x141ed4a5b: shr rbx, cl
    rbx = t186;

    // 0x141ed4a5e: xor rsi, r9
    rsi = t187;

    // 0x141ed4a61: imul rsi, rdi
    rsi = t188;

    // 0x141ed4a65: xor rbx, r11
    rbx = t189;

    // 0x141ed4a68: imul rbx, r10
    rbx = t190;

    // 0x141ed4a6c: xor rbx, rsi
    rbx = t191;

    // 0x141ed4a79: xor rcx, rbx
    rcx = t192;

    // 0x141ed4a7c: mov r11, rcx
    r11 = v7291;

    // 0x141ed4a90: mov r9, rdx
    r9 = v7222;

    // 0x141ed4a93: xor r9, rdi
    r9 = t193;

    // 0x141ed4a96: imul r9, rdi
    r9 = t194;

    // 0x141ed4a9a: mov rcx, r9
    rcx = v7322;

    // 0x141ed4a9d: shr rcx, 0x3c
    rcx = t195;

    // 0x141ed4aa1: mov r10, r9
    r10 = v7322;

    // 0x141ed4aa4: shr r10, 0x20
    r10 = t196;

    // 0x141ed4aa8: shr r10, cl
    r10 = t197;

    // 0x141ed4aab: xor r10, r9
    r10 = t198;

    // 0x141ed4aae: imul r10, rdi
    r10 = t199;

    // 0x141ed4ab2: xor r10, rsi
    r10 = t200;

    // 0x141ed4abf: xor rdi, r10
    rdi = t201;

    // 0x141ed4acd: mov rcx, r11
    rcx = v7298;

    // 0x141ed4ad0: or rcx, rdi
    rcx = t202;

    // 0x141ed4ad3: sete dil
    rdi = t203;

    // 0x141ed4ae1: mov r10, rdx
    r10 = v7222;

    // 0x141ed4ae4: mov rbx, rdx
    rbx = v7222;

    // 0x141ed4ae7: xor r10, r9
    r10 = t204;

    // 0x141ed4aea: imul r10, r9
    r10 = t205;

    // 0x141ed4aee: mov rcx, r10
    rcx = v7417;

    // 0x141ed4af1: shr rcx, 0x3c
    rcx = t206;

    // 0x141ed4af5: mov r11, r10
    r11 = v7417;

    // 0x141ed4af8: shr r11, 0x20
    r11 = t207;

    // 0x141ed4afc: shr r11, cl
    r11 = t208;

    // 0x141ed4aff: xor r11, r10
    r11 = t209;

    // 0x141ed4b02: imul r11, r9
    r11 = t210;

    // 0x141ed4b06: and dil, r12b
    rdi = t211;

    // 0x141ed4b09: xor r11, rsi
    r11 = t212;

    // 0x141ed4b18: xor rdx, r11
    rdx = t213;

    // 0x141ed4b22: sete cl
    rcx = t214;

    // 0x141ed4b25: mov rdx, rcx
    rdx = v7498;

    // 0x141ed4b32: mov r10, rbx
    r10 = v7408;

    // 0x141ed4b35: xor r10, r9
    r10 = t215;

    // 0x141ed4b38: imul r10, r9
    r10 = t216;

    // 0x141ed4b3c: mov rcx, r10
    rcx = v7513;

    // 0x141ed4b3f: shr rcx, 0x3c
    rcx = t217;

    // 0x141ed4b43: mov r11, r10
    r11 = v7513;

    // 0x141ed4b46: shr r11, 0x20
    r11 = t218;

    // 0x141ed4b4a: shr r11, cl
    r11 = t219;

    // 0x141ed4b4d: movzx ecx, dil
    rcx = t220;

    // 0x141ed4b51: and edx, ecx
    rdx = t221;

    // 0x141ed4b53: mov r14, rdx
    r14 = v7547;

    // 0x141ed4b5a: xor r11, r10
    r11 = t222;

    // 0x141ed4b5d: imul r11, r9
    r11 = t223;

    // 0x141ed4b61: xor r11, rsi
    r11 = t224;

    // 0x141ed4b6b: add r8, rax
    r8 = v7150;

    // 0x141ed4b6e: mov rax, r11
    rax = v7578;

    // 0x141ed4b71: sub rax, r8
    rax = t225;

    // 0x141ed4b7e: add rsi, rax
    rsi = t226;

    // 0x141ed4b81: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3919;

    // 0x141ed4b88: or rdx, r15
    rdx = v7026;

    // 0x141ed4b95: mov r9, rdx
    r9 = v7633;

    // 0x141ed4b98: xor r9, rdi
    r9 = v7640;

    // 0x141ed4b9f: mov rcx, r9
    rcx = v7651;

    // 0x141ed4ba6: mov rax, r9
    rax = v7651;

    // 0x141ed4bba: mov r11, rdx
    r11 = v7633;

    // 0x141ed4bbd: xor r11, r10
    r11 = v7680;

    // 0x141ed4bc4: mov rcx, r11
    rcx = v7691;

    // 0x141ed4bcb: mov rbx, r11
    rbx = v7691;

    // 0x141ed4bfd: mov r10, rdx
    r10 = v7633;

    // 0x141ed4c00: xor r10, r9
    r10 = v7758;

    // 0x141ed4c07: mov rcx, r10
    rcx = v7769;

    // 0x141ed4c0e: mov r11, r10
    r11 = v7769;

    // 0x141ed4c2f: imul rsi, r14
    rsi = t227;

    // 0x141ed4c33: or rcx, rdi
    rcx = v7751;

    // 0x141ed4c4d: mov r9, rdx
    r9 = v7633;

    // 0x141ed4c50: xor r9, rdi
    r9 = v7856;

    // 0x141ed4c57: mov rcx, r9
    rcx = v7867;

    // 0x141ed4c5e: mov r10, r9
    r10 = v7867;

    // 0x141ed4c94: mov r10, rdi
    r10 = v7940;

    // 0x141ed4ca5: mov r9, rdx
    r9 = v7633;

    // 0x141ed4ca8: xor r9, rdi
    r9 = v7960;

    // 0x141ed4caf: mov rcx, r9
    rcx = v7971;

    // 0x141ed4cb6: mov rdx, r9
    rdx = v7971;

    // 0x141ed4cd1: add rsi, r8
    rsi = t228;

    // 0x141ed4cd4: mov rax, rdx
    rax = v8011;

    // 0x141ed4cd7: sub rax, rsi
    rax = t229;

    // 0x141ed4ce4: add rdx, rax
    rdx = t230;

    // 0x141ed4ce7: imul rdx, r10
    rdx = v8049;

    // 0x141ed4ceb: add rdx, rsi
    rdx = t231;

    // 0x141ed4cee: mov rbx, r13
    rbx = v7108;

    // 0x141ed4cf3: mov r14, qword ptr [rbp - 0x48]
    r14 = v3012;

    // 0x141ed4d04: sub rsi, rdx
    rsi = t232;

    // 0x141ed4d0e: imul rsi, rax
    rsi = v8084;

    // 0x141ed4d1c: sub r12, rdx
    r12 = t233;

    // 0x141ed4d1f: sub r12, rsi
    r12 = t234;

    // 0x141ed4d2c: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5667;

    // 0x141ed4d33: xor r9, rax
    r9 = v8127;

    // 0x141ed4d3a: mov rcx, r9
    rcx = v8138;

    // 0x141ed4d41: mov rdi, r9
    rdi = v8138;

    // 0x141ed4d6d: sub rdi, rdx
    rdi = t235;

    // 0x141ed4d70: sub rdi, rsi
    rdi = t236;

    // 0x141ed4d73: sub rdi, r12
    rdi = v8219;

    // 0x141ed4d80: mov r11, qword ptr [rbp - 0x60]
    r11 = v5911;

    // 0x141ed4d84: mov r10, r11
    r10 = v8237;

    // 0x141ed4d87: xor r10, r9
    r10 = v8235;

    // 0x141ed4d8e: mov rcx, r10
    rcx = v8248;

    // 0x141ed4d95: mov r8, r10
    r8 = v8248;

    // 0x141ed4da9: add rax, rdi
    rax = t237;

    // 0x141ed4dbd: mov r10, r11
    r10 = v8237;

    // 0x141ed4dc0: xor r10, r9
    r10 = v8298;

    // 0x141ed4dc7: mov rcx, r10
    rcx = v8309;

    // 0x141ed4dce: mov rdi, r10
    rdi = v8309;

    // 0x141ed4dec: mov r10, r11
    r10 = v8237;

    // 0x141ed4def: mov r15, r11
    r15 = v8237;

    // 0x141ed4df2: xor r10, r9
    r10 = v8356;

    // 0x141ed4df9: mov rcx, r10
    rcx = v8369;

    // 0x141ed4e00: mov r11, r10
    r11 = v8369;

    // 0x141ed4e2e: mov r9, r14
    r9 = v8073;

    // 0x141ed4e31: mov r10, qword ptr [rbp - 0x10]
    r10 = v6043;

    // 0x141ed4e3c: imul rax, r10
    rax = v8279;

    // 0x141ed4e54: mov r10, r15
    r10 = v8360;

    // 0x141ed4e57: mov r13, r15
    r13 = v8360;

    // 0x141ed4e5a: xor r10, r9
    r10 = v8476;

    // 0x141ed4e61: mov rcx, r10
    rcx = v8489;

    // 0x141ed4e68: mov r11, r10
    r11 = v8489;

    // 0x141ed4e90: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6294;

    // 0x141ed4e9f: mov r15, r9
    r15 = v8559;

    // 0x141ed4eac: mov r10, r13
    r10 = v8480;

    // 0x141ed4eaf: xor r10, r9
    r10 = v8563;

    // 0x141ed4eb6: mov rcx, r10
    rcx = v8574;

    // 0x141ed4ebd: mov r11, r10
    r11 = v8574;

    // 0x141ed4ed8: sub r11, rdx
    r11 = t238;

    // 0x141ed4edb: sub r11, rsi
    r11 = t239;

    // 0x141ed4ede: sub r11, r12
    r11 = v8638;

    // 0x141ed4ee1: sub r11, rax
    r11 = t240;

    // 0x141ed4eee: add rcx, r11
    rcx = t241;

    // 0x141ed4ef1: add rdx, qword ptr [rbp - 0x110]
    rdx = t242;

    // 0x141ed4ef8: add rdx, rsi
    rdx = t243;

    // 0x141ed4efb: add rdx, r12
    rdx = v8680;

    // 0x141ed4efe: add rdx, rax
    rdx = t244;

    // 0x141ed4f0b: add rax, rdx
    rax = t245;

    // 0x141ed4f19: add rax, rcx
    rax = v8706;

    // 0x141ed4f37: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3227;

    // 0x141ed4f3b: imul rax, rcx
    rax = t246;

    // 0x141ed4f3f: sub rax, r13
    rax = t247;

    // 0x141ed4f4c: lea rdi, [rax + r11]
    rdi = t248;

    // 0x141ed4f50: imul rdi, qword ptr [rbp - 0x18]
    rdi = v8775;

    // 0x141ed4f55: sub r11, rdi
    r11 = t249;

    // 0x141ed4f58: mov rbx, r11
    rbx = v8781;

    // 0x141ed4f5b: add r11, rax
    r11 = t250;

    // 0x141ed4f68: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t251;

    // 0x141ed4f77: sub rbx, r13
    rbx = t252;

    // 0x141ed4f7a: mov rax, qword ptr [rbp - 0x38]
    rax = v7066;

    // 0x141ed4f7e: or rax, qword ptr [rbp - 0x28]
    rax = v7547;

    // 0x141ed4f89: lea r12, [rbx + rdx]
    r12 = t253;

    // 0x141ed4f8d: imul r12, rax
    r12 = t254;

    // 0x141ed4f91: sub r11, r12
    r11 = t255;

    // 0x141ed4f94: imul r11, qword ptr [rbp - 0x20]
    r11 = v8850;

    // 0x141ed4f99: sub rbx, r12
    rbx = t256;

    // 0x141ed4f9c: sub rbx, r11
    rbx = t257;

    // 0x141ed4f9f: mov rax, rcx
    rax = v8759;

    // 0x141ed4fa2: add rax, rbx
    rax = t258;

    // 0x141ed4fa5: imul rax, qword ptr [rbp - 0x58]
    rax = v8880;

    // 0x141ed4fae: mov rax, qword ptr [rbp - 0x50]
    rax = v8194;

    // 0x141ed4fb2: or rax, qword ptr [rbp - 0x10]
    rax = v8438;

    // 0x141ed4fbd: or rax, r15
    rax = v8905;

    // 0x141ed4ff0: mov r8, r14
    r8 = v8557;

    // 0x141ed4ffd: mov r10, r14
    r10 = v8557;

    // 0x141ed5035: mov r9, r14
    r9 = v8557;

    // 0x141ed5082: add rcx, rbx
    rcx = t259;

    // 0x141ed5090: mov rax, qword ptr [rbp - 0x78]
    rax = v8888;

    // 0x141ed5094: sub rcx, rax
    rcx = t260;

    // 0x141ed5097: add rcx, r9
    rcx = t261;

    // 0x141ed509a: add rdi, r13
    rdi = t262;

    // 0x141ed509d: add rdi, r12
    rdi = t263;

    // 0x141ed50a0: add rdi, r11
    rdi = t264;

    // 0x141ed50a3: add rdi, rax
    rdi = t265;

    // 0x141ed50b0: add rax, rdi
    rax = t266;

    // 0x141ed50b3: imul rcx, qword ptr [rbp - 0x90]
    rcx = v9293;

    // 0x141ed50bb: add rax, rcx
    rax = t267;

    // 0x141ed50c5: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7480;

    // 0x141ed50cc: or rsi, qword ptr [rbp - 0xb0]
    rsi = t268;

    // 0x141ed50d3: mov rax, qword ptr [rbp - 0x80]
    rax = v2955;

    // 0x141ed50d9: mov r13, qword ptr [rbp - 0x50]
    r13 = v8194;

    // 0x141ed50dd: mov rcx, r13
    rcx = v9379;

    // 0x141ed50e0: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8092;

    // 0x141ed50e4: or rcx, rbx
    rcx = v9383;

    // 0x141ed50eb: mov r15, qword ptr [rbp - 0x88]
    r15 = v8605;

    // 0x141ed50f2: or rcx, r15
    rcx = v9392;

    // 0x141ed50f5: mov rdi, rcx
    rdi = v9401;

    // 0x141ed50fd: or rsi, qword ptr [rbp - 0x140]
    rsi = t269;

    // 0x141ed5104: setne cl
    rcx = t270;

    // 0x141ed5107: or cl, dl
    rcx = t270;

    // 0x141ed5109: and cl, al
    rcx = t271;

    // 0x141ed5113: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4414;

    // 0x141ed511d: and sil, cl
    rsi = t272;

    // 0x141ed5120: mov rax, qword ptr [rbp - 0x128]
    rax = v7916;

    // 0x141ed5127: or rax, qword ptr [rbp - 0x130]
    rax = v7829;

    // 0x141ed5133: movzx ecx, sil
    rcx = t273;

    // 0x141ed513c: or rdx, rdi
    rdx = v9408;

    // 0x141ed513f: mov r10, rdi
    r10 = v9408;

    // 0x141ed5157: imul rax, rdx
    rax = v9536;

    // 0x141ed5168: imul rcx, qword ptr [rbp - 0x70]
    rcx = v3240;

    // 0x141ed5171: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7110;

    // 0x141ed5175: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3253;

    // 0x141ed517c: imul rcx, rdi
    rcx = v9569;

    // 0x141ed518a: imul rax, rcx
    rax = t274;

    // 0x141ed518e: mov r12, rax
    r12 = v9577;

    // 0x141ed5191: sub r12, rdi
    r12 = t275;

    // 0x141ed5194: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4869;

    // 0x141ed519b: add r12, rsi
    r12 = t276;

    // 0x141ed51a8: imul rdx, rsi
    rdx = t277;

    // 0x141ed51ac: mov r9, qword ptr [rbp - 0x38]
    r9 = v7066;

    // 0x141ed51b4: sub rax, r12
    rax = v9577;

    // 0x141ed51b7: mov rsi, rax
    rsi = v9613;

    // 0x141ed51ba: sub rsi, rdi
    rsi = t278;

    // 0x141ed51bd: add rsi, rdx
    rsi = t279;

    // 0x141ed51ca: imul rcx, rdx
    rcx = t280;

    // 0x141ed51ce: add rcx, rdi
    rcx = t281;

    // 0x141ed51d1: imul rdi, rdx
    rdi = t282;

    // 0x141ed51d5: mov rdx, rdi
    rdx = v9653;

    // 0x141ed51d8: add r12, rcx
    r12 = v9645;

    // 0x141ed51db: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7547;

    // 0x141ed51df: imul rsi, rdi
    rsi = t283;

    // 0x141ed51e3: sub rax, rsi
    rax = t284;

    // 0x141ed51e6: add r12, rsi
    r12 = t285;

    // 0x141ed51e9: mov rcx, rdx
    rcx = v9657;

    // 0x141ed51ec: add rcx, rax
    rcx = t286;

    // 0x141ed51ef: mov r14, qword ptr [rbp - 0x20]
    r14 = v7940;

    // 0x141ed51f3: imul rcx, r14
    rcx = v9691;

    // 0x141ed51f7: sub rax, rcx
    rax = t287;

    // 0x141ed51fa: add r12, rcx
    r12 = t288;

    // 0x141ed51fd: imul rax, r10
    rax = v9705;

    // 0x141ed5201: add r12, rax
    r12 = t289;

    // 0x141ed5204: mov rax, qword ptr [rbp - 0x168]
    rax = v5510;

    // 0x141ed520f: mov r10, qword ptr [rbp - 0x30]
    r10 = v5198;

    // 0x141ed5213: or r10, rax
    r10 = v9735;

    // 0x141ed5216: mov rax, qword ptr [rbp - 0x158]
    rax = v5884;

    // 0x141ed5224: or r10, rax
    r10 = v9760;

    // 0x141ed5227: mov rax, qword ptr [rbp - 0x198]
    rax = v3266;

    // 0x141ed522e: mov rsi, rax
    rsi = v9774;

    // 0x141ed5231: mov cl, byte ptr [rbp - 1]
    rcx = t290;

    // 0x141ed5234: mov sil, cl
    rsi = t291;

    // 0x141ed5241: imul r8, rsi
    r8 = t292;

    // 0x141ed5245: sub rsi, rax
    rsi = t293;

    // 0x141ed524c: add rax, rsi
    rax = v9774;

    // 0x141ed524f: sub r8, rax
    r8 = t294;

    // 0x141ed5252: imul r8, rdi
    r8 = t295;

    // 0x141ed5256: add rsi, r8
    rsi = v9816;

    // 0x141ed5259: add r8, rax
    r8 = t296;

    // 0x141ed5266: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5667;

    // 0x141ed526d: mov rdi, r11
    rdi = v9838;

    // 0x141ed5270: xor rdi, rax
    rdi = v9836;

    // 0x141ed5277: mov rcx, rdi
    rcx = v9849;

    // 0x141ed527e: mov rdx, rdi
    rdx = v9849;

    // 0x141ed5295: xor r11, rdi
    r11 = v9885;

    // 0x141ed529c: mov rcx, r11
    rcx = v9894;

    // 0x141ed52a3: mov r9, r11
    r9 = v9894;

    // 0x141ed52d7: mov rax, qword ptr [rbp - 0x188]
    rax = v5116;

    // 0x141ed52e7: neg rsi
    rsi = t297;

    // 0x141ed52ea: imul rsi, r14
    rsi = v9987;

    // 0x141ed52f8: mov rdx, r10
    rdx = v9767;

    // 0x141ed52ff: sub r11, r8
    r11 = t298;

    // 0x141ed5302: sub r11, rsi
    r11 = t299;

    // 0x141ed5305: imul r11, rbx
    r11 = v10015;

    // 0x141ed5309: sub rdx, r8
    rdx = t300;

    // 0x141ed530c: sub rdx, rsi
    rdx = t301;

    // 0x141ed530f: sub rdx, r11
    rdx = t302;

    // 0x141ed532e: mov rbx, qword ptr [rbp - 0x180]
    rbx = v5260;

    // 0x141ed5363: or rcx, rax
    rcx = v10180;

    // 0x141ed53a0: mov rbx, qword ptr [rbp - 0x160]
    rbx = v6241;

    // 0x141ed53a7: mov r14, qword ptr [rbp - 0x148]
    r14 = v6612;

    // 0x141ed53dc: sub rcx, r8
    rcx = t303;

    // 0x141ed53df: add rcx, rax
    rcx = v10369;

    // 0x141ed53e2: sub rcx, rsi
    rcx = t304;

    // 0x141ed53e5: add r8, rsi
    r8 = t305;

    // 0x141ed53e8: sub rcx, r11
    rcx = t306;

    // 0x141ed53eb: add r8, r11
    r8 = t307;

    // 0x141ed53ee: mov rax, qword ptr [rbp - 0x30]
    rax = v10051;

    // 0x141ed53f2: sub rcx, rax
    rcx = v10401;

    // 0x141ed53f5: add r8, rax
    r8 = v10409;

    // 0x141ed53f8: imul rcx, qword ptr [rbp - 0x10]
    rcx = v10419;

    // 0x141ed53fd: add r8, rcx
    r8 = t308;

    // 0x141ed5400: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6988;

    // 0x141ed5404: or rcx, qword ptr [rbp - 0x18]
    rcx = t309;

    // 0x141ed540c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3305;

    // 0x141ed5413: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6502;

    // 0x141ed541d: mov rdx, rax
    rdx = v10471;

    // 0x141ed5420: imul rdx, rcx
    rdx = t310;

    // 0x141ed5424: add rdi, rdx
    rdi = t311;

    // 0x141ed5431: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4351;

    // 0x141ed543c: sub rsi, rdi
    rsi = t312;

    // 0x141ed5444: add rdi, rsi
    rdi = v10485;

    // 0x141ed5447: mov r9, rdi
    r9 = v10513;

    // 0x141ed544a: add rsi, rdx
    rsi = v10481;

    // 0x141ed544d: sub rax, rsi
    rax = t313;

    // 0x141ed5455: mov r13, qword ptr [rbp - 0x60]
    r13 = v5911;

    // 0x141ed5477: mov rbx, r13
    rbx = v10541;

    // 0x141ed547d: sub rcx, r9
    rcx = t314;

    // 0x141ed5480: mov r13, r9
    r13 = v10521;

    // 0x141ed5483: imul rcx, qword ptr [rbp - 0x28]
    rcx = t315;

    // 0x141ed5488: sub rax, rcx
    rax = t316;

    // 0x141ed548b: mov rdi, rax
    rdi = v10604;

    // 0x141ed548e: imul rdi, qword ptr [rbp - 0x20]
    rdi = v10612;

    // 0x141ed54ac: mov rdx, r10
    rdx = v10654;

    // 0x141ed54b3: or r11, rdx
    r11 = v10664;

    // 0x141ed54cf: mov r15, qword ptr [rbp - 0x108]
    r15 = v2673;

    // 0x141ed54d6: mov r10, qword ptr [rbp - 0x48]
    r10 = v8729;

    // 0x141ed54dd: mov r10, qword ptr [rbp - 0x120]
    r10 = v9347;

    // 0x141ed54e8: mov r10, qword ptr [rbp - 0x70]
    r10 = v9552;

    // 0x141ed551f: or r11, rdx
    r11 = v10841;

    // 0x141ed5522: lea rdx, [rcx + r13]
    rdx = t317;

    // 0x141ed5526: neg r13
    r13 = t318;

    // 0x141ed5529: sub r13, rcx
    r13 = t319;

    // 0x141ed553a: sub r13, rdi
    r13 = t320;

    // 0x141ed553d: add rcx, r13
    rcx = v10879;

    // 0x141ed5540: add r13, r11
    r13 = v10879;

    // 0x141ed5543: mov r10, qword ptr [rbp - 0x58]
    r10 = v8092;

    // 0x141ed5547: imul rcx, r10
    rcx = v10887;

    // 0x141ed554b: add rdi, rcx
    rdi = t321;

    // 0x141ed554e: sub r13, rcx
    r13 = t322;

    // 0x141ed5556: add rdx, rdi
    rdx = t323;

    // 0x141ed5559: sub rax, rdi
    rax = t324;

    // 0x141ed555c: add rdx, r13
    rdx = v10929;

    // 0x141ed555f: sub rax, r13
    rax = v10937;

    // 0x141ed5562: imul rax, qword ptr [rbp - 0x10]
    rax = v10953;

    // 0x141ed5567: add rax, rdx
    rax = t325;

    // 0x141ed5571: mov rax, qword ptr [rbp - 0x98]
    rax = v2822;

    // 0x141ed5578: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3305;

    // 0x141ed557f: sub rcx, rax
    rcx = t326;

    // 0x141ed5582: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9408;

    // 0x141ed5589: imul rcx, rdi
    rcx = v10988;

    // 0x141ed558d: add rcx, rax
    rcx = t327;

    // 0x141ed5597: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3318;

    // 0x141ed559e: mov rcx, rdx
    rcx = v11021;

    // 0x141ed55a1: mov al, byte ptr [rbp - 4]
    rax = t328;

    // 0x141ed55a4: mov cl, al
    rcx = t329;

    // 0x141ed55b0: imul rax, rcx
    rax = t330;

    // 0x141ed55b4: sub rcx, rdx
    rcx = t331;

    // 0x141ed55b7: mov r8, qword ptr [rbp - 0x38]
    r8 = v7066;

    // 0x141ed55bf: add rdx, rcx
    rdx = v11021;

    // 0x141ed55c2: sub rax, rdx
    rax = t332;

    // 0x141ed55c5: mov r9, qword ptr [rbp - 0x28]
    r9 = v7547;

    // 0x141ed55c9: imul rax, r9
    rax = t333;

    // 0x141ed55cd: add rcx, rax
    rcx = v11067;

    // 0x141ed55d0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5911;

    // 0x141ed55d4: sub rsi, rdx
    rsi = t334;

    // 0x141ed55d7: sub rsi, rax
    rsi = t335;

    // 0x141ed55da: add rax, rdx
    rax = t336;

    // 0x141ed55dd: neg rcx
    rcx = t337;

    // 0x141ed55e0: mov r14, qword ptr [rbp - 0x20]
    r14 = v7940;

    // 0x141ed55e4: imul rcx, r14
    rcx = v11105;

    // 0x141ed55e8: sub rsi, rcx
    rsi = t338;

    // 0x141ed55eb: add rax, rcx
    rax = t339;

    // 0x141ed55ee: imul rsi, rdi
    rsi = v11119;

    // 0x141ed55f2: add rax, rsi
    rax = t340;

    // 0x141ed55fc: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3331;

    // 0x141ed5603: mov rax, rdx
    rax = v11158;

    // 0x141ed5606: mov cl, byte ptr [rbp - 5]
    rcx = t341;

    // 0x141ed5609: mov al, cl
    rax = t342;

    // 0x141ed5615: imul rcx, rax
    rcx = t343;

    // 0x141ed5619: sub rax, rdx
    rax = t344;

    // 0x141ed5620: sub rcx, rdx
    rcx = t345;

    // 0x141ed5623: sub rcx, rax
    rcx = v11184;

    // 0x141ed5626: imul rcx, r9
    rcx = t346;

    // 0x141ed562a: add rcx, rax
    rcx = v11200;

    // 0x141ed562d: add rdx, rcx
    rdx = t347;

    // 0x141ed5630: mov rax, rdi
    rax = v10996;

    // 0x141ed5636: neg rcx
    rcx = t348;

    // 0x141ed5639: imul rcx, rax
    rcx = v11229;

    // 0x141ed563d: add rcx, rdx
    rcx = t349;

    // 0x141ed5651: imul rax, qword ptr [rbp - 0xe0]
    rax = t350;

    // 0x141ed5659: imul rax, qword ptr [rbp - 0x78]
    rax = v11262;

    // 0x141ed565e: add rax, qword ptr [rbp - 0xb8]
    rax = t351;

    // 0x141ed5676: mov rax, qword ptr [rbp - 0x80]
    rax = v2955;

    // 0x141ed567d: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3357;

    // 0x141ed5684: sub rdx, r15
    rdx = t352;

    // 0x141ed5691: add rcx, rdx
    rcx = t353;

    // 0x141ed569e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v6871;

    // 0x141ed56a5: sub rdx, rsi
    rdx = t354;

    // 0x141ed56a8: mov r13, qword ptr [rbp - 0x18]
    r13 = v7110;

    // 0x141ed56ac: imul rdx, r13
    rdx = v11324;

    // 0x141ed56b0: add rdx, rsi
    rdx = t355;

    // 0x141ed56b3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7578;

    // 0x141ed56ba: sub rsi, rdx
    rsi = t356;

    // 0x141ed56c7: add rdi, rsi
    rdi = t357;

    // 0x141ed56ca: imul rdi, r9
    rdi = t358;

    // 0x141ed56ce: add rdi, rdx
    rdi = t359;

    // 0x141ed56d1: mov rax, qword ptr [rbp - 0xd0]
    rax = v8011;

    // 0x141ed56d8: sub rax, rdi
    rax = t360;

    // 0x141ed56e5: add rsi, rax
    rsi = t361;

    // 0x141ed56e8: imul rsi, r14
    rsi = v11390;

    // 0x141ed56ec: add rsi, rdi
    rsi = t362;

    // 0x141ed56ef: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10449;

    // 0x141ed56f3: mov rdx, rbx
    rdx = v11410;

    // 0x141ed5700: imul rbx, rdi
    rbx = t363;

    // 0x141ed570e: add rdi, rbx
    rdi = t364;

    // 0x141ed5715: sub rbx, rdi
    rbx = v11416;

    // 0x141ed5722: add r8, rbx
    r8 = t365;

    // 0x141ed5725: imul r8, r9
    r8 = t366;

    // 0x141ed5733: sub r11, rsi
    r11 = t367;

    // 0x141ed5736: mov rax, r10
    rax = v10903;

    // 0x141ed5739: imul r11, r10
    r11 = v11458;

    // 0x141ed5747: imul rdx, r9
    rdx = t368;

    // 0x141ed574b: sub rbx, r8
    rbx = t369;

    // 0x141ed574e: add r9, rbx
    r9 = t370;

    // 0x141ed5751: imul r9, r14
    r9 = v11486;

    // 0x141ed5755: sub rbx, r9
    rbx = t371;

    // 0x141ed5762: add r10, rbx
    r10 = t372;

    // 0x141ed5765: mov r12, rbx
    r12 = v11498;

    // 0x141ed5768: imul r10, rax
    r10 = v11508;

    // 0x141ed576c: mov rbx, rax
    rbx = v11466;

    // 0x141ed5775: or rbx, qword ptr [rbp - 0xc0]
    rbx = t373;

    // 0x141ed577c: imul rbx, rcx
    rbx = t374;

    // 0x141ed5791: sub rcx, rbx
    rcx = t375;

    // 0x141ed579e: add r14, rcx
    r14 = t376;

    // 0x141ed57a1: imul r14, qword ptr [rbp - 0x90]
    r14 = v11576;

    // 0x141ed57a9: add rbx, r15
    rbx = t377;

    // 0x141ed57b6: add rax, rbx
    rax = t378;

    // 0x141ed57b9: add rax, r14
    rax = t379;

    // 0x141ed57bc: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2673;

    // 0x141ed57ca: add rsi, qword ptr [rbp - 0x110]
    rsi = t380;

    // 0x141ed57db: add rax, rsi
    rax = t381;

    // 0x141ed57de: add rax, r11
    rax = t382;

    // 0x141ed57e8: mov rsi, rcx
    rsi = v11614;

    // 0x141ed57eb: sub r12, r10
    r12 = t383;

    // 0x141ed57f8: add rax, r12
    rax = t384;

    // 0x141ed57fb: imul rax, qword ptr [rbp - 0xc8]
    rax = v11676;

    // 0x141ed5803: sub r12, rax
    r12 = t385;

    // 0x141ed5810: add rcx, r12
    rcx = t386;

    // 0x141ed581b: add rdx, qword ptr [rbp - 0x118]
    rdx = t387;

    // 0x141ed5822: add rdx, rdi
    rdx = v11710;

    // 0x141ed5825: add rdx, r8
    rdx = t388;

    // 0x141ed5828: add rdx, r9
    rdx = t389;

    // 0x141ed582b: add rdx, r10
    rdx = t390;

    // 0x141ed582e: add rdx, rax
    rdx = t391;

    // 0x141ed5831: add rdx, rcx
    rdx = v11750;

    // 0x141ed583e: add rax, rdx
    rax = t392;

    // 0x141ed5841: add rax, qword ptr [rbp - 0x48]
    rax = t393;

    // 0x141ed5845: mov r12, rsi
    r12 = v11664;

    // 0x141ed584f: pop rbp
    rbp = v2057;

    // 0x1403bc030: mov rsp, r12
    rsp = v11784;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10743;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10756;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9725;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10439;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10965;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11002;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11139;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11241;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11270;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11606;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v11868;

    // 0x1401b0888: mov rdi, rcx
    rdi = v11812;

    // 0x1401b0895: mov rdx, rcx
    rdx = v11812;

    // 0x1401b0898: imul rdx, rax
    rdx = t394;

    // 0x1401b089c: mov rbx, rdx
    rbx = v11942;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t395;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v11942;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t396;

    // 0x1401b08aa: shr rbx, cl
    rbx = t397;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t398;

    // 0x1401b08b0: imul rbx, rax
    rbx = t399;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t400;

    // 0x1401b08c1: imul rax, rbx
    rax = t401;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t402;

    // 0x1401b08d2: xor rcx, rax
    rcx = t403;

    // 0x1401b08df: imul rax, rbx
    rax = t404;

    // 0x1401b08ed: xor r8, rax
    r8 = t405;

    // 0x1401b08fa: imul rax, rbx
    rax = t406;

    // 0x1401b0905: sub r9, rax
    r9 = t407;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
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
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t422;
    *(uint8_t*)0x7fff001fee96 = t423;
    *(uint8_t*)0x7fff001fee95 = t424;
    *(uint8_t*)0x7fff001fee94 = t425;
    *(uint8_t*)0x7fff001fee93 = t426;
    *(uint8_t*)0x7fff001fee92 = t427;
    *(uint8_t*)0x7fff001fee91 = t428;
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
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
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
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t450;
    *(uint8_t*)0x7fff001fef3e = t451;
    *(uint8_t*)0x7fff001fef3d = t452;
    *(uint8_t*)0x7fff001fef3c = t453;
    *(uint8_t*)0x7fff001fef3b = t454;
    *(uint8_t*)0x7fff001fef3a = t455;
    *(uint8_t*)0x7fff001fef39 = t456;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t457;
    *(uint8_t*)0x7fff001fef46 = t458;
    *(uint8_t*)0x7fff001fef45 = t459;
    *(uint8_t*)0x7fff001fef44 = t460;
    *(uint8_t*)0x7fff001fef43 = t461;
    *(uint8_t*)0x7fff001fef42 = t462;
    *(uint8_t*)0x7fff001fef41 = t463;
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
    *(uint8_t*)0x7fff001fef67 = t464;
    *(uint8_t*)0x7fff001fef66 = t465;
    *(uint8_t*)0x7fff001fef65 = t466;
    *(uint8_t*)0x7fff001fef64 = t467;
    *(uint8_t*)0x7fff001fef63 = t468;
    *(uint8_t*)0x7fff001fef62 = t469;
    *(uint8_t*)0x7fff001fef61 = t470;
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
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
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
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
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

    // 0x1404431bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bcf17d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bcf18e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ed3c8f: push rbp
    *(uint8_t*)0x7fff001fee37 = t464;
    *(uint8_t*)0x7fff001fee36 = t465;
    *(uint8_t*)0x7fff001fee35 = t466;
    *(uint8_t*)0x7fff001fee34 = t467;
    *(uint8_t*)0x7fff001fee33 = t468;
    *(uint8_t*)0x7fff001fee32 = t469;
    *(uint8_t*)0x7fff001fee31 = t470;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ed3ca7: mov ecx, eax
    *(bytes<0>*)<sym> = t492;

    // 0x141ed3ca9: and ecx, edi
    *(bytes<0>*)<sym> = t493;

    // 0x141ed3cae: lea ecx, [rax + 0x116c]
    *(bytes<0>*)<sym> = t494;

    // 0x141ed3cb4: and ecx, edi
    *(bytes<0>*)<sym> = t495;

    // 0x141ed3cc0: mov eax, edx
    *(bytes<0>*)<sym> = t496;

    // 0x141ed3cc2: and eax, edi
    *(bytes<0>*)<sym> = t497;

    // 0x141ed3cc6: cmp ecx, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x141ed3ccc: mov dword ptr [rbp - 0x30], r8d
    *(uint8_t*)0x7fff001fee03 = t499;
    *(uint8_t*)0x7fff001fee02 = t500;
    *(uint8_t*)0x7fff001fee01 = t501;
    *(uint32_t*)0x7fff001fee00 = v2799;

    // 0x141ed3cd0: mov eax, edx
    *(bytes<0>*)<sym> = t496;

    // 0x141ed3cd5: adc eax, 0
    *(bytes<0>*)<sym> = t502;

    // 0x141ed3cda: and edx, edi
    *(bytes<0>*)<sym> = t503;

    // 0x141ed3ce9: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t504;
    *(uint8_t*)0x7fff001fed9e = t505;
    *(uint8_t*)0x7fff001fed9d = t506;
    *(uint8_t*)0x7fff001fed9c = t507;
    *(uint8_t*)0x7fff001fed9b = t508;
    *(uint8_t*)0x7fff001fed9a = t509;
    *(uint8_t*)0x7fff001fed99 = t510;
    *(uint64_t*)0x7fff001fed98 = v2822;

    // 0x141ed3cf4: cmp edx, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x141ed3cf9: mov eax, edi
    *(bytes<0>*)<sym> = t512;

    // 0x141ed3cfe: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t513;
    *(uint8_t*)0x7fff001fee16 = t514;
    *(uint8_t*)0x7fff001fee15 = t515;
    *(uint8_t*)0x7fff001fee14 = t516;
    *(uint8_t*)0x7fff001fee13 = t517;
    *(uint8_t*)0x7fff001fee12 = t518;
    *(uint8_t*)0x7fff001fee11 = t519;
    *(uint64_t*)0x7fff001fee10 = v2914;

    // 0x141ed3d0e: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xd9;
    *(uint8_t*)0x7fff001fedb6 = 0x64;
    *(uint8_t*)0x7fff001fedb5 = 0xc2;
    *(uint8_t*)0x7fff001fedb4 = 0x45;
    *(uint8_t*)0x7fff001fedb3 = 0xf;
    *(uint8_t*)0x7fff001fedb2 = 0xd0;
    *(uint8_t*)0x7fff001fedb1 = 0xec;
    *(uint64_t*)0x7fff001fedb0 = v2955;

    // 0x141ed3d12: movzx eax, ax
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x141ed3d35: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xefdc6fd7ac6854a;

    // 0x141ed3d3e: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3012;

    // 0x141ed3d4e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x52d2166017dc6b10;

    // 0x141ed3d54: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3044;

    // 0x141ed3d65: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x52d2166017dc6b0f;

    // 0x141ed3d6b: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141ed3d7b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3090;

    // 0x141ed3d83: lea eax, [r9 + 0x1120]
    *(bytes<0>*)<sym> = t522;

    // 0x141ed3d8f: and eax, edi
    *(bytes<0>*)<sym> = t523;

    // 0x141ed3d91: cmp eax, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x141ed3d94: mov esi, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x141ed3d9a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t526;
    *(uint8_t*)0x7fff001fedd6 = t527;
    *(uint8_t*)0x7fff001fedd5 = t528;
    *(uint8_t*)0x7fff001fedd4 = t529;
    *(uint8_t*)0x7fff001fedd3 = t530;
    *(uint8_t*)0x7fff001fedd2 = t531;
    *(uint8_t*)0x7fff001fedd1 = t532;
    *(uint64_t*)0x7fff001fedd0 = v2864;

    // 0x141ed3d9e: adc esi, 0
    *(bytes<0>*)<sym> = t533;

    // 0x141ed3daa: and ebx, edi
    *(bytes<0>*)<sym> = t534;

    // 0x141ed3dac: cmp ebx, r14d
    *(bytes<0>*)<sym> = t535;

    // 0x141ed3daf: mov dword ptr [rbp - 0x28], r14d
    *(uint8_t*)0x7fff001fee0b = t536;
    *(uint8_t*)0x7fff001fee0a = t537;
    *(uint8_t*)0x7fff001fee09 = t538;
    *(uint32_t*)0x7fff001fee08 = v2834;

    // 0x141ed3db3: mov esi, r10d
    *(bytes<0>*)<sym> = t539;

    // 0x141ed3dba: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141ed3dc5: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xb9;
    *(uint8_t*)0x7fff001fed26 = 0xfd;
    *(uint8_t*)0x7fff001fed25 = 0x7b;
    *(uint8_t*)0x7fff001fed24 = 0xe7;
    *(uint8_t*)0x7fff001fed23 = 0xf5;
    *(uint8_t*)0x7fff001fed22 = 0x99;
    *(uint8_t*)0x7fff001fed21 = 0x94;
    *(uint64_t*)0x7fff001fed20 = v3214;

    // 0x141ed3dd1: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t540;
    *(uint8_t*)0x7fff001fedbe = t541;
    *(uint8_t*)0x7fff001fedbd = t542;
    *(uint8_t*)0x7fff001fedbc = t543;
    *(uint8_t*)0x7fff001fedbb = t544;
    *(uint8_t*)0x7fff001fedba = t545;
    *(uint8_t*)0x7fff001fedb9 = t546;
    *(uint64_t*)0x7fff001fedb8 = v3227;

    // 0x141ed3dda: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3240;

    // 0x141ed3de3: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t547;
    *(uint8_t*)0x7fff001fed36 = t548;
    *(uint8_t*)0x7fff001fed35 = t549;
    *(uint8_t*)0x7fff001fed34 = t550;
    *(uint8_t*)0x7fff001fed33 = t551;
    *(uint8_t*)0x7fff001fed32 = t552;
    *(uint8_t*)0x7fff001fed31 = t553;
    *(uint64_t*)0x7fff001fed30 = v3253;

    // 0x141ed3df2: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t554;
    *(uint8_t*)0x7fff001fec9e = t555;
    *(uint8_t*)0x7fff001fec9d = t556;
    *(uint8_t*)0x7fff001fec9c = t557;
    *(uint8_t*)0x7fff001fec9b = t558;
    *(uint8_t*)0x7fff001fec9a = t559;
    *(uint8_t*)0x7fff001fec99 = t560;
    *(uint64_t*)0x7fff001fec98 = v3266;

    // 0x141ed3e01: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3279;

    // 0x141ed3e0d: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3292;

    // 0x141ed3e1c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3305;

    // 0x141ed3e2b: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t561;
    *(uint8_t*)0x7fff001fec96 = t562;
    *(uint8_t*)0x7fff001fec95 = t563;
    *(uint8_t*)0x7fff001fec94 = t564;
    *(uint8_t*)0x7fff001fec93 = t565;
    *(uint8_t*)0x7fff001fec92 = t566;
    *(uint8_t*)0x7fff001fec91 = t567;
    *(uint64_t*)0x7fff001fec90 = v3318;

    // 0x141ed3e3a: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t568;
    *(uint8_t*)0x7fff001fec8e = t569;
    *(uint8_t*)0x7fff001fec8d = t570;
    *(uint8_t*)0x7fff001fec8c = t571;
    *(uint8_t*)0x7fff001fec8b = t572;
    *(uint8_t*)0x7fff001fec8a = t573;
    *(uint8_t*)0x7fff001fec89 = t574;
    *(uint64_t*)0x7fff001fec88 = v3331;

    // 0x141ed3e49: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t575;
    *(uint8_t*)0x7fff001fed56 = t576;
    *(uint8_t*)0x7fff001fed55 = t577;
    *(uint8_t*)0x7fff001fed54 = t578;
    *(uint8_t*)0x7fff001fed53 = t579;
    *(uint8_t*)0x7fff001fed52 = t580;
    *(uint8_t*)0x7fff001fed51 = t581;
    *(uint64_t*)0x7fff001fed50 = v3344;

    // 0x141ed3e58: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = t582;
    *(uint8_t*)0x7fff001fec86 = t583;
    *(uint8_t*)0x7fff001fec85 = t584;
    *(uint8_t*)0x7fff001fec84 = t585;
    *(uint8_t*)0x7fff001fec83 = t586;
    *(uint8_t*)0x7fff001fec82 = t587;
    *(uint8_t*)0x7fff001fec81 = t588;
    *(uint64_t*)0x7fff001fec80 = v3357;

    // 0x141ed3e64: movzx ecx, si
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x141ed3efb: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3412;

    // 0x141ed3f24: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3508;

    // 0x141ed3f35: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed3f43: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141ed3f6f: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3686;

    // 0x141ed3f92: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x141ed3fbe: add eax, 0x1a
    *(bytes<0>*)<sym> = t591;

    // 0x141ed3fc6: and eax, edi
    *(bytes<0>*)<sym> = t592;

    // 0x141ed3fcc: cmp eax, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x141ed3fcf: mov edx, r15d
    *(bytes<0>*)<sym> = t594;

    // 0x141ed3fd2: adc edx, 0
    *(bytes<0>*)<sym> = t595;

    // 0x141ed3fdf: and r11d, edi
    *(bytes<0>*)<sym> = t596;

    // 0x141ed3fe2: cmp r11d, r14d
    *(bytes<0>*)<sym> = t597;

    // 0x141ed3fe9: mov edx, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x141ed3ff0: movzx edx, dx
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x141ed4018: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141ed4083: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3919;

    // 0x141ed4108: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed413b: lea eax, [rbx + 0x12]
    *(bytes<0>*)<sym> = t601;

    // 0x141ed4143: and eax, edi
    *(bytes<0>*)<sym> = t602;

    // 0x141ed4145: cmp eax, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x141ed414c: mov edx, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x141ed414f: adc edx, 0
    *(bytes<0>*)<sym> = t605;

    // 0x141ed415c: and r10d, edi
    *(bytes<0>*)<sym> = t606;

    // 0x141ed415f: cmp r10d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t607;

    // 0x141ed4166: mov edx, edi
    *(bytes<0>*)<sym> = t608;

    // 0x141ed4171: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4351;

    // 0x141ed4178: movzx edx, dx
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x141ed4194: mov dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141ed41a1: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4414;

    // 0x141ed41d0: lea r9d, [rbx + 0x10]
    *(bytes<0>*)<sym> = t611;

    // 0x141ed41d9: and r9d, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x141ed41de: cmp r9d, 0x10
    *(bytes<0>*)<sym> = t613;

    // 0x141ed41e5: lea edx, [rcx + r8]
    *(bytes<0>*)<sym> = t614;

    // 0x141ed41f6: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t615;

    // 0x141ed4200: and r11d, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x141ed4203: add r11d, edi
    *(bytes<0>*)<sym> = t617;

    // 0x141ed4231: lea ecx, [rbx + 0x11]
    *(bytes<0>*)<sym> = t618;

    // 0x141ed4239: and ecx, esi
    *(bytes<0>*)<sym> = t619;

    // 0x141ed423b: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t620;

    // 0x141ed423e: mov r15d, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x141ed4244: adc r15d, 0
    *(bytes<0>*)<sym> = t621;

    // 0x141ed4252: and r12d, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141ed4255: cmp r12d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t623;

    // 0x141ed4261: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ed4268: mov eax, r15d
    *(bytes<0>*)<sym> = t624;

    // 0x141ed4273: movzx eax, ax
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x141ed428f: lea eax, [rbx + rsi]
    *(bytes<0>*)<sym> = t627;

    // 0x141ed4297: and eax, edx
    *(bytes<0>*)<sym> = t628;

    // 0x141ed42c5: cmp eax, esi
    *(bytes<0>*)<sym> = t629;

    // 0x141ed42cb: add edi, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x141ed42da: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t631;

    // 0x141ed42fd: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t632;
    *(uint8_t*)0x7fff001fecbe = t633;
    *(uint8_t*)0x7fff001fecbd = t634;
    *(uint8_t*)0x7fff001fecbc = t635;
    *(uint8_t*)0x7fff001fecbb = t636;
    *(uint8_t*)0x7fff001fecba = t637;
    *(uint8_t*)0x7fff001fecb9 = t638;
    *(uint64_t*)0x7fff001fecb8 = v4869;

    // 0x141ed430b: mov byte ptr [rbp - 5], cl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141ed430e: and esi, r14d
    *(bytes<0>*)<sym> = t639;

    // 0x141ed4311: add esi, r15d
    *(bytes<0>*)<sym> = t640;

    // 0x141ed4331: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4766;

    // 0x141ed434f: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141ed43a6: mov word ptr [rcx + rax], dx
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint16_t*)0x7fff001fedf0 = 0x0;

    // 0x141ed43ce: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x141ed43e2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x18;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5116;

    // 0x141ed43fe: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5198;

    // 0x141ed4430: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed443a: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xffc00008;

    // 0x141ed4441: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x3ffff8;

    // 0x141ed4446: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5260;

    // 0x141ed4489: cmp r14d, 0x3fff01
    *(bytes<0>*)<sym> = 0x60;

    // 0x141ed449a: cmp edx, r15d
    *(bytes<0>*)<sym> = 0xffffffa0;

    // 0x141ed44b6: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5510;

    // 0x141ed44bd: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x141ed44ca: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ed45aa: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5667;

    // 0x141ed45d3: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5773;

    // 0x141ed45ea: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5884;

    // 0x141ed4601: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5911;

    // 0x141ed4612: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141ed465d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed466a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6043;

    // 0x141ed470f: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x6d;
    *(uint8_t*)0x7fff001fecd5 = 0xd3;
    *(uint8_t*)0x7fff001fecd4 = 0xb9;
    *(uint8_t*)0x7fff001fecd3 = 0x8d;
    *(uint8_t*)0x7fff001fecd2 = 0x99;
    *(uint8_t*)0x7fff001fecd1 = 0x85;
    *(uint64_t*)0x7fff001fecd0 = v6241;

    // 0x141ed4743: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v6294;

    // 0x141ed47b2: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed47bb: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed47f7: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x8e;
    *(uint8_t*)0x7fff001fece6 = 0xb3;
    *(uint8_t*)0x7fff001fece5 = 0xbb;
    *(uint8_t*)0x7fff001fece4 = 0xd0;
    *(uint8_t*)0x7fff001fece3 = 0xf;
    *(uint8_t*)0x7fff001fece2 = 0xa5;
    *(uint8_t*)0x7fff001fece1 = 0x2;
    *(uint64_t*)0x7fff001fece0 = v6502;

    // 0x141ed4832: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x1b;
    *(uint8_t*)0x7fff001fece9 = 0x8;
    *(uint64_t*)0x7fff001fece8 = v6612;

    // 0x141ed4916: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t641;
    *(uint8_t*)0x7fff001fecc6 = t642;
    *(uint8_t*)0x7fff001fecc5 = t643;
    *(uint8_t*)0x7fff001fecc4 = t644;
    *(uint8_t*)0x7fff001fecc3 = t645;
    *(uint8_t*)0x7fff001fecc2 = t646;
    *(uint8_t*)0x7fff001fecc1 = t647;
    *(uint64_t*)0x7fff001fecc0 = v6871;

    // 0x141ed496c: cmp r10, rax
    *(bytes<0>*)<sym> = t648;

    // 0x141ed4977: and eax, esi
    *(bytes<0>*)<sym> = t649;

    // 0x141ed497c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t650;
    *(uint8_t*)0x7fff001fedce = t651;
    *(uint8_t*)0x7fff001fedcd = t652;
    *(uint8_t*)0x7fff001fedcc = t653;
    *(uint8_t*)0x7fff001fedcb = t654;
    *(uint8_t*)0x7fff001fedca = t655;
    *(uint8_t*)0x7fff001fedc9 = t656;
    *(uint64_t*)0x7fff001fedc8 = v6988;

    // 0x141ed49c1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7066;

    // 0x141ed49dc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7110;

    // 0x141ed4a7f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t657;
    *(uint8_t*)0x7fff001fecf6 = t658;
    *(uint8_t*)0x7fff001fecf5 = t659;
    *(uint8_t*)0x7fff001fecf4 = t660;
    *(uint8_t*)0x7fff001fecf3 = t661;
    *(uint8_t*)0x7fff001fecf2 = t662;
    *(uint8_t*)0x7fff001fecf1 = t663;
    *(uint64_t*)0x7fff001fecf0 = v7291;

    // 0x141ed4ac2: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t664;
    *(uint8_t*)0x7fff001fed86 = t665;
    *(uint8_t*)0x7fff001fed85 = t666;
    *(uint8_t*)0x7fff001fed84 = t667;
    *(uint8_t*)0x7fff001fed83 = t668;
    *(uint8_t*)0x7fff001fed82 = t669;
    *(uint8_t*)0x7fff001fed81 = t670;
    *(uint64_t*)0x7fff001fed80 = v7371;

    // 0x141ed4b1b: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t671;
    *(uint8_t*)0x7fff001fecfe = t672;
    *(uint8_t*)0x7fff001fecfd = t673;
    *(uint8_t*)0x7fff001fecfc = t674;
    *(uint8_t*)0x7fff001fecfb = t675;
    *(uint8_t*)0x7fff001fecfa = t676;
    *(uint8_t*)0x7fff001fecf9 = t677;
    *(uint64_t*)0x7fff001fecf8 = v7480;

    // 0x141ed4b4d: movzx ecx, dil
    *(bytes<0>*)<sym> = t678;
    *(bytes<0>*)<sym> = t679;

    // 0x141ed4b51: and edx, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x141ed4b56: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t681;
    *(uint8_t*)0x7fff001fee0e = t682;
    *(uint8_t*)0x7fff001fee0d = t683;
    *(uint8_t*)0x7fff001fee0c = t684;
    *(uint8_t*)0x7fff001fee0b = t685;
    *(uint8_t*)0x7fff001fee0a = t686;
    *(uint8_t*)0x7fff001fee09 = t687;
    *(uint64_t*)0x7fff001fee08 = v7547;

    // 0x141ed4b64: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t688;
    *(uint8_t*)0x7fff001fed5e = t689;
    *(uint8_t*)0x7fff001fed5d = t690;
    *(uint8_t*)0x7fff001fed5c = t691;
    *(uint8_t*)0x7fff001fed5b = t692;
    *(uint8_t*)0x7fff001fed5a = t693;
    *(uint8_t*)0x7fff001fed59 = t694;
    *(uint64_t*)0x7fff001fed58 = v7578;

    // 0x141ed4c36: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7829;

    // 0x141ed4c7f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7916;

    // 0x141ed4c97: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7940;

    // 0x141ed4cca: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x74;
    *(uint8_t*)0x7fff001fed66 = 0xc7;
    *(uint8_t*)0x7fff001fed65 = 0xd;
    *(uint8_t*)0x7fff001fed64 = 0x47;
    *(uint8_t*)0x7fff001fed63 = 0x44;
    *(uint8_t*)0x7fff001fed62 = 0x95;
    *(uint8_t*)0x7fff001fed61 = 0x6d;
    *(uint64_t*)0x7fff001fed60 = v8011;

    // 0x141ed4d0a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8092;

    // 0x141ed4d65: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8194;

    // 0x141ed4e38: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v8438;

    // 0x141ed4e89: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2a8e62c04ea69309;

    // 0x141ed4f12: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8605;

    // 0x141ed4f1c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t695;
    *(uint8_t*)0x7fff001fedee = t696;
    *(uint8_t*)0x7fff001feded = t697;
    *(uint8_t*)0x7fff001fedec = t698;
    *(uint8_t*)0x7fff001fedeb = t699;
    *(uint8_t*)0x7fff001fedea = t700;
    *(uint8_t*)0x7fff001fede9 = t701;
    *(uint64_t*)0x7fff001fede8 = v8729;

    // 0x141ed4f70: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t702;
    *(uint8_t*)0x7fff001fed7e = t703;
    *(uint8_t*)0x7fff001fed7d = t704;
    *(uint8_t*)0x7fff001fed7c = t705;
    *(uint8_t*)0x7fff001fed7b = t706;
    *(uint8_t*)0x7fff001fed7a = t707;
    *(uint8_t*)0x7fff001fed79 = t708;
    *(uint64_t*)0x7fff001fed78 = v8801;

    // 0x141ed4f82: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t709;
    *(uint8_t*)0x7fff001fed76 = t710;
    *(uint8_t*)0x7fff001fed75 = t711;
    *(uint8_t*)0x7fff001fed74 = t712;
    *(uint8_t*)0x7fff001fed73 = t685;
    *(uint8_t*)0x7fff001fed72 = t686;
    *(uint8_t*)0x7fff001fed71 = t687;
    *(uint64_t*)0x7fff001fed70 = v8826;

    // 0x141ed4faa: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t713;
    *(uint8_t*)0x7fff001fedbe = t714;
    *(uint8_t*)0x7fff001fedbd = t715;
    *(uint8_t*)0x7fff001fedbc = t716;
    *(uint8_t*)0x7fff001fedbb = t717;
    *(uint8_t*)0x7fff001fedba = t718;
    *(uint8_t*)0x7fff001fedb9 = t719;
    *(uint64_t*)0x7fff001fedb8 = v8888;

    // 0x141ed4fb6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8905;

    // 0x141ed4fc0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8923;

    // 0x141ed500d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed5013: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1acdc1;

    // 0x141ed504c: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed505a: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed506b: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x309633;

    // 0x141ed50be: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t720;
    *(uint8_t*)0x7fff001fed16 = t721;
    *(uint8_t*)0x7fff001fed15 = t722;
    *(uint8_t*)0x7fff001fed14 = t723;
    *(uint8_t*)0x7fff001fed13 = t724;
    *(uint8_t*)0x7fff001fed12 = t725;
    *(uint8_t*)0x7fff001fed11 = t726;
    *(uint64_t*)0x7fff001fed10 = v9347;

    // 0x141ed5133: movzx ecx, sil
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x141ed5142: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9408;

    // 0x141ed5149: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9505;

    // 0x141ed516d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v9552;

    // 0x141ed5316: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10051;

    // 0x141ed531a: or qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8438;

    // 0x141ed533b: cmp dword ptr [rbp - 0xe4], eax
    *(bytes<0>*)<sym> = 0xffc00008;

    // 0x141ed5348: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffc00008;

    // 0x141ed5373: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x141ed537e: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0xff;

    // 0x141ed538f: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x141ed53ae: mov qword ptr [rdx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v10286;

    // 0x141ed53ba: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3fff01;

    // 0x141ed5408: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t729;
    *(uint8_t*)0x7fff001fedce = t730;
    *(uint8_t*)0x7fff001fedcd = t731;
    *(uint8_t*)0x7fff001fedcc = t732;
    *(uint8_t*)0x7fff001fedcb = t733;
    *(uint8_t*)0x7fff001fedca = t734;
    *(uint8_t*)0x7fff001fedc9 = t735;
    *(uint64_t*)0x7fff001fedc8 = v10449;

    // 0x141ed5495: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed549f: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0xffffff80;

    // 0x141ed54cc: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed54da: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t736;
    *(uint8_t*)0x7fff001fee46 = t737;
    *(uint8_t*)0x7fff001fee45 = t738;
    *(uint8_t*)0x7fff001fee44 = t739;
    *(uint8_t*)0x7fff001fee43 = t740;
    *(uint8_t*)0x7fff001fee42 = t741;
    *(uint8_t*)0x7fff001fee41 = t742;
    *(uint64_t*)0x7fff001fee40 = v10730;

    // 0x141ed54e4: mov qword ptr [r15 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t743;
    *(uint8_t*)0x7fff001fee4e = t744;
    *(uint8_t*)0x7fff001fee4d = t745;
    *(uint8_t*)0x7fff001fee4c = t746;
    *(uint8_t*)0x7fff001fee4b = t747;
    *(uint8_t*)0x7fff001fee4a = t748;
    *(uint8_t*)0x7fff001fee49 = t749;
    *(uint64_t*)0x7fff001fee48 = v10743;

    // 0x141ed54ec: mov qword ptr [r15 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10756;

    // 0x141ed54f0: mov qword ptr [r15 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t750;
    *(uint8_t*)0x7fff001fee96 = t751;
    *(uint8_t*)0x7fff001fee95 = t752;
    *(uint8_t*)0x7fff001fee94 = t753;
    *(uint8_t*)0x7fff001fee93 = t754;
    *(uint8_t*)0x7fff001fee92 = t755;
    *(uint8_t*)0x7fff001fee91 = t756;
    *(uint64_t*)0x7fff001fee90 = v9725;

    // 0x141ed54f4: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t757;
    *(uint8_t*)0x7fff001feece = t758;
    *(uint8_t*)0x7fff001feecd = t759;
    *(uint8_t*)0x7fff001feecc = t760;
    *(uint8_t*)0x7fff001feecb = t761;
    *(uint8_t*)0x7fff001feeca = t762;
    *(uint8_t*)0x7fff001feec9 = t763;
    *(uint64_t*)0x7fff001feec8 = v10439;

    // 0x141ed556a: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t764;
    *(uint8_t*)0x7fff001fef36 = t765;
    *(uint8_t*)0x7fff001fef35 = t766;
    *(uint8_t*)0x7fff001fef34 = t767;
    *(uint8_t*)0x7fff001fef33 = t768;
    *(uint8_t*)0x7fff001fef32 = t769;
    *(uint8_t*)0x7fff001fef31 = t770;
    *(uint64_t*)0x7fff001fef30 = v10965;

    // 0x141ed5590: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t771;
    *(uint8_t*)0x7fff001fef3e = t772;
    *(uint8_t*)0x7fff001fef3d = t773;
    *(uint8_t*)0x7fff001fef3c = t774;
    *(uint8_t*)0x7fff001fef3b = t775;
    *(uint8_t*)0x7fff001fef3a = t776;
    *(uint8_t*)0x7fff001fef39 = t777;
    *(uint64_t*)0x7fff001fef38 = v11002;

    // 0x141ed55f5: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t778;
    *(uint8_t*)0x7fff001fef66 = t779;
    *(uint8_t*)0x7fff001fef65 = t780;
    *(uint8_t*)0x7fff001fef64 = t781;
    *(uint8_t*)0x7fff001fef63 = t782;
    *(uint8_t*)0x7fff001fef62 = t783;
    *(uint8_t*)0x7fff001fef61 = t784;
    *(uint64_t*)0x7fff001fef60 = v11139;

    // 0x141ed5640: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t785;
    *(uint8_t*)0x7fff001fef96 = t786;
    *(uint8_t*)0x7fff001fef95 = t787;
    *(uint8_t*)0x7fff001fef94 = t788;
    *(uint8_t*)0x7fff001fef93 = t789;
    *(uint8_t*)0x7fff001fef92 = t790;
    *(uint8_t*)0x7fff001fef91 = t791;
    *(uint64_t*)0x7fff001fef90 = v11241;

    // 0x141ed5665: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t792;
    *(uint8_t*)0x7fff001fef9e = t793;
    *(uint8_t*)0x7fff001fef9d = t794;
    *(uint8_t*)0x7fff001fef9c = t795;
    *(uint8_t*)0x7fff001fef9b = t796;
    *(uint8_t*)0x7fff001fef9a = t797;
    *(uint8_t*)0x7fff001fef99 = t798;
    *(uint64_t*)0x7fff001fef98 = v11270;

    // 0x141ed57c3: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t799;
    *(uint8_t*)0x7fff001fefb6 = t800;
    *(uint8_t*)0x7fff001fefb5 = t801;
    *(uint8_t*)0x7fff001fefb4 = t802;
    *(uint8_t*)0x7fff001fefb3 = t803;
    *(uint8_t*)0x7fff001fefb2 = t804;
    *(uint8_t*)0x7fff001fefb1 = t805;
    *(uint64_t*)0x7fff001fefb0 = v11606;

    // 0x141ed57e1: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t806;
    *(uint8_t*)0x7fff001fefde = t807;
    *(uint8_t*)0x7fff001fefdd = t808;
    *(uint8_t*)0x7fff001fefdc = t809;
    *(uint8_t*)0x7fff001fefdb = t810;
    *(uint8_t*)0x7fff001fefda = t811;
    *(uint8_t*)0x7fff001fefd9 = t812;
    *(uint64_t*)0x7fff001fefd8 = v11645;

    // 0x1403bc033: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x1403bc038;

    // 0x1403bc040: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x1403bc044;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t813;
    *(uint8_t*)0x7fff001feff6 = t814;
    *(uint8_t*)0x7fff001feff5 = t815;
    *(uint8_t*)0x7fff001feff4 = t816;
    *(uint8_t*)0x7fff001feff3 = t817;
    *(uint8_t*)0x7fff001feff2 = t818;
    *(uint8_t*)0x7fff001feff1 = t819;
    *(uint64_t*)0x7fff001feff0 = v11832;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t820;
    *(uint8_t*)0x7fff001fefee = t821;
    *(uint8_t*)0x7fff001fefed = t822;
    *(uint8_t*)0x7fff001fefec = t823;
    *(uint8_t*)0x7fff001fefeb = t824;
    *(uint8_t*)0x7fff001fefea = t825;
    *(uint8_t*)0x7fff001fefe9 = t826;
    *(uint64_t*)0x7fff001fefe8 = v11864;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t827;
    *(uint8_t*)0x7fff001fefe6 = t828;
    *(uint8_t*)0x7fff001fefe5 = t829;
    *(uint8_t*)0x7fff001fefe4 = t830;
    *(uint8_t*)0x7fff001fefe3 = t831;
    *(uint8_t*)0x7fff001fefe2 = t832;
    *(uint8_t*)0x7fff001fefe1 = t833;
    *(uint64_t*)0x7fff001fefe0 = v11862;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xf83d92477abaa4de: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t834;
    *(uint8_t*)0x9732b2112b523654 = t834;

    // 0xf83d92477abaa4e0: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t835;
    *(uint8_t*)0x9732b2112b523654 = t835;

    // 0xf83d92477abaa4e2: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t836;
    *(uint8_t*)0x9732b2112b523654 = t836;

    // 0xf83d92477abaa4e4: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t837;
    *(uint8_t*)0x9732b2112b523654 = t837;

    // 0xf83d92477abaa4e6: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t838;
    *(uint8_t*)0x9732b2112b523654 = t838;

    // 0xf83d92477abaa4e8: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t839;
    *(uint8_t*)0x9732b2112b523654 = t839;

    // 0xf83d92477abaa4ea: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t840;
    *(uint8_t*)0x9732b2112b523654 = t840;

    // 0xf83d92477abaa4ec: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t841;
    *(uint8_t*)0x9732b2112b523654 = t841;

    // 0xf83d92477abaa4ee: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t842;
    *(uint8_t*)0x9732b2112b523654 = t842;

    // 0xf83d92477abaa4f0: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t843;
    *(uint8_t*)0x9732b2112b523654 = t843;

    // 0xf83d92477abaa4f2: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t844;
    *(uint8_t*)0x9732b2112b523654 = t844;

    // 0xf83d92477abaa4f4: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t845;
    *(uint8_t*)0x9732b2112b523654 = t845;

    // 0xf83d92477abaa4f6: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t846;
    *(uint8_t*)0x9732b2112b523654 = t846;

    // 0xf83d92477abaa4f8: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t847;
    *(uint8_t*)0x9732b2112b523654 = t847;

    // 0xf83d92477abaa4fa: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t848;
    *(uint8_t*)0x9732b2112b523654 = t848;

    // 0xf83d92477abaa4fc: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t849;
    *(uint8_t*)0x9732b2112b523654 = t849;

    // 0xf83d92477abaa4fe: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t850;
    *(uint8_t*)0x9732b2112b523654 = t850;

    // 0xf83d92477abaa500: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t851;
    *(uint8_t*)0x9732b2112b523654 = t851;

    // 0xf83d92477abaa502: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t852;
    *(uint8_t*)0x9732b2112b523654 = t852;

    // 0xf83d92477abaa504: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t853;
    *(uint8_t*)0x9732b2112b523654 = t853;

    // 0xf83d92477abaa506: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t854;
    *(uint8_t*)0x9732b2112b523654 = t854;

    // 0xf83d92477abaa508: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t855;
    *(uint8_t*)0x9732b2112b523654 = t855;

    // 0xf83d92477abaa50a: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t856;
    *(uint8_t*)0x9732b2112b523654 = t856;

    // 0xf83d92477abaa50c: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t857;
    *(uint8_t*)0x9732b2112b523654 = t857;

    // 0xf83d92477abaa50e: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t858;
    *(uint8_t*)0x9732b2112b523654 = t858;

    // 0xf83d92477abaa510: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t859;
    *(uint8_t*)0x9732b2112b523654 = t859;

    // 0xf83d92477abaa512: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t860;
    *(uint8_t*)0x9732b2112b523654 = t860;

    // 0xf83d92477abaa514: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t861;
    *(uint8_t*)0x9732b2112b523654 = t861;

    // 0xf83d92477abaa516: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t862;
    *(uint8_t*)0x9732b2112b523654 = t862;

    // 0xf83d92477abaa518: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t863;
    *(uint8_t*)0x9732b2112b523654 = t863;

    // 0xf83d92477abaa51a: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t864;
    *(uint8_t*)0x9732b2112b523654 = t864;

    // 0xf83d92477abaa51c: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t865;
    *(uint8_t*)0x9732b2112b523654 = t865;

    // 0xf83d92477abaa51e: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t866;
    *(uint8_t*)0x9732b2112b523654 = t866;

    // 0xf83d92477abaa520: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t867;
    *(uint8_t*)0x9732b2112b523654 = t867;

    // 0xf83d92477abaa522: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t868;
    *(uint8_t*)0x9732b2112b523654 = t868;

    // 0xf83d92477abaa524: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t869;
    *(uint8_t*)0x9732b2112b523654 = t869;

    // 0xf83d92477abaa526: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t870;
    *(uint8_t*)0x9732b2112b523654 = t870;

    // 0xf83d92477abaa528: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t871;
    *(uint8_t*)0x9732b2112b523654 = t871;

    // 0xf83d92477abaa52a: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t872;
    *(uint8_t*)0x9732b2112b523654 = t872;

    // 0xf83d92477abaa52c: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t873;
    *(uint8_t*)0x9732b2112b523654 = t873;

    // 0xf83d92477abaa52e: add byte ptr [rax], al
    *(uint8_t*)0x9732b2112b523654 = t874;
    *(uint8_t*)0x9732b2112b523654 = t874;
```
