# Devirtualized pseudocode — chain driver_140475ec6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140475ec6` |
| seed | `0xc00b1d5b46753103` |
| insns_emulated | `3746` |
| expected_insns | `1038` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a74` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1017 |
| raw mem_writes | 6428 |
| stmts after lifting | 2311 |
| constant-only writes before fold | 1204 |
| constant-only writes after fold  | 1204 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 577 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a76
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2805)
    t2 = (v2855 >> 0x27)
    t3 = zext<?>(v2902)
    t4 = zext<?>(v2907)
    t5 = zext<?>(v2940)
    t6 = (v2948 >> 0x18)
    t7 = (v2966 >> 0x17)
    t8 = zext<?>(v3000)
    t9 = concat(0x0, (((~(v3018) & ~(v3022)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3043)
   t11 = (v3062 << 0x18)
   t12 = (v2941 | v3072)
   t13 = zext<?>(v3086)
   t14 = zext<?>(v3094)
   t15 = (v3102 >> 0x30)
   t16 = concat(0x0, (((~(v3143) & ~(v3147)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3151)
   t18 = concat(0x0, ((v3172 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3176)
   t20 = zext<?>(v3184)
   t21 = zext<?>(v3267)
   t22 = zext<?>(v3276)
   t23 = (v3285 << 0x30)
   t24 = (v3079 & v3300)
   t25 = (v3302 | v3293)
   t26 = (v3383 - v3316)
   t27 = (v3412 & v2805)
   t28 = (v2805 >> 0x25)
   t29 = (v3553 >> 0x28)
   t30 = (v3520 & v3578)
   t31 = (v3594 >> 0x29)
   t32 = zext<?>(v3611)
   t33 = (v3522 & v3578)
   t34 = (v3635 << 0x29)
   t35 = (v3643 | v3620)
   t36 = (v3681 - v3650)
   t37 = (v3697 + v3689)
   t38 = (v3830 - v3650)
   t39 = (v4711 ^ v4709)
   t40 = (v4713 * v4709)
   t41 = (v4724 >> 0x3c)
   t42 = (v4750 >> 0x2c)
   t43 = zext<?>(v4761)
   t44 = (v4754 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
   t45 = (v4764 ^ v4720)
   t46 = (v4789 * v4709)
   t47 = (v4802 ^ v4800)
   t48 = (v4804 * v4800)
   t49 = (v4815 >> 0x3c)
   t50 = (v4824 >> 0x2c)
   t51 = zext<?>(v4835)
   t52 = (v4828 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
   t53 = (v4838 ^ v4811)
   t54 = (v4845 * v4800)
   t55 = (v4852 ^ v4796)
   t56 = (v4863 ^ v4856)
   t57 = (v4874 ^ v4872)
   t58 = (v4876 * v4872)
   t59 = (v4887 >> 0x3c)
   t60 = (v4896 >> 0x2c)
   t61 = zext<?>(v4907)
   t62 = (v4900 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t63 = (v4910 ^ v4883)
   t64 = (v4917 * v4872)
   t65 = (v4924 ^ v4796)
   t66 = (v4935 ^ v4928)
   t67 = (v4937 | v4865)
   t68 = concat(extract<63:8>(v4883), ((v4989 == 1) ? 0x1 : 0x0))
   t69 = (v4995 ^ v4993)
   t70 = (v5008 * v4993)
   t71 = (v5019 >> 0x3c)
   t72 = (v5028 >> 0x2c)
   t73 = zext<?>(v5039)
   t74 = (v5032 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
   t75 = concat(extract<63:8>(v4883), 0x0)
   t76 = (v5042 ^ v5015)
   t77 = (v5056 * v4993)
   t78 = (v5063 ^ v4796)
   t79 = concat(0x0, ((v5089 == 1) ? 0x1 : 0x0))
   t80 = (v5097 ^ v5095)
   t81 = (v5099 * v5095)
   t82 = (v5110 >> 0x3c)
   t83 = (v5119 >> 0x2c)
   t84 = zext<?>(v5130)
   t85 = (v5123 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t86 = (v5133 ^ v5106)
   t87 = (v5160 * v5095)
   t88 = (v5167 ^ v4796)
   t89 = (v5207 + v5199)
   t90 = (v5227 ^ v5223)
   t91 = (v5229 * v5223)
   t92 = (v5240 >> 0x3c)
   t93 = (v5266 >> 0x30)
   t94 = zext<?>(v5277)
   t95 = (v5270 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t96 = (v5299 ^ v5297)
   t97 = (v5301 * v5297)
   t98 = (v5312 >> 0x3c)
   t99 = (v5321 >> 0x30)
  t100 = zext<?>(v5332)
  t101 = (v5325 >> (zext<64>(extract<7:0>(v5314)) & 0x3f))
  t102 = (v5280 ^ v5236)
  t103 = (v5342 * v5223)
  t104 = (v5335 ^ v5308)
  t105 = (v5353 * v5297)
  t106 = (v5349 ^ v5360)
  t107 = (v5375 ^ v5371)
  t108 = (v5377 * v5371)
  t109 = (v5388 >> 0x3c)
  t110 = (v5397 >> 0x30)
  t111 = zext<?>(v5408)
  t112 = (v5401 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t113 = (v5418 ^ v5364)
  t114 = (v5411 ^ v5384)
  t115 = (v5427 * v5371)
  t116 = (v5434 ^ v5360)
  t117 = (v5445 ^ v5438)
  t118 = (v5447 | v5420)
  t119 = concat(0x2f70b0, ((v5514 == 1) ? 0x1 : 0x0))
  t120 = (v5520 ^ v5518)
  t121 = (v5522 * v5518)
  t122 = (v5533 >> 0x3c)
  t123 = (v5542 >> 0x30)
  t124 = zext<?>(v5553)
  t125 = (v5546 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
  t126 = (v5556 ^ v5529)
  t127 = (v5570 * v5518)
  t128 = (v5577 ^ v5360)
  t129 = concat(0x0, ((v5603 == 1) ? 0x1 : 0x0))
  t130 = (v5611 ^ v5609)
  t131 = (v5613 * v5609)
  t132 = (v5624 >> 0x3c)
  t133 = (v5633 >> 0x30)
  t134 = zext<?>(v5644)
  t135 = (v5637 >> (zext<64>(extract<7:0>(v5626)) & 0x3f))
  t136 = (v5647 ^ v5620)
  t137 = (v5674 * v5609)
  t138 = (v5681 ^ v5360)
  t139 = (v5745 + v5724)
  t140 = (v5788 ^ v5784)
  t141 = (v5790 * v5784)
  t142 = (v5801 >> 0x3c)
  t143 = (v5838 >> 0x34)
  t144 = zext<?>(v5849)
  t145 = (v5842 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
  t146 = (v5852 ^ v5797)
  t147 = (v5868 ^ v5866)
  t148 = (v5870 * v5866)
  t149 = (v5881 >> 0x3c)
  t150 = (v5890 >> 0x34)
  t151 = zext<?>(v5901)
  t152 = (v5894 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
  t153 = (v5859 * v5784)
  t154 = (v5904 ^ v5877)
  t155 = (v5915 * v5866)
  t156 = (v5922 ^ v5911)
  t157 = (v5935 ^ v5933)
  t158 = (v5937 * v5933)
  t159 = (v5948 >> 0x3c)
  t160 = (v5957 >> 0x34)
  t161 = zext<?>(v5968)
  t162 = (v5961 >> (zext<64>(extract<7:0>(v5950)) & 0x3f))
  t163 = (v5978 ^ v5926)
  t164 = (v5971 ^ v5944)
  t165 = (v5987 * v5933)
  t166 = (v5994 ^ v5911)
  t167 = (v6005 ^ v5998)
  t168 = (v6007 | v5980)
  t169 = concat(0x2f70b0, ((v6067 == 1) ? 0x1 : 0x0))
  t170 = (v6073 ^ v6071)
  t171 = (v6075 * v6071)
  t172 = (v6086 >> 0x3c)
  t173 = (v6095 >> 0x34)
  t174 = zext<?>(v6106)
  t175 = (v6099 >> (zext<64>(extract<7:0>(v6088)) & 0x3f))
  t176 = (v6109 ^ v6082)
  t177 = (v6116 * v6071)
  t178 = (v6123 ^ v5911)
  t179 = concat(0x0, ((v6149 == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v6082), 0xea)
  t181 = concat(extract<63:8>(v6082), 0xeb)
  t182 = (v6240 - v5786)
  t183 = (v6317 ^ v6319)
  t184 = (v6321 * v6319)
  t185 = (v6332 >> 0x3c)
  t186 = (v6341 >> 0x34)
  t187 = zext<?>(v6352)
  t188 = (v6345 >> (zext<64>(extract<7:0>(v6334)) & 0x3f))
  t189 = (v6355 ^ v6328)
  t190 = (v6368 * v6319)
  t191 = (v6375 ^ v5911)
  t192 = (v6431 + v6423)
  t193 = (v6674 & v6676)
  t194 = (v6646 & v6676)
  t195 = (v6692 >> 0x29)
  t196 = zext<?>(v6712)
  t197 = zext<?>(v6728)
  t198 = zext<?>(v6752)
  t199 = (v6753 << 0x29)
  t200 = zext<?>(v6794)
  t201 = zext<?>(v6802)
  t202 = (v6815 - v6785)
  t203 = zext<?>(v6862)
  t204 = (v6897 >> 0x18)
  t205 = zext<?>(v6906)
  t206 = zext<?>(v6909)
  t207 = concat(0x0, (((~(v6926) & ~(v6930)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (((~(v6943) & ~(v6947)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6951)
  t210 = zext<?>(v6962)
  t211 = zext<?>(v6970)
  t212 = zext<?>(v6979)
  t213 = zext<?>(v6988)
  t214 = (v6980 << 0x18)
  t215 = (v6635 >> 0x30)
  t216 = zext<?>(v7037)
  t217 = concat(0x0, (((~(v7054) & ~(v7058)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7079)
  t219 = concat(0x0, ((v7100 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7104)
  t221 = zext<?>(v7112)
  t222 = concat(0x0, (((~(v7129) & ~(v7133)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v7178)
  t224 = zext<?>(v7187)
  t225 = concat(0x0, ((v7208 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v7212)
  t227 = zext<?>(v7220)
  t228 = zext<?>(v7228)
  t229 = zext<?>(v7237)
  t230 = zext<?>(v7246)
  t231 = zext<?>(v7255)
  t232 = (v7003 & v7264)
  t233 = (v7256 << 0x30)
  t234 = (v7266 - v6785)
  t235 = (v7290 + v7273)
  t236 = -(v7369)
  t237 = (v7403 - v7387)
  t238 = (v7592 - v7590)
  t239 = (v7602 + v7594)
  t240 = (v7727 + v5685)
  t241 = (v7765 - v7743)
  t242 = (v7785 + v7783)
  t243 = (v8160 * v8158)
  t244 = (v8166 >> 0x20)
  t245 = (v8175 >> 0x3c)
  t246 = (v8168 >> (zext<64>(extract<7:0>(v8177)) & 0x3f))
  t247 = (v8184 ^ v8162)
  t248 = (v8193 * v8158)
  t249 = (v8200 ^ v8154)
  t250 = (v8225 * v8204)
  t251 = -(v8227)
  t252 = (v8243 * v8204)
  t253 = (v8249 ^ v8154)
  t254 = (v8251 ^ v8245)
  t255 = (v8265 * v8204)
  t256 = (v8271 - v8267)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2403)
  t321 = extract<55:48>(v2403)
  t322 = extract<47:40>(v2403)
  t323 = extract<39:32>(v2403)
  t324 = extract<31:24>(v2403)
  t325 = extract<23:16>(v2403)
  t326 = extract<15:8>(v2403)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = extract<31:0>(v2807)
  t342 = (v2902 & 0xffffff)
  t343 = extract<31:0>(v2950)
  t344 = -(v2907)
  t345 = (v3000 + extract<31:0>(v3024))
  t346 = (v3043 & 0xffffff)
  t347 = -(v3086)
  t348 = (extract<31:0>(v2950) + extract<31:0>(v3024))
  t349 = (v3151 & 0xffffff)
  t350 = (extract<31:0>(v3174) & extract<31:0>(v3024))
  t351 = (v3176 | extract<31:0>(v3149))
  t352 = extract<31:0>(v3104)
  t353 = (v3267 + v3184)
  t354 = extract<63:56>(v3316)
  t355 = extract<55:48>(v3316)
  t356 = extract<47:40>(v3316)
  t357 = extract<39:32>(v3316)
  t358 = extract<31:24>(v3316)
  t359 = extract<23:16>(v3316)
  t360 = extract<15:8>(v3316)
  t361 = (extract<31:0>(v3596) + zext<?>(v3605))
  t362 = extract<63:56>(v3650)
  t363 = extract<55:48>(v3650)
  t364 = extract<47:40>(v3650)
  t365 = extract<39:32>(v3650)
  t366 = extract<31:24>(v3650)
  t367 = extract<23:16>(v3650)
  t368 = extract<15:8>(v3650)
  t369 = extract<63:56>(v3720)
  t370 = extract<55:48>(v3720)
  t371 = extract<47:40>(v3720)
  t372 = extract<39:32>(v3720)
  t373 = extract<31:24>(v3720)
  t374 = extract<23:16>(v3720)
  t375 = extract<15:8>(v3720)
  t376 = extract<63:56>(v3733)
  t377 = extract<55:48>(v3733)
  t378 = extract<47:40>(v3733)
  t379 = extract<39:32>(v3733)
  t380 = extract<31:24>(v3733)
  t381 = extract<23:16>(v3733)
  t382 = extract<15:8>(v3733)
  t383 = extract<63:56>(v3746)
  t384 = extract<55:48>(v3746)
  t385 = extract<47:40>(v3746)
  t386 = extract<39:32>(v3746)
  t387 = extract<31:24>(v3746)
  t388 = extract<23:16>(v3746)
  t389 = extract<15:8>(v3746)
  t390 = extract<63:56>(v3761)
  t391 = extract<55:48>(v3761)
  t392 = extract<47:40>(v3761)
  t393 = extract<39:32>(v3761)
  t394 = extract<31:24>(v3761)
  t395 = extract<23:16>(v3761)
  t396 = extract<15:8>(v3761)
  t397 = extract<63:56>(v3774)
  t398 = extract<55:48>(v3774)
  t399 = extract<47:40>(v3774)
  t400 = extract<39:32>(v3774)
  t401 = extract<31:24>(v3774)
  t402 = extract<23:16>(v3774)
  t403 = extract<15:8>(v3774)
  t404 = extract<63:56>(v3787)
  t405 = extract<55:48>(v3787)
  t406 = extract<47:40>(v3787)
  t407 = extract<39:32>(v3787)
  t408 = extract<31:24>(v3787)
  t409 = extract<23:16>(v3787)
  t410 = extract<15:8>(v3787)
  t411 = extract<63:56>(v3800)
  t412 = extract<55:48>(v3800)
  t413 = extract<47:40>(v3800)
  t414 = extract<39:32>(v3800)
  t415 = extract<31:24>(v3800)
  t416 = extract<23:16>(v3800)
  t417 = extract<15:8>(v3800)
  t418 = extract<31:0>(v4726)
  t419 = extract<31:0>(v4817)
  t420 = extract<31:0>(v4889)
  t421 = extract<63:56>(v2807)
  t422 = extract<55:48>(v2807)
  t423 = extract<47:40>(v2807)
  t424 = extract<39:32>(v2807)
  t425 = extract<31:24>(v2807)
  t426 = extract<23:16>(v2807)
  t427 = extract<15:8>(v2807)
  t428 = extract<31:0>(v5021)
  t429 = (v5067 - v5074)
  t430 = extract<31:0>(v5112)
  t431 = extract<63:56>(v5171)
  t432 = extract<55:48>(v5171)
  t433 = extract<47:40>(v5171)
  t434 = extract<39:32>(v5171)
  t435 = extract<31:24>(v5171)
  t436 = extract<23:16>(v5171)
  t437 = extract<15:8>(v5171)
  t438 = extract<31:0>(v5242)
  t439 = extract<31:0>(v5314)
  t440 = extract<31:0>(v5390)
  t441 = extract<31:0>(v5535)
  t442 = (v5581 - v5588)
  t443 = extract<31:0>(v5626)
  t444 = extract<63:56>(v5685)
  t445 = extract<55:48>(v5685)
  t446 = extract<47:40>(v5685)
  t447 = extract<39:32>(v5685)
  t448 = extract<31:24>(v5685)
  t449 = extract<23:16>(v5685)
  t450 = extract<15:8>(v5685)
  t451 = extract<31:0>(v5803)
  t452 = extract<31:0>(v5883)
  t453 = extract<31:0>(v5950)
  t454 = extract<31:0>(v6088)
  t455 = (v6134 - v6141)
  t456 = extract<63:56>(v6298)
  t457 = extract<55:48>(v6298)
  t458 = extract<47:40>(v6298)
  t459 = extract<39:32>(v6298)
  t460 = extract<31:24>(v6298)
  t461 = extract<23:16>(v6298)
  t462 = extract<15:8>(v6298)
  t463 = extract<31:0>(v6334)
  t464 = extract<63:56>(v6379)
  t465 = extract<55:48>(v6379)
  t466 = extract<47:40>(v6379)
  t467 = extract<39:32>(v6379)
  t468 = extract<31:24>(v6379)
  t469 = extract<23:16>(v6379)
  t470 = extract<15:8>(v6379)
  t471 = extract<31:0>(v6694)
  t472 = (v6685 - v6678)
  t473 = (extract<31:0>(v6694) + zext<?>(v6722))
  t474 = (v6728 - (v6712 + zext<?>(v6746)))
  t475 = extract<31:0>(v6635)
  t476 = extract<63:56>(v6817)
  t477 = extract<55:48>(v6817)
  t478 = extract<47:40>(v6817)
  t479 = extract<39:32>(v6817)
  t480 = extract<31:24>(v6817)
  t481 = extract<23:16>(v6817)
  t482 = extract<15:8>(v6817)
  t483 = (v6802 & 0xffffff)
  t484 = extract<31:0>(v6899)
  t485 = -(v6862)
  t486 = (v6906 + extract<31:0>(v6932))
  t487 = (v6951 & 0xffffff)
  t488 = (v6951 - v6909)
  t489 = (v6970 - extract<31:0>(v6949))
  t490 = (0xffffff & v6979)
  t491 = extract<63:56>(v7017)
  t492 = extract<55:48>(v7017)
  t493 = extract<47:40>(v7017)
  t494 = extract<39:32>(v7017)
  t495 = extract<31:24>(v7017)
  t496 = extract<23:16>(v7017)
  t497 = extract<15:8>(v7017)
  t498 = extract<31:0>(v7017)
  t499 = -(v6962)
  t500 = (extract<31:0>(v6899) + extract<31:0>(v6932))
  t501 = (v7079 & 0xffffff)
  t502 = (extract<31:0>(v7102) & extract<31:0>(v6932))
  t503 = (v7104 | extract<31:0>(v7060))
  t504 = (v6988 - v6962)
  t505 = extract<63:56>(v7163)
  t506 = extract<55:48>(v7163)
  t507 = extract<47:40>(v7163)
  t508 = extract<39:32>(v7163)
  t509 = extract<31:24>(v7163)
  t510 = extract<23:16>(v7163)
  t511 = extract<15:8>(v7163)
  t512 = (v6909 + extract<31:0>(v6949))
  t513 = -(v7178)
  t514 = (v7187 & 0xffffff)
  t515 = (extract<31:0>(v7210) & extract<31:0>(v6949))
  t516 = (v7212 | extract<31:0>(v7176))
  t517 = (v7220 + v7037)
  t518 = (v7237 + v7112)
  t519 = (v7246 - v7228)
  t520 = extract<63:56>(v7348)
  t521 = extract<55:48>(v7348)
  t522 = extract<47:40>(v7348)
  t523 = extract<39:32>(v7348)
  t524 = extract<31:24>(v7348)
  t525 = extract<23:16>(v7348)
  t526 = extract<15:8>(v7348)
  t527 = extract<63:56>(v7437)
  t528 = extract<55:48>(v7437)
  t529 = extract<47:40>(v7437)
  t530 = extract<39:32>(v7437)
  t531 = extract<31:24>(v7437)
  t532 = extract<23:16>(v7437)
  t533 = extract<15:8>(v7437)
  t534 = extract<63:56>(v7536)
  t535 = extract<55:48>(v7536)
  t536 = extract<47:40>(v7536)
  t537 = extract<39:32>(v7536)
  t538 = extract<31:24>(v7536)
  t539 = extract<23:16>(v7536)
  t540 = extract<15:8>(v7536)
  t541 = extract<63:56>(v8032)
  t542 = extract<55:48>(v8032)
  t543 = extract<47:40>(v8032)
  t544 = extract<39:32>(v8032)
  t545 = extract<31:24>(v8032)
  t546 = extract<23:16>(v8032)
  t547 = extract<15:8>(v8032)
  t548 = extract<63:56>(v8040)
  t549 = extract<55:48>(v8040)
  t550 = extract<47:40>(v8040)
  t551 = extract<39:32>(v8040)
  t552 = extract<31:24>(v8040)
  t553 = extract<23:16>(v8040)
  t554 = extract<15:8>(v8040)
  t555 = extract<63:56>(v8072)
  t556 = extract<55:48>(v8072)
  t557 = extract<47:40>(v8072)
  t558 = extract<39:32>(v8072)
  t559 = extract<31:24>(v8072)
  t560 = extract<23:16>(v8072)
  t561 = extract<15:8>(v8072)
  t562 = extract<63:56>(v8070)
  t563 = extract<55:48>(v8070)
  t564 = extract<47:40>(v8070)
  t565 = extract<39:32>(v8070)
  t566 = extract<31:24>(v8070)
  t567 = extract<23:16>(v8070)
  t568 = extract<15:8>(v8070)
  t569 = extract<7:0>(v8218)
  t570 = (0x2 * extract<7:0>(v8218))
  t571 = (0x3 * extract<7:0>(v8218))
  t572 = (0x4 * extract<7:0>(v8218))
  t573 = (0x5 * extract<7:0>(v8218))
  t574 = (0x6 * extract<7:0>(v8218))
  t575 = (0x7 * extract<7:0>(v8218))
  t576 = (0x8 * extract<7:0>(v8218))
  t577 = (0x9 * extract<7:0>(v8218))
  t578 = (0xa * extract<7:0>(v8218))
  t579 = (0xb * extract<7:0>(v8218))
  t580 = (0xc * extract<7:0>(v8218))
  t581 = (0xd * extract<7:0>(v8218))
  t582 = (0xe * extract<7:0>(v8218))
  t583 = (0xf * extract<7:0>(v8218))
  t584 = (0x10 * extract<7:0>(v8218))
  t585 = (0x11 * extract<7:0>(v8218))
  t586 = (0x12 * extract<7:0>(v8218))
  t587 = (0x13 * extract<7:0>(v8218))
  t588 = (0x14 * extract<7:0>(v8218))
  t589 = (0x15 * extract<7:0>(v8218))
  t590 = (0x16 * extract<7:0>(v8218))
  t591 = (0x17 * extract<7:0>(v8218))
  t592 = (0x18 * extract<7:0>(v8218))
  t593 = (0x19 * extract<7:0>(v8218))
  t594 = (0x1a * extract<7:0>(v8218))
  t595 = (0x1b * extract<7:0>(v8218))
  t596 = (0x1c * extract<7:0>(v8218))
  t597 = (0x1d * extract<7:0>(v8218))
  t598 = (0x1e * extract<7:0>(v8218))
  t599 = (0x1f * extract<7:0>(v8218))
  t600 = (0x20 * extract<7:0>(v8218))
  t601 = (0x21 * extract<7:0>(v8218))
  t602 = (0x22 * extract<7:0>(v8218))
  t603 = (0x23 * extract<7:0>(v8218))
  t604 = (0x24 * extract<7:0>(v8218))
  t605 = (0x25 * extract<7:0>(v8218))
  t606 = (0x26 * extract<7:0>(v8218))
  t607 = (0x27 * extract<7:0>(v8218))
  t608 = (0x28 * extract<7:0>(v8218))
  t609 = (0x29 * extract<7:0>(v8218))
  t610 = (0x2a * extract<7:0>(v8218))
  t611 = (0x2b * extract<7:0>(v8218))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14194cbfa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14219cb7a: mov rbp, rsp
    rbp = v2770;

    // 0x14219cb88: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14219cb90: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14219cb98: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x14219cbaa: mov rax, rdi
    rax = v2803;

    // 0x14219cbb0: and rdx, rcx
    rdx = t1;

    // 0x14219cbb7: mov rsi, rdi
    rsi = v2803;

    // 0x14219cbc8: mov rax, rcx
    rax = v2805;

    // 0x14219cbcb: shr rax, 0x27
    rax = t2;

    // 0x14219cbd8: add rax, rdx
    rax = v2827;

    // 0x14219cbe7: lea edi, [rax + r13]
    rdi = t3;

    // 0x14219cbeb: mov r9d, edi
    r9 = t3;

    // 0x14219cbee: and r9d, r15d
    r9 = t4;

    // 0x14219cbf8: sub edi, edx
    rdi = t3;

    // 0x14219cbfa: and edi, r15d
    rdi = t5;

    // 0x14219cbfd: mov rsi, r13
    rsi = v2807;

    // 0x14219cc00: shr rsi, 0x18
    rsi = t6;

    // 0x14219cc04: mov r8, rax
    r8 = v2883;

    // 0x14219cc0b: mov r10, r13
    r10 = v2807;

    // 0x14219cc0e: shr r10, 0x17
    r10 = t7;

    // 0x14219cc12: mov rdx, rax
    rdx = v2883;

    // 0x14219cc22: add r8d, esi
    r8 = t8;

    // 0x14219cc2a: seta bl
    rbx = t9;

    // 0x14219cc37: add r8d, ebx
    r8 = t10;

    // 0x14219cc3a: mov r10d, r8d
    r10 = t10;

    // 0x14219cc3d: sub r8d, edx
    r8 = t10;

    // 0x14219cc40: sub r8d, r14d
    r8 = t10;

    // 0x14219cc43: mov r9d, r8d
    r9 = t10;

    // 0x14219cc46: shl r8, 0x18
    r8 = t11;

    // 0x14219cc4a: or rdi, r8
    rdi = t12;

    // 0x14219cc4d: and r10d, r15d
    r10 = t13;

    // 0x14219cc50: and r9d, r15d
    r9 = t14;

    // 0x14219cc53: mov r12, r13
    r12 = v2807;

    // 0x14219cc56: shr r12, 0x30
    r12 = t15;

    // 0x14219cc5a: mov r8, rax
    r8 = v2883;

    // 0x14219cc6e: seta r15b
    r15 = t16;

    // 0x14219cc72: add esi, ebx
    rsi = t17;

    // 0x14219cc7d: sete r11b
    r11 = t18;

    // 0x14219cc81: and r11d, ebx
    r11 = t19;

    // 0x14219cc84: or r11d, r15d
    r11 = t20;

    // 0x14219cca3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x14219cca7: mov r10, qword ptr [rdx + 0x198]
    r10 = v2731;

    // 0x14219ccb2: add r8d, r12d
    r8 = t21;

    // 0x14219ccb5: add r8d, r11d
    r8 = t22;

    // 0x14219ccb8: sub r8d, ebx
    r8 = t22;

    // 0x14219ccbb: shl r8, 0x30
    r8 = t23;

    // 0x14219ccc9: and rdi, rax
    rdi = t24;

    // 0x14219cccc: or rdi, r8
    rdi = t25;

    // 0x14219cccf: mov rdx, rdi
    rdx = v3309;

    // 0x14219cd0f: mov rdi, rsi
    rdi = v3335;

    // 0x14219cd19: mov r8, rsi
    r8 = v3381;

    // 0x14219cd1c: sub r8, rdx
    r8 = t26;

    // 0x14219cd1f: mov rbx, rdx
    rbx = v3316;

    // 0x14219cd2c: imul r8, rax
    r8 = v3385;

    // 0x14219cd3a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2803;

    // 0x14219cd41: mov rdx, r11
    rdx = v3414;

    // 0x14219cd47: and rax, rcx
    rax = t27;

    // 0x14219cd4a: mov r9, r11
    r9 = v3414;

    // 0x14219cd55: shr rcx, 0x25
    rcx = t28;

    // 0x14219cd5d: add rcx, r9
    rcx = v3441;

    // 0x14219cd63: mov r9, rcx
    r9 = v3456;

    // 0x14219cd6e: add rcx, rax
    rcx = v3464;

    // 0x14219cd74: mov r11, rcx
    r11 = v3485;

    // 0x14219cd7a: add r11, r11
    r11 = v3503;

    // 0x14219cd7d: lea rax, [rcx + r13]
    rax = v2807;

    // 0x14219cd81: mov rdx, rax
    rdx = v3518;

    // 0x14219cd84: sub rax, r11
    rax = v3518;

    // 0x14219cd8b: mov r14, rcx
    r14 = v3485;

    // 0x14219cd95: mov r9, r13
    r9 = v2807;

    // 0x14219cd98: shr r9, 0x28
    r9 = t29;

    // 0x14219cd9c: mov r11, rcx
    r11 = v3485;

    // 0x14219cdb3: and rdx, r15
    rdx = t30;

    // 0x14219cdb6: mov r9, r13
    r9 = v2807;

    // 0x14219cdb9: shr r9, 0x29
    r9 = t31;

    // 0x14219cdc0: adc r14d, r9d
    r14 = t32;

    // 0x14219cdc3: and rax, r15
    rax = t33;

    // 0x14219cdc9: sbb r14d, ecx
    r14 = t32;

    // 0x14219cdcc: shl r14, 0x29
    r14 = t34;

    // 0x14219cdd0: or r14, rax
    r14 = t35;

    // 0x14219cde7: mov r9, qword ptr [rbp - 0x50]
    r9 = v2673;

    // 0x14219cdeb: mov rax, qword ptr [r9 + 0xa8]
    rax = v2315;

    // 0x14219cdf5: sub rcx, r14
    rcx = t36;

    // 0x14219ce02: add rdx, rcx
    rdx = t37;

    // 0x14219ce05: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x14219ce0f: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x14219ce17: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x14219ce1f: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x14219ce27: mov r11, qword ptr [r9 + 0xc0]
    r11 = v2390;

    // 0x14219ce2e: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x14219ce39: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x14219ce47: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x14219ce52: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x14219ce6f: mov rcx, rsi
    rcx = v3381;

    // 0x14219ce72: sub rcx, r14
    rcx = t38;

    // 0x14219ce75: sub rcx, rdx
    rcx = v3832;

    // 0x14219ce78: add rdx, r14
    rdx = v3650;

    // 0x14219ceb1: mov rcx, rsi
    rcx = v3381;

    // 0x14219ceb7: mov r8, rcx
    r8 = v3904;

    // 0x14219cebd: sub r8, rdx
    r8 = v3914;

    // 0x14219ced0: add r14, rdx
    r14 = v3940;

    // 0x14219ced7: mov r15, rdi
    r15 = v3379;

    // 0x14219ceda: add r14, r9
    r14 = v3948;

    // 0x14219cefb: mov rdi, r10
    rdi = v3250;

    // 0x14219cf15: sub rcx, r8
    rcx = v4023;

    // 0x14219cf2f: add r9, r8
    r9 = v4049;

    // 0x14219cf3a: add r9, rdx
    r9 = v4068;

    // 0x14219cf72: sub rsi, rdx
    rsi = v4150;

    // 0x14219cf88: add r8, rdx
    r8 = v4184;

    // 0x14219cf8f: add r8, rcx
    r8 = v4192;

    // 0x14219cfd7: add rcx, rdx
    rcx = v4269;

    // 0x14219cfeb: mov r9, rbx
    r9 = v3860;

    // 0x14219cfee: xor r9, rsi
    r9 = v4300;

    // 0x14219cff5: mov rdx, r9
    rdx = v4311;

    // 0x14219d002: mov r8, r9
    r8 = v4311;

    // 0x14219d020: mov r9, rbx
    r9 = v3860;

    // 0x14219d023: mov r15, rbx
    r15 = v3860;

    // 0x14219d026: xor r9, rsi
    r9 = v4372;

    // 0x14219d02d: mov rdx, r9
    rdx = v4385;

    // 0x14219d034: mov r11, r9
    r11 = v4385;

    // 0x14219d044: mov r14, r11
    r14 = v4418;

    // 0x14219d051: xor rbx, r11
    rbx = v4427;

    // 0x14219d058: mov rdx, rbx
    rdx = v4436;

    // 0x14219d05f: mov r9, rbx
    r9 = v4436;

    // 0x14219d084: mov r11, r15
    r11 = v4376;

    // 0x14219d08e: xor r11, rsi
    r11 = v4491;

    // 0x14219d095: mov rdx, r11
    rdx = v4513;

    // 0x14219d09c: mov rbx, r11
    rbx = v4513;

    // 0x14219d0f6: mov r11, r15
    r11 = v4376;

    // 0x14219d0f9: xor r11, r9
    r11 = v4626;

    // 0x14219d100: mov rdx, r11
    rdx = v4637;

    // 0x14219d107: mov r14, r11
    r14 = v4637;

    // 0x14219d130: mov r10, rcx
    r10 = v4705;

    // 0x14219d13d: mov r11, r13
    r11 = v2807;

    // 0x14219d140: xor r11, r9
    r11 = t39;

    // 0x14219d143: imul r11, r9
    r11 = t40;

    // 0x14219d147: mov rdx, r11
    rdx = v4720;

    // 0x14219d14a: shr rdx, 0x3c
    rdx = t41;

    // 0x14219d154: mov r8, r11
    r8 = v4720;

    // 0x14219d159: shr r8, cl
    r8 = t42;

    // 0x14219d15c: mov ecx, edx
    rcx = t43;

    // 0x14219d15e: shr r8, cl
    r8 = t44;

    // 0x14219d168: xor r8, r11
    r8 = t45;

    // 0x14219d16b: imul r8, r9
    r8 = t46;

    // 0x14219d179: mov r11, r13
    r11 = v2807;

    // 0x14219d17c: xor r11, r9
    r11 = t47;

    // 0x14219d17f: imul r11, r9
    r11 = t48;

    // 0x14219d183: mov rdx, r11
    rdx = v4811;

    // 0x14219d186: shr rdx, 0x3c
    rdx = t49;

    // 0x14219d18a: mov rbx, r11
    rbx = v4811;

    // 0x14219d18f: shr rbx, cl
    rbx = t50;

    // 0x14219d192: mov ecx, edx
    rcx = t51;

    // 0x14219d194: shr rbx, cl
    rbx = t52;

    // 0x14219d197: xor rbx, r11
    rbx = t53;

    // 0x14219d19a: imul rbx, r9
    rbx = t54;

    // 0x14219d19e: xor rbx, r8
    rbx = t55;

    // 0x14219d1ab: xor r11, rbx
    r11 = t56;

    // 0x14219d1b8: mov rbx, r13
    rbx = v2807;

    // 0x14219d1bb: xor rbx, r9
    rbx = t57;

    // 0x14219d1be: imul rbx, r9
    rbx = t58;

    // 0x14219d1c2: mov rdx, rbx
    rdx = v4883;

    // 0x14219d1c5: shr rdx, 0x3c
    rdx = t59;

    // 0x14219d1c9: mov r14, rbx
    r14 = v4883;

    // 0x14219d1ce: shr r14, cl
    r14 = t60;

    // 0x14219d1d1: mov ecx, edx
    rcx = t61;

    // 0x14219d1d3: shr r14, cl
    r14 = t62;

    // 0x14219d1d6: xor r14, rbx
    r14 = t63;

    // 0x14219d1d9: imul r14, r9
    r14 = t64;

    // 0x14219d1dd: xor r14, r8
    r14 = t65;

    // 0x14219d1ea: xor rcx, r14
    rcx = t66;

    // 0x14219d201: sub r9, rsi
    r9 = v4957;

    // 0x14219d212: or rcx, r11
    rcx = t67;

    // 0x14219d215: sete bl
    rbx = t68;

    // 0x14219d222: mov r14, r13
    r14 = v2807;

    // 0x14219d22c: xor r14, r11
    r14 = t69;

    // 0x14219d22f: imul r14, r11
    r14 = t70;

    // 0x14219d233: mov rdx, r14
    rdx = v5015;

    // 0x14219d236: shr rdx, 0x3c
    rdx = t71;

    // 0x14219d23a: mov r15, r14
    r15 = v5015;

    // 0x14219d23f: shr r15, cl
    r15 = t72;

    // 0x14219d242: mov ecx, edx
    rcx = t73;

    // 0x14219d244: shr r15, cl
    r15 = t74;

    // 0x14219d247: and bl, r12b
    rbx = t75;

    // 0x14219d24a: xor r15, r14
    r15 = t76;

    // 0x14219d24d: imul r15, r11
    r15 = t77;

    // 0x14219d251: xor r15, r8
    r15 = t78;

    // 0x14219d263: sete dl
    rdx = t79;

    // 0x14219d266: mov r14, rdx
    r14 = v5091;

    // 0x14219d273: mov r11, r13
    r11 = v2807;

    // 0x14219d276: xor r11, r10
    r11 = t80;

    // 0x14219d279: imul r11, r10
    r11 = t81;

    // 0x14219d27d: mov rdx, r11
    rdx = v5106;

    // 0x14219d280: shr rdx, 0x3c
    rdx = t82;

    // 0x14219d284: mov r15, r11
    r15 = v5106;

    // 0x14219d289: shr r15, cl
    r15 = t83;

    // 0x14219d28c: mov ecx, edx
    rcx = t84;

    // 0x14219d28e: shr r15, cl
    r15 = t85;

    // 0x14219d29e: xor r15, r11
    r15 = t86;

    // 0x14219d2a1: imul r15, r10
    r15 = t87;

    // 0x14219d2a5: xor r15, r8
    r15 = t88;

    // 0x14219d2af: add r9, rsi
    r9 = v4944;

    // 0x14219d2b2: mov rax, r15
    rax = v5171;

    // 0x14219d2b5: sub rax, r9
    rax = v5197;

    // 0x14219d2c2: add rcx, rax
    rcx = t89;

    // 0x14219d2c9: mov r8, rcx
    r8 = v5217;

    // 0x14219d2d6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3720;

    // 0x14219d2da: mov rbx, rsi
    rbx = v5225;

    // 0x14219d2dd: xor rbx, r11
    rbx = t90;

    // 0x14219d2e0: imul rbx, r11
    rbx = t91;

    // 0x14219d2e4: mov rdx, rbx
    rdx = v5236;

    // 0x14219d2e7: shr rdx, 0x3c
    rdx = t92;

    // 0x14219d2f1: mov r10, rbx
    r10 = v5236;

    // 0x14219d2f6: shr r10, cl
    r10 = t93;

    // 0x14219d2f9: mov ecx, edx
    rcx = t94;

    // 0x14219d2fb: shr r10, cl
    r10 = t95;

    // 0x14219d2fe: add r8, r9
    r8 = v5189;

    // 0x14219d301: mov r15, r8
    r15 = v5287;

    // 0x14219d30e: mov r14, rsi
    r14 = v5225;

    // 0x14219d311: xor r14, r9
    r14 = t96;

    // 0x14219d314: imul r14, r9
    r14 = t97;

    // 0x14219d318: mov rdx, r14
    rdx = v5308;

    // 0x14219d31b: shr rdx, 0x3c
    rdx = t98;

    // 0x14219d31f: mov r8, r14
    r8 = v5308;

    // 0x14219d324: shr r8, cl
    r8 = t99;

    // 0x14219d327: mov ecx, edx
    rcx = t100;

    // 0x14219d329: shr r8, cl
    r8 = t101;

    // 0x14219d32c: xor r10, rbx
    r10 = t102;

    // 0x14219d32f: imul r10, r11
    r10 = t103;

    // 0x14219d333: xor r8, r14
    r8 = t104;

    // 0x14219d336: imul r8, r9
    r8 = t105;

    // 0x14219d33a: xor r10, r8
    r10 = t106;

    // 0x14219d347: mov r14, rsi
    r14 = v5225;

    // 0x14219d34a: mov r11, rsi
    r11 = v5225;

    // 0x14219d34d: xor r11, r9
    r11 = t107;

    // 0x14219d350: imul r11, r9
    r11 = t108;

    // 0x14219d354: mov rdx, r11
    rdx = v5384;

    // 0x14219d357: shr rdx, 0x3c
    rdx = t109;

    // 0x14219d35b: mov rbx, r11
    rbx = v5384;

    // 0x14219d360: shr rbx, cl
    rbx = t110;

    // 0x14219d363: mov ecx, edx
    rcx = t111;

    // 0x14219d365: shr rbx, cl
    rbx = t112;

    // 0x14219d372: xor rcx, r10
    rcx = t113;

    // 0x14219d375: xor rbx, r11
    rbx = t114;

    // 0x14219d378: imul rbx, r9
    rbx = t115;

    // 0x14219d37c: xor rbx, r8
    rbx = t116;

    // 0x14219d389: xor rdx, rbx
    rdx = t117;

    // 0x14219d396: mov r12, rdi
    r12 = v3999;

    // 0x14219d399: mov rdi, qword ptr [rbp - 8]
    rdi = v3960;

    // 0x14219d3aa: sub r9, r15
    r9 = v5480;

    // 0x14219d3b8: mov r13, r9
    r13 = v5503;

    // 0x14219d3bb: or rdx, rcx
    rdx = t118;

    // 0x14219d3be: sete bl
    rbx = t119;

    // 0x14219d3cb: mov r10, r14
    r10 = v5373;

    // 0x14219d3ce: xor r10, r9
    r10 = t120;

    // 0x14219d3d1: imul r10, r9
    r10 = t121;

    // 0x14219d3d5: mov rdx, r10
    rdx = v5529;

    // 0x14219d3d8: shr rdx, 0x3c
    rdx = t122;

    // 0x14219d3dc: mov r11, r10
    r11 = v5529;

    // 0x14219d3e1: shr r11, cl
    r11 = t123;

    // 0x14219d3e4: mov ecx, edx
    rcx = t124;

    // 0x14219d3e6: shr r11, cl
    r11 = t125;

    // 0x14219d3ec: xor r11, r10
    r11 = t126;

    // 0x14219d3ef: imul r11, r9
    r11 = t127;

    // 0x14219d3f3: xor r11, r8
    r11 = t128;

    // 0x14219d405: sete dl
    rdx = t129;

    // 0x14219d408: mov rsi, rdx
    rsi = v5605;

    // 0x14219d415: mov r9, r14
    r9 = v5373;

    // 0x14219d418: xor r9, rdi
    r9 = t130;

    // 0x14219d41b: imul r9, rdi
    r9 = t131;

    // 0x14219d41f: mov rdx, r9
    rdx = v5620;

    // 0x14219d422: shr rdx, 0x3c
    rdx = t132;

    // 0x14219d426: mov r10, r9
    r10 = v5620;

    // 0x14219d42b: shr r10, cl
    r10 = t133;

    // 0x14219d42e: mov ecx, edx
    rcx = t134;

    // 0x14219d430: shr r10, cl
    r10 = t135;

    // 0x14219d43c: xor r10, r9
    r10 = t136;

    // 0x14219d43f: imul r10, rdi
    r10 = t137;

    // 0x14219d443: xor r10, r8
    r10 = t138;

    // 0x14219d44d: mov rax, r10
    rax = v5685;

    // 0x14219d450: sub rax, r15
    rax = v5703;

    // 0x14219d45a: sub rax, r13
    rax = v5705;

    // 0x14219d45d: mov rdi, r13
    rdi = v5507;

    // 0x14219d46e: add rcx, rax
    rcx = t139;

    // 0x14219d475: mov r9, rcx
    r9 = v5755;

    // 0x14219d496: mov r13, qword ptr [rbp - 0x30]
    r13 = v3746;

    // 0x14219d49a: mov r11, r13
    r11 = v5786;

    // 0x14219d49d: xor r11, r8
    r11 = t140;

    // 0x14219d4a0: imul r11, r8
    r11 = t141;

    // 0x14219d4a4: mov rdx, r11
    rdx = v5797;

    // 0x14219d4a7: shr rdx, 0x3c
    rdx = t142;

    // 0x14219d4ba: mov r10, r11
    r10 = v5797;

    // 0x14219d4bf: shr r10, cl
    r10 = t143;

    // 0x14219d4c2: mov ecx, edx
    rcx = t144;

    // 0x14219d4c4: shr r10, cl
    r10 = t145;

    // 0x14219d4c7: xor r10, r11
    r10 = t146;

    // 0x14219d4d4: mov r14, r13
    r14 = v5786;

    // 0x14219d4d7: xor r14, rbx
    r14 = t147;

    // 0x14219d4da: imul r14, rbx
    r14 = t148;

    // 0x14219d4de: mov rdx, r14
    rdx = v5877;

    // 0x14219d4e1: shr rdx, 0x3c
    rdx = t149;

    // 0x14219d4e5: mov r11, r14
    r11 = v5877;

    // 0x14219d4ea: shr r11, cl
    r11 = t150;

    // 0x14219d4ed: mov ecx, edx
    rcx = t151;

    // 0x14219d4ef: shr r11, cl
    r11 = t152;

    // 0x14219d4f2: imul r10, r8
    r10 = t153;

    // 0x14219d4f6: xor r11, r14
    r11 = t154;

    // 0x14219d4f9: imul r11, rbx
    r11 = t155;

    // 0x14219d4fd: xor r11, r10
    r11 = t156;

    // 0x14219d50a: mov rbx, r13
    rbx = v5786;

    // 0x14219d50d: xor rbx, r8
    rbx = t157;

    // 0x14219d510: imul rbx, r8
    rbx = t158;

    // 0x14219d514: mov rdx, rbx
    rdx = v5944;

    // 0x14219d517: shr rdx, 0x3c
    rdx = t159;

    // 0x14219d51b: mov r14, rbx
    r14 = v5944;

    // 0x14219d520: shr r14, cl
    r14 = t160;

    // 0x14219d523: mov ecx, edx
    rcx = t161;

    // 0x14219d525: shr r14, cl
    r14 = t162;

    // 0x14219d532: xor rcx, r11
    rcx = t163;

    // 0x14219d535: xor r14, rbx
    r14 = t164;

    // 0x14219d538: imul r14, r8
    r14 = t165;

    // 0x14219d53c: xor r14, r10
    r14 = t166;

    // 0x14219d549: xor rdx, r14
    rdx = t167;

    // 0x14219d558: add r11, r15
    r11 = v5295;

    // 0x14219d565: sub r15, r11
    r15 = v6035;

    // 0x14219d577: or rdx, rcx
    rdx = t168;

    // 0x14219d57a: sete r8b
    r8 = t169;

    // 0x14219d588: mov rdx, r13
    rdx = v5786;

    // 0x14219d58b: xor rdx, r14
    rdx = t170;

    // 0x14219d58e: imul rdx, r14
    rdx = t171;

    // 0x14219d592: mov rax, rdx
    rax = v6082;

    // 0x14219d595: shr rax, 0x3c
    rax = t172;

    // 0x14219d599: mov r12, rdx
    r12 = v6082;

    // 0x14219d59e: shr r12, cl
    r12 = t173;

    // 0x14219d5a1: mov ecx, eax
    rcx = t174;

    // 0x14219d5a3: shr r12, cl
    r12 = t175;

    // 0x14219d5a6: xor r12, rdx
    r12 = t176;

    // 0x14219d5a9: imul r12, r14
    r12 = t177;

    // 0x14219d5b0: xor r12, r10
    r12 = t178;

    // 0x14219d5c5: sete cl
    rcx = t179;

    // 0x14219d5ce: mov dl, byte ptr [rbp - 0x28]
    rdx = t180;

    // 0x14219d5d1: or dl, byte ptr [rbp - 0x48]
    rdx = t181;

    // 0x14219d5d4: mov r12, rcx
    r12 = v6157;

    // 0x14219d5de: mov rax, rcx
    rax = v6157;

    // 0x14219d5e1: or rax, rdi
    rax = v6045;

    // 0x14219d5e8: or rax, qword ptr [rbp - 0x80]
    rax = v5490;

    // 0x14219d5f0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5142;

    // 0x14219d5f7: or rcx, qword ptr [rbp - 8]
    rcx = v5656;

    // 0x14219d5fb: or rcx, rax
    rcx = v6206;

    // 0x14219d5fe: mov rax, qword ptr [rbp - 0x58]
    rax = v3733;

    // 0x14219d602: sub rax, r13
    rax = t182;

    // 0x14219d609: mov r8, qword ptr [rbp - 0x78]
    r8 = v4771;

    // 0x14219d613: or rdx, rcx
    rdx = v6233;

    // 0x14219d61d: mov r9, rcx
    r9 = v6233;

    // 0x14219d62b: add rax, r13
    rax = v5786;

    // 0x14219d632: mov rax, r13
    rax = v5786;

    // 0x14219d63f: xor rax, rdi
    rax = t183;

    // 0x14219d642: imul rax, rdi
    rax = t184;

    // 0x14219d646: mov rdx, rax
    rdx = v6328;

    // 0x14219d649: shr rdx, 0x3c
    rdx = t185;

    // 0x14219d64d: mov r13, rax
    r13 = v6328;

    // 0x14219d652: shr r13, cl
    r13 = t186;

    // 0x14219d655: mov ecx, edx
    rcx = t187;

    // 0x14219d657: shr r13, cl
    r13 = t188;

    // 0x14219d664: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3962;

    // 0x14219d66c: xor r13, rax
    r13 = t189;

    // 0x14219d66f: imul r13, rdi
    r13 = t190;

    // 0x14219d673: xor r13, r10
    r13 = t191;

    // 0x14219d67a: mov rax, r13
    rax = v6379;

    // 0x14219d67d: sub rax, qword ptr [rbp - 0xa8]
    rax = v6397;

    // 0x14219d684: sub rax, qword ptr [rbp - 0x18]
    rax = v6399;

    // 0x14219d688: sub rax, qword ptr [rbp - 0x20]
    rax = v6407;

    // 0x14219d68c: sub rax, r15
    rax = v6415;

    // 0x14219d699: add rcx, rax
    rcx = t192;

    // 0x14219d69c: add r11, qword ptr [rbp - 0x98]
    r11 = v3707;

    // 0x14219d6a3: add r11, r15
    r11 = v6441;

    // 0x14219d6b7: add rax, rcx
    rax = v6459;

    // 0x14219d6be: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5469;

    // 0x14219d6c7: mov rax, rdx
    rax = v6366;

    // 0x14219d6cd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3720;

    // 0x14219d6d1: sub rcx, rax
    rcx = v6510;

    // 0x14219d6d4: mov rsi, r8
    rsi = v6252;

    // 0x14219d6d7: mov r11, r8
    r11 = v6252;

    // 0x14219d6de: mov r8, rcx
    r8 = v6512;

    // 0x14219d6e9: mov rdi, rdx
    rdi = v6366;

    // 0x14219d6ef: sub rdi, rax
    rdi = v6549;

    // 0x14219d6f2: add rax, rsi
    rax = v6524;

    // 0x14219d6f5: sub rdi, rsi
    rdi = v6556;

    // 0x14219d6f8: mov rcx, r8
    rcx = v6528;

    // 0x14219d6fb: sub rcx, rsi
    rcx = v6580;

    // 0x14219d706: add rax, rdi
    rax = v6590;

    // 0x14219d709: sub rcx, rdi
    rcx = v6582;

    // 0x14219d710: add rcx, rax
    rcx = v6594;

    // 0x14219d717: mov rcx, rdx
    rcx = v6366;

    // 0x14219d71a: mov r13, qword ptr [rbp - 0x60]
    r13 = v3787;

    // 0x14219d71e: or rcx, r13
    rcx = v6635;

    // 0x14219d721: lea rax, [rdx + r13]
    rax = v6635;

    // 0x14219d725: mov rsi, rax
    rsi = v6644;

    // 0x14219d733: mov rcx, r13
    rcx = v6635;

    // 0x14219d740: and rcx, rdi
    rcx = t193;

    // 0x14219d743: and rsi, rdi
    rsi = t194;

    // 0x14219d746: mov r8, r13
    r8 = v6635;

    // 0x14219d749: shr r8, 0x29
    r8 = t195;

    // 0x14219d74d: mov r9, rdx
    r9 = v6366;

    // 0x14219d757: or ebx, r8d
    rbx = t196;

    // 0x14219d75d: adc r9d, r8d
    r9 = t197;

    // 0x14219d766: sbb r9d, ebx
    r9 = t198;

    // 0x14219d773: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4091;

    // 0x14219d77f: shl r9, 0x29
    r9 = t199;

    // 0x14219d783: or r9, rax
    r9 = v6778;

    // 0x14219d788: or eax, r13d
    rax = t200;

    // 0x14219d78b: lea r10d, [rdx + r13]
    r10 = t201;

    // 0x14219d78f: mov ecx, r10d
    rcx = t201;

    // 0x14219d795: mov rax, qword ptr [rbp - 0x68]
    rax = v3761;

    // 0x14219d799: sub rax, r9
    rax = t202;

    // 0x14219d7b1: and ecx, eax
    rcx = t203;

    // 0x14219d7b6: mov rbx, rdx
    rbx = v6366;

    // 0x14219d7c9: mov r15, r13
    r15 = v6635;

    // 0x14219d7cc: shr r15, 0x18
    r15 = t204;

    // 0x14219d7d0: lea eax, [rbx + r15]
    rax = t205;

    // 0x14219d7d4: or ebx, r15d
    rbx = t206;

    // 0x14219d7db: seta dil
    rdi = t207;

    // 0x14219d7e5: seta r14b
    r14 = t208;

    // 0x14219d7e9: add eax, edi
    rax = t209;

    // 0x14219d7eb: mov ecx, eax
    rcx = t209;

    // 0x14219d7ed: and ecx, r11d
    rcx = t210;

    // 0x14219d7f0: sub eax, ebx
    rax = t211;

    // 0x14219d7f2: sub eax, r14d
    rax = t212;

    // 0x14219d7f5: and r11d, eax
    r11 = t213;

    // 0x14219d7f8: shl rax, 0x18
    rax = t214;

    // 0x14219d7fc: or r10, rax
    r10 = v6996;

    // 0x14219d803: shr r13, 0x30
    r13 = t215;

    // 0x14219d80d: or esi, r13d
    rsi = t216;

    // 0x14219d815: seta al
    rax = t217;

    // 0x14219d822: mov r13, qword ptr [rbp - 0x100]
    r13 = v4204;

    // 0x14219d829: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4281;

    // 0x14219d834: add r15d, edi
    r15 = t218;

    // 0x14219d841: sete r8b
    r8 = t219;

    // 0x14219d845: and r8d, edi
    r8 = t220;

    // 0x14219d848: or r8d, eax
    r8 = t221;

    // 0x14219d850: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x14219d854: mov r15, qword ptr [rbp - 0x20]
    r15 = v6471;

    // 0x14219d85c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6614;

    // 0x14219d865: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6298;

    // 0x14219d86e: seta al
    rax = t222;

    // 0x14219d871: add ebx, r14d
    rbx = t223;

    // 0x14219d874: neg ebx
    rbx = t224;

    // 0x14219d87e: sete cl
    rcx = t225;

    // 0x14219d881: and ecx, r14d
    rcx = t226;

    // 0x14219d884: or ecx, eax
    rcx = t227;

    // 0x14219d886: add ecx, esi
    rcx = t228;

    // 0x14219d888: add edx, dword ptr [rbp - 0x60]
    rdx = t229;

    // 0x14219d88b: add edx, r8d
    rdx = t230;

    // 0x14219d88e: sub edx, ecx
    rdx = t231;

    // 0x14219d89a: and r10, rax
    r10 = t232;

    // 0x14219d89d: shl rdx, 0x30
    rdx = t233;

    // 0x14219d8a1: sub r10, r9
    r10 = t234;

    // 0x14219d8a4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6836;

    // 0x14219d8a8: sub r10, rcx
    r10 = v7280;

    // 0x14219d8ab: add r10, rdx
    r10 = t235;

    // 0x14219d8ae: lea rax, [rcx + r9]
    rax = v6785;

    // 0x14219d8b2: mov rdx, rcx
    rdx = v7288;

    // 0x14219d8b5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6817;

    // 0x14219d8b9: sub rcx, rdx
    rcx = v7310;

    // 0x14219d8bc: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4967;

    // 0x14219d8c7: add rax, r10
    rax = v7306;

    // 0x14219d8ca: sub rcx, r10
    rcx = v7312;

    // 0x14219d8cd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6233;

    // 0x14219d8d8: add rcx, rax
    rcx = v7326;

    // 0x14219d8e3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2803;

    // 0x14219d8ea: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3650;

    // 0x14219d8f1: sub rcx, rdx
    rcx = t236;

    // 0x14219d8f4: mov rax, rcx
    rax = v7371;

    // 0x14219d8f7: mov r14, qword ptr [rbp - 0x78]
    r14 = v4771;

    // 0x14219d8ff: add rdx, rax
    rdx = v7369;

    // 0x14219d902: sub rcx, rax
    rcx = v7371;

    // 0x14219d905: mov rax, qword ptr [rbp - 0x118]
    rax = v3316;

    // 0x14219d90c: sub rax, rdx
    rax = t237;

    // 0x14219d913: add rdx, rax
    rdx = v7387;

    // 0x14219d916: sub rcx, rax
    rcx = v7395;

    // 0x14219d91d: add rcx, rdx
    rcx = v7417;

    // 0x14219d928: mov rax, qword ptr [rbp - 0x120]
    rax = v3774;

    // 0x14219d92f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4376;

    // 0x14219d936: sub rax, rcx
    rax = v7456;

    // 0x14219d939: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6263;

    // 0x14219d944: add rax, rcx
    rax = v7458;

    // 0x14219d94f: mov r9, qword ptr [rbp - 8]
    r9 = v5656;

    // 0x14219d953: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6656;

    // 0x14219d957: or rsi, r9
    rsi = v7495;

    // 0x14219d95a: mov r8, qword ptr [rbp - 0x88]
    r8 = v5142;

    // 0x14219d961: or rsi, r8
    rsi = v7497;

    // 0x14219d964: or rsi, qword ptr [rbp - 0x28]
    rsi = v7506;

    // 0x14219d968: mov rax, qword ptr [rbp - 0xe0]
    rax = v2807;

    // 0x14219d96f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3813;

    // 0x14219d976: sub rax, rcx
    rax = v7520;

    // 0x14219d979: imul rsi, rax
    rsi = v7524;

    // 0x14219d97d: add rsi, rcx
    rsi = v7532;

    // 0x14219d988: mov rax, qword ptr [rbp - 0x130]
    rax = v3800;

    // 0x14219d98f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6765;

    // 0x14219d993: sub rax, rcx
    rax = v7555;

    // 0x14219d99a: add rax, rcx
    rax = v7557;

    // 0x14219d9a5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4582;

    // 0x14219d9ac: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5171;

    // 0x14219d9b3: sub rcx, rdx
    rcx = t238;

    // 0x14219d9c0: add rax, rcx
    rax = t239;

    // 0x14219d9d5: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3707;

    // 0x14219d9df: add rdx, rax
    rdx = v7627;

    // 0x14219d9f2: mov r10, qword ptr [rbp - 0x80]
    r10 = v5490;

    // 0x14219d9f6: or r10, r9
    r10 = v7493;

    // 0x14219d9fd: add rax, rdx
    rax = v7635;

    // 0x14219da1a: mov r11, qword ptr [rbp - 0x48]
    r11 = v6188;

    // 0x14219da22: add rdx, rcx
    rdx = v7694;

    // 0x14219da37: add rax, qword ptr [rbp - 0xd0]
    rax = t240;

    // 0x14219da42: mov r9, qword ptr [rbp - 0x108]
    r9 = v3759;

    // 0x14219da49: add rax, r9
    rax = v7741;

    // 0x14219da61: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6379;

    // 0x14219da65: sub rdx, rax
    rdx = t241;

    // 0x14219da68: sub rdx, rcx
    rdx = v7767;

    // 0x14219da6b: mov rbx, rdx
    rbx = v7775;

    // 0x14219da78: add rdx, rbx
    rdx = t242;

    // 0x14219da86: add rax, rcx
    rax = v7799;

    // 0x14219da96: add rcx, rdx
    rcx = v7817;

    // 0x14219dac7: add rcx, rdx
    rcx = v7856;

    // 0x14219dace: sub rdx, rcx
    rdx = v7852;

    // 0x14219dadb: add rsi, rdx
    rsi = v7878;

    // 0x14219dae2: sub rdx, rsi
    rdx = v7870;

    // 0x14219daef: add rdi, rdx
    rdi = v7900;

    // 0x14219daf6: sub rdx, rdi
    rdx = v7892;

    // 0x14219db03: add r8, rdx
    r8 = v7922;

    // 0x14219db0a: add rax, r9
    rax = v7741;

    // 0x14219db0d: add rax, rcx
    rax = v7936;

    // 0x14219db10: add rax, rsi
    rax = v7944;

    // 0x14219db13: add rax, rdi
    rax = v7952;

    // 0x14219db16: add rax, r8
    rax = v7960;

    // 0x14219db30: pop rbp
    rbp = v2057;

    // 0x140464a28: mov rsp, r12
    rsp = v7135;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7150;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7163;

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
    r9 = v7348;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7437;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7474;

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
    rdi = v7536;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7571;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8026;

    // 0x14014ff7b: mov rax, rcx
    rax = v8020;

    // 0x14014ff88: mov r10, rsi
    r10 = v8154;

    // 0x14014ff8b: imul r10, r8
    r10 = t243;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8162;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t244;

    // 0x14014ff96: mov rcx, r10
    rcx = v8162;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t245;

    // 0x14014ff9d: shr rbx, cl
    rbx = t246;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8076;

    // 0x14014ffa3: xor rbx, r10
    rbx = t247;

    // 0x14014ffa6: imul rbx, r8
    rbx = t248;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t249;

    // 0x14014ffb1: or rax, r9
    rax = v8050;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t250;

    // 0x14014ffc9: neg rcx
    rcx = t251;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t252;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t253;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t254;

    // 0x14014fff8: imul rdx, rbx
    rdx = t255;

    // 0x140150003: sub r9, rdx
    r9 = t256;

    // 0x140150006: mov rdx, rax
    rdx = v8218;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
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
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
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
    *(uint8_t*)0x7fff001fee97 = t271;
    *(uint8_t*)0x7fff001fee96 = t272;
    *(uint8_t*)0x7fff001fee95 = t273;
    *(uint8_t*)0x7fff001fee94 = t274;
    *(uint8_t*)0x7fff001fee93 = t275;
    *(uint8_t*)0x7fff001fee92 = t276;
    *(uint8_t*)0x7fff001fee91 = t277;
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
    *(uint8_t*)0x7fff001feecf = t278;
    *(uint8_t*)0x7fff001feece = t279;
    *(uint8_t*)0x7fff001feecd = t280;
    *(uint8_t*)0x7fff001feecc = t281;
    *(uint8_t*)0x7fff001feecb = t282;
    *(uint8_t*)0x7fff001feeca = t283;
    *(uint8_t*)0x7fff001feec9 = t284;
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
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001fef2f = t292;
    *(uint8_t*)0x7fff001fef2e = t293;
    *(uint8_t*)0x7fff001fef2d = t294;
    *(uint8_t*)0x7fff001fef2c = t295;
    *(uint8_t*)0x7fff001fef2b = t296;
    *(uint8_t*)0x7fff001fef2a = t297;
    *(uint8_t*)0x7fff001fef29 = t298;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t299;
    *(uint8_t*)0x7fff001fef3e = t300;
    *(uint8_t*)0x7fff001fef3d = t301;
    *(uint8_t*)0x7fff001fef3c = t302;
    *(uint8_t*)0x7fff001fef3b = t303;
    *(uint8_t*)0x7fff001fef3a = t304;
    *(uint8_t*)0x7fff001fef39 = t305;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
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
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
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

    // 0x140475edd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14194cc0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14194cc1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14219cb79: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14219cb84: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14219cbba: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2803;

    // 0x14219cbe7: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t341;

    // 0x14219cbee: and r9d, r15d
    *(bytes<0>*)<sym> = t342;

    // 0x14219cbfa: and edi, r15d
    *(bytes<0>*)<sym> = t342;

    // 0x14219cc22: add r8d, esi
    *(bytes<0>*)<sym> = t343;

    // 0x14219cc27: cmp r14d, r9d
    *(bytes<0>*)<sym> = t344;

    // 0x14219cc30: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219cc37: add r8d, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x14219cc4d: and r10d, r15d
    *(bytes<0>*)<sym> = t346;

    // 0x14219cc50: and r9d, r15d
    *(bytes<0>*)<sym> = t346;

    // 0x14219cc6b: cmp r11d, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x14219cc72: add esi, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x14219cc77: test esi, 0xffffff
    *(bytes<0>*)<sym> = t349;

    // 0x14219cc81: and r11d, ebx
    *(bytes<0>*)<sym> = t350;

    // 0x14219cc84: or r11d, r15d
    *(bytes<0>*)<sym> = t351;

    // 0x14219cc89: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219cc97: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219ccb2: add r8d, r12d
    *(bytes<0>*)<sym> = t352;

    // 0x14219ccb5: add r8d, r11d
    *(bytes<0>*)<sym> = t353;

    // 0x14219ccde: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa96adb0a48ce5294;

    // 0x14219ccf2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3fe90d90b4c7f48;

    // 0x14219cd03: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3fe90d90b4c7f47;

    // 0x14219cd22: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t354;
    *(uint8_t*)0x7fff001fed1e = t355;
    *(uint8_t*)0x7fff001fed1d = t356;
    *(uint8_t*)0x7fff001fed1c = t357;
    *(uint8_t*)0x7fff001fed1b = t358;
    *(uint8_t*)0x7fff001fed1a = t359;
    *(uint8_t*)0x7fff001fed19 = t360;
    *(uint64_t*)0x7fff001fed18 = v3316;

    // 0x14219cdbd: cmp rdx, r11
    *(bytes<0>*)<sym> = v3587;

    // 0x14219cdc0: adc r14d, r9d
    *(bytes<0>*)<sym> = t361;

    // 0x14219cdc6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219cdd3: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t362;
    *(uint8_t*)0x7fff001fed26 = t363;
    *(uint8_t*)0x7fff001fed25 = t364;
    *(uint8_t*)0x7fff001fed24 = t365;
    *(uint8_t*)0x7fff001fed23 = t366;
    *(uint8_t*)0x7fff001fed22 = t367;
    *(uint8_t*)0x7fff001fed21 = t368;
    *(uint64_t*)0x7fff001fed20 = v3650;

    // 0x14219ce08: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x13;
    *(uint8_t*)0x7fff001fed9e = 0xef;
    *(uint8_t*)0x7fff001fed9d = 0xfd;
    *(uint8_t*)0x7fff001fed9c = 0x13;
    *(uint8_t*)0x7fff001fed9b = 0x1f;
    *(uint8_t*)0x7fff001fed9a = 0x6f;
    *(uint8_t*)0x7fff001fed99 = 0xdf;
    *(uint64_t*)0x7fff001fed98 = v3707;

    // 0x14219ce13: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v3720;

    // 0x14219ce1b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t376;
    *(uint8_t*)0x7fff001fedde = t377;
    *(uint8_t*)0x7fff001feddd = t378;
    *(uint8_t*)0x7fff001feddc = t379;
    *(uint8_t*)0x7fff001feddb = t380;
    *(uint8_t*)0x7fff001fedda = t381;
    *(uint8_t*)0x7fff001fedd9 = t382;
    *(uint64_t*)0x7fff001fedd8 = v3733;

    // 0x14219ce23: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t383;
    *(uint8_t*)0x7fff001fee06 = t384;
    *(uint8_t*)0x7fff001fee05 = t385;
    *(uint8_t*)0x7fff001fee04 = t386;
    *(uint8_t*)0x7fff001fee03 = t387;
    *(uint8_t*)0x7fff001fee02 = t388;
    *(uint8_t*)0x7fff001fee01 = t389;
    *(uint64_t*)0x7fff001fee00 = v3746;

    // 0x14219ce35: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t390;
    *(uint8_t*)0x7fff001fedce = t391;
    *(uint8_t*)0x7fff001fedcd = t392;
    *(uint8_t*)0x7fff001fedcc = t393;
    *(uint8_t*)0x7fff001fedcb = t394;
    *(uint8_t*)0x7fff001fedca = t395;
    *(uint8_t*)0x7fff001fedc9 = t396;
    *(uint64_t*)0x7fff001fedc8 = v3761;

    // 0x14219ce40: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t397;
    *(uint8_t*)0x7fff001fed16 = t398;
    *(uint8_t*)0x7fff001fed15 = t399;
    *(uint8_t*)0x7fff001fed14 = t400;
    *(uint8_t*)0x7fff001fed13 = t401;
    *(uint8_t*)0x7fff001fed12 = t402;
    *(uint8_t*)0x7fff001fed11 = t403;
    *(uint64_t*)0x7fff001fed10 = v3774;

    // 0x14219ce4e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t404;
    *(uint8_t*)0x7fff001fedd6 = t405;
    *(uint8_t*)0x7fff001fedd5 = t406;
    *(uint8_t*)0x7fff001fedd4 = t407;
    *(uint8_t*)0x7fff001fedd3 = t408;
    *(uint8_t*)0x7fff001fedd2 = t409;
    *(uint8_t*)0x7fff001fedd1 = t410;
    *(uint64_t*)0x7fff001fedd0 = v3787;

    // 0x14219ce59: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t411;
    *(uint8_t*)0x7fff001fed06 = t412;
    *(uint8_t*)0x7fff001fed05 = t413;
    *(uint8_t*)0x7fff001fed04 = t414;
    *(uint8_t*)0x7fff001fed03 = t415;
    *(uint8_t*)0x7fff001fed02 = t416;
    *(uint8_t*)0x7fff001fed01 = t417;
    *(uint64_t*)0x7fff001fed00 = v3800;

    // 0x14219ce64: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3813;

    // 0x14219cedd: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3962;

    // 0x14219cf28: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3759;

    // 0x14219cf32: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3960;

    // 0x14219cf3d: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4091;

    // 0x14219cf92: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x1;
    *(uint8_t*)0x7fff001fed36 = 0x53;
    *(uint8_t*)0x7fff001fed35 = 0x48;
    *(uint8_t*)0x7fff001fed34 = 0x3f;
    *(uint8_t*)0x7fff001fed33 = 0x64;
    *(uint8_t*)0x7fff001fed32 = 0xd5;
    *(uint8_t*)0x7fff001fed31 = 0xe2;
    *(uint64_t*)0x7fff001fed30 = v4204;

    // 0x14219cfda: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v4281;

    // 0x14219d087: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4376;

    // 0x14219d0d0: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x6a;
    *(uint8_t*)0x7fff001fed3e = 0x6c;
    *(uint8_t*)0x7fff001fed3d = 0x51;
    *(uint8_t*)0x7fff001fed3c = 0x3a;
    *(uint8_t*)0x7fff001fed3b = 0x80;
    *(uint8_t*)0x7fff001fed3a = 0xf7;
    *(uint8_t*)0x7fff001fed39 = 0x7b;
    *(uint64_t*)0x7fff001fed38 = v4582;

    // 0x14219d12a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe6e398baa1dcb02e;

    // 0x14219d15c: mov ecx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x14219d164: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4771;

    // 0x14219d192: mov ecx, edx
    *(bytes<0>*)<sym> = t419;

    // 0x14219d1d1: mov ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x14219d207: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4967;

    // 0x14219d225: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t421;
    *(uint8_t*)0x7fff001fed56 = t422;
    *(uint8_t*)0x7fff001fed55 = t423;
    *(uint8_t*)0x7fff001fed54 = t424;
    *(uint8_t*)0x7fff001fed53 = t425;
    *(uint8_t*)0x7fff001fed52 = t426;
    *(uint8_t*)0x7fff001fed51 = t427;
    *(uint64_t*)0x7fff001fed50 = v2807;

    // 0x14219d242: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x14219d260: cmp r15, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x14219d28c: mov ecx, edx
    *(bytes<0>*)<sym> = t430;

    // 0x14219d297: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5142;

    // 0x14219d2a8: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t431;
    *(uint8_t*)0x7fff001fed5e = t432;
    *(uint8_t*)0x7fff001fed5d = t433;
    *(uint8_t*)0x7fff001fed5c = t434;
    *(uint8_t*)0x7fff001fed5b = t435;
    *(uint8_t*)0x7fff001fed5a = t436;
    *(uint8_t*)0x7fff001fed59 = t437;
    *(uint64_t*)0x7fff001fed58 = v5171;

    // 0x14219d2f9: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x14219d327: mov ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x14219d363: mov ecx, edx
    *(bytes<0>*)<sym> = t440;

    // 0x14219d3b0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5490;

    // 0x14219d3e4: mov ecx, edx
    *(bytes<0>*)<sym> = t441;

    // 0x14219d402: cmp r11, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x14219d42e: mov ecx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x14219d438: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5656;

    // 0x14219d446: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t444;
    *(uint8_t*)0x7fff001fed66 = t445;
    *(uint8_t*)0x7fff001fed65 = t446;
    *(uint8_t*)0x7fff001fed64 = t447;
    *(uint8_t*)0x7fff001fed63 = t448;
    *(uint8_t*)0x7fff001fed62 = t449;
    *(uint8_t*)0x7fff001fed61 = t450;
    *(uint64_t*)0x7fff001fed60 = v5685;

    // 0x14219d453: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5295;

    // 0x14219d460: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5507;

    // 0x14219d478: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5755;

    // 0x14219d486: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9dc8abe9745add50;

    // 0x14219d4ae: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x83;
    *(uint8_t*)0x7fff001fedc6 = 0x9f;
    *(uint8_t*)0x7fff001fedc5 = 0x8a;
    *(uint8_t*)0x7fff001fedc4 = 0x42;
    *(uint8_t*)0x7fff001fedc3 = 0x2f;
    *(uint8_t*)0x7fff001fedc2 = 0x70;
    *(uint8_t*)0x7fff001fedc1 = 0xb0;
    *(uint64_t*)0x7fff001fedc0 = v5469;

    // 0x14219d4c2: mov ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x14219d4ed: mov ecx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x14219d523: mov ecx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x14219d570: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6045;

    // 0x14219d5a1: mov ecx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x14219d5bd: cmp r12, rax
    *(bytes<0>*)<sym> = t455;

    // 0x14219d5d7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6157;

    // 0x14219d5e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6188;

    // 0x14219d5ec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6206;

    // 0x14219d616: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6263;

    // 0x14219d620: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6233;

    // 0x14219d62e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v6298;

    // 0x14219d655: mov ecx, edx
    *(bytes<0>*)<sym> = t463;

    // 0x14219d676: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t464;
    *(uint8_t*)0x7fff001fedfe = t465;
    *(uint8_t*)0x7fff001fedfd = t466;
    *(uint8_t*)0x7fff001fedfc = t467;
    *(uint8_t*)0x7fff001fedfb = t468;
    *(uint8_t*)0x7fff001fedfa = t469;
    *(uint8_t*)0x7fff001fedf9 = t470;
    *(uint64_t*)0x7fff001fedf8 = v6379;

    // 0x14219d6ba: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xe4;
    *(uint8_t*)0x7fff001fee16 = 0x7;
    *(uint8_t*)0x7fff001fee15 = 0x51;
    *(uint8_t*)0x7fff001fee14 = 0x87;
    *(uint8_t*)0x7fff001fee13 = 0x9b;
    *(uint8_t*)0x7fff001fee12 = 0x13;
    *(uint8_t*)0x7fff001fee11 = 0x32;
    *(uint64_t*)0x7fff001fee10 = v6471;

    // 0x14219d713: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6614;

    // 0x14219d72f: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6656;

    // 0x14219d757: or ebx, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x14219d75a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x14219d75d: adc r9d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x14219d763: cmp rsi, rax
    *(bytes<0>*)<sym> = v6685;

    // 0x14219d766: sbb r9d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x14219d77b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6765;

    // 0x14219d788: or eax, r13d
    *(bytes<0>*)<sym> = t475;

    // 0x14219d78b: lea r10d, [rdx + r13]
    *(bytes<0>*)<sym> = t475;

    // 0x14219d79c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t476;
    *(uint8_t*)0x7fff001fedce = t477;
    *(uint8_t*)0x7fff001fedcd = t478;
    *(uint8_t*)0x7fff001fedcc = t479;
    *(uint8_t*)0x7fff001fedcb = t480;
    *(uint8_t*)0x7fff001fedca = t481;
    *(uint8_t*)0x7fff001fedc9 = t482;
    *(uint64_t*)0x7fff001fedc8 = v6817;

    // 0x14219d7a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6836;

    // 0x14219d7b1: and ecx, eax
    *(bytes<0>*)<sym> = t483;

    // 0x14219d7d0: lea eax, [rbx + r15]
    *(bytes<0>*)<sym> = t484;

    // 0x14219d7d4: or ebx, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x14219d7d9: cmp esi, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x14219d7e2: cmp r10d, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x14219d7e9: add eax, edi
    *(bytes<0>*)<sym> = t486;

    // 0x14219d7ed: and ecx, r11d
    *(bytes<0>*)<sym> = t487;

    // 0x14219d7f0: sub eax, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x14219d7f2: sub eax, r14d
    *(bytes<0>*)<sym> = t489;

    // 0x14219d7f5: and r11d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x14219d807: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t491;
    *(uint8_t*)0x7fff001fedd6 = t492;
    *(uint8_t*)0x7fff001fedd5 = t493;
    *(uint8_t*)0x7fff001fedd4 = t494;
    *(uint8_t*)0x7fff001fedd3 = t495;
    *(uint8_t*)0x7fff001fedd2 = t496;
    *(uint8_t*)0x7fff001fedd1 = t497;
    *(uint64_t*)0x7fff001fedd0 = v7017;

    // 0x14219d80d: or esi, r13d
    *(bytes<0>*)<sym> = t498;

    // 0x14219d812: cmp r8d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x14219d830: mov qword ptr [r8 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7066;

    // 0x14219d834: add r15d, edi
    *(bytes<0>*)<sym> = t500;

    // 0x14219d83a: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t501;

    // 0x14219d845: and r8d, edi
    *(bytes<0>*)<sym> = t502;

    // 0x14219d848: or r8d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x14219d84d: cmp r11d, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x14219d858: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0xe4;
    *(uint8_t*)0x7fff001fee46 = 0x7;
    *(uint8_t*)0x7fff001fee45 = 0x51;
    *(uint8_t*)0x7fff001fee44 = 0x87;
    *(uint8_t*)0x7fff001fee43 = 0x9b;
    *(uint8_t*)0x7fff001fee42 = 0x13;
    *(uint8_t*)0x7fff001fee41 = 0x32;
    *(uint64_t*)0x7fff001fee40 = v7137;

    // 0x14219d860: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7150;

    // 0x14219d869: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t505;
    *(uint8_t*)0x7fff001fee76 = t506;
    *(uint8_t*)0x7fff001fee75 = t507;
    *(uint8_t*)0x7fff001fee74 = t508;
    *(uint8_t*)0x7fff001fee73 = t509;
    *(uint8_t*)0x7fff001fee72 = t510;
    *(uint8_t*)0x7fff001fee71 = t511;
    *(uint64_t*)0x7fff001fee70 = v7163;

    // 0x14219d871: add ebx, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x14219d874: neg ebx
    *(bytes<0>*)<sym> = t513;

    // 0x14219d878: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t514;

    // 0x14219d881: and ecx, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x14219d884: or ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x14219d886: add ecx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x14219d888: add edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t498;

    // 0x14219d88b: add edx, r8d
    *(bytes<0>*)<sym> = t518;

    // 0x14219d88e: sub edx, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x14219d8db: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t520;
    *(uint8_t*)0x7fff001fef2e = t521;
    *(uint8_t*)0x7fff001fef2d = t522;
    *(uint8_t*)0x7fff001fef2c = t523;
    *(uint8_t*)0x7fff001fef2b = t524;
    *(uint8_t*)0x7fff001fef2a = t525;
    *(uint8_t*)0x7fff001fef29 = t526;
    *(uint64_t*)0x7fff001fef28 = v7348;

    // 0x14219d920: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t527;
    *(uint8_t*)0x7fff001fef36 = t528;
    *(uint8_t*)0x7fff001fef35 = t529;
    *(uint8_t*)0x7fff001fef34 = t530;
    *(uint8_t*)0x7fff001fef33 = t531;
    *(uint8_t*)0x7fff001fef32 = t532;
    *(uint8_t*)0x7fff001fef31 = t533;
    *(uint64_t*)0x7fff001fef30 = v7437;

    // 0x14219d947: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7474;

    // 0x14219d980: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t534;
    *(uint8_t*)0x7fff001fef9e = t535;
    *(uint8_t*)0x7fff001fef9d = t536;
    *(uint8_t*)0x7fff001fef9c = t537;
    *(uint8_t*)0x7fff001fef9b = t538;
    *(uint8_t*)0x7fff001fef9a = t539;
    *(uint8_t*)0x7fff001fef99 = t540;
    *(uint64_t*)0x7fff001fef98 = v7536;

    // 0x14219d99d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7571;

    // 0x14219da25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7708;

    // 0x14219da99: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7825;

    // 0x140464a2b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x4a;
    *(uint64_t*)0x7fff001fee38 = 0x140464a30;

    // 0x140464a38: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x140464a3c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t541;
    *(uint8_t*)0x7fff001feff6 = t542;
    *(uint8_t*)0x7fff001feff5 = t543;
    *(uint8_t*)0x7fff001feff4 = t544;
    *(uint8_t*)0x7fff001feff3 = t545;
    *(uint8_t*)0x7fff001feff2 = t546;
    *(uint8_t*)0x7fff001feff1 = t547;
    *(uint64_t*)0x7fff001feff0 = v8032;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t548;
    *(uint8_t*)0x7fff001fefee = t549;
    *(uint8_t*)0x7fff001fefed = t550;
    *(uint8_t*)0x7fff001fefec = t551;
    *(uint8_t*)0x7fff001fefeb = t552;
    *(uint8_t*)0x7fff001fefea = t553;
    *(uint8_t*)0x7fff001fefe9 = t554;
    *(uint64_t*)0x7fff001fefe8 = v8040;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t555;
    *(uint8_t*)0x7fff001fefe6 = t556;
    *(uint8_t*)0x7fff001fefe5 = t557;
    *(uint8_t*)0x7fff001fefe4 = t558;
    *(uint8_t*)0x7fff001fefe3 = t559;
    *(uint8_t*)0x7fff001fefe2 = t560;
    *(uint8_t*)0x7fff001fefe1 = t561;
    *(uint64_t*)0x7fff001fefe0 = v8072;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t562;
    *(uint8_t*)0x7fff001fefde = t563;
    *(uint8_t*)0x7fff001fefdd = t564;
    *(uint8_t*)0x7fff001fefdc = t565;
    *(uint8_t*)0x7fff001fefdb = t566;
    *(uint8_t*)0x7fff001fefda = t567;
    *(uint8_t*)0x7fff001fefd9 = t568;
    *(uint64_t*)0x7fff001fefd8 = v8070;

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
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;
```
