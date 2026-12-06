# Devirtualized pseudocode — chain bdll_1803fe873

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe873` |
| seed | `0x8e9a67f30e39f090` |
| insns_emulated | `3533` |
| expected_insns | `795` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd07549af35f76cfc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 802 |
| raw mem_writes | 6448 |
| stmts after lifting | 2090 |
| constant-only writes before fold | 1148 |
| constant-only writes after fold  | 1148 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 527 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0xe4794cf1e8523634
   rcx = 0x5
   rdx = 0x0
   r12 = 0x7fff001ff1e8
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xd07549af35f76cfe
```

## CSE common sub-expressions

```
    t1 = (v2974 ^ v2972)
    t2 = (v2976 * v2972)
    t3 = (v2987 >> 0x3c)
    t4 = (v2996 >> 0x20)
    t5 = (v2998 >> (zext<64>(extract<7:0>(v2989)) & 0x3f))
    t6 = (v3005 ^ v2983)
    t7 = (v3021 ^ v3019)
    t8 = (v3023 * v3019)
    t9 = (v3034 >> 0x3c)
   t10 = (v3043 >> 0x20)
   t11 = (v3045 >> (zext<64>(extract<7:0>(v3036)) & 0x3f))
   t12 = (v3012 * v2972)
   t13 = (v3052 ^ v3030)
   t14 = (v3063 * v3019)
   t15 = (v3070 ^ v3059)
   t16 = (v3083 ^ v3081)
   t17 = (v3096 * v3081)
   t18 = (v3107 >> 0x3c)
   t19 = (v3116 >> 0x20)
   t20 = (v3118 >> (zext<64>(extract<7:0>(v3109)) & 0x3f))
   t21 = (v3132 ^ v3074)
   t22 = (v3125 ^ v3103)
   t23 = (v3141 * v3081)
   t24 = (v3148 ^ v3059)
   t25 = (v3159 ^ v3152)
   t26 = (v2964 ^ v2057)
   t27 = (v3161 | v3134)
   t28 = concat(0x0, ((v3217 == 1) ? 0x1 : 0x0))
   t29 = (v2794 ^ v3221)
   t30 = (v3223 * v3221)
   t31 = (v3234 >> 0x3c)
   t32 = (v3243 >> 0x20)
   t33 = (v3245 >> (zext<64>(extract<7:0>(v3236)) & 0x3f))
   t34 = (v3252 ^ v3230)
   t35 = (v3259 * v3221)
   t36 = (v3266 ^ v3059)
   t37 = concat(0x0, ((v3285 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3291)
   t39 = (v3310 * v3292)
   t40 = (v3312 + v2234)
   t41 = (v3463 + v3821)
   t42 = -(v4010)
   t43 = (v4119 ^ v4117)
   t44 = (v4121 * v4117)
   t45 = (v4132 >> 0x3c)
   t46 = (v4141 >> 0x20)
   t47 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t48 = (v4150 ^ v4128)
   t49 = (v4184 * v4117)
   t50 = (v4191 ^ v3059)
   t51 = (v4402 + v4237)
   t52 = (v4404 * v3292)
   t53 = (v4438 - v4412)
   t54 = (v4656 - v4648)
   t55 = (v4666 + v4658)
   t56 = (v4684 ^ v4680)
   t57 = (v4686 * v4680)
   t58 = (v4697 >> 0x3c)
   t59 = (v4706 >> 0x20)
   t60 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t61 = (v4715 ^ v4693)
   t62 = (v4730 * v4680)
   t63 = (v4743 ^ v4741)
   t64 = (v4745 * v4741)
   t65 = (v4756 >> 0x3c)
   t66 = (v4765 >> 0x20)
   t67 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t68 = (v4774 ^ v4752)
   t69 = (v4781 * v4741)
   t70 = (v4788 ^ v4737)
   t71 = (v4799 ^ v4792)
   t72 = (v4810 ^ v4808)
   t73 = (v4812 * v4808)
   t74 = (v4823 >> 0x3c)
   t75 = (v4832 >> 0x20)
   t76 = (v4834 >> (zext<64>(extract<7:0>(v4825)) & 0x3f))
   t77 = (v4841 ^ v4819)
   t78 = (v4848 * v4808)
   t79 = (v4855 ^ v4737)
   t80 = (v4868 ^ v4866)
   t81 = (v4870 * v4866)
   t82 = (v4881 >> 0x3c)
   t83 = (v4890 >> 0x20)
   t84 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t85 = (v4906 ^ v4859)
   t86 = (v4908 | v4801)
   t87 = (v4899 ^ v4877)
   t88 = (v4922 * v4866)
   t89 = (v4929 ^ v4737)
   t90 = (v4940 ^ v4933)
   t91 = (v4958 - v4722)
   t92 = (v4942 | v4915)
   t93 = concat(0x0, ((v4997 == 1) ? 0x1 : 0x0))
   t94 = (v5003 ^ v5001)
   t95 = (v5005 * v5001)
   t96 = (v5016 >> 0x3c)
   t97 = (v5025 >> 0x20)
   t98 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
   t99 = (v5034 ^ v5012)
  t100 = (v5059 * v5001)
  t101 = (v5066 ^ v4737)
  t102 = (v5077 - v4722)
  t103 = (v5097 ^ v5095)
  t104 = (v5099 * v5095)
  t105 = (v5110 >> 0x3c)
  t106 = (v5119 >> 0x20)
  t107 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
  t108 = (v5135 + v5087)
  t109 = (v5128 ^ v5106)
  t110 = (v5145 * v5095)
  t111 = (v5158 ^ v5156)
  t112 = (v5160 * v5156)
  t113 = (v5171 >> 0x3c)
  t114 = (v5180 >> 0x20)
  t115 = (v5182 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
  t116 = (v5189 ^ v5167)
  t117 = (v5196 * v5156)
  t118 = (v5203 ^ v5152)
  t119 = (v5214 ^ v5207)
  t120 = (v5225 ^ v5223)
  t121 = (v5227 * v5223)
  t122 = (v5238 >> 0x3c)
  t123 = (v5247 >> 0x20)
  t124 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
  t125 = (v5256 ^ v5234)
  t126 = (v5263 * v5223)
  t127 = (v5270 ^ v5152)
  t128 = (v5283 ^ v5281)
  t129 = (v5285 * v5281)
  t130 = (v5296 >> 0x3c)
  t131 = (v5305 >> 0x20)
  t132 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
  t133 = (v5321 ^ v5274)
  t134 = (v5323 | v5216)
  t135 = (v5314 ^ v5292)
  t136 = (v5337 * v5281)
  t137 = (v5344 ^ v5152)
  t138 = (v5355 ^ v5348)
  t139 = (v5389 - v5381)
  t140 = (v5357 | v5330)
  t141 = concat(0x0, ((v5428 == 1) ? 0x1 : 0x0))
  t142 = (v4682 ^ v5460)
  t143 = (v5462 * v5460)
  t144 = (v5473 >> 0x3c)
  t145 = (v5482 >> 0x20)
  t146 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
  t147 = (v5491 ^ v5469)
  t148 = (v5498 * v5460)
  t149 = (v5505 ^ v5152)
  t150 = (v5516 - v4722)
  t151 = (v5550 + v5542)
  t152 = (v5381 + v3346)
  t153 = (v5576 + v5568)
  t154 = (v5609 - v5611)
  t155 = (v5635 - v5627)
  t156 = (v5645 + v5637)
  t157 = (v5672 - v5627)
  t158 = (v5070 - v5627)
  t159 = (v5731 + v5712)
  t160 = (v5509 - v5627)
  t161 = (v5790 + v5782)
  t162 = (v5802 * v3292)
  t163 = (v5808 + v5804)
  t164 = (v5830 + v5822)
  t165 = (v5863 + v5855)
  t166 = (v5896 + v5888)
  t167 = (v5931 + v5923)
  t168 = (v5966 + v5958)
  t169 = (v6034 * v6036)
  t170 = (v6038 + v6026)
  t171 = (v6050 - v6052)
  t172 = (v6042 - v6052)
  t173 = (v6238 - v6212)
  t174 = (v6252 - v6212)
  t175 = (v6301 + v6036)
  t176 = (v6442 - v6440)
  t177 = (v6444 - v6347)
  t178 = (v6460 + v6452)
  t179 = (v6551 - v6356)
  t180 = (v6561 + v6553)
  t181 = (v6598 + v6592)
  t182 = (v5627 + v3346)
  t183 = (v6692 + v6684)
  t184 = (v6769 + v6761)
  t185 = (v6771 + v5590)
  t186 = (v7003 * v7001)
  t187 = (v7009 >> 0x20)
  t188 = (v7018 >> 0x3c)
  t189 = (v7011 >> (zext<64>(extract<7:0>(v7020)) & 0x3f))
  t190 = (v7027 ^ v7005)
  t191 = (v7034 * v7001)
  t192 = (v7041 ^ v6819)
  t193 = (v7066 * v7059)
  t194 = (v7072 ^ v7068)
  t195 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t196 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073)
  t197 = (v7120 * v7059)
  t198 = (v7126 ^ v6819)
  t199 = (v7139 ^ v7122)
  t200 = (v7153 * v7059)
  t201 = (v7159 - v7155)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2247)
  t259 = extract<55:48>(v2247)
  t260 = extract<47:40>(v2247)
  t261 = extract<39:32>(v2247)
  t262 = extract<31:24>(v2247)
  t263 = extract<23:16>(v2247)
  t264 = extract<15:8>(v2247)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2794)
  t287 = extract<55:48>(v2794)
  t288 = extract<47:40>(v2794)
  t289 = extract<39:32>(v2794)
  t290 = extract<31:24>(v2794)
  t291 = extract<23:16>(v2794)
  t292 = extract<15:8>(v2794)
  t293 = extract<63:56>(v3177)
  t294 = extract<55:48>(v3177)
  t295 = extract<47:40>(v3177)
  t296 = extract<39:32>(v3177)
  t297 = extract<31:24>(v3177)
  t298 = extract<23:16>(v3177)
  t299 = extract<15:8>(v3177)
  t300 = (v3270 - v3277)
  t301 = (extract<31:0>(v3289) & extract<31:0>(v3219))
  t302 = extract<63:56>(v3292)
  t303 = extract<55:48>(v3292)
  t304 = extract<47:40>(v3292)
  t305 = extract<39:32>(v3292)
  t306 = extract<31:24>(v3291)
  t307 = extract<23:16>(v3291)
  t308 = extract<15:8>(v3291)
  t309 = extract<63:56>(v3327)
  t310 = extract<55:48>(v3327)
  t311 = extract<47:40>(v3327)
  t312 = extract<39:32>(v3327)
  t313 = extract<31:24>(v3327)
  t314 = extract<23:16>(v3327)
  t315 = extract<15:8>(v3327)
  t316 = extract<63:56>(v3359)
  t317 = extract<55:48>(v3359)
  t318 = extract<47:40>(v3359)
  t319 = extract<39:32>(v3359)
  t320 = extract<31:24>(v3359)
  t321 = extract<23:16>(v3359)
  t322 = extract<15:8>(v3359)
  t323 = extract<63:56>(v3372)
  t324 = extract<55:48>(v3372)
  t325 = extract<47:40>(v3372)
  t326 = extract<39:32>(v3372)
  t327 = extract<31:24>(v3372)
  t328 = extract<23:16>(v3372)
  t329 = extract<15:8>(v3372)
  t330 = extract<63:56>(v3385)
  t331 = extract<55:48>(v3385)
  t332 = extract<47:40>(v3385)
  t333 = extract<39:32>(v3385)
  t334 = extract<31:24>(v3385)
  t335 = extract<23:16>(v3385)
  t336 = extract<15:8>(v3385)
  t337 = extract<63:56>(v3398)
  t338 = extract<55:48>(v3398)
  t339 = extract<47:40>(v3398)
  t340 = extract<39:32>(v3398)
  t341 = extract<31:24>(v3398)
  t342 = extract<23:16>(v3398)
  t343 = extract<15:8>(v3398)
  t344 = extract<63:56>(v3411)
  t345 = extract<55:48>(v3411)
  t346 = extract<47:40>(v3411)
  t347 = extract<39:32>(v3411)
  t348 = extract<31:24>(v3411)
  t349 = extract<23:16>(v3411)
  t350 = extract<15:8>(v3411)
  t351 = extract<63:56>(v3437)
  t352 = extract<55:48>(v3437)
  t353 = extract<47:40>(v3437)
  t354 = extract<39:32>(v3437)
  t355 = extract<31:24>(v3437)
  t356 = extract<23:16>(v3437)
  t357 = extract<15:8>(v3437)
  t358 = extract<63:56>(v3840)
  t359 = extract<55:48>(v3840)
  t360 = extract<47:40>(v3840)
  t361 = extract<39:32>(v3840)
  t362 = extract<31:24>(v3840)
  t363 = extract<23:16>(v3840)
  t364 = extract<15:8>(v3840)
  t365 = extract<63:56>(v4237)
  t366 = extract<55:48>(v4237)
  t367 = extract<47:40>(v4237)
  t368 = extract<39:32>(v4237)
  t369 = extract<31:24>(v4237)
  t370 = extract<23:16>(v4237)
  t371 = extract<15:8>(v4237)
  t372 = extract<63:56>(v4024)
  t373 = extract<55:48>(v4024)
  t374 = extract<47:40>(v4024)
  t375 = extract<39:32>(v4024)
  t376 = extract<31:24>(v4024)
  t377 = extract<23:16>(v4024)
  t378 = extract<15:8>(v4024)
  t379 = extract<63:56>(v5590)
  t380 = extract<55:48>(v5590)
  t381 = extract<47:40>(v5590)
  t382 = extract<39:32>(v5590)
  t383 = extract<31:24>(v5590)
  t384 = extract<23:16>(v5590)
  t385 = extract<15:8>(v5590)
  t386 = extract<63:56>(v6127)
  t387 = extract<55:48>(v6127)
  t388 = extract<47:40>(v6127)
  t389 = extract<39:32>(v6127)
  t390 = extract<31:24>(v6127)
  t391 = extract<23:16>(v6127)
  t392 = extract<15:8>(v6127)
  t393 = extract<63:56>(v6117)
  t394 = extract<55:48>(v6117)
  t395 = extract<47:40>(v6117)
  t396 = extract<39:32>(v6117)
  t397 = extract<31:24>(v6117)
  t398 = extract<23:16>(v6117)
  t399 = extract<15:8>(v6117)
  t400 = extract<63:56>(v6606)
  t401 = extract<55:48>(v6606)
  t402 = extract<47:40>(v6606)
  t403 = extract<39:32>(v6606)
  t404 = extract<31:24>(v6606)
  t405 = extract<23:16>(v6606)
  t406 = extract<15:8>(v6606)
  t407 = extract<63:56>(v6702)
  t408 = extract<55:48>(v6702)
  t409 = extract<47:40>(v6702)
  t410 = extract<39:32>(v6702)
  t411 = extract<31:24>(v6702)
  t412 = extract<23:16>(v6702)
  t413 = extract<15:8>(v6702)
  t414 = extract<63:56>(v6839)
  t415 = extract<55:48>(v6839)
  t416 = extract<47:40>(v6839)
  t417 = extract<39:32>(v6839)
  t418 = extract<31:24>(v6839)
  t419 = extract<23:16>(v6839)
  t420 = extract<15:8>(v6839)
  t421 = extract<63:56>(v6859)
  t422 = extract<55:48>(v6859)
  t423 = extract<47:40>(v6859)
  t424 = extract<39:32>(v6859)
  t425 = extract<31:24>(v6859)
  t426 = extract<23:16>(v6859)
  t427 = extract<15:8>(v6859)
  t428 = extract<63:56>(v6855)
  t429 = extract<55:48>(v6855)
  t430 = extract<47:40>(v6855)
  t431 = extract<39:32>(v6855)
  t432 = extract<31:24>(v6855)
  t433 = extract<23:16>(v6855)
  t434 = extract<15:8>(v6855)
  t435 = extract<63:56>(v6813)
  t436 = extract<55:48>(v6813)
  t437 = extract<47:40>(v6813)
  t438 = extract<39:32>(v6813)
  t439 = extract<31:24>(v6813)
  t440 = extract<23:16>(v6813)
  t441 = extract<15:8>(v6813)
  t442 = extract<63:56>(v6869)
  t443 = extract<55:48>(v6869)
  t444 = extract<47:40>(v6869)
  t445 = extract<39:32>(v6869)
  t446 = extract<31:24>(v6869)
  t447 = extract<23:16>(v6869)
  t448 = extract<15:8>(v6869)
  t449 = extract<63:56>(v6847)
  t450 = extract<55:48>(v6847)
  t451 = extract<47:40>(v6847)
  t452 = extract<39:32>(v6847)
  t453 = extract<31:24>(v6847)
  t454 = extract<23:16>(v6847)
  t455 = extract<15:8>(v6847)
  t456 = (v3623 - v7074)
  t457 = (v7096 - v7074)
  t458 = extract<63:56>(v6819)
  t459 = extract<55:48>(v6819)
  t460 = extract<47:40>(v6819)
  t461 = extract<39:32>(v6819)
  t462 = extract<31:24>(v6819)
  t463 = extract<23:16>(v6819)
  t464 = extract<15:8>(v6819)
  t465 = extract<7:0>(v7155)
  t466 = (0x2 * extract<7:0>(v7155))
  t467 = (0x3 * extract<7:0>(v7155))
  t468 = (0x4 * extract<7:0>(v7155))
  t469 = (0x5 * extract<7:0>(v7155))
  t470 = (0x6 * extract<7:0>(v7155))
  t471 = (0x7 * extract<7:0>(v7155))
  t472 = (0x8 * extract<7:0>(v7155))
  t473 = (0x9 * extract<7:0>(v7155))
  t474 = (0xa * extract<7:0>(v7155))
  t475 = (0xb * extract<7:0>(v7155))
  t476 = (0xc * extract<7:0>(v7155))
  t477 = (0xd * extract<7:0>(v7155))
  t478 = (0xe * extract<7:0>(v7155))
  t479 = (0xf * extract<7:0>(v7155))
  t480 = (0x10 * extract<7:0>(v7155))
  t481 = (0x11 * extract<7:0>(v7155))
  t482 = (0x12 * extract<7:0>(v7155))
  t483 = (0x13 * extract<7:0>(v7155))
  t484 = (0x14 * extract<7:0>(v7155))
  t485 = (0x15 * extract<7:0>(v7155))
  t486 = (0x16 * extract<7:0>(v7155))
  t487 = (0x17 * extract<7:0>(v7155))
  t488 = (0x18 * extract<7:0>(v7155))
  t489 = (0x19 * extract<7:0>(v7155))
  t490 = (0x1a * extract<7:0>(v7155))
  t491 = (0x1b * extract<7:0>(v7155))
  t492 = (0x1c * extract<7:0>(v7155))
  t493 = (0x1d * extract<7:0>(v7155))
  t494 = (0x1e * extract<7:0>(v7155))
  t495 = (0x1f * extract<7:0>(v7155))
  t496 = (0x20 * extract<7:0>(v7155))
  t497 = (0x21 * extract<7:0>(v7155))
  t498 = (0x22 * extract<7:0>(v7155))
  t499 = (0x23 * extract<7:0>(v7155))
  t500 = (0x24 * extract<7:0>(v7155))
  t501 = (0x25 * extract<7:0>(v7155))
  t502 = (0x26 * extract<7:0>(v7155))
  t503 = (0x27 * extract<7:0>(v7155))
  t504 = (0x28 * extract<7:0>(v7155))
  t505 = (0x29 * extract<7:0>(v7155))
  t506 = (0x2a * extract<7:0>(v7155))
  t507 = (0x2b * extract<7:0>(v7155))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814dccca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808f8018: mov rbp, rsp
    rbp = v2770;

    // 0x1808f8022: mov r13, r12
    r13 = v2673;

    // 0x1808f8025: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1808f802d: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1808f8035: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1808f8072: mov rax, rdx
    rax = v2798;

    // 0x1808f8079: mov r8, rsi
    r8 = v2858;

    // 0x1808f808e: mov rcx, rsi
    rcx = v2886;

    // 0x1808f80a8: add rdi, rdx
    rdi = v2918;

    // 0x1808f80e9: mov r10, r14
    r10 = v2794;

    // 0x1808f80ec: xor r10, r9
    r10 = t1;

    // 0x1808f80ef: imul r10, r9
    r10 = t2;

    // 0x1808f80f3: mov rcx, r10
    rcx = v2983;

    // 0x1808f80f6: shr rcx, 0x3c
    rcx = t3;

    // 0x1808f80fa: mov r12, r10
    r12 = v2983;

    // 0x1808f80fd: shr r12, 0x20
    r12 = t4;

    // 0x1808f8101: shr r12, cl
    r12 = t5;

    // 0x1808f8104: xor r12, r10
    r12 = t6;

    // 0x1808f8111: mov rbx, r14
    rbx = v2794;

    // 0x1808f8114: xor rbx, r11
    rbx = t7;

    // 0x1808f8117: imul rbx, r11
    rbx = t8;

    // 0x1808f811b: mov rcx, rbx
    rcx = v3030;

    // 0x1808f811e: shr rcx, 0x3c
    rcx = t9;

    // 0x1808f8122: mov r10, rbx
    r10 = v3030;

    // 0x1808f8125: shr r10, 0x20
    r10 = t10;

    // 0x1808f8129: shr r10, cl
    r10 = t11;

    // 0x1808f812c: imul r12, r9
    r12 = t12;

    // 0x1808f8130: xor r10, rbx
    r10 = t13;

    // 0x1808f8133: imul r10, r11
    r10 = t14;

    // 0x1808f8137: xor r10, r12
    r10 = t15;

    // 0x1808f8144: mov r11, r14
    r11 = v2794;

    // 0x1808f814b: xor r11, r9
    r11 = t16;

    // 0x1808f814e: imul r11, r9
    r11 = t17;

    // 0x1808f8152: mov rcx, r11
    rcx = v3103;

    // 0x1808f8155: shr rcx, 0x3c
    rcx = t18;

    // 0x1808f8159: mov rbx, r11
    rbx = v3103;

    // 0x1808f815c: shr rbx, 0x20
    rbx = t19;

    // 0x1808f8160: shr rbx, cl
    rbx = t20;

    // 0x1808f816d: xor rcx, r10
    rcx = t21;

    // 0x1808f8170: xor rbx, r11
    rbx = t22;

    // 0x1808f8173: imul rbx, r9
    rbx = t23;

    // 0x1808f8177: xor rbx, r12
    rbx = t24;

    // 0x1808f8184: xor r10, rbx
    r10 = t25;

    // 0x1808f8194: xor rdx, qword ptr [r13 + 0x178]
    rdx = t26;

    // 0x1808f81ae: or r10, rcx
    r10 = t27;

    // 0x1808f81b1: sete bl
    rbx = t28;

    // 0x1808f81be: xor r14, r10
    r14 = t29;

    // 0x1808f81c1: imul r14, r10
    r14 = t30;

    // 0x1808f81c5: mov rcx, r14
    rcx = v3230;

    // 0x1808f81c8: shr rcx, 0x3c
    rcx = t31;

    // 0x1808f81cc: mov r15, r14
    r15 = v3230;

    // 0x1808f81cf: shr r15, 0x20
    r15 = t32;

    // 0x1808f81d3: shr r15, cl
    r15 = t33;

    // 0x1808f81d6: xor r15, r14
    r15 = t34;

    // 0x1808f81d9: imul r15, r10
    r15 = t35;

    // 0x1808f81dd: xor r15, r12
    r15 = t36;

    // 0x1808f81f3: sete r10b
    r10 = t37;

    // 0x1808f81f7: and r10d, ebx
    r10 = t38;

    // 0x1808f8208: imul rcx, r10
    rcx = t39;

    // 0x1808f8213: add rcx, qword ptr [r13 + 0x50]
    rcx = t40;

    // 0x1808f821e: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1808f8229: mov rcx, qword ptr [r13 + 8]
    rcx = v2059;

    // 0x1808f8231: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1808f823c: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1808f824a: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x1808f8258: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x1808f8271: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x1808f827f: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x1808f828a: mov r10, qword ptr [r13 + 0x78]
    r10 = v2048;

    // 0x1808f82a9: mov rbx, rsi
    rbx = v2886;

    // 0x1808f82bc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2858;

    // 0x1808f82c4: mov r13, qword ptr [rbp - 0x70]
    r13 = v2796;

    // 0x1808f82cb: add r8, r14
    r8 = v3515;

    // 0x1808f8303: mov rbx, rsi
    rbx = v2886;

    // 0x1808f831d: add r8, r14
    r8 = v3596;

    // 0x1808f8358: mov rbx, r8
    rbx = v3654;

    // 0x1808f837c: mov r14, r9
    r14 = v3197;

    // 0x1808f83a9: mov rdi, rsi
    rdi = v2886;

    // 0x1808f83bc: mov rdi, rdx
    rdi = v3507;

    // 0x1808f83c6: add rcx, r8
    rcx = v3776;

    // 0x1808f83d6: mov r9, rsi
    r9 = v2886;

    // 0x1808f83f3: add r10, r14
    r10 = t41;

    // 0x1808f8411: mov r10, r9
    r10 = v3876;

    // 0x1808f8433: mov rbx, r11
    rbx = v3917;

    // 0x1808f844a: sub r9, r8
    r9 = v3941;

    // 0x1808f845d: add rdx, r8
    rdx = v3967;

    // 0x1808f8464: add rdx, r11
    rdx = v3975;

    // 0x1808f846b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3450;

    // 0x1808f846f: mov r8, rdx
    r8 = v4006;

    // 0x1808f8472: mov r9, qword ptr [rbp - 0x68]
    r9 = v3177;

    // 0x1808f8476: sub r8, r9
    r8 = t42;

    // 0x1808f847d: add r8, r9
    r8 = v4010;

    // 0x1808f84c3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2826;

    // 0x1808f84d0: imul r9, rcx
    r9 = v4094;

    // 0x1808f84de: mov r14, qword ptr [rbp - 0x80]
    r14 = v2794;

    // 0x1808f84e2: xor r14, rsi
    r14 = t43;

    // 0x1808f84e5: imul r14, rsi
    r14 = t44;

    // 0x1808f84e9: mov rcx, r14
    rcx = v4128;

    // 0x1808f84ec: shr rcx, 0x3c
    rcx = t45;

    // 0x1808f84f0: mov rax, r14
    rax = v4128;

    // 0x1808f84f3: shr rax, 0x20
    rax = t46;

    // 0x1808f84f7: shr rax, cl
    rax = t47;

    // 0x1808f8504: xor rax, r14
    rax = t48;

    // 0x1808f8507: imul rax, rsi
    rax = t49;

    // 0x1808f8515: mov r10, rdx
    r10 = v4006;

    // 0x1808f8518: mov r14, rdx
    r14 = v4006;

    // 0x1808f851b: xor r14, r9
    r14 = v4195;

    // 0x1808f8522: mov rcx, r14
    rcx = v4208;

    // 0x1808f8529: mov rsi, r14
    rsi = v4208;

    // 0x1808f8533: xor rax, r12
    rax = t50;

    // 0x1808f854b: mov r14, rdx
    r14 = v4006;

    // 0x1808f854e: xor r14, r9
    r14 = v4266;

    // 0x1808f8555: mov rcx, r14
    rcx = v4277;

    // 0x1808f855c: mov rdx, r14
    rdx = v4277;

    // 0x1808f8587: mov r9, r10
    r9 = v4197;

    // 0x1808f858a: mov r13, r10
    r13 = v4197;

    // 0x1808f858d: xor r9, rsi
    r9 = v4333;

    // 0x1808f8594: mov rcx, r9
    rcx = v4346;

    // 0x1808f859b: mov r15, r9
    r15 = v4346;

    // 0x1808f85c6: add r9, rax
    r9 = t51;

    // 0x1808f85c9: imul r9, qword ptr [rbp - 0x20]
    r9 = t52;

    // 0x1808f85ce: mov r10, qword ptr [rbp - 0x48]
    r10 = v2856;

    // 0x1808f85e5: sub rsi, r9
    rsi = t53;

    // 0x1808f85fc: mov r12, r13
    r12 = v4337;

    // 0x1808f85ff: mov r14, r13
    r14 = v4337;

    // 0x1808f8602: xor r12, r15
    r12 = v4461;

    // 0x1808f8609: mov rcx, r12
    rcx = v4474;

    // 0x1808f8610: mov r13, r12
    r13 = v4474;

    // 0x1808f8624: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3987;

    // 0x1808f8654: mov r8, rcx
    r8 = v4559;

    // 0x1808f8665: mov rdi, r14
    rdi = v4465;

    // 0x1808f8668: xor rdi, rax
    rdi = v4579;

    // 0x1808f866f: mov rcx, rdi
    rcx = v4590;

    // 0x1808f8676: mov r14, rdi
    r14 = v4590;

    // 0x1808f868e: add rsi, r9
    rsi = v4412;

    // 0x1808f8691: mov rax, r14
    rax = v4630;

    // 0x1808f8694: sub rax, rsi
    rax = t54;

    // 0x1808f86a1: add rdi, rax
    rdi = t55;

    // 0x1808f86b2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3359;

    // 0x1808f86b6: mov r9, r8
    r9 = v4682;

    // 0x1808f86b9: xor r9, rdx
    r9 = t56;

    // 0x1808f86bc: imul r9, rdx
    r9 = t57;

    // 0x1808f86c0: mov rcx, r9
    rcx = v4693;

    // 0x1808f86c3: shr rcx, 0x3c
    rcx = t58;

    // 0x1808f86c7: mov rax, r9
    rax = v4693;

    // 0x1808f86ca: shr rax, 0x20
    rax = t59;

    // 0x1808f86ce: shr rax, cl
    rax = t60;

    // 0x1808f86d1: add rdi, rsi
    rdi = v4648;

    // 0x1808f86d4: xor rax, r9
    rax = t61;

    // 0x1808f86d7: imul rax, rdx
    rax = t62;

    // 0x1808f86e5: mov rsi, r8
    rsi = v4682;

    // 0x1808f86e8: xor rsi, rdx
    rsi = t63;

    // 0x1808f86eb: imul rsi, rdx
    rsi = t64;

    // 0x1808f86ef: mov rcx, rsi
    rcx = v4752;

    // 0x1808f86f2: shr rcx, 0x3c
    rcx = t65;

    // 0x1808f86f6: mov r9, rsi
    r9 = v4752;

    // 0x1808f86f9: shr r9, 0x20
    r9 = t66;

    // 0x1808f86fd: shr r9, cl
    r9 = t67;

    // 0x1808f8700: xor r9, rsi
    r9 = t68;

    // 0x1808f8703: imul r9, rdx
    r9 = t69;

    // 0x1808f8707: xor r9, rax
    r9 = t70;

    // 0x1808f8714: xor rdx, r9
    rdx = t71;

    // 0x1808f8721: mov r14, r8
    r14 = v4682;

    // 0x1808f8724: xor r14, r9
    r14 = t72;

    // 0x1808f8727: imul r14, r9
    r14 = t73;

    // 0x1808f872b: mov rcx, r14
    rcx = v4819;

    // 0x1808f872e: shr rcx, 0x3c
    rcx = t74;

    // 0x1808f8732: mov rsi, r14
    rsi = v4819;

    // 0x1808f8735: shr rsi, 0x20
    rsi = t75;

    // 0x1808f8739: shr rsi, cl
    rsi = t76;

    // 0x1808f873c: xor rsi, r14
    rsi = t77;

    // 0x1808f873f: imul rsi, r9
    rsi = t78;

    // 0x1808f8743: xor rsi, rax
    rsi = t79;

    // 0x1808f8750: mov r14, r8
    r14 = v4682;

    // 0x1808f8753: xor r14, r9
    r14 = t80;

    // 0x1808f8756: imul r14, r9
    r14 = t81;

    // 0x1808f875a: mov rcx, r14
    rcx = v4877;

    // 0x1808f875d: shr rcx, 0x3c
    rcx = t82;

    // 0x1808f8761: mov r15, r14
    r15 = v4877;

    // 0x1808f8764: shr r15, 0x20
    r15 = t83;

    // 0x1808f8768: shr r15, cl
    r15 = t84;

    // 0x1808f8775: xor rcx, rsi
    rcx = t85;

    // 0x1808f8778: or rcx, rdx
    rcx = t86;

    // 0x1808f877b: xor r15, r14
    r15 = t87;

    // 0x1808f877e: imul r15, r9
    r15 = t88;

    // 0x1808f8782: xor r15, rax
    r15 = t89;

    // 0x1808f878f: xor rdx, r15
    rdx = t90;

    // 0x1808f87a2: sub r9, rdi
    r9 = t91;

    // 0x1808f87b3: or rdx, rcx
    rdx = t92;

    // 0x1808f87b6: sete sil
    rsi = t93;

    // 0x1808f87c4: mov r15, r8
    r15 = v4682;

    // 0x1808f87c7: xor r15, r14
    r15 = t94;

    // 0x1808f87ca: imul r15, r14
    r15 = t95;

    // 0x1808f87ce: mov rcx, r15
    rcx = v5012;

    // 0x1808f87d1: shr rcx, 0x3c
    rcx = t96;

    // 0x1808f87d5: mov rdx, r15
    rdx = v5012;

    // 0x1808f87d8: shr rdx, 0x20
    rdx = t97;

    // 0x1808f87dc: shr rdx, cl
    rdx = t98;

    // 0x1808f87e6: xor rdx, r15
    rdx = t99;

    // 0x1808f87e9: imul rdx, r14
    rdx = t100;

    // 0x1808f87ed: xor rdx, rax
    rdx = t101;

    // 0x1808f87f0: mov r14, rdx
    r14 = v5070;

    // 0x1808f87f3: sub r14, rdi
    r14 = t102;

    // 0x1808f87f6: sub r14, r9
    r14 = v5079;

    // 0x1808f8803: mov r12, r8
    r12 = v4682;

    // 0x1808f8806: xor r12, r15
    r12 = t103;

    // 0x1808f8809: imul r12, r15
    r12 = t104;

    // 0x1808f880d: mov rcx, r12
    rcx = v5106;

    // 0x1808f8810: shr rcx, 0x3c
    rcx = t105;

    // 0x1808f8814: mov rax, r12
    rax = v5106;

    // 0x1808f8817: shr rax, 0x20
    rax = t106;

    // 0x1808f881b: shr rax, cl
    rax = t107;

    // 0x1808f8828: add rsi, r14
    rsi = t108;

    // 0x1808f882b: xor rax, r12
    rax = t109;

    // 0x1808f882e: imul rax, r15
    rax = t110;

    // 0x1808f883c: mov r15, r8
    r15 = v4682;

    // 0x1808f883f: xor r15, r14
    r15 = t111;

    // 0x1808f8842: imul r15, r14
    r15 = t112;

    // 0x1808f8846: mov rcx, r15
    rcx = v5167;

    // 0x1808f8849: shr rcx, 0x3c
    rcx = t113;

    // 0x1808f884d: mov r12, r15
    r12 = v5167;

    // 0x1808f8850: shr r12, 0x20
    r12 = t114;

    // 0x1808f8854: shr r12, cl
    r12 = t115;

    // 0x1808f8857: xor r12, r15
    r12 = t116;

    // 0x1808f885a: imul r12, r14
    r12 = t117;

    // 0x1808f885e: xor r12, rax
    r12 = t118;

    // 0x1808f886b: xor r14, r12
    r14 = t119;

    // 0x1808f8878: mov r13, r8
    r13 = v4682;

    // 0x1808f887b: xor r13, r12
    r13 = t120;

    // 0x1808f887e: imul r13, r12
    r13 = t121;

    // 0x1808f8882: mov rcx, r13
    rcx = v5234;

    // 0x1808f8885: shr rcx, 0x3c
    rcx = t122;

    // 0x1808f8889: mov r15, r13
    r15 = v5234;

    // 0x1808f888c: shr r15, 0x20
    r15 = t123;

    // 0x1808f8890: shr r15, cl
    r15 = t124;

    // 0x1808f8893: xor r15, r13
    r15 = t125;

    // 0x1808f8896: imul r15, r12
    r15 = t126;

    // 0x1808f889a: xor r15, rax
    r15 = t127;

    // 0x1808f88a7: mov r10, r8
    r10 = v4682;

    // 0x1808f88aa: xor r10, r12
    r10 = t128;

    // 0x1808f88ad: imul r10, r12
    r10 = t129;

    // 0x1808f88b1: mov rcx, r10
    rcx = v5292;

    // 0x1808f88b4: shr rcx, 0x3c
    rcx = t130;

    // 0x1808f88b8: mov r13, r10
    r13 = v5292;

    // 0x1808f88bb: shr r13, 0x20
    r13 = t131;

    // 0x1808f88bf: shr r13, cl
    r13 = t132;

    // 0x1808f88cc: xor rcx, r15
    rcx = t133;

    // 0x1808f88cf: or rcx, r14
    rcx = t134;

    // 0x1808f88d2: xor r13, r10
    r13 = t135;

    // 0x1808f88d5: imul r13, r12
    r13 = t136;

    // 0x1808f88d9: xor r13, rax
    r13 = t137;

    // 0x1808f88e6: xor r10, r13
    r10 = t138;

    // 0x1808f88ed: mov r11, qword ptr [rbp - 8]
    r11 = v3917;

    // 0x1808f88fc: add r15, rdi
    r15 = v4722;

    // 0x1808f8909: sub r13, r15
    r13 = t139;

    // 0x1808f891e: or r10, rcx
    r10 = t140;

    // 0x1808f8921: sete r14b
    r14 = t141;

    // 0x1808f8939: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4165;

    // 0x1808f8953: xor r8, r10
    r8 = t142;

    // 0x1808f8956: imul r8, r10
    r8 = t143;

    // 0x1808f895a: mov rcx, r8
    rcx = v5469;

    // 0x1808f895d: shr rcx, 0x3c
    rcx = t144;

    // 0x1808f8961: mov rbx, r8
    rbx = v5469;

    // 0x1808f8964: shr rbx, 0x20
    rbx = t145;

    // 0x1808f8968: shr rbx, cl
    rbx = t146;

    // 0x1808f896b: xor rbx, r8
    rbx = t147;

    // 0x1808f896e: imul rbx, r10
    rbx = t148;

    // 0x1808f8972: xor rbx, rax
    rbx = t149;

    // 0x1808f8975: mov rax, rbx
    rax = v5509;

    // 0x1808f8978: sub rax, rdi
    rax = t150;

    // 0x1808f897b: sub rax, r9
    rax = v5518;

    // 0x1808f897e: sub rax, rsi
    rax = v5526;

    // 0x1808f8981: sub rax, r13
    rax = v5534;

    // 0x1808f898e: add rcx, rax
    rcx = t151;

    // 0x1808f8991: add r15, qword ptr [rbp - 0x88]
    r15 = t152;

    // 0x1808f8998: add r15, r13
    r15 = v5560;

    // 0x1808f89a5: add rax, r15
    rax = t153;

    // 0x1808f89ac: add rax, rcx
    rax = v5578;

    // 0x1808f89bd: mov rax, qword ptr [rbp - 0x40]
    rax = v4237;

    // 0x1808f89c1: sub r11, rax
    r11 = t154;

    // 0x1808f89c4: mov r13, qword ptr [rbp - 0x60]
    r13 = v4420;

    // 0x1808f89cc: add r11, rax
    r11 = v5611;

    // 0x1808f89cf: mov rax, qword ptr [rbp - 0x38]
    rax = v4630;

    // 0x1808f89d3: sub rax, r11
    rax = t155;

    // 0x1808f89e0: add rcx, rax
    rcx = t156;

    // 0x1808f89e3: mov r9, qword ptr [rbp - 0x18]
    r9 = v4559;

    // 0x1808f89f9: sub rsi, r11
    rsi = t157;

    // 0x1808f89fc: sub rsi, rcx
    rsi = v5674;

    // 0x1808f89ff: mov r12, qword ptr [rbp - 0x10]
    r12 = v4968;

    // 0x1808f8a07: sub rdx, r11
    rdx = t158;

    // 0x1808f8a0a: sub rdx, rcx
    rdx = v5696;

    // 0x1808f8a0d: sub rdx, rsi
    rdx = v5704;

    // 0x1808f8a1e: add rax, rdx
    rax = t159;

    // 0x1808f8a21: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5041;

    // 0x1808f8a2d: sub rbx, r11
    rbx = t160;

    // 0x1808f8a30: sub rbx, rcx
    rbx = v5758;

    // 0x1808f8a33: sub rbx, rsi
    rbx = v5766;

    // 0x1808f8a36: sub rbx, rax
    rbx = v5774;

    // 0x1808f8a43: add rax, rbx
    rax = t161;

    // 0x1808f8a46: mov rsi, rax
    rsi = v5792;

    // 0x1808f8a53: imul rax, qword ptr [rbp - 0x20]
    rax = t162;

    // 0x1808f8a62: add r10, rax
    r10 = t163;

    // 0x1808f8a69: sub rax, r10
    rax = v5804;

    // 0x1808f8a76: add r8, rax
    r8 = t164;

    // 0x1808f8a81: sub rax, r8
    rax = v5822;

    // 0x1808f8a8e: add r8, rax
    r8 = t165;

    // 0x1808f8a9c: sub rax, r8
    rax = v5855;

    // 0x1808f8aa9: add rcx, rax
    rcx = t166;

    // 0x1808f8aac: mov rbx, rdx
    rbx = v5741;

    // 0x1808f8aba: sub rax, rcx
    rax = v5888;

    // 0x1808f8ac7: add rdx, rax
    rdx = t167;

    // 0x1808f8aca: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5399;

    // 0x1808f8adc: sub rax, rdx
    rax = v5923;

    // 0x1808f8ae9: add rdx, rax
    rdx = t168;

    // 0x1808f8b02: or r14, rcx
    r14 = v5941;

    // 0x1808f8b0f: mov r15, qword ptr [rbp - 0x48]
    r15 = v2856;

    // 0x1808f8b23: mov rax, rcx
    rax = v6026;

    // 0x1808f8b26: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3398;

    // 0x1808f8b2d: imul rax, rdx
    rax = t169;

    // 0x1808f8b31: add rax, rcx
    rax = t170;

    // 0x1808f8b34: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3372;

    // 0x1808f8b3b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3177;

    // 0x1808f8b3f: sub rsi, rcx
    rsi = t171;

    // 0x1808f8b42: mov r8, r12
    r8 = v5690;

    // 0x1808f8b45: or r8, r13
    r8 = v5621;

    // 0x1808f8b48: or r8, rbx
    r8 = v5906;

    // 0x1808f8b4b: or r8, r9
    r8 = v5655;

    // 0x1808f8b52: sub rax, rcx
    rax = t172;

    // 0x1808f8b55: add rcx, rsi
    rcx = v6052;

    // 0x1808f8b58: sub rax, rsi
    rax = v6089;

    // 0x1808f8b5f: add rax, rcx
    rax = v6097;

    // 0x1808f8b62: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2792;

    // 0x1808f8b69: mov rcx, qword ptr [rbp - 8]
    rcx = v5590;

    // 0x1808f8b76: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3840;

    // 0x1808f8b81: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3821;

    // 0x1808f8b88: mov rax, qword ptr [rbp - 0x50]
    rax = v3450;

    // 0x1808f8b8c: add rax, rbx
    rax = v6157;

    // 0x1808f8b8f: sub rax, rcx
    rax = v6161;

    // 0x1808f8b96: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3654;

    // 0x1808f8b9d: add rcx, rdi
    rcx = v6181;

    // 0x1808f8ba0: mov rsi, rcx
    rsi = v6183;

    // 0x1808f8bac: mov r9, qword ptr [rbp - 0x78]
    r9 = v3424;

    // 0x1808f8bb3: add rsi, rax
    rsi = v6191;

    // 0x1808f8bbb: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3385;

    // 0x1808f8bc2: sub rcx, r9
    rcx = t173;

    // 0x1808f8bc9: mov rax, qword ptr [rbp - 0x80]
    rax = v2794;

    // 0x1808f8bcd: sub rax, r9
    rax = t174;

    // 0x1808f8bd0: sub rax, rcx
    rax = v6254;

    // 0x1808f8bd3: add rcx, r9
    rcx = v6212;

    // 0x1808f8bda: add rax, rcx
    rax = v6270;

    // 0x1808f8be5: mov rax, rbx
    rax = v6157;

    // 0x1808f8be8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5438;

    // 0x1808f8bec: add rcx, rbx
    rcx = v6157;

    // 0x1808f8bef: add rax, rdx
    rax = t175;

    // 0x1808f8bf6: sub rax, rcx
    rax = v6313;

    // 0x1808f8bf9: mov rdx, rax
    rdx = v6325;

    // 0x1808f8bfc: add rcx, rdi
    rcx = v6181;

    // 0x1808f8bff: mov rsi, rcx
    rsi = v6335;

    // 0x1808f8c27: or rax, qword ptr [rbp - 0x90]
    rax = v2826;

    // 0x1808f8c2e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4968;

    // 0x1808f8c32: or rax, rcx
    rax = v6376;

    // 0x1808f8c35: mov r13, qword ptr [rbp - 0x58]
    r13 = v5041;

    // 0x1808f8c39: or rcx, r13
    rcx = v6392;

    // 0x1808f8c3c: or rcx, r14
    rcx = v6006;

    // 0x1808f8c3f: mov r15, qword ptr [rbp - 0x18]
    r15 = v4559;

    // 0x1808f8c43: or rcx, r15
    rcx = v6408;

    // 0x1808f8c4a: add rsi, rdx
    rsi = v6343;

    // 0x1808f8c55: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2796;

    // 0x1808f8c59: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3411;

    // 0x1808f8c60: sub rbx, rdx
    rbx = t176;

    // 0x1808f8c63: sub rbx, rdi
    rbx = t177;

    // 0x1808f8c70: add rsi, rbx
    rsi = t178;

    // 0x1808f8c73: or rcx, qword ptr [rbp - 0x60]
    rcx = v4420;

    // 0x1808f8c8b: add rdx, rsi
    rdx = v6487;

    // 0x1808f8c96: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3424;

    // 0x1808f8ca1: add rdx, r9
    rdx = v6212;

    // 0x1808f8cac: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3437;

    // 0x1808f8cb3: sub rsi, r8
    rsi = t179;

    // 0x1808f8cc0: add rdx, rsi
    rdx = t180;

    // 0x1808f8cc3: or rax, r13
    rax = v6385;

    // 0x1808f8cc6: or rax, r14
    rax = v6571;

    // 0x1808f8cc9: or rax, r15
    rax = v6578;

    // 0x1808f8ccc: imul rax, rdx
    rax = v6563;

    // 0x1808f8cdd: add rdx, rax
    rdx = t181;

    // 0x1808f8ce8: mov rax, qword ptr [rbp - 0x50]
    rax = v3450;

    // 0x1808f8cec: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3876;

    // 0x1808f8cfa: add rax, rdx
    rax = v6627;

    // 0x1808f8d05: add r11, qword ptr [rbp - 0x88]
    r11 = t182;

    // 0x1808f8d0c: add r11, qword ptr [rbp - 0x40]
    r11 = v6660;

    // 0x1808f8d10: add r11, qword ptr [rbp - 0x38]
    r11 = v6668;

    // 0x1808f8d14: add r11, qword ptr [rbp - 0x30]
    r11 = v6676;

    // 0x1808f8d22: add rax, r11
    rax = t183;

    // 0x1808f8d25: add rax, qword ptr [rbp - 0xa8]
    rax = v6694;

    // 0x1808f8d34: add r10, qword ptr [rbp - 0x118]
    r10 = v3327;

    // 0x1808f8d3b: add r10, qword ptr [rbp - 0x20]
    r10 = v6721;

    // 0x1808f8d3f: add r10, qword ptr [rbp - 0xc0]
    r10 = v6729;

    // 0x1808f8d46: add r10, qword ptr [rbp - 0xb8]
    r10 = v6737;

    // 0x1808f8d4d: add r10, qword ptr [rbp - 0x98]
    r10 = v6745;

    // 0x1808f8d54: add r10, qword ptr [rbp - 0xb0]
    r10 = v6753;

    // 0x1808f8d65: add rax, r10
    rax = t184;

    // 0x1808f8d68: add rax, qword ptr [rbp - 8]
    rax = t185;

    // 0x1808f8d73: pop rbp
    rbp = v2057;

    // 0x1803d188e: mov rsp, r12
    rsp = v6125;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6117;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6219;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6282;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6421;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6499;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6532;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6606;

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
    rax = v6641;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180125fe5: mov r12, r9
    r12 = v6841;

    // 0x180125fe8: mov rbx, rdx
    rbx = v6829;

    // 0x180125feb: mov rax, rcx
    rax = v6827;

    // 0x180125ff8: mov r9, r8
    r9 = v6819;

    // 0x180125ffb: imul r9, rdx
    r9 = t186;

    // 0x180125fff: mov rdi, r9
    rdi = v7005;

    // 0x180126002: shr rdi, 0x20
    rdi = t187;

    // 0x180126006: mov rcx, r9
    rcx = v7005;

    // 0x180126009: shr rcx, 0x3c
    rcx = t188;

    // 0x18012600d: shr rdi, cl
    rdi = t189;

    // 0x180126010: xor rdi, r9
    rdi = t190;

    // 0x180126013: imul rdi, rdx
    rdi = t191;

    // 0x18012601b: or rbx, qword ptr [rsp + 0xd0]
    rbx = 0x600000000400;

    // 0x180126023: xor rdi, r8
    rdi = t192;

    // 0x180126030: imul rcx, rdi
    rcx = t193;

    // 0x18012603e: xor r14, rcx
    r14 = t194;

    // 0x180126041: mov rcx, rax
    rcx = v6999;

    // 0x18012604d: mov r15, qword ptr [rax + 0x10]
    r15 = v3542;

    // 0x180126051: mov r13, qword ptr [rbx + 0x10]
    r13 = t195;

    // 0x180126055: mov rax, qword ptr [rbx + 0x18]
    rax = t196;

    // 0x180126059: mov rsi, rbx
    rsi = v7052;

    // 0x180126073: imul rax, rdi
    rax = t197;

    // 0x180126086: xor r9, r8
    r9 = t198;

    // 0x180126089: xor r9, rax
    r9 = t199;

    // 0x180126096: imul rax, rdi
    rax = t200;

    // 0x1801260a1: sub r10, rax
    r10 = t201;

    // 0x1801260a9: mov rcx, r15
    rcx = v7092;

    // 0x1801260ac: mov rdx, r13
    rdx = v7094;

    // 0x1801260af: mov r8, rsi
    r8 = v7098;

    // 0x1801260b2: call r10
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee7f = t209;
    *(uint8_t*)0x7fff001fee7e = t210;
    *(uint8_t*)0x7fff001fee7d = t211;
    *(uint8_t*)0x7fff001fee7c = t212;
    *(uint8_t*)0x7fff001fee7b = t213;
    *(uint8_t*)0x7fff001fee7a = t214;
    *(uint8_t*)0x7fff001fee79 = t215;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001feebf = t223;
    *(uint8_t*)0x7fff001feebe = t224;
    *(uint8_t*)0x7fff001feebd = t225;
    *(uint8_t*)0x7fff001feebc = t226;
    *(uint8_t*)0x7fff001feebb = t227;
    *(uint8_t*)0x7fff001feeba = t228;
    *(uint8_t*)0x7fff001feeb9 = t229;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t230;
    *(uint8_t*)0x7fff001feec6 = t231;
    *(uint8_t*)0x7fff001feec5 = t232;
    *(uint8_t*)0x7fff001feec4 = t233;
    *(uint8_t*)0x7fff001feec3 = t234;
    *(uint8_t*)0x7fff001feec2 = t235;
    *(uint8_t*)0x7fff001feec1 = t236;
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
    *(uint8_t*)0x7fff001feee7 = t237;
    *(uint8_t*)0x7fff001feee6 = t238;
    *(uint8_t*)0x7fff001feee5 = t239;
    *(uint8_t*)0x7fff001feee4 = t240;
    *(uint8_t*)0x7fff001feee3 = t241;
    *(uint8_t*)0x7fff001feee2 = t242;
    *(uint8_t*)0x7fff001feee1 = t243;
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
    *(uint8_t*)0x7fff001feeff = t244;
    *(uint8_t*)0x7fff001feefe = t245;
    *(uint8_t*)0x7fff001feefd = t246;
    *(uint8_t*)0x7fff001feefc = t247;
    *(uint8_t*)0x7fff001feefb = t248;
    *(uint8_t*)0x7fff001feefa = t249;
    *(uint8_t*)0x7fff001feef9 = t250;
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
    *(uint8_t*)0x7fff001fef0f = t251;
    *(uint8_t*)0x7fff001fef0e = t252;
    *(uint8_t*)0x7fff001fef0d = t253;
    *(uint8_t*)0x7fff001fef0c = t254;
    *(uint8_t*)0x7fff001fef0b = t255;
    *(uint8_t*)0x7fff001fef0a = t256;
    *(uint8_t*)0x7fff001fef09 = t257;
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
    *(uint8_t*)0x7fff001fef37 = t258;
    *(uint8_t*)0x7fff001fef36 = t259;
    *(uint8_t*)0x7fff001fef35 = t260;
    *(uint8_t*)0x7fff001fef34 = t261;
    *(uint8_t*)0x7fff001fef33 = t262;
    *(uint8_t*)0x7fff001fef32 = t263;
    *(uint8_t*)0x7fff001fef31 = t264;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t272;
    *(uint8_t*)0x7fff001fef7e = t273;
    *(uint8_t*)0x7fff001fef7d = t274;
    *(uint8_t*)0x7fff001fef7c = t275;
    *(uint8_t*)0x7fff001fef7b = t276;
    *(uint8_t*)0x7fff001fef7a = t277;
    *(uint8_t*)0x7fff001fef79 = t278;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t279;
    *(uint8_t*)0x7fff001fefbe = t280;
    *(uint8_t*)0x7fff001fefbd = t281;
    *(uint8_t*)0x7fff001fefbc = t282;
    *(uint8_t*)0x7fff001fefbb = t283;
    *(uint8_t*)0x7fff001fefba = t284;
    *(uint8_t*)0x7fff001fefb9 = t285;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fe88a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814dccdb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814dccec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808f8017: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808f8056: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x861c17a85d261161;

    // 0x1808f805c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2826;

    // 0x1808f806f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x861c17a85d261162;

    // 0x1808f807c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2858;

    // 0x1808f8087: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x1808f8147: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t286;
    *(uint8_t*)0x7fff001fedb6 = t287;
    *(uint8_t*)0x7fff001fedb5 = t288;
    *(uint8_t*)0x7fff001fedb4 = t289;
    *(uint8_t*)0x7fff001fedb3 = t290;
    *(uint8_t*)0x7fff001fedb2 = t291;
    *(uint8_t*)0x7fff001fedb1 = t292;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x1808f819b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t293;
    *(uint8_t*)0x7fff001fedce = t294;
    *(uint8_t*)0x7fff001fedcd = t295;
    *(uint8_t*)0x7fff001fedcc = t296;
    *(uint8_t*)0x7fff001fedcb = t297;
    *(uint8_t*)0x7fff001fedca = t298;
    *(uint8_t*)0x7fff001fedc9 = t299;
    *(uint64_t*)0x7fff001fedc8 = v3177;

    // 0x1808f81ea: cmp r15, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x1808f81f7: and r10d, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x1808f81fa: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t302;
    *(uint8_t*)0x7fff001fee16 = t303;
    *(uint8_t*)0x7fff001fee15 = t304;
    *(uint8_t*)0x7fff001fee14 = t305;
    *(uint8_t*)0x7fff001fee13 = t306;
    *(uint8_t*)0x7fff001fee12 = t307;
    *(uint8_t*)0x7fff001fee11 = t308;
    *(uint64_t*)0x7fff001fee10 = v3292;

    // 0x1808f820c: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1808f8217: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t309;
    *(uint8_t*)0x7fff001fed1e = t310;
    *(uint8_t*)0x7fff001fed1d = t311;
    *(uint8_t*)0x7fff001fed1c = t312;
    *(uint8_t*)0x7fff001fed1b = t313;
    *(uint8_t*)0x7fff001fed1a = t314;
    *(uint8_t*)0x7fff001fed19 = t315;
    *(uint64_t*)0x7fff001fed18 = v3327;

    // 0x1808f8222: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x17;
    *(uint8_t*)0x7fff001fedae = 0x93;
    *(uint8_t*)0x7fff001fedad = 0x8e;
    *(uint8_t*)0x7fff001fedac = 0x12;
    *(uint8_t*)0x7fff001fedab = 0xf2;
    *(uint8_t*)0x7fff001fedaa = 0x2b;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3346;

    // 0x1808f822d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t316;
    *(uint8_t*)0x7fff001fee06 = t317;
    *(uint8_t*)0x7fff001fee05 = t318;
    *(uint8_t*)0x7fff001fee04 = t319;
    *(uint8_t*)0x7fff001fee03 = t320;
    *(uint8_t*)0x7fff001fee02 = t321;
    *(uint8_t*)0x7fff001fee01 = t322;
    *(uint64_t*)0x7fff001fee00 = v3359;

    // 0x1808f8235: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t323;
    *(uint8_t*)0x7fff001fed3e = t324;
    *(uint8_t*)0x7fff001fed3d = t325;
    *(uint8_t*)0x7fff001fed3c = t326;
    *(uint8_t*)0x7fff001fed3b = t327;
    *(uint8_t*)0x7fff001fed3a = t328;
    *(uint8_t*)0x7fff001fed39 = t329;
    *(uint64_t*)0x7fff001fed38 = v3372;

    // 0x1808f8243: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t330;
    *(uint8_t*)0x7fff001fed36 = t331;
    *(uint8_t*)0x7fff001fed35 = t332;
    *(uint8_t*)0x7fff001fed34 = t333;
    *(uint8_t*)0x7fff001fed33 = t334;
    *(uint8_t*)0x7fff001fed32 = t335;
    *(uint8_t*)0x7fff001fed31 = t336;
    *(uint64_t*)0x7fff001fed30 = v3385;

    // 0x1808f8251: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t337;
    *(uint8_t*)0x7fff001fed46 = t338;
    *(uint8_t*)0x7fff001fed45 = t339;
    *(uint8_t*)0x7fff001fed44 = t340;
    *(uint8_t*)0x7fff001fed43 = t341;
    *(uint8_t*)0x7fff001fed42 = t342;
    *(uint8_t*)0x7fff001fed41 = t343;
    *(uint64_t*)0x7fff001fed40 = v3398;

    // 0x1808f825f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t344;
    *(uint8_t*)0x7fff001fed2e = t345;
    *(uint8_t*)0x7fff001fed2d = t346;
    *(uint8_t*)0x7fff001fed2c = t347;
    *(uint8_t*)0x7fff001fed2b = t348;
    *(uint8_t*)0x7fff001fed2a = t349;
    *(uint8_t*)0x7fff001fed29 = t350;
    *(uint64_t*)0x7fff001fed28 = v3411;

    // 0x1808f826d: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3424;

    // 0x1808f8278: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t351;
    *(uint8_t*)0x7fff001fed26 = t352;
    *(uint8_t*)0x7fff001fed25 = t353;
    *(uint8_t*)0x7fff001fed24 = t354;
    *(uint8_t*)0x7fff001fed23 = t355;
    *(uint8_t*)0x7fff001fed22 = t356;
    *(uint8_t*)0x7fff001fed21 = t357;
    *(uint64_t*)0x7fff001fed20 = v3437;

    // 0x1808f8286: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3450;

    // 0x1808f8298: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v2945;

    // 0x1808f82f2: mov qword ptr [rbx + r8], r14
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v3542;

    // 0x1808f8344: mov qword ptr [rbx + r8], r14
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v3623;

    // 0x1808f835b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3654;

    // 0x1808f8386: mov qword ptr [r9 + rbx], r11
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x7d;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x30;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x7b;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v3686;

    // 0x1808f8398: mov word ptr [rcx + rdi], bx
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint16_t*)0x7fff001ff0a8 = 0x7d;

    // 0x1808f83ec: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0x80;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xe0;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v3821;

    // 0x1808f83f6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t358;
    *(uint8_t*)0x7fff001fed66 = t359;
    *(uint8_t*)0x7fff001fed65 = t360;
    *(uint8_t*)0x7fff001fed64 = t361;
    *(uint8_t*)0x7fff001fed63 = t362;
    *(uint8_t*)0x7fff001fed62 = t363;
    *(uint8_t*)0x7fff001fed61 = t364;
    *(uint64_t*)0x7fff001fed60 = v3840;

    // 0x1808f8414: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3876;

    // 0x1808f842c: cmp rax, r9
    *(bytes<0>*)<sym> = 0x41a0e3592175809c;

    // 0x1808f8436: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3917;

    // 0x1808f8467: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3987;

    // 0x1808f848a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x18;
    *(uint8_t*)0x7fff001fedee = 0x97;
    *(uint8_t*)0x7fff001feded = 0xea;
    *(uint8_t*)0x7fff001fedec = 0xdd;
    *(uint8_t*)0x7fff001fedeb = 0x82;
    *(uint8_t*)0x7fff001fedea = 0xd1;
    *(uint8_t*)0x7fff001fede9 = 0xc;
    *(uint64_t*)0x7fff001fede8 = v2856;

    // 0x1808f849e: cmp rax, r9
    *(bytes<0>*)<sym> = 0x54eccd74204c518e;

    // 0x1808f84af: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v3883;

    // 0x1808f8500: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4165;

    // 0x1808f8536: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v4237;

    // 0x1808f85d7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4420;

    // 0x1808f8628: mov qword ptr [rcx + rbx], r8
    *(uint8_t*)0x7fff001ff17f = t372;
    *(uint8_t*)0x7fff001ff17e = t373;
    *(uint8_t*)0x7fff001ff17d = t374;
    *(uint8_t*)0x7fff001ff17c = t375;
    *(uint8_t*)0x7fff001ff17b = t376;
    *(uint8_t*)0x7fff001ff17a = t377;
    *(uint8_t*)0x7fff001ff179 = t378;
    *(uint64_t*)0x7fff001ff178 = v4024;

    // 0x1808f8643: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4f3e13ff8f264d8f;

    // 0x1808f8657: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4559;

    // 0x1808f868a: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4630;

    // 0x1808f87a9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4968;

    // 0x1808f87e2: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5041;

    // 0x1808f8910: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5399;

    // 0x1808f8942: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5438;

    // 0x1808f89af: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t379;
    *(uint8_t*)0x7fff001fee2e = t380;
    *(uint8_t*)0x7fff001fee2d = t381;
    *(uint8_t*)0x7fff001fee2c = t382;
    *(uint8_t*)0x7fff001fee2b = t383;
    *(uint8_t*)0x7fff001fee2a = t384;
    *(uint8_t*)0x7fff001fee29 = t385;
    *(uint64_t*)0x7fff001fee28 = v5590;

    // 0x1808f89eb: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5657;

    // 0x1808f8a10: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5692;

    // 0x1808f8a29: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5743;

    // 0x1808f8a7d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5840;

    // 0x1808f8a95: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5873;

    // 0x1808f8ab3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5908;

    // 0x1808f8ad5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5943;

    // 0x1808f8af0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5976;

    // 0x1808f8afb: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5991;

    // 0x1808f8b6d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v6127;

    // 0x1808f8b71: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t393;
    *(uint8_t*)0x7fff001fee7e = t394;
    *(uint8_t*)0x7fff001fee7d = t395;
    *(uint8_t*)0x7fff001fee7c = t396;
    *(uint8_t*)0x7fff001fee7b = t397;
    *(uint8_t*)0x7fff001fee7a = t398;
    *(uint8_t*)0x7fff001fee79 = t399;
    *(uint64_t*)0x7fff001fee78 = v6117;

    // 0x1808f8bb6: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v6219;

    // 0x1808f8bdd: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0xc;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6282;

    // 0x1808f8c4d: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xf0;
    *(uint64_t*)0x7fff001feee0 = v6421;

    // 0x1808f8c8e: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf1;
    *(uint64_t*)0x7fff001fef08 = v6499;

    // 0x1808f8ca4: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0xc;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6532;

    // 0x1808f8ce0: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
    *(uint64_t*)0x7fff001fef60 = v6606;

    // 0x1808f8cfd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v6641;

    // 0x1808f8d2c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t407;
    *(uint8_t*)0x7fff001fefde = t408;
    *(uint8_t*)0x7fff001fefdd = t409;
    *(uint8_t*)0x7fff001fefdc = t410;
    *(uint8_t*)0x7fff001fefdb = t411;
    *(uint8_t*)0x7fff001fefda = t412;
    *(uint8_t*)0x7fff001fefd9 = t413;
    *(uint64_t*)0x7fff001fefd8 = v6702;

    // 0x1803d1891: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1803d1896;

    // 0x1803d189e: call 0x180125fd5
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1803d18a3;

    // 0x180125fd5: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v6835;

    // 0x180125fd7: push r14
    *(uint8_t*)0x7fff001fefef = t414;
    *(uint8_t*)0x7fff001fefee = t415;
    *(uint8_t*)0x7fff001fefed = t416;
    *(uint8_t*)0x7fff001fefec = t417;
    *(uint8_t*)0x7fff001fefeb = t418;
    *(uint8_t*)0x7fff001fefea = t419;
    *(uint8_t*)0x7fff001fefe9 = t420;
    *(uint64_t*)0x7fff001fefe8 = v6839;

    // 0x180125fd9: push r13
    *(uint8_t*)0x7fff001fefe7 = t421;
    *(uint8_t*)0x7fff001fefe6 = t422;
    *(uint8_t*)0x7fff001fefe5 = t423;
    *(uint8_t*)0x7fff001fefe4 = t424;
    *(uint8_t*)0x7fff001fefe3 = t425;
    *(uint8_t*)0x7fff001fefe2 = t426;
    *(uint8_t*)0x7fff001fefe1 = t427;
    *(uint64_t*)0x7fff001fefe0 = v6859;

    // 0x180125fdb: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6849;

    // 0x180125fdd: push rsi
    *(uint8_t*)0x7fff001fefd7 = t428;
    *(uint8_t*)0x7fff001fefd6 = t429;
    *(uint8_t*)0x7fff001fefd5 = t430;
    *(uint8_t*)0x7fff001fefd4 = t431;
    *(uint8_t*)0x7fff001fefd3 = t432;
    *(uint8_t*)0x7fff001fefd2 = t433;
    *(uint8_t*)0x7fff001fefd1 = t434;
    *(uint64_t*)0x7fff001fefd0 = v6855;

    // 0x180125fde: push rdi
    *(uint8_t*)0x7fff001fefcf = t435;
    *(uint8_t*)0x7fff001fefce = t436;
    *(uint8_t*)0x7fff001fefcd = t437;
    *(uint8_t*)0x7fff001fefcc = t438;
    *(uint8_t*)0x7fff001fefcb = t439;
    *(uint8_t*)0x7fff001fefca = t440;
    *(uint8_t*)0x7fff001fefc9 = t441;
    *(uint64_t*)0x7fff001fefc8 = v6813;

    // 0x180125fdf: push rbp
    *(uint8_t*)0x7fff001fefc7 = t442;
    *(uint8_t*)0x7fff001fefc6 = t443;
    *(uint8_t*)0x7fff001fefc5 = t444;
    *(uint8_t*)0x7fff001fefc4 = t445;
    *(uint8_t*)0x7fff001fefc3 = t446;
    *(uint8_t*)0x7fff001fefc2 = t447;
    *(uint8_t*)0x7fff001fefc1 = t448;
    *(uint64_t*)0x7fff001fefc0 = v6869;

    // 0x180125fe0: push rbx
    *(uint8_t*)0x7fff001fefbf = t449;
    *(uint8_t*)0x7fff001fefbe = t450;
    *(uint8_t*)0x7fff001fefbd = t451;
    *(uint8_t*)0x7fff001fefbc = t452;
    *(uint8_t*)0x7fff001fefbb = t453;
    *(uint8_t*)0x7fff001fefba = t454;
    *(uint8_t*)0x7fff001fefb9 = t455;
    *(uint64_t*)0x7fff001fefb8 = v6847;

    // 0x180126044: cmp qword ptr [rax + 0x18], r14
    *(bytes<0>*)<sym> = t456;

    // 0x18012605c: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fef87 = v1087;
    *(uint8_t*)0x7fff001fef86 = v1085;
    *(uint8_t*)0x7fff001fef85 = v1083;
    *(uint8_t*)0x7fff001fef84 = v1081;
    *(uint8_t*)0x7fff001fef83 = v1079;
    *(uint8_t*)0x7fff001fef82 = v1077;
    *(uint8_t*)0x7fff001fef81 = v1075;
    *(uint64_t*)0x7fff001fef80 = v7096;

    // 0x180126061: cmp rax, r14
    *(bytes<0>*)<sym> = t457;

    // 0x180126081: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fef97 = t458;
    *(uint8_t*)0x7fff001fef96 = t459;
    *(uint8_t*)0x7fff001fef95 = t460;
    *(uint8_t*)0x7fff001fef94 = t461;
    *(uint8_t*)0x7fff001fef93 = t462;
    *(uint8_t*)0x7fff001fef92 = t463;
    *(uint8_t*)0x7fff001fef91 = t464;
    *(uint64_t*)0x7fff001fef90 = v6819;

    // 0x1801260a4: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x7f;
    *(uint8_t*)0x7fff001fef74 = 0xff;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x1f;
    *(uint8_t*)0x7fff001fef71 = 0xf0;
    *(uint64_t*)0x7fff001fef70 = v7081;

    // 0x1801260b2: call r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x12;
    *(uint8_t*)0x7fff001fef49 = 0x60;
    *(uint64_t*)0x7fff001fef48 = 0x1801260b5;

    // 0xd07549af35f75880: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t465;
    *(uint8_t*)0xe4794cf1e8523634 = t465;

    // 0xd07549af35f75882: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t466;
    *(uint8_t*)0xe4794cf1e8523634 = t466;

    // 0xd07549af35f75884: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t467;
    *(uint8_t*)0xe4794cf1e8523634 = t467;

    // 0xd07549af35f75886: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t468;
    *(uint8_t*)0xe4794cf1e8523634 = t468;

    // 0xd07549af35f75888: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t469;
    *(uint8_t*)0xe4794cf1e8523634 = t469;

    // 0xd07549af35f7588a: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t470;
    *(uint8_t*)0xe4794cf1e8523634 = t470;

    // 0xd07549af35f7588c: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t471;
    *(uint8_t*)0xe4794cf1e8523634 = t471;

    // 0xd07549af35f7588e: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t472;
    *(uint8_t*)0xe4794cf1e8523634 = t472;

    // 0xd07549af35f75890: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t473;
    *(uint8_t*)0xe4794cf1e8523634 = t473;

    // 0xd07549af35f75892: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t474;
    *(uint8_t*)0xe4794cf1e8523634 = t474;

    // 0xd07549af35f75894: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t475;
    *(uint8_t*)0xe4794cf1e8523634 = t475;

    // 0xd07549af35f75896: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t476;
    *(uint8_t*)0xe4794cf1e8523634 = t476;

    // 0xd07549af35f75898: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t477;
    *(uint8_t*)0xe4794cf1e8523634 = t477;

    // 0xd07549af35f7589a: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t478;
    *(uint8_t*)0xe4794cf1e8523634 = t478;

    // 0xd07549af35f7589c: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t479;
    *(uint8_t*)0xe4794cf1e8523634 = t479;

    // 0xd07549af35f7589e: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t480;
    *(uint8_t*)0xe4794cf1e8523634 = t480;

    // 0xd07549af35f758a0: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t481;
    *(uint8_t*)0xe4794cf1e8523634 = t481;

    // 0xd07549af35f758a2: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t482;
    *(uint8_t*)0xe4794cf1e8523634 = t482;

    // 0xd07549af35f758a4: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t483;
    *(uint8_t*)0xe4794cf1e8523634 = t483;

    // 0xd07549af35f758a6: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t484;
    *(uint8_t*)0xe4794cf1e8523634 = t484;

    // 0xd07549af35f758a8: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t485;
    *(uint8_t*)0xe4794cf1e8523634 = t485;

    // 0xd07549af35f758aa: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t486;
    *(uint8_t*)0xe4794cf1e8523634 = t486;

    // 0xd07549af35f758ac: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t487;
    *(uint8_t*)0xe4794cf1e8523634 = t487;

    // 0xd07549af35f758ae: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t488;
    *(uint8_t*)0xe4794cf1e8523634 = t488;

    // 0xd07549af35f758b0: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t489;
    *(uint8_t*)0xe4794cf1e8523634 = t489;

    // 0xd07549af35f758b2: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t490;
    *(uint8_t*)0xe4794cf1e8523634 = t490;

    // 0xd07549af35f758b4: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t491;
    *(uint8_t*)0xe4794cf1e8523634 = t491;

    // 0xd07549af35f758b6: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t492;
    *(uint8_t*)0xe4794cf1e8523634 = t492;

    // 0xd07549af35f758b8: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t493;
    *(uint8_t*)0xe4794cf1e8523634 = t493;

    // 0xd07549af35f758ba: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t494;
    *(uint8_t*)0xe4794cf1e8523634 = t494;

    // 0xd07549af35f758bc: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t495;
    *(uint8_t*)0xe4794cf1e8523634 = t495;

    // 0xd07549af35f758be: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t496;
    *(uint8_t*)0xe4794cf1e8523634 = t496;

    // 0xd07549af35f758c0: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t497;
    *(uint8_t*)0xe4794cf1e8523634 = t497;

    // 0xd07549af35f758c2: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t498;
    *(uint8_t*)0xe4794cf1e8523634 = t498;

    // 0xd07549af35f758c4: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t499;
    *(uint8_t*)0xe4794cf1e8523634 = t499;

    // 0xd07549af35f758c6: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t500;
    *(uint8_t*)0xe4794cf1e8523634 = t500;

    // 0xd07549af35f758c8: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t501;
    *(uint8_t*)0xe4794cf1e8523634 = t501;

    // 0xd07549af35f758ca: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t502;
    *(uint8_t*)0xe4794cf1e8523634 = t502;

    // 0xd07549af35f758cc: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t503;
    *(uint8_t*)0xe4794cf1e8523634 = t503;

    // 0xd07549af35f758ce: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t504;
    *(uint8_t*)0xe4794cf1e8523634 = t504;

    // 0xd07549af35f758d0: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t505;
    *(uint8_t*)0xe4794cf1e8523634 = t505;

    // 0xd07549af35f758d2: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t506;
    *(uint8_t*)0xe4794cf1e8523634 = t506;

    // 0xd07549af35f758d4: add byte ptr [rax], al
    *(uint8_t*)0xe4794cf1e8523634 = t507;
    *(uint8_t*)0xe4794cf1e8523634 = t507;
```
