# Devirtualized pseudocode — chain adll_182225683

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182225683` |
| seed | `0x42e17c937e4e97a9` |
| insns_emulated | `1004` |
| expected_insns | `913` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 889 |
| raw mem_writes | 1230 |
| stmts after lifting | 2119 |
| constant-only writes before fold | 1079 |
| constant-only writes after fold  | 1079 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 498 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x895fc2d7c8d6b42c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = concat(extract<63:8>(v2665), 0x0)
    t3 = (v2899 ^ v2897)
    t4 = (v2903 * v2897)
    t5 = (v2914 >> 0x3c)
    t6 = (v2923 >> 0x20)
    t7 = (v2925 >> (zext<64>(extract<7:0>(v2916)) & 0x3f))
    t8 = (v2932 ^ v2910)
    t9 = (v2939 * v2897)
   t10 = (v2952 ^ v2950)
   t11 = (v2956 * v2950)
   t12 = (v2967 >> 0x3c)
   t13 = (v2976 >> 0x20)
   t14 = (v2978 >> (zext<64>(extract<7:0>(v2969)) & 0x3f))
   t15 = (v2985 ^ v2963)
   t16 = (v2992 * v2950)
   t17 = (v2999 ^ v2946)
   t18 = (v3012 ^ v3003)
   t19 = (v3023 ^ v3021)
   t20 = (v3038 * v3021)
   t21 = (v3049 >> 0x3c)
   t22 = (v3058 >> 0x20)
   t23 = (v3060 >> (zext<64>(extract<7:0>(v3051)) & 0x3f))
   t24 = (v3067 ^ v3045)
   t25 = zext<?>(v3081)
   t26 = concat(extract<63:8>(v3082), 0x0)
   t27 = (v3074 * v3021)
   t28 = (v3091 ^ v3010)
   t29 = (v3113 ^ v3095)
   t30 = (v3115 | v3014)
   t31 = concat(0x0, ((v3140 == 1) ? 0x1 : 0x0))
   t32 = (v3146 ^ v3144)
   t33 = (v3148 * v3144)
   t34 = (v3159 >> 0x3c)
   t35 = (v3168 >> 0x20)
   t36 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t37 = (v3177 ^ v3155)
   t38 = (v3184 * v3144)
   t39 = (v3191 ^ v3010)
   t40 = concat(0x0, ((v3210 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3216)
   t42 = (v3481 + v3313)
   t43 = (v3489 + v3504)
   t44 = (v3523 * v3217)
   t45 = (v3546 - v3531)
   t46 = (v3380 + v3548)
   t47 = (v3382 + v3442)
   t48 = (v3698 - v3700)
   t49 = (v4105 * v3287)
   t50 = (v4122 - v4101)
   t51 = (v3669 - v4238)
   t52 = (v4240 - v4267)
   t53 = (v4282 + v4274)
   t54 = (v4267 + v4238)
   t55 = (v4308 ^ v4306)
   t56 = (v4310 * v4306)
   t57 = (v4321 >> 0x3c)
   t58 = (v4330 >> 0x20)
   t59 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t60 = (v4339 ^ v4317)
   t61 = (v4365 * v4306)
   t62 = (v4372 ^ v3010)
   t63 = (v4657 + v4376)
   t64 = (v4659 * v3217)
   t65 = (v4691 - v4667)
   t66 = (v4714 + v4667)
   t67 = (v4800 - v4807)
   t68 = (v4823 + v4815)
   t69 = (v5113 - v4837)
   t70 = (v5240 - v5115)
   t71 = (v5242 - v5138)
   t72 = (v5260 + v5252)
   t73 = (v5274 ^ v5270)
   t74 = (v5276 * v5270)
   t75 = (v5287 >> 0x3c)
   t76 = (v5296 >> 0x20)
   t77 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t78 = (v5314 ^ v5312)
   t79 = (v5316 * v5312)
   t80 = (v5327 >> 0x3c)
   t81 = (v5336 >> 0x20)
   t82 = (v5338 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
   t83 = (v5305 ^ v5283)
   t84 = (v5352 * v5270)
   t85 = (v5345 ^ v5323)
   t86 = (v5363 * v5312)
   t87 = (v5359 ^ v5370)
   t88 = (v5381 ^ v5374)
   t89 = (v5392 ^ v5390)
   t90 = (v5394 * v5390)
   t91 = (v5405 >> 0x3c)
   t92 = (v5414 >> 0x20)
   t93 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
   t94 = (v5423 ^ v5401)
   t95 = (v5430 * v5390)
   t96 = (v5437 ^ v5370)
   t97 = (v5448 ^ v5441)
   t98 = (v5459 ^ v5457)
   t99 = (v5461 * v5457)
  t100 = (v5472 >> 0x3c)
  t101 = (v5481 >> 0x20)
  t102 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
  t103 = (v5450 | v5383)
  t104 = (v5490 ^ v5468)
  t105 = (v5504 * v5457)
  t106 = (v5511 ^ v5370)
  t107 = (v5522 ^ v5515)
  t108 = (v5548 + v5250)
  t109 = (v5558 - v5550)
  t110 = (v5524 | v5497)
  t111 = concat(0x0, ((v5597 == 1) ? 0x1 : 0x0))
  t112 = (v5272 ^ v5620)
  t113 = (v5622 * v5620)
  t114 = (v5633 >> 0x3c)
  t115 = (v5642 >> 0x20)
  t116 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t117 = (v5651 ^ v5629)
  t118 = (v5684 * v5620)
  t119 = (v5691 ^ v5370)
  t120 = (v5695 - v5250)
  t121 = (v5702 - v5138)
  t122 = (v5734 + v5726)
  t123 = (v5550 + v3235)
  t124 = (v5760 + v5752)
  t125 = (v5814 + v5812)
  t126 = (v5816 * v5818)
  t127 = (v5841 - v5820)
  t128 = (v5874 - v5820)
  t129 = (v5882 - v5857)
  t130 = (v5898 + v5890)
  t131 = (v5929 - v5927)
  t132 = (v5950 * v5931)
  t133 = (v5952 + v5927)
  t134 = (v5958 - v5956)
  t135 = (v5956 + v5968)
  t136 = (v5968 + v5952)
  t137 = (v5662 - v5991)
  t138 = (v6010 - v5927)
  t139 = (v6026 - v5912)
  t140 = (v6089 * v5818)
  t141 = (v6099 + v6093)
  t142 = (v6093 - v6111)
  t143 = (v6134 + v6126)
  t144 = (v6167 + v6159)
  t145 = (v6208 * v6210)
  t146 = (v6210 + v5837)
  t147 = (v6212 + v5837)
  t148 = (v6256 | v6201)
  t149 = (v6270 * v6216)
  t150 = (v6224 - v6272)
  t151 = (v6216 - v6272)
  t152 = (v6272 + v6242)
  t153 = (v6360 * v6091)
  t154 = (v6366 * v6368)
  t155 = (v6368 - v6374)
  t156 = (v6252 * v6376)
  t157 = (v6374 + v6384)
  t158 = (v6396 - v6388)
  t159 = (v6384 + v6406)
  t160 = (v6376 - v6410)
  t161 = (v6370 - v6388)
  t162 = (v6434 - v6388)
  t163 = (v6388 + v6406)
  t164 = (v6426 - v6406)
  t165 = (v6436 - v6406)
  t166 = (v6543 * v6545)
  t167 = (v6545 + v6551)
  t168 = (v6547 + v6551)
  t169 = (v6263 * v6553)
  t170 = (v6561 - v6587)
  t171 = (v6553 - v6587)
  t172 = (v6587 + v6579)
  t173 = (v6662 + v6660)
  t174 = (v6672 - v6664)
  t175 = (v6674 - v6682)
  t176 = (v6684 + v6692)
  t177 = (v6702 * v3313)
  t178 = (v6704 + v3548)
  t179 = (v6708 - v6660)
  t180 = (v6664 + v6579)
  t181 = (v6716 - v6682)
  t182 = (v6724 + v6682)
  t183 = (v6821 + v6823)
  t184 = (v6827 - v6825)
  t185 = (v6829 - v6837)
  t186 = (v6839 + v6847)
  t187 = (v6868 - v6821)
  t188 = (v6876 - v6823)
  t189 = (v6884 - v6837)
  t190 = (v6916 + v6908)
  t191 = (v6242 + v6825)
  t192 = (v6926 + v6906)
  t193 = (v7001 * v2954)
  t194 = (v7007 - v7009)
  t195 = (v7003 - v7009)
  t196 = (v7029 + v7027)
  t197 = (v7011 - v7027)
  t198 = (v7019 - v7027)
  t199 = (v7150 - v7148)
  t200 = (v7160 + v7152)
  t201 = (v7193 - v7174)
  t202 = (v6159 - v7209)
  t203 = (v7219 + v7211)
  t204 = (v7241 + v7233)
  t205 = (v7174 + v3235)
  t206 = (v7316 + v7308)
  t207 = (v7353 + v7345)
  t208 = (v6362 + v3367)
  t209 = (v7367 + v6111)
  t210 = (v7383 + v7209)
  t211 = (v7423 + v7415)
  t212 = (v7425 + v5774)
  t213 = (v7585 * v7583)
  t214 = (v7591 >> 0x20)
  t215 = (v7600 >> 0x3c)
  t216 = (v7593 >> (zext<64>(extract<7:0>(v7602)) & 0x3f))
  t217 = (v7609 ^ v7587)
  t218 = (v7616 * v7583)
  t219 = (v7623 ^ v7475)
  t220 = (v7634 * v7627)
  t221 = (v7640 ^ v7636)
  t222 = (v7627 * v7657)
  t223 = (v7663 ^ v7659)
  t224 = (v7682 * v7581)
  t225 = extract<127:64>((zext<?>(v7682) * zext<?>(v7581)))
  t226 = extract<63:0>(bvudiv(concat(v7685, v7684), zext<?>(v7485)))
  t227 = extract<63:0>(bvurem(concat(v7685, v7684), zext<?>(v7485)))
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v2053)
  t250 = extract<55:48>(v2053)
  t251 = extract<47:40>(v2053)
  t252 = extract<39:32>(v2053)
  t253 = extract<31:24>(v2053)
  t254 = extract<23:16>(v2053)
  t255 = extract<15:8>(v2053)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2792)
  t306 = extract<55:48>(v2792)
  t307 = extract<47:40>(v2792)
  t308 = extract<39:32>(v2792)
  t309 = extract<31:24>(v2792)
  t310 = extract<23:16>(v2792)
  t311 = extract<15:8>(v2792)
  t312 = extract<63:56>(v2954)
  t313 = extract<55:48>(v2954)
  t314 = extract<47:40>(v2954)
  t315 = extract<39:32>(v2954)
  t316 = extract<31:24>(v2954)
  t317 = extract<23:16>(v2954)
  t318 = extract<15:8>(v2954)
  t319 = extract<31:0>(v2891)
  t320 = extract<63:56>(v3010)
  t321 = extract<55:48>(v3010)
  t322 = extract<47:40>(v3010)
  t323 = extract<39:32>(v3010)
  t324 = extract<31:24>(v3010)
  t325 = extract<23:16>(v3010)
  t326 = extract<15:8>(v3010)
  t327 = (v3195 - v3202)
  t328 = (extract<31:0>(v3214) & extract<31:0>(v3142))
  t329 = extract<63:56>(v3217)
  t330 = extract<55:48>(v3217)
  t331 = extract<47:40>(v3217)
  t332 = extract<39:32>(v3217)
  t333 = extract<31:24>(v3216)
  t334 = extract<23:16>(v3216)
  t335 = extract<15:8>(v3216)
  t336 = extract<63:56>(v3248)
  t337 = extract<55:48>(v3248)
  t338 = extract<47:40>(v3248)
  t339 = extract<39:32>(v3248)
  t340 = extract<31:24>(v3248)
  t341 = extract<23:16>(v3248)
  t342 = extract<15:8>(v3248)
  t343 = extract<63:56>(v3274)
  t344 = extract<55:48>(v3274)
  t345 = extract<47:40>(v3274)
  t346 = extract<39:32>(v3274)
  t347 = extract<31:24>(v3274)
  t348 = extract<23:16>(v3274)
  t349 = extract<15:8>(v3274)
  t350 = extract<63:56>(v3287)
  t351 = extract<55:48>(v3287)
  t352 = extract<47:40>(v3287)
  t353 = extract<39:32>(v3287)
  t354 = extract<31:24>(v3287)
  t355 = extract<23:16>(v3287)
  t356 = extract<15:8>(v3287)
  t357 = extract<63:56>(v3300)
  t358 = extract<55:48>(v3300)
  t359 = extract<47:40>(v3300)
  t360 = extract<39:32>(v3300)
  t361 = extract<31:24>(v3300)
  t362 = extract<23:16>(v3300)
  t363 = extract<15:8>(v3300)
  t364 = extract<63:56>(v3313)
  t365 = extract<55:48>(v3313)
  t366 = extract<47:40>(v3313)
  t367 = extract<39:32>(v3313)
  t368 = extract<31:24>(v3313)
  t369 = extract<23:16>(v3313)
  t370 = extract<15:8>(v3313)
  t371 = extract<63:56>(v3326)
  t372 = extract<55:48>(v3326)
  t373 = extract<47:40>(v3326)
  t374 = extract<39:32>(v3326)
  t375 = extract<31:24>(v3326)
  t376 = extract<23:16>(v3326)
  t377 = extract<15:8>(v3326)
  t378 = extract<63:56>(v3341)
  t379 = extract<55:48>(v3341)
  t380 = extract<47:40>(v3341)
  t381 = extract<39:32>(v3341)
  t382 = extract<31:24>(v3341)
  t383 = extract<23:16>(v3341)
  t384 = extract<15:8>(v3341)
  t385 = extract<63:56>(v3504)
  t386 = extract<55:48>(v3504)
  t387 = extract<47:40>(v3504)
  t388 = extract<39:32>(v3504)
  t389 = extract<31:24>(v3504)
  t390 = extract<23:16>(v3504)
  t391 = extract<15:8>(v3504)
  t392 = extract<63:56>(v3531)
  t393 = extract<55:48>(v3531)
  t394 = extract<47:40>(v3531)
  t395 = extract<39:32>(v3531)
  t396 = extract<31:24>(v3531)
  t397 = extract<23:16>(v3531)
  t398 = extract<15:8>(v3531)
  t399 = extract<63:56>(v3548)
  t400 = extract<55:48>(v3548)
  t401 = extract<47:40>(v3548)
  t402 = extract<39:32>(v3548)
  t403 = extract<31:24>(v3548)
  t404 = extract<23:16>(v3548)
  t405 = extract<15:8>(v3548)
  t406 = extract<63:56>(v3567)
  t407 = extract<55:48>(v3567)
  t408 = extract<47:40>(v3567)
  t409 = extract<39:32>(v3567)
  t410 = extract<31:24>(v3567)
  t411 = extract<23:16>(v3567)
  t412 = extract<15:8>(v3567)
  t413 = extract<63:56>(v3586)
  t414 = extract<55:48>(v3586)
  t415 = extract<47:40>(v3586)
  t416 = extract<39:32>(v3586)
  t417 = extract<31:24>(v3586)
  t418 = extract<23:16>(v3586)
  t419 = extract<15:8>(v3586)
  t420 = extract<63:56>(v4107)
  t421 = extract<55:48>(v4107)
  t422 = extract<47:40>(v4107)
  t423 = extract<39:32>(v4107)
  t424 = extract<31:24>(v4107)
  t425 = extract<23:16>(v4107)
  t426 = extract<15:8>(v4107)
  t427 = extract<63:56>(v4346)
  t428 = extract<55:48>(v4346)
  t429 = extract<47:40>(v4346)
  t430 = extract<39:32>(v4346)
  t431 = extract<31:24>(v4346)
  t432 = extract<23:16>(v4346)
  t433 = extract<15:8>(v4346)
  t434 = extract<63:56>(v4376)
  t435 = extract<55:48>(v4376)
  t436 = extract<47:40>(v4376)
  t437 = extract<39:32>(v4376)
  t438 = extract<31:24>(v4376)
  t439 = extract<23:16>(v4376)
  t440 = extract<15:8>(v4376)
  t441 = extract<63:56>(v5774)
  t442 = extract<55:48>(v5774)
  t443 = extract<47:40>(v5774)
  t444 = extract<39:32>(v5774)
  t445 = extract<31:24>(v5774)
  t446 = extract<23:16>(v5774)
  t447 = extract<15:8>(v5774)
  t448 = extract<63:56>(v5820)
  t449 = extract<55:48>(v5820)
  t450 = extract<47:40>(v5820)
  t451 = extract<39:32>(v5820)
  t452 = extract<31:24>(v5820)
  t453 = extract<23:16>(v5820)
  t454 = extract<15:8>(v5820)
  t455 = extract<63:56>(v5857)
  t456 = extract<55:48>(v5857)
  t457 = extract<47:40>(v5857)
  t458 = extract<39:32>(v5857)
  t459 = extract<31:24>(v5857)
  t460 = extract<23:16>(v5857)
  t461 = extract<15:8>(v5857)
  t462 = extract<63:56>(v5912)
  t463 = extract<55:48>(v5912)
  t464 = extract<47:40>(v5912)
  t465 = extract<39:32>(v5912)
  t466 = extract<31:24>(v5912)
  t467 = extract<23:16>(v5912)
  t468 = extract<15:8>(v5912)
  t469 = extract<63:56>(v5931)
  t470 = extract<55:48>(v5931)
  t471 = extract<47:40>(v5931)
  t472 = extract<39:32>(v5931)
  t473 = extract<31:24>(v5931)
  t474 = extract<23:16>(v5931)
  t475 = extract<15:8>(v5931)
  t476 = extract<63:56>(v5972)
  t477 = extract<55:48>(v5972)
  t478 = extract<47:40>(v5972)
  t479 = extract<39:32>(v5972)
  t480 = extract<31:24>(v5972)
  t481 = extract<23:16>(v5972)
  t482 = extract<15:8>(v5972)
  t483 = extract<63:56>(v5991)
  t484 = extract<55:48>(v5991)
  t485 = extract<47:40>(v5991)
  t486 = extract<39:32>(v5991)
  t487 = extract<31:24>(v5991)
  t488 = extract<23:16>(v5991)
  t489 = extract<15:8>(v5991)
  t490 = extract<63:56>(v6044)
  t491 = extract<55:48>(v6044)
  t492 = extract<47:40>(v6044)
  t493 = extract<39:32>(v6044)
  t494 = extract<31:24>(v6044)
  t495 = extract<23:16>(v6044)
  t496 = extract<15:8>(v6044)
  t497 = extract<63:56>(v6059)
  t498 = extract<55:48>(v6059)
  t499 = extract<47:40>(v6059)
  t500 = extract<39:32>(v6059)
  t501 = extract<31:24>(v6059)
  t502 = extract<23:16>(v6059)
  t503 = extract<15:8>(v6059)
  t504 = extract<63:56>(v6074)
  t505 = extract<55:48>(v6074)
  t506 = extract<47:40>(v6074)
  t507 = extract<39:32>(v6074)
  t508 = extract<31:24>(v6074)
  t509 = extract<23:16>(v6074)
  t510 = extract<15:8>(v6074)
  t511 = extract<63:56>(v6111)
  t512 = extract<55:48>(v6111)
  t513 = extract<47:40>(v6111)
  t514 = extract<39:32>(v6111)
  t515 = extract<31:24>(v6111)
  t516 = extract<23:16>(v6111)
  t517 = extract<15:8>(v6111)
  t518 = extract<63:56>(v6177)
  t519 = extract<55:48>(v6177)
  t520 = extract<47:40>(v6177)
  t521 = extract<39:32>(v6177)
  t522 = extract<31:24>(v6177)
  t523 = extract<23:16>(v6177)
  t524 = extract<15:8>(v6177)
  t525 = extract<63:56>(v6336)
  t526 = extract<55:48>(v6336)
  t527 = extract<47:40>(v6336)
  t528 = extract<39:32>(v6336)
  t529 = extract<31:24>(v6336)
  t530 = extract<23:16>(v6336)
  t531 = extract<15:8>(v6336)
  t532 = extract<63:56>(v6328)
  t533 = extract<55:48>(v6328)
  t534 = extract<47:40>(v6328)
  t535 = extract<39:32>(v6328)
  t536 = extract<31:24>(v6328)
  t537 = extract<23:16>(v6328)
  t538 = extract<15:8>(v6328)
  t539 = extract<63:56>(v6524)
  t540 = extract<55:48>(v6524)
  t541 = extract<47:40>(v6524)
  t542 = extract<39:32>(v6524)
  t543 = extract<31:24>(v6524)
  t544 = extract<23:16>(v6524)
  t545 = extract<15:8>(v6524)
  t546 = extract<63:56>(v6641)
  t547 = extract<55:48>(v6641)
  t548 = extract<47:40>(v6641)
  t549 = extract<39:32>(v6641)
  t550 = extract<31:24>(v6641)
  t551 = extract<23:16>(v6641)
  t552 = extract<15:8>(v6641)
  t553 = extract<63:56>(v6802)
  t554 = extract<55:48>(v6802)
  t555 = extract<47:40>(v6802)
  t556 = extract<39:32>(v6802)
  t557 = extract<31:24>(v6802)
  t558 = extract<23:16>(v6802)
  t559 = extract<15:8>(v6802)
  t560 = extract<63:56>(v6982)
  t561 = extract<55:48>(v6982)
  t562 = extract<47:40>(v6982)
  t563 = extract<39:32>(v6982)
  t564 = extract<31:24>(v6982)
  t565 = extract<23:16>(v6982)
  t566 = extract<15:8>(v6982)
  t567 = extract<63:56>(v7109)
  t568 = extract<55:48>(v7109)
  t569 = extract<47:40>(v7109)
  t570 = extract<39:32>(v7109)
  t571 = extract<31:24>(v7109)
  t572 = extract<23:16>(v7109)
  t573 = extract<15:8>(v7109)
  t574 = extract<63:56>(v7326)
  t575 = extract<55:48>(v7326)
  t576 = extract<47:40>(v7326)
  t577 = extract<39:32>(v7326)
  t578 = extract<31:24>(v7326)
  t579 = extract<23:16>(v7326)
  t580 = extract<15:8>(v7326)
  t581 = extract<63:56>(v7511)
  t582 = extract<55:48>(v7511)
  t583 = extract<47:40>(v7511)
  t584 = extract<39:32>(v7511)
  t585 = extract<31:24>(v7511)
  t586 = extract<23:16>(v7511)
  t587 = extract<15:8>(v7511)
  t588 = extract<63:56>(v7501)
  t589 = extract<55:48>(v7501)
  t590 = extract<47:40>(v7501)
  t591 = extract<39:32>(v7501)
  t592 = extract<31:24>(v7501)
  t593 = extract<23:16>(v7501)
  t594 = extract<15:8>(v7501)
  t595 = extract<63:56>(v7467)
  t596 = extract<55:48>(v7467)
  t597 = extract<47:40>(v7467)
  t598 = extract<39:32>(v7467)
  t599 = extract<31:24>(v7467)
  t600 = extract<23:16>(v7467)
  t601 = extract<15:8>(v7467)
  t602 = (v7523 & v7642)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x180050b9d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18225f65c: mov rbp, rsp
    rbp = v2770;

    // 0x18225f666: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x18225f66b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18225f67a: sub rsi, r8
    rsi = t1;

    // 0x18225f696: mov r15, rcx
    r15 = v2834;

    // 0x18225f6b3: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x18225f6c8: setb bl
    rbx = t2;

    // 0x18225f6d8: mov r9, rcx
    r9 = v2879;

    // 0x18225f6db: mov r10, rcx
    r10 = v2879;

    // 0x18225f6de: xor r9, rax
    r9 = t3;

    // 0x18225f6e1: imul r9, rax
    r9 = t4;

    // 0x18225f6e5: mov rcx, r9
    rcx = v2910;

    // 0x18225f6e8: shr rcx, 0x3c
    rcx = t5;

    // 0x18225f6ec: mov rdx, r9
    rdx = v2910;

    // 0x18225f6ef: shr rdx, 0x20
    rdx = t6;

    // 0x18225f6f3: shr rdx, cl
    rdx = t7;

    // 0x18225f6f6: xor rdx, r9
    rdx = t8;

    // 0x18225f6f9: imul rdx, rax
    rdx = t9;

    // 0x18225f707: mov r9, r10
    r9 = v2901;

    // 0x18225f70a: mov r11, r10
    r11 = v2901;

    // 0x18225f70d: xor r9, rax
    r9 = t10;

    // 0x18225f710: imul r9, rax
    r9 = t11;

    // 0x18225f714: mov rcx, r9
    rcx = v2963;

    // 0x18225f717: shr rcx, 0x3c
    rcx = t12;

    // 0x18225f71b: mov r10, r9
    r10 = v2963;

    // 0x18225f71e: shr r10, 0x20
    r10 = t13;

    // 0x18225f722: shr r10, cl
    r10 = t14;

    // 0x18225f725: xor r10, r9
    r10 = t15;

    // 0x18225f728: imul r10, rax
    r10 = t16;

    // 0x18225f72c: xor r10, rdx
    r10 = t17;

    // 0x18225f72f: mov rdi, rdx
    rdi = v2946;

    // 0x18225f73c: xor r9, r10
    r9 = t18;

    // 0x18225f749: mov r10, r11
    r10 = v2954;

    // 0x18225f74c: mov rdx, r11
    rdx = v2954;

    // 0x18225f753: xor r10, rax
    r10 = t19;

    // 0x18225f756: imul r10, rax
    r10 = t20;

    // 0x18225f75a: mov rcx, r10
    rcx = v3045;

    // 0x18225f75d: shr rcx, 0x3c
    rcx = t21;

    // 0x18225f761: mov r11, r10
    r11 = v3045;

    // 0x18225f764: shr r11, 0x20
    r11 = t22;

    // 0x18225f768: shr r11, cl
    r11 = t23;

    // 0x18225f76b: xor r11, r10
    r11 = t24;

    // 0x18225f76e: mov ecx, ebx
    rcx = t25;

    // 0x18225f770: or cl, r15b
    rcx = t26;

    // 0x18225f773: imul r11, rax
    r11 = t27;

    // 0x18225f777: xor r11, rdi
    r11 = t28;

    // 0x18225f788: xor r10, r11
    r10 = t29;

    // 0x18225f795: or r10, r9
    r10 = t30;

    // 0x18225f798: sete bl
    rbx = t31;

    // 0x18225f7a5: mov r10, rdx
    r10 = v3025;

    // 0x18225f7a8: xor r10, r9
    r10 = t32;

    // 0x18225f7ab: imul r10, r9
    r10 = t33;

    // 0x18225f7af: mov rcx, r10
    rcx = v3155;

    // 0x18225f7b2: shr rcx, 0x3c
    rcx = t34;

    // 0x18225f7b6: mov r11, r10
    r11 = v3155;

    // 0x18225f7b9: shr r11, 0x20
    r11 = t35;

    // 0x18225f7bd: shr r11, cl
    r11 = t36;

    // 0x18225f7c0: xor r11, r10
    r11 = t37;

    // 0x18225f7c3: imul r11, r9
    r11 = t38;

    // 0x18225f7c7: xor r11, rdi
    r11 = t39;

    // 0x18225f7dc: sete dil
    rdi = t40;

    // 0x18225f7e0: and edi, ebx
    rdi = t41;

    // 0x18225f7e9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18225f7f4: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x18225f806: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x18225f80f: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x18225f81b: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x18225f824: mov r10, qword ptr [r12 + 0x68]
    r10 = v2050;

    // 0x18225f830: mov rcx, qword ptr [r12 + 0xd8]
    rcx = v2059;

    // 0x18225f83f: mov rbx, qword ptr [r12 + 0x148]
    rbx = v2484;

    // 0x18225f847: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x18225f853: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x18225f862: mov r13, qword ptr [r12 + 0x190]
    r13 = v2652;

    // 0x18225f871: mov rdx, qword ptr [r12 + 0x118]
    rdx = v2058;

    // 0x18225f879: mov r11, qword ptr [r12 + 0x160]
    r11 = v2048;

    // 0x18225f8aa: mov r8, rbx
    r8 = v3339;

    // 0x18225f8ad: mov r12, rbx
    r12 = v3339;

    // 0x18225f8ba: mov rax, r8
    rax = v3432;

    // 0x18225f8f3: add r8, r10
    r8 = t42;

    // 0x18225f8fd: add r9, r8
    r9 = t43;

    // 0x18225f900: imul r9, rdi
    r9 = t44;

    // 0x18225f90b: mov r8, rbx
    r8 = v3491;

    // 0x18225f90e: sub r8, r9
    r8 = t45;

    // 0x18225f918: add rdx, r8
    rdx = t46;

    // 0x18225f91f: add r11, rax
    r11 = t47;

    // 0x18225f938: or rcx, rsi
    rcx = v3390;

    // 0x18225f95f: mov rsi, rdx
    rsi = v3669;

    // 0x18225f965: mov rdi, r15
    rdi = v3122;

    // 0x18225f970: mov rcx, rdx
    rcx = v3669;

    // 0x18225f973: mov r15, qword ptr [rbp - 0x50]
    r15 = v3248;

    // 0x18225f977: sub rcx, r15
    rcx = t48;

    // 0x18225f9b7: mov rcx, rdx
    rcx = v3669;

    // 0x18225f9bd: mov r9, rcx
    r9 = v3777;

    // 0x18225f9d7: add rsi, r10
    rsi = v3809;

    // 0x18225fa53: imul r9, rsi
    r9 = v3927;

    // 0x18225fa8d: mov r15, qword ptr [rbp - 0x38]
    r15 = v2866;

    // 0x18225fa91: imul r11, r15
    r11 = v3966;

    // 0x18225fab2: mov rax, qword ptr [rbp - 0x10]
    rax = v2834;

    // 0x18225faba: add r9, r10
    r9 = v4050;

    // 0x18225faca: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3354;

    // 0x18225fad1: sub r10, r8
    r10 = v4074;

    // 0x18225fae1: imul r11, r15
    r11 = v4093;

    // 0x18225faef: imul r10, qword ptr [rbp - 0xa8]
    r10 = t49;

    // 0x18225fafe: sub r10, r8
    r10 = v4107;

    // 0x18225fb01: sub r10, r11
    r10 = t50;

    // 0x18225fb04: add r11, r8
    r11 = v4101;

    // 0x18225fb0b: add r10, r11
    r10 = v4138;

    // 0x18225fb3f: imul r10, rcx
    r10 = v4190;

    // 0x18225fb4d: mov rax, qword ptr [rbp - 0x20]
    rax = v3300;

    // 0x18225fb51: sub rdx, rax
    rdx = t51;

    // 0x18225fb54: mov rcx, rdi
    rcx = v3681;

    // 0x18225fb6c: sub rdx, rcx
    rdx = t52;

    // 0x18225fb79: add r10, rdx
    r10 = t53;

    // 0x18225fb80: add rcx, rax
    rcx = t54;

    // 0x18225fb83: mov rdi, rcx
    rdi = v4296;

    // 0x18225fb90: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2954;

    // 0x18225fb94: xor rdx, rax
    rdx = t55;

    // 0x18225fb97: imul rdx, rax
    rdx = t56;

    // 0x18225fb9b: mov rcx, rdx
    rcx = v4317;

    // 0x18225fb9e: shr rcx, 0x3c
    rcx = t57;

    // 0x18225fba2: mov r8, rdx
    r8 = v4317;

    // 0x18225fba5: shr r8, 0x20
    r8 = t58;

    // 0x18225fba9: shr r8, cl
    r8 = t59;

    // 0x18225fbac: add rdi, r10
    rdi = v4304;

    // 0x18225fbb3: xor r8, rdx
    r8 = t60;

    // 0x18225fbb6: imul r8, rax
    r8 = t61;

    // 0x18225fbba: xor r8, qword ptr [rbp - 0x48]
    r8 = t62;

    // 0x18225fbcc: mov rax, qword ptr [rbp - 0x80]
    rax = v3261;

    // 0x18225fbd0: mov r10, rax
    r10 = v4396;

    // 0x18225fbda: mov rcx, r10
    rcx = v4407;

    // 0x18225fbe1: mov rdi, r10
    rdi = v4407;

    // 0x18225fbf5: mov rbx, rax
    rbx = v4396;

    // 0x18225fbf8: mov r13, rax
    r13 = v4396;

    // 0x18225fc02: mov rcx, rbx
    rcx = v4449;

    // 0x18225fc09: mov rax, rbx
    rax = v4449;

    // 0x18225fc3b: mov r10, r13
    r10 = v4440;

    // 0x18225fc45: mov rcx, r10
    rcx = v4527;

    // 0x18225fc4c: mov r11, r10
    r11 = v4527;

    // 0x18225fc77: mov r11, r13
    r11 = v4440;

    // 0x18225fc81: mov rcx, r11
    rcx = v4594;

    // 0x18225fc88: mov rbx, r11
    rbx = v4594;

    // 0x18225fcb6: add r10, r8
    r10 = t63;

    // 0x18225fcb9: imul r10, qword ptr [rbp - 0x88]
    r10 = t64;

    // 0x18225fcd4: sub rdx, r10
    rdx = t65;

    // 0x18225fce2: imul rdx, r8
    rdx = v4693;

    // 0x18225fcf3: mov r8, rcx
    r8 = v4729;

    // 0x18225fd07: mov rdi, r13
    rdi = v4440;

    // 0x18225fd11: mov rcx, rdi
    rcx = v4760;

    // 0x18225fd18: mov r11, rdi
    r11 = v4760;

    // 0x18225fd2c: add rdx, r10
    rdx = t66;

    // 0x18225fd2f: sub r11, rdx
    r11 = t67;

    // 0x18225fd3c: add rax, r11
    rax = t68;

    // 0x18225fd43: add rax, rdx
    rax = v4807;

    // 0x18225fd50: mov r10, r13
    r10 = v4440;

    // 0x18225fd5a: mov rcx, r10
    rcx = v4856;

    // 0x18225fd61: mov rdi, r10
    rdi = v4856;

    // 0x18225fd75: mov rbx, r13
    rbx = v4440;

    // 0x18225fd7f: mov rcx, rbx
    rcx = v4896;

    // 0x18225fd86: mov rsi, rbx
    rsi = v4896;

    // 0x18225fdb8: mov r10, r13
    r10 = v4440;

    // 0x18225fdc2: mov rcx, r10
    rcx = v4974;

    // 0x18225fdc9: mov r11, r10
    r11 = v4974;

    // 0x18225fdf4: mov r11, r13
    r11 = v4440;

    // 0x18225fdfe: mov rcx, r11
    rcx = v5041;

    // 0x18225fe05: mov rbx, r11
    rbx = v5041;

    // 0x18225fe39: mov rdx, rax
    rdx = v4837;

    // 0x18225fe3c: sub r12, rax
    r12 = t69;

    // 0x18225fe49: imul r12, rax
    r12 = v5117;

    // 0x18225fe6c: mov r8, r13
    r8 = v4440;

    // 0x18225fe76: mov rcx, r8
    rcx = v5182;

    // 0x18225fe7d: mov r10, r8
    r10 = v5182;

    // 0x18225fe95: mov rcx, r10
    rcx = v5222;

    // 0x18225fe98: sub rcx, rdx
    rcx = t70;

    // 0x18225fe9b: mov r13, rdx
    r13 = v5115;

    // 0x18225fe9e: sub rcx, r12
    rcx = t71;

    // 0x18225feab: add rsi, rcx
    rsi = t72;

    // 0x18225feb8: mov r15, qword ptr [rbp - 0x50]
    r15 = v3248;

    // 0x18225febc: mov r11, r15
    r11 = v5272;

    // 0x18225febf: xor r11, r8
    r11 = t73;

    // 0x18225fec2: imul r11, r8
    r11 = t74;

    // 0x18225fec6: mov rcx, r11
    rcx = v5283;

    // 0x18225fec9: shr rcx, 0x3c
    rcx = t75;

    // 0x18225fecd: mov r10, r11
    r10 = v5283;

    // 0x18225fed0: shr r10, 0x20
    r10 = t76;

    // 0x18225fed4: shr r10, cl
    r10 = t77;

    // 0x18225fee1: mov r14, r15
    r14 = v5272;

    // 0x18225fee4: xor r14, rbx
    r14 = t78;

    // 0x18225fee7: imul r14, rbx
    r14 = t79;

    // 0x18225feeb: mov rcx, r14
    rcx = v5323;

    // 0x18225feee: shr rcx, 0x3c
    rcx = t80;

    // 0x18225fef2: mov rdi, r14
    rdi = v5323;

    // 0x18225fef5: shr rdi, 0x20
    rdi = t81;

    // 0x18225fef9: shr rdi, cl
    rdi = t82;

    // 0x18225fefc: xor r10, r11
    r10 = t83;

    // 0x18225feff: imul r10, r8
    r10 = t84;

    // 0x18225ff03: xor rdi, r14
    rdi = t85;

    // 0x18225ff06: imul rdi, rbx
    rdi = t86;

    // 0x18225ff0a: xor r10, rdi
    r10 = t87;

    // 0x18225ff17: xor r8, r10
    r8 = t88;

    // 0x18225ff24: mov r11, r15
    r11 = v5272;

    // 0x18225ff27: xor r11, r10
    r11 = t89;

    // 0x18225ff2a: imul r11, r10
    r11 = t90;

    // 0x18225ff2e: mov rcx, r11
    rcx = v5401;

    // 0x18225ff31: shr rcx, 0x3c
    rcx = t91;

    // 0x18225ff35: mov r14, r11
    r14 = v5401;

    // 0x18225ff38: shr r14, 0x20
    r14 = t92;

    // 0x18225ff3c: shr r14, cl
    r14 = t93;

    // 0x18225ff3f: xor r14, r11
    r14 = t94;

    // 0x18225ff42: imul r14, r10
    r14 = t95;

    // 0x18225ff46: xor r14, rdi
    r14 = t96;

    // 0x18225ff53: xor rbx, r14
    rbx = t97;

    // 0x18225ff60: mov r11, r15
    r11 = v5272;

    // 0x18225ff63: xor r11, r10
    r11 = t98;

    // 0x18225ff66: imul r11, r10
    r11 = t99;

    // 0x18225ff6a: mov rcx, r11
    rcx = v5468;

    // 0x18225ff6d: shr rcx, 0x3c
    rcx = t100;

    // 0x18225ff71: mov r14, r11
    r14 = v5468;

    // 0x18225ff74: shr r14, 0x20
    r14 = t101;

    // 0x18225ff78: shr r14, cl
    r14 = t102;

    // 0x18225ff7b: or rbx, r8
    rbx = t103;

    // 0x18225ff7e: xor r14, r11
    r14 = t104;

    // 0x18225ff81: imul r14, r10
    r14 = t105;

    // 0x18225ff85: xor r14, rdi
    r14 = t106;

    // 0x18225ff92: xor rcx, r14
    rcx = t107;

    // 0x18225ff99: mov r8, qword ptr [rbp - 0x78]
    r8 = v2794;

    // 0x18225ffa0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2834;

    // 0x18225ffa7: lea r8, [r12 + rsi]
    r8 = v5138;

    // 0x18225ffab: add r8, r13
    r8 = t108;

    // 0x18225ffb8: sub r10, r8
    r10 = t109;

    // 0x18225ffcd: or rcx, rbx
    rcx = t110;

    // 0x18225ffda: mov rax, qword ptr [rbp - 0x18]
    rax = v4219;

    // 0x18225ffe5: sete r11b
    r11 = t111;

    // 0x18225ffe9: mov rax, r11
    rax = v5616;

    // 0x18225fff6: xor r15, r9
    r15 = t112;

    // 0x18225fff9: imul r15, r9
    r15 = t113;

    // 0x18225fffd: mov rcx, r15
    rcx = v5629;

    // 0x182260000: shr rcx, 0x3c
    rcx = t114;

    // 0x182260004: mov rbx, r15
    rbx = v5629;

    // 0x182260007: shr rbx, 0x20
    rbx = t115;

    // 0x18226000b: shr rbx, cl
    rbx = t116;

    // 0x18226000e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4250;

    // 0x182260012: mov r14, qword ptr [rbp - 0x20]
    r14 = v3300;

    // 0x182260016: mov r14, qword ptr [rcx + r14]
    r14 = v3736;

    // 0x18226001c: mov rdx, rax
    rdx = v5664;

    // 0x182260026: xor rbx, r15
    rbx = t117;

    // 0x182260029: imul rbx, r9
    rbx = t118;

    // 0x18226002d: xor rbx, rdi
    rbx = t119;

    // 0x182260030: sub rbx, r13
    rbx = t120;

    // 0x182260033: sub rbx, r12
    rbx = t121;

    // 0x182260036: sub rbx, rsi
    rbx = v5710;

    // 0x182260039: sub rbx, r10
    rbx = v5718;

    // 0x182260046: add rax, rbx
    rax = t122;

    // 0x182260049: add r8, qword ptr [rbp - 0xc0]
    r8 = t123;

    // 0x182260050: add r8, r10
    r8 = v5744;

    // 0x18226005d: add rcx, r8
    rcx = t124;

    // 0x182260064: add rcx, rax
    rcx = v5762;

    // 0x182260075: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4346;

    // 0x18226007d: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4729;

    // 0x182260084: mov rax, rbx
    rax = v5799;

    // 0x182260087: mov r9, qword ptr [rbp - 0x110]
    r9 = v4701;

    // 0x18226008e: or rax, r9
    rax = v5803;

    // 0x18226009b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3586;

    // 0x1822600a2: lea rsi, [rcx + rdx]
    rsi = t125;

    // 0x1822600a6: mov r8, qword ptr [rbp - 0x88]
    r8 = v3217;

    // 0x1822600ad: imul rsi, r8
    rsi = t126;

    // 0x1822600b5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3442;

    // 0x1822600c0: mov r15, qword ptr [rbp - 0x18]
    r15 = v5603;

    // 0x1822600c4: add r15, r10
    r15 = v5837;

    // 0x1822600c7: sub r15, rsi
    r15 = t127;

    // 0x1822600ca: imul r15, rax
    r15 = v5849;

    // 0x1822600d2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3827;

    // 0x1822600d9: sub rdx, rsi
    rdx = t128;

    // 0x1822600dc: sub rdx, r15
    rdx = t129;

    // 0x1822600e9: add rcx, rdx
    rcx = t130;

    // 0x1822600ec: mov r12, rcx
    r12 = v5900;

    // 0x1822600ef: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3567;

    // 0x1822600f3: imul rsi, rax
    rsi = v5910;

    // 0x1822600fb: mov r15, qword ptr [rbp - 0x58]
    r15 = v2954;

    // 0x1822600ff: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3341;

    // 0x182260103: sub rdx, r15
    rdx = t131;

    // 0x18226010a: mov rcx, r8
    rcx = v5818;

    // 0x18226010d: imul rcx, rdx
    rcx = t132;

    // 0x182260111: lea r13, [rcx + r15]
    r13 = t133;

    // 0x182260115: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3274;

    // 0x182260119: sub rdx, r13
    rdx = t134;

    // 0x18226011c: imul rdx, rax
    rdx = v5960;

    // 0x182260120: add r13, rdx
    r13 = t135;

    // 0x182260127: add rdx, rcx
    rdx = t136;

    // 0x18226012e: sub r14, rdx
    r14 = t137;

    // 0x182260131: sub r14, r15
    r14 = t138;

    // 0x182260134: add r11, qword ptr [rbp - 0xb0]
    r11 = v3548;

    // 0x18226013b: sub r11, rsi
    r11 = t139;

    // 0x18226013e: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5125;

    // 0x182260145: imul r11, rsi
    r11 = v6034;

    // 0x182260150: imul r12, rsi
    r12 = v5908;

    // 0x182260158: imul r14, rsi
    r14 = v6018;

    // 0x18226016a: mov rcx, r8
    rcx = v5818;

    // 0x18226016d: imul r11, r8
    r11 = t140;

    // 0x182260171: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x182260182: add rdx, r11
    rdx = t141;

    // 0x182260185: mov rax, r9
    rax = v5803;

    // 0x182260188: imul rdx, r9
    rdx = v6101;

    // 0x182260193: sub r11, rdx
    r11 = t142;

    // 0x1822601a0: add rdi, r11
    rdi = t143;

    // 0x1822601ae: sub r11, rdi
    r11 = v6126;

    // 0x1822601bb: add rdi, r11
    rdi = t144;

    // 0x1822601be: imul rdi, rsi
    rdi = v6169;

    // 0x1822601c9: mov r9, rsi
    r9 = v6042;

    // 0x1822601cc: or r9, rax
    r9 = v6192;

    // 0x1822601cf: or r9, rbx
    r9 = v6194;

    // 0x1822601dc: mov rax, qword ptr [rbp - 0x50]
    rax = v3248;

    // 0x1822601e0: imul rdx, rax
    rdx = t145;

    // 0x1822601e4: add rax, r10
    rax = t146;

    // 0x1822601e7: add rdx, r10
    rdx = t147;

    // 0x182260202: mov rsi, rcx
    rsi = v6091;

    // 0x182260205: mov rdi, rcx
    rdi = v6091;

    // 0x182260208: mov r14, qword ptr [rbp - 0x100]
    r14 = v5153;

    // 0x18226020f: or rsi, r14
    rsi = v6250;

    // 0x182260212: or rsi, r9
    rsi = t148;

    // 0x182260215: mov r13, rsi
    r13 = v6263;

    // 0x182260218: imul r13, rax
    r13 = t149;

    // 0x18226021c: sub rdx, r13
    rdx = t150;

    // 0x18226021f: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5568;

    // 0x18226022a: sub rax, r13
    rax = t151;

    // 0x18226022d: sub rax, rdx
    rax = v6290;

    // 0x182260230: add r13, r8
    r13 = t152;

    // 0x182260233: add r13, rdx
    r13 = v6306;

    // 0x182260236: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5664;

    // 0x182260241: add r13, rax
    r13 = v6314;

    // 0x182260244: mov rax, qword ptr [rbp - 0x10]
    rax = v5774;

    // 0x18226025b: imul r10, rcx
    r10 = t153;

    // 0x182260269: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3287;

    // 0x182260270: imul r13, rcx
    r13 = t154;

    // 0x182260274: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3326;

    // 0x18226027b: sub rcx, rdx
    rcx = t155;

    // 0x18226027e: imul rdi, rcx
    rdi = t156;

    // 0x182260282: add rdx, rdi
    rdx = t157;

    // 0x182260285: mov rax, qword ptr [rbp - 0x80]
    rax = v3261;

    // 0x182260289: sub rax, rdx
    rax = t158;

    // 0x18226028c: imul rax, r9
    rax = v6398;

    // 0x182260290: add rdi, rax
    rdi = t159;

    // 0x182260293: sub rcx, rdi
    rcx = t160;

    // 0x182260296: sub r13, rdx
    r13 = t161;

    // 0x182260299: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4107;

    // 0x1822602a0: sub rdi, rdx
    rdi = t162;

    // 0x1822602a3: add rdx, rax
    rdx = t163;

    // 0x1822602a6: sub r13, rax
    r13 = t164;

    // 0x1822602a9: sub rdi, rax
    rdi = t165;

    // 0x1822602ac: mov r9, r14
    r9 = v6254;

    // 0x1822602b3: add rdx, rcx
    rdx = v6444;

    // 0x1822602b6: sub r13, rcx
    r13 = v6452;

    // 0x1822602b9: sub rdi, rcx
    rdi = v6460;

    // 0x1822602c0: mov r14, r15
    r14 = v6284;

    // 0x1822602c3: add rdx, r13
    rdx = v6474;

    // 0x1822602c6: sub rdi, r13
    rdi = v6490;

    // 0x1822602cd: add rdi, rdx
    rdi = v6504;

    // 0x1822602df: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2792;

    // 0x1822602e6: imul rax, rdx
    rax = t166;

    // 0x1822602ea: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3491;

    // 0x1822602f1: add rdx, rcx
    rdx = t167;

    // 0x1822602f4: add rax, rcx
    rax = t168;

    // 0x18226030f: imul rsi, rdx
    rsi = t169;

    // 0x182260313: sub rax, rsi
    rax = t170;

    // 0x18226031a: sub rdx, rsi
    rdx = t171;

    // 0x18226031d: sub rdx, rax
    rdx = v6603;

    // 0x182260320: add rsi, rdi
    rsi = t172;

    // 0x182260323: add rsi, rax
    rsi = v6619;

    // 0x18226032a: mov r15, rbx
    r15 = v6322;

    // 0x18226032d: add rsi, rdx
    rsi = v6627;

    // 0x182260335: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5912;

    // 0x182260339: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3531;

    // 0x182260340: add rdx, rcx
    rdx = t173;

    // 0x182260343: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3504;

    // 0x18226034a: sub rsi, rdx
    rsi = t174;

    // 0x18226034d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6044;

    // 0x182260354: sub rsi, rbx
    rsi = t175;

    // 0x182260361: add rsi, rax
    rsi = t176;

    // 0x18226036e: imul rax, qword ptr [rbp - 0x160]
    rax = t177;

    // 0x182260376: add rax, qword ptr [rbp - 0xb0]
    rax = t178;

    // 0x18226037d: sub rax, rcx
    rax = t179;

    // 0x182260380: add rdx, rdi
    rdx = t180;

    // 0x182260383: sub rax, rbx
    rax = t181;

    // 0x182260386: add rdx, rbx
    rdx = t182;

    // 0x182260389: mov rcx, rsi
    rcx = v6694;

    // 0x182260390: sub rax, rcx
    rax = v6732;

    // 0x182260393: sub rsi, rcx
    rsi = v6694;

    // 0x182260396: add rdx, rcx
    rdx = v6740;

    // 0x18226039d: sub rsi, rax
    rsi = v6762;

    // 0x1822603a0: add rdx, rax
    rdx = v6770;

    // 0x1822603a7: add rdx, rsi
    rdx = v6790;

    // 0x1822603af: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5820;

    // 0x1822603b3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5857;

    // 0x1822603b7: lea rax, [rdx + rbx]
    rax = t183;

    // 0x1822603bb: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3586;

    // 0x1822603c2: sub r13, rax
    r13 = t184;

    // 0x1822603c5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6059;

    // 0x1822603c9: sub r13, rdi
    r13 = t185;

    // 0x1822603d6: add r13, rcx
    r13 = t186;

    // 0x1822603e3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x1822603f1: sub rcx, rdx
    rcx = t187;

    // 0x1822603f4: sub rcx, rbx
    rcx = t188;

    // 0x1822603f7: mov rdx, r13
    rdx = v6849;

    // 0x1822603fe: sub rcx, rdi
    rcx = t189;

    // 0x182260401: mov rbx, rdi
    rbx = v6837;

    // 0x182260404: sub rcx, rdx
    rcx = v6898;

    // 0x182260411: add rdi, rcx
    rdi = t190;

    // 0x182260414: add r8, rax
    r8 = t191;

    // 0x182260417: add r8, rbx
    r8 = t192;

    // 0x18226041a: sub r13, rdx
    r13 = v6849;

    // 0x18226041d: add r8, rdx
    r8 = v6934;

    // 0x182260424: sub r13, rdi
    r13 = v6942;

    // 0x182260427: add r8, rdi
    r8 = v6950;

    // 0x18226042e: add r8, r13
    r8 = v6970;

    // 0x182260443: imul rax, qword ptr [rbp - 0x58]
    rax = t193;

    // 0x182260448: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5931;

    // 0x18226044c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5991;

    // 0x182260450: sub rdx, rcx
    rdx = t194;

    // 0x182260453: sub rax, rcx
    rax = t195;

    // 0x182260456: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6074;

    // 0x18226045a: mov r8, qword ptr [rbp - 0x40]
    r8 = v5972;

    // 0x18226045e: add r8, rcx
    r8 = t196;

    // 0x182260461: sub rdx, rcx
    rdx = t197;

    // 0x182260464: sub rax, rcx
    rax = t198;

    // 0x182260467: mov rcx, rdx
    rcx = v7039;

    // 0x18226046e: add r8, rcx
    r8 = v7031;

    // 0x182260471: sub rax, rcx
    rax = v7047;

    // 0x182260474: sub rdx, rcx
    rdx = v7039;

    // 0x18226047b: add r8, rax
    r8 = v7061;

    // 0x18226047e: sub rdx, rax
    rdx = v7077;

    // 0x182260485: add rdx, r8
    rdx = v7089;

    // 0x182260490: mov rax, qword ptr [rbp - 0xa0]
    rax = v3354;

    // 0x1822604ab: mov rax, qword ptr [rbp - 0x48]
    rax = v4376;

    // 0x1822604af: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5222;

    // 0x1822604b3: sub rdx, rax
    rdx = t199;

    // 0x1822604c0: add rcx, rdx
    rcx = t200;

    // 0x1822604c7: add rcx, rax
    rcx = v7148;

    // 0x1822604db: sub rbx, rcx
    rbx = t201;

    // 0x1822604de: mov rdi, r14
    rdi = v6502;

    // 0x1822604e5: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6177;

    // 0x1822604ec: sub r11, r14
    r11 = t202;

    // 0x1822604f9: add rax, r11
    rax = t203;

    // 0x182260500: sub r11, rax
    r11 = v7211;

    // 0x18226050d: add rsi, r11
    rsi = t204;

    // 0x18226051e: or rdx, r15
    rdx = v6639;

    // 0x182260521: or rdx, r9
    rdx = v6468;

    // 0x182260528: add rdx, qword ptr [rbp - 0x178]
    rdx = v3736;

    // 0x182260537: add rcx, qword ptr [rbp - 0xc0]
    rcx = t205;

    // 0x182260548: add rdx, rcx
    rdx = t206;

    // 0x18226054b: add rdx, rbx
    rdx = v7318;

    // 0x182260556: sub r11, rsi
    r11 = v7233;

    // 0x182260563: add rcx, r11
    rcx = t207;

    // 0x18226056a: add r10, qword ptr [rbp - 0x128]
    r10 = t208;

    // 0x182260571: add r10, qword ptr [rbp - 0xe8]
    r10 = t209;

    // 0x182260578: add r10, qword ptr [rbp - 0xd8]
    r10 = v7375;

    // 0x18226057f: add r10, r14
    r10 = t210;

    // 0x182260582: add r10, rax
    r10 = v7391;

    // 0x182260585: add r10, rsi
    r10 = v7399;

    // 0x182260588: add r10, rcx
    r10 = v7407;

    // 0x182260595: add rax, r10
    rax = t211;

    // 0x182260598: add rax, qword ptr [rbp - 0x10]
    rax = t212;

    // 0x1822605a3: pop rbp
    rbp = v2057;

    // 0x18221efd8: mov rsp, r12
    rsp = v6097;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6328;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6524;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6641;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6802;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6982;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7109;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7289;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7521;

    // 0x18005c632: mov rsi, rdx
    rsi = v7475;

    // 0x18005c635: imul rsi, r11
    rsi = t213;

    // 0x18005c639: mov rax, rsi
    rax = v7587;

    // 0x18005c63c: shr rax, 0x20
    rax = t214;

    // 0x18005c640: mov rcx, rsi
    rcx = v7587;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t215;

    // 0x18005c647: shr rax, cl
    rax = t216;

    // 0x18005c64a: xor rax, rsi
    rax = t217;

    // 0x18005c64d: imul rax, r11
    rax = t218;

    // 0x18005c651: xor rax, rdx
    rax = t219;

    // 0x18005c65e: imul rdx, rax
    rdx = t220;

    // 0x18005c66c: xor rcx, rdx
    rcx = t221;

    // 0x18005c67e: imul rax, rdx
    rax = t222;

    // 0x18005c68c: xor rsi, rax
    rsi = t223;

    // 0x18005c68f: mov r11, rcx
    r11 = v7642;

    // 0x18005c697: mov rax, r11
    rax = v7672;

    // 0x18005c69a: mul r10
    rax = t224;
    rdx = t225;

    // 0x18005c69d: div r8
    rax = t226;
    rdx = t227;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t235;
    *(uint8_t*)0x7fff001fee6e = t236;
    *(uint8_t*)0x7fff001fee6d = t237;
    *(uint8_t*)0x7fff001fee6c = t238;
    *(uint8_t*)0x7fff001fee6b = t239;
    *(uint8_t*)0x7fff001fee6a = t240;
    *(uint8_t*)0x7fff001fee69 = t241;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t249;
    *(uint8_t*)0x7fff001fee7e = t250;
    *(uint8_t*)0x7fff001fee7d = t251;
    *(uint8_t*)0x7fff001fee7c = t252;
    *(uint8_t*)0x7fff001fee7b = t253;
    *(uint8_t*)0x7fff001fee7a = t254;
    *(uint8_t*)0x7fff001fee79 = t255;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t263;
    *(uint8_t*)0x7fff001feeae = t264;
    *(uint8_t*)0x7fff001feead = t265;
    *(uint8_t*)0x7fff001feeac = t266;
    *(uint8_t*)0x7fff001feeab = t267;
    *(uint8_t*)0x7fff001feeaa = t268;
    *(uint8_t*)0x7fff001feea9 = t269;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t270;
    *(uint8_t*)0x7fff001fef1e = t271;
    *(uint8_t*)0x7fff001fef1d = t272;
    *(uint8_t*)0x7fff001fef1c = t273;
    *(uint8_t*)0x7fff001fef1b = t274;
    *(uint8_t*)0x7fff001fef1a = t275;
    *(uint8_t*)0x7fff001fef19 = t276;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t277;
    *(uint8_t*)0x7fff001fef5e = t278;
    *(uint8_t*)0x7fff001fef5d = t279;
    *(uint8_t*)0x7fff001fef5c = t280;
    *(uint8_t*)0x7fff001fef5b = t281;
    *(uint8_t*)0x7fff001fef5a = t282;
    *(uint8_t*)0x7fff001fef59 = t283;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t284;
    *(uint8_t*)0x7fff001fef76 = t285;
    *(uint8_t*)0x7fff001fef75 = t286;
    *(uint8_t*)0x7fff001fef74 = t287;
    *(uint8_t*)0x7fff001fef73 = t288;
    *(uint8_t*)0x7fff001fef72 = t289;
    *(uint8_t*)0x7fff001fef71 = t290;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t291;
    *(uint8_t*)0x7fff001fefa6 = t292;
    *(uint8_t*)0x7fff001fefa5 = t293;
    *(uint8_t*)0x7fff001fefa4 = t294;
    *(uint8_t*)0x7fff001fefa3 = t295;
    *(uint8_t*)0x7fff001fefa2 = t296;
    *(uint8_t*)0x7fff001fefa1 = t297;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t298;
    *(uint8_t*)0x7fff001fefae = t299;
    *(uint8_t*)0x7fff001fefad = t300;
    *(uint8_t*)0x7fff001fefac = t301;
    *(uint8_t*)0x7fff001fefab = t302;
    *(uint8_t*)0x7fff001fefaa = t303;
    *(uint8_t*)0x7fff001fefa9 = t304;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18222569a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180050bae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180050bbf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18225f65b: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18225f67d: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t305;
    *(uint8_t*)0x7fff001fecde = t306;
    *(uint8_t*)0x7fff001fecdd = t307;
    *(uint8_t*)0x7fff001fecdc = t308;
    *(uint8_t*)0x7fff001fecdb = t309;
    *(uint8_t*)0x7fff001fecda = t310;
    *(uint8_t*)0x7fff001fecd9 = t311;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x18225f690: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdf38ba8c80acdc94;

    // 0x18225f699: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2834;

    // 0x18225f6a9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x10aa6ac7efb9ba0c;

    // 0x18225f6af: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2866;

    // 0x18225f6c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x10aa6ac7efb9ba0b;

    // 0x18225f6cb: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18225f74f: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t312;
    *(uint8_t*)0x7fff001fedde = t313;
    *(uint8_t*)0x7fff001feddd = t314;
    *(uint8_t*)0x7fff001feddc = t315;
    *(uint8_t*)0x7fff001feddb = t316;
    *(uint8_t*)0x7fff001fedda = t317;
    *(uint8_t*)0x7fff001fedd9 = t318;
    *(uint64_t*)0x7fff001fedd8 = v2954;

    // 0x18225f76e: mov ecx, ebx
    *(bytes<0>*)<sym> = t319;

    // 0x18225f77a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t320;
    *(uint8_t*)0x7fff001fedee = t321;
    *(uint8_t*)0x7fff001feded = t322;
    *(uint8_t*)0x7fff001fedec = t323;
    *(uint8_t*)0x7fff001fedeb = t324;
    *(uint8_t*)0x7fff001fedea = t325;
    *(uint8_t*)0x7fff001fede9 = t326;
    *(uint64_t*)0x7fff001fede8 = v3010;

    // 0x18225f7d4: cmp r11, rcx
    *(bytes<0>*)<sym> = t327;

    // 0x18225f7e0: and edi, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x18225f7e2: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v3217;

    // 0x18225f7ed: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xd8;
    *(uint8_t*)0x7fff001fed76 = 0xe1;
    *(uint8_t*)0x7fff001fed75 = 0x27;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x2b;
    *(uint8_t*)0x7fff001fed72 = 0xa1;
    *(uint8_t*)0x7fff001fed71 = 0x6f;
    *(uint64_t*)0x7fff001fed70 = v3235;

    // 0x18225f7f9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t336;
    *(uint8_t*)0x7fff001fede6 = t337;
    *(uint8_t*)0x7fff001fede5 = t338;
    *(uint8_t*)0x7fff001fede4 = t339;
    *(uint8_t*)0x7fff001fede3 = t340;
    *(uint8_t*)0x7fff001fede2 = t341;
    *(uint8_t*)0x7fff001fede1 = t342;
    *(uint64_t*)0x7fff001fede0 = v3248;

    // 0x18225f802: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v3261;

    // 0x18225f80b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t343;
    *(uint8_t*)0x7fff001fedc6 = t344;
    *(uint8_t*)0x7fff001fedc5 = t345;
    *(uint8_t*)0x7fff001fedc4 = t346;
    *(uint8_t*)0x7fff001fedc3 = t347;
    *(uint8_t*)0x7fff001fedc2 = t348;
    *(uint8_t*)0x7fff001fedc1 = t349;
    *(uint64_t*)0x7fff001fedc0 = v3274;

    // 0x18225f814: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t350;
    *(uint8_t*)0x7fff001fed8e = t351;
    *(uint8_t*)0x7fff001fed8d = t352;
    *(uint8_t*)0x7fff001fed8c = t353;
    *(uint8_t*)0x7fff001fed8b = t354;
    *(uint8_t*)0x7fff001fed8a = t355;
    *(uint8_t*)0x7fff001fed89 = t356;
    *(uint64_t*)0x7fff001fed88 = v3287;

    // 0x18225f820: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t357;
    *(uint8_t*)0x7fff001fee16 = t358;
    *(uint8_t*)0x7fff001fee15 = t359;
    *(uint8_t*)0x7fff001fee14 = t360;
    *(uint8_t*)0x7fff001fee13 = t361;
    *(uint8_t*)0x7fff001fee12 = t362;
    *(uint8_t*)0x7fff001fee11 = t363;
    *(uint64_t*)0x7fff001fee10 = v3300;

    // 0x18225f829: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t364;
    *(uint8_t*)0x7fff001fecd6 = t365;
    *(uint8_t*)0x7fff001fecd5 = t366;
    *(uint8_t*)0x7fff001fecd4 = t367;
    *(uint8_t*)0x7fff001fecd3 = t368;
    *(uint8_t*)0x7fff001fecd2 = t369;
    *(uint8_t*)0x7fff001fecd1 = t370;
    *(uint64_t*)0x7fff001fecd0 = v3313;

    // 0x18225f838: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t371;
    *(uint8_t*)0x7fff001fecce = t372;
    *(uint8_t*)0x7fff001feccd = t373;
    *(uint8_t*)0x7fff001feccc = t374;
    *(uint8_t*)0x7fff001feccb = t375;
    *(uint8_t*)0x7fff001fecca = t376;
    *(uint8_t*)0x7fff001fecc9 = t377;
    *(uint64_t*)0x7fff001fecc8 = v3326;

    // 0x18225f84f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t378;
    *(uint8_t*)0x7fff001fedce = t379;
    *(uint8_t*)0x7fff001fedcd = t380;
    *(uint8_t*)0x7fff001fedcc = t381;
    *(uint8_t*)0x7fff001fedcb = t382;
    *(uint8_t*)0x7fff001fedca = t383;
    *(uint8_t*)0x7fff001fedc9 = t384;
    *(uint64_t*)0x7fff001fedc8 = v3341;

    // 0x18225f85b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3354;

    // 0x18225f86a: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x18225f8a3: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x8f;
    *(uint8_t*)0x7fff001fed06 = 0xf2;
    *(uint8_t*)0x7fff001fed05 = 0xd7;
    *(uint8_t*)0x7fff001fed04 = 0xe8;
    *(uint8_t*)0x7fff001fed03 = 0x21;
    *(uint8_t*)0x7fff001fed02 = 0x44;
    *(uint8_t*)0x7fff001fed01 = 0xef;
    *(uint64_t*)0x7fff001fed00 = v3399;

    // 0x18225f8b0: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3339;

    // 0x18225f8c0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x70;
    *(uint8_t*)0x7fff001feda6 = 0xc;
    *(uint8_t*)0x7fff001feda5 = 0xa8;
    *(uint8_t*)0x7fff001feda4 = 0x18;
    *(uint8_t*)0x7fff001feda3 = 0xde;
    *(uint8_t*)0x7fff001feda2 = 0x9b;
    *(uint8_t*)0x7fff001feda1 = 0x20;
    *(uint64_t*)0x7fff001feda0 = v3442;

    // 0x18225f8d4: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x60;
    *(uint8_t*)0x7fff001fecf6 = 0xc7;
    *(uint8_t*)0x7fff001fecf5 = 0x3c;
    *(uint8_t*)0x7fff001fecf4 = 0x49;
    *(uint8_t*)0x7fff001fecf3 = 0x97;
    *(uint8_t*)0x7fff001fecf2 = 0xe5;
    *(uint8_t*)0x7fff001fecf1 = 0xc0;
    *(uint64_t*)0x7fff001fecf0 = v3463;

    // 0x18225f8ec: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0x31;
    *(uint8_t*)0x7fff001fecfd = 0x7d;
    *(uint8_t*)0x7fff001fecfc = 0xbd;
    *(uint8_t*)0x7fff001fecfb = 0x3b;
    *(uint8_t*)0x7fff001fecfa = 0xc2;
    *(uint8_t*)0x7fff001fecf9 = 0x19;
    *(uint64_t*)0x7fff001fecf8 = v3491;

    // 0x18225f8f6: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t385;
    *(uint8_t*)0x7fff001fece6 = t386;
    *(uint8_t*)0x7fff001fece5 = t387;
    *(uint8_t*)0x7fff001fece4 = t388;
    *(uint8_t*)0x7fff001fece3 = t389;
    *(uint8_t*)0x7fff001fece2 = t390;
    *(uint8_t*)0x7fff001fece1 = t391;
    *(uint64_t*)0x7fff001fece0 = v3504;

    // 0x18225f904: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t392;
    *(uint8_t*)0x7fff001fecee = t393;
    *(uint8_t*)0x7fff001feced = t394;
    *(uint8_t*)0x7fff001fecec = t395;
    *(uint8_t*)0x7fff001feceb = t396;
    *(uint8_t*)0x7fff001fecea = t397;
    *(uint8_t*)0x7fff001fece9 = t398;
    *(uint64_t*)0x7fff001fece8 = v3531;

    // 0x18225f911: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t399;
    *(uint8_t*)0x7fff001fed86 = t400;
    *(uint8_t*)0x7fff001fed85 = t401;
    *(uint8_t*)0x7fff001fed84 = t402;
    *(uint8_t*)0x7fff001fed83 = t403;
    *(uint8_t*)0x7fff001fed82 = t404;
    *(uint8_t*)0x7fff001fed81 = t405;
    *(uint64_t*)0x7fff001fed80 = v3548;

    // 0x18225f91b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t406;
    *(uint8_t*)0x7fff001fedd6 = t407;
    *(uint8_t*)0x7fff001fedd5 = t408;
    *(uint8_t*)0x7fff001fedd4 = t409;
    *(uint8_t*)0x7fff001fedd3 = t410;
    *(uint8_t*)0x7fff001fedd2 = t411;
    *(uint8_t*)0x7fff001fedd1 = t412;
    *(uint64_t*)0x7fff001fedd0 = v3567;

    // 0x18225f922: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t413;
    *(uint8_t*)0x7fff001fed7e = t414;
    *(uint8_t*)0x7fff001fed7d = t415;
    *(uint8_t*)0x7fff001fed7c = t416;
    *(uint8_t*)0x7fff001fed7b = t417;
    *(uint8_t*)0x7fff001fed7a = t418;
    *(uint8_t*)0x7fff001fed79 = t419;
    *(uint64_t*)0x7fff001fed78 = v3586;

    // 0x18225f92d: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18225f96c: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3661;

    // 0x18225f98b: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x2b;
    *(uint8_t*)0x7fff001fecc6 = 0x2a;
    *(uint8_t*)0x7fff001fecc5 = 0x86;
    *(uint8_t*)0x7fff001fecc4 = 0x75;
    *(uint8_t*)0x7fff001fecc3 = 0x36;
    *(uint8_t*)0x7fff001fecc2 = 0x91;
    *(uint8_t*)0x7fff001fecc1 = 0xcb;
    *(uint64_t*)0x7fff001fecc0 = v3716;

    // 0x18225f99f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x51;
    *(uint8_t*)0x7fff001fecbe = 0xb0;
    *(uint8_t*)0x7fff001fecbd = 0x15;
    *(uint8_t*)0x7fff001fecbc = 0x24;
    *(uint8_t*)0x7fff001fecbb = 0xb5;
    *(uint8_t*)0x7fff001fecba = 0x68;
    *(uint8_t*)0x7fff001fecb9 = 0x7b;
    *(uint64_t*)0x7fff001fecb8 = v3736;

    // 0x18225f9a6: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7 = 0x51;
    *(uint8_t*)0x6 = 0xb0;
    *(uint8_t*)0x5 = 0x15;
    *(uint8_t*)0x4 = 0x24;
    *(uint8_t*)0x3 = 0xb5;
    *(uint8_t*)0x2 = 0x68;
    *(uint8_t*)0x1 = 0x7b;
    *(uint64_t*)0x0 = v3736;

    // 0x18225f9e7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3827;

    // 0x18225fa02: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x1821d3567 = 0x0;
    *(uint8_t*)0x1821d3566 = 0x0;
    *(uint8_t*)0x1821d3565 = 0x0;
    *(uint8_t*)0x1821d3564 = 0x0;
    *(uint8_t*)0x1821d3563 = 0x2a;
    *(uint8_t*)0x1821d3562 = 0x42;
    *(uint8_t*)0x1821d3561 = 0x38;
    *(uint64_t*)0x1821d3560 = v3847;

    // 0x18225fa1d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x26819aaa5f375cf1;

    // 0x18225fa2f: cmp r14, r9
    *(bytes<0>*)<sym> = 0x26819aaa5f375cf2;

    // 0x18225faa8: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xbd;
    *(uint64_t*)0x7fff001fed08 = v3367;

    // 0x18225faf7: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t420;
    *(uint8_t*)0x7fff001fed1e = t421;
    *(uint8_t*)0x7fff001fed1d = t422;
    *(uint8_t*)0x7fff001fed1c = t423;
    *(uint8_t*)0x7fff001fed1b = t424;
    *(uint8_t*)0x7fff001fed1a = t425;
    *(uint8_t*)0x7fff001fed19 = t426;
    *(uint64_t*)0x7fff001fed18 = v4107;

    // 0x18225fb18: mov qword ptr [r11 + r9], r10
    *(uint8_t*)0x1821d356f = 0x0;
    *(uint8_t*)0x1821d356e = 0x0;
    *(uint8_t*)0x1821d356d = 0x0;
    *(uint8_t*)0x1821d356c = 0x0;
    *(uint8_t*)0x1821d356b = 0x34;
    *(uint8_t*)0x1821d356a = 0xbd;
    *(uint8_t*)0x1821d3569 = 0x55;
    *(uint64_t*)0x1821d3568 = v4150;

    // 0x18225fb49: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4219;

    // 0x18225fb5b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4250;

    // 0x18225fbaf: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t427;
    *(uint8_t*)0x7fff001fee06 = t428;
    *(uint8_t*)0x7fff001fee05 = t429;
    *(uint8_t*)0x7fff001fee04 = t430;
    *(uint8_t*)0x7fff001fee03 = t431;
    *(uint8_t*)0x7fff001fee02 = t432;
    *(uint8_t*)0x7fff001fee01 = t433;
    *(uint64_t*)0x7fff001fee00 = v4346;

    // 0x18225fbbe: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t434;
    *(uint8_t*)0x7fff001fedee = t435;
    *(uint8_t*)0x7fff001feded = t436;
    *(uint8_t*)0x7fff001fedec = t437;
    *(uint8_t*)0x7fff001fedeb = t438;
    *(uint8_t*)0x7fff001fedea = t439;
    *(uint8_t*)0x7fff001fede9 = t440;
    *(uint64_t*)0x7fff001fede8 = v4376;

    // 0x18225fcc3: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xb5;
    *(uint8_t*)0x7fff001fedbe = 0x45;
    *(uint8_t*)0x7fff001fedbd = 0x79;
    *(uint8_t*)0x7fff001fedbc = 0xf1;
    *(uint8_t*)0x7fff001fedbb = 0x98;
    *(uint8_t*)0x7fff001fedba = 0xa6;
    *(uint8_t*)0x7fff001fedb9 = 0xbb;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x18225fcdb: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4701;

    // 0x18225fcf6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4729;

    // 0x18225fe42: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5125;

    // 0x18225fe5b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5153;

    // 0x18225fe91: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xdf;
    *(uint8_t*)0x7fff001fedfe = 0xbe;
    *(uint8_t*)0x7fff001fedfd = 0x8f;
    *(uint8_t*)0x7fff001fedfc = 0x62;
    *(uint8_t*)0x7fff001fedfb = 0xd2;
    *(uint8_t*)0x7fff001fedfa = 0x7e;
    *(uint8_t*)0x7fff001fedf9 = 0x8f;
    *(uint64_t*)0x7fff001fedf8 = v5222;

    // 0x18225ffbf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5568;

    // 0x18225ffe1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5603;

    // 0x18226001f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5664;

    // 0x182260067: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t441;
    *(uint8_t*)0x7fff001fee26 = t442;
    *(uint8_t*)0x7fff001fee25 = t443;
    *(uint8_t*)0x7fff001fee24 = t444;
    *(uint8_t*)0x7fff001fee23 = t445;
    *(uint8_t*)0x7fff001fee22 = t446;
    *(uint8_t*)0x7fff001fee21 = t447;
    *(uint64_t*)0x7fff001fee20 = v5774;

    // 0x1822600b1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t448;
    *(uint8_t*)0x7fff001fee16 = t449;
    *(uint8_t*)0x7fff001fee15 = t450;
    *(uint8_t*)0x7fff001fee14 = t451;
    *(uint8_t*)0x7fff001fee13 = t452;
    *(uint8_t*)0x7fff001fee12 = t453;
    *(uint8_t*)0x7fff001fee11 = t454;
    *(uint64_t*)0x7fff001fee10 = v5820;

    // 0x1822600ce: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t455;
    *(uint8_t*)0x7fff001fee1e = t456;
    *(uint8_t*)0x7fff001fee1d = t457;
    *(uint8_t*)0x7fff001fee1c = t458;
    *(uint8_t*)0x7fff001fee1b = t459;
    *(uint8_t*)0x7fff001fee1a = t460;
    *(uint8_t*)0x7fff001fee19 = t461;
    *(uint64_t*)0x7fff001fee18 = v5857;

    // 0x1822600f7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v5912;

    // 0x182260106: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t469;
    *(uint8_t*)0x7fff001fedce = t470;
    *(uint8_t*)0x7fff001fedcd = t471;
    *(uint8_t*)0x7fff001fedcc = t472;
    *(uint8_t*)0x7fff001fedcb = t473;
    *(uint8_t*)0x7fff001fedca = t474;
    *(uint8_t*)0x7fff001fedc9 = t475;
    *(uint64_t*)0x7fff001fedc8 = v5931;

    // 0x182260123: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t476;
    *(uint8_t*)0x7fff001fedf6 = t477;
    *(uint8_t*)0x7fff001fedf5 = t478;
    *(uint8_t*)0x7fff001fedf4 = t479;
    *(uint8_t*)0x7fff001fedf3 = t480;
    *(uint8_t*)0x7fff001fedf2 = t481;
    *(uint8_t*)0x7fff001fedf1 = t482;
    *(uint64_t*)0x7fff001fedf0 = v5972;

    // 0x18226012a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t483;
    *(uint8_t*)0x7fff001fedc6 = t484;
    *(uint8_t*)0x7fff001fedc5 = t485;
    *(uint8_t*)0x7fff001fedc4 = t486;
    *(uint8_t*)0x7fff001fedc3 = t487;
    *(uint8_t*)0x7fff001fedc2 = t488;
    *(uint8_t*)0x7fff001fedc1 = t489;
    *(uint64_t*)0x7fff001fedc0 = v5991;

    // 0x182260149: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t490;
    *(uint8_t*)0x7fff001fed66 = t491;
    *(uint8_t*)0x7fff001fed65 = t492;
    *(uint8_t*)0x7fff001fed64 = t493;
    *(uint8_t*)0x7fff001fed63 = t494;
    *(uint8_t*)0x7fff001fed62 = t495;
    *(uint8_t*)0x7fff001fed61 = t496;
    *(uint64_t*)0x7fff001fed60 = v6044;

    // 0x182260154: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t497;
    *(uint8_t*)0x7fff001fee0e = t498;
    *(uint8_t*)0x7fff001fee0d = t499;
    *(uint8_t*)0x7fff001fee0c = t500;
    *(uint8_t*)0x7fff001fee0b = t501;
    *(uint8_t*)0x7fff001fee0a = t502;
    *(uint8_t*)0x7fff001fee09 = t503;
    *(uint64_t*)0x7fff001fee08 = v6059;

    // 0x18226015c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t504;
    *(uint8_t*)0x7fff001fee06 = t505;
    *(uint8_t*)0x7fff001fee05 = t506;
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint8_t*)0x7fff001fee03 = t508;
    *(uint8_t*)0x7fff001fee02 = t509;
    *(uint8_t*)0x7fff001fee01 = t510;
    *(uint64_t*)0x7fff001fee00 = v6074;

    // 0x18226018c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t511;
    *(uint8_t*)0x7fff001fed4e = t512;
    *(uint8_t*)0x7fff001fed4d = t513;
    *(uint8_t*)0x7fff001fed4c = t514;
    *(uint8_t*)0x7fff001fed4b = t515;
    *(uint8_t*)0x7fff001fed4a = t516;
    *(uint8_t*)0x7fff001fed49 = t517;
    *(uint64_t*)0x7fff001fed48 = v6111;

    // 0x1822601a7: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6144;

    // 0x1822601c2: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t518;
    *(uint8_t*)0x7fff001fed6e = t519;
    *(uint8_t*)0x7fff001fed6d = t520;
    *(uint8_t*)0x7fff001fed6c = t521;
    *(uint8_t*)0x7fff001fed6b = t522;
    *(uint8_t*)0x7fff001fed6a = t523;
    *(uint8_t*)0x7fff001fed69 = t524;
    *(uint64_t*)0x7fff001fed68 = v6177;

    // 0x182260248: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v6336;

    // 0x18226024c: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v6328;

    // 0x1822602d0: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t539;
    *(uint8_t*)0x7fff001fee76 = t540;
    *(uint8_t*)0x7fff001fee75 = t541;
    *(uint8_t*)0x7fff001fee74 = t542;
    *(uint8_t*)0x7fff001fee73 = t543;
    *(uint8_t*)0x7fff001fee72 = t544;
    *(uint8_t*)0x7fff001fee71 = t545;
    *(uint64_t*)0x7fff001fee70 = v6524;

    // 0x182260330: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t546;
    *(uint8_t*)0x7fff001fee96 = t547;
    *(uint8_t*)0x7fff001fee95 = t548;
    *(uint8_t*)0x7fff001fee94 = t549;
    *(uint8_t*)0x7fff001fee93 = t550;
    *(uint8_t*)0x7fff001fee92 = t551;
    *(uint8_t*)0x7fff001fee91 = t552;
    *(uint64_t*)0x7fff001fee90 = v6641;

    // 0x1822603aa: mov qword ptr [r12 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = t553;
    *(uint8_t*)0x7fff001feeae = t554;
    *(uint8_t*)0x7fff001feead = t555;
    *(uint8_t*)0x7fff001feeac = t556;
    *(uint8_t*)0x7fff001feeab = t557;
    *(uint8_t*)0x7fff001feeaa = t558;
    *(uint8_t*)0x7fff001feea9 = t559;
    *(uint64_t*)0x7fff001feea8 = v6802;

    // 0x182260431: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = t560;
    *(uint8_t*)0x7fff001fefa6 = t561;
    *(uint8_t*)0x7fff001fefa5 = t562;
    *(uint8_t*)0x7fff001fefa4 = t563;
    *(uint8_t*)0x7fff001fefa3 = t564;
    *(uint8_t*)0x7fff001fefa2 = t565;
    *(uint8_t*)0x7fff001fefa1 = t566;
    *(uint64_t*)0x7fff001fefa0 = v6982;

    // 0x182260488: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t567;
    *(uint8_t*)0x7fff001fefae = t568;
    *(uint8_t*)0x7fff001fefad = t569;
    *(uint8_t*)0x7fff001fefac = t570;
    *(uint8_t*)0x7fff001fefab = t571;
    *(uint8_t*)0x7fff001fefaa = t572;
    *(uint8_t*)0x7fff001fefa9 = t573;
    *(uint64_t*)0x7fff001fefa8 = v7109;

    // 0x18226052f: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x51;
    *(uint8_t*)0x7fff001fefce = 0xb0;
    *(uint8_t*)0x7fff001fefcd = 0x15;
    *(uint8_t*)0x7fff001fefcc = 0x24;
    *(uint8_t*)0x7fff001fefcb = 0xb5;
    *(uint8_t*)0x7fff001fefca = 0x68;
    *(uint8_t*)0x7fff001fefc9 = 0x7b;
    *(uint64_t*)0x7fff001fefc8 = v7289;

    // 0x18226054e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint8_t*)0x7fff001fefdb = t578;
    *(uint8_t*)0x7fff001fefda = t579;
    *(uint8_t*)0x7fff001fefd9 = t580;
    *(uint64_t*)0x7fff001fefd8 = v7326;

    // 0x18221efdb: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x18221efe0;

    // 0x18221efe8: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x18221efed;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t581;
    *(uint8_t*)0x7fff001feff6 = t582;
    *(uint8_t*)0x7fff001feff5 = t583;
    *(uint8_t*)0x7fff001feff4 = t584;
    *(uint8_t*)0x7fff001feff3 = t585;
    *(uint8_t*)0x7fff001feff2 = t586;
    *(uint8_t*)0x7fff001feff1 = t587;
    *(uint64_t*)0x7fff001feff0 = v7511;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t588;
    *(uint8_t*)0x7fff001fefee = t589;
    *(uint8_t*)0x7fff001fefed = t590;
    *(uint8_t*)0x7fff001fefec = t591;
    *(uint8_t*)0x7fff001fefeb = t592;
    *(uint8_t*)0x7fff001fefea = t593;
    *(uint8_t*)0x7fff001fefe9 = t594;
    *(uint64_t*)0x7fff001fefe8 = v7501;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t595;
    *(uint8_t*)0x7fff001fefe6 = t596;
    *(uint8_t*)0x7fff001fefe5 = t597;
    *(uint8_t*)0x7fff001fefe4 = t598;
    *(uint8_t*)0x7fff001fefe3 = t599;
    *(uint8_t*)0x7fff001fefe2 = t600;
    *(uint8_t*)0x7fff001fefe1 = t601;
    *(uint64_t*)0x7fff001fefe0 = v7467;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7523;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t602;
```
