# Devirtualized pseudocode — chain driver_140416001

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140416001` |
| seed | `0x77f463b6f5207093` |
| insns_emulated | `3739` |
| expected_insns | `1024` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 986 |
| raw mem_writes | 6595 |
| stmts after lifting | 2433 |
| constant-only writes before fold | 1180 |
| constant-only writes after fold  | 1180 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 571 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a84
```

## CSE common sub-expressions

```
    t1 = (v2805 ^ v2973)
    t2 = (v2988 * v2973)
    t3 = (v2999 >> 0x3c)
    t4 = (v3008 >> 0x20)
    t5 = (v3010 >> (zext<64>(extract<7:0>(v3001)) & 0x3f))
    t6 = (v3017 ^ v2995)
    t7 = (v3036 * v2973)
    t8 = (v3049 ^ v3047)
    t9 = (v3051 * v3047)
   t10 = (v3062 >> 0x3c)
   t11 = (v3071 >> 0x20)
   t12 = (v3073 >> (zext<64>(extract<7:0>(v3064)) & 0x3f))
   t13 = (v3080 ^ v3058)
   t14 = (v3087 * v3047)
   t15 = (v3122 - v3120)
   t16 = (v3124 - v3113)
   t17 = (v3140 + v3132)
   t18 = (v3113 + v3120)
   t19 = (v3174 + v3159)
   t20 = (v3216 - v3120)
   t21 = (v3043 ^ v3098)
   t22 = (v3267 + v3260)
   t23 = (v3299 - v3280)
   t24 = (v3320 + v3301)
   t25 = (v4054 ^ v4050)
   t26 = (v4056 * v4050)
   t27 = (v4067 >> 0x3c)
   t28 = (v4076 >> 0x20)
   t29 = (v4078 >> (zext<64>(extract<7:0>(v4069)) & 0x3f))
   t30 = (v4092 + v3260)
   t31 = (v4085 ^ v4063)
   t32 = (v4102 * v4050)
   t33 = (v4109 ^ v4113)
   t34 = (v4122 ^ v4115)
   t35 = concat(0x0, ((v4136 == 0) ? 0x1 : 0x0))
   t36 = (v4153 ^ v4151)
   t37 = (v4157 * v4151)
   t38 = (v4168 >> 0x3c)
   t39 = (v4177 >> 0x20)
   t40 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t41 = (v4186 ^ v4164)
   t42 = (v4193 * v4151)
   t43 = (v4200 ^ v4113)
   t44 = (v4211 ^ v4204)
   t45 = concat(0x0, ((v4225 == 0) ? 0x1 : 0x0))
   t46 = (v4220 | v4131)
   t47 = concat(0x0, ((v4252 == 1) ? 0x1 : 0x0))
   t48 = (v4258 ^ v4256)
   t49 = (v4260 * v4256)
   t50 = (v4271 >> 0x3c)
   t51 = (v4280 >> 0x20)
   t52 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t53 = (v4289 ^ v4267)
   t54 = (v4296 * v4256)
   t55 = (v4303 ^ v4113)
   t56 = concat(0x0, ((v4336 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v4336 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4509)
   t59 = (v4094 * v4510)
   t60 = (v4799 - v4758)
   t61 = (v4929 - v4921)
   t62 = (v4939 + v4931)
   t63 = (v4957 ^ v4955)
   t64 = (v4959 * v4955)
   t65 = (v4970 >> 0x3c)
   t66 = (v4979 >> 0x20)
   t67 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t68 = (v4988 ^ v4966)
   t69 = (v5003 * v4955)
   t70 = (v5016 ^ v5014)
   t71 = (v5018 * v5014)
   t72 = (v5029 >> 0x3c)
   t73 = (v5038 >> 0x20)
   t74 = (v5040 >> (zext<64>(extract<7:0>(v5031)) & 0x3f))
   t75 = (v5047 ^ v5025)
   t76 = (v5054 * v5014)
   t77 = (v5087 - v4995)
   t78 = (v5061 ^ v5010)
   t79 = concat(0x0, ((v5138 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5142)
   t81 = (v5154 ^ v5152)
   t82 = (v5156 * v5152)
   t83 = (v5167 >> 0x3c)
   t84 = (v5176 >> 0x20)
   t85 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t86 = (v5185 ^ v5163)
   t87 = (v5192 * v5152)
   t88 = (v5199 ^ v5010)
   t89 = concat(0x0, ((v5234 == 1) ? 0x1 : 0x0))
   t90 = (v5279 ^ v5277)
   t91 = (v5292 * v5277)
   t92 = (v5303 >> 0x3c)
   t93 = (v5312 >> 0x20)
   t94 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
   t95 = (v5321 ^ v5299)
   t96 = (v5343 * v5277)
   t97 = (v5350 ^ v5010)
   t98 = concat(0x0, ((v5369 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5382)
  t100 = zext<?>(v5385)
  t101 = (v5402 ^ v5400)
  t102 = (v5404 * v5400)
  t103 = (v5415 >> 0x3c)
  t104 = (v5424 >> 0x20)
  t105 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
  t106 = (v5433 ^ v5411)
  t107 = (v5440 * v5400)
  t108 = (v5447 ^ v5010)
  t109 = (v5469 - v5097)
  t110 = (v5509 + v5501)
  t111 = (v5523 ^ v5519)
  t112 = (v5525 * v5519)
  t113 = (v5536 >> 0x3c)
  t114 = (v5545 >> 0x20)
  t115 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
  t116 = (v5554 ^ v5532)
  t117 = (v5570 ^ v5568)
  t118 = (v5572 * v5568)
  t119 = (v5583 >> 0x3c)
  t120 = (v5592 >> 0x20)
  t121 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
  t122 = (v5561 * v5519)
  t123 = (v5601 ^ v5579)
  t124 = (v5612 * v5568)
  t125 = (v5619 ^ v5608)
  t126 = (v5632 ^ v5630)
  t127 = (v5634 * v5630)
  t128 = (v5645 >> 0x3c)
  t129 = (v5654 >> 0x20)
  t130 = (v5656 >> (zext<64>(extract<7:0>(v5647)) & 0x3f))
  t131 = (v5670 ^ v5623)
  t132 = (v5663 ^ v5641)
  t133 = (v5679 * v5630)
  t134 = (v5686 ^ v5608)
  t135 = (v5697 ^ v5690)
  t136 = (v5699 | v5672)
  t137 = (v5715 ^ v5713)
  t138 = (v5717 * v5713)
  t139 = (v5728 >> 0x3c)
  t140 = (v5737 >> 0x20)
  t141 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
  t142 = (v5746 ^ v5724)
  t143 = (v5753 * v5713)
  t144 = (v5760 ^ v5608)
  t145 = (v5771 ^ v5764)
  t146 = (v5816 - v5808)
  t147 = (v5773 | v5706)
  t148 = concat(0x0, ((v5848 == 1) ? 0x1 : 0x0))
  t149 = (v5870 - v5521)
  t150 = zext<?>(v5983)
  t151 = zext<?>(v5991)
  t152 = (v6012 * v5872)
  t153 = (v6027 ^ v6025)
  t154 = (v6029 * v6025)
  t155 = (v6040 >> 0x3c)
  t156 = (v6049 >> 0x20)
  t157 = (v6051 >> (zext<64>(extract<7:0>(v6042)) & 0x3f))
  t158 = (v6023 + v5521)
  t159 = (v6058 ^ v6036)
  t160 = (v6084 * v6025)
  t161 = (v6091 ^ v5608)
  t162 = (v6095 - v5097)
  t163 = (v6134 + v6126)
  t164 = (v5808 + v3267)
  t165 = (v6160 + v6152)
  t166 = (v6236 * v6238)
  t167 = (v6244 * v5961)
  t168 = (v6238 - v6256)
  t169 = -(v6256)
  t170 = (v6346 - v6256)
  t171 = (v6516 | v4138)
  t172 = (v6525 | v6518)
  t173 = (v6555 * v6548)
  t174 = (v6561 + v6557)
  t175 = (v6563 * v2807)
  t176 = (v6601 - v6592)
  t177 = (v6642 & v6629)
  t178 = (v6651 >> 0x28)
  t179 = zext<?>(v6671)
  t180 = zext<?>(v6687)
  t181 = (v6629 & v6603)
  t182 = zext<?>(v6711)
  t183 = (v6712 << 0x28)
  t184 = (v6720 | v6696)
  t185 = (v6734 - v6727)
  t186 = (v6744 * v6736)
  t187 = (v6752 & v6750)
  t188 = (v6599 & v6750)
  t189 = (v6590 >> 0x22)
  t190 = zext<?>(v6784)
  t191 = zext<?>(v6800)
  t192 = (v6603 & v6750)
  t193 = zext<?>(v6824)
  t194 = zext<?>(v6837)
  t195 = (v6825 << 0x22)
  t196 = (v6840 | v6809)
  t197 = (v6847 - v6727)
  t198 = (v6854 - v6746)
  t199 = (v6870 - v6746)
  t200 = (v6746 + v6727)
  t201 = (v7027 ^ v7035)
  t202 = (v7035 - v7044)
  t203 = (v7070 + v7044)
  t204 = (v7091 - v7084)
  t205 = (v7101 + v7093)
  t206 = (v7117 + v7111)
  t207 = (v7154 - v6727)
  t208 = (v7147 * v7156)
  t209 = (v7164 + v6727)
  t210 = (v7190 * v7180)
  t211 = (v7201 - v7197)
  t212 = zext<?>(v7241)
  t213 = zext<?>(v7251)
  t214 = zext<?>(v7254)
  t215 = zext<?>(v7273)
  t216 = concat(0x0, (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v7298)
  t218 = zext<?>(v7307)
  t219 = zext<?>(v7310)
  t220 = (v7308 << 0x1e)
  t221 = (v7255 | v7318)
  t222 = concat(0x7fff001fee, (((~(v7341) & ~(v7345)) == 1) ? 0x1 : 0x0))
  t223 = concat(extract<63:8>(v7412), ((v7489 == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, ((((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0) & ((v7489 == 1) ? 0x1 : 0x0)))
  t225 = concat(0x0, (((((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0) & ((v7489 == 1) ? 0x1 : 0x0)) | (((~(v7341) & ~(v7345)) == 1) ? 0x1 : 0x0)))
  t226 = (v7515 & v7325)
  t227 = (v7517 + v3301)
  t228 = zext<?>(v7533)
  t229 = (v7534 << 0x3c)
  t230 = (v7524 + v7536)
  t231 = (v7575 + v7567)
  t232 = zext<?>(v7610)
  t233 = zext<?>(v7620)
  t234 = zext<?>(v7623)
  t235 = (v7652 + v5451)
  t236 = zext<?>(v7679)
  t237 = zext<?>(v7682)
  t238 = zext<?>(v7691)
  t239 = (v7662 >> 0x20)
  t240 = zext<?>(v7786)
  t241 = (v7855 * v7857)
  t242 = (v7863 * v7857)
  t243 = (v7869 + v7865)
  t244 = (v7891 + v7883)
  t245 = (v7913 + v7905)
  t246 = (v7935 + v7927)
  t247 = (v7957 + v7949)
  t248 = (v7859 + v7640)
  t249 = (v8019 + v8011)
  t250 = (v8021 + v7347)
  t251 = (v8203 * v8201)
  t252 = (v8209 >> 0x20)
  t253 = (v8218 >> 0x3c)
  t254 = (v8211 >> (zext<64>(extract<7:0>(v8220)) & 0x3f))
  t255 = (v8227 ^ v8205)
  t256 = (v8236 * v8201)
  t257 = (v8243 ^ v8197)
  t258 = (v8199 << 0x30)
  t259 = (v8254 | v8093)
  t260 = (v8268 * v8247)
  t261 = -(v8270)
  t262 = (v8286 * v8247)
  t263 = (v8292 ^ v8197)
  t264 = (v8294 ^ v8288)
  t265 = (v8308 * v8247)
  t266 = (v8314 - v8310)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2403)
  t331 = extract<55:48>(v2403)
  t332 = extract<47:40>(v2403)
  t333 = extract<39:32>(v2403)
  t334 = extract<31:24>(v2403)
  t335 = extract<23:16>(v2403)
  t336 = extract<15:8>(v2403)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v2805)
  t352 = extract<55:48>(v2805)
  t353 = extract<47:40>(v2805)
  t354 = extract<39:32>(v2805)
  t355 = extract<31:24>(v2805)
  t356 = extract<23:16>(v2805)
  t357 = extract<15:8>(v2805)
  t358 = extract<63:56>(v3094)
  t359 = extract<55:48>(v3094)
  t360 = extract<47:40>(v3094)
  t361 = extract<39:32>(v3094)
  t362 = extract<31:24>(v3094)
  t363 = extract<23:16>(v3094)
  t364 = extract<15:8>(v3094)
  t365 = extract<63:56>(v3120)
  t366 = extract<55:48>(v3120)
  t367 = extract<47:40>(v3120)
  t368 = extract<39:32>(v3120)
  t369 = extract<31:24>(v3120)
  t370 = extract<23:16>(v3120)
  t371 = extract<15:8>(v3120)
  t372 = extract<63:56>(v3182)
  t373 = extract<55:48>(v3182)
  t374 = extract<47:40>(v3182)
  t375 = extract<39:32>(v3182)
  t376 = extract<31:24>(v3182)
  t377 = extract<23:16>(v3182)
  t378 = extract<15:8>(v3182)
  t379 = extract<63:56>(v3216)
  t380 = extract<55:48>(v3216)
  t381 = extract<47:40>(v3216)
  t382 = extract<39:32>(v3216)
  t383 = extract<31:24>(v3216)
  t384 = extract<23:16>(v3216)
  t385 = extract<15:8>(v3216)
  t386 = extract<63:56>(v3241)
  t387 = extract<55:48>(v3241)
  t388 = extract<47:40>(v3241)
  t389 = extract<39:32>(v3241)
  t390 = extract<31:24>(v3241)
  t391 = extract<23:16>(v3241)
  t392 = extract<15:8>(v3241)
  t393 = extract<63:56>(v3280)
  t394 = extract<55:48>(v3280)
  t395 = extract<47:40>(v3280)
  t396 = extract<39:32>(v3280)
  t397 = extract<31:24>(v3280)
  t398 = extract<23:16>(v3280)
  t399 = extract<15:8>(v3280)
  t400 = extract<63:56>(v3301)
  t401 = extract<55:48>(v3301)
  t402 = extract<47:40>(v3301)
  t403 = extract<39:32>(v3301)
  t404 = extract<31:24>(v3301)
  t405 = extract<23:16>(v3301)
  t406 = extract<15:8>(v3301)
  t407 = extract<63:56>(v3333)
  t408 = extract<55:48>(v3333)
  t409 = extract<47:40>(v3333)
  t410 = extract<39:32>(v3333)
  t411 = extract<31:24>(v3333)
  t412 = extract<23:16>(v3333)
  t413 = extract<15:8>(v3333)
  t414 = (v4307 - v4314)
  t415 = extract<63:56>(v4401)
  t416 = extract<55:48>(v4401)
  t417 = extract<47:40>(v4401)
  t418 = extract<39:32>(v4401)
  t419 = extract<31:24>(v4401)
  t420 = extract<23:16>(v4401)
  t421 = extract<15:8>(v4401)
  t422 = extract<63:56>(v4414)
  t423 = extract<55:48>(v4414)
  t424 = extract<47:40>(v4414)
  t425 = extract<39:32>(v4414)
  t426 = extract<31:24>(v4414)
  t427 = extract<23:16>(v4414)
  t428 = extract<15:8>(v4414)
  t429 = extract<63:56>(v4427)
  t430 = extract<55:48>(v4427)
  t431 = extract<47:40>(v4427)
  t432 = extract<39:32>(v4427)
  t433 = extract<31:24>(v4427)
  t434 = extract<23:16>(v4427)
  t435 = extract<15:8>(v4427)
  t436 = extract<63:56>(v4440)
  t437 = extract<55:48>(v4440)
  t438 = extract<47:40>(v4440)
  t439 = extract<39:32>(v4440)
  t440 = extract<31:24>(v4440)
  t441 = extract<23:16>(v4440)
  t442 = extract<15:8>(v4440)
  t443 = extract<63:56>(v4466)
  t444 = extract<55:48>(v4466)
  t445 = extract<47:40>(v4466)
  t446 = extract<39:32>(v4466)
  t447 = extract<31:24>(v4466)
  t448 = extract<23:16>(v4466)
  t449 = extract<15:8>(v4466)
  t450 = extract<63:56>(v4479)
  t451 = extract<55:48>(v4479)
  t452 = extract<47:40>(v4479)
  t453 = extract<39:32>(v4479)
  t454 = extract<31:24>(v4479)
  t455 = extract<23:16>(v4479)
  t456 = extract<15:8>(v4479)
  t457 = extract<63:56>(v4494)
  t458 = extract<55:48>(v4494)
  t459 = extract<47:40>(v4494)
  t460 = extract<39:32>(v4494)
  t461 = extract<31:24>(v4494)
  t462 = extract<23:16>(v4494)
  t463 = extract<15:8>(v4494)
  t464 = (extract<31:0>(v4353) & extract<31:0>(v4254))
  t465 = extract<63:56>(v4510)
  t466 = extract<55:48>(v4510)
  t467 = extract<47:40>(v4510)
  t468 = extract<39:32>(v4510)
  t469 = extract<31:24>(v4509)
  t470 = extract<23:16>(v4509)
  t471 = extract<15:8>(v4509)
  t472 = (v5116 - v5123)
  t473 = extract<31:0>(v5140)
  t474 = ((v5138 == 1) ? 0x1 : 0x0)
  t475 = (v5212 - v5219)
  t476 = ((v5234 == 1) ? 0x1 : 0x0)
  t477 = extract<31:0>(v5268)
  t478 = extract<63:56>(v4824)
  t479 = extract<55:48>(v4824)
  t480 = extract<47:40>(v4824)
  t481 = extract<39:32>(v4824)
  t482 = extract<31:24>(v4824)
  t483 = extract<23:16>(v4824)
  t484 = extract<15:8>(v4824)
  t485 = (v5354 - v5361)
  t486 = ((v5369 == 1) ? 0x1 : 0x0)
  t487 = extract<31:0>(v5373)
  t488 = (v5382 & extract<31:0>(v5373))
  t489 = extract<63:56>(v5451)
  t490 = extract<55:48>(v5451)
  t491 = extract<47:40>(v5451)
  t492 = extract<39:32>(v5451)
  t493 = extract<31:24>(v5451)
  t494 = extract<23:16>(v5451)
  t495 = extract<15:8>(v5451)
  t496 = extract<63:56>(v5097)
  t497 = extract<55:48>(v5097)
  t498 = extract<47:40>(v5097)
  t499 = extract<39:32>(v5097)
  t500 = extract<31:24>(v5097)
  t501 = extract<23:16>(v5097)
  t502 = extract<15:8>(v5097)
  t503 = extract<63:56>(v5963)
  t504 = extract<55:48>(v5963)
  t505 = extract<47:40>(v5963)
  t506 = extract<39:32>(v5963)
  t507 = (0x7d & v4509)
  t508 = (v5983 & 0x1)
  t509 = extract<63:56>(v5992)
  t510 = extract<55:48>(v5992)
  t511 = extract<47:40>(v5992)
  t512 = extract<39:32>(v5992)
  t513 = extract<31:24>(v5991)
  t514 = extract<23:16>(v5991)
  t515 = extract<15:8>(v5991)
  t516 = extract<63:56>(v6065)
  t517 = extract<55:48>(v6065)
  t518 = extract<47:40>(v6065)
  t519 = extract<39:32>(v6065)
  t520 = extract<31:24>(v6065)
  t521 = extract<23:16>(v6065)
  t522 = extract<15:8>(v6065)
  t523 = extract<63:56>(v6187)
  t524 = extract<55:48>(v6187)
  t525 = extract<47:40>(v6187)
  t526 = extract<39:32>(v6187)
  t527 = extract<31:24>(v6187)
  t528 = extract<23:16>(v6187)
  t529 = extract<15:8>(v6187)
  t530 = extract<63:56>(v6494)
  t531 = extract<55:48>(v6494)
  t532 = extract<47:40>(v6494)
  t533 = extract<39:32>(v6494)
  t534 = extract<31:24>(v6494)
  t535 = extract<23:16>(v6494)
  t536 = extract<15:8>(v6494)
  t537 = extract<63:56>(v6571)
  t538 = extract<55:48>(v6571)
  t539 = extract<47:40>(v6571)
  t540 = extract<39:32>(v6571)
  t541 = extract<31:24>(v6571)
  t542 = extract<23:16>(v6571)
  t543 = extract<15:8>(v6571)
  t544 = extract<31:0>(v6653)
  t545 = (extract<31:0>(v6653) + zext<?>(v6681))
  t546 = (v6644 - v6696)
  t547 = (v6687 - (v6671 + zext<?>(v6705)))
  t548 = extract<31:0>(v6775)
  t549 = (v6761 - v6809)
  t550 = (v6800 - (v6784 + zext<?>(v6818)))
  t551 = extract<31:0>(v4494)
  t552 = extract<63:56>(v6906)
  t553 = extract<55:48>(v6906)
  t554 = extract<47:40>(v6906)
  t555 = extract<39:32>(v6906)
  t556 = extract<31:24>(v6906)
  t557 = extract<23:16>(v6906)
  t558 = extract<15:8>(v6906)
  t559 = (v6837 & 0x3fffffff)
  t560 = extract<31:0>((v7249 + v6838))
  t561 = (v7251 & 0x3fffffff)
  t562 = (v6837 >> 0x1e)
  t563 = (v7241 - v7254)
  t564 = (0x18000 + extract<31:0>(v7296))
  t565 = extract<31:0>((v7299 + v7274))
  t566 = (0x3fffffff & v7307)
  t567 = (v7273 - v7310)
  t568 = extract<63:56>(v7347)
  t569 = extract<55:48>(v7347)
  t570 = extract<47:40>(v7347)
  t571 = extract<39:32>(v7347)
  t572 = extract<31:24>(v7347)
  t573 = extract<23:16>(v7347)
  t574 = extract<15:8>(v7347)
  t575 = extract<63:56>(v6416)
  t576 = extract<55:48>(v6416)
  t577 = extract<47:40>(v6416)
  t578 = extract<39:32>(v6416)
  t579 = extract<31:24>(v6416)
  t580 = extract<23:16>(v6416)
  t581 = extract<15:8>(v6416)
  t582 = extract<63:56>(v7373)
  t583 = extract<55:48>(v7373)
  t584 = extract<47:40>(v7373)
  t585 = extract<39:32>(v7373)
  t586 = extract<31:24>(v7373)
  t587 = extract<23:16>(v7373)
  t588 = extract<15:8>(v7373)
  t589 = extract<63:56>(v7386)
  t590 = extract<55:48>(v7386)
  t591 = extract<47:40>(v7386)
  t592 = extract<39:32>(v7386)
  t593 = extract<31:24>(v7386)
  t594 = extract<23:16>(v7386)
  t595 = extract<15:8>(v7386)
  t596 = extract<63:56>(v7399)
  t597 = extract<55:48>(v7399)
  t598 = extract<47:40>(v7399)
  t599 = extract<39:32>(v7399)
  t600 = extract<31:24>(v7399)
  t601 = extract<23:16>(v7399)
  t602 = extract<15:8>(v7399)
  t603 = extract<63:56>(v7412)
  t604 = extract<55:48>(v7412)
  t605 = extract<47:40>(v7412)
  t606 = extract<39:32>(v7412)
  t607 = extract<31:24>(v7412)
  t608 = extract<23:16>(v7412)
  t609 = extract<15:8>(v7412)
  t610 = extract<63:56>(v7074)
  t611 = extract<55:48>(v7074)
  t612 = extract<47:40>(v7074)
  t613 = extract<39:32>(v7074)
  t614 = extract<31:24>(v7074)
  t615 = extract<23:16>(v7074)
  t616 = extract<15:8>(v7074)
  t617 = extract<63:56>(v7125)
  t618 = extract<55:48>(v7125)
  t619 = extract<47:40>(v7125)
  t620 = extract<39:32>(v7125)
  t621 = extract<31:24>(v7125)
  t622 = extract<23:16>(v7125)
  t623 = extract<15:8>(v7125)
  t624 = extract<63:56>(v7168)
  t625 = extract<55:48>(v7168)
  t626 = extract<47:40>(v7168)
  t627 = extract<39:32>(v7168)
  t628 = extract<31:24>(v7168)
  t629 = extract<23:16>(v7168)
  t630 = extract<15:8>(v7168)
  t631 = extract<63:56>(v7229)
  t632 = extract<55:48>(v7229)
  t633 = extract<47:40>(v7229)
  t634 = extract<39:32>(v7229)
  t635 = extract<31:24>(v7229)
  t636 = extract<23:16>(v7229)
  t637 = extract<15:8>(v7229)
  t638 = (v7298 & 0x3fffffff)
  t639 = (((((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0) & ((v7489 == 1) ? 0x1 : 0x0)) | (((~(v7341) & ~(v7345)) == 1) ? 0x1 : 0x0))
  t640 = zext<?>(v7532)
  t641 = extract<63:56>(v7591)
  t642 = extract<55:48>(v7591)
  t643 = extract<47:40>(v7591)
  t644 = extract<39:32>(v7591)
  t645 = extract<31:24>(v7591)
  t646 = extract<23:16>(v7591)
  t647 = extract<15:8>(v7591)
  t648 = (v7620 & extract<31:0>(v5140))
  t649 = extract<31:0>(v7662)
  t650 = (v7679 - 0x7fd512e3)
  t651 = (v7682 + 0x70f794b3)
  t652 = (extract<31:0>(v7779) - 0x40427dea)
  t653 = extract<63:56>(v8075)
  t654 = extract<55:48>(v8075)
  t655 = extract<47:40>(v8075)
  t656 = extract<39:32>(v8075)
  t657 = extract<31:24>(v8075)
  t658 = extract<23:16>(v8075)
  t659 = extract<15:8>(v8075)
  t660 = extract<63:56>(v8083)
  t661 = extract<55:48>(v8083)
  t662 = extract<47:40>(v8083)
  t663 = extract<39:32>(v8083)
  t664 = extract<31:24>(v8083)
  t665 = extract<23:16>(v8083)
  t666 = extract<15:8>(v8083)
  t667 = extract<63:56>(v8115)
  t668 = extract<55:48>(v8115)
  t669 = extract<47:40>(v8115)
  t670 = extract<39:32>(v8115)
  t671 = extract<31:24>(v8115)
  t672 = extract<23:16>(v8115)
  t673 = extract<15:8>(v8115)
  t674 = extract<63:56>(v8113)
  t675 = extract<55:48>(v8113)
  t676 = extract<47:40>(v8113)
  t677 = extract<39:32>(v8113)
  t678 = extract<31:24>(v8113)
  t679 = extract<23:16>(v8113)
  t680 = extract<15:8>(v8113)
  t681 = extract<7:0>(v8261)
  t682 = (0x2 * extract<7:0>(v8261))
  t683 = (0x3 * extract<7:0>(v8261))
  t684 = (0x4 * extract<7:0>(v8261))
  t685 = (0x5 * extract<7:0>(v8261))
  t686 = (0x6 * extract<7:0>(v8261))
  t687 = (0x7 * extract<7:0>(v8261))
  t688 = (0x8 * extract<7:0>(v8261))
  t689 = (0x9 * extract<7:0>(v8261))
  t690 = (0xa * extract<7:0>(v8261))
  t691 = (0xb * extract<7:0>(v8261))
  t692 = (0xc * extract<7:0>(v8261))
  t693 = (0xd * extract<7:0>(v8261))
  t694 = (0xe * extract<7:0>(v8261))
  t695 = (0xf * extract<7:0>(v8261))
  t696 = (0x10 * extract<7:0>(v8261))
  t697 = (0x11 * extract<7:0>(v8261))
  t698 = (0x12 * extract<7:0>(v8261))
  t699 = (0x13 * extract<7:0>(v8261))
  t700 = (0x14 * extract<7:0>(v8261))
  t701 = (0x15 * extract<7:0>(v8261))
  t702 = (0x16 * extract<7:0>(v8261))
  t703 = (0x17 * extract<7:0>(v8261))
  t704 = (0x18 * extract<7:0>(v8261))
  t705 = (0x19 * extract<7:0>(v8261))
  t706 = (0x1a * extract<7:0>(v8261))
  t707 = (0x1b * extract<7:0>(v8261))
  t708 = (0x1c * extract<7:0>(v8261))
  t709 = (0x1d * extract<7:0>(v8261))
  t710 = (0x1e * extract<7:0>(v8261))
  t711 = (0x1f * extract<7:0>(v8261))
  t712 = (0x20 * extract<7:0>(v8261))
  t713 = (0x21 * extract<7:0>(v8261))
  t714 = (0x22 * extract<7:0>(v8261))
  t715 = (0x23 * extract<7:0>(v8261))
  t716 = (0x24 * extract<7:0>(v8261))
  t717 = (0x25 * extract<7:0>(v8261))
  t718 = (0x26 * extract<7:0>(v8261))
  t719 = (0x27 * extract<7:0>(v8261))
  t720 = (0x28 * extract<7:0>(v8261))
  t721 = (0x29 * extract<7:0>(v8261))
  t722 = (0x2a * extract<7:0>(v8261))
  t723 = (0x2b * extract<7:0>(v8261))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14281945b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142adb6a6: mov rbp, rsp
    rbp = v2783;

    // 0x142adb6b0: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142adb6b8: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142adb6c4: mov r14, r12
    r14 = v2673;

    // 0x142adb6c7: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x142adb6e1: mov r11, rcx
    r11 = v2841;

    // 0x142adb6fd: mov rax, rcx
    rax = v2873;

    // 0x142adb756: sub rdx, r15
    rdx = v2957;

    // 0x142adb763: mov rax, rdi
    rax = v2805;

    // 0x142adb76a: xor rdi, rsi
    rdi = t1;

    // 0x142adb76d: imul rdi, rsi
    rdi = t2;

    // 0x142adb771: mov rcx, rdi
    rcx = v2995;

    // 0x142adb774: shr rcx, 0x3c
    rcx = t3;

    // 0x142adb778: mov r10, rdi
    r10 = v2995;

    // 0x142adb77b: shr r10, 0x20
    r10 = t4;

    // 0x142adb77f: shr r10, cl
    r10 = t5;

    // 0x142adb78f: mov r13, rcx
    r13 = v3026;

    // 0x142adb792: xor r10, rdi
    r10 = t6;

    // 0x142adb795: imul r10, rsi
    r10 = t7;

    // 0x142adb7a3: mov rsi, rax
    rsi = v2975;

    // 0x142adb7a6: xor rsi, rdx
    rsi = t8;

    // 0x142adb7a9: imul rsi, rdx
    rsi = t9;

    // 0x142adb7ad: mov rcx, rsi
    rcx = v3058;

    // 0x142adb7b0: shr rcx, 0x3c
    rcx = t10;

    // 0x142adb7b4: mov rax, rsi
    rax = v3058;

    // 0x142adb7b7: shr rax, 0x20
    rax = t11;

    // 0x142adb7bb: shr rax, cl
    rax = t12;

    // 0x142adb7be: xor rax, rsi
    rax = t13;

    // 0x142adb7c1: imul rax, rdx
    rax = t14;

    // 0x142adb7c5: mov rdi, rax
    rdi = v3094;

    // 0x142adb7d9: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x142adb7e0: mov rcx, r9
    rcx = v2897;

    // 0x142adb7e3: sub rcx, rax
    rcx = t15;

    // 0x142adb7e6: sub rcx, rsi
    rcx = t16;

    // 0x142adb7f3: add rdx, rcx
    rdx = t17;

    // 0x142adb7f6: mov rcx, r11
    rcx = v2843;

    // 0x142adb7f9: or rcx, r8
    rcx = v3150;

    // 0x142adb7fc: imul rdx, rcx
    rdx = v3142;

    // 0x142adb807: add rsi, rax
    rsi = t18;

    // 0x142adb80a: add rsi, rdx
    rsi = t19;

    // 0x142adb819: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x142adb827: sub rcx, rax
    rcx = t20;

    // 0x142adb82e: add rcx, rax
    rcx = v3120;

    // 0x142adb835: xor r10, rdi
    r10 = t21;

    // 0x142adb838: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x142adb842: add rax, r10
    rax = t22;

    // 0x142adb856: sub rcx, rax
    rcx = t23;

    // 0x142adb860: mov rax, qword ptr [r14 + 0x198]
    rax = v2729;

    // 0x142adb86e: add rax, rcx
    rax = t24;

    // 0x142adb8a9: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x142adb8b0: mov r13, r9
    r13 = v2897;

    // 0x142adb8b6: mov rbx, r13
    rbx = v3398;

    // 0x142adb8c9: mov rbx, r11
    rbx = v3418;

    // 0x142adb8e0: sub r14, rbx
    r14 = v3441;

    // 0x142adb8f0: sub r11, rbx
    r11 = v3418;

    // 0x142adb8f3: mov r14, rdx
    r14 = v3354;

    // 0x142adb900: add r14, rbx
    r14 = v3477;

    // 0x142adb903: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2873;

    // 0x142adb90e: sub r11, rax
    r11 = v3467;

    // 0x142adb911: add r14, rax
    r14 = v3496;

    // 0x142adb918: add r14, r11
    r14 = v3518;

    // 0x142adb92c: mov rax, r13
    rax = v3398;

    // 0x142adb93f: mov rcx, rbx
    rcx = v3570;

    // 0x142adb95a: sub r14, rcx
    r14 = v3604;

    // 0x142adb96a: sub rbx, rcx
    rbx = v3570;

    // 0x142adb970: add r11, rcx
    r11 = v3638;

    // 0x142adb977: sub rbx, rax
    rbx = v3630;

    // 0x142adb97a: add r11, rax
    r11 = v3646;

    // 0x142adb97d: mov rsi, r8
    rsi = v2946;

    // 0x142adb984: add r11, rbx
    r11 = v3666;

    // 0x142adb987: lea rax, [r15 + r9]
    rax = v2897;

    // 0x142adb99c: mov r14, qword ptr [rbp - 0x60]
    r14 = v2807;

    // 0x142adb9b7: add rbx, rax
    rbx = v3703;

    // 0x142adb9eb: sub rax, rcx
    rax = v3790;

    // 0x142adb9fe: add rbx, rcx
    rbx = v3816;

    // 0x142adba09: add rbx, r8
    rbx = v3824;

    // 0x142adba4a: sub rcx, r8
    rcx = v3904;

    // 0x142adba5a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3394;

    // 0x142adba64: add rax, r8
    rax = v3932;

    // 0x142adba78: add rcx, r14
    rcx = v3950;

    // 0x142adbaa4: imul rcx, rax
    rcx = v4000;

    // 0x142adbabf: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2805;

    // 0x142adbac3: mov r14, rsi
    r14 = v4052;

    // 0x142adbac6: xor r14, r8
    r14 = t25;

    // 0x142adbac9: imul r14, r8
    r14 = t26;

    // 0x142adbacd: mov rcx, r14
    rcx = v4063;

    // 0x142adbad0: shr rcx, 0x3c
    rcx = t27;

    // 0x142adbad4: mov r15, r14
    r15 = v4063;

    // 0x142adbad7: shr r15, 0x20
    r15 = t28;

    // 0x142adbadb: shr r15, cl
    r15 = t29;

    // 0x142adbae8: add rax, r10
    rax = t30;

    // 0x142adbaeb: xor r15, r14
    r15 = t31;

    // 0x142adbaee: imul r15, r8
    r15 = t32;

    // 0x142adbaf2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3094;

    // 0x142adbaf6: xor r15, rdi
    r15 = t33;

    // 0x142adbb05: xor r14, r15
    r14 = t34;

    // 0x142adbb08: setne cl
    rcx = t35;

    // 0x142adbb1c: mov r10, rsi
    r10 = v4052;

    // 0x142adbb1f: mov rdx, rsi
    rdx = v4052;

    // 0x142adbb22: xor r10, r8
    r10 = t36;

    // 0x142adbb25: imul r10, r8
    r10 = t37;

    // 0x142adbb29: mov rcx, r10
    rcx = v4164;

    // 0x142adbb2c: shr rcx, 0x3c
    rcx = t38;

    // 0x142adbb30: mov r15, r10
    r15 = v4164;

    // 0x142adbb33: shr r15, 0x20
    r15 = t39;

    // 0x142adbb37: shr r15, cl
    r15 = t40;

    // 0x142adbb3a: xor r15, r10
    r15 = t41;

    // 0x142adbb3d: imul r15, r8
    r15 = t42;

    // 0x142adbb41: xor r15, rdi
    r15 = t43;

    // 0x142adbb50: xor rcx, r15
    rcx = t44;

    // 0x142adbb53: setne sil
    rsi = t45;

    // 0x142adbb61: or rcx, r14
    rcx = t46;

    // 0x142adbb64: sete r10b
    r10 = t47;

    // 0x142adbb72: mov r14, rdx
    r14 = v4155;

    // 0x142adbb75: xor r14, r8
    r14 = t48;

    // 0x142adbb78: imul r14, r8
    r14 = t49;

    // 0x142adbb7c: mov rcx, r14
    rcx = v4267;

    // 0x142adbb7f: shr rcx, 0x3c
    rcx = t50;

    // 0x142adbb83: mov r15, r14
    r15 = v4267;

    // 0x142adbb86: shr r15, 0x20
    r15 = t51;

    // 0x142adbb8a: shr r15, cl
    r15 = t52;

    // 0x142adbb8d: xor r15, r14
    r15 = t53;

    // 0x142adbb90: imul r15, r8
    r15 = t54;

    // 0x142adbb94: xor r15, rdi
    r15 = t55;

    // 0x142adbba8: setne sil
    rsi = t56;

    // 0x142adbbb3: sete dil
    rdi = t57;

    // 0x142adbbb7: mov r15, rdi
    r15 = v4351;

    // 0x142adbbba: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2820;

    // 0x142adbbcf: mov r14, rdi
    r14 = v4357;

    // 0x142adbbd9: mov rcx, r14
    rcx = v4370;

    // 0x142adbbe0: mov r9, r14
    r9 = v4370;

    // 0x142adbbea: mov rcx, rdx
    rcx = v4355;

    // 0x142adbbed: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x142adbbf5: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x142adbbfd: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2054;

    // 0x142adbc08: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x142adbc13: mov r13, qword ptr [rcx + 0xf0]
    r13 = v2406;

    // 0x142adbc21: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x142adbc2f: mov r13, qword ptr [rcx + 0x170]
    r13 = v2049;

    // 0x142adbc3d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3201;

    // 0x142adbc41: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3241;

    // 0x142adbc45: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3688;

    // 0x142adbc4d: and r15d, r10d
    r15 = t58;

    // 0x142adbc65: mov r10, rdi
    r10 = v4357;

    // 0x142adbc6f: mov rcx, r10
    rcx = v4550;

    // 0x142adbc76: mov r8, r10
    r8 = v4550;

    // 0x142adbc94: mov r10, rdi
    r10 = v4357;

    // 0x142adbc9e: mov rcx, r10
    rcx = v4608;

    // 0x142adbca5: mov r14, r10
    r14 = v4608;

    // 0x142adbce0: mov r9, rdi
    r9 = v4357;

    // 0x142adbcf1: mov rcx, r9
    rcx = v4702;

    // 0x142adbcf8: mov r14, r9
    r14 = v4702;

    // 0x142adbd19: imul rax, r15
    rax = t59;

    // 0x142adbd1d: mov r13, r12
    r13 = v2822;

    // 0x142adbd2c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3392;

    // 0x142adbd40: sub r9, rax
    r9 = t60;

    // 0x142adbd54: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3182;

    // 0x142adbd58: mov r12, qword ptr [rcx + rdx]
    r12 = v4494;

    // 0x142adbd6a: mov rdx, rcx
    rdx = v4834;

    // 0x142adbd82: mov rcx, rdi
    rcx = v4863;

    // 0x142adbd89: mov r14, rdi
    r14 = v4863;

    // 0x142adbda1: add r9, rax
    r9 = v4758;

    // 0x142adbda4: mov rax, r14
    rax = v4903;

    // 0x142adbda7: sub rax, r9
    rax = t61;

    // 0x142adbdb4: add rcx, rax
    rcx = t62;

    // 0x142adbdbb: mov rdx, rcx
    rdx = v4949;

    // 0x142adbdc8: mov rdi, r12
    rdi = v4824;

    // 0x142adbdcb: xor rdi, rsi
    rdi = t63;

    // 0x142adbdce: imul rdi, rsi
    rdi = t64;

    // 0x142adbdd2: mov rcx, rdi
    rcx = v4966;

    // 0x142adbdd5: shr rcx, 0x3c
    rcx = t65;

    // 0x142adbdd9: mov rax, rdi
    rax = v4966;

    // 0x142adbddc: shr rax, 0x20
    rax = t66;

    // 0x142adbde0: shr rax, cl
    rax = t67;

    // 0x142adbde3: add rdx, r9
    rdx = v4921;

    // 0x142adbde6: xor rax, rdi
    rax = t68;

    // 0x142adbde9: imul rax, rsi
    rax = t69;

    // 0x142adbdf7: mov rdi, r12
    rdi = v4824;

    // 0x142adbdfa: xor rdi, rsi
    rdi = t70;

    // 0x142adbdfd: imul rdi, rsi
    rdi = t71;

    // 0x142adbe01: mov rcx, rdi
    rcx = v5025;

    // 0x142adbe04: shr rcx, 0x3c
    rcx = t72;

    // 0x142adbe08: mov r8, rdi
    r8 = v5025;

    // 0x142adbe0b: shr r8, 0x20
    r8 = t73;

    // 0x142adbe0f: shr r8, cl
    r8 = t74;

    // 0x142adbe12: xor r8, rdi
    r8 = t75;

    // 0x142adbe15: imul r8, rsi
    r8 = t76;

    // 0x142adbe23: mov r9, qword ptr [rbp - 0x90]
    r9 = v2873;

    // 0x142adbe37: sub r15, rdx
    r15 = t77;

    // 0x142adbe3a: mov r14, rdx
    r14 = v4995;

    // 0x142adbe48: xor r8, rax
    r8 = t78;

    // 0x142adbe5a: sete sil
    rsi = t79;

    // 0x142adbe5e: mov r10d, esi
    r10 = t80;

    // 0x142adbe71: mov rdi, r12
    rdi = v4824;

    // 0x142adbe74: xor rdi, rsi
    rdi = t81;

    // 0x142adbe77: imul rdi, rsi
    rdi = t82;

    // 0x142adbe7b: mov rcx, rdi
    rcx = v5163;

    // 0x142adbe7e: shr rcx, 0x3c
    rcx = t83;

    // 0x142adbe82: mov r8, rdi
    r8 = v5163;

    // 0x142adbe85: shr r8, 0x20
    r8 = t84;

    // 0x142adbe89: shr r8, cl
    r8 = t85;

    // 0x142adbe8c: xor r8, rdi
    r8 = t86;

    // 0x142adbe8f: imul r8, rsi
    r8 = t87;

    // 0x142adbe93: mov edi, r10d
    rdi = t80;

    // 0x142adbe99: xor r8, rax
    r8 = t88;

    // 0x142adbeb5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3530;

    // 0x142adbed9: sete sil
    rsi = t89;

    // 0x142adbeed: mov r8, r12
    r8 = v4824;

    // 0x142adbef7: xor r8, rdx
    r8 = t90;

    // 0x142adbefa: imul r8, rdx
    r8 = t91;

    // 0x142adbefe: mov rcx, r8
    rcx = v5299;

    // 0x142adbf01: shr rcx, 0x3c
    rcx = t92;

    // 0x142adbf05: mov r9, r8
    r9 = v5299;

    // 0x142adbf08: shr r9, 0x20
    r9 = t93;

    // 0x142adbf0c: shr r9, cl
    r9 = t94;

    // 0x142adbf19: mov r11, qword ptr [rbp - 0x50]
    r11 = v3962;

    // 0x142adbf21: xor r9, r8
    r9 = t95;

    // 0x142adbf24: imul r9, rdx
    r9 = t96;

    // 0x142adbf28: xor r9, rax
    r9 = t97;

    // 0x142adbf3d: sete dl
    rdx = t98;

    // 0x142adbf46: mov r11d, esi
    r11 = t99;

    // 0x142adbf49: and r11d, edx
    r11 = t100;

    // 0x142adbf59: mov rdi, r12
    rdi = v4824;

    // 0x142adbf5c: xor rdi, rdx
    rdi = t101;

    // 0x142adbf5f: imul rdi, rdx
    rdi = t102;

    // 0x142adbf63: mov rcx, rdi
    rcx = v5411;

    // 0x142adbf66: shr rcx, 0x3c
    rcx = t103;

    // 0x142adbf6a: mov rsi, rdi
    rsi = v5411;

    // 0x142adbf6d: shr rsi, 0x20
    rsi = t104;

    // 0x142adbf71: shr rsi, cl
    rsi = t105;

    // 0x142adbf74: xor rsi, rdi
    rsi = t106;

    // 0x142adbf77: imul rsi, rdx
    rsi = t107;

    // 0x142adbf7b: xor rsi, rax
    rsi = t108;

    // 0x142adbf85: mov rax, rsi
    rax = v5451;

    // 0x142adbf8f: sub rax, r14
    rax = t109;

    // 0x142adbf99: sub rax, r15
    rax = v5482;

    // 0x142adbfa6: add rdx, rax
    rdx = t110;

    // 0x142adbfb3: mov r12, qword ptr [rbp - 0x58]
    r12 = v2805;

    // 0x142adbfb7: mov rdi, r12
    rdi = v5521;

    // 0x142adbfba: xor rdi, rax
    rdi = t111;

    // 0x142adbfbd: imul rdi, rax
    rdi = t112;

    // 0x142adbfc1: mov rcx, rdi
    rcx = v5532;

    // 0x142adbfc4: shr rcx, 0x3c
    rcx = t113;

    // 0x142adbfc8: mov rsi, rdi
    rsi = v5532;

    // 0x142adbfcb: shr rsi, 0x20
    rsi = t114;

    // 0x142adbfcf: shr rsi, cl
    rsi = t115;

    // 0x142adbfd2: xor rsi, rdi
    rsi = t116;

    // 0x142adbfdf: mov r9, r12
    r9 = v5521;

    // 0x142adbfe2: xor r9, r8
    r9 = t117;

    // 0x142adbfe5: imul r9, r8
    r9 = t118;

    // 0x142adbfe9: mov rcx, r9
    rcx = v5579;

    // 0x142adbfec: shr rcx, 0x3c
    rcx = t119;

    // 0x142adbff0: mov rdi, r9
    rdi = v5579;

    // 0x142adbff3: shr rdi, 0x20
    rdi = t120;

    // 0x142adbff7: shr rdi, cl
    rdi = t121;

    // 0x142adbffa: imul rsi, rax
    rsi = t122;

    // 0x142adbffe: xor rdi, r9
    rdi = t123;

    // 0x142adc001: imul rdi, r8
    rdi = t124;

    // 0x142adc005: xor rdi, rsi
    rdi = t125;

    // 0x142adc012: mov r8, r12
    r8 = v5521;

    // 0x142adc015: xor r8, rax
    r8 = t126;

    // 0x142adc018: imul r8, rax
    r8 = t127;

    // 0x142adc01c: mov rcx, r8
    rcx = v5641;

    // 0x142adc01f: shr rcx, 0x3c
    rcx = t128;

    // 0x142adc023: mov r9, r8
    r9 = v5641;

    // 0x142adc026: shr r9, 0x20
    r9 = t129;

    // 0x142adc02a: shr r9, cl
    r9 = t130;

    // 0x142adc037: xor rcx, rdi
    rcx = t131;

    // 0x142adc03a: xor r9, r8
    r9 = t132;

    // 0x142adc03d: imul r9, rax
    r9 = t133;

    // 0x142adc041: xor r9, rsi
    r9 = t134;

    // 0x142adc04e: xor rax, r9
    rax = t135;

    // 0x142adc051: or rax, rcx
    rax = t136;

    // 0x142adc05e: mov r8, r12
    r8 = v5521;

    // 0x142adc061: xor r8, rdi
    r8 = t137;

    // 0x142adc064: imul r8, rdi
    r8 = t138;

    // 0x142adc068: mov rcx, r8
    rcx = v5724;

    // 0x142adc06b: shr rcx, 0x3c
    rcx = t139;

    // 0x142adc06f: mov r9, r8
    r9 = v5724;

    // 0x142adc072: shr r9, 0x20
    r9 = t140;

    // 0x142adc076: shr r9, cl
    r9 = t141;

    // 0x142adc079: xor r9, r8
    r9 = t142;

    // 0x142adc07c: imul r9, rdi
    r9 = t143;

    // 0x142adc080: xor r9, rsi
    r9 = t144;

    // 0x142adc08d: xor rcx, r9
    rcx = t145;

    // 0x142adc09b: mov r9, qword ptr [rbp - 0x48]
    r9 = v3674;

    // 0x142adc0a9: add rdi, r14
    rdi = v5097;

    // 0x142adc0b6: sub r8, rdi
    r8 = t146;

    // 0x142adc0c4: or rcx, rax
    rcx = t147;

    // 0x142adc0cd: sete r10b
    r10 = t148;

    // 0x142adc0d4: mov r9, qword ptr [rbp - 0x18]
    r9 = v4834;

    // 0x142adc0d8: or r9, qword ptr [rbp - 0x10]
    r9 = v4781;

    // 0x142adc0dc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4414;

    // 0x142adc0e0: sub rdx, r12
    rdx = t149;

    // 0x142adc0e3: mov rax, r11
    rax = v5393;

    // 0x142adc0e6: mov r14, r11
    r14 = v5393;

    // 0x142adc0ed: or rax, r10
    rax = v5854;

    // 0x142adc0f4: mov rcx, rax
    rcx = v5895;

    // 0x142adc0f7: or rcx, rbx
    rcx = v5826;

    // 0x142adc0fa: mov r11, rcx
    r11 = v5915;

    // 0x142adc109: mov rax, qword ptr [rbp - 0xc0]
    rax = v2841;

    // 0x142adc115: mov rax, r9
    rax = v5863;

    // 0x142adc11c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4510;

    // 0x142adc120: or rax, rbx
    rax = v5961;

    // 0x142adc12d: and ecx, eax
    rcx = t150;

    // 0x142adc12f: and ecx, 1
    rcx = t151;

    // 0x142adc139: mov rax, r11
    rax = v5922;

    // 0x142adc13c: or rax, rcx
    rax = v5992;

    // 0x142adc13f: imul rax, rdx
    rax = t152;

    // 0x142adc143: mov r11, rax
    r11 = v6019;

    // 0x142adc150: mov rax, r12
    rax = v5521;

    // 0x142adc153: xor rax, rdx
    rax = t153;

    // 0x142adc156: imul rax, rdx
    rax = t154;

    // 0x142adc15a: mov rcx, rax
    rcx = v6036;

    // 0x142adc15d: shr rcx, 0x3c
    rcx = t155;

    // 0x142adc161: mov r15, rax
    r15 = v6036;

    // 0x142adc164: shr r15, 0x20
    r15 = t156;

    // 0x142adc168: shr r15, cl
    r15 = t157;

    // 0x142adc16b: add r11, r12
    r11 = t158;

    // 0x142adc172: xor r15, rax
    r15 = t159;

    // 0x142adc175: imul r15, rdx
    r15 = t160;

    // 0x142adc179: xor r15, rsi
    r15 = t161;

    // 0x142adc17c: sub r15, qword ptr [rbp - 0xe0]
    r15 = t162;

    // 0x142adc183: sub r15, qword ptr [rbp - 0xe8]
    r15 = v6102;

    // 0x142adc18a: sub r15, qword ptr [rbp - 0xf0]
    r15 = v6110;

    // 0x142adc191: sub r15, r8
    r15 = v6118;

    // 0x142adc19e: add rax, r15
    rax = t163;

    // 0x142adc1a1: add rdi, qword ptr [rbp - 0xd0]
    rdi = t164;

    // 0x142adc1a8: add rdi, r8
    rdi = v6144;

    // 0x142adc1b5: add rcx, rdi
    rcx = t165;

    // 0x142adc1b8: mov r8, r10
    r8 = v5854;

    // 0x142adc1c6: add rcx, rax
    rcx = v6162;

    // 0x142adc1cd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4762;

    // 0x142adc1dc: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5240;

    // 0x142adc1e3: mov rax, r10
    rax = v6225;

    // 0x142adc1f3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4401;

    // 0x142adc1f7: imul rdx, rcx
    rdx = t166;

    // 0x142adc1fb: sub rdx, rax
    rdx = v6240;

    // 0x142adc1fe: imul rdx, rbx
    rdx = t167;

    // 0x142adc202: add rdx, rax
    rdx = v6252;

    // 0x142adc205: sub rcx, rdx
    rcx = t168;

    // 0x142adc208: mov rax, rcx
    rax = v6264;

    // 0x142adc20b: mov r11, rcx
    r11 = v6264;

    // 0x142adc21a: mov rsi, r10
    rsi = v6225;

    // 0x142adc220: sub rsi, rdx
    rsi = t169;

    // 0x142adc223: sub rsi, rax
    rsi = v6306;

    // 0x142adc226: mov r15, qword ptr [rbp - 0x20]
    r15 = v5099;

    // 0x142adc232: sub r11, rdi
    r11 = v6274;

    // 0x142adc235: add rdi, rdx
    rdi = v6256;

    // 0x142adc238: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3120;

    // 0x142adc23f: sub r12, rdx
    r12 = t170;

    // 0x142adc242: sub r12, rax
    r12 = v6348;

    // 0x142adc245: sub r12, rsi
    r12 = v6356;

    // 0x142adc24c: add rdi, r11
    rdi = v6338;

    // 0x142adc24f: sub r12, r11
    r12 = v6364;

    // 0x142adc252: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5826;

    // 0x142adc256: or r8, rdx
    r8 = v6392;

    // 0x142adc261: add r12, rdi
    r12 = v6376;

    // 0x142adc277: or r15, rdx
    r15 = v6392;

    // 0x142adc27a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5895;

    // 0x142adc27e: mov r11, rdi
    r11 = v6458;

    // 0x142adc281: or r11, r15
    r11 = v6451;

    // 0x142adc288: or rdx, r11
    rdx = v6469;

    // 0x142adc295: imul rsi, rdx
    rsi = v6478;

    // 0x142adc2a6: imul rax, qword ptr [rbp - 0x120]
    rax = v4427;

    // 0x142adc2b2: or r15, qword ptr [rbp - 0x10]
    r15 = v4781;

    // 0x142adc2b6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4338;

    // 0x142adc2bd: or rcx, qword ptr [rbp - 0x148]
    rcx = t171;

    // 0x142adc2c4: mov rax, qword ptr [rbp - 0x140]
    rax = v4227;

    // 0x142adc2cb: or rax, rcx
    rax = t172;

    // 0x142adc2ce: or rax, r15
    rax = v6527;

    // 0x142adc2d1: or rax, qword ptr [rbp - 0x18]
    rax = v6534;

    // 0x142adc2d5: or rax, rdi
    rax = v6541;

    // 0x142adc2e2: imul rdx, rax
    rdx = t173;

    // 0x142adc2f0: add rax, rdx
    rax = t174;

    // 0x142adc2f3: imul rax, qword ptr [rbp - 0x60]
    rax = t175;

    // 0x142adc2fc: mov rcx, r10
    rcx = v6225;

    // 0x142adc2ff: mov rdx, r10
    rdx = v6225;

    // 0x142adc302: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4466;

    // 0x142adc309: or rdx, r10
    rdx = v6590;

    // 0x142adc30c: lea r8, [rcx + r10]
    r8 = v6590;

    // 0x142adc310: mov r14, r8
    r14 = v6599;

    // 0x142adc313: sub r14, rdx
    r14 = t176;

    // 0x142adc328: mov r13, rcx
    r13 = v6586;

    // 0x142adc32b: mov rdx, rcx
    rdx = v6586;

    // 0x142adc331: mov rdi, r8
    rdi = v6599;

    // 0x142adc334: and rdi, rsi
    rdi = t177;

    // 0x142adc337: mov rax, r10
    rax = v6590;

    // 0x142adc33a: shr rax, 0x28
    rax = t178;

    // 0x142adc33e: mov rbx, rcx
    rbx = v6586;

    // 0x142adc347: or ecx, eax
    rcx = t179;

    // 0x142adc34c: adc ebx, eax
    rbx = t180;

    // 0x142adc34e: and rsi, r14
    rsi = t181;

    // 0x142adc354: sbb ebx, ecx
    rbx = t182;

    // 0x142adc356: shl rbx, 0x28
    rbx = t183;

    // 0x142adc35a: or rbx, rsi
    rbx = t184;

    // 0x142adc35d: mov r13, qword ptr [rbp - 0x38]
    r13 = v4440;

    // 0x142adc361: sub r13, rbx
    r13 = t185;

    // 0x142adc364: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5963;

    // 0x142adc36b: imul r9, r13
    r9 = t186;

    // 0x142adc379: mov rcx, r10
    rcx = v6590;

    // 0x142adc37c: and rcx, rax
    rcx = t187;

    // 0x142adc37f: and r8, rax
    r8 = t188;

    // 0x142adc386: shr r10, 0x22
    r10 = t189;

    // 0x142adc38c: or edi, r10d
    rdi = t190;

    // 0x142adc392: adc edx, r10d
    rdx = t191;

    // 0x142adc395: and r14, rax
    r14 = t192;

    // 0x142adc39b: sbb edx, edi
    rdx = t193;

    // 0x142adc3a7: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4031;

    // 0x142adc3ae: mov edi, dword ptr [rax + rcx]
    rdi = t194;

    // 0x142adc3b1: shl rdx, 0x22
    rdx = t195;

    // 0x142adc3b5: or rdx, r14
    rdx = t196;

    // 0x142adc3b8: sub rdx, rbx
    rdx = t197;

    // 0x142adc3bb: sub rdx, r9
    rdx = t198;

    // 0x142adc3be: mov rcx, r13
    rcx = v6736;

    // 0x142adc3c1: sub rcx, r9
    rcx = t199;

    // 0x142adc3c4: lea rax, [r9 + rbx]
    rax = t200;

    // 0x142adc3cd: add rax, rdx
    rax = v6880;

    // 0x142adc3d0: sub rcx, rdx
    rcx = v6872;

    // 0x142adc3db: add rcx, rax
    rcx = v6886;

    // 0x142adc3e2: mov r10, qword ptr [rbp - 0x30]
    r10 = v4510;

    // 0x142adc3e6: mov rax, r10
    rax = v6925;

    // 0x142adc3e9: mov r8, qword ptr [rbp - 0x150]
    r8 = v4453;

    // 0x142adc410: add rcx, r8
    rcx = v6929;

    // 0x142adc413: mov rax, rsi
    rax = v6943;

    // 0x142adc416: sub rax, r8
    rax = v6955;

    // 0x142adc419: add rax, rdi
    rax = v6838;

    // 0x142adc421: add rcx, rax
    rcx = v6973;

    // 0x142adc424: sub rsi, rax
    rsi = v6943;

    // 0x142adc42b: add rsi, rcx
    rsi = v6977;

    // 0x142adc42e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6611;

    // 0x142adc432: or rdx, qword ptr [rbp - 0xc0]
    rdx = v2841;

    // 0x142adc443: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4762;

    // 0x142adc45a: mov r11, qword ptr [rbp - 0x170]
    r11 = v3216;

    // 0x142adc461: xor r9, r11
    r9 = t201;

    // 0x142adc464: mov rax, qword ptr [rbp - 0x118]
    rax = v4824;

    // 0x142adc46b: sub r11, rax
    r11 = t202;

    // 0x142adc46e: or rdx, qword ptr [rbp - 0x28]
    rdx = v7007;

    // 0x142adc472: mov r13, qword ptr [rbp - 0x40]
    r13 = v5895;

    // 0x142adc476: or rdx, r13
    rdx = v7054;

    // 0x142adc479: imul r11, rdx
    r11 = v7046;

    // 0x142adc47d: add r11, rax
    r11 = t203;

    // 0x142adc48d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3120;

    // 0x142adc494: sub r8, rax
    r8 = t204;

    // 0x142adc4a1: add rcx, r8
    rcx = t205;

    // 0x142adc4a4: imul rcx, rdx
    rcx = v7103;

    // 0x142adc4b5: add r14, rcx
    r14 = t206;

    // 0x142adc4b8: or r15, r10
    r15 = v6925;

    // 0x142adc4bb: or r15, qword ptr [rbp - 0x18]
    r15 = v7133;

    // 0x142adc4bf: or r15, r13
    r15 = v7140;

    // 0x142adc4c2: mov rax, qword ptr [rbp - 0xb0]
    rax = v4466;

    // 0x142adc4c9: sub rax, rbx
    rax = t207;

    // 0x142adc4cc: imul r15, rax
    r15 = t208;

    // 0x142adc4d0: add r15, rbx
    r15 = t209;

    // 0x142adc4d3: mov rax, qword ptr [rbp - 0x168]
    rax = v4479;

    // 0x142adc4da: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5255;

    // 0x142adc4e1: sub rax, rcx
    rax = v7176;

    // 0x142adc4e4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5992;

    // 0x142adc4eb: or rdx, qword ptr [rbp - 0x50]
    rdx = v7188;

    // 0x142adc4ef: imul rdx, rax
    rdx = t210;

    // 0x142adc4f3: sub r9, rcx
    r9 = v7037;

    // 0x142adc4f6: sub r9, rdx
    r9 = t211;

    // 0x142adc4fe: add r9, rdx
    r9 = v7197;

    // 0x142adc501: add r9, rcx
    r9 = v7221;

    // 0x142adc50a: mov eax, edi
    rax = t194;

    // 0x142adc50c: and eax, r13d
    rax = t212;

    // 0x142adc50f: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4357;

    // 0x142adc516: lea edx, [rcx + rdi]
    rdx = t213;

    // 0x142adc519: and edx, r13d
    rdx = t214;

    // 0x142adc51c: mov r10, rcx
    r10 = v7249;

    // 0x142adc51f: mov r8, rcx
    r8 = v7249;

    // 0x142adc526: shr edi, 0x1e
    rdi = t215;

    // 0x142adc52d: seta bl
    rbx = t216;

    // 0x142adc530: add r10d, ebx
    r10 = t217;

    // 0x142adc533: lea eax, [r10 + rdi]
    rax = t218;

    // 0x142adc537: and r13d, eax
    r13 = t219;

    // 0x142adc53a: shl rax, 0x1e
    rax = t220;

    // 0x142adc53e: or rdx, rax
    rdx = t221;

    // 0x142adc548: mov r13, qword ptr [rbp - 0x70]
    r13 = v6187;

    // 0x142adc54c: mov rax, qword ptr [rbp - 0xa8]
    rax = v2820;

    // 0x142adc55a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6065;

    // 0x142adc562: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6494;

    // 0x142adc56a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6571;

    // 0x142adc575: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6906;

    // 0x142adc5a3: mov r12, rax
    r12 = v7349;

    // 0x142adc5a6: seta al
    rax = t222;

    // 0x142adc5b0: sete cl
    rcx = t223;

    // 0x142adc5b3: and bl, cl
    rbx = t224;

    // 0x142adc5b5: or bl, al
    rbx = t225;

    // 0x142adc5b7: add bl, r8b
    rbx = t225;

    // 0x142adc5c4: and rax, rdx
    rax = t226;

    // 0x142adc5c7: add rax, qword ptr [rbp - 0x178]
    rax = t227;

    // 0x142adc5ce: movzx ecx, bl
    rcx = t228;

    // 0x142adc5d1: shl rcx, 0x3c
    rcx = t229;

    // 0x142adc5d5: add rax, rcx
    rax = t230;

    // 0x142adc5d8: mov r9, qword ptr [rbp - 0x48]
    r9 = v5863;

    // 0x142adc5e0: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3333;

    // 0x142adc5e7: sub rdx, rax
    rdx = v7557;

    // 0x142adc5ea: add rax, qword ptr [rbp - 0x188]
    rax = v3280;

    // 0x142adc5fb: add rcx, rax
    rcx = t231;

    // 0x142adc5fe: mov r8, qword ptr [rbp - 0x50]
    r8 = v5393;

    // 0x142adc606: add rcx, rdx
    rcx = v7577;

    // 0x142adc611: mov eax, dword ptr [rbp - 0x94]
    rax = t232;

    // 0x142adc61d: mov ebx, dword ptr [rbp - 0x98]
    rbx = t233;

    // 0x142adc623: and ebx, dword ptr [rbp - 0x9c]
    rbx = t234;

    // 0x142adc62b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3267;

    // 0x142adc632: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3394;

    // 0x142adc649: mov rsi, rcx
    rsi = v7642;

    // 0x142adc64c: add rax, qword ptr [rbp - 0x138]
    rax = t235;

    // 0x142adc653: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4762;

    // 0x142adc660: mov ecx, eax
    rcx = t236;

    // 0x142adc662: sub ecx, edx
    rcx = t237;

    // 0x142adc664: add ecx, 0x70f794b3
    rcx = t238;

    // 0x142adc69f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4834;

    // 0x142adc6a8: shr rax, 0x20
    rax = t239;

    // 0x142adc6ac: sub eax, esi
    rax = t240;

    // 0x142adc6dc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4510;

    // 0x142adc6e0: imul rax, rcx
    rax = t241;

    // 0x142adc6ee: imul rdx, rcx
    rdx = t242;

    // 0x142adc6fc: add rcx, rdx
    rcx = t243;

    // 0x142adc703: sub rdx, rcx
    rdx = v7865;

    // 0x142adc710: add rsi, rdx
    rsi = t244;

    // 0x142adc718: sub rdx, rsi
    rdx = v7883;

    // 0x142adc725: add rdi, rdx
    rdi = t245;

    // 0x142adc72c: sub rdx, rdi
    rdx = v7905;

    // 0x142adc739: add r8, rdx
    r8 = t246;

    // 0x142adc741: sub rdx, r8
    rdx = v7927;

    // 0x142adc74e: add r9, rdx
    r9 = t247;

    // 0x142adc759: add rax, r10
    rax = t248;

    // 0x142adc75c: add rax, rcx
    rax = v7971;

    // 0x142adc75f: add rax, rsi
    rax = v7979;

    // 0x142adc762: add rax, rdi
    rax = v7987;

    // 0x142adc765: add rax, r8
    rax = v7995;

    // 0x142adc768: add rax, r9
    rax = v8003;

    // 0x142adc775: add rcx, rax
    rcx = t249;

    // 0x142adc778: add rcx, r13
    rcx = t250;

    // 0x142adc782: pop rbp
    rbp = v2057;

    // 0x14042ca09: mov rsp, r12
    rsp = v7480;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6416;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7373;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7386;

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
    r9 = v7412;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6997;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7074;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7125;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7168;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7229;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8069;

    // 0x14014ff7b: mov rax, rcx
    rax = v8063;

    // 0x14014ff88: mov r10, rsi
    r10 = v8197;

    // 0x14014ff8b: imul r10, r8
    r10 = t251;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8205;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t252;

    // 0x14014ff96: mov rcx, r10
    rcx = v8205;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t253;

    // 0x14014ff9d: shr rbx, cl
    rbx = t254;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8119;

    // 0x14014ffa3: xor rbx, r10
    rbx = t255;

    // 0x14014ffa6: imul rbx, r8
    rbx = t256;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t257;

    // 0x14014ffad: shl rax, 0x30
    rax = t258;

    // 0x14014ffb1: or rax, r9
    rax = t259;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t260;

    // 0x14014ffc9: neg rcx
    rcx = t261;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t262;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t263;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t264;

    // 0x14014fff8: imul rdx, rbx
    rdx = t265;

    // 0x140150003: sub r9, rdx
    r9 = t266;

    // 0x140150006: mov rdx, rax
    rdx = v8261;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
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
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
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
    *(uint8_t*)0x7fff001feecf = t288;
    *(uint8_t*)0x7fff001feece = t289;
    *(uint8_t*)0x7fff001feecd = t290;
    *(uint8_t*)0x7fff001feecc = t291;
    *(uint8_t*)0x7fff001feecb = t292;
    *(uint8_t*)0x7fff001feeca = t293;
    *(uint8_t*)0x7fff001feec9 = t294;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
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
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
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
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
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
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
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

    // 0x140416018: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14281946c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14281947a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14281948f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142adb6a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142adb6c0: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x142adb6db: cmp r12, rax
    *(bytes<0>*)<sym> = 0x59ed18d02d085fc7;

    // 0x142adb6e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2841;

    // 0x142adb6f7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x59ed18d02d085fc8;

    // 0x142adb700: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2873;

    // 0x142adb73f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x47ebe38b4ad38364;

    // 0x142adb766: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t351;
    *(uint8_t*)0x7fff001fedde = t352;
    *(uint8_t*)0x7fff001feddd = t353;
    *(uint8_t*)0x7fff001feddc = t354;
    *(uint8_t*)0x7fff001feddb = t355;
    *(uint8_t*)0x7fff001fedda = t356;
    *(uint8_t*)0x7fff001fedd9 = t357;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x142adb7c8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t358;
    *(uint8_t*)0x7fff001fedfe = t359;
    *(uint8_t*)0x7fff001fedfd = t360;
    *(uint8_t*)0x7fff001fedfc = t361;
    *(uint8_t*)0x7fff001fedfb = t362;
    *(uint8_t*)0x7fff001fedfa = t363;
    *(uint8_t*)0x7fff001fedf9 = t364;
    *(uint64_t*)0x7fff001fedf8 = v3094;

    // 0x142adb800: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t365;
    *(uint8_t*)0x7fff001fed6e = t366;
    *(uint8_t*)0x7fff001fed6d = t367;
    *(uint8_t*)0x7fff001fed6c = t368;
    *(uint8_t*)0x7fff001fed6b = t369;
    *(uint8_t*)0x7fff001fed6a = t370;
    *(uint8_t*)0x7fff001fed69 = t371;
    *(uint64_t*)0x7fff001fed68 = v3120;

    // 0x142adb80d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t372;
    *(uint8_t*)0x7fff001fee1e = t373;
    *(uint8_t*)0x7fff001fee1d = t374;
    *(uint8_t*)0x7fff001fee1c = t375;
    *(uint8_t*)0x7fff001fee1b = t376;
    *(uint8_t*)0x7fff001fee1a = t377;
    *(uint8_t*)0x7fff001fee19 = t378;
    *(uint64_t*)0x7fff001fee18 = v3182;

    // 0x142adb815: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3201;

    // 0x142adb820: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t379;
    *(uint8_t*)0x7fff001fecc6 = t380;
    *(uint8_t*)0x7fff001fecc5 = t381;
    *(uint8_t*)0x7fff001fecc4 = t382;
    *(uint8_t*)0x7fff001fecc3 = t383;
    *(uint8_t*)0x7fff001fecc2 = t384;
    *(uint8_t*)0x7fff001fecc1 = t385;
    *(uint64_t*)0x7fff001fecc0 = v3216;

    // 0x142adb831: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v3241;

    // 0x142adb83b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xae;
    *(uint8_t*)0x7fff001fed66 = 0xbd;
    *(uint8_t*)0x7fff001fed65 = 0xe5;
    *(uint8_t*)0x7fff001fed64 = 0xcb;
    *(uint8_t*)0x7fff001fed63 = 0x5d;
    *(uint8_t*)0x7fff001fed62 = 0x65;
    *(uint8_t*)0x7fff001fed61 = 0xf7;
    *(uint64_t*)0x7fff001fed60 = v3267;

    // 0x142adb845: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t393;
    *(uint8_t*)0x7fff001fecae = t394;
    *(uint8_t*)0x7fff001fecad = t395;
    *(uint8_t*)0x7fff001fecac = t396;
    *(uint8_t*)0x7fff001fecab = t397;
    *(uint8_t*)0x7fff001fecaa = t398;
    *(uint8_t*)0x7fff001feca9 = t399;
    *(uint64_t*)0x7fff001feca8 = v3280;

    // 0x142adb859: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t400;
    *(uint8_t*)0x7fff001fecbe = t401;
    *(uint8_t*)0x7fff001fecbd = t402;
    *(uint8_t*)0x7fff001fecbc = t403;
    *(uint8_t*)0x7fff001fecbb = t404;
    *(uint8_t*)0x7fff001fecba = t405;
    *(uint8_t*)0x7fff001fecb9 = t406;
    *(uint64_t*)0x7fff001fecb8 = v3301;

    // 0x142adb867: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x142adb871: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t407;
    *(uint8_t*)0x7fff001fecb6 = t408;
    *(uint8_t*)0x7fff001fecb5 = t409;
    *(uint8_t*)0x7fff001fecb4 = t410;
    *(uint8_t*)0x7fff001fecb3 = t411;
    *(uint8_t*)0x7fff001fecb2 = t412;
    *(uint8_t*)0x7fff001fecb1 = t413;
    *(uint64_t*)0x7fff001fecb0 = v3333;

    // 0x142adb88f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdb3677bb72cbb851;

    // 0x142adb8a2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdb3677bb72cbb852;

    // 0x142adb8f9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3394;

    // 0x142adb91b: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3530;

    // 0x142adb942: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3392;

    // 0x142adb98b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3688;

    // 0x142adba01: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3674;

    // 0x142adba7b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3962;

    // 0x142adbaae: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xb2;
    *(uint8_t*)0x7fff001fecd6 = 0xfb;
    *(uint8_t*)0x7fff001fecd5 = 0xac;
    *(uint8_t*)0x7fff001fecd4 = 0x33;
    *(uint8_t*)0x7fff001fecd3 = 0xef;
    *(uint8_t*)0x7fff001fecd2 = 0xe7;
    *(uint8_t*)0x7fff001fecd1 = 0x14;
    *(uint64_t*)0x7fff001fecd0 = v4031;

    // 0x142adbb0b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4138;

    // 0x142adbb57: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4227;

    // 0x142adbba5: cmp r15, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x142adbbac: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4338;

    // 0x142adbbf1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t415;
    *(uint8_t*)0x7fff001fedbe = t416;
    *(uint8_t*)0x7fff001fedbd = t417;
    *(uint8_t*)0x7fff001fedbc = t418;
    *(uint8_t*)0x7fff001fedbb = t419;
    *(uint8_t*)0x7fff001fedba = t420;
    *(uint8_t*)0x7fff001fedb9 = t421;
    *(uint64_t*)0x7fff001fedb8 = v4401;

    // 0x142adbbf9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t426;
    *(uint8_t*)0x7fff001fedf2 = t427;
    *(uint8_t*)0x7fff001fedf1 = t428;
    *(uint64_t*)0x7fff001fedf0 = v4414;

    // 0x142adbc01: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t429;
    *(uint8_t*)0x7fff001fed16 = t430;
    *(uint8_t*)0x7fff001fed15 = t431;
    *(uint8_t*)0x7fff001fed14 = t432;
    *(uint8_t*)0x7fff001fed13 = t433;
    *(uint8_t*)0x7fff001fed12 = t434;
    *(uint8_t*)0x7fff001fed11 = t435;
    *(uint64_t*)0x7fff001fed10 = v4427;

    // 0x142adbc0f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t436;
    *(uint8_t*)0x7fff001fedfe = t437;
    *(uint8_t*)0x7fff001fedfd = t438;
    *(uint8_t*)0x7fff001fedfc = t439;
    *(uint8_t*)0x7fff001fedfb = t440;
    *(uint8_t*)0x7fff001fedfa = t441;
    *(uint8_t*)0x7fff001fedf9 = t442;
    *(uint64_t*)0x7fff001fedf8 = v4440;

    // 0x142adbc1a: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4453;

    // 0x142adbc28: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t443;
    *(uint8_t*)0x7fff001fed86 = t444;
    *(uint8_t*)0x7fff001fed85 = t445;
    *(uint8_t*)0x7fff001fed84 = t446;
    *(uint8_t*)0x7fff001fed83 = t447;
    *(uint8_t*)0x7fff001fed82 = t448;
    *(uint8_t*)0x7fff001fed81 = t449;
    *(uint64_t*)0x7fff001fed80 = v4466;

    // 0x142adbc36: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t450;
    *(uint8_t*)0x7fff001fecce = t451;
    *(uint8_t*)0x7fff001feccd = t452;
    *(uint8_t*)0x7fff001feccc = t453;
    *(uint8_t*)0x7fff001feccb = t454;
    *(uint8_t*)0x7fff001fecca = t455;
    *(uint8_t*)0x7fff001fecc9 = t456;
    *(uint64_t*)0x7fff001fecc8 = v4479;

    // 0x142adbc49: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001feca7 = t457;
    *(uint8_t*)0x7fff001feca6 = t458;
    *(uint8_t*)0x7fff001feca5 = t459;
    *(uint8_t*)0x7fff001feca4 = t460;
    *(uint8_t*)0x7fff001feca3 = t461;
    *(uint8_t*)0x7fff001feca2 = t462;
    *(uint8_t*)0x7fff001feca1 = t463;
    *(uint64_t*)0x7fff001feca0 = v4494;

    // 0x142adbc4d: and r15d, r10d
    *(bytes<0>*)<sym> = t464;

    // 0x142adbc50: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t465;
    *(uint8_t*)0x7fff001fee06 = t466;
    *(uint8_t*)0x7fff001fee05 = t467;
    *(uint8_t*)0x7fff001fee04 = t468;
    *(uint8_t*)0x7fff001fee03 = t469;
    *(uint8_t*)0x7fff001fee02 = t470;
    *(uint8_t*)0x7fff001fee01 = t471;
    *(uint64_t*)0x7fff001fee00 = v4510;

    // 0x142adbce3: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v4357;

    // 0x142adbd32: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4781;

    // 0x142adbd64: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142adbd6d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4834;

    // 0x142adbd9d: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xe9;
    *(uint8_t*)0x7fff001fedb6 = 0x30;
    *(uint8_t*)0x7fff001fedb5 = 0x49;
    *(uint8_t*)0x7fff001fedb4 = 0x46;
    *(uint8_t*)0x7fff001fedb3 = 0x5b;
    *(uint8_t*)0x7fff001fedb2 = 0x95;
    *(uint8_t*)0x7fff001fedb1 = 0xe3;
    *(uint64_t*)0x7fff001fedb0 = v4903;

    // 0x142adbe1c: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x39;
    *(uint8_t*)0x7fff001fedae = 0x51;
    *(uint8_t*)0x7fff001fedad = 0xe7;
    *(uint8_t*)0x7fff001fedac = 0x52;
    *(uint8_t*)0x7fff001fedab = 0xda;
    *(uint8_t*)0x7fff001fedaa = 0x5c;
    *(uint8_t*)0x7fff001feda9 = 0x5d;
    *(uint64_t*)0x7fff001feda8 = v4762;

    // 0x142adbe40: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5099;

    // 0x142adbe57: cmp r8, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x142adbe5e: mov r10d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x142adbe61: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t474;
    *(uint32_t*)0x7fff001fed94 = t473;

    // 0x142adbea8: cmp r8, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x142adbebd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5240;

    // 0x142adbed2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5255;

    // 0x142adbedd: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t476;
    *(uint32_t*)0x7fff001fed9c = t477;

    // 0x142adbef0: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t478;
    *(uint8_t*)0x7fff001fed1e = t479;
    *(uint8_t*)0x7fff001fed1d = t480;
    *(uint8_t*)0x7fff001fed1c = t481;
    *(uint8_t*)0x7fff001fed1b = t482;
    *(uint8_t*)0x7fff001fed1a = t483;
    *(uint8_t*)0x7fff001fed19 = t484;
    *(uint64_t*)0x7fff001fed18 = v4824;

    // 0x142adbf1d: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5330;

    // 0x142adbf35: cmp r9, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x142adbf40: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t486;
    *(uint32_t*)0x7fff001fed98 = t487;

    // 0x142adbf46: mov r11d, esi
    *(bytes<0>*)<sym> = t477;

    // 0x142adbf49: and r11d, edx
    *(bytes<0>*)<sym> = t488;

    // 0x142adbf7e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t489;
    *(uint8_t*)0x7fff001fecfe = t490;
    *(uint8_t*)0x7fff001fecfd = t491;
    *(uint8_t*)0x7fff001fecfc = t492;
    *(uint8_t*)0x7fff001fecfb = t493;
    *(uint8_t*)0x7fff001fecfa = t494;
    *(uint8_t*)0x7fff001fecf9 = t495;
    *(uint64_t*)0x7fff001fecf8 = v5451;

    // 0x142adbf88: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t496;
    *(uint8_t*)0x7fff001fed56 = t497;
    *(uint8_t*)0x7fff001fed55 = t498;
    *(uint8_t*)0x7fff001fed54 = t499;
    *(uint8_t*)0x7fff001fed53 = t500;
    *(uint8_t*)0x7fff001fed52 = t501;
    *(uint8_t*)0x7fff001fed51 = t502;
    *(uint64_t*)0x7fff001fed50 = v5097;

    // 0x142adbf92: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5112;

    // 0x142adc094: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5780;

    // 0x142adc0c0: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5826;

    // 0x142adc0e9: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5393;

    // 0x142adc0f0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5895;

    // 0x142adc0fd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5915;

    // 0x142adc118: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5863;

    // 0x142adc123: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t503;
    *(uint8_t*)0x7fff001fed3e = t504;
    *(uint8_t*)0x7fff001fed3d = t505;
    *(uint8_t*)0x7fff001fed3c = t506;
    *(uint8_t*)0x7fff001fed3b = t469;
    *(uint8_t*)0x7fff001fed3a = t470;
    *(uint8_t*)0x7fff001fed39 = t471;
    *(uint64_t*)0x7fff001fed38 = v5963;

    // 0x142adc12d: and ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x142adc12f: and ecx, 1
    *(bytes<0>*)<sym> = t508;

    // 0x142adc132: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t509;
    *(uint8_t*)0x7fff001fed2e = t510;
    *(uint8_t*)0x7fff001fed2d = t511;
    *(uint8_t*)0x7fff001fed2c = t512;
    *(uint8_t*)0x7fff001fed2b = t513;
    *(uint8_t*)0x7fff001fed2a = t514;
    *(uint8_t*)0x7fff001fed29 = t515;
    *(uint64_t*)0x7fff001fed28 = v5992;

    // 0x142adc16e: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t516;
    *(uint8_t*)0x7fff001fedde = t517;
    *(uint8_t*)0x7fff001feddd = t518;
    *(uint8_t*)0x7fff001feddc = t519;
    *(uint8_t*)0x7fff001feddb = t520;
    *(uint8_t*)0x7fff001fedda = t521;
    *(uint8_t*)0x7fff001fedd9 = t522;
    *(uint64_t*)0x7fff001fedd8 = v6065;

    // 0x142adc1bb: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5854;

    // 0x142adc1c9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t523;
    *(uint8_t*)0x7fff001fedc6 = t524;
    *(uint8_t*)0x7fff001fedc5 = t525;
    *(uint8_t*)0x7fff001fedc4 = t526;
    *(uint8_t*)0x7fff001fedc3 = t527;
    *(uint8_t*)0x7fff001fedc2 = t528;
    *(uint8_t*)0x7fff001fedc1 = t529;
    *(uint64_t*)0x7fff001fedc0 = v6187;

    // 0x142adc259: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6394;

    // 0x142adc2ae: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t530;
    *(uint8_t*)0x7fff001fedce = t531;
    *(uint8_t*)0x7fff001fedcd = t532;
    *(uint8_t*)0x7fff001fedcc = t533;
    *(uint8_t*)0x7fff001fedcb = t534;
    *(uint8_t*)0x7fff001fedca = t535;
    *(uint8_t*)0x7fff001fedc9 = t536;
    *(uint64_t*)0x7fff001fedc8 = v6494;

    // 0x142adc2f8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t537;
    *(uint8_t*)0x7fff001fedd6 = t538;
    *(uint8_t*)0x7fff001fedd5 = t539;
    *(uint8_t*)0x7fff001fedd4 = t540;
    *(uint8_t*)0x7fff001fedd3 = t541;
    *(uint8_t*)0x7fff001fedd2 = t542;
    *(uint8_t*)0x7fff001fedd1 = t543;
    *(uint64_t*)0x7fff001fedd0 = v6571;

    // 0x142adc31a: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6611;

    // 0x142adc347: or ecx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x142adc349: cmp rdi, r13
    *(bytes<0>*)<sym> = v6644;

    // 0x142adc34c: adc ebx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x142adc351: cmp rdi, rsi
    *(bytes<0>*)<sym> = t546;

    // 0x142adc354: sbb ebx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x142adc38c: or edi, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x142adc38f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142adc392: adc edx, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x142adc398: cmp r8, r14
    *(bytes<0>*)<sym> = t549;

    // 0x142adc39b: sbb edx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x142adc3ae: mov edi, dword ptr [rax + rcx]
    *(bytes<0>*)<sym> = t551;

    // 0x142adc3de: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t552;
    *(uint8_t*)0x7fff001fedfe = t553;
    *(uint8_t*)0x7fff001fedfd = t554;
    *(uint8_t*)0x7fff001fedfc = t555;
    *(uint8_t*)0x7fff001fedfb = t556;
    *(uint8_t*)0x7fff001fedfa = t557;
    *(uint8_t*)0x7fff001fedf9 = t558;
    *(uint64_t*)0x7fff001fedf8 = v6906;

    // 0x142adc50c: and eax, r13d
    *(bytes<0>*)<sym> = t559;

    // 0x142adc516: lea edx, [rcx + rdi]
    *(bytes<0>*)<sym> = t560;

    // 0x142adc519: and edx, r13d
    *(bytes<0>*)<sym> = t561;

    // 0x142adc526: shr edi, 0x1e
    *(bytes<0>*)<sym> = t562;

    // 0x142adc52b: cmp eax, edx
    *(bytes<0>*)<sym> = t563;

    // 0x142adc530: add r10d, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x142adc533: lea eax, [r10 + rdi]
    *(bytes<0>*)<sym> = t565;

    // 0x142adc537: and r13d, eax
    *(bytes<0>*)<sym> = t566;

    // 0x142adc545: cmp edi, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x142adc553: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t568;
    *(uint8_t*)0x7fff001fee46 = t569;
    *(uint8_t*)0x7fff001fee45 = t570;
    *(uint8_t*)0x7fff001fee44 = t571;
    *(uint8_t*)0x7fff001fee43 = t572;
    *(uint8_t*)0x7fff001fee42 = t573;
    *(uint8_t*)0x7fff001fee41 = t574;
    *(uint64_t*)0x7fff001fee40 = v7347;

    // 0x142adc556: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
    *(uint64_t*)0x7fff001fee48 = v6416;

    // 0x142adc55e: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v7373;

    // 0x142adc566: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t589;
    *(uint8_t*)0x7fff001fee96 = t590;
    *(uint8_t*)0x7fff001fee95 = t591;
    *(uint8_t*)0x7fff001fee94 = t592;
    *(uint8_t*)0x7fff001fee93 = t593;
    *(uint8_t*)0x7fff001fee92 = t594;
    *(uint8_t*)0x7fff001fee91 = t595;
    *(uint64_t*)0x7fff001fee90 = v7386;

    // 0x142adc56e: mov qword ptr [rax + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t596;
    *(uint8_t*)0x7fff001feeee = t597;
    *(uint8_t*)0x7fff001feeed = t598;
    *(uint8_t*)0x7fff001feeec = t599;
    *(uint8_t*)0x7fff001feeeb = t600;
    *(uint8_t*)0x7fff001feeea = t601;
    *(uint8_t*)0x7fff001feee9 = t602;
    *(uint64_t*)0x7fff001feee8 = v7399;

    // 0x142adc579: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t603;
    *(uint8_t*)0x7fff001fef2e = t604;
    *(uint8_t*)0x7fff001fef2d = t605;
    *(uint8_t*)0x7fff001fef2c = t606;
    *(uint8_t*)0x7fff001fef2b = t607;
    *(uint8_t*)0x7fff001fef2a = t608;
    *(uint8_t*)0x7fff001fef29 = t609;
    *(uint64_t*)0x7fff001fef28 = v7412;

    // 0x142adc580: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6997;

    // 0x142adc587: mov qword ptr [rax + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t610;
    *(uint8_t*)0x7fff001fef3e = t611;
    *(uint8_t*)0x7fff001fef3d = t612;
    *(uint8_t*)0x7fff001fef3c = t613;
    *(uint8_t*)0x7fff001fef3b = t614;
    *(uint8_t*)0x7fff001fef3a = t615;
    *(uint8_t*)0x7fff001fef39 = t616;
    *(uint64_t*)0x7fff001fef38 = v7074;

    // 0x142adc58e: mov qword ptr [rax + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t617;
    *(uint8_t*)0x7fff001fef66 = t618;
    *(uint8_t*)0x7fff001fef65 = t619;
    *(uint8_t*)0x7fff001fef64 = t620;
    *(uint8_t*)0x7fff001fef63 = t621;
    *(uint8_t*)0x7fff001fef62 = t622;
    *(uint8_t*)0x7fff001fef61 = t623;
    *(uint64_t*)0x7fff001fef60 = v7125;

    // 0x142adc595: mov qword ptr [rax + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t624;
    *(uint8_t*)0x7fff001fef96 = t625;
    *(uint8_t*)0x7fff001fef95 = t626;
    *(uint8_t*)0x7fff001fef94 = t627;
    *(uint8_t*)0x7fff001fef93 = t628;
    *(uint8_t*)0x7fff001fef92 = t629;
    *(uint8_t*)0x7fff001fef91 = t630;
    *(uint64_t*)0x7fff001fef90 = v7168;

    // 0x142adc59c: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t631;
    *(uint8_t*)0x7fff001fefb6 = t632;
    *(uint8_t*)0x7fff001fefb5 = t633;
    *(uint8_t*)0x7fff001fefb4 = t634;
    *(uint8_t*)0x7fff001fefb3 = t635;
    *(uint8_t*)0x7fff001fefb2 = t636;
    *(uint8_t*)0x7fff001fefb1 = t637;
    *(uint64_t*)0x7fff001fefb0 = v7229;

    // 0x142adc5a9: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t638;

    // 0x142adc5ce: movzx ecx, bl
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x142adc609: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v7591;

    // 0x142adc611: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t477;

    // 0x142adc61d: mov ebx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t487;

    // 0x142adc623: and ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t648;

    // 0x142adc660: mov ecx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x142adc662: sub ecx, edx
    *(bytes<0>*)<sym> = t650;

    // 0x142adc664: add ecx, 0x70f794b3
    *(bytes<0>*)<sym> = t651;

    // 0x142adc675: mov dword ptr [r12 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0xedd7e30;

    // 0x142adc6ac: sub eax, esi
    *(bytes<0>*)<sym> = t652;

    // 0x142adc6b3: mov dword ptr [r12 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x40427dea;

    // 0x142adc6ca: mov dword ptr [r12 + 0x1a8], edx
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x14042ca0c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x14042ca11;

    // 0x14042ca19: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x14042ca1d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v8075;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint8_t*)0x7fff001fefe9 = t666;
    *(uint64_t*)0x7fff001fefe8 = v8083;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t667;
    *(uint8_t*)0x7fff001fefe6 = t668;
    *(uint8_t*)0x7fff001fefe5 = t669;
    *(uint8_t*)0x7fff001fefe4 = t670;
    *(uint8_t*)0x7fff001fefe3 = t671;
    *(uint8_t*)0x7fff001fefe2 = t672;
    *(uint8_t*)0x7fff001fefe1 = t673;
    *(uint64_t*)0x7fff001fefe0 = v8115;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t674;
    *(uint8_t*)0x7fff001fefde = t675;
    *(uint8_t*)0x7fff001fefdd = t676;
    *(uint8_t*)0x7fff001fefdc = t677;
    *(uint8_t*)0x7fff001fefdb = t678;
    *(uint8_t*)0x7fff001fefda = t679;
    *(uint8_t*)0x7fff001fefd9 = t680;
    *(uint64_t*)0x7fff001fefd8 = v8113;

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
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;
```
