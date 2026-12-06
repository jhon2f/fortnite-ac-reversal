# Devirtualized pseudocode — chain bdll_180393219

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180393219` |
| seed | `0xa6e93bfb6814b2f` |
| insns_emulated | `1369` |
| expected_insns | `1160` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1220 |
| raw mem_writes | 1463 |
| stmts after lifting | 2683 |
| constant-only writes before fold | 1531 |
| constant-only writes after fold  | 1531 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 818 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xfcf5b5687199eb9c
   r13 = 0x18f2e14
   rsp = 0x7fff001fef80
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2830 & v2828)
    t2 = (0x60 + v2826)
    t3 = (v2841 >> 0x27)
    t4 = (v2839 & v2828)
    t5 = zext<?>(v2865)
    t6 = zext<?>(v2868)
    t7 = (v2869 << 0x27)
    t8 = (v2850 - v2884)
    t9 = (v2886 + v2877)
   t10 = (v2826 + v2906)
   t11 = (v2908 & v2828)
   t12 = zext<?>(v2936)
   t13 = zext<?>(v2939)
   t14 = (v2940 << 0x27)
   t15 = (v2948 | v2921)
   t16 = (v3017 - v2955)
   t17 = (0x70 + v2826)
   t18 = (v3031 & v2828)
   t19 = zext<?>(v3193)
   t20 = zext<?>(v3209)
   t21 = (v3210 << 0x27)
   t22 = (v3218 | v3033)
   t23 = (v3336 - v3265)
   t24 = (v3265 - v2955)
   t25 = (v3357 - v3027)
   t26 = (v3027 + v2955)
   t27 = (v3635 + v3365)
   t28 = (v3655 + v3653)
   t29 = (v3657 & v3659)
   t30 = zext<?>(v3676)
   t31 = zext<?>(v3679)
   t32 = (v3680 << 0x27)
   t33 = (v3701 | v3661)
   t34 = (v3717 - v3708)
   t35 = (v3746 - v3748)
   t36 = (v3930 + v3748)
   t37 = (v3937 - v3919)
   t38 = (v3953 + v3945)
   t39 = (v4000 - v3992)
   t40 = (v3655 + v4034)
   t41 = (v4036 & v3846)
   t42 = zext<?>(v4055)
   t43 = (v4056 << 0x27)
   t44 = (v4064 | v4038)
   t45 = (v3996 - v4071)
   t46 = (v4178 - v4086)
   t47 = (v4202 - v4099)
   t48 = (v3992 + v3919)
   t49 = (v4801 + v4799)
   t50 = concat(extract<63:8>(v4801), 0x1)
   t51 = (v4874 + v4210)
   t52 = (v5490 ^ v5486)
   t53 = (v5492 * v5486)
   t54 = (v5503 >> 0x3c)
   t55 = (v5512 >> 0x20)
   t56 = (v5514 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
   t57 = (v5521 ^ v5499)
   t58 = (v5537 ^ v5535)
   t59 = (v5539 * v5535)
   t60 = (v5550 >> 0x3c)
   t61 = (v5559 >> 0x20)
   t62 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
   t63 = (v5528 * v5486)
   t64 = (v5568 ^ v5546)
   t65 = (v5579 * v5535)
   t66 = (v5586 ^ v5575)
   t67 = concat(0x0, ((v5664 == 1) ? 0x1 : 0x0))
   t68 = (v5683 ^ v5681)
   t69 = (v5685 * v5681)
   t70 = (v5696 >> 0x3c)
   t71 = (v5705 >> 0x20)
   t72 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t73 = (v5714 ^ v5692)
   t74 = (v5721 * v5681)
   t75 = (v5728 ^ v5575)
   t76 = concat(0x0, ((v5747 == 1) ? 0x1 : 0x0))
   t77 = (v5757 ^ v5755)
   t78 = (v5759 * v5755)
   t79 = (v5770 >> 0x3c)
   t80 = (v5779 >> 0x20)
   t81 = (v5781 >> (zext<64>(extract<7:0>(v5772)) & 0x3f))
   t82 = (v5788 ^ v5766)
   t83 = (v5795 * v5755)
   t84 = zext<?>(v5806)
   t85 = concat(extract<63:8>(v5807), (((v5664 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v5807), ((((v5664 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & 0x1))
   t87 = (v5802 ^ v5575)
   t88 = concat(0x0, ((v5845 == 1) ? 0x1 : 0x0))
   t89 = (v5488 ^ v5856)
   t90 = (v5858 * v5856)
   t91 = (v5869 >> 0x3c)
   t92 = (v5878 >> 0x20)
   t93 = (v5880 >> (zext<64>(extract<7:0>(v5871)) & 0x3f))
   t94 = (v5887 ^ v5865)
   t95 = (v5894 * v5856)
   t96 = (v5901 ^ v5575)
   t97 = (v5912 - v5638)
   t98 = (v5928 + v5920)
   t99 = zext<?>(v5939)
  t100 = zext<?>(v5942)
  t101 = (v5930 * v5943)
  t102 = (v5961 + v5638)
  t103 = -(v5965)
  t104 = (v5990 * v3061)
  t105 = (v6003 ^ v6001)
  t106 = (v6005 * v6001)
  t107 = (v6016 >> 0x3c)
  t108 = (v6025 >> 0x20)
  t109 = (v6027 >> (zext<64>(extract<7:0>(v6018)) & 0x3f))
  t110 = (v6041 + v5980)
  t111 = (v6034 ^ v6012)
  t112 = (v6051 * v6001)
  t113 = (v6064 ^ v6062)
  t114 = (v6066 * v6062)
  t115 = (v6077 >> 0x3c)
  t116 = (v6086 >> 0x20)
  t117 = (v6088 >> (zext<64>(extract<7:0>(v6079)) & 0x3f))
  t118 = (v6095 ^ v6073)
  t119 = (v6102 * v6062)
  t120 = (v6109 ^ v6058)
  t121 = concat(0x0, ((v6194 == 0) ? 0x1 : 0x0))
  t122 = (v6207 ^ v6205)
  t123 = (v6209 * v6205)
  t124 = (v6220 >> 0x3c)
  t125 = (v6229 >> 0x20)
  t126 = (v6231 >> (zext<64>(extract<7:0>(v6222)) & 0x3f))
  t127 = (v6238 ^ v6216)
  t128 = (v6245 * v6205)
  t129 = (v6252 ^ v6058)
  t130 = concat(0x0, ((v6278 == 0) ? 0x1 : 0x0))
  t131 = (v5997 ^ v6289)
  t132 = (v6291 * v6289)
  t133 = (v6302 >> 0x3c)
  t134 = (v6311 >> 0x20)
  t135 = (v6313 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
  t136 = (v6320 ^ v6298)
  t137 = (v6327 * v6289)
  t138 = (v6334 ^ v6058)
  t139 = zext<?>(v6345)
  t140 = zext<?>(v6348)
  t141 = concat(0x0, ((v6371 == 0) ? 0x1 : 0x0))
  t142 = zext<?>(v6375)
  t143 = (v6464 - v5961)
  t144 = (v6488 + v6480)
  t145 = (v6506 + v5965)
  t146 = (v6530 + v6522)
  t147 = zext<?>(v6540)
  t148 = -(v6688)
  t149 = (v6688 * v6818)
  t150 = (v6984 + v6994)
  t151 = (v7016 - v7010)
  t152 = (v7033 - v7010)
  t153 = (v7059 * v5943)
  t154 = (v7051 - v7061)
  t155 = (v7073 + v7065)
  t156 = (v7041 + v7061)
  t157 = (v7043 - v7061)
  t158 = (v7365 - v7356)
  t159 = (v7356 + v7375)
  t160 = (v7389 - v7379)
  t161 = (v7404 + v7396)
  t162 = (v7375 + v7414)
  t163 = (v7367 - v7418)
  t164 = (v7426 * v7451)
  t165 = (v7379 + v7414)
  t166 = (v7457 + v7453)
  t167 = (v7444 - v7379)
  t168 = -(v7379)
  t169 = (v7537 * v7363)
  t170 = (v7539 - v7379)
  t171 = (v7551 - v7414)
  t172 = (v7561 - v7414)
  t173 = (v7543 - v7414)
  t174 = (v7553 - v7453)
  t175 = (v7563 - v7453)
  t176 = (v7571 - v7453)
  t177 = (v7696 | v5625)
  t178 = (v7707 * v7709)
  t179 = (v7689 | v7698)
  t180 = (v7715 * v7709)
  t181 = (v7739 * v7735)
  t182 = (v7741 + v7711)
  t183 = (v7753 * v7709)
  t184 = (v7735 * v7705)
  t185 = (v7759 + v7755)
  t186 = -(v7833)
  t187 = -(v7847)
  t188 = (v7987 * v7965)
  t189 = (v7994 + v7941)
  t190 = zext<?>(v8093)
  t191 = concat(extract<63:8>(v8094), (((v5845 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
  t192 = concat(extract<63:8>(v8094), ((((v5845 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & v3014))
  t193 = zext<?>(v8111)
  t194 = zext<?>(v8116)
  t195 = zext<?>(v8131)
  t196 = zext<?>(v8136)
  t197 = concat(extract<63:8>(v8134), (((v6371 == 0) ? 0x1 : 0x0) | ((v6278 == 0) ? 0x1 : 0x0)))
  t198 = zext<?>(v8146)
  t199 = concat(extract<63:8>(v8149), (((v6194 == 0) ? 0x1 : 0x0) | (((v6371 == 0) ? 0x1 : 0x0) | ((v6278 == 0) ? 0x1 : 0x0))))
  t200 = zext<?>(v8159)
  t201 = zext<?>(v8344)
  t202 = zext<?>(v8352)
  t203 = (v8652 * v7698)
  t204 = -(v8660)
  t205 = (v8672 + v8664)
  t206 = (v8696 + v8694)
  t207 = (v8718 + v8660)
  t208 = (v8750 + v8742)
  t209 = (v8752 + v6575)
  t210 = (v8970 * v8968)
  t211 = (v8976 >> 0x20)
  t212 = (v8985 >> 0x3c)
  t213 = (v8978 >> (zext<64>(extract<7:0>(v8987)) & 0x3f))
  t214 = (v8994 ^ v8972)
  t215 = (v9001 * v8968)
  t216 = (v9008 ^ v8810)
  t217 = (v9036 * v9012)
  t218 = (v9042 ^ v8810)
  t219 = (v9044 ^ v9038)
  t220 = (v9058 * v9012)
  t221 = (v9064 ^ v9060)
  t222 = (v9012 * v8966)
  t223 = (v9103 - v9099)
  t224 = (v9245 * v9243)
  t225 = (v9251 >> 0x20)
  t226 = (v9260 >> 0x3c)
  t227 = zext<?>(v9271)
  t228 = (v9269 >> (zext<64>(extract<7:0>(v9262)) & 0x3f))
  t229 = (v9274 ^ v9247)
  t230 = (v9281 * v9243)
  t231 = (v9288 ^ v9241)
  t232 = zext<?>(v9314)
  t233 = (v9253 >> (zext<64>(extract<7:0>(v9262)) & 0x3f))
  t234 = (v9247 ^ v9317)
  t235 = (v9324 * v9243)
  t236 = (v9331 ^ v9241)
  t237 = (v9342 * v9292)
  t238 = -(v9344)
  t239 = (v9360 * v9292)
  t240 = -(v9362)
  t241 = (v9378 * v9292)
  t242 = -(v9380)
  t243 = (v9396 * v9292)
  t244 = -(v9398)
  t245 = (v9414 * v9335)
  t246 = (v9420 ^ v9241)
  t247 = (v9422 ^ v9416)
  t248 = (v9436 * v9292)
  t249 = (v9442 - v9438)
  t250 = (v9506 * v9504)
  t251 = (v9512 >> 0x20)
  t252 = (v9521 >> 0x3c)
  t253 = (v9514 >> (zext<64>(extract<7:0>(v9523)) & 0x3f))
  t254 = (v9530 ^ v9508)
  t255 = (v9537 * v9504)
  t256 = (v9544 ^ v9429)
  t257 = (v9555 * v9548)
  t258 = (v9561 ^ v9557)
  t259 = (v9570 * v9548)
  t260 = (v9576 ^ v9572)
  t261 = (v9585 * v9548)
  t262 = (v9591 ^ v9587)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2056)
  t278 = extract<55:48>(v2056)
  t279 = extract<47:40>(v2056)
  t280 = extract<39:32>(v2056)
  t281 = extract<31:24>(v2056)
  t282 = extract<23:16>(v2056)
  t283 = extract<15:8>(v2056)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2055)
  t299 = extract<55:48>(v2055)
  t300 = extract<47:40>(v2055)
  t301 = extract<39:32>(v2055)
  t302 = extract<31:24>(v2055)
  t303 = extract<23:16>(v2055)
  t304 = extract<15:8>(v2055)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2247)
  t320 = extract<55:48>(v2247)
  t321 = extract<47:40>(v2247)
  t322 = extract<39:32>(v2247)
  t323 = extract<31:24>(v2247)
  t324 = extract<23:16>(v2247)
  t325 = extract<15:8>(v2247)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = (v2850 - 0x60)
  t348 = extract<31:0>(v2843)
  t349 = (v2865 + zext<?>(v2859))
  t350 = extract<63:56>(v2826)
  t351 = extract<55:48>(v2826)
  t352 = extract<47:40>(v2826)
  t353 = extract<39:32>(v2826)
  t354 = extract<31:24>(v2826)
  t355 = extract<23:16>(v2826)
  t356 = extract<15:8>(v2826)
  t357 = (v2921 - v2906)
  t358 = (v2936 + zext<?>(v2930))
  t359 = (v3033 - v2832)
  t360 = extract<63:56>(v3061)
  t361 = extract<55:48>(v3061)
  t362 = extract<47:40>(v3061)
  t363 = extract<39:32>(v3061)
  t364 = extract<31:24>(v3061)
  t365 = extract<23:16>(v3061)
  t366 = extract<15:8>(v3061)
  t367 = extract<63:56>(v3087)
  t368 = extract<55:48>(v3087)
  t369 = extract<47:40>(v3087)
  t370 = extract<39:32>(v3087)
  t371 = extract<31:24>(v3087)
  t372 = extract<23:16>(v3087)
  t373 = extract<15:8>(v3087)
  t374 = extract<63:56>(v3100)
  t375 = extract<55:48>(v3100)
  t376 = extract<47:40>(v3100)
  t377 = extract<39:32>(v3100)
  t378 = extract<31:24>(v3100)
  t379 = extract<23:16>(v3100)
  t380 = extract<15:8>(v3100)
  t381 = extract<63:56>(v3113)
  t382 = extract<55:48>(v3113)
  t383 = extract<47:40>(v3113)
  t384 = extract<39:32>(v3113)
  t385 = extract<31:24>(v3113)
  t386 = extract<23:16>(v3113)
  t387 = extract<15:8>(v3113)
  t388 = extract<63:56>(v3126)
  t389 = extract<55:48>(v3126)
  t390 = extract<47:40>(v3126)
  t391 = extract<39:32>(v3126)
  t392 = extract<31:24>(v3126)
  t393 = extract<23:16>(v3126)
  t394 = extract<15:8>(v3126)
  t395 = extract<63:56>(v3139)
  t396 = extract<55:48>(v3139)
  t397 = extract<47:40>(v3139)
  t398 = extract<39:32>(v3139)
  t399 = extract<31:24>(v3139)
  t400 = extract<23:16>(v3139)
  t401 = extract<15:8>(v3139)
  t402 = extract<63:56>(v2843)
  t403 = extract<55:48>(v2843)
  t404 = extract<47:40>(v2843)
  t405 = extract<39:32>(v2843)
  t406 = extract<31:24>(v2843)
  t407 = extract<23:16>(v2843)
  t408 = extract<15:8>(v2843)
  t409 = (v3193 + zext<?>(v3042))
  t410 = (v3661 - v3653)
  t411 = extract<31:0>(v3196)
  t412 = (v3676 + zext<?>(v3670))
  t413 = (v4038 - v4034)
  t414 = (extract<31:0>(v4053) + zext<?>(v4047))
  t415 = extract<63:56>(v4071)
  t416 = extract<55:48>(v4071)
  t417 = extract<47:40>(v4071)
  t418 = extract<39:32>(v4071)
  t419 = extract<31:24>(v4071)
  t420 = extract<23:16>(v4071)
  t421 = extract<15:8>(v4071)
  t422 = extract<63:56>(v4099)
  t423 = extract<55:48>(v4099)
  t424 = extract<47:40>(v4099)
  t425 = extract<39:32>(v4099)
  t426 = extract<31:24>(v4099)
  t427 = extract<23:16>(v4099)
  t428 = extract<15:8>(v4099)
  t429 = (v5642 - v5649)
  t430 = (v5732 - v5739)
  t431 = ((v5747 == 1) ? 0x1 : 0x0)
  t432 = extract<31:0>(v5668)
  t433 = (v5823 - v5830)
  t434 = ((v5845 == 1) ? 0x1 : 0x0)
  t435 = extract<31:0>(v5847)
  t436 = ((((v5664 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & 0x1)
  t437 = zext<?>(v5938)
  t438 = (v5939 & extract<31:0>(v5847))
  t439 = extract<63:56>(v5943)
  t440 = extract<55:48>(v5943)
  t441 = extract<47:40>(v5943)
  t442 = extract<39:32>(v5943)
  t443 = extract<31:24>(v5942)
  t444 = extract<23:16>(v5942)
  t445 = extract<15:8>(v5942)
  t446 = extract<63:56>(v5965)
  t447 = extract<55:48>(v5965)
  t448 = extract<47:40>(v5965)
  t449 = extract<39:32>(v5965)
  t450 = extract<31:24>(v5965)
  t451 = extract<23:16>(v5965)
  t452 = extract<15:8>(v5965)
  t453 = (v6172 - v6179)
  t454 = ((v6194 == 0) ? 0x1 : 0x0)
  t455 = extract<31:0>(v6196)
  t456 = (v6256 - v6263)
  t457 = ((v6278 == 0) ? 0x1 : 0x0)
  t458 = extract<31:0>(v6280)
  t459 = (v6345 | extract<31:0>(v6196))
  t460 = (v6338 - v6356)
  t461 = extract<31:0>(v6373)
  t462 = ((v6371 == 0) ? 0x1 : 0x0)
  t463 = (v6348 | v6375)
  t464 = extract<63:56>(v6575)
  t465 = extract<55:48>(v6575)
  t466 = extract<47:40>(v6575)
  t467 = extract<39:32>(v6575)
  t468 = extract<31:24>(v6575)
  t469 = extract<23:16>(v6575)
  t470 = extract<15:8>(v6575)
  t471 = extract<63:56>(v7256)
  t472 = extract<55:48>(v7256)
  t473 = extract<47:40>(v7256)
  t474 = extract<39:32>(v7256)
  t475 = extract<31:24>(v7256)
  t476 = extract<23:16>(v7256)
  t477 = extract<15:8>(v7256)
  t478 = extract<63:56>(v6923)
  t479 = extract<55:48>(v6923)
  t480 = extract<47:40>(v6923)
  t481 = extract<39:32>(v6923)
  t482 = extract<31:24>(v6923)
  t483 = extract<23:16>(v6923)
  t484 = extract<15:8>(v6923)
  t485 = extract<63:56>(v7131)
  t486 = extract<55:48>(v7131)
  t487 = extract<47:40>(v7131)
  t488 = extract<39:32>(v7131)
  t489 = extract<31:24>(v7131)
  t490 = extract<23:16>(v7131)
  t491 = extract<15:8>(v7131)
  t492 = extract<63:56>(v7659)
  t493 = extract<55:48>(v7659)
  t494 = extract<47:40>(v7659)
  t495 = extract<39:32>(v7659)
  t496 = extract<31:24>(v7659)
  t497 = extract<23:16>(v7659)
  t498 = extract<15:8>(v7659)
  t499 = extract<63:56>(v7698)
  t500 = extract<55:48>(v7698)
  t501 = extract<47:40>(v7698)
  t502 = extract<39:32>(v7698)
  t503 = extract<31:24>(v7698)
  t504 = extract<23:16>(v7698)
  t505 = extract<15:8>(v7698)
  t506 = extract<63:56>(v7784)
  t507 = extract<55:48>(v7784)
  t508 = extract<47:40>(v7784)
  t509 = extract<39:32>(v7784)
  t510 = extract<31:24>(v7784)
  t511 = extract<23:16>(v7784)
  t512 = extract<15:8>(v7784)
  t513 = extract<63:56>(v7908)
  t514 = extract<55:48>(v7908)
  t515 = extract<47:40>(v7908)
  t516 = extract<39:32>(v7908)
  t517 = extract<31:24>(v7908)
  t518 = extract<23:16>(v7908)
  t519 = extract<15:8>(v7908)
  t520 = extract<63:56>(v7998)
  t521 = extract<55:48>(v7998)
  t522 = extract<47:40>(v7998)
  t523 = extract<39:32>(v7998)
  t524 = extract<31:24>(v7998)
  t525 = extract<23:16>(v7998)
  t526 = extract<15:8>(v7998)
  t527 = ((((v5845 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & v3014)
  t528 = zext<?>(v8110)
  t529 = (extract<31:0>(v8114) & v8111)
  t530 = (((v6194 == 0) ? 0x1 : 0x0) | (((v6371 == 0) ? 0x1 : 0x0) | ((v6278 == 0) ? 0x1 : 0x0)))
  t531 = zext<?>(v8158)
  t532 = (v8131 | v8146)
  t533 = (v8344 | v8136)
  t534 = extract<63:56>(v8816)
  t535 = extract<55:48>(v8816)
  t536 = extract<47:40>(v8816)
  t537 = extract<39:32>(v8816)
  t538 = extract<31:24>(v8816)
  t539 = extract<23:16>(v8816)
  t540 = extract<15:8>(v8816)
  t541 = extract<63:56>(v8820)
  t542 = extract<55:48>(v8820)
  t543 = extract<47:40>(v8820)
  t544 = extract<31:24>(v8820)
  t545 = extract<23:16>(v8820)
  t546 = extract<15:8>(v8820)
  t547 = extract<63:56>(v8840)
  t548 = extract<55:48>(v8840)
  t549 = extract<47:40>(v8840)
  t550 = extract<39:32>(v8840)
  t551 = extract<31:24>(v8840)
  t552 = extract<23:16>(v8840)
  t553 = extract<15:8>(v8840)
  t554 = extract<63:56>(v8836)
  t555 = extract<55:48>(v8836)
  t556 = extract<47:40>(v8836)
  t557 = extract<39:32>(v8836)
  t558 = extract<31:24>(v8836)
  t559 = extract<23:16>(v8836)
  t560 = extract<15:8>(v8836)
  t561 = extract<63:56>(v8794)
  t562 = extract<55:48>(v8794)
  t563 = extract<47:40>(v8794)
  t564 = extract<39:32>(v8794)
  t565 = extract<31:24>(v8794)
  t566 = extract<23:16>(v8794)
  t567 = extract<15:8>(v8794)
  t568 = extract<63:56>(v8828)
  t569 = extract<55:48>(v8828)
  t570 = extract<47:40>(v8828)
  t571 = extract<39:32>(v8828)
  t572 = extract<31:24>(v8828)
  t573 = extract<23:16>(v8828)
  t574 = extract<15:8>(v8828)
  t575 = extract<63:56>(v9143)
  t576 = extract<55:48>(v9143)
  t577 = extract<47:40>(v9143)
  t578 = extract<39:32>(v9143)
  t579 = extract<31:24>(v9143)
  t580 = extract<23:16>(v9143)
  t581 = extract<15:8>(v9143)
  t582 = extract<63:56>(v9140)
  t583 = extract<55:48>(v9140)
  t584 = extract<47:40>(v9140)
  t585 = extract<31:24>(v9140)
  t586 = extract<23:16>(v9140)
  t587 = extract<15:8>(v9140)
  t588 = extract<63:56>(v9137)
  t589 = extract<55:48>(v9137)
  t590 = extract<47:40>(v9137)
  t591 = extract<39:32>(v9137)
  t592 = extract<31:24>(v9137)
  t593 = extract<23:16>(v9137)
  t594 = extract<15:8>(v9137)
  t595 = extract<63:56>(v9131)
  t596 = extract<55:48>(v9131)
  t597 = extract<47:40>(v9131)
  t598 = extract<39:32>(v9131)
  t599 = extract<31:24>(v9131)
  t600 = extract<23:16>(v9131)
  t601 = extract<15:8>(v9131)
  t602 = extract<63:56>(v9128)
  t603 = extract<55:48>(v9128)
  t604 = extract<47:40>(v9128)
  t605 = extract<39:32>(v9128)
  t606 = extract<31:24>(v9128)
  t607 = extract<23:16>(v9128)
  t608 = extract<15:8>(v9128)
  t609 = extract<63:56>(v9125)
  t610 = extract<55:48>(v9125)
  t611 = extract<47:40>(v9125)
  t612 = extract<39:32>(v9125)
  t613 = extract<31:24>(v9125)
  t614 = extract<23:16>(v9125)
  t615 = extract<15:8>(v9125)
  t616 = extract<31:0>(v9262)
  t617 = extract<63:56>(v9241)
  t618 = extract<55:48>(v9241)
  t619 = extract<47:40>(v9241)
  t620 = extract<39:32>(v9241)
  t621 = extract<31:24>(v9241)
  t622 = extract<23:16>(v9241)
  t623 = extract<15:8>(v9241)
  t624 = (v9578 & v9563)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815f6435: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d39b79: mov rbp, rsp
    rbp = v2770;

    // 0x180d39b83: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180d39b9d: mov r8, rdx
    r8 = v2811;

    // 0x180d39ba4: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180d39bb6: mov rsi, rax
    rsi = v2826;

    // 0x180d39bb9: and rsi, r11
    rsi = t1;

    // 0x180d39bbc: lea rcx, [rax + 0x60]
    rcx = t2;

    // 0x180d39bc0: mov rdx, rax
    rdx = v2826;

    // 0x180d39bc3: shr rdx, 0x27
    rdx = t3;

    // 0x180d39bc7: and rcx, r11
    rcx = t4;

    // 0x180d39bce: mov edi, edx
    rdi = t5;

    // 0x180d39bd0: adc edi, 0
    rdi = t6;

    // 0x180d39bd3: shl rdi, 0x27
    rdi = t7;

    // 0x180d39bde: sub rcx, rbx
    rcx = t8;

    // 0x180d39be1: add rcx, rdi
    rcx = t9;

    // 0x180d39bed: lea r8, [rax + rdi]
    r8 = t10;

    // 0x180d39bf8: and r8, r11
    r8 = t11;

    // 0x180d39bfe: mov edi, edx
    rdi = t12;

    // 0x180d39c00: adc edi, 0
    rdi = t13;

    // 0x180d39c03: shl rdi, 0x27
    rdi = t14;

    // 0x180d39c07: or rdi, r8
    rdi = t15;

    // 0x180d39c37: mov r9, rbx
    r9 = v2884;

    // 0x180d39c3a: sub r9, rdi
    r9 = t16;

    // 0x180d39c3d: imul r9, r10
    r9 = v3019;

    // 0x180d39c41: lea r10, [rax + 0x70]
    r10 = t17;

    // 0x180d39c45: and r10, r11
    r10 = t18;

    // 0x180d39c4b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d39c56: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d39c62: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180d39c6e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d39c7a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d39c89: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180d39c98: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d39ca7: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d39cb3: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180d39ce1: mov r11d, edx
    r11 = t19;

    // 0x180d39ce4: mov r8, rdx
    r8 = v2843;

    // 0x180d39ceb: adc r11d, 0
    r11 = t20;

    // 0x180d39cef: shl r11, 0x27
    r11 = t21;

    // 0x180d39cfd: mov r14, rax
    r14 = v3191;

    // 0x180d39d00: xor r14, rsi
    r14 = v3225;

    // 0x180d39d07: mov rcx, r14
    rcx = v3236;

    // 0x180d39d0e: mov rbx, r14
    rbx = v3236;

    // 0x180d39d18: or r11, r10
    r11 = t22;

    // 0x180d39d2c: mov r10, rax
    r10 = v3191;

    // 0x180d39d2f: mov r15, rax
    r15 = v3191;

    // 0x180d39d32: xor r10, rsi
    r10 = v3283;

    // 0x180d39d39: mov rcx, r10
    rcx = v3296;

    // 0x180d39d40: mov rax, r10
    rax = v3296;

    // 0x180d39d5c: sub r10, r11
    r10 = t23;

    // 0x180d39d5f: sub r11, rdi
    r11 = t24;

    // 0x180d39d62: sub r11, r9
    r11 = t25;

    // 0x180d39d8b: mov r14, r15
    r14 = v3287;

    // 0x180d39d8e: mov r13, r15
    r13 = v3287;

    // 0x180d39d95: xor r14, rbx
    r14 = v3410;

    // 0x180d39d9c: mov rcx, r14
    rcx = v3434;

    // 0x180d39da3: mov r15, r14
    r15 = v3434;

    // 0x180d39db7: mov rsi, rax
    rsi = v3332;

    // 0x180d39ddd: mov r14, r13
    r14 = v3414;

    // 0x180d39de0: xor r14, rax
    r14 = v3520;

    // 0x180d39de7: mov rcx, r14
    rcx = v3531;

    // 0x180d39dee: mov r15, r14
    r15 = v3531;

    // 0x180d39e14: lea rcx, [r9 + rdi]
    rcx = t26;

    // 0x180d39e2b: imul r10, rax
    r10 = v3349;

    // 0x180d39e2f: add r10, r11
    r10 = t27;

    // 0x180d39e32: mov r15, qword ptr [rbp - 0x38]
    r15 = v2811;

    // 0x180d39e40: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2826;

    // 0x180d39e47: lea r11, [r14 + r9]
    r11 = t28;

    // 0x180d39e55: and r11, rdx
    r11 = t29;

    // 0x180d39e5b: mov r9d, r8d
    r9 = t30;

    // 0x180d39e5e: adc r9d, 0
    r9 = t31;

    // 0x180d39e6d: shl r9, 0x27
    r9 = t32;

    // 0x180d39e71: or r9, r11
    r9 = t33;

    // 0x180d39e7b: mov rcx, rdx
    rcx = v3715;

    // 0x180d39e7e: sub rcx, r9
    rcx = t34;

    // 0x180d39e81: mov r13, qword ptr [rbp - 0x60]
    r13 = v3004;

    // 0x180d39e85: imul rcx, r13
    rcx = v3719;

    // 0x180d39e89: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3152;

    // 0x180d39e91: mov rcx, rdx
    rcx = v3715;

    // 0x180d39e94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3139;

    // 0x180d39e98: sub rcx, rdi
    rcx = t35;

    // 0x180d39eb3: mov r8, qword ptr [rbp - 0x30]
    r8 = v2792;

    // 0x180d39ed0: mov rdx, rcx
    rdx = v3804;

    // 0x180d39ee5: mov r10, rsi
    r10 = v3733;

    // 0x180d39f1e: or rsi, r11
    rsi = v3857;

    // 0x180d39f2b: mov rax, r8
    rax = v3775;

    // 0x180d39f31: add r9, rdi
    r9 = t36;

    // 0x180d39f34: sub r9, rsi
    r9 = t37;

    // 0x180d39f41: add r11, r9
    r11 = t38;

    // 0x180d39f51: mov rax, qword ptr [rbp - 0xa0]
    rax = v3688;

    // 0x180d39f58: sub r8, rax
    r8 = v3965;

    // 0x180d39f68: imul r11, r13
    r11 = v3955;

    // 0x180d39f73: mov rbx, rdx
    rbx = v3996;

    // 0x180d39f79: sub rbx, r11
    rbx = t39;

    // 0x180d39f84: add r10, rax
    r10 = v3972;

    // 0x180d39f87: mov r15, rax
    r15 = v3972;

    // 0x180d39f90: lea r9, [r14 + r8]
    r9 = t40;

    // 0x180d39f94: and r9, rcx
    r9 = t41;

    // 0x180d39f9a: mov rax, qword ptr [rbp - 0x10]
    rax = v2843;

    // 0x180d39f9e: adc eax, 0
    rax = t42;

    // 0x180d39fa1: shl rax, 0x27
    rax = t43;

    // 0x180d39fa5: or rax, r9
    rax = t44;

    // 0x180d39fa8: sub rdx, rax
    rdx = t45;

    // 0x180d39fab: mov rdi, rax
    rdi = v4071;

    // 0x180d39fb2: imul rdx, r13
    rdx = v4078;

    // 0x180d39fba: mov rax, qword ptr [rbp - 0x58]
    rax = v3287;

    // 0x180d39fbe: mov r8, rax
    r8 = v4114;

    // 0x180d39fce: add r9, rax
    r9 = v4125;

    // 0x180d39fd4: mov r14, rax
    r14 = v4114;

    // 0x180d39fd7: mov r13, rax
    r13 = v4114;

    // 0x180d39ff3: sub r8, rdi
    r8 = t46;

    // 0x180d39ff6: sub r8, rdx
    r8 = t47;

    // 0x180d39ff9: mov rdx, r15
    rdx = v4032;

    // 0x180d39ffc: mov r9, r15
    r9 = v4032;

    // 0x180d3a006: mov rax, rcx
    rax = v3846;

    // 0x180d3a00c: mov rcx, r13
    rcx = v4144;

    // 0x180d3a00f: sub r13, rdx
    r13 = v4144;

    // 0x180d3a019: mov r12, r13
    r12 = v4248;

    // 0x180d3a01f: mov rdi, rax
    rdi = v4237;

    // 0x180d3a03b: add r13, r15
    r13 = v4320;

    // 0x180d3a044: lea rdi, [r11 + rsi]
    rdi = t48;

    // 0x180d3a057: mov r13, rcx
    r13 = v4246;

    // 0x180d3a06a: sub rdx, rcx
    rdx = v4218;

    // 0x180d3a09f: or rax, r12
    rax = v4269;

    // 0x180d3a0bb: mov r13, rax
    r13 = v4496;

    // 0x180d3a0be: xor r13, r14
    r13 = v4528;

    // 0x180d3a0c5: mov rcx, r13
    rcx = v4539;

    // 0x180d3a0cc: mov r12, r13
    r12 = v4539;

    // 0x180d3a0ea: mov r13, rax
    r13 = v4496;

    // 0x180d3a0ed: xor r13, r15
    r13 = v4586;

    // 0x180d3a0f4: mov rcx, r13
    rcx = v4597;

    // 0x180d3a0fb: mov r14, r13
    r14 = v4597;

    // 0x180d3a126: mov r9, rax
    r9 = v4496;

    // 0x180d3a129: xor r9, r12
    r9 = v4653;

    // 0x180d3a130: mov rcx, r9
    rcx = v4664;

    // 0x180d3a137: mov r13, r9
    r13 = v4664;

    // 0x180d3a13e: shr r13, cl
    r13 = v4679;

    // 0x180d3a162: xor rax, r9
    rax = v4720;

    // 0x180d3a169: mov rcx, rax
    rcx = v4729;

    // 0x180d3a170: mov r13, rax
    r13 = v4729;

    // 0x180d3a197: mov rax, qword ptr [rbp - 0x10]
    rax = v4071;

    // 0x180d3a19b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4099;

    // 0x180d3a19f: lea rax, [rcx + rax]
    rax = t49;

    // 0x180d3a1a6: setne cl
    rcx = t50;

    // 0x180d3a1a9: and cl, r10b
    rcx = t50;

    // 0x180d3a1ac: mov r13, qword ptr [rbp - 0x30]
    r13 = v2792;

    // 0x180d3a1c6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3617;

    // 0x180d3a1d2: add rdx, r8
    rdx = t51;

    // 0x180d3a1da: mov rax, qword ptr [rdx + rax]
    rax = v3733;

    // 0x180d3a1e5: mov rcx, rax
    rcx = v4890;

    // 0x180d3a207: mov r11, rcx
    r11 = v4956;

    // 0x180d3a21b: mov r8, qword ptr [rbp - 0x68]
    r8 = v3152;

    // 0x180d3a21f: mov rsi, r8
    rsi = v4979;

    // 0x180d3a222: xor rsi, rax
    rsi = v4977;

    // 0x180d3a229: mov rcx, rsi
    rcx = v4990;

    // 0x180d3a230: mov rdx, rsi
    rdx = v4990;

    // 0x180d3a247: mov rdi, r8
    rdi = v4979;

    // 0x180d3a24a: mov r9, r8
    r9 = v4979;

    // 0x180d3a24d: xor rdi, rsi
    rdi = v5026;

    // 0x180d3a254: mov rcx, rdi
    rcx = v5039;

    // 0x180d3a25b: mov r8, rdi
    r8 = v5039;

    // 0x180d3a27a: mov rsi, r9
    rsi = v5030;

    // 0x180d3a27d: mov r10, r9
    r10 = v5030;

    // 0x180d3a280: xor rsi, rax
    rsi = v5083;

    // 0x180d3a287: mov rcx, rsi
    rcx = v5096;

    // 0x180d3a28e: mov rdi, rsi
    rdi = v5096;

    // 0x180d3a2f4: add r12, r9
    r12 = v5208;

    // 0x180d3a323: mov rax, r10
    rax = v5087;

    // 0x180d3a326: mov r8, r10
    r8 = v5087;

    // 0x180d3a329: xor r8, rdi
    r8 = v5270;

    // 0x180d3a330: mov rcx, r8
    rcx = v5283;

    // 0x180d3a337: mov r10, r8
    r10 = v5283;

    // 0x180d3a376: mov r10, rax
    r10 = v5272;

    // 0x180d3a379: xor r10, r8
    r10 = v5369;

    // 0x180d3a380: mov rcx, r10
    rcx = v5380;

    // 0x180d3a387: mov r14, r10
    r14 = v5380;

    // 0x180d3a3d1: mov r14, qword ptr [rbp - 0x90]
    r14 = v3113;

    // 0x180d3a3d8: mov rdi, r14
    rdi = v5488;

    // 0x180d3a3db: xor rdi, rsi
    rdi = t52;

    // 0x180d3a3de: imul rdi, rsi
    rdi = t53;

    // 0x180d3a3e2: mov rcx, rdi
    rcx = v5499;

    // 0x180d3a3e5: shr rcx, 0x3c
    rcx = t54;

    // 0x180d3a3e9: mov rdx, rdi
    rdx = v5499;

    // 0x180d3a3ec: shr rdx, 0x20
    rdx = t55;

    // 0x180d3a3f0: shr rdx, cl
    rdx = t56;

    // 0x180d3a3f3: xor rdx, rdi
    rdx = t57;

    // 0x180d3a400: mov r8, r14
    r8 = v5488;

    // 0x180d3a403: xor r8, rdi
    r8 = t58;

    // 0x180d3a406: imul r8, rdi
    r8 = t59;

    // 0x180d3a40a: mov rcx, r8
    rcx = v5546;

    // 0x180d3a40d: shr rcx, 0x3c
    rcx = t60;

    // 0x180d3a411: mov r10, r8
    r10 = v5546;

    // 0x180d3a414: shr r10, 0x20
    r10 = t61;

    // 0x180d3a418: shr r10, cl
    r10 = t62;

    // 0x180d3a41b: imul rdx, rsi
    rdx = t63;

    // 0x180d3a41f: xor r10, r8
    r10 = t64;

    // 0x180d3a422: imul r10, rdi
    r10 = t65;

    // 0x180d3a42a: mov rax, qword ptr [rbp - 0x60]
    rax = v3004;

    // 0x180d3a433: mov rbx, r13
    rbx = v4816;

    // 0x180d3a436: sub r9, r12
    r9 = v5202;

    // 0x180d3a443: add r13, r9
    r13 = v5615;

    // 0x180d3a44d: imul r13, rcx
    r13 = v5617;

    // 0x180d3a451: xor r10, rdx
    r10 = t66;

    // 0x180d3a463: sete sil
    rsi = t67;

    // 0x180d3a467: mov r10, rsi
    r10 = v5666;

    // 0x180d3a47b: mov rdi, r14
    rdi = v5488;

    // 0x180d3a47e: xor rdi, rsi
    rdi = t68;

    // 0x180d3a481: imul rdi, rsi
    rdi = t69;

    // 0x180d3a485: mov rcx, rdi
    rcx = v5692;

    // 0x180d3a488: shr rcx, 0x3c
    rcx = t70;

    // 0x180d3a48c: mov r8, rdi
    r8 = v5692;

    // 0x180d3a48f: shr r8, 0x20
    r8 = t71;

    // 0x180d3a493: shr r8, cl
    r8 = t72;

    // 0x180d3a496: xor r8, rdi
    r8 = t73;

    // 0x180d3a499: imul r8, rsi
    r8 = t74;

    // 0x180d3a49d: xor r8, rdx
    r8 = t75;

    // 0x180d3a4ad: sete r11b
    r11 = t76;

    // 0x180d3a4bf: mov rdi, r14
    rdi = v5488;

    // 0x180d3a4c2: xor rdi, rsi
    rdi = t77;

    // 0x180d3a4c5: imul rdi, rsi
    rdi = t78;

    // 0x180d3a4c9: mov rcx, rdi
    rcx = v5766;

    // 0x180d3a4cc: shr rcx, 0x3c
    rcx = t79;

    // 0x180d3a4d0: mov r8, rdi
    r8 = v5766;

    // 0x180d3a4d3: shr r8, 0x20
    r8 = t80;

    // 0x180d3a4d7: shr r8, cl
    r8 = t81;

    // 0x180d3a4da: xor r8, rdi
    r8 = t82;

    // 0x180d3a4dd: imul r8, rsi
    r8 = t83;

    // 0x180d3a4e1: mov edi, r10d
    rdi = t84;

    // 0x180d3a4e4: and dil, r11b
    rdi = t85;

    // 0x180d3a4e7: and dil, al
    rdi = t86;

    // 0x180d3a4ea: xor r8, rdx
    r8 = t87;

    // 0x180d3a4fc: sete sil
    rsi = t88;

    // 0x180d3a50d: xor r14, rax
    r14 = t89;

    // 0x180d3a510: imul r14, rax
    r14 = t90;

    // 0x180d3a514: mov rcx, r14
    rcx = v5865;

    // 0x180d3a517: shr rcx, 0x3c
    rcx = t91;

    // 0x180d3a51b: mov r10, r14
    r10 = v5865;

    // 0x180d3a51e: shr r10, 0x20
    r10 = t92;

    // 0x180d3a522: shr r10, cl
    r10 = t93;

    // 0x180d3a525: xor r10, r14
    r10 = t94;

    // 0x180d3a528: imul r10, rax
    r10 = t95;

    // 0x180d3a52c: xor r10, rdx
    r10 = t96;

    // 0x180d3a52f: add r10, r9
    r10 = v5905;

    // 0x180d3a532: sub r10, r13
    r10 = t97;

    // 0x180d3a53f: add r11, r10
    r11 = t98;

    // 0x180d3a542: movzx eax, dil
    rax = t99;

    // 0x180d3a546: and eax, esi
    rax = t100;

    // 0x180d3a54c: imul r11, rax
    r11 = t101;

    // 0x180d3a550: lea rax, [r11 + r13]
    rax = t102;

    // 0x180d3a558: mov r8, r9
    r8 = v5607;

    // 0x180d3a55b: sub r8, rax
    r8 = t103;

    // 0x180d3a56b: imul rax, qword ptr [rbp - 0xc0]
    rax = t104;

    // 0x180d3a57d: mov r10, rax
    r10 = v5997;

    // 0x180d3a580: xor r10, r14
    r10 = t105;

    // 0x180d3a583: imul r10, r14
    r10 = t106;

    // 0x180d3a587: mov rcx, r10
    rcx = v6012;

    // 0x180d3a58a: shr rcx, 0x3c
    rcx = t107;

    // 0x180d3a58e: mov rdx, r10
    rdx = v6012;

    // 0x180d3a591: shr rdx, 0x20
    rdx = t108;

    // 0x180d3a595: shr rdx, cl
    rdx = t109;

    // 0x180d3a5a2: add rsi, r8
    rsi = t110;

    // 0x180d3a5a5: xor rdx, r10
    rdx = t111;

    // 0x180d3a5a8: imul rdx, r14
    rdx = t112;

    // 0x180d3a5b6: mov r10, rax
    r10 = v5997;

    // 0x180d3a5b9: xor r10, r8
    r10 = t113;

    // 0x180d3a5bc: imul r10, r8
    r10 = t114;

    // 0x180d3a5c0: mov rcx, r10
    rcx = v6073;

    // 0x180d3a5c3: shr rcx, 0x3c
    rcx = t115;

    // 0x180d3a5c7: mov r14, r10
    r14 = v6073;

    // 0x180d3a5ca: shr r14, 0x20
    r14 = t116;

    // 0x180d3a5ce: shr r14, cl
    r14 = t117;

    // 0x180d3a5d1: xor r14, r10
    r14 = t118;

    // 0x180d3a5d4: imul r14, r8
    r14 = t119;

    // 0x180d3a5da: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2811;

    // 0x180d3a5e1: mov r8, qword ptr [rbp - 0x18]
    r8 = v4852;

    // 0x180d3a5fa: or rcx, r8
    rcx = v6135;

    // 0x180d3a605: xor r14, rdx
    r14 = t120;

    // 0x180d3a617: setne bl
    rbx = t121;

    // 0x180d3a627: mov rdi, rax
    rdi = v5997;

    // 0x180d3a62a: xor rdi, r10
    rdi = t122;

    // 0x180d3a62d: imul rdi, r10
    rdi = t123;

    // 0x180d3a631: mov rcx, rdi
    rcx = v6216;

    // 0x180d3a634: shr rcx, 0x3c
    rcx = t124;

    // 0x180d3a638: mov r14, rdi
    r14 = v6216;

    // 0x180d3a63b: shr r14, 0x20
    r14 = t125;

    // 0x180d3a63f: shr r14, cl
    r14 = t126;

    // 0x180d3a642: xor r14, rdi
    r14 = t127;

    // 0x180d3a645: imul r14, r10
    r14 = t128;

    // 0x180d3a649: xor r14, rdx
    r14 = t129;

    // 0x180d3a65b: setne dil
    rdi = t130;

    // 0x180d3a66c: xor rax, r10
    rax = t131;

    // 0x180d3a66f: imul rax, r10
    rax = t132;

    // 0x180d3a673: mov rcx, rax
    rcx = v6298;

    // 0x180d3a676: shr rcx, 0x3c
    rcx = t133;

    // 0x180d3a67a: mov r14, rax
    r14 = v6298;

    // 0x180d3a67d: shr r14, 0x20
    r14 = t134;

    // 0x180d3a681: shr r14, cl
    r14 = t135;

    // 0x180d3a684: xor r14, rax
    r14 = t136;

    // 0x180d3a687: imul r14, r10
    r14 = t137;

    // 0x180d3a68b: xor r14, rdx
    r14 = t138;

    // 0x180d3a68e: mov r10d, edi
    r10 = t139;

    // 0x180d3a691: or r10d, ebx
    r10 = t140;

    // 0x180d3a6a3: setne cl
    rcx = t141;

    // 0x180d3a6a6: mov ebx, ecx
    rbx = t142;

    // 0x180d3a6b5: mov r14, qword ptr [rbp - 0x58]
    r14 = v3287;

    // 0x180d3a6b9: mov rdx, r14
    rdx = v6387;

    // 0x180d3a6bc: xor rdx, rax
    rdx = v6385;

    // 0x180d3a6c3: mov rcx, rdx
    rcx = v6398;

    // 0x180d3a6ca: mov rdi, rdx
    rdi = v6398;

    // 0x180d3a6e6: add r9, rdi
    r9 = v6438;

    // 0x180d3a6ec: sub r9, r11
    r9 = t143;

    // 0x180d3a6ef: sub r9, rsi
    r9 = v6472;

    // 0x180d3a6fc: add rax, r9
    rax = t144;

    // 0x180d3a6ff: add r15, qword ptr [rbp - 0xc8]
    r15 = v3048;

    // 0x180d3a706: add r15, r12
    r15 = v6498;

    // 0x180d3a709: add r15, qword ptr [rbp - 0x48]
    r15 = t145;

    // 0x180d3a70d: add r15, rsi
    r15 = v6514;

    // 0x180d3a71a: add rcx, r15
    rcx = t146;

    // 0x180d3a71d: or r10d, ebx
    r10 = t147;

    // 0x180d3a730: mov rdi, r10
    rdi = v6562;

    // 0x180d3a733: add rcx, rax
    rcx = v6532;

    // 0x180d3a745: mov rax, rdx
    rax = v6594;

    // 0x180d3a748: or rax, rcx
    rax = v6596;

    // 0x180d3a74e: add rax, rdx
    rax = v6607;

    // 0x180d3a757: add rdx, rcx
    rdx = v6596;

    // 0x180d3a77a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3061;

    // 0x180d3a781: sub rax, r10
    rax = t148;

    // 0x180d3a784: add rax, rsi
    rax = v6690;

    // 0x180d3a78e: mov rsi, rdx
    rsi = v6710;

    // 0x180d3a791: or rsi, rcx
    rsi = v6596;

    // 0x180d3a794: add rcx, rdx
    rcx = v6596;

    // 0x180d3a7a4: add rsi, rdx
    rsi = v6729;

    // 0x180d3a7bc: sub rsi, r10
    rsi = t148;

    // 0x180d3a7bf: add rsi, r9
    rsi = v6800;

    // 0x180d3a7c2: lea rdx, [rax + r10]
    rdx = v6688;

    // 0x180d3a7d0: imul r10, r9
    r10 = t149;

    // 0x180d3a7d4: sub rsi, rax
    rsi = v6808;

    // 0x180d3a7d7: sub r10, rax
    r10 = v6820;

    // 0x180d3a7e2: add rdx, rsi
    rdx = v6816;

    // 0x180d3a7e5: sub r10, rsi
    r10 = v6832;

    // 0x180d3a7f0: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x180d3a7fd: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4956;

    // 0x180d3a804: mov r14, r15
    r14 = v6894;

    // 0x180d3a80b: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4930;

    // 0x180d3a812: or r14, rbx
    r14 = v6905;

    // 0x180d3a815: mov rsi, r14
    rsi = v6907;

    // 0x180d3a81b: add r10, rdx
    r10 = v6844;

    // 0x180d3a81e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3688;

    // 0x180d3a825: sub rax, rsi
    rax = v6931;

    // 0x180d3a828: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5154;

    // 0x180d3a835: or rcx, qword ptr [rbp - 0x98]
    rcx = v6950;

    // 0x180d3a840: add rax, rsi
    rax = v6916;

    // 0x180d3a843: mov r11, rax
    r11 = v6963;

    // 0x180d3a860: mov rax, qword ptr [rbp - 0xa8]
    rax = v2826;

    // 0x180d3a867: sub rax, r11
    rax = v6992;

    // 0x180d3a86a: add rsi, rax
    rsi = t150;

    // 0x180d3a86d: imul rsi, qword ptr [rbp - 0x20]
    rsi = v7002;

    // 0x180d3a872: mov rax, qword ptr [rbp - 0x138]
    rax = v3087;

    // 0x180d3a879: sub rax, r11
    rax = v7014;

    // 0x180d3a889: sub rdx, r11
    rdx = v7026;

    // 0x180d3a88c: lea r9, [r11 + rsi]
    r9 = v7010;

    // 0x180d3a890: sub rax, rsi
    rax = t151;

    // 0x180d3a893: sub rdx, rsi
    rdx = t152;

    // 0x180d3a896: mov rsi, rax
    rsi = v7043;

    // 0x180d3a899: imul rsi, qword ptr [rbp - 0x10]
    rsi = t153;

    // 0x180d3a89e: sub rdx, rsi
    rdx = t154;

    // 0x180d3a8ab: add r11, rdx
    r11 = t155;

    // 0x180d3a8ae: add r9, rsi
    r9 = t156;

    // 0x180d3a8b1: sub rax, rsi
    rax = t157;

    // 0x180d3a8b9: add r9, r11
    r9 = v7083;

    // 0x180d3a8bc: sub rax, r11
    rax = v7091;

    // 0x180d3a8c3: add rax, r9
    rax = v7103;

    // 0x180d3a8c6: mov rdi, rax
    rdi = v7123;

    // 0x180d3a8c9: mov rdx, rbx
    rdx = v6905;

    // 0x180d3a8cf: mov rax, r15
    rax = v6894;

    // 0x180d3a8d6: or rax, rdx
    rax = v7135;

    // 0x180d3a8e0: mov rdx, r9
    rdx = v7158;

    // 0x180d3a8f1: mov rbx, rax
    rbx = v7151;

    // 0x180d3a8f4: lea rsi, [r11 + rax]
    rsi = v7179;

    // 0x180d3a8fb: mov r12, rsi
    r12 = v7188;

    // 0x180d3a8fe: sub rsi, rax
    rsi = v7188;

    // 0x180d3a917: mov r15, qword ptr [rbp - 0x118]
    r15 = v2673;

    // 0x180d3a91e: mov r9, qword ptr [rbp - 0x50]
    r9 = v6575;

    // 0x180d3a92d: mov rdi, r15
    rdi = v7254;

    // 0x180d3a94b: or rdx, rsi
    rdx = v7326;

    // 0x180d3a94e: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3100;

    // 0x180d3a955: mov rsi, rbx
    rsi = v7363;

    // 0x180d3a958: sub rsi, rdx
    rsi = t158;

    // 0x180d3a95b: imul rcx, rsi
    rcx = v7367;

    // 0x180d3a95f: add rdx, rcx
    rdx = t159;

    // 0x180d3a970: sub r11, rdx
    r11 = t160;

    // 0x180d3a97d: add r9, r11
    r9 = t161;

    // 0x180d3a980: imul r9, qword ptr [rbp - 0x20]
    r9 = v7406;

    // 0x180d3a985: add rcx, r9
    rcx = t162;

    // 0x180d3a988: sub rsi, rcx
    rsi = t163;

    // 0x180d3a98b: mov rax, qword ptr [rbp - 0x120]
    rax = v4390;

    // 0x180d3a999: mov r15, qword ptr [rbp - 0x10]
    r15 = v5943;

    // 0x180d3a99d: imul rsi, r15
    rsi = t164;

    // 0x180d3a9a1: lea rcx, [rdx + r9]
    rcx = t165;

    // 0x180d3a9a5: add rcx, rsi
    rcx = t166;

    // 0x180d3a9a8: mov r10, qword ptr [rbp - 0x128]
    r10 = v4409;

    // 0x180d3a9b2: mov r12, qword ptr [rbp - 0x110]
    r12 = v4470;

    // 0x180d3a9c4: sub rax, rdx
    rax = t167;

    // 0x180d3a9c7: add rax, r11
    rax = v7496;

    // 0x180d3a9ca: mov r11, r12
    r11 = v7477;

    // 0x180d3a9d1: sub r10, rdx
    r10 = t168;

    // 0x180d3a9d4: add r10, r11
    r10 = v7521;

    // 0x180d3a9e1: imul r11, rbx
    r11 = t169;

    // 0x180d3a9e5: sub r11, rdx
    r11 = t170;

    // 0x180d3a9e8: mov rdx, rax
    rdx = v7504;

    // 0x180d3a9eb: sub rdx, r9
    rdx = t171;

    // 0x180d3a9ee: mov rax, r10
    rax = v7529;

    // 0x180d3a9f1: sub rax, r9
    rax = t172;

    // 0x180d3a9f4: sub r11, r9
    r11 = t173;

    // 0x180d3a9f7: sub rdx, rsi
    rdx = t174;

    // 0x180d3a9fa: sub rax, rsi
    rax = t175;

    // 0x180d3a9fd: sub r11, rsi
    r11 = t176;

    // 0x180d3aa04: add rcx, rdx
    rcx = v7459;

    // 0x180d3aa07: sub rax, rdx
    rax = v7587;

    // 0x180d3aa0a: sub r11, rdx
    r11 = v7595;

    // 0x180d3aa0d: mov r10, qword ptr [rbp - 0x88]
    r10 = v6137;

    // 0x180d3aa18: add rcx, rax
    rcx = v7607;

    // 0x180d3aa1b: sub r11, rax
    r11 = v7623;

    // 0x180d3aa1e: mov r13, qword ptr [rbp - 0x48]
    r13 = v6573;

    // 0x180d3aa26: add r11, rcx
    r11 = v7637;

    // 0x180d3aa30: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5255;

    // 0x180d3aa3e: mov rax, qword ptr [rbp - 0x100]
    rax = v5354;

    // 0x180d3aa48: mov r12, r15
    r12 = v7451;

    // 0x180d3aa4b: or r12, qword ptr [rbp - 0x20]
    r12 = t177;

    // 0x180d3aa5d: mov r9, qword ptr [rbp - 0x90]
    r9 = v3113;

    // 0x180d3aa64: imul rdx, r9
    rdx = t178;

    // 0x180d3aa68: or rax, r12
    rax = t179;

    // 0x180d3aa6b: mov rbx, r12
    rbx = v7698;

    // 0x180d3aa72: imul rax, r9
    rax = t180;

    // 0x180d3aa80: imul rsi, rax
    rsi = t181;

    // 0x180d3aa84: add rsi, rdx
    rsi = t182;

    // 0x180d3aa91: imul rdx, r9
    rdx = t183;

    // 0x180d3aa95: imul rax, rcx
    rax = t184;

    // 0x180d3aa99: add rax, rdx
    rax = t185;

    // 0x180d3aa9c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6150;

    // 0x180d3aaa0: or rcx, r13
    rcx = v7653;

    // 0x180d3aaa7: add rcx, rsi
    rcx = v7745;

    // 0x180d3aaaa: mov r12, rdi
    r12 = v7291;

    // 0x180d3aab4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x180d3aac1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4890;

    // 0x180d3aacb: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3126;

    // 0x180d3aad2: sub rsi, rdx
    rsi = t186;

    // 0x180d3aad9: add rsi, rdx
    rsi = v7833;

    // 0x180d3aadc: mov rax, qword ptr [rbp - 0x58]
    rax = v3287;

    // 0x180d3aae0: mov rdx, rax
    rdx = v7855;

    // 0x180d3aae6: sub rdx, rsi
    rdx = t187;

    // 0x180d3aaed: mov rcx, rax
    rcx = v7855;

    // 0x180d3aaf0: sub rcx, rsi
    rcx = t187;

    // 0x180d3aaf3: add rsi, rdx
    rsi = v7847;

    // 0x180d3aaf6: sub rcx, rdx
    rcx = v7880;

    // 0x180d3aafd: add rcx, rsi
    rcx = v7888;

    // 0x180d3ab07: mov rcx, r14
    rcx = v6907;

    // 0x180d3ab0a: mov r11, qword ptr [rbp - 0x98]
    r11 = v5468;

    // 0x180d3ab23: add rdx, r14
    rdx = v6907;

    // 0x180d3ab26: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3152;

    // 0x180d3ab3b: add rax, rsi
    rax = v7951;

    // 0x180d3ab3e: or r8, rbx
    r8 = v7722;

    // 0x180d3ab41: or r8, r13
    r8 = v7973;

    // 0x180d3ab44: or r8, r10
    r8 = v7980;

    // 0x180d3ab47: imul r8, rax
    r8 = t188;

    // 0x180d3ab4b: add r8, rdx
    r8 = t189;

    // 0x180d3ab55: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3178;

    // 0x180d3ab6d: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3165;

    // 0x180d3ab93: mov rdx, r9
    rdx = v7805;

    // 0x180d3ab96: mov r14, qword ptr [rbp - 0x38]
    r14 = v2811;

    // 0x180d3ab9d: or rdx, rax
    rdx = v8068;

    // 0x180d3aba0: mov eax, dword ptr [rbp - 0x7c]
    rax = t190;

    // 0x180d3aba3: and al, byte ptr [rbp - 2]
    rax = t191;

    // 0x180d3aba6: and al, byte ptr [rbp - 0x60]
    rax = t192;

    // 0x180d3aba9: movzx eax, al
    rax = t193;

    // 0x180d3abac: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5666;

    // 0x180d3abb3: and r8d, eax
    r8 = t194;

    // 0x180d3abb6: or r8, rdx
    r8 = v8117;

    // 0x180d3abb9: mov edi, dword ptr [rbp - 0x6c]
    rdi = t195;

    // 0x180d3abbc: mov eax, edi
    rax = t195;

    // 0x180d3abbe: mov r15d, dword ptr [rbp - 0x70]
    r15 = t196;

    // 0x180d3abc2: or al, r15b
    rax = t197;

    // 0x180d3abc5: mov r9d, dword ptr [rbp - 0x74]
    r9 = t198;

    // 0x180d3abc9: mov edx, r9d
    rdx = t198;

    // 0x180d3abcc: or dl, al
    rdx = t199;

    // 0x180d3abce: movzx eax, dl
    rax = t200;

    // 0x180d3abd7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3397;

    // 0x180d3abe5: or rdx, r8
    rdx = v8124;

    // 0x180d3abe8: mov rax, qword ptr [rbp - 0x18]
    rax = v4852;

    // 0x180d3abef: or rax, rdx
    rax = v8194;

    // 0x180d3abf9: add rdx, rsi
    rdx = v8217;

    // 0x180d3abfc: add rax, qword ptr [rbp - 0x150]
    rax = v3804;

    // 0x180d3ac1a: mov r13, qword ptr [rbp - 0x180]
    r13 = v3074;

    // 0x180d3ac21: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3048;

    // 0x180d3ac48: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5154;

    // 0x180d3ac62: or edi, r9d
    rdi = t201;

    // 0x180d3ac65: or edi, r15d
    rdi = t202;

    // 0x180d3ac92: mov rsi, r10
    rsi = v8308;

    // 0x180d3ad52: add rax, rsi
    rax = v8628;

    // 0x180d3ad59: sub rsi, rax
    rsi = v8624;

    // 0x180d3ad66: add rcx, rsi
    rcx = v8650;

    // 0x180d3ad69: imul rcx, qword ptr [rbp - 0x10]
    rcx = t203;

    // 0x180d3ad6e: sub rsi, rcx
    rsi = t204;

    // 0x180d3ad7b: add rdx, rsi
    rdx = t205;

    // 0x180d3ad83: sub rsi, rdx
    rsi = v8664;

    // 0x180d3ad86: mov r9, rsi
    r9 = v8686;

    // 0x180d3ad93: add rsi, r9
    rsi = t206;

    // 0x180d3ad9b: add rdi, r13
    rdi = v8272;

    // 0x180d3ad9e: add rdi, rax
    rdi = v8710;

    // 0x180d3ada1: add rdi, rcx
    rdi = t207;

    // 0x180d3ada4: add rdi, rdx
    rdi = v8726;

    // 0x180d3ada7: add rdi, rsi
    rdi = v8734;

    // 0x180d3adb4: add rax, rdi
    rax = t208;

    // 0x180d3adb7: add rax, qword ptr [rbp - 0x50]
    rax = t209;

    // 0x180d3adc2: pop rbp
    rbp = v2057;

    // 0x180402cb2: mov rsp, r12
    rsp = v7792;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6923;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7131;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7659;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7784;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7908;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7998;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18001bfd3: mov rsi, rcx
    rsi = v8808;

    // 0x18001bfea: mov r8, rdx
    r8 = v8810;

    // 0x18001bfed: imul r8, rax
    r8 = t210;

    // 0x18001bff1: mov r15, r8
    r15 = v8972;

    // 0x18001bff4: shr r15, 0x20
    r15 = t211;

    // 0x18001bff8: mov rcx, r8
    rcx = v8972;

    // 0x18001bffb: shr rcx, 0x3c
    rcx = t212;

    // 0x18001bfff: shr r15, cl
    r15 = t213;

    // 0x18001c002: xor r15, r8
    r15 = t214;

    // 0x18001c005: imul r15, rax
    r15 = t215;

    // 0x18001c009: xor r15, rdx
    r15 = t216;

    // 0x18001c027: imul rax, r15
    rax = t217;

    // 0x18001c035: xor rdi, rdx
    rdi = t218;

    // 0x18001c038: xor rdi, rax
    rdi = t219;

    // 0x18001c045: imul rax, r15
    rax = t220;

    // 0x18001c053: xor rbx, rax
    rbx = t221;

    // 0x18001c09e: imul r15, r14
    r15 = t222;

    // 0x18001c0a9: sub rax, r15
    rax = t223;

    // 0x18001c0ac: mov rcx, rdi
    rcx = v9051;

    // 0x18001c0af: mov rdx, rbx
    rdx = v9066;

    // 0x18001c0b6: pop rbx
    rbx = v8828;

    // 0x18001c0b7: pop rdi
    rdi = v8794;

    // 0x18001c0b8: pop rsi
    rsi = v8836;

    // 0x18001c0b9: pop r12
    r12 = v8830;

    // 0x18001c0bb: pop r13
    r13 = v8840;

    // 0x18001c0bd: pop r14
    r14 = v8820;

    // 0x18001c0bf: pop r15
    r15 = v8816;

    // 0x180185f47: mov rsi, r9
    rsi = v9092;

    // 0x180185f4a: mov rdi, rcx
    rdi = v9113;

    // 0x180185f57: mov r15, rcx
    r15 = v9113;

    // 0x180185f5a: imul r15, r14
    r15 = t224;

    // 0x180185f5e: mov r13, r15
    r13 = v9247;

    // 0x180185f61: shr r13, 0x20
    r13 = t225;

    // 0x180185f65: mov rbx, r15
    rbx = v9247;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t226;

    // 0x180185f6c: mov r12, r13
    r12 = v9253;

    // 0x180185f6f: mov ecx, ebx
    rcx = t227;

    // 0x180185f71: shr r12, cl
    r12 = t228;

    // 0x180185f74: xor r12, r15
    r12 = t229;

    // 0x180185f77: imul r12, r14
    r12 = t230;

    // 0x180185f7b: xor r12, rdi
    r12 = t231;

    // 0x180185f82: or rsi, r8
    rsi = v9085;

    // 0x180185f97: mov ecx, ebx
    rcx = t232;

    // 0x180185f99: shr r13, cl
    r13 = t233;

    // 0x180185f9c: xor r15, r13
    r15 = t234;

    // 0x180185f9f: imul r15, r14
    r15 = t235;

    // 0x180185fa3: xor r15, rdi
    r15 = t236;

    // 0x180185fb0: imul rax, r12
    rax = t237;

    // 0x180185fbb: neg rax
    rax = t238;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t239;

    // 0x180185fd7: neg rax
    rax = t240;

    // 0x180185fe8: imul rax, r12
    rax = t241;

    // 0x180185ff3: neg rax
    rax = t242;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t243;

    // 0x18018600f: neg rax
    rax = t244;

    // 0x180186020: imul rax, r15
    rax = t245;

    // 0x18018602e: xor r8, rdi
    r8 = t246;

    // 0x180186031: xor r8, rax
    r8 = t247;

    // 0x18018603e: imul rax, r12
    rax = t248;

    // 0x180186049: sub r9, rax
    r9 = t249;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef80;

    // 0x18000fb79: mov r11, rdx
    r11 = v9412;

    // 0x18000fb7c: mov r9, rcx
    r9 = v9376;

    // 0x18000fb89: mov rdx, r8
    rdx = v9429;

    // 0x18000fb8c: imul rdx, rax
    rdx = t250;

    // 0x18000fb90: mov r10, rdx
    r10 = v9508;

    // 0x18000fb93: shr r10, 0x20
    r10 = t251;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9508;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t252;

    // 0x18000fb9e: shr r10, cl
    r10 = t253;

    // 0x18000fba1: xor r10, rdx
    r10 = t254;

    // 0x18000fba4: imul r10, rax
    r10 = t255;

    // 0x18000fba8: xor r10, r8
    r10 = t256;

    // 0x18000fbb5: imul rax, r10
    rax = t257;

    // 0x18000fbc3: xor rcx, rax
    rcx = t258;

    // 0x18000fbd0: imul rax, r10
    rax = t259;

    // 0x18000fbde: xor r8, rax
    r8 = t260;

    // 0x18000fbeb: imul rax, r10
    rax = t261;

    // 0x18000fbf9: xor rsi, rax
    rsi = t262;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9563;

    // 0x18000fc04: mov rax, r10
    rax = v9600;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t270;
    *(uint8_t*)0x7fff001fee7e = t271;
    *(uint8_t*)0x7fff001fee7d = t272;
    *(uint8_t*)0x7fff001fee7c = t273;
    *(uint8_t*)0x7fff001fee7b = t274;
    *(uint8_t*)0x7fff001fee7a = t275;
    *(uint8_t*)0x7fff001fee79 = t276;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t284;
    *(uint8_t*)0x7fff001feebe = t285;
    *(uint8_t*)0x7fff001feebd = t286;
    *(uint8_t*)0x7fff001feebc = t287;
    *(uint8_t*)0x7fff001feebb = t288;
    *(uint8_t*)0x7fff001feeba = t289;
    *(uint8_t*)0x7fff001feeb9 = t290;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t291;
    *(uint8_t*)0x7fff001feec6 = t292;
    *(uint8_t*)0x7fff001feec5 = t293;
    *(uint8_t*)0x7fff001feec4 = t294;
    *(uint8_t*)0x7fff001feec3 = t295;
    *(uint8_t*)0x7fff001feec2 = t296;
    *(uint8_t*)0x7fff001feec1 = t297;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t298;
    *(uint8_t*)0x7fff001feee6 = t299;
    *(uint8_t*)0x7fff001feee5 = t300;
    *(uint8_t*)0x7fff001feee4 = t301;
    *(uint8_t*)0x7fff001feee3 = t302;
    *(uint8_t*)0x7fff001feee2 = t303;
    *(uint8_t*)0x7fff001feee1 = t304;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t305;
    *(uint8_t*)0x7fff001feefe = t306;
    *(uint8_t*)0x7fff001feefd = t307;
    *(uint8_t*)0x7fff001feefc = t308;
    *(uint8_t*)0x7fff001feefb = t309;
    *(uint8_t*)0x7fff001feefa = t310;
    *(uint8_t*)0x7fff001feef9 = t311;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t312;
    *(uint8_t*)0x7fff001fef0e = t313;
    *(uint8_t*)0x7fff001fef0d = t314;
    *(uint8_t*)0x7fff001fef0c = t315;
    *(uint8_t*)0x7fff001fef0b = t316;
    *(uint8_t*)0x7fff001fef0a = t317;
    *(uint8_t*)0x7fff001fef09 = t318;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t319;
    *(uint8_t*)0x7fff001fef36 = t320;
    *(uint8_t*)0x7fff001fef35 = t321;
    *(uint8_t*)0x7fff001fef34 = t322;
    *(uint8_t*)0x7fff001fef33 = t323;
    *(uint8_t*)0x7fff001fef32 = t324;
    *(uint8_t*)0x7fff001fef31 = t325;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t333;
    *(uint8_t*)0x7fff001fef7e = t334;
    *(uint8_t*)0x7fff001fef7d = t335;
    *(uint8_t*)0x7fff001fef7c = t336;
    *(uint8_t*)0x7fff001fef7b = t337;
    *(uint8_t*)0x7fff001fef7a = t338;
    *(uint8_t*)0x7fff001fef79 = t339;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t340;
    *(uint8_t*)0x7fff001fefbe = t341;
    *(uint8_t*)0x7fff001fefbd = t342;
    *(uint8_t*)0x7fff001fefbc = t343;
    *(uint8_t*)0x7fff001fefbb = t344;
    *(uint8_t*)0x7fff001fefba = t345;
    *(uint8_t*)0x7fff001fefb9 = t346;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180393230: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815f6446: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815f6457: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d39b78: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d39b97: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa8d61f2a63c7e2ae;

    // 0x180d39ba0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2811;

    // 0x180d39bca: cmp rcx, 0x60
    *(bytes<0>*)<sym> = t347;

    // 0x180d39bce: mov edi, edx
    *(bytes<0>*)<sym> = t348;

    // 0x180d39bd0: adc edi, 0
    *(bytes<0>*)<sym> = t349;

    // 0x180d39bf1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t350;
    *(uint8_t*)0x7fff001fed8e = t351;
    *(uint8_t*)0x7fff001fed8d = t352;
    *(uint8_t*)0x7fff001fed8c = t353;
    *(uint8_t*)0x7fff001fed8b = t354;
    *(uint8_t*)0x7fff001fed8a = t355;
    *(uint8_t*)0x7fff001fed89 = t356;
    *(uint64_t*)0x7fff001fed88 = v2826;

    // 0x180d39bfb: cmp r8, rdi
    *(bytes<0>*)<sym> = t357;

    // 0x180d39bfe: mov edi, edx
    *(bytes<0>*)<sym> = t348;

    // 0x180d39c00: adc edi, 0
    *(bytes<0>*)<sym> = t358;

    // 0x180d39c14: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x89;
    *(uint8_t*)0x7fff001fee06 = 0xea;
    *(uint8_t*)0x7fff001fee05 = 0x4d;
    *(uint8_t*)0x7fff001fee04 = 0x52;
    *(uint8_t*)0x7fff001fee03 = 0x6e;
    *(uint8_t*)0x7fff001fee02 = 0x2a;
    *(uint8_t*)0x7fff001fee01 = 0x41;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x180d39c18: cmp r9, r8
    *(bytes<0>*)<sym> = 0x3dd7ae45002f7ef;

    // 0x180d39c1b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d39c2c: cmp r9, r8
    *(bytes<0>*)<sym> = 0x3dd7ae45002f7f0;

    // 0x180d39c33: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3004;

    // 0x180d39c48: cmp r10, rsi
    *(bytes<0>*)<sym> = t359;

    // 0x180d39c4f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x58;
    *(uint8_t*)0x7fff001fed6e = 0x52;
    *(uint8_t*)0x7fff001fed6d = 0x21;
    *(uint8_t*)0x7fff001fed6c = 0xc4;
    *(uint8_t*)0x7fff001fed6b = 0x24;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0x4b;
    *(uint64_t*)0x7fff001fed68 = v3048;

    // 0x180d39c5b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t360;
    *(uint8_t*)0x7fff001fed76 = t361;
    *(uint8_t*)0x7fff001fed75 = t362;
    *(uint8_t*)0x7fff001fed74 = t363;
    *(uint8_t*)0x7fff001fed73 = t364;
    *(uint8_t*)0x7fff001fed72 = t365;
    *(uint8_t*)0x7fff001fed71 = t366;
    *(uint64_t*)0x7fff001fed70 = v3061;

    // 0x180d39c67: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3074;

    // 0x180d39c73: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t367;
    *(uint8_t*)0x7fff001fecfe = t368;
    *(uint8_t*)0x7fff001fecfd = t369;
    *(uint8_t*)0x7fff001fecfc = t370;
    *(uint8_t*)0x7fff001fecfb = t371;
    *(uint8_t*)0x7fff001fecfa = t372;
    *(uint8_t*)0x7fff001fecf9 = t373;
    *(uint64_t*)0x7fff001fecf8 = v3087;

    // 0x180d39c82: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t374;
    *(uint8_t*)0x7fff001fecf6 = t375;
    *(uint8_t*)0x7fff001fecf5 = t376;
    *(uint8_t*)0x7fff001fecf4 = t377;
    *(uint8_t*)0x7fff001fecf3 = t378;
    *(uint8_t*)0x7fff001fecf2 = t379;
    *(uint8_t*)0x7fff001fecf1 = t380;
    *(uint64_t*)0x7fff001fecf0 = v3100;

    // 0x180d39c91: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t381;
    *(uint8_t*)0x7fff001feda6 = t382;
    *(uint8_t*)0x7fff001feda5 = t383;
    *(uint8_t*)0x7fff001feda4 = t384;
    *(uint8_t*)0x7fff001feda3 = t385;
    *(uint8_t*)0x7fff001feda2 = t386;
    *(uint8_t*)0x7fff001feda1 = t387;
    *(uint64_t*)0x7fff001feda0 = v3113;

    // 0x180d39ca0: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t388;
    *(uint8_t*)0x7fff001fecce = t389;
    *(uint8_t*)0x7fff001feccd = t390;
    *(uint8_t*)0x7fff001feccc = t391;
    *(uint8_t*)0x7fff001feccb = t392;
    *(uint8_t*)0x7fff001fecca = t393;
    *(uint8_t*)0x7fff001fecc9 = t394;
    *(uint64_t*)0x7fff001fecc8 = v3126;

    // 0x180d39caf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v3139;

    // 0x180d39cbb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3152;

    // 0x180d39cc7: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3165;

    // 0x180d39cd6: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3178;

    // 0x180d39ce1: mov r11d, edx
    *(bytes<0>*)<sym> = t348;

    // 0x180d39ce7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
    *(uint64_t*)0x7fff001fee20 = v2843;

    // 0x180d39ceb: adc r11d, 0
    *(bytes<0>*)<sym> = t409;

    // 0x180d39d58: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3336;

    // 0x180d39d74: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d39d7a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3397;

    // 0x180d39d91: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3287;

    // 0x180d39dba: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3332;

    // 0x180d39dca: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d39dd0: mov dword ptr [rbp - 0x80], ebx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x1;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x180d39e01: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180d39e11: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d39e20: mov dword ptr [rbp - 0x3c], edx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x180d39e27: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3617;

    // 0x180d39e58: cmp r11, r9
    *(bytes<0>*)<sym> = t410;

    // 0x180d39e5b: mov r9d, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x180d39e5e: adc r9d, 0
    *(bytes<0>*)<sym> = t412;

    // 0x180d39e66: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3688;

    // 0x180d39e8d: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3733;

    // 0x180d39eba: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x49;
    *(uint8_t*)0x7fff001fecee = 0x21;
    *(uint8_t*)0x7fff001feced = 0xdb;
    *(uint8_t*)0x7fff001fecec = 0x8;
    *(uint8_t*)0x7fff001feceb = 0xd4;
    *(uint8_t*)0x7fff001fecea = 0xf4;
    *(uint8_t*)0x7fff001fece9 = 0x36;
    *(uint64_t*)0x7fff001fece8 = v3777;

    // 0x180d39ed3: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3804;

    // 0x180d39ede: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3825;

    // 0x180d39f00: cmp r11, r10
    *(bytes<0>*)<sym> = v3857;

    // 0x180d39f14: movdqu xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x180d39f97: cmp r9, r8
    *(bytes<0>*)<sym> = t413;

    // 0x180d39f9e: adc eax, 0
    *(bytes<0>*)<sym> = t414;

    // 0x180d39fae: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
    *(uint64_t*)0x7fff001fee20 = v4071;

    // 0x180d39fb6: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t422;
    *(uint8_t*)0x7fff001fee1e = t423;
    *(uint8_t*)0x7fff001fee1d = t424;
    *(uint8_t*)0x7fff001fee1c = t425;
    *(uint8_t*)0x7fff001fee1b = t426;
    *(uint8_t*)0x7fff001fee1a = t427;
    *(uint8_t*)0x7fff001fee19 = t428;
    *(uint64_t*)0x7fff001fee18 = v4099;

    // 0x180d39fde: cmp r9, r8
    *(bytes<0>*)<sym> = v4135;

    // 0x180d3a012: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x180d3a022: cmp r12, r15
    *(bytes<0>*)<sym> = v4269;

    // 0x180d3a02b: cmp r15, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d3a041: cmp r13, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3a06d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4390;

    // 0x180d3a077: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4409;

    // 0x180d3a07e: cmp rdx, r13
    *(bytes<0>*)<sym> = v4409;

    // 0x180d3a085: mov qword ptr [rbx + rdi], r10
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4024;

    // 0x180d3a089: cmp r13, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d3a094: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4470;

    // 0x180d3a1b6: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x56;

    // 0x180d3a1c2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4852;

    // 0x180d3a1de: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4890;

    // 0x180d3a1ef: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4912;

    // 0x180d3a1f9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4930;

    // 0x180d3a200: cmp rax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3a20a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4956;

    // 0x180d3a2a7: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180d3a2b1: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5154;

    // 0x180d3a2d2: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xfd;
    *(uint8_t*)0x7fff001fed06 = 0x61;
    *(uint8_t*)0x7fff001fed05 = 0x6b;
    *(uint8_t*)0x7fff001fed04 = 0xf;
    *(uint8_t*)0x7fff001fed03 = 0xa6;
    *(uint8_t*)0x7fff001fed02 = 0xaf;
    *(uint8_t*)0x7fff001fed01 = 0xc9;
    *(uint64_t*)0x7fff001fed00 = v5182;

    // 0x180d3a308: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb54890cae9542add;

    // 0x180d3a30e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5255;

    // 0x180d3a35a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x20b041ab366fd94;

    // 0x180d3a361: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5354;

    // 0x180d3a3a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f95f61abed0417;

    // 0x180d3a3af: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5451;

    // 0x180d3a3c0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5468;

    // 0x180d3a449: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5625;

    // 0x180d3a460: cmp r10, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x180d3a46a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5666;

    // 0x180d3a4aa: cmp r8, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x180d3a4b1: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t431;
    *(uint8_t*)0x7fff001fee2e = t431;

    // 0x180d3a4e1: mov edi, r10d
    *(bytes<0>*)<sym> = t432;

    // 0x180d3a4f9: cmp r8, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x180d3a500: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t434;
    *(uint32_t*)0x7fff001fedb4 = t435;

    // 0x180d3a542: movzx eax, dil
    *(bytes<0>*)<sym> = t436;
    *(bytes<0>*)<sym> = t437;

    // 0x180d3a546: and eax, esi
    *(bytes<0>*)<sym> = t438;

    // 0x180d3a548: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
    *(uint64_t*)0x7fff001fee20 = v5943;

    // 0x180d3a554: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t446;
    *(uint8_t*)0x7fff001fedee = t447;
    *(uint8_t*)0x7fff001feded = t448;
    *(uint8_t*)0x7fff001fedec = t449;
    *(uint8_t*)0x7fff001fedeb = t450;
    *(uint8_t*)0x7fff001fedea = t451;
    *(uint8_t*)0x7fff001fede9 = t452;
    *(uint64_t*)0x7fff001fede8 = v5965;

    // 0x180d3a5f3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6137;

    // 0x180d3a5fd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6150;

    // 0x180d3a614: cmp r14, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x180d3a61a: mov dword ptr [rbp - 0x74], ebx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t454;
    *(uint32_t*)0x7fff001fedbc = t455;

    // 0x180d3a658: cmp r14, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x180d3a65f: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t457;
    *(uint32_t*)0x7fff001fedc0 = t458;

    // 0x180d3a68e: mov r10d, edi
    *(bytes<0>*)<sym> = t458;

    // 0x180d3a691: or r10d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x180d3a6a0: cmp r14, rax
    *(bytes<0>*)<sym> = t460;

    // 0x180d3a6a6: mov ebx, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x180d3a6a8: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t462;
    *(uint32_t*)0x7fff001fedc4 = t461;

    // 0x180d3a6df: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x48;
    *(uint8_t*)0x7fff001fed56 = 0x3a;
    *(uint8_t*)0x7fff001fed55 = 0xa6;
    *(uint8_t*)0x7fff001fed54 = 0x3f;
    *(uint8_t*)0x7fff001fed53 = 0x97;
    *(uint8_t*)0x7fff001fed52 = 0x8e;
    *(uint8_t*)0x7fff001fed51 = 0xf9;
    *(uint64_t*)0x7fff001fed50 = v6438;

    // 0x180d3a71d: or r10d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x180d3a736: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t464;
    *(uint8_t*)0x7fff001fede6 = t465;
    *(uint8_t*)0x7fff001fede5 = t466;
    *(uint8_t*)0x7fff001fede4 = t467;
    *(uint8_t*)0x7fff001fede3 = t468;
    *(uint8_t*)0x7fff001fede2 = t469;
    *(uint8_t*)0x7fff001fede1 = t470;
    *(uint64_t*)0x7fff001fede0 = v6575;

    // 0x180d3a75c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3a763: cmp rdx, rax
    *(bytes<0>*)<sym> = v6631;

    // 0x180d3a79d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180d3a7ae: cmp rcx, rsi
    *(bytes<0>*)<sym> = v6721;

    // 0x180d3a7e8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6573;

    // 0x180d3a914: cmp r9, r11
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d3a922: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t471;
    *(uint8_t*)0x7fff001fee46 = t472;
    *(uint8_t*)0x7fff001fee45 = t473;
    *(uint8_t*)0x7fff001fee44 = t474;
    *(uint8_t*)0x7fff001fee43 = t475;
    *(uint8_t*)0x7fff001fee42 = t476;
    *(uint8_t*)0x7fff001fee41 = t477;
    *(uint64_t*)0x7fff001fee40 = v7256;

    // 0x180d3a925: mov qword ptr [r15 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t478;
    *(uint8_t*)0x7fff001fee7e = t479;
    *(uint8_t*)0x7fff001fee7d = t480;
    *(uint8_t*)0x7fff001fee7c = t481;
    *(uint8_t*)0x7fff001fee7b = t482;
    *(uint8_t*)0x7fff001fee7a = t483;
    *(uint8_t*)0x7fff001fee79 = t484;
    *(uint64_t*)0x7fff001fee78 = v6923;

    // 0x180d3a929: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t485;
    *(uint8_t*)0x7fff001feebe = t486;
    *(uint8_t*)0x7fff001feebd = t487;
    *(uint8_t*)0x7fff001feebc = t488;
    *(uint8_t*)0x7fff001feebb = t489;
    *(uint8_t*)0x7fff001feeba = t490;
    *(uint8_t*)0x7fff001feeb9 = t491;
    *(uint64_t*)0x7fff001feeb8 = v7131;

    // 0x180d3a939: cmp r12, rbx
    *(bytes<0>*)<sym> = v7214;

    // 0x180d3a941: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3a9af: cmp rax, r10
    *(bytes<0>*)<sym> = v7444;

    // 0x180d3aa29: mov qword ptr [rdi + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t492;
    *(uint8_t*)0x7fff001feec6 = t493;
    *(uint8_t*)0x7fff001feec5 = t494;
    *(uint8_t*)0x7fff001feec4 = t495;
    *(uint8_t*)0x7fff001feec3 = t496;
    *(uint8_t*)0x7fff001feec2 = t497;
    *(uint8_t*)0x7fff001feec1 = t498;
    *(uint64_t*)0x7fff001feec0 = v7659;

    // 0x180d3aa6e: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
    *(uint64_t*)0x7fff001fee20 = v7698;

    // 0x180d3aaad: mov qword ptr [rdi + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t506;
    *(uint8_t*)0x7fff001feefe = t507;
    *(uint8_t*)0x7fff001feefd = t508;
    *(uint8_t*)0x7fff001feefc = t509;
    *(uint8_t*)0x7fff001feefb = t510;
    *(uint8_t*)0x7fff001feefa = t511;
    *(uint8_t*)0x7fff001feef9 = t512;
    *(uint64_t*)0x7fff001feef8 = v7784;

    // 0x180d3ab00: mov qword ptr [rdi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t513;
    *(uint8_t*)0x7fff001fef0e = t514;
    *(uint8_t*)0x7fff001fef0d = t515;
    *(uint8_t*)0x7fff001fef0c = t516;
    *(uint8_t*)0x7fff001fef0b = t517;
    *(uint8_t*)0x7fff001fef0a = t518;
    *(uint8_t*)0x7fff001fef09 = t519;
    *(uint64_t*)0x7fff001fef08 = v7908;

    // 0x180d3ab4e: mov qword ptr [rdi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v7998;

    // 0x180d3aba0: mov eax, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t435;

    // 0x180d3aba9: movzx eax, al
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x180d3abb3: and r8d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x180d3abb9: mov edi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t461;

    // 0x180d3abbe: mov r15d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t458;

    // 0x180d3abc5: mov r9d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t455;

    // 0x180d3abce: movzx eax, dl
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x180d3ac0a: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8242;

    // 0x180d3ac12: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8234;

    // 0x180d3ac62: or edi, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x180d3ac65: or edi, r15d
    *(bytes<0>*)<sym> = t533;

    // 0x180d3ac7c: mov dword ptr [r12 + 0x198], edx
    *(uint32_t*)0x7fff001fefd8 = 0x803dd8d6;

    // 0x180d3acb0: mov dword ptr [r12 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x1;

    // 0x180d3acdb: mov dword ptr [r12 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0x7ab4b693;

    // 0x180d3acf4: mov dword ptr [r12 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x88307628;

    // 0x180d3ad10: mov dword ptr [r12 + 0x1a8], 0x357d291f
    *(uint32_t*)0x7fff001fefe8 = 0x357d291f;

    // 0x180d3ad1c: mov qword ptr [r12 + 0x1ac], rax
    *(uint64_t*)0x7fff001fefec = v8580;

    // 0x180402cb5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x180402cba;

    // 0x180402cc2: call 0x18001bfc4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x180402cc7;

    // 0x18001bfc4: push r15
    *(uint8_t*)0x7fff001feff7 = t534;
    *(uint8_t*)0x7fff001feff6 = t535;
    *(uint8_t*)0x7fff001feff5 = t536;
    *(uint8_t*)0x7fff001feff4 = t537;
    *(uint8_t*)0x7fff001feff3 = t538;
    *(uint8_t*)0x7fff001feff2 = t539;
    *(uint8_t*)0x7fff001feff1 = t540;
    *(uint64_t*)0x7fff001feff0 = v8816;

    // 0x18001bfc6: push r14
    *(uint8_t*)0x7fff001fefef = t541;
    *(uint8_t*)0x7fff001fefee = t542;
    *(uint8_t*)0x7fff001fefed = t543;
    *(uint8_t*)0x7fff001fefeb = t544;
    *(uint8_t*)0x7fff001fefea = t545;
    *(uint8_t*)0x7fff001fefe9 = t546;
    *(uint64_t*)0x7fff001fefe8 = v8820;

    // 0x18001bfc8: push r13
    *(uint8_t*)0x7fff001fefe7 = t547;
    *(uint8_t*)0x7fff001fefe6 = t548;
    *(uint8_t*)0x7fff001fefe5 = t549;
    *(uint8_t*)0x7fff001fefe4 = t550;
    *(uint8_t*)0x7fff001fefe3 = t551;
    *(uint8_t*)0x7fff001fefe2 = t552;
    *(uint8_t*)0x7fff001fefe1 = t553;
    *(uint64_t*)0x7fff001fefe0 = v8840;

    // 0x18001bfca: push r12
    *(uint64_t*)0x7fff001fefd8 = v8830;

    // 0x18001bfcc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t554;
    *(uint8_t*)0x7fff001fefd6 = t555;
    *(uint8_t*)0x7fff001fefd5 = t556;
    *(uint8_t*)0x7fff001fefd4 = t557;
    *(uint8_t*)0x7fff001fefd3 = t558;
    *(uint8_t*)0x7fff001fefd2 = t559;
    *(uint8_t*)0x7fff001fefd1 = t560;
    *(uint64_t*)0x7fff001fefd0 = v8836;

    // 0x18001bfcd: push rdi
    *(uint8_t*)0x7fff001fefcf = t561;
    *(uint8_t*)0x7fff001fefce = t562;
    *(uint8_t*)0x7fff001fefcd = t563;
    *(uint8_t*)0x7fff001fefcc = t564;
    *(uint8_t*)0x7fff001fefcb = t565;
    *(uint8_t*)0x7fff001fefca = t566;
    *(uint8_t*)0x7fff001fefc9 = t567;
    *(uint64_t*)0x7fff001fefc8 = v8794;

    // 0x18001bfce: push rbx
    *(uint8_t*)0x7fff001fefc7 = t568;
    *(uint8_t*)0x7fff001fefc6 = t569;
    *(uint8_t*)0x7fff001fefc5 = t570;
    *(uint8_t*)0x7fff001fefc4 = t571;
    *(uint8_t*)0x7fff001fefc3 = t572;
    *(uint8_t*)0x7fff001fefc2 = t573;
    *(uint8_t*)0x7fff001fefc1 = t574;
    *(uint64_t*)0x7fff001fefc0 = v8828;

    // 0x18001c013: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18001c056: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v9143;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefeb = t585;
    *(uint8_t*)0x7fff001fefea = t586;
    *(uint8_t*)0x7fff001fefe9 = t587;
    *(uint64_t*)0x7fff001fefe8 = v9140;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t588;
    *(uint8_t*)0x7fff001fefe6 = t589;
    *(uint8_t*)0x7fff001fefe5 = t590;
    *(uint8_t*)0x7fff001fefe4 = t591;
    *(uint8_t*)0x7fff001fefe3 = t592;
    *(uint8_t*)0x7fff001fefe2 = t593;
    *(uint8_t*)0x7fff001fefe1 = t594;
    *(uint64_t*)0x7fff001fefe0 = v9137;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9134;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t595;
    *(uint8_t*)0x7fff001fefd6 = t596;
    *(uint8_t*)0x7fff001fefd5 = t597;
    *(uint8_t*)0x7fff001fefd4 = t598;
    *(uint8_t*)0x7fff001fefd3 = t599;
    *(uint8_t*)0x7fff001fefd2 = t600;
    *(uint8_t*)0x7fff001fefd1 = t601;
    *(uint64_t*)0x7fff001fefd0 = v9131;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t602;
    *(uint8_t*)0x7fff001fefce = t603;
    *(uint8_t*)0x7fff001fefcd = t604;
    *(uint8_t*)0x7fff001fefcc = t605;
    *(uint8_t*)0x7fff001fefcb = t606;
    *(uint8_t*)0x7fff001fefca = t607;
    *(uint8_t*)0x7fff001fefc9 = t608;
    *(uint64_t*)0x7fff001fefc8 = v9128;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t609;
    *(uint8_t*)0x7fff001fefc6 = t610;
    *(uint8_t*)0x7fff001fefc5 = t611;
    *(uint8_t*)0x7fff001fefc4 = t612;
    *(uint8_t*)0x7fff001fefc3 = t613;
    *(uint8_t*)0x7fff001fefc2 = t614;
    *(uint8_t*)0x7fff001fefc1 = t615;
    *(uint64_t*)0x7fff001fefc0 = v9125;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9306;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef8f = t617;
    *(uint8_t*)0x7fff001fef8e = t618;
    *(uint8_t*)0x7fff001fef8d = t619;
    *(uint8_t*)0x7fff001fef8c = t620;
    *(uint8_t*)0x7fff001fef8b = t621;
    *(uint8_t*)0x7fff001fef8a = t622;
    *(uint8_t*)0x7fff001fef89 = t623;
    *(uint64_t*)0x7fff001fef88 = v9241;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9358;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t624;
```
