# Devirtualized pseudocode — chain driver_140423703

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140423703` |
| seed | `0xa0842f9c1ed5af86` |
| insns_emulated | `4000` |
| expected_insns | `1222` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa1bcb5074fc3e96e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1369 |
| raw mem_writes | 7247 |
| stmts after lifting | 8616 |
| constant-only writes before fold | 7098 |
| constant-only writes after fold  | 7098 |
| byte-stores coalesced | 272 |
| stmts killed by DCE | 6383 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc7b30116cf1683f
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef08
   rip = 0xa1bcb5074fc3e970
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2822)
    t2 = zext<?>(v2825)
    t3 = (v2835 & v2833)
    t4 = (v2855 >> 0x2a)
    t5 = zext<?>(v2904)
    t6 = zext<?>(v2909)
    t7 = zext<?>(v2942)
    t8 = (v2950 >> 0x1c)
    t9 = (v2968 >> 0x1b)
   t10 = zext<?>(v2993)
   t11 = zext<?>(v2996)
   t12 = (v3056 << 0x1c)
   t13 = (v2943 | v3066)
   t14 = zext<?>(v3080)
   t15 = zext<?>(v3088)
   t16 = (v3096 >> 0x38)
   t17 = concat(extract<63:8>(v2997), (((~(v3171) & ~(v3175)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3171) & ~(v3175)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, extract<7:0>(v3109))
   t20 = concat(0x0, (extract<7:0>(v3109) + (((~(v3171) & ~(v3175)) == 1) ? 0x1 : 0x0)))
   t21 = zext<?>(v3296)
   t22 = (v3297 << 0x38)
   t23 = (v3073 & v3306)
   t24 = (v3308 | v3299)
   t25 = (v3373 - v3315)
   t26 = (v3453 + v3464)
   t27 = (v3466 - v3315)
   t28 = (v3490 + v3482)
   t29 = (v3720 - v3464)
   t30 = (v3730 - v3713)
   t31 = (v3740 + v3732)
   t32 = (v3713 + v3464)
   t33 = -(v3781)
   t34 = (v3957 - v3950)
   t35 = (v3967 + v3959)
   t36 = (v3950 + v3783)
   t37 = (v4128 - v3783)
   t38 = (v4130 + v4059)
   t39 = (v4120 + v3722)
   t40 = (v4021 + v3783)
   t41 = (v4939 ^ v4935)
   t42 = (v4941 * v4935)
   t43 = (v4952 >> 0x3c)
   t44 = (v4978 >> 0x3e)
   t45 = zext<?>(v4989)
   t46 = (v4982 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t47 = (v4992 ^ v4948)
   t48 = (v5017 * v4935)
   t49 = (v5030 ^ v5028)
   t50 = (v5032 * v5028)
   t51 = (v5043 >> 0x3c)
   t52 = (v5052 >> 0x3e)
   t53 = zext<?>(v5063)
   t54 = (v5056 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t55 = (v5066 ^ v5039)
   t56 = (v5073 * v5028)
   t57 = (v5080 ^ v5024)
   t58 = (v5091 ^ v5084)
   t59 = (v5102 ^ v5100)
   t60 = (v5104 * v5100)
   t61 = (v5115 >> 0x3c)
   t62 = (v5124 >> 0x3e)
   t63 = zext<?>(v5135)
   t64 = (v5128 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t65 = (v5138 ^ v5111)
   t66 = (v5145 * v5100)
   t67 = (v5152 ^ v5024)
   t68 = (v5163 ^ v5156)
   t69 = (v5165 | v5093)
   t70 = concat(extract<63:8>(v5111), ((v5217 == 1) ? 0x1 : 0x0))
   t71 = (v5223 ^ v5221)
   t72 = (v5225 * v5221)
   t73 = (v5236 >> 0x3c)
   t74 = (v5245 >> 0x3e)
   t75 = zext<?>(v5256)
   t76 = (v5249 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t77 = concat(extract<63:8>(v5111), 0x0)
   t78 = (v5259 ^ v5232)
   t79 = (v5273 * v5221)
   t80 = (v5280 ^ v5024)
   t81 = concat(0x0, ((v5306 == 1) ? 0x1 : 0x0))
   t82 = (v5314 ^ v5312)
   t83 = (v5316 * v5312)
   t84 = (v5327 >> 0x3c)
   t85 = (v5336 >> 0x3e)
   t86 = zext<?>(v5347)
   t87 = (v5340 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
   t88 = (v5350 ^ v5323)
   t89 = (v5377 * v5312)
   t90 = (v5384 ^ v5024)
   t91 = (v5424 + v5416)
   t92 = (v5436 ^ v5434)
   t93 = (v5438 * v5434)
   t94 = (v5449 >> 0x3c)
   t95 = (v5486 >> 0x4)
   t96 = zext<?>(v5497)
   t97 = (v5490 >> (zext<64>(extract<7:0>(v5451)) & 0x3f))
   t98 = (v5500 ^ v5445)
   t99 = (v5521 * v5434)
  t100 = (v5534 ^ v5532)
  t101 = (v5538 * v5532)
  t102 = (v5549 >> 0x3c)
  t103 = (v5558 >> 0x4)
  t104 = zext<?>(v5569)
  t105 = (v5562 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
  t106 = (v5572 ^ v5545)
  t107 = (v5579 * v5532)
  t108 = (v5586 ^ v5528)
  t109 = concat(0x0, ((v5654 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5658)
  t111 = (v5672 ^ v5668)
  t112 = (v5674 * v5668)
  t113 = (v5685 >> 0x3c)
  t114 = (v5694 >> 0x4)
  t115 = zext<?>(v5705)
  t116 = (v5698 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
  t117 = (v5708 ^ v5681)
  t118 = (v5715 * v5668)
  t119 = (v5722 ^ v5528)
  t120 = concat(0x0, ((v5755 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v5759)
  t122 = (v5771 ^ v5769)
  t123 = (v5773 * v5769)
  t124 = (v5784 >> 0x3c)
  t125 = (v5793 >> 0x4)
  t126 = zext<?>(v5804)
  t127 = (v5797 >> (zext<64>(extract<7:0>(v5786)) & 0x3f))
  t128 = (v5807 ^ v5780)
  t129 = (v5814 * v5769)
  t130 = (v5821 ^ v5528)
  t131 = concat(0x0, ((v5840 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5855)
  t133 = (v5885 ^ v5883)
  t134 = (v5887 * v5883)
  t135 = (v5898 >> 0x3c)
  t136 = (v5907 >> 0x4)
  t137 = zext<?>(v5918)
  t138 = (v5911 >> (zext<64>(extract<7:0>(v5900)) & 0x3f))
  t139 = (v5921 ^ v5894)
  t140 = (v5928 * v5883)
  t141 = (v5935 ^ v5528)
  t142 = (v5999 + v5980)
  t143 = (v6013 ^ v6009)
  t144 = (v6015 * v6009)
  t145 = (v6026 >> 0x3c)
  t146 = zext<?>(v6048)
  t147 = (v6041 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
  t148 = (v6051 ^ v6022)
  t149 = (v6058 * v6009)
  t150 = (v6071 ^ v6069)
  t151 = (v6073 * v6069)
  t152 = (v6084 >> 0x3c)
  t153 = zext<?>(v6106)
  t154 = (v6099 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
  t155 = (v6109 ^ v6080)
  t156 = (v6116 * v6069)
  t157 = (v6123 ^ v6065)
  t158 = concat(0x0, ((v6212 == 1) ? 0x1 : 0x0))
  t159 = (v6218 ^ v6216)
  t160 = (v6220 * v6216)
  t161 = (v6231 >> 0x3c)
  t162 = zext<?>(v6253)
  t163 = (v6246 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
  t164 = (v6256 ^ v6227)
  t165 = (v6280 * v6216)
  t166 = (v6287 ^ v6065)
  t167 = concat(0x0, ((v6320 == 1) ? 0x1 : 0x0))
  t168 = (v6326 ^ v6324)
  t169 = (v6328 * v6324)
  t170 = (v6339 >> 0x3c)
  t171 = zext<?>(v6359)
  t172 = (v6352 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
  t173 = concat(extract<63:8>(v6267), 0x2)
  t174 = (v6362 ^ v6335)
  t175 = (v6379 * v6324)
  t176 = (v6386 ^ v6065)
  t177 = concat(0x0, ((v6405 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6417)
  t179 = (v6011 ^ v6445)
  t180 = (v6447 * v6445)
  t181 = (v6458 >> 0x3c)
  t182 = zext<?>(v6478)
  t183 = (v6471 >> (zext<64>(extract<7:0>(v6460)) & 0x3f))
  t184 = (v6481 ^ v6454)
  t185 = (v6488 * v6445)
  t186 = (v6495 ^ v6065)
  t187 = (v6551 + v6543)
  t188 = (v7079 - v7072)
  t189 = (v7089 + v7081)
  t190 = (v7099 * v7101)
  t191 = (v7101 + v7091)
  t192 = (v7103 + v7091)
  t193 = (v7072 + v3783)
  t194 = (v7245 + v7237)
  t195 = (v7278 * v7280)
  t196 = (v7485 - v7467)
  t197 = (v7495 + v7487)
  t198 = (v7618 + v7497)
  t199 = (v7964 & 0xffffffffffffff00)
  t200 = (v7962 | v7966)
  t201 = (v7980 * v7973)
  t202 = (v7986 * v7973)
  t203 = (v7982 + v7992)
  t204 = (v7988 + v7992)
  t205 = (v8010 + v3783)
  t206 = (v8012 + v7467)
  t207 = (v7994 - v7628)
  t208 = (v8002 - v7628)
  t209 = (v7628 + v8020)
  t210 = (v8157 * v8159)
  t211 = (v8159 - v8165)
  t212 = (v8020 - v8193)
  t213 = (v8161 - v8193)
  t214 = (v8376 + v5388)
  t215 = zext<?>(v8392)
  t216 = zext<?>(v8402)
  t217 = zext<?>(v8405)
  t218 = (v8426 + v5939)
  t219 = zext<?>(v8451)
  t220 = zext<?>(v8454)
  t221 = zext<?>(v8467)
  t222 = zext<?>(v8478)
  t223 = zext<?>(v8501)
  t224 = (v8384 >> 0x20)
  t225 = (v8434 >> 0x20)
  t226 = zext<?>(v8545)
  t227 = zext<?>(v8558)
  t228 = zext<?>(v8569)
  t229 = (v8584 + v6499)
  t230 = zext<?>(v8600)
  t231 = zext<?>(v8603)
  t232 = (v8592 >> 0x20)
  t233 = zext<?>(v8654)
  t234 = zext<?>(v9794)
  t235 = zext<?>(v9871)
  t236 = zext<?>(v10024)
  t237 = zext<?>(v10253)
  t238 = zext<?>(v10292)
  t239 = zext<?>(v10369)
  t240 = zext<?>(v10484)
  t241 = zext<?>(v10523)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2056)
  t271 = extract<55:48>(v2056)
  t272 = extract<47:40>(v2056)
  t273 = extract<39:32>(v2056)
  t274 = extract<31:24>(v2056)
  t275 = extract<23:16>(v2056)
  t276 = extract<15:8>(v2056)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2053)
  t285 = extract<55:48>(v2053)
  t286 = extract<47:40>(v2053)
  t287 = extract<39:32>(v2053)
  t288 = extract<31:24>(v2053)
  t289 = extract<23:16>(v2053)
  t290 = extract<15:8>(v2053)
  t291 = extract<63:56>(v2055)
  t292 = extract<55:48>(v2055)
  t293 = extract<47:40>(v2055)
  t294 = extract<39:32>(v2055)
  t295 = extract<31:24>(v2055)
  t296 = extract<23:16>(v2055)
  t297 = extract<15:8>(v2055)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2403)
  t306 = extract<55:48>(v2403)
  t307 = extract<47:40>(v2403)
  t308 = extract<39:32>(v2403)
  t309 = extract<31:24>(v2403)
  t310 = extract<23:16>(v2403)
  t311 = extract<15:8>(v2403)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2049)
  t320 = extract<55:48>(v2049)
  t321 = extract<47:40>(v2049)
  t322 = extract<39:32>(v2049)
  t323 = extract<31:24>(v2049)
  t324 = extract<23:16>(v2049)
  t325 = extract<15:8>(v2049)
  t326 = extract<63:56>(v2792)
  t327 = extract<55:48>(v2792)
  t328 = extract<47:40>(v2792)
  t329 = extract<39:32>(v2792)
  t330 = extract<31:24>(v2792)
  t331 = extract<23:16>(v2792)
  t332 = extract<15:8>(v2792)
  t333 = extract<31:0>(v2818)
  t334 = (v2822 & 0xfffffff)
  t335 = (v2904 & 0xfffffff)
  t336 = extract<31:0>(v2952)
  t337 = (extract<31:0>(v2952) & 0xfffffff)
  t338 = (v2993 & 0xfffffff)
  t339 = extract<63:56>(v2818)
  t340 = extract<55:48>(v2818)
  t341 = extract<47:40>(v2818)
  t342 = extract<39:32>(v2818)
  t343 = extract<31:24>(v2818)
  t344 = extract<23:16>(v2818)
  t345 = extract<15:8>(v2818)
  t346 = (v2996 - v3080)
  t347 = (extract<7:0>(v3109) + (((~(v3171) & ~(v3175)) == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v3295)
  t349 = extract<63:56>(v3577)
  t350 = extract<55:48>(v3577)
  t351 = extract<47:40>(v3577)
  t352 = extract<39:32>(v3577)
  t353 = extract<31:24>(v3577)
  t354 = extract<23:16>(v3577)
  t355 = extract<15:8>(v3577)
  t356 = extract<63:56>(v3590)
  t357 = extract<55:48>(v3590)
  t358 = extract<47:40>(v3590)
  t359 = extract<39:32>(v3590)
  t360 = extract<31:24>(v3590)
  t361 = extract<23:16>(v3590)
  t362 = extract<15:8>(v3590)
  t363 = extract<63:56>(v3616)
  t364 = extract<55:48>(v3616)
  t365 = extract<47:40>(v3616)
  t366 = extract<39:32>(v3616)
  t367 = extract<31:24>(v3616)
  t368 = extract<23:16>(v3616)
  t369 = extract<15:8>(v3616)
  t370 = extract<63:56>(v3644)
  t371 = extract<55:48>(v3644)
  t372 = extract<47:40>(v3644)
  t373 = extract<39:32>(v3644)
  t374 = extract<31:24>(v3644)
  t375 = extract<23:16>(v3644)
  t376 = extract<15:8>(v3644)
  t377 = extract<63:56>(v3683)
  t378 = extract<55:48>(v3683)
  t379 = extract<47:40>(v3683)
  t380 = extract<39:32>(v3683)
  t381 = extract<31:24>(v3683)
  t382 = extract<23:16>(v3683)
  t383 = extract<15:8>(v3683)
  t384 = extract<63:56>(v3696)
  t385 = extract<55:48>(v3696)
  t386 = extract<47:40>(v3696)
  t387 = extract<39:32>(v3696)
  t388 = extract<31:24>(v3696)
  t389 = extract<23:16>(v3696)
  t390 = extract<15:8>(v3696)
  t391 = extract<63:56>(v3762)
  t392 = extract<55:48>(v3762)
  t393 = extract<47:40>(v3762)
  t394 = extract<39:32>(v3762)
  t395 = extract<31:24>(v3762)
  t396 = extract<23:16>(v3762)
  t397 = extract<15:8>(v3762)
  t398 = extract<63:56>(v3785)
  t399 = extract<55:48>(v3785)
  t400 = extract<47:40>(v3785)
  t401 = extract<39:32>(v3785)
  t402 = extract<31:24>(v3785)
  t403 = extract<23:16>(v3785)
  t404 = extract<15:8>(v3785)
  t405 = extract<63:56>(v3783)
  t406 = extract<55:48>(v3783)
  t407 = extract<47:40>(v3783)
  t408 = extract<39:32>(v3783)
  t409 = extract<31:24>(v3783)
  t410 = extract<23:16>(v3783)
  t411 = extract<15:8>(v3783)
  t412 = extract<63:56>(v4000)
  t413 = extract<55:48>(v4000)
  t414 = extract<47:40>(v4000)
  t415 = extract<39:32>(v4000)
  t416 = extract<31:24>(v4000)
  t417 = extract<23:16>(v4000)
  t418 = extract<15:8>(v4000)
  t419 = extract<63:56>(v4229)
  t420 = extract<55:48>(v4229)
  t421 = extract<47:40>(v4229)
  t422 = extract<39:32>(v4229)
  t423 = extract<31:24>(v4229)
  t424 = extract<23:16>(v4229)
  t425 = extract<15:8>(v4229)
  t426 = extract<31:0>(v4954)
  t427 = extract<31:0>(v5045)
  t428 = extract<31:0>(v5117)
  t429 = extract<31:0>(v5238)
  t430 = (v5284 - v5291)
  t431 = extract<31:0>(v5329)
  t432 = extract<63:56>(v5388)
  t433 = extract<55:48>(v5388)
  t434 = extract<47:40>(v5388)
  t435 = extract<39:32>(v5388)
  t436 = extract<31:24>(v5388)
  t437 = extract<23:16>(v5388)
  t438 = extract<15:8>(v5388)
  t439 = extract<31:0>(v5451)
  t440 = extract<31:0>(v5551)
  t441 = (v5632 - v5639)
  t442 = extract<31:0>(v5656)
  t443 = ((v5654 == 1) ? 0x1 : 0x0)
  t444 = extract<31:0>(v5687)
  t445 = (v5733 - v5740)
  t446 = extract<31:0>(v5757)
  t447 = extract<31:0>(v5786)
  t448 = (v5825 - v5832)
  t449 = ((v5840 == 1) ? 0x1 : 0x0)
  t450 = extract<31:0>(v5844)
  t451 = (v5759 & extract<31:0>(v5844))
  t452 = extract<31:0>(v5900)
  t453 = extract<63:56>(v5939)
  t454 = extract<55:48>(v5939)
  t455 = extract<47:40>(v5939)
  t456 = extract<39:32>(v5939)
  t457 = extract<31:24>(v5939)
  t458 = extract<23:16>(v5939)
  t459 = extract<15:8>(v5939)
  t460 = extract<31:0>(v6028)
  t461 = extract<31:0>(v6086)
  t462 = (v6190 - v6197)
  t463 = extract<31:0>(v6233)
  t464 = (v6298 - v6305)
  t465 = extract<31:0>(v6341)
  t466 = (v6390 - v6397)
  t467 = (extract<31:0>(v6415) & extract<31:0>(v6322))
  t468 = extract<31:0>(v6460)
  t469 = extract<63:56>(v6499)
  t470 = extract<55:48>(v6499)
  t471 = extract<47:40>(v6499)
  t472 = extract<39:32>(v6499)
  t473 = extract<31:24>(v6499)
  t474 = extract<23:16>(v6499)
  t475 = extract<15:8>(v6499)
  t476 = extract<63:56>(v7259)
  t477 = extract<55:48>(v7259)
  t478 = extract<47:40>(v7259)
  t479 = extract<39:32>(v7259)
  t480 = extract<31:24>(v7259)
  t481 = extract<23:16>(v7259)
  t482 = extract<15:8>(v7259)
  t483 = extract<63:56>(v7290)
  t484 = extract<55:48>(v7290)
  t485 = extract<47:40>(v7290)
  t486 = extract<39:32>(v7290)
  t487 = extract<31:24>(v7290)
  t488 = extract<23:16>(v7290)
  t489 = extract<15:8>(v7290)
  t490 = extract<63:56>(v7497)
  t491 = extract<55:48>(v7497)
  t492 = extract<47:40>(v7497)
  t493 = extract<39:32>(v7497)
  t494 = extract<31:24>(v7497)
  t495 = extract<23:16>(v7497)
  t496 = extract<15:8>(v7497)
  t497 = extract<63:56>(v7903)
  t498 = extract<55:48>(v7903)
  t499 = extract<47:40>(v7903)
  t500 = extract<39:32>(v7903)
  t501 = extract<31:24>(v7903)
  t502 = extract<23:16>(v7903)
  t503 = extract<15:8>(v7903)
  t504 = extract<63:56>(v7916)
  t505 = extract<55:48>(v7916)
  t506 = extract<47:40>(v7916)
  t507 = extract<39:32>(v7916)
  t508 = extract<31:24>(v7916)
  t509 = extract<23:16>(v7916)
  t510 = extract<15:8>(v7916)
  t511 = extract<63:56>(v8078)
  t512 = extract<55:48>(v8078)
  t513 = extract<47:40>(v8078)
  t514 = extract<39:32>(v8078)
  t515 = extract<31:24>(v8078)
  t516 = extract<23:16>(v8078)
  t517 = extract<15:8>(v8078)
  t518 = extract<63:56>(v8138)
  t519 = extract<55:48>(v8138)
  t520 = extract<47:40>(v8138)
  t521 = extract<39:32>(v8138)
  t522 = extract<31:24>(v8138)
  t523 = extract<23:16>(v8138)
  t524 = extract<15:8>(v8138)
  t525 = (v8402 & extract<31:0>(v5757))
  t526 = extract<31:0>(v8434)
  t527 = (v8451 - extract<31:0>(v8384))
  t528 = extract<31:0>(v8384)
  t529 = (0x5030e9c5 - v8467)
  t530 = (0xd1b432a5 - v8467)
  t531 = extract<31:24>(v8384)
  t532 = extract<23:16>(v8384)
  t533 = extract<15:8>(v8384)
  t534 = (extract<31:0>(v8538) - extract<31:0>(v8531))
  t535 = extract<31:0>(v8531)
  t536 = (0x6b1275c6 - v8558)
  t537 = extract<31:0>(v8592)
  t538 = (v8600 - v8558)
  t539 = extract<31:24>(v8531)
  t540 = extract<23:16>(v8531)
  t541 = extract<15:8>(v8531)
  t542 = extract<7:0>(v8531)
  t543 = (extract<31:0>(v8647) + 0xcb14d8c0)
  t544 = extract<63:56>(v8944)
  t545 = extract<55:48>(v8944)
  t546 = extract<47:40>(v8944)
  t547 = extract<39:32>(v8944)
  t548 = extract<31:24>(v8944)
  t549 = extract<23:16>(v8944)
  t550 = extract<15:8>(v8944)
  t551 = extract<63:56>(v8950)
  t552 = extract<55:48>(v8950)
  t553 = extract<47:40>(v8950)
  t554 = extract<39:32>(v8950)
  t555 = extract<31:24>(v8950)
  t556 = extract<23:16>(v8950)
  t557 = extract<15:8>(v8950)
  t558 = extract<63:56>(v8958)
  t559 = extract<55:48>(v8958)
  t560 = extract<47:40>(v8958)
  t561 = extract<39:32>(v8958)
  t562 = extract<31:24>(v8958)
  t563 = extract<23:16>(v8958)
  t564 = extract<15:8>(v8958)
  t565 = extract<63:56>(v8988)
  t566 = extract<55:48>(v8988)
  t567 = extract<47:40>(v8988)
  t568 = extract<39:32>(v8988)
  t569 = extract<31:24>(v8988)
  t570 = extract<23:16>(v8988)
  t571 = extract<15:8>(v8988)
  t572 = extract<63:56>(v8968)
  t573 = extract<55:48>(v8968)
  t574 = extract<47:40>(v8968)
  t575 = extract<39:32>(v8968)
  t576 = extract<31:24>(v8968)
  t577 = extract<23:16>(v8968)
  t578 = extract<15:8>(v8968)
  t579 = extract<63:56>(v8972)
  t580 = extract<55:48>(v8972)
  t581 = extract<47:40>(v8972)
  t582 = extract<39:32>(v8972)
  t583 = extract<31:24>(v8972)
  t584 = extract<23:16>(v8972)
  t585 = extract<15:8>(v8972)
  t586 = extract<63:56>(v8974)
  t587 = extract<55:48>(v8974)
  t588 = extract<47:40>(v8974)
  t589 = extract<39:32>(v8974)
  t590 = extract<31:24>(v8974)
  t591 = extract<23:16>(v8974)
  t592 = extract<15:8>(v8974)
  t593 = extract<63:56>(v8980)
  t594 = extract<55:48>(v8980)
  t595 = extract<47:40>(v8980)
  t596 = extract<39:32>(v8980)
  t597 = extract<31:24>(v8980)
  t598 = extract<23:16>(v8980)
  t599 = extract<15:8>(v8980)
  t600 = extract<63:56>(v9360)
  t601 = extract<55:48>(v9360)
  t602 = extract<47:40>(v9360)
  t603 = extract<39:32>(v9360)
  t604 = extract<31:24>(v9360)
  t605 = extract<23:16>(v9360)
  t606 = extract<15:8>(v9360)
  t607 = extract<63:56>(v8990)
  t608 = extract<55:48>(v8990)
  t609 = extract<47:40>(v8990)
  t610 = extract<39:32>(v8990)
  t611 = extract<31:24>(v8990)
  t612 = extract<23:16>(v8990)
  t613 = extract<15:8>(v8990)
  t614 = concat(v9081, v9082, v9083, v9084, v9085, v9086, v9087, v9088, v9062, v9063, v9064, v9065, v9066, v9067, v9068, v9069)
  t615 = concat(v9122, v9123, v9124, v9125, v9126, v9127, v9128, v9129, v9111, v9112, v9113, v9114, v9115, v9116, v9117, v9118)
  t616 = concat(v9228, v9229, v9230, v9231, v9232, v9233, v9234, v9235, v9190, v9191, v9192, v9193, v9194, v9195, v9196, v9197)
  t617 = concat(v9418, v9419, v9420, v9421, v9422, v9423, v9424, v9425, v9407, v9408, v9409, v9410, v9411, v9412, v9413, v9414)
  t618 = concat(v9440, v9441, v9442, v9443, v9444, v9445, v9446, v9447, v9429, v9430, v9431, v9432, v9433, v9434, v9435, v9436)
  t619 = concat(v9481, v9482, v9483, v9484, v9485, v9486, v9487, v9488, v9462, v9463, v9464, v9465, v9466, v9467, v9468, v9469)
  t620 = concat(v9541, v9542, v9543, v9544, v9545, v9546, v9547, v9548, v9522, v9523, v9524, v9525, v9526, v9527, v9528, v9529)
  t621 = concat(v9571, v9572, v9573, v9574, v9575, v9576, v9577, v9578, v9552, v9553, v9554, v9555, v9556, v9557, v9558, v9559)
  t622 = extract<63:56>(v10734)
  t623 = extract<55:48>(v10734)
  t624 = extract<47:40>(v10734)
  t625 = extract<39:32>(v10734)
  t626 = extract<31:24>(v10734)
  t627 = extract<23:16>(v10734)
  t628 = extract<15:8>(v10734)
  t629 = extract<63:56>(v10747)
  t630 = extract<55:48>(v10747)
  t631 = extract<47:40>(v10747)
  t632 = extract<39:32>(v10747)
  t633 = extract<31:24>(v10747)
  t634 = extract<23:16>(v10747)
  t635 = extract<15:8>(v10747)
  t636 = extract<63:56>(v10764)
  t637 = extract<55:48>(v10764)
  t638 = extract<47:40>(v10764)
  t639 = extract<39:32>(v10764)
  t640 = extract<31:24>(v10764)
  t641 = extract<23:16>(v10764)
  t642 = extract<15:8>(v10764)
  t643 = extract<63:56>(v10779)
  t644 = extract<55:48>(v10779)
  t645 = extract<47:40>(v10779)
  t646 = extract<39:32>(v10779)
  t647 = extract<31:24>(v10779)
  t648 = extract<23:16>(v10779)
  t649 = extract<15:8>(v10779)
  t650 = extract<63:56>(v10777)
  t651 = extract<55:48>(v10777)
  t652 = extract<47:40>(v10777)
  t653 = extract<39:32>(v10777)
  t654 = extract<31:24>(v10777)
  t655 = extract<23:16>(v10777)
  t656 = extract<15:8>(v10777)
  t657 = extract<63:56>(v10785)
  t658 = extract<55:48>(v10785)
  t659 = extract<47:40>(v10785)
  t660 = extract<39:32>(v10785)
  t661 = extract<31:24>(v10785)
  t662 = extract<23:16>(v10785)
  t663 = extract<15:8>(v10785)
  t664 = extract<63:56>(v10781)
  t665 = extract<55:48>(v10781)
  t666 = extract<47:40>(v10781)
  t667 = extract<39:32>(v10781)
  t668 = extract<31:24>(v10781)
  t669 = extract<23:16>(v10781)
  t670 = extract<15:8>(v10781)
  t671 = extract<63:56>(v10783)
  t672 = extract<55:48>(v10783)
  t673 = extract<47:40>(v10783)
  t674 = extract<39:32>(v10783)
  t675 = extract<31:24>(v10783)
  t676 = extract<23:16>(v10783)
  t677 = extract<15:8>(v10783)
  t678 = extract<63:56>(v10989)
  t679 = extract<55:48>(v10989)
  t680 = extract<47:40>(v10989)
  t681 = extract<39:32>(v10989)
  t682 = extract<31:24>(v10989)
  t683 = extract<23:16>(v10989)
  t684 = extract<15:8>(v10989)
  t685 = extract<63:56>(v11210)
  t686 = extract<55:48>(v11210)
  t687 = extract<47:40>(v11210)
  t688 = extract<39:32>(v11210)
  t689 = extract<31:24>(v11210)
  t690 = extract<23:16>(v11210)
  t691 = extract<15:8>(v11210)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017bcb2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408768e3: mov rbp, rsp
    rbp = v2770;

    // 0x1408768ed: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1408768f9: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140876905: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x140876912: mov eax, r13d
    rax = t1;

    // 0x140876915: and eax, ecx
    rax = t2;

    // 0x140876921: mov rsi, r9
    rsi = v2792;

    // 0x140876924: and rsi, rdx
    rsi = t3;

    // 0x14087692e: mov rdi, r9
    rdi = v2792;

    // 0x140876931: shr rdi, 0x2a
    rdi = t4;

    // 0x140876939: mov rsi, r10
    rsi = v2805;

    // 0x14087694a: add rsi, rdx
    rsi = v2851;

    // 0x14087694d: lea edx, [rsi + r13]
    rdx = t5;

    // 0x140876951: mov ebx, edx
    rbx = t5;

    // 0x140876953: and ebx, ecx
    rbx = t6;

    // 0x14087695c: sub edx, edi
    rdx = t5;

    // 0x14087695e: and edx, ecx
    rdx = t7;

    // 0x140876960: mov r10, r13
    r10 = v2818;

    // 0x140876963: shr r10, 0x1c
    r10 = t8;

    // 0x140876967: mov r9, rsi
    r9 = v2896;

    // 0x14087696e: mov rdi, r13
    rdi = v2818;

    // 0x140876971: shr rdi, 0x1b
    rdi = t9;

    // 0x140876975: mov r8, rsi
    r8 = v2896;

    // 0x14087697f: lea r11d, [r9 + r10]
    r11 = t10;

    // 0x140876983: and r10d, ecx
    r10 = t11;

    // 0x140876995: add r11d, edi
    r11 = t10;

    // 0x140876998: mov r14d, r11d
    r14 = t10;

    // 0x14087699b: sub r11d, r8d
    r11 = t10;

    // 0x14087699e: sub r11d, eax
    r11 = t10;

    // 0x1408769a1: mov r15d, r11d
    r15 = t10;

    // 0x1408769a4: shl r11, 0x1c
    r11 = t12;

    // 0x1408769a8: or rdx, r11
    rdx = t13;

    // 0x1408769ab: and r14d, ecx
    r14 = t14;

    // 0x1408769ae: and r15d, ecx
    r15 = t15;

    // 0x1408769b1: mov rbx, r13
    rbx = v2818;

    // 0x1408769bb: shr rbx, 0x38
    rbx = t16;

    // 0x1408769bf: mov r11, rsi
    r11 = v2896;

    // 0x1408769c6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1408769ea: seta r10b
    r10 = t17;

    // 0x1408769ff: or dil, r10b
    rdi = t18;

    // 0x140876a26: add r11b, bl
    r11 = t19;

    // 0x140876a29: add r11b, dil
    r11 = t20;

    // 0x140876a2c: add r11b, al
    r11 = t20;

    // 0x140876a2f: movzx eax, r11b
    rax = t21;

    // 0x140876a33: shl rax, 0x38
    rax = t22;

    // 0x140876a41: and rdx, rsi
    rdx = t23;

    // 0x140876a44: or rdx, rax
    rdx = t24;

    // 0x140876a7c: mov rdi, r14
    rdi = v3371;

    // 0x140876a7f: sub rdi, rdx
    rdi = t25;

    // 0x140876a82: mov r8, rdi
    r8 = v3375;

    // 0x140876ab8: mov r11, r10
    r11 = v3436;

    // 0x140876acc: mov rax, rcx
    rax = v3125;

    // 0x140876acf: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2673;

    // 0x140876ad6: mov rbx, qword ptr [r15 + 0x120]
    rbx = v2057;

    // 0x140876add: add r9, rbx
    r9 = t26;

    // 0x140876ae0: sub r9, rdx
    r9 = t27;

    // 0x140876ae3: sub r9, r8
    r9 = v3474;

    // 0x140876af0: add r10, r9
    r10 = t28;

    // 0x140876af3: lea r9, [r8 + rdx]
    r9 = v3315;

    // 0x140876afb: add r9, r10
    r9 = v3500;

    // 0x140876b16: sub rdi, r8
    rdi = v3375;

    // 0x140876b19: sub rdi, r10
    rdi = v3544;

    // 0x140876b20: mov rdx, qword ptr [r15]
    rdx = v2710;

    // 0x140876b2a: mov rdx, qword ptr [r15 + 8]
    rdx = v2048;

    // 0x140876b35: mov rdx, qword ptr [r15 + 0x30]
    rdx = v2050;

    // 0x140876b48: mov rdx, qword ptr [r15 + 0x50]
    rdx = v2054;

    // 0x140876b53: mov rdx, qword ptr [r15 + 0xa8]
    rdx = v2315;

    // 0x140876b5a: mov r10, qword ptr [r15 + 0xc0]
    r10 = v2390;

    // 0x140876b68: mov r10, qword ptr [r15 + 0xe8]
    r10 = v2051;

    // 0x140876b8f: mov r10, qword ptr [r15 + 0x150]
    r10 = v2403;

    // 0x140876b9d: mov r10, qword ptr [r15 + 0x170]
    r10 = v2049;

    // 0x140876bbc: mov rdi, r14
    rdi = v3371;

    // 0x140876bbf: sub rdi, rbx
    rdi = t29;

    // 0x140876bc2: mov r8, rdi
    r8 = v3722;

    // 0x140876bc5: sub r8, r15
    r8 = t30;

    // 0x140876bd2: add r9, r8
    r9 = t31;

    // 0x140876bd9: add r15, rbx
    r15 = t32;

    // 0x140876bdc: add r15, r9
    r15 = v3754;

    // 0x140876be3: mov r8, rbx
    r8 = v3464;

    // 0x140876be6: mov r13, rbx
    r13 = v3464;

    // 0x140876be9: neg r8
    r8 = t33;

    // 0x140876bf0: mov r9, r10
    r9 = v3709;

    // 0x140876c04: mov r8, r9
    r8 = v3804;

    // 0x140876c07: mov r15, r9
    r15 = v3804;

    // 0x140876c22: or r10, r8
    r10 = v3825;

    // 0x140876c25: mov r8, r15
    r8 = v3834;

    // 0x140876c3e: or r10, rcx
    r10 = v3914;

    // 0x140876c52: mov rcx, rdi
    rcx = v3722;

    // 0x140876c55: sub rcx, r8
    rcx = t34;

    // 0x140876c62: add rsi, rcx
    rsi = t35;

    // 0x140876c70: add r8, r13
    r8 = t36;

    // 0x140876c73: add r8, rsi
    r8 = v3992;

    // 0x140876cc7: mov r11, r12
    r11 = v3369;

    // 0x140876cca: mov r9, r15
    r9 = v3834;

    // 0x140876ce6: mov r10, rsi
    r10 = v4120;

    // 0x140876ce9: sub r10, r13
    r10 = t37;

    // 0x140876cec: add r10, r8
    r10 = t38;

    // 0x140876cf3: sub r10, rcx
    r10 = v4138;

    // 0x140876cf6: add r10, r9
    r10 = v4153;

    // 0x140876cf9: add rsi, rdi
    rsi = t39;

    // 0x140876cfc: sub rsi, rcx
    rsi = v4169;

    // 0x140876cff: add rbx, r13
    rbx = t40;

    // 0x140876d02: add rbx, rcx
    rbx = v4185;

    // 0x140876d05: mov r8, qword ptr [rbp - 0x80]
    r8 = v3436;

    // 0x140876d0d: sub rsi, r10
    rsi = v4177;

    // 0x140876d10: add rbx, r10
    rbx = v4193;

    // 0x140876d13: mov r12, qword ptr [rbp - 0x78]
    r12 = v3531;

    // 0x140876d1b: add rbx, rsi
    rbx = v4215;

    // 0x140876d3c: mov r13, rax
    r13 = v3460;

    // 0x140876d53: add rdi, rcx
    rdi = v4250;

    // 0x140876d7a: sub r14, rsi
    r14 = v4329;

    // 0x140876d90: add rdi, rsi
    rdi = v4363;

    // 0x140876d97: add rdi, rcx
    rdi = v4371;

    // 0x140876ddf: sub rcx, rdx
    rcx = v4451;

    // 0x140876df6: add rax, rdx
    rax = v4477;

    // 0x140876e0a: add rcx, rsi
    rcx = v4495;

    // 0x140876e1e: mov rdi, r15
    rdi = v3834;

    // 0x140876e21: xor rdi, rsi
    rdi = v4526;

    // 0x140876e28: mov rdx, rdi
    rdx = v4537;

    // 0x140876e3e: mov r8, rdi
    r8 = v4537;

    // 0x140876e5c: mov r10, r15
    r10 = v3834;

    // 0x140876e5f: xor r10, rsi
    r10 = v4609;

    // 0x140876e66: mov rdx, r10
    rdx = v4620;

    // 0x140876e6d: mov rdi, r10
    rdi = v4620;

    // 0x140876e9b: mov r10, r15
    r10 = v3834;

    // 0x140876e9e: xor r10, r8
    r10 = v4681;

    // 0x140876ea5: mov rdx, r10
    rdx = v4692;

    // 0x140876eac: mov rbx, r10
    rbx = v4692;

    // 0x140876eda: mov rbx, r15
    rbx = v3834;

    // 0x140876edd: mov rsi, r15
    rsi = v3834;

    // 0x140876ee7: xor rbx, r10
    rbx = v4752;

    // 0x140876eee: mov rdx, rbx
    rdx = v4776;

    // 0x140876ef5: mov r15, rbx
    r15 = v4776;

    // 0x140876f2b: mov r10, rsi
    r10 = v4756;

    // 0x140876f2e: xor r10, r8
    r10 = v4852;

    // 0x140876f35: mov rdx, r10
    rdx = v4863;

    // 0x140876f3c: mov r15, r10
    r15 = v4863;

    // 0x140876f65: mov rsi, rcx
    rsi = v4931;

    // 0x140876f72: mov r12, qword ptr [rbp - 0x100]
    r12 = v3616;

    // 0x140876f79: mov r10, r12
    r10 = v4937;

    // 0x140876f7c: xor r10, r8
    r10 = t41;

    // 0x140876f7f: imul r10, r8
    r10 = t42;

    // 0x140876f83: mov rdx, r10
    rdx = v4948;

    // 0x140876f86: shr rdx, 0x3c
    rdx = t43;

    // 0x140876f91: mov rdi, r10
    rdi = v4948;

    // 0x140876f96: shr rdi, cl
    rdi = t44;

    // 0x140876f99: mov ecx, edx
    rcx = t45;

    // 0x140876f9b: shr rdi, cl
    rdi = t46;

    // 0x140876fa7: xor rdi, r10
    rdi = t47;

    // 0x140876faa: imul rdi, r8
    rdi = t48;

    // 0x140876fb8: mov r10, r12
    r10 = v4937;

    // 0x140876fbb: xor r10, r8
    r10 = t49;

    // 0x140876fbe: imul r10, r8
    r10 = t50;

    // 0x140876fc2: mov rdx, r10
    rdx = v5039;

    // 0x140876fc5: shr rdx, 0x3c
    rdx = t51;

    // 0x140876fc9: mov rbx, r10
    rbx = v5039;

    // 0x140876fce: shr rbx, cl
    rbx = t52;

    // 0x140876fd1: mov ecx, edx
    rcx = t53;

    // 0x140876fd3: shr rbx, cl
    rbx = t54;

    // 0x140876fd6: xor rbx, r10
    rbx = t55;

    // 0x140876fd9: imul rbx, r8
    rbx = t56;

    // 0x140876fdd: xor rbx, rdi
    rbx = t57;

    // 0x140876fea: xor r8, rbx
    r8 = t58;

    // 0x140876ff7: mov rbx, r12
    rbx = v4937;

    // 0x140876ffa: xor rbx, r10
    rbx = t59;

    // 0x140876ffd: imul rbx, r10
    rbx = t60;

    // 0x140877001: mov rdx, rbx
    rdx = v5111;

    // 0x140877004: shr rdx, 0x3c
    rdx = t61;

    // 0x140877008: mov r15, rbx
    r15 = v5111;

    // 0x14087700d: shr r15, cl
    r15 = t62;

    // 0x140877010: mov ecx, edx
    rcx = t63;

    // 0x140877012: shr r15, cl
    r15 = t64;

    // 0x140877015: xor r15, rbx
    r15 = t65;

    // 0x140877018: imul r15, r10
    r15 = t66;

    // 0x14087701c: xor r15, rdi
    r15 = t67;

    // 0x140877029: xor rcx, r15
    rcx = t68;

    // 0x140877040: sub r10, r9
    r10 = v5185;

    // 0x140877051: or rcx, r8
    rcx = t69;

    // 0x140877054: sete bl
    rbx = t70;

    // 0x140877061: mov rdx, r12
    rdx = v4937;

    // 0x140877064: xor rdx, rsi
    rdx = t71;

    // 0x140877067: imul rdx, rsi
    rdx = t72;

    // 0x14087706b: mov r8, rdx
    r8 = v5232;

    // 0x14087706e: shr r8, 0x3c
    r8 = t73;

    // 0x140877072: mov r15, rdx
    r15 = v5232;

    // 0x140877077: shr r15, cl
    r15 = t74;

    // 0x14087707a: mov ecx, r8d
    rcx = t75;

    // 0x14087707d: shr r15, cl
    r15 = t76;

    // 0x140877080: and bl, r11b
    rbx = t77;

    // 0x140877083: xor r15, rdx
    r15 = t78;

    // 0x140877086: imul r15, rsi
    r15 = t79;

    // 0x14087708a: xor r15, rdi
    r15 = t80;

    // 0x14087709c: sete dl
    rdx = t81;

    // 0x14087709f: mov r11, rdx
    r11 = v5308;

    // 0x1408770ac: mov r8, r12
    r8 = v4937;

    // 0x1408770af: xor r8, rsi
    r8 = t82;

    // 0x1408770b2: imul r8, rsi
    r8 = t83;

    // 0x1408770b6: mov rdx, r8
    rdx = v5323;

    // 0x1408770b9: shr rdx, 0x3c
    rdx = t84;

    // 0x1408770bd: mov r14, r8
    r14 = v5323;

    // 0x1408770c2: shr r14, cl
    r14 = t85;

    // 0x1408770c5: mov ecx, edx
    rcx = t86;

    // 0x1408770c7: shr r14, cl
    r14 = t87;

    // 0x1408770d7: xor r14, r8
    r14 = t88;

    // 0x1408770da: imul r14, rsi
    r14 = t89;

    // 0x1408770de: xor r14, rdi
    r14 = t90;

    // 0x1408770e8: add r10, r9
    r10 = v5172;

    // 0x1408770eb: mov rax, r14
    rax = v5388;

    // 0x1408770ee: sub rax, r10
    rax = v5414;

    // 0x1408770fb: add rsi, rax
    rsi = t91;

    // 0x140877108: mov r8, r12
    r8 = v4937;

    // 0x14087710b: xor r8, rdi
    r8 = t92;

    // 0x14087710e: imul r8, rdi
    r8 = t93;

    // 0x140877112: mov rdx, r8
    rdx = v5445;

    // 0x140877115: shr rdx, 0x3c
    rdx = t94;

    // 0x140877124: mov r14, r8
    r14 = v5445;

    // 0x140877129: shr r14, cl
    r14 = t95;

    // 0x14087712c: mov ecx, edx
    rcx = t96;

    // 0x14087712e: shr r14, cl
    r14 = t97;

    // 0x140877135: add rsi, r10
    rsi = v5406;

    // 0x140877138: mov r10, rsi
    r10 = v5511;

    // 0x14087713b: xor r14, r8
    r14 = t98;

    // 0x14087713e: imul r14, rdi
    r14 = t99;

    // 0x14087714c: mov r8, r12
    r8 = v4937;

    // 0x14087714f: mov r11, r12
    r11 = v4937;

    // 0x140877152: xor r8, rdi
    r8 = t100;

    // 0x140877155: imul r8, rdi
    r8 = t101;

    // 0x140877159: mov rdx, r8
    rdx = v5545;

    // 0x14087715c: shr rdx, 0x3c
    rdx = t102;

    // 0x140877160: mov r9, r8
    r9 = v5545;

    // 0x140877165: shr r9, cl
    r9 = t103;

    // 0x140877168: mov ecx, edx
    rcx = t104;

    // 0x14087716a: shr r9, cl
    r9 = t105;

    // 0x14087716d: xor r9, r8
    r9 = t106;

    // 0x140877170: imul r9, rdi
    r9 = t107;

    // 0x140877174: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3436;

    // 0x140877187: sub rdx, r10
    rdx = v5601;

    // 0x14087718a: mov r12, r10
    r12 = v5519;

    // 0x140877198: mov r15, rdx
    r15 = v5626;

    // 0x14087719b: xor r9, r14
    r9 = t108;

    // 0x1408771ad: sete dl
    rdx = t109;

    // 0x1408771b0: mov ebx, edx
    rbx = t110;

    // 0x1408771c2: mov r13, r11
    r13 = v5536;

    // 0x1408771c5: mov r9, r11
    r9 = v5536;

    // 0x1408771c8: xor r9, rdi
    r9 = t111;

    // 0x1408771cb: imul r9, rdi
    r9 = t112;

    // 0x1408771cf: mov rdx, r9
    rdx = v5681;

    // 0x1408771d2: shr rdx, 0x3c
    rdx = t113;

    // 0x1408771d6: mov r10, r9
    r10 = v5681;

    // 0x1408771db: shr r10, cl
    r10 = t114;

    // 0x1408771de: mov ecx, edx
    rcx = t115;

    // 0x1408771e0: shr r10, cl
    r10 = t116;

    // 0x1408771e3: xor r10, r9
    r10 = t117;

    // 0x1408771e6: imul r10, rdi
    r10 = t118;

    // 0x1408771ec: xor r10, r14
    r10 = t119;

    // 0x1408771fe: sete dl
    rdx = t120;

    // 0x140877201: mov esi, edx
    rsi = t121;

    // 0x140877213: mov r9, r11
    r9 = v5536;

    // 0x140877216: xor r9, rdi
    r9 = t122;

    // 0x140877219: imul r9, rdi
    r9 = t123;

    // 0x14087721d: mov rdx, r9
    rdx = v5780;

    // 0x140877220: shr rdx, 0x3c
    rdx = t124;

    // 0x140877224: mov r10, r9
    r10 = v5780;

    // 0x140877229: shr r10, cl
    r10 = t125;

    // 0x14087722c: mov ecx, edx
    rcx = t126;

    // 0x14087722e: shr r10, cl
    r10 = t127;

    // 0x140877231: xor r10, r9
    r10 = t128;

    // 0x140877234: imul r10, rdi
    r10 = t129;

    // 0x140877238: xor r10, r14
    r10 = t130;

    // 0x14087724d: sete dl
    rdx = t131;

    // 0x140877256: mov ecx, esi
    rcx = t121;

    // 0x140877258: and ecx, edx
    rcx = t132;

    // 0x14087725c: mov rsi, rcx
    rsi = v5863;

    // 0x14087726d: mov r9, r11
    r9 = v5536;

    // 0x140877270: xor r9, rdi
    r9 = t133;

    // 0x140877273: imul r9, rdi
    r9 = t134;

    // 0x140877277: mov rdx, r9
    rdx = v5894;

    // 0x14087727a: shr rdx, 0x3c
    rdx = t135;

    // 0x14087727e: mov r8, r9
    r8 = v5894;

    // 0x140877283: shr r8, cl
    r8 = t136;

    // 0x140877286: mov ecx, edx
    rcx = t137;

    // 0x140877288: shr r8, cl
    r8 = t138;

    // 0x14087728b: xor r8, r9
    r8 = t139;

    // 0x14087728e: imul r8, rdi
    r8 = t140;

    // 0x140877292: xor r8, r14
    r8 = t141;

    // 0x14087729c: mov rax, r8
    rax = v5939;

    // 0x14087729f: sub rax, r12
    rax = v5957;

    // 0x1408772a2: mov r11, r12
    r11 = v5611;

    // 0x1408772ac: sub rax, r15
    rax = v5959;

    // 0x1408772c0: add r12, rax
    r12 = t142;

    // 0x1408772cd: mov r8, r13
    r8 = v5670;

    // 0x1408772d0: mov r9, r13
    r9 = v5670;

    // 0x1408772d3: xor r9, rdi
    r9 = t143;

    // 0x1408772d6: imul r9, rdi
    r9 = t144;

    // 0x1408772da: mov rax, r9
    rax = v6022;

    // 0x1408772dd: shr rax, 0x3c
    rax = t145;

    // 0x1408772e1: mov r14, r9
    r14 = v6022;

    // 0x1408772e4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4552;

    // 0x1408772ed: shr r14, cl
    r14 = v6035;

    // 0x1408772f0: mov ecx, eax
    rcx = t146;

    // 0x1408772f2: shr r14, cl
    r14 = t147;

    // 0x1408772f5: xor r14, r9
    r14 = t148;

    // 0x1408772f8: imul r14, rdi
    r14 = t149;

    // 0x140877306: mov r10, r13
    r10 = v5670;

    // 0x140877309: xor r10, rbx
    r10 = t150;

    // 0x14087730c: imul r10, rbx
    r10 = t151;

    // 0x140877310: mov rax, r10
    rax = v6080;

    // 0x140877313: shr rax, 0x3c
    rax = t152;

    // 0x140877317: mov r9, r10
    r9 = v6080;

    // 0x14087731c: mov rdi, rdx
    rdi = v6037;

    // 0x14087731f: shr r9, cl
    r9 = v6093;

    // 0x140877322: mov ecx, eax
    rcx = t153;

    // 0x140877324: shr r9, cl
    r9 = t154;

    // 0x140877327: xor r9, r10
    r9 = t155;

    // 0x14087732a: imul r9, rbx
    r9 = t156;

    // 0x140877339: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3531;

    // 0x140877346: add rbx, r11
    rbx = v5967;

    // 0x140877353: sub r10, rbx
    r10 = v6163;

    // 0x140877361: xor r9, r14
    r9 = t157;

    // 0x140877374: sete r15b
    r15 = t158;

    // 0x140877382: mov rax, r13
    rax = v5670;

    // 0x140877385: xor rax, r11
    rax = t159;

    // 0x140877388: imul rax, r11
    rax = t160;

    // 0x14087738c: mov rdx, rax
    rdx = v6227;

    // 0x14087738f: shr rdx, 0x3c
    rdx = t161;

    // 0x140877393: mov r9, rax
    r9 = v6227;

    // 0x140877398: mov r12, rdi
    r12 = v6097;

    // 0x14087739b: shr r9, cl
    r9 = v6240;

    // 0x14087739e: mov ecx, edx
    rcx = t162;

    // 0x1408773a0: shr r9, cl
    r9 = t163;

    // 0x1408773ad: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3930;

    // 0x1408773b1: mov r13, qword ptr [rbp - 0x10]
    r13 = v3762;

    // 0x1408773b9: xor r9, rax
    r9 = t164;

    // 0x1408773bc: imul r9, r11
    r9 = t165;

    // 0x1408773c3: xor r9, r14
    r9 = t166;

    // 0x1408773d5: sete dil
    rdi = t167;

    // 0x1408773e3: mov rax, r8
    rax = v6011;

    // 0x1408773e6: xor rax, rsi
    rax = t168;

    // 0x1408773e9: imul rax, rsi
    rax = t169;

    // 0x1408773ed: mov rdx, rax
    rdx = v6335;

    // 0x1408773f0: shr rdx, 0x3c
    rdx = t170;

    // 0x1408773f4: mov r9, rax
    r9 = v6335;

    // 0x1408773fa: shr r9, cl
    r9 = v6348;

    // 0x1408773fd: mov ecx, edx
    rcx = t171;

    // 0x1408773ff: shr r9, cl
    r9 = t172;

    // 0x14087740c: mov rdx, qword ptr [rbp - 8]
    rdx = v4000;

    // 0x140877410: mov r13b, byte ptr [rbp - 0x40]
    r13 = t173;

    // 0x140877418: xor r9, rax
    r9 = t174;

    // 0x14087741b: imul r9, rsi
    r9 = t175;

    // 0x14087741f: xor r9, r14
    r9 = t176;

    // 0x140877439: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4229;

    // 0x140877446: sete al
    rax = t177;

    // 0x140877449: and eax, edi
    rax = t178;

    // 0x14087744e: mov r15, rax
    r15 = v6425;

    // 0x14087745f: xor r8, rdx
    r8 = t179;

    // 0x140877462: imul r8, rdx
    r8 = t180;

    // 0x140877466: mov rax, r8
    rax = v6454;

    // 0x140877469: shr rax, 0x3c
    rax = t181;

    // 0x14087746d: mov rdi, r8
    rdi = v6454;

    // 0x140877473: shr rdi, cl
    rdi = v6467;

    // 0x140877476: mov ecx, eax
    rcx = t182;

    // 0x140877478: shr rdi, cl
    rdi = t183;

    // 0x14087747b: xor rdi, r8
    rdi = t184;

    // 0x14087747e: imul rdi, rdx
    rdi = t185;

    // 0x140877482: xor rdi, r14
    rdi = t186;

    // 0x140877489: mov rax, rdi
    rax = v6499;

    // 0x14087748c: sub rax, qword ptr [rbp - 0xf0]
    rax = v6517;

    // 0x140877493: sub rax, qword ptr [rbp - 0xf8]
    rax = v6519;

    // 0x14087749a: sub rax, qword ptr [rbp - 0xe8]
    rax = v6527;

    // 0x1408774a1: sub rax, r10
    rax = v6535;

    // 0x1408774ae: add rsi, rax
    rsi = t187;

    // 0x1408774b1: add rbx, qword ptr [rbp - 0xe0]
    rbx = v3564;

    // 0x1408774b8: add rbx, r10
    rbx = v6561;

    // 0x1408774c8: mov r8, rax
    r8 = v6579;

    // 0x1408774cf: mov r14, qword ptr [rbp - 0x28]
    r14 = v2805;

    // 0x1408774d3: mov rdi, r14
    rdi = v6593;

    // 0x1408774e4: mov rax, rdi
    rax = v6597;

    // 0x1408774ea: mov rcx, rax
    rcx = v6608;

    // 0x1408774ed: add r8, rsi
    r8 = v6587;

    // 0x140877506: mov rdx, r14
    rdx = v6593;

    // 0x140877522: mov r8, qword ptr [rbp - 0x88]
    r8 = v3577;

    // 0x140877529: sub r8, r11
    r8 = v6689;

    // 0x14087752c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4999;

    // 0x140877533: mov rsi, r15
    rsi = v6699;

    // 0x14087753a: mov r12, r8
    r12 = v6691;

    // 0x14087753d: add rax, rcx
    rax = v6613;

    // 0x14087754c: lea rdi, [rax + rcx]
    rdi = v6725;

    // 0x14087755d: add rcx, rcx
    rcx = v6731;

    // 0x140877560: mov r8, rdi
    r8 = v6727;

    // 0x140877563: sub rdi, rcx
    rdi = v6727;

    // 0x140877569: mov rcx, rax
    rcx = v6709;

    // 0x14087757c: mov r9, rax
    r9 = v6709;

    // 0x1408775a6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4383;

    // 0x1408775ad: mov r8, qword ptr [rbp - 0x108]
    r8 = v4507;

    // 0x1408775c9: mov r9, r11
    r9 = v6411;

    // 0x1408775d0: mov rdx, rcx
    rdx = v6882;

    // 0x1408775d3: sub rdx, rax
    rdx = v6904;

    // 0x1408775d6: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5195;

    // 0x1408775e1: add rsi, rdx
    rsi = v6916;

    // 0x1408775e4: sub r12, rsi
    r12 = v6707;

    // 0x1408775e7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2792;

    // 0x1408775eb: sub rsi, rax
    rsi = v6936;

    // 0x1408775ee: add rax, rdx
    rax = v6916;

    // 0x1408775f1: sub rsi, rdx
    rsi = v6938;

    // 0x1408775f4: mov rdx, r12
    rdx = v6928;

    // 0x1408775f7: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5359;

    // 0x140877602: add rax, rdx
    rax = v6966;

    // 0x140877605: sub rsi, rdx
    rsi = v6954;

    // 0x140877608: sub r12, rdx
    r12 = v6928;

    // 0x14087760b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5613;

    // 0x140877613: add rax, rsi
    rax = v6996;

    // 0x140877616: sub r12, rsi
    r12 = v6986;

    // 0x140877619: mov r10, qword ptr [rbp - 0x68]
    r10 = v5863;

    // 0x14087761d: or r10, qword ptr [rbp - 0x70]
    r10 = v6173;

    // 0x140877621: mov rdx, r10
    rdx = v7018;

    // 0x140877628: mov r14, qword ptr [rbp - 8]
    r14 = v6425;

    // 0x14087762c: or rdx, r14
    rdx = v7038;

    // 0x140877633: add r12, rax
    r12 = v7000;

    // 0x14087764b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3785;

    // 0x14087764f: sub rdx, rax
    rdx = t188;

    // 0x14087765c: add rdi, rdx
    rdi = t189;

    // 0x140877669: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3590;

    // 0x14087766d: imul rdx, rsi
    rdx = t190;

    // 0x140877671: add rsi, rdi
    rsi = t191;

    // 0x140877674: mov r8, r15
    r8 = v6699;

    // 0x14087767b: add rdx, rdi
    rdx = t192;

    // 0x14087767e: add rdi, r9
    rdi = v7091;

    // 0x140877681: sub rdi, r8
    rdi = v7129;

    // 0x140877684: sub rsi, r8
    rsi = v7107;

    // 0x140877687: sub rdx, r8
    rdx = v7121;

    // 0x14087768a: add rax, qword ptr [rbp - 0xc8]
    rax = t193;

    // 0x140877691: add rax, r8
    rax = v7161;

    // 0x140877698: sub rsi, rdi
    rsi = v7145;

    // 0x14087769b: sub rdx, rdi
    rdx = v7153;

    // 0x14087769e: add rax, rdi
    rax = v7169;

    // 0x1408776a1: mov r9, r10
    r9 = v7018;

    // 0x1408776a4: or r9, rbx
    r9 = v6994;

    // 0x1408776a7: mov rdi, rbx
    rdi = v6994;

    // 0x1408776aa: or r9, r11
    r9 = v6964;

    // 0x1408776ad: mov r12, r11
    r12 = v6964;

    // 0x1408776b4: sub rdx, rsi
    rdx = v7189;

    // 0x1408776b7: add rax, rsi
    rax = v7197;

    // 0x1408776c4: add r10, rax
    r10 = t194;

    // 0x1408776cb: add r10, rdx
    r10 = v7247;

    // 0x1408776dc: mov rax, qword ptr [rbp - 0x50]
    rax = v3644;

    // 0x1408776e0: imul rdx, rax
    rdx = t195;

    // 0x1408776e8: add rdx, rax
    rdx = v7280;

    // 0x1408776ef: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2805;

    // 0x1408776f3: mov rax, rbx
    rax = v7309;

    // 0x1408776f6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3930;

    // 0x1408776fd: mov rdx, rax
    rdx = v7315;

    // 0x140877704: add rsi, rdx
    rsi = v7313;

    // 0x14087770e: add rdx, rcx
    rdx = v7345;

    // 0x140877711: sub rax, rdx
    rax = v7315;

    // 0x140877726: mov r8, rbx
    r8 = v7309;

    // 0x14087772c: lea rdx, [rsi + rcx]
    rdx = v7329;

    // 0x140877730: sub r11, rcx
    r11 = v7377;

    // 0x140877733: add rdx, rax
    rdx = v7385;

    // 0x140877736: sub r11, rax
    r11 = v7387;

    // 0x14087773d: add r11, rdx
    r11 = v7395;

    // 0x14087774a: mov rax, qword ptr [rbp - 0x130]
    rax = v3657;

    // 0x140877759: add r10, rax
    r10 = v7425;

    // 0x140877766: mov rax, qword ptr [rbp - 0x138]
    rax = v3670;

    // 0x140877775: add rbx, rax
    rbx = v7445;

    // 0x140877782: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4266;

    // 0x14087778d: mov rax, qword ptr [rbp - 0x18]
    rax = v3785;

    // 0x140877791: sub rax, rdx
    rax = t196;

    // 0x14087779e: add rdx, rax
    rdx = t197;

    // 0x1408777b7: mov r9, qword ptr [rbp - 0x140]
    r9 = v3339;

    // 0x1408777be: or r9, rax
    r9 = v7542;

    // 0x1408777c1: or r9, rdi
    r9 = v7544;

    // 0x1408777c4: or r9, qword ptr [rbp - 0x68]
    r9 = v7551;

    // 0x1408777c8: or r9, r12
    r9 = v7558;

    // 0x1408777d5: mov rax, r14
    rax = v7516;

    // 0x1408777d8: xor rax, r8
    rax = v7572;

    // 0x1408777df: mov r15, rax
    r15 = v7583;

    // 0x1408777e6: mov r12, rax
    r12 = v7583;

    // 0x1408777e9: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4552;

    // 0x1408777f3: shr r12, cl
    r12 = v7596;

    // 0x1408777fc: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3683;

    // 0x140877803: add rcx, rdx
    rcx = t198;

    // 0x140877806: imul r9, rcx
    r9 = v7620;

    // 0x140877814: mov rdx, r14
    rdx = v7516;

    // 0x140877817: xor rdx, rdi
    rdx = v7632;

    // 0x14087781e: mov rsi, rdx
    rsi = v7643;

    // 0x140877825: mov r15, rdx
    r15 = v7643;

    // 0x14087782b: shr r15, cl
    r15 = v7656;

    // 0x14087784e: mov rdi, r14
    rdi = v7516;

    // 0x140877851: xor rdi, rsi
    rdi = v7705;

    // 0x140877858: mov rax, rdi
    rax = v7716;

    // 0x14087785f: mov r8, rdi
    r8 = v7716;

    // 0x140877865: shr r8, cl
    r8 = v7729;

    // 0x14087788e: xor r14, rsi
    r14 = v7776;

    // 0x140877895: mov rax, r14
    rax = v7785;

    // 0x14087789c: mov rdi, r14
    rdi = v7785;

    // 0x1408778a2: shr rdi, cl
    rdi = v7798;

    // 0x1408778d6: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x1408778dd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6615;

    // 0x1408778e4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7051;

    // 0x1408778ef: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7259;

    // 0x1408778f7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7290;

    // 0x14087791a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3683;

    // 0x140877921: and rcx, 0xffffffffffffff00
    rcx = t199;

    // 0x140877928: or rax, rcx
    rax = t200;

    // 0x140877935: imul rcx, rax
    rcx = t201;

    // 0x140877943: imul rdx, rax
    rdx = t202;

    // 0x140877947: mov rax, qword ptr [rbp - 0x18]
    rax = v7497;

    // 0x14087794b: add rcx, rax
    rcx = t203;

    // 0x14087794e: add rdx, rax
    rdx = t204;

    // 0x14087795b: add rax, qword ptr [rbp - 0xc8]
    rax = t205;

    // 0x140877962: add rax, qword ptr [rbp - 0x20]
    rax = t206;

    // 0x140877966: sub rcx, r9
    rcx = t207;

    // 0x14087796e: sub rdx, r9
    rdx = t208;

    // 0x140877971: sub rdx, rcx
    rdx = v8040;

    // 0x140877974: add r9, rax
    r9 = t209;

    // 0x140877977: add r9, rcx
    r9 = v8056;

    // 0x14087797a: mov r15, qword ptr [rbp - 8]
    r15 = v6425;

    // 0x140877982: add r9, rdx
    r9 = v8064;

    // 0x14087798c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3406;

    // 0x140877993: or rdx, qword ptr [rbp - 0x28]
    rdx = v8097;

    // 0x140877997: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2818;

    // 0x14087799e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3834;

    // 0x1408779a5: sub rcx, rsi
    rcx = v8106;

    // 0x1408779a8: or rdx, r15
    rdx = v8099;

    // 0x1408779ab: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7018;

    // 0x1408779af: or rdx, rbx
    rdx = v8118;

    // 0x1408779b2: imul rdx, rcx
    rdx = v8110;

    // 0x1408779b6: add rdx, rsi
    rdx = v8134;

    // 0x1408779ca: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3696;

    // 0x1408779d1: imul rcx, rdx
    rcx = t210;

    // 0x1408779d5: mov r10, qword ptr [rbp - 0x158]
    r10 = v3603;

    // 0x1408779dc: sub rdx, r10
    rdx = t211;

    // 0x1408779e9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4999;

    // 0x140877a06: add r10, r8
    r10 = v8165;

    // 0x140877a09: sub rax, r10
    rax = t212;

    // 0x140877a0c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5195;

    // 0x140877a17: add r8, rax
    r8 = v8211;

    // 0x140877a1a: sub rdx, r8
    rdx = v8167;

    // 0x140877a1d: mov r8, rdx
    r8 = v8223;

    // 0x140877a20: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5359;

    // 0x140877a2b: mov r11, qword ptr [rbp - 0x38]
    r11 = v6411;

    // 0x140877a32: sub r11, rax
    r11 = v8241;

    // 0x140877a35: sub r11, r8
    r11 = v8249;

    // 0x140877a41: sub rdx, r9
    rdx = v8223;

    // 0x140877a48: sub rcx, r10
    rcx = t213;

    // 0x140877a4b: sub rcx, rax
    rcx = v8283;

    // 0x140877a4e: sub rcx, r8
    rcx = v8291;

    // 0x140877a51: sub rcx, r11
    rcx = v8299;

    // 0x140877a54: add rax, r10
    rax = v8193;

    // 0x140877a57: add rax, r9
    rax = v8315;

    // 0x140877a5a: sub rcx, rdx
    rcx = v8307;

    // 0x140877a5d: add rax, rdx
    rax = v8323;

    // 0x140877a60: mov r10, r15
    r10 = v8072;

    // 0x140877a67: add rax, rcx
    rax = v8339;

    // 0x140877a7b: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3564;

    // 0x140877a85: add rcx, qword ptr [rbp - 0x128]
    rcx = t214;

    // 0x140877a8c: mov edx, dword ptr [rbp - 0x94]
    rdx = t215;

    // 0x140877a95: mov r11d, dword ptr [rbp - 0x9c]
    r11 = t216;

    // 0x140877a9c: and r11d, dword ptr [rbp - 0x98]
    r11 = t217;

    // 0x140877aa6: mov rax, qword ptr [rbp - 0x90]
    rax = v3631;

    // 0x140877abe: add rax, qword ptr [rbp - 0x118]
    rax = t218;

    // 0x140877ac5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3531;

    // 0x140877acd: mov edx, eax
    rdx = t219;

    // 0x140877acf: sub edx, ecx
    rdx = t220;

    // 0x140877ad5: add edx, ecx
    rdx = t221;

    // 0x140877adc: sub ebx, edx
    rbx = t222;

    // 0x140877ae2: add ebx, edx
    rbx = t221;

    // 0x140877ae9: sub edx, ebx
    rdx = t223;

    // 0x140877aef: mov r8, r10
    r8 = v8347;

    // 0x140877af2: add edx, ebx
    rdx = t221;

    // 0x140877afb: shr rcx, 0x20
    rcx = t224;

    // 0x140877aff: shr rax, 0x20
    rax = t225;

    // 0x140877b03: sub eax, ecx
    rax = t226;

    // 0x140877b09: add eax, ecx
    rax = t227;

    // 0x140877b10: sub ecx, eax
    rcx = t228;

    // 0x140877b23: add rdx, qword ptr [rbp - 0x40]
    rdx = t229;

    // 0x140877b27: mov ebx, edx
    rbx = t230;

    // 0x140877b29: sub ebx, eax
    rbx = t231;

    // 0x140877b2b: add eax, ecx
    rax = t227;

    // 0x140877b2d: sub ebx, ecx
    rbx = t231;

    // 0x140877b33: add ebx, eax
    rbx = t227;

    // 0x140877b3c: shr rdx, 0x20
    rdx = t232;

    // 0x140877b40: add edx, 0xcb14d8c0
    rdx = t233;

    // 0x140877b4a: mov rbx, r10
    rbx = v8347;

    // 0x140877b83: add rax, rdi
    rax = v8712;

    // 0x140877b8a: sub rdi, rax
    rdi = v8185;

    // 0x140877b97: add rcx, rdi
    rcx = v8734;

    // 0x140877b9e: sub rdi, rcx
    rdi = v8726;

    // 0x140877bab: add rdx, rdi
    rdx = v8756;

    // 0x140877bb3: sub rdi, rdx
    rdi = v8748;

    // 0x140877bc0: add r8, rdi
    r8 = v8778;

    // 0x140877bc8: sub rdi, r8
    rdi = v8770;

    // 0x140877bd5: add r9, rdi
    r9 = v8800;

    // 0x140877bdd: sub rdi, r9
    rdi = v8792;

    // 0x140877bea: add r10, rdi
    r10 = v8822;

    // 0x140877bf1: add rsi, qword ptr [rbp - 0x90]
    rsi = v3631;

    // 0x140877bf8: add rsi, rax
    rsi = v8836;

    // 0x140877bfb: add rsi, rcx
    rsi = v8844;

    // 0x140877bfe: add rsi, rdx
    rsi = v8852;

    // 0x140877c01: add rsi, r8
    rsi = v8860;

    // 0x140877c04: add rsi, r9
    rsi = v8868;

    // 0x140877c07: add rsi, r10
    rsi = v8876;

    // 0x140877c1b: mov r12, r14
    r12 = v7875;

    // 0x140877c25: pop rbp
    rbp = v2057;

    // 0x140489c47: mov rsp, r12
    rsp = v8910;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7890;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7903;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7916;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7415;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7435;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7455;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8078;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8138;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8353;

    // 0x14038d2f8: pop rax
    rax = v8970;

    // 0x14038d313: pop rax
    rax = v9238;

    // 0x14038d3d5: pop rbx
    rbx = v8988;

    // 0x14038d3d6: pop rax
    rax = v9285;

    // 0x142368f57: mov rax, qword ptr [r12 + 0xb8]
    rax = v9347;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9663;

    // 0x14038efcd: mov rsp, r12
    rsp = v9630;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t241;

    // 0x14038f004: mov r12, rsp
    r12 = v9703;

    // 0x1400dc98e: mov rbp, rsp
    rbp = v10695;

    // 0x1400dc99d: mov r15, qword ptr [r12 + 0x28]
    r15 = v8944;

    // 0x1400dc9a7: mov r13, qword ptr [r12 + 0x48]
    r13 = v8950;

    // 0x1400dc9b0: mov r9, qword ptr [r12 + 0x80]
    r9 = v8958;

    // 0x1400dc9cc: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v8968;

    // 0x1400dc9d8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v8972;

    // 0x1400dc9e0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v8974;

    // 0x1400dc9e8: mov r11, qword ptr [r12 + 0x118]
    r11 = v8980;

    // 0x1400dc9f0: mov r10, qword ptr [r12 + 0x148]
    r10 = v9360;

    // 0x1400dc9f8: mov r14, qword ptr [r12 + 0x150]
    r14 = v8990;

    // 0x1400dca54: cmovne r11, rax
    r11 = v10903;

    // 0x1400dca62: cmovne rdi, r13
    rdi = v10916;

    // 0x1400dca75: cmove rax, rdx
    rax = v10931;

    // 0x1400dca80: cmove rsi, rdx
    rsi = v10937;

    // 0x1400dca84: cmovne r10, rbx
    r10 = v10787;

    // 0x1400dca95: cmovne r14, rdx
    r14 = v10945;

    // 0x1400dca9c: cmove r9, rbx
    r9 = v10949;

    // 0x1400dcaa6: cmove rdx, qword ptr [rbp - 0x20]
    rdx = v10953;

    // 0x1400dcaab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10717;

    // 0x1400dcaaf: xor r13, rdi
    r13 = v10916;

    // 0x1400dcab5: mov rsi, r13
    rsi = v10971;

    // 0x1400dcab8: cmove rsi, r15
    rsi = v10985;

    // 0x1400dcabc: cmove r15, qword ptr [rbp - 0x18]
    r15 = v10730;

    // 0x1400dcac1: cmove r13, qword ptr [rbp - 0x10]
    r13 = v10971;

    // 0x1400dcacd: cmove rax, rdi
    rax = v10993;

    // 0x1400dcadf: cmove rbx, rdi
    rbx = v11016;

    // 0x1400dcb1a: mov rax, qword ptr [rbp - 8]
    rax = v10918;

    // 0x1400dcb4e: pop rbp
    rbp = v8980;

    // 0x140431b06: mov rsp, r12
    rsp = v10676;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11007;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10987;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10989;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10991;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10967;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11115;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8972;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8974;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10941;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10947;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10951;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11204;

    // 0x14014ff7b: mov rax, rcx
    rax = v11198;

    // 0x14014ff88: mov r10, rsi
    r10 = v11332;

    // 0x14014ff8b: imul r10, r8
    r10 = 0xd31094c873d5d2d6;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11340;

    // 0x14014ff96: mov rcx, r10
    rcx = v11340;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11254;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x37e4ba16e3c1c584;

    // 0x14014ffb1: or rax, r9
    rax = v11228;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffeb: xor rcx, rdx
    rcx = 0xdc7b30116cf1683f;

    // 0x140150003: sub r9, rdx
    r9 = 0xa1bcb5074fc3d70a;

    // 0x140150006: mov rdx, rax
    rdx = v11396;

    // 0x140150009: call r9
    rsp = 0x7fff001fef08;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t249;
    *(uint8_t*)0x7fff001fee76 = t250;
    *(uint8_t*)0x7fff001fee75 = t251;
    *(uint8_t*)0x7fff001fee74 = t252;
    *(uint8_t*)0x7fff001fee73 = t253;
    *(uint8_t*)0x7fff001fee72 = t254;
    *(uint8_t*)0x7fff001fee71 = t255;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t263;
    *(uint8_t*)0x7fff001feece = t264;
    *(uint8_t*)0x7fff001feecd = t265;
    *(uint8_t*)0x7fff001feecc = t266;
    *(uint8_t*)0x7fff001feecb = t267;
    *(uint8_t*)0x7fff001feeca = t268;
    *(uint8_t*)0x7fff001feec9 = t269;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t270;
    *(uint8_t*)0x7fff001fee26 = t271;
    *(uint8_t*)0x7fff001fee25 = t272;
    *(uint8_t*)0x7fff001fee24 = t273;
    *(uint8_t*)0x7fff001fee23 = t274;
    *(uint8_t*)0x7fff001fee22 = t275;
    *(uint8_t*)0x7fff001fee21 = t276;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t277;
    *(uint8_t*)0x7fff001fef2e = t278;
    *(uint8_t*)0x7fff001fef2d = t279;
    *(uint8_t*)0x7fff001fef2c = t280;
    *(uint8_t*)0x7fff001fef2b = t281;
    *(uint8_t*)0x7fff001fef2a = t282;
    *(uint8_t*)0x7fff001fef29 = t283;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t284;
    *(uint8_t*)0x7fff001fef3e = t285;
    *(uint8_t*)0x7fff001fef3d = t286;
    *(uint8_t*)0x7fff001fef3c = t287;
    *(uint8_t*)0x7fff001fef3b = t288;
    *(uint8_t*)0x7fff001fef3a = t289;
    *(uint8_t*)0x7fff001fef39 = t290;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t291;
    *(uint8_t*)0x7fff001fef46 = t292;
    *(uint8_t*)0x7fff001fef45 = t293;
    *(uint8_t*)0x7fff001fef44 = t294;
    *(uint8_t*)0x7fff001fef43 = t295;
    *(uint8_t*)0x7fff001fef42 = t296;
    *(uint8_t*)0x7fff001fef41 = t297;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t305;
    *(uint8_t*)0x7fff001fef96 = t306;
    *(uint8_t*)0x7fff001fef95 = t307;
    *(uint8_t*)0x7fff001fef94 = t308;
    *(uint8_t*)0x7fff001fef93 = t309;
    *(uint8_t*)0x7fff001fef92 = t310;
    *(uint8_t*)0x7fff001fef91 = t311;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t312;
    *(uint8_t*)0x7fff001fef9e = t313;
    *(uint8_t*)0x7fff001fef9d = t314;
    *(uint8_t*)0x7fff001fef9c = t315;
    *(uint8_t*)0x7fff001fef9b = t316;
    *(uint8_t*)0x7fff001fef9a = t317;
    *(uint8_t*)0x7fff001fef99 = t318;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042371a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017bcc3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017bcd4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408768e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408768f5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t326;
    *(uint8_t*)0x7fff001fedde = t327;
    *(uint8_t*)0x7fff001feddd = t328;
    *(uint8_t*)0x7fff001feddc = t329;
    *(uint8_t*)0x7fff001feddb = t330;
    *(uint8_t*)0x7fff001fedda = t331;
    *(uint8_t*)0x7fff001fedd9 = t332;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x140876901: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x140876912: mov eax, r13d
    *(bytes<0>*)<sym> = t333;

    // 0x140876915: and eax, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x14087694d: lea edx, [rsi + r13]
    *(bytes<0>*)<sym> = t333;

    // 0x140876953: and ebx, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x14087695e: and edx, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x14087697f: lea r11d, [r9 + r10]
    *(bytes<0>*)<sym> = t336;

    // 0x140876983: and r10d, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x140876988: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876990: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408769ab: and r14d, ecx
    *(bytes<0>*)<sym> = t338;

    // 0x1408769ae: and r15d, ecx
    *(bytes<0>*)<sym> = t338;

    // 0x1408769b4: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t339;
    *(uint8_t*)0x7fff001fecd6 = t340;
    *(uint8_t*)0x7fff001fecd5 = t341;
    *(uint8_t*)0x7fff001fecd4 = t342;
    *(uint8_t*)0x7fff001fecd3 = t343;
    *(uint8_t*)0x7fff001fecd2 = t344;
    *(uint8_t*)0x7fff001fecd1 = t345;
    *(uint64_t*)0x7fff001fecd0 = v2818;

    // 0x1408769ce: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1408769e7: cmp r10d, r14d
    *(bytes<0>*)<sym> = t346;

    // 0x1408769f1: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876a02: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876a0f: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876a2f: movzx eax, r11b
    *(bytes<0>*)<sym> = t347;
    *(bytes<0>*)<sym> = t348;

    // 0x140876a53: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc2a11dad887ce5b;

    // 0x140876a5a: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3339;

    // 0x140876a6e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc2a11dad887ce5c;

    // 0x140876a96: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xac0521ad2ab0f137;

    // 0x140876a9d: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3406;

    // 0x140876ab1: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xac0521ad2ab0f138;

    // 0x140876abb: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3436;

    // 0x140876b0b: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x894c952db71f7afe;

    // 0x140876b12: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3531;

    // 0x140876b23: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x5d;
    *(uint8_t*)0x7fff001fed56 = 0xbf;
    *(uint8_t*)0x7fff001fed55 = 0x56;
    *(uint8_t*)0x7fff001fed54 = 0x5c;
    *(uint8_t*)0x7fff001fed53 = 0x12;
    *(uint8_t*)0x7fff001fed52 = 0x3d;
    *(uint8_t*)0x7fff001fed51 = 0xa3;
    *(uint64_t*)0x7fff001fed50 = v3564;

    // 0x140876b2e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t349;
    *(uint8_t*)0x7fff001fedae = t350;
    *(uint8_t*)0x7fff001fedad = t351;
    *(uint8_t*)0x7fff001fedac = t352;
    *(uint8_t*)0x7fff001fedab = t353;
    *(uint8_t*)0x7fff001fedaa = t354;
    *(uint8_t*)0x7fff001feda9 = t355;
    *(uint64_t*)0x7fff001feda8 = v3577;

    // 0x140876b39: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t356;
    *(uint8_t*)0x7fff001fedee = t357;
    *(uint8_t*)0x7fff001feded = t358;
    *(uint8_t*)0x7fff001fedec = t359;
    *(uint8_t*)0x7fff001fedeb = t360;
    *(uint8_t*)0x7fff001fedea = t361;
    *(uint8_t*)0x7fff001fede9 = t362;
    *(uint64_t*)0x7fff001fede8 = v3590;

    // 0x140876b41: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3603;

    // 0x140876b4c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t363;
    *(uint8_t*)0x7fff001fed36 = t364;
    *(uint8_t*)0x7fff001fed35 = t365;
    *(uint8_t*)0x7fff001fed34 = t366;
    *(uint8_t*)0x7fff001fed33 = t367;
    *(uint8_t*)0x7fff001fed32 = t368;
    *(uint8_t*)0x7fff001fed31 = t369;
    *(uint64_t*)0x7fff001fed30 = v3616;

    // 0x140876b61: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3631;

    // 0x140876b6f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t370;
    *(uint8_t*)0x7fff001fede6 = t371;
    *(uint8_t*)0x7fff001fede5 = t372;
    *(uint8_t*)0x7fff001fede4 = t373;
    *(uint8_t*)0x7fff001fede3 = t374;
    *(uint8_t*)0x7fff001fede2 = t375;
    *(uint8_t*)0x7fff001fede1 = t376;
    *(uint64_t*)0x7fff001fede0 = v3644;

    // 0x140876b7a: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3657;

    // 0x140876b88: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3670;

    // 0x140876b96: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t377;
    *(uint8_t*)0x7fff001fed5e = t378;
    *(uint8_t*)0x7fff001fed5d = t379;
    *(uint8_t*)0x7fff001fed5c = t380;
    *(uint8_t*)0x7fff001fed5b = t381;
    *(uint8_t*)0x7fff001fed5a = t382;
    *(uint8_t*)0x7fff001fed59 = t383;
    *(uint64_t*)0x7fff001fed58 = v3683;

    // 0x140876ba4: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t384;
    *(uint8_t*)0x7fff001fecee = t385;
    *(uint8_t*)0x7fff001feced = t386;
    *(uint8_t*)0x7fff001fecec = t387;
    *(uint8_t*)0x7fff001feceb = t388;
    *(uint8_t*)0x7fff001fecea = t389;
    *(uint8_t*)0x7fff001fece9 = t390;
    *(uint64_t*)0x7fff001fece8 = v3696;

    // 0x140876bdf: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
    *(uint64_t*)0x7fff001fee20 = v3762;

    // 0x140876bec: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v3785;

    // 0x140876c14: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x40;

    // 0x140876c2c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876c41: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3930;

    // 0x140876c69: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t405;
    *(uint8_t*)0x7fff001fed6e = t406;
    *(uint8_t*)0x7fff001fed6d = t407;
    *(uint8_t*)0x7fff001fed6c = t408;
    *(uint8_t*)0x7fff001fed6b = t409;
    *(uint8_t*)0x7fff001fed6a = t410;
    *(uint8_t*)0x7fff001fed69 = t411;
    *(uint64_t*)0x7fff001fed68 = v3783;

    // 0x140876c76: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t412;
    *(uint8_t*)0x7fff001fee2e = t413;
    *(uint8_t*)0x7fff001fee2d = t414;
    *(uint8_t*)0x7fff001fee2c = t415;
    *(uint8_t*)0x7fff001fee2b = t416;
    *(uint8_t*)0x7fff001fee2a = t417;
    *(uint8_t*)0x7fff001fee29 = t418;
    *(uint64_t*)0x7fff001fee28 = v4000;

    // 0x140876cd1: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876d1e: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t419;
    *(uint8_t*)0x7fff001fedfe = t420;
    *(uint8_t*)0x7fff001fedfd = t421;
    *(uint8_t*)0x7fff001fedfc = t422;
    *(uint8_t*)0x7fff001fedfb = t423;
    *(uint8_t*)0x7fff001fedfa = t424;
    *(uint8_t*)0x7fff001fedf9 = t425;
    *(uint64_t*)0x7fff001fedf8 = v4229;

    // 0x140876d9a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xbb;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0x41;
    *(uint8_t*)0x7fff001fed24 = 0xcb;
    *(uint8_t*)0x7fff001fed23 = 0xdf;
    *(uint8_t*)0x7fff001fed22 = 0x50;
    *(uint8_t*)0x7fff001fed21 = 0x7b;
    *(uint64_t*)0x7fff001fed20 = v4383;

    // 0x140876e0d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x1b;
    *(uint8_t*)0x7fff001fed29 = 0xea;
    *(uint64_t*)0x7fff001fed28 = v4507;

    // 0x140876e34: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4552;

    // 0x140876ee0: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3834;

    // 0x140876f5f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb2d52db0f2f82510;

    // 0x140876f99: mov ecx, edx
    *(bytes<0>*)<sym> = t426;

    // 0x140876fa0: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4999;

    // 0x140876fd1: mov ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x140877010: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x140877046: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5195;

    // 0x14087707a: mov ecx, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x140877099: cmp r15, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1408770c5: mov ecx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x1408770d0: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v5359;

    // 0x1408770e1: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t432;
    *(uint8_t*)0x7fff001fed0e = t433;
    *(uint8_t*)0x7fff001fed0d = t434;
    *(uint8_t*)0x7fff001fed0c = t435;
    *(uint8_t*)0x7fff001fed0b = t436;
    *(uint8_t*)0x7fff001fed0a = t437;
    *(uint8_t*)0x7fff001fed09 = t438;
    *(uint64_t*)0x7fff001fed08 = v5388;

    // 0x140877119: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4266;

    // 0x14087712c: mov ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x140877168: mov ecx, edx
    *(bytes<0>*)<sym> = t440;

    // 0x140877190: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5613;

    // 0x1408771aa: cmp r9, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x1408771b0: mov ebx, edx
    *(bytes<0>*)<sym> = t442;

    // 0x1408771b2: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed94 = t443;
    *(uint32_t*)0x7fff001fed94 = t442;

    // 0x1408771de: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x1408771fb: cmp r10, rcx
    *(bytes<0>*)<sym> = t445;

    // 0x140877201: mov esi, edx
    *(bytes<0>*)<sym> = t446;

    // 0x140877203: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = t446;

    // 0x14087722c: mov ecx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x140877245: cmp r10, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x140877250: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9c = t449;
    *(uint32_t*)0x7fff001fed9c = t450;

    // 0x140877258: and ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x14087725f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5863;

    // 0x140877286: mov ecx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x140877295: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t453;
    *(uint8_t*)0x7fff001fed1e = t454;
    *(uint8_t*)0x7fff001fed1d = t455;
    *(uint8_t*)0x7fff001fed1c = t456;
    *(uint8_t*)0x7fff001fed1b = t457;
    *(uint8_t*)0x7fff001fed1a = t458;
    *(uint8_t*)0x7fff001fed19 = t459;
    *(uint64_t*)0x7fff001fed18 = v5939;

    // 0x1408772a5: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5611;

    // 0x1408772af: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5630;

    // 0x1408772f0: mov ecx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x140877322: mov ecx, eax
    *(bytes<0>*)<sym> = t461;

    // 0x140877332: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6127;

    // 0x140877359: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6173;

    // 0x140877371: cmp r9, rax
    *(bytes<0>*)<sym> = t462;

    // 0x14087739e: mov ecx, edx
    *(bytes<0>*)<sym> = t463;

    // 0x1408773b5: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x467 = 0x0;
    *(uint8_t*)0x466 = 0x0;
    *(uint8_t*)0x465 = 0x0;
    *(uint8_t*)0x464 = 0x0;
    *(uint8_t*)0x463 = 0x0;
    *(uint8_t*)0x462 = 0x0;
    *(uint8_t*)0x461 = 0x0;
    *(uint64_t*)0x460 = v6265;

    // 0x1408773d2: cmp r9, rax
    *(bytes<0>*)<sym> = t464;

    // 0x1408773fd: mov ecx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x140877414: mov byte ptr [rcx + rdx], r13b
    *(uint8_t*)0x468 = 0x2;

    // 0x14087742c: cmp r9, rax
    *(bytes<0>*)<sym> = t466;

    // 0x140877449: and eax, edi
    *(bytes<0>*)<sym> = t467;

    // 0x140877451: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6425;

    // 0x140877476: mov ecx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x140877485: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t469;
    *(uint8_t*)0x7fff001fedf6 = t470;
    *(uint8_t*)0x7fff001fedf5 = t471;
    *(uint8_t*)0x7fff001fedf4 = t472;
    *(uint8_t*)0x7fff001fedf3 = t473;
    *(uint8_t*)0x7fff001fedf2 = t474;
    *(uint8_t*)0x7fff001fedf1 = t475;
    *(uint64_t*)0x7fff001fedf0 = v6499;

    // 0x1408774f0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6615;

    // 0x14087758e: cmp r8, r9
    *(bytes<0>*)<sym> = v6790;

    // 0x140877597: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408775b4: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xea;
    *(uint64_t*)0x7fff001ff008 = v6854;

    // 0x1408775cc: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6411;

    // 0x140877624: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v7018;

    // 0x140877636: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v7051;

    // 0x1408776ce: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t476;
    *(uint8_t*)0x7fff001fedee = t477;
    *(uint8_t*)0x7fff001feded = t478;
    *(uint8_t*)0x7fff001fedec = t479;
    *(uint8_t*)0x7fff001fedeb = t480;
    *(uint8_t*)0x7fff001fedea = t481;
    *(uint8_t*)0x7fff001fede9 = t482;
    *(uint64_t*)0x7fff001fede8 = v7259;

    // 0x1408776eb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t483;
    *(uint8_t*)0x7fff001fede6 = t484;
    *(uint8_t*)0x7fff001fede5 = t485;
    *(uint8_t*)0x7fff001fede4 = t486;
    *(uint8_t*)0x7fff001fede3 = t487;
    *(uint8_t*)0x7fff001fede2 = t488;
    *(uint8_t*)0x7fff001fede1 = t489;
    *(uint64_t*)0x7fff001fede0 = v7290;

    // 0x140877789: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7467;

    // 0x1408777a1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t490;
    *(uint8_t*)0x7fff001fee1e = t491;
    *(uint8_t*)0x7fff001fee1d = t492;
    *(uint8_t*)0x7fff001fee1c = t493;
    *(uint8_t*)0x7fff001fee1b = t494;
    *(uint8_t*)0x7fff001fee1a = t495;
    *(uint8_t*)0x7fff001fee19 = t496;
    *(uint64_t*)0x7fff001fee18 = v7497;

    // 0x1408777b3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7524;

    // 0x1408778e1: mov qword ptr [r14], rcx
    *(uint64_t*)0x7fff001fee40 = v7877;

    // 0x1408778eb: mov qword ptr [r14 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v7890;

    // 0x1408778f3: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t497;
    *(uint8_t*)0x7fff001fee76 = t498;
    *(uint8_t*)0x7fff001fee75 = t499;
    *(uint8_t*)0x7fff001fee74 = t500;
    *(uint8_t*)0x7fff001fee73 = t501;
    *(uint8_t*)0x7fff001fee72 = t502;
    *(uint8_t*)0x7fff001fee71 = t503;
    *(uint64_t*)0x7fff001fee70 = v7903;

    // 0x1408778fb: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t504;
    *(uint8_t*)0x7fff001fef2e = t505;
    *(uint8_t*)0x7fff001fef2d = t506;
    *(uint8_t*)0x7fff001fef2c = t507;
    *(uint8_t*)0x7fff001fef2b = t508;
    *(uint8_t*)0x7fff001fef2a = t509;
    *(uint8_t*)0x7fff001fef29 = t510;
    *(uint64_t*)0x7fff001fef28 = v7916;

    // 0x140877902: mov qword ptr [r14 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v7415;

    // 0x140877909: mov qword ptr [r14 + 0x108], r10
    *(uint64_t*)0x7fff001fef48 = v7435;

    // 0x140877910: mov qword ptr [r14 + 0x128], rbx
    *(uint64_t*)0x7fff001fef68 = v7455;

    // 0x140877985: mov qword ptr [r14 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t511;
    *(uint8_t*)0x7fff001fef96 = t512;
    *(uint8_t*)0x7fff001fef95 = t513;
    *(uint8_t*)0x7fff001fef94 = t514;
    *(uint8_t*)0x7fff001fef93 = t515;
    *(uint8_t*)0x7fff001fef92 = t516;
    *(uint8_t*)0x7fff001fef91 = t517;
    *(uint64_t*)0x7fff001fef90 = v8078;

    // 0x1408779b9: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t518;
    *(uint8_t*)0x7fff001fef9e = t519;
    *(uint8_t*)0x7fff001fef9d = t520;
    *(uint8_t*)0x7fff001fef9c = t521;
    *(uint8_t*)0x7fff001fef9b = t522;
    *(uint8_t*)0x7fff001fef9a = t523;
    *(uint8_t*)0x7fff001fef99 = t524;
    *(uint64_t*)0x7fff001fef98 = v8138;

    // 0x140877a6a: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8353;

    // 0x140877a8c: mov edx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t450;

    // 0x140877a95: mov r11d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t442;

    // 0x140877a9c: and r11d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t525;

    // 0x140877acd: mov edx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x140877acf: sub edx, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x140877ad5: add edx, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x140877adc: sub ebx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x140877ae9: sub edx, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x140877af4: mov dword ptr [r14 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = t531;
    *(uint8_t*)0x7fff001fefda = t532;
    *(uint8_t*)0x7fff001fefd9 = t533;
    *(uint32_t*)0x7fff001fefd8 = v8467;

    // 0x140877b03: sub eax, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x140877b09: add eax, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x140877b10: sub ecx, eax
    *(bytes<0>*)<sym> = t536;

    // 0x140877b27: mov ebx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x140877b29: sub ebx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x140877b35: mov dword ptr [r14 + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = t539;
    *(uint8_t*)0x7fff001fefde = t540;
    *(uint8_t*)0x7fff001fefdd = t541;
    *(uint8_t*)0x7fff001fefdc = t542;
    *(uint32_t*)0x7fff001fefdc = v8558;

    // 0x140877b40: add edx, 0xcb14d8c0
    *(bytes<0>*)<sym> = t543;

    // 0x140877b53: mov dword ptr [r14 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0x34eb2740;

    // 0x140877b67: mov dword ptr [r14 + 0x1a4], 0xe4392407
    *(uint32_t*)0x7fff001fefe4 = 0xe4392407;

    // 0x140877b72: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8686;

    // 0x140489c57: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x140489c5b;

    // 0x140463aa0: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140463aa5;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v8938;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t544;
    *(uint8_t*)0x7fff001fee66 = t545;
    *(uint8_t*)0x7fff001fee65 = t546;
    *(uint8_t*)0x7fff001fee64 = t547;
    *(uint8_t*)0x7fff001fee63 = t548;
    *(uint8_t*)0x7fff001fee62 = t549;
    *(uint8_t*)0x7fff001fee61 = t550;
    *(uint64_t*)0x7fff001fee60 = v8944;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8948;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t551;
    *(uint8_t*)0x7fff001fee86 = t552;
    *(uint8_t*)0x7fff001fee85 = t553;
    *(uint8_t*)0x7fff001fee84 = t554;
    *(uint8_t*)0x7fff001fee83 = t555;
    *(uint8_t*)0x7fff001fee82 = t556;
    *(uint8_t*)0x7fff001fee81 = t557;
    *(uint64_t*)0x7fff001fee80 = v8950;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t558;
    *(uint8_t*)0x7fff001feebe = t559;
    *(uint8_t*)0x7fff001feebd = t560;
    *(uint8_t*)0x7fff001feebc = t561;
    *(uint8_t*)0x7fff001feebb = t562;
    *(uint8_t*)0x7fff001feeba = t563;
    *(uint8_t*)0x7fff001feeb9 = t564;
    *(uint64_t*)0x7fff001feeb8 = v8958;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8970;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9224;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9238;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9272;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9285;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t565;
    *(uint8_t*)0x7fff001fee1e = t566;
    *(uint8_t*)0x7fff001fee1d = t567;
    *(uint8_t*)0x7fff001fee1c = t568;
    *(uint8_t*)0x7fff001fee1b = t569;
    *(uint8_t*)0x7fff001fee1a = t570;
    *(uint8_t*)0x7fff001fee19 = t571;
    *(uint64_t*)0x7fff001fee18 = v8988;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9347;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t572;
    *(uint8_t*)0x7fff001fef1e = t573;
    *(uint8_t*)0x7fff001fef1d = t574;
    *(uint8_t*)0x7fff001fef1c = t575;
    *(uint8_t*)0x7fff001fef1b = t576;
    *(uint8_t*)0x7fff001fef1a = t577;
    *(uint8_t*)0x7fff001fef19 = t578;
    *(uint64_t*)0x7fff001fef18 = v8968;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9363;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t579;
    *(uint8_t*)0x7fff001fef2e = t580;
    *(uint8_t*)0x7fff001fef2d = t581;
    *(uint8_t*)0x7fff001fef2c = t582;
    *(uint8_t*)0x7fff001fef2b = t583;
    *(uint8_t*)0x7fff001fef2a = t584;
    *(uint8_t*)0x7fff001fef29 = t585;
    *(uint64_t*)0x7fff001fef28 = v8972;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t586;
    *(uint8_t*)0x7fff001fef36 = t587;
    *(uint8_t*)0x7fff001fef35 = t588;
    *(uint8_t*)0x7fff001fef34 = t589;
    *(uint8_t*)0x7fff001fef33 = t590;
    *(uint8_t*)0x7fff001fef32 = t591;
    *(uint8_t*)0x7fff001fef31 = t592;
    *(uint64_t*)0x7fff001fef30 = v8974;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8976;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t593;
    *(uint8_t*)0x7fff001fef56 = t594;
    *(uint8_t*)0x7fff001fef55 = t595;
    *(uint8_t*)0x7fff001fef54 = t596;
    *(uint8_t*)0x7fff001fef53 = t597;
    *(uint8_t*)0x7fff001fef52 = t598;
    *(uint8_t*)0x7fff001fef51 = t599;
    *(uint64_t*)0x7fff001fef50 = v8980;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8982;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t600;
    *(uint8_t*)0x7fff001fef86 = t601;
    *(uint8_t*)0x7fff001fef85 = t602;
    *(uint8_t*)0x7fff001fef84 = t603;
    *(uint8_t*)0x7fff001fef83 = t604;
    *(uint8_t*)0x7fff001fef82 = t605;
    *(uint8_t*)0x7fff001fef81 = t606;
    *(uint64_t*)0x7fff001fef80 = v9360;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t607;
    *(uint8_t*)0x7fff001fef8e = t608;
    *(uint8_t*)0x7fff001fef8d = t609;
    *(uint8_t*)0x7fff001fef8c = t610;
    *(uint8_t*)0x7fff001fef8b = t611;
    *(uint8_t*)0x7fff001fef8a = t612;
    *(uint8_t*)0x7fff001fef89 = t613;
    *(uint64_t*)0x7fff001fef88 = v8990;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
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

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x60;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x4;
    *(uint64_t*)0x7fff001fefa0 = v8994;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x142368f72: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9663;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9685;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t614;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v9081;
    *(uint8_t*)0x7fff001fedce = v9082;
    *(uint8_t*)0x7fff001fedcd = v9083;
    *(uint8_t*)0x7fff001fedcc = v9084;
    *(uint8_t*)0x7fff001fedcb = v9085;
    *(uint8_t*)0x7fff001fedca = v9086;
    *(uint8_t*)0x7fff001fedc9 = v9087;
    *(uint8_t*)0x7fff001fedc7 = v9062;
    *(uint8_t*)0x7fff001fedc6 = v9063;
    *(uint8_t*)0x7fff001fedc5 = v9064;
    *(uint8_t*)0x7fff001fedc4 = v9065;
    *(uint8_t*)0x7fff001fedc3 = v9066;
    *(uint8_t*)0x7fff001fedc2 = v9067;
    *(uint8_t*)0x7fff001fedc1 = v9068;
    *(uint128_t*)0x7fff001fedc0 = v9794;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t615;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v9122;
    *(uint8_t*)0x7fff001fedee = v9123;
    *(uint8_t*)0x7fff001feded = v9124;
    *(uint8_t*)0x7fff001fedec = v9125;
    *(uint8_t*)0x7fff001fedeb = v9126;
    *(uint8_t*)0x7fff001fedea = v9127;
    *(uint8_t*)0x7fff001fede9 = v9128;
    *(uint8_t*)0x7fff001fede7 = v9111;
    *(uint8_t*)0x7fff001fede6 = v9112;
    *(uint8_t*)0x7fff001fede5 = v9113;
    *(uint8_t*)0x7fff001fede4 = v9114;
    *(uint8_t*)0x7fff001fede3 = v9115;
    *(uint8_t*)0x7fff001fede2 = v9116;
    *(uint8_t*)0x7fff001fede1 = v9117;
    *(uint128_t*)0x7fff001fede0 = v9871;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t616;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v9228;
    *(uint8_t*)0x7fff001fee2e = v9229;
    *(uint8_t*)0x7fff001fee2d = v9230;
    *(uint8_t*)0x7fff001fee2c = v9231;
    *(uint8_t*)0x7fff001fee2b = v9232;
    *(uint8_t*)0x7fff001fee2a = v9233;
    *(uint8_t*)0x7fff001fee29 = v9234;
    *(uint8_t*)0x7fff001fee27 = v9190;
    *(uint8_t*)0x7fff001fee26 = v9191;
    *(uint8_t*)0x7fff001fee25 = v9192;
    *(uint8_t*)0x7fff001fee24 = v9193;
    *(uint8_t*)0x7fff001fee23 = v9194;
    *(uint8_t*)0x7fff001fee22 = v9195;
    *(uint8_t*)0x7fff001fee21 = v9196;
    *(uint128_t*)0x7fff001fee20 = v10024;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x40;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x3d;
    *(uint8_t*)0x7fff001fee58 = 0xc3;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t617;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9418;
    *(uint8_t*)0x7fff001fee8e = v9419;
    *(uint8_t*)0x7fff001fee8d = v9420;
    *(uint8_t*)0x7fff001fee8c = v9421;
    *(uint8_t*)0x7fff001fee8b = v9422;
    *(uint8_t*)0x7fff001fee8a = v9423;
    *(uint8_t*)0x7fff001fee89 = v9424;
    *(uint8_t*)0x7fff001fee87 = v9407;
    *(uint8_t*)0x7fff001fee86 = v9408;
    *(uint8_t*)0x7fff001fee85 = v9409;
    *(uint8_t*)0x7fff001fee84 = v9410;
    *(uint8_t*)0x7fff001fee83 = v9411;
    *(uint8_t*)0x7fff001fee82 = v9412;
    *(uint8_t*)0x7fff001fee81 = v9413;
    *(uint128_t*)0x7fff001fee80 = v10253;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t618;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v9440;
    *(uint8_t*)0x7fff001fee9e = v9441;
    *(uint8_t*)0x7fff001fee9d = v9442;
    *(uint8_t*)0x7fff001fee9c = v9443;
    *(uint8_t*)0x7fff001fee9b = v9444;
    *(uint8_t*)0x7fff001fee9a = v9445;
    *(uint8_t*)0x7fff001fee99 = v9446;
    *(uint8_t*)0x7fff001fee97 = v9429;
    *(uint8_t*)0x7fff001fee96 = v9430;
    *(uint8_t*)0x7fff001fee95 = v9431;
    *(uint8_t*)0x7fff001fee94 = v9432;
    *(uint8_t*)0x7fff001fee93 = v9433;
    *(uint8_t*)0x7fff001fee92 = v9434;
    *(uint8_t*)0x7fff001fee91 = v9435;
    *(uint128_t*)0x7fff001fee90 = v10292;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t619;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9481;
    *(uint8_t*)0x7fff001feebe = v9482;
    *(uint8_t*)0x7fff001feebd = v9483;
    *(uint8_t*)0x7fff001feebc = v9484;
    *(uint8_t*)0x7fff001feebb = v9485;
    *(uint8_t*)0x7fff001feeba = v9486;
    *(uint8_t*)0x7fff001feeb9 = v9487;
    *(uint8_t*)0x7fff001feeb7 = v9462;
    *(uint8_t*)0x7fff001feeb6 = v9463;
    *(uint8_t*)0x7fff001feeb5 = v9464;
    *(uint8_t*)0x7fff001feeb4 = v9465;
    *(uint8_t*)0x7fff001feeb3 = v9466;
    *(uint8_t*)0x7fff001feeb2 = v9467;
    *(uint8_t*)0x7fff001feeb1 = v9468;
    *(uint128_t*)0x7fff001feeb0 = v10369;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t620;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9541;
    *(uint8_t*)0x7fff001feeee = v9542;
    *(uint8_t*)0x7fff001feeed = v9543;
    *(uint8_t*)0x7fff001feeec = v9544;
    *(uint8_t*)0x7fff001feeeb = v9545;
    *(uint8_t*)0x7fff001feeea = v9546;
    *(uint8_t*)0x7fff001feee9 = v9547;
    *(uint8_t*)0x7fff001feee7 = v9522;
    *(uint8_t*)0x7fff001feee6 = v9523;
    *(uint8_t*)0x7fff001feee5 = v9524;
    *(uint8_t*)0x7fff001feee4 = v9525;
    *(uint8_t*)0x7fff001feee3 = v9526;
    *(uint8_t*)0x7fff001feee2 = v9527;
    *(uint8_t*)0x7fff001feee1 = v9528;
    *(uint128_t*)0x7fff001feee0 = v10484;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t621;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v9571;
    *(uint8_t*)0x7fff001feefe = v9572;
    *(uint8_t*)0x7fff001feefd = v9573;
    *(uint8_t*)0x7fff001feefc = v9574;
    *(uint8_t*)0x7fff001feefb = v9575;
    *(uint8_t*)0x7fff001feefa = v9576;
    *(uint8_t*)0x7fff001feef9 = v9577;
    *(uint8_t*)0x7fff001feef7 = v9552;
    *(uint8_t*)0x7fff001feef6 = v9553;
    *(uint8_t*)0x7fff001feef5 = v9554;
    *(uint8_t*)0x7fff001feef4 = v9555;
    *(uint8_t*)0x7fff001feef3 = v9556;
    *(uint8_t*)0x7fff001feef2 = v9557;
    *(uint8_t*)0x7fff001feef1 = v9558;
    *(uint128_t*)0x7fff001feef0 = v10523;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x6000000004000000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400dc98d: push rbp
    *(uint8_t*)0x7fff001fed97 = t593;
    *(uint8_t*)0x7fff001fed96 = t594;
    *(uint8_t*)0x7fff001fed95 = t595;
    *(uint8_t*)0x7fff001fed94 = t596;
    *(uint8_t*)0x7fff001fed93 = t597;
    *(uint8_t*)0x7fff001fed92 = t598;
    *(uint8_t*)0x7fff001fed91 = t599;
    *(uint64_t*)0x7fff001fed90 = v8980;

    // 0x1400dc999: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10717;

    // 0x1400dc9ac: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fed7f = t622;
    *(uint8_t*)0x7fff001fed7e = t623;
    *(uint8_t*)0x7fff001fed7d = t624;
    *(uint8_t*)0x7fff001fed7c = t625;
    *(uint8_t*)0x7fff001fed7b = t626;
    *(uint8_t*)0x7fff001fed7a = t627;
    *(uint8_t*)0x7fff001fed79 = t628;
    *(uint64_t*)0x7fff001fed78 = v10734;

    // 0x1400dc9b8: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fed87 = t629;
    *(uint8_t*)0x7fff001fed86 = t630;
    *(uint8_t*)0x7fff001fed85 = t631;
    *(uint8_t*)0x7fff001fed84 = t632;
    *(uint8_t*)0x7fff001fed83 = t633;
    *(uint8_t*)0x7fff001fed82 = t634;
    *(uint8_t*)0x7fff001fed81 = t635;
    *(uint64_t*)0x7fff001fed80 = v10747;

    // 0x1400dc9d4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fed77 = t636;
    *(uint8_t*)0x7fff001fed76 = t637;
    *(uint8_t*)0x7fff001fed75 = t638;
    *(uint8_t*)0x7fff001fed74 = t639;
    *(uint8_t*)0x7fff001fed73 = t640;
    *(uint8_t*)0x7fff001fed72 = t641;
    *(uint8_t*)0x7fff001fed71 = t642;
    *(uint64_t*)0x7fff001fed70 = v10764;

    // 0x1400dca10: mov qword ptr [rcx - 8], rsi
    *(uint8_t*)0x7fff001feff7 = t643;
    *(uint8_t*)0x7fff001feff6 = t644;
    *(uint8_t*)0x7fff001feff5 = t645;
    *(uint8_t*)0x7fff001feff4 = t646;
    *(uint8_t*)0x7fff001feff3 = t647;
    *(uint8_t*)0x7fff001feff2 = t648;
    *(uint8_t*)0x7fff001feff1 = t649;
    *(uint64_t*)0x7fff001feff0 = v10779;

    // 0x1400dca14: mov qword ptr [rcx - 0x10], r13
    *(uint8_t*)0x7fff001fefef = t622;
    *(uint8_t*)0x7fff001fefee = t623;
    *(uint8_t*)0x7fff001fefed = t624;
    *(uint8_t*)0x7fff001fefec = t625;
    *(uint8_t*)0x7fff001fefeb = t626;
    *(uint8_t*)0x7fff001fefea = t627;
    *(uint8_t*)0x7fff001fefe9 = t628;
    *(uint64_t*)0x7fff001fefe8 = v10734;

    // 0x1400dca18: mov qword ptr [rcx - 0x18], rdx
    *(uint8_t*)0x7fff001fefe7 = t650;
    *(uint8_t*)0x7fff001fefe6 = t651;
    *(uint8_t*)0x7fff001fefe5 = t652;
    *(uint8_t*)0x7fff001fefe4 = t653;
    *(uint8_t*)0x7fff001fefe3 = t654;
    *(uint8_t*)0x7fff001fefe2 = t655;
    *(uint8_t*)0x7fff001fefe1 = t656;
    *(uint64_t*)0x7fff001fefe0 = v10777;

    // 0x1400dca1c: mov qword ptr [rcx - 0x20], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10732;

    // 0x1400dca20: mov qword ptr [rcx - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t629;
    *(uint8_t*)0x7fff001fefd6 = t630;
    *(uint8_t*)0x7fff001fefd5 = t631;
    *(uint8_t*)0x7fff001fefd4 = t632;
    *(uint8_t*)0x7fff001fefd3 = t633;
    *(uint8_t*)0x7fff001fefd2 = t634;
    *(uint8_t*)0x7fff001fefd1 = t635;
    *(uint64_t*)0x7fff001fefd0 = v10747;

    // 0x1400dca24: mov qword ptr [rcx - 0x30], r14
    *(uint8_t*)0x7fff001fefcf = t657;
    *(uint8_t*)0x7fff001fefce = t658;
    *(uint8_t*)0x7fff001fefcd = t659;
    *(uint8_t*)0x7fff001fefcc = t660;
    *(uint8_t*)0x7fff001fefcb = t661;
    *(uint8_t*)0x7fff001fefca = t662;
    *(uint8_t*)0x7fff001fefc9 = t663;
    *(uint64_t*)0x7fff001fefc8 = v10785;

    // 0x1400dca28: mov qword ptr [rcx - 0x38], r11
    *(uint8_t*)0x7fff001fefc7 = t664;
    *(uint8_t*)0x7fff001fefc6 = t665;
    *(uint8_t*)0x7fff001fefc5 = t666;
    *(uint8_t*)0x7fff001fefc4 = t667;
    *(uint8_t*)0x7fff001fefc3 = t668;
    *(uint8_t*)0x7fff001fefc2 = t669;
    *(uint8_t*)0x7fff001fefc1 = t670;
    *(uint64_t*)0x7fff001fefc0 = v10781;

    // 0x1400dca30: mov qword ptr [rcx - 0x40], r10
    *(uint8_t*)0x7fff001fefbf = t671;
    *(uint8_t*)0x7fff001fefbe = t672;
    *(uint8_t*)0x7fff001fefbd = t673;
    *(uint8_t*)0x7fff001fefbc = t674;
    *(uint8_t*)0x7fff001fefbb = t675;
    *(uint8_t*)0x7fff001fefba = t676;
    *(uint8_t*)0x7fff001fefb9 = t677;
    *(uint64_t*)0x7fff001fefb8 = v10783;

    // 0x1400dca34: mov qword ptr [rcx - 0x48], 0xeacd962
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0xd9;
    *(uint64_t*)0x7fff001fefb0 = 0xeacd962;

    // 0x1400dca3c: mov qword ptr [r8 + 0x373f55], rax
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10868;

    // 0x1400dca4a: test rbx, rbx
    *(bytes<0>*)<sym> = v10787;

    // 0x1400dca66: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xc0;
    *(uint8_t*)0x7fff001fed8e = 0x45;
    *(uint8_t*)0x7fff001fed8d = 0xf7;
    *(uint8_t*)0x7fff001fed8c = 0xb9;
    *(uint8_t*)0x7fff001fed8b = 0x7;
    *(uint8_t*)0x7fff001fed8a = 0xd0;
    *(uint8_t*)0x7fff001fed89 = 0x9e;
    *(uint64_t*)0x7fff001fed88 = v10918;

    // 0x1400dcaa3: test rbx, rbx
    *(bytes<0>*)<sym> = v10787;

    // 0x1400dcab2: test rbx, rbx
    *(bytes<0>*)<sym> = v10787;

    // 0x1400dcaca: test rbx, rbx
    *(bytes<0>*)<sym> = v10787;

    // 0x1400dcad1: test rbx, rbx
    *(bytes<0>*)<sym> = v10787;

    // 0x1400dcaea: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x14;
    *(uint8_t*)0x7fff001fef69 = 0xff;
    *(uint64_t*)0x7fff001fef68 = v11022;

    // 0x1400dcaed: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11007;

    // 0x1400dcaf1: mov qword ptr [r12 + 0x28], rsi
    *(uint8_t*)0x7fff001fedcf = 0xc0;
    *(uint8_t*)0x7fff001fedce = 0x45;
    *(uint8_t*)0x7fff001fedcd = 0xf7;
    *(uint8_t*)0x7fff001fedcc = 0xb9;
    *(uint8_t*)0x7fff001fedcb = 0x7;
    *(uint8_t*)0x7fff001fedca = 0xd0;
    *(uint8_t*)0x7fff001fedc9 = 0x9e;
    *(uint64_t*)0x7fff001fedc8 = v10987;

    // 0x1400dcaf6: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fedef = t678;
    *(uint8_t*)0x7fff001fedee = t679;
    *(uint8_t*)0x7fff001feded = t680;
    *(uint8_t*)0x7fff001fedec = t681;
    *(uint8_t*)0x7fff001fedeb = t682;
    *(uint8_t*)0x7fff001fedea = t683;
    *(uint8_t*)0x7fff001fede9 = t684;
    *(uint64_t*)0x7fff001fede8 = v10989;

    // 0x1400dcafb: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001fee27 = 0xc0;
    *(uint8_t*)0x7fff001fee26 = 0x45;
    *(uint8_t*)0x7fff001fee25 = 0xf7;
    *(uint8_t*)0x7fff001fee24 = 0xb9;
    *(uint8_t*)0x7fff001fee23 = 0x7;
    *(uint8_t*)0x7fff001fee22 = 0xd0;
    *(uint8_t*)0x7fff001fee21 = 0x9e;
    *(uint64_t*)0x7fff001fee20 = v10991;

    // 0x1400dcb0a: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v11085;

    // 0x1400dcb12: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v10967;

    // 0x1400dcb1e: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fee8f = 0xc0;
    *(uint8_t*)0x7fff001fee8e = 0x45;
    *(uint8_t*)0x7fff001fee8d = 0xf7;
    *(uint8_t*)0x7fff001fee8c = 0xb9;
    *(uint8_t*)0x7fff001fee8b = 0x7;
    *(uint8_t*)0x7fff001fee8a = 0xd0;
    *(uint8_t*)0x7fff001fee89 = 0x9e;
    *(uint64_t*)0x7fff001fee88 = v11115;

    // 0x1400dcb26: mov qword ptr [r12 + 0x118], 0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x0;

    // 0x1400dcb32: mov qword ptr [r12 + 0x148], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x60;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x4;
    *(uint64_t*)0x7fff001feee8 = v10941;

    // 0x1400dcb3a: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0xff;
    *(uint8_t*)0x7fff001feef4 = 0xff;
    *(uint8_t*)0x7fff001feef3 = 0xff;
    *(uint8_t*)0x7fff001feef2 = 0xff;
    *(uint8_t*)0x7fff001feef1 = 0xff;
    *(uint64_t*)0x7fff001feef0 = v10947;

    // 0x1400dcb42: mov qword ptr [r12 + 0x168], r9
    *(uint64_t*)0x7fff001fef08 = v10951;

    // 0x140431b09: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x43;
    *(uint8_t*)0x7fff001fed99 = 0x1b;
    *(uint64_t*)0x7fff001fed98 = 0x140431b0e;

    // 0x140431b16: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x43;
    *(uint8_t*)0x7fff001fef59 = 0x1b;
    *(uint64_t*)0x7fff001fef58 = 0x140431b1a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef57 = t685;
    *(uint8_t*)0x7fff001fef56 = t686;
    *(uint8_t*)0x7fff001fef55 = t687;
    *(uint8_t*)0x7fff001fef54 = t688;
    *(uint8_t*)0x7fff001fef53 = t689;
    *(uint8_t*)0x7fff001fef52 = t690;
    *(uint8_t*)0x7fff001fef51 = t691;
    *(uint64_t*)0x7fff001fef50 = v11210;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef4f = 0xc0;
    *(uint8_t*)0x7fff001fef4e = 0x45;
    *(uint8_t*)0x7fff001fef4d = 0xf7;
    *(uint8_t*)0x7fff001fef4c = 0xb9;
    *(uint8_t*)0x7fff001fef4b = 0x7;
    *(uint8_t*)0x7fff001fef4a = 0xd0;
    *(uint8_t*)0x7fff001fef49 = 0x9e;
    *(uint64_t*)0x7fff001fef48 = v11218;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0xff;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0xff;
    *(uint8_t*)0x7fff001fef42 = 0xff;
    *(uint8_t*)0x7fff001fef41 = 0xff;
    *(uint64_t*)0x7fff001fef40 = v11250;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v11248;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x15;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = 0x14015000c;

    // 0xa1bcb5074fc3e96e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
