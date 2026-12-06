# Devirtualized pseudocode — chain bdll_1803a2776

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a2776` |
| seed | `0x7a701f394f884a72` |
| insns_emulated | `2062` |
| expected_insns | `841` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1812 |
| raw mem_writes | 2606 |
| stmts after lifting | 4418 |
| constant-only writes before fold | 2638 |
| constant-only writes after fold  | 2638 |
| byte-stores coalesced | 260 |
| stmts killed by DCE | 1955 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3023 ^ v3021)
    t2 = (v3025 * v3021)
    t3 = (v3036 >> 0x3c)
    t4 = (v3045 >> 0x20)
    t5 = (v3047 >> (zext<64>(extract<7:0>(v3038)) & 0x3f))
    t6 = (v3054 ^ v3032)
    t7 = (v3076 * v3021)
    t8 = (v3089 ^ v3087)
    t9 = (v3091 * v3087)
   t10 = (v3102 >> 0x3c)
   t11 = (v3111 >> 0x20)
   t12 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t13 = (v3120 ^ v3098)
   t14 = (v3127 * v3087)
   t15 = (v3134 ^ v3083)
   t16 = (v3147 ^ v3138)
   t17 = (v3171 ^ v3156)
   t18 = (v3173 * v3156)
   t19 = (v3184 >> 0x3c)
   t20 = (v3193 >> 0x20)
   t21 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t22 = (v3202 ^ v3180)
   t23 = (v3209 * v3156)
   t24 = (v3216 ^ v3145)
   t25 = (v3238 ^ v3220)
   t26 = (v3240 | v3149)
   t27 = concat(0x0, ((v3259 == 1) ? 0x1 : 0x0))
   t28 = (v3265 ^ v3263)
   t29 = (v3267 * v3263)
   t30 = (v3278 >> 0x3c)
   t31 = (v3287 >> 0x20)
   t32 = (v3289 >> (zext<64>(extract<7:0>(v3280)) & 0x3f))
   t33 = (v3296 ^ v3274)
   t34 = (v3303 * v3263)
   t35 = (v3310 ^ v3145)
   t36 = concat(0x0, ((v3329 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3337)
   t38 = (v4079 ^ v4077)
   t39 = (v4081 * v4077)
   t40 = (v4092 >> 0x3c)
   t41 = (v4101 >> 0x20)
   t42 = (v4103 >> (zext<64>(extract<7:0>(v4094)) & 0x3f))
   t43 = (v4119 ^ v4117)
   t44 = (v4121 * v4117)
   t45 = (v4132 >> 0x3c)
   t46 = (v4141 >> 0x20)
   t47 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t48 = (v4110 ^ v4088)
   t49 = (v4157 * v4077)
   t50 = (v4150 ^ v4128)
   t51 = (v4168 * v4117)
   t52 = (v4164 ^ v4175)
   t53 = (v4186 ^ v4179)
   t54 = (v4208 ^ v4195)
   t55 = (v4210 * v4195)
   t56 = (v4221 >> 0x3c)
   t57 = (v4230 >> 0x20)
   t58 = (v4232 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t59 = (v4239 ^ v4217)
   t60 = (v4246 * v4195)
   t61 = (v4253 ^ v4175)
   t62 = (v4264 ^ v4257)
   t63 = (v4266 | v4188)
   t64 = concat(extract<63:8>(v4188), ((v4289 == 1) ? 0x1 : 0x0))
   t65 = (v4075 ^ v4293)
   t66 = (v4295 * v4293)
   t67 = (v4306 >> 0x3c)
   t68 = (v4315 >> 0x20)
   t69 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
   t70 = (v4324 ^ v4302)
   t71 = (v4331 * v4293)
   t72 = concat(extract<63:8>(v4188), 0x0)
   t73 = (v4338 ^ v4175)
   t74 = concat(0x0, ((v4364 == 1) ? 0x1 : 0x0))
   t75 = (v4525 ^ v4523)
   t76 = (v4527 * v4523)
   t77 = (v4538 >> 0x3c)
   t78 = (v4547 >> 0x20)
   t79 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
   t80 = (v4556 ^ v4534)
   t81 = (v4563 * v4523)
   t82 = (v4570 ^ v3145)
   t83 = (v4601 - v4594)
   t84 = (v4605 + v4624)
   t85 = (v4626 * v4628)
   t86 = (v4594 + v4630)
   t87 = (v4624 - v4645)
   t88 = (v4683 + v4664)
   t89 = (v4719 + v4574)
   t90 = (v4721 * v4628)
   t91 = (v4783 - v4729)
   t92 = (v4793 + v4729)
   t93 = (v4890 - v4908)
   t94 = (v4924 + v4916)
   t95 = (v5146 - v5120)
   t96 = (v5139 - v5120)
   t97 = (v5178 + v5170)
   t98 = (v5190 ^ v5188)
   t99 = (v5192 * v5188)
  t100 = (v5203 >> 0x3c)
  t101 = (v5212 >> 0x20)
  t102 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
  t103 = (v5221 ^ v5199)
  t104 = (v5228 * v5188)
  t105 = (v5235 ^ v4175)
  t106 = (v5271 - v5120)
  t107 = (v5297 - v5263)
  t108 = (v5319 + v5311)
  t109 = (v5263 + v4968)
  t110 = (v5350 + v5362)
  t111 = (v5410 * v5412)
  t112 = (v5414 + v4983)
  t113 = (v5404 - v5437)
  t114 = (v5439 + v5395)
  t115 = (v5455 + v5447)
  t116 = (v5437 + v5467)
  t117 = (v5406 - v5471)
  t118 = (v5487 + v5479)
  t119 = (v5503 - v5471)
  t120 = (v5544 - v4645)
  t121 = (v5559 + v5551)
  t122 = (v5593 + v5589)
  t123 = (v5603 - v5595)
  t124 = (v5613 - v5589)
  t125 = (v5638 + v5646)
  t126 = zext<?>(v5703)
  t127 = (v5704 ^ v5678)
  t128 = (v5814 * v5412)
  t129 = (v5820 + v5816)
  t130 = (v5816 - v5830)
  t131 = (v5853 + v5845)
  t132 = (v6028 + v6020)
  t133 = (v6063 + v6055)
  t134 = -(v5515)
  t135 = (v6199 - v6201)
  t136 = (v6211 * v3338)
  t137 = (v6201 + v6213)
  t138 = (v5737 - v6217)
  t139 = (v6233 + v6225)
  t140 = (v6213 + v6243)
  t141 = (v6203 - v6247)
  t142 = -(v6217)
  t143 = (v6217 + v6243)
  t144 = (v6265 - v6243)
  t145 = (v6358 - v5589)
  t146 = (v5589 + v4645)
  t147 = (v6450 + v6442)
  t148 = (v6483 | v4765)
  t149 = (v6508 * v6535)
  t150 = (v6579 - v6581)
  t151 = (v6591 + v6583)
  t152 = (v6623 + v6617)
  t153 = (v6864 - v6862)
  t154 = (v6874 + v6866)
  t155 = (v6862 + v4968)
  t156 = (v6894 + v6892)
  t157 = (v6937 + v6929)
  t158 = (v6959 + v6951)
  t159 = (v6961 + 0x48126)
  t160 = (v6981 + v5830)
  t161 = (v7031 + v7023)
  t162 = (v7033 + v5372)
  t163 = zext<?>(v7261)
  t164 = (v7093 * v7264)
  t165 = (v7270 >> 0x20)
  t166 = (v7279 >> 0x3c)
  t167 = (v7272 >> (zext<64>(extract<7:0>(v7281)) & 0x3f))
  t168 = (v7288 ^ v7266)
  t169 = (v7295 * v7264)
  t170 = (v7302 ^ v7259)
  t171 = (v7315 * v7306)
  t172 = (v7321 ^ v7317)
  t173 = (v8130 + v8143)
  t174 = (v8130 >> 0x29)
  t175 = (v8145 & v8154)
  t176 = zext<?>(v8171)
  t177 = (v8172 << 0x29)
  t178 = (v8182 | v8156)
  t179 = (v8308 - v8189)
  t180 = (v8189 - v8665)
  t181 = (v9800 ^ v9796)
  t182 = (v9802 * v9796)
  t183 = (v9813 >> 0x3c)
  t184 = (v9822 >> 0x20)
  t185 = (v9824 >> (zext<64>(extract<7:0>(v9815)) & 0x3f))
  t186 = (v9831 ^ v9809)
  t187 = (v9847 ^ v9845)
  t188 = (v9849 * v9845)
  t189 = (v9860 >> 0x3c)
  t190 = (v9869 >> 0x20)
  t191 = (v9871 >> (zext<64>(extract<7:0>(v9862)) & 0x3f))
  t192 = (v9838 * v9796)
  t193 = (v9878 ^ v9856)
  t194 = (v9889 * v9845)
  t195 = (v9896 ^ v9885)
  t196 = (v9909 ^ v9907)
  t197 = (v9911 * v9907)
  t198 = (v9922 >> 0x3c)
  t199 = (v9931 >> 0x20)
  t200 = (v9933 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t201 = (v9947 + v9900)
  t202 = (v9940 ^ v9918)
  t203 = (v9957 * v9907)
  t204 = (v9964 ^ v9885)
  t205 = (v9975 ^ v9968)
  t206 = (v9986 ^ v9984)
  t207 = (v9988 * v9984)
  t208 = (v9999 >> 0x3c)
  t209 = (v10008 >> 0x20)
  t210 = (v10010 >> (zext<64>(extract<7:0>(v10001)) & 0x3f))
  t211 = (v10017 ^ v9995)
  t212 = (v10024 * v9984)
  t213 = (v10031 ^ v9885)
  t214 = (v10042 ^ v10035)
  t215 = (v10044 | v9977)
  t216 = concat(0x0, ((v10096 == 1) ? 0x1 : 0x0))
  t217 = (v9798 ^ v10106)
  t218 = (v10108 * v10106)
  t219 = (v10119 >> 0x3c)
  t220 = (v10128 >> 0x20)
  t221 = (v10130 >> (zext<64>(extract<7:0>(v10121)) & 0x3f))
  t222 = (v10137 ^ v10115)
  t223 = (v10177 * v10106)
  t224 = (v10184 ^ v9885)
  t225 = concat(0x0, ((v10203 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v10324)
  t227 = (v10325 * v9949)
  t228 = (v10547 - v10336)
  t229 = (v10562 + 0x6af)
  t230 = (v10578 + v10549)
  t231 = (v10808 - v10800)
  t232 = (v10818 + v10810)
  t233 = (v11040 - v10832)
  t234 = (v11246 - v10832)
  t235 = (v11248 - v11063)
  t236 = (v11264 + v11256)
  t237 = (v11474 + v10832)
  t238 = (v11484 - v11476)
  t239 = (v11662 - v10832)
  t240 = (v11669 - v11063)
  t241 = (v11701 + v11693)
  t242 = (v11476 + v8117)
  t243 = (v11719 + v11744)
  t244 = (v11775 - v11777)
  t245 = (v11874 + v11777)
  t246 = (v11936 * v11932)
  t247 = (v11942 * v11932)
  t248 = (v11952 - v11930)
  t249 = (v11967 + v11959)
  t250 = (v11938 + v11930)
  t251 = (v11985 * v11930)
  t252 = (v11969 + v11944)
  t253 = (v11977 + v11999)
  t254 = (v11944 - v11999)
  t255 = (v11987 + v12011)
  t256 = (v12391 - v12393)
  t257 = (v12403 + v12393)
  t258 = (v12461 - v12463)
  t259 = (v12473 + v12463)
  t260 = -(v12496)
  t261 = (v12518 - v12510)
  t262 = (v12534 + v12510)
  t263 = (v12496 + v12538)
  t264 = -(v12538)
  t265 = (v12808 - v12806)
  t266 = -(v12806)
  t267 = (v12822 - v12818)
  t268 = (v12838 + v12818)
  t269 = (v12806 + v12842)
  t270 = -(v12842)
  t271 = (v13016 - v13024)
  t272 = (v13034 + v13026)
  t273 = (v13024 + v13046)
  t274 = (v13058 + v13054)
  t275 = (v13260 + v11754)
  t276 = (v13424 * v13422)
  t277 = (v13430 >> 0x20)
  t278 = (v13439 >> 0x3c)
  t279 = (v13432 >> (zext<64>(extract<7:0>(v13441)) & 0x3f))
  t280 = (v13448 ^ v13426)
  t281 = (v13455 * v13422)
  t282 = (v13462 ^ v13310)
  t283 = (v13473 * v13466)
  t284 = (v13479 ^ v13475)
  t285 = (v13488 * v13466)
  t286 = (v13494 ^ v13490)
  t287 = (v13503 * v13466)
  t288 = (v13509 ^ v13505)
  t289 = extract<63:56>(v2059)
  t290 = extract<55:48>(v2059)
  t291 = extract<47:40>(v2059)
  t292 = extract<39:32>(v2059)
  t293 = extract<31:24>(v2059)
  t294 = extract<23:16>(v2059)
  t295 = extract<15:8>(v2059)
  t296 = extract<63:56>(v2050)
  t297 = extract<55:48>(v2050)
  t298 = extract<47:40>(v2050)
  t299 = extract<39:32>(v2050)
  t300 = extract<31:24>(v2050)
  t301 = extract<23:16>(v2050)
  t302 = extract<15:8>(v2050)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2048)
  t311 = extract<55:48>(v2048)
  t312 = extract<47:40>(v2048)
  t313 = extract<39:32>(v2048)
  t314 = extract<31:24>(v2048)
  t315 = extract<23:16>(v2048)
  t316 = extract<15:8>(v2048)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2054)
  t332 = extract<55:48>(v2054)
  t333 = extract<47:40>(v2054)
  t334 = extract<39:32>(v2054)
  t335 = extract<31:24>(v2054)
  t336 = extract<23:16>(v2054)
  t337 = extract<15:8>(v2054)
  t338 = extract<63:56>(v2051)
  t339 = extract<55:48>(v2051)
  t340 = extract<47:40>(v2051)
  t341 = extract<39:32>(v2051)
  t342 = extract<31:24>(v2051)
  t343 = extract<23:16>(v2051)
  t344 = extract<15:8>(v2051)
  t345 = extract<63:56>(v2247)
  t346 = extract<55:48>(v2247)
  t347 = extract<47:40>(v2247)
  t348 = extract<39:32>(v2247)
  t349 = extract<31:24>(v2247)
  t350 = extract<23:16>(v2247)
  t351 = extract<15:8>(v2247)
  t352 = extract<63:56>(v2058)
  t353 = extract<55:48>(v2058)
  t354 = extract<47:40>(v2058)
  t355 = extract<39:32>(v2058)
  t356 = extract<31:24>(v2058)
  t357 = extract<23:16>(v2058)
  t358 = extract<15:8>(v2058)
  t359 = extract<63:56>(v2053)
  t360 = extract<55:48>(v2053)
  t361 = extract<47:40>(v2053)
  t362 = extract<39:32>(v2053)
  t363 = extract<31:24>(v2053)
  t364 = extract<23:16>(v2053)
  t365 = extract<15:8>(v2053)
  t366 = extract<63:56>(v2057)
  t367 = extract<55:48>(v2057)
  t368 = extract<47:40>(v2057)
  t369 = extract<39:32>(v2057)
  t370 = extract<31:24>(v2057)
  t371 = extract<23:16>(v2057)
  t372 = extract<15:8>(v2057)
  t373 = extract<63:56>(v2805)
  t374 = extract<55:48>(v2805)
  t375 = extract<47:40>(v2805)
  t376 = extract<39:32>(v2805)
  t377 = extract<31:24>(v2805)
  t378 = extract<23:16>(v2805)
  t379 = extract<15:8>(v2805)
  t380 = extract<63:56>(v3145)
  t381 = extract<55:48>(v3145)
  t382 = extract<47:40>(v3145)
  t383 = extract<39:32>(v3145)
  t384 = extract<31:24>(v3145)
  t385 = extract<23:16>(v3145)
  t386 = extract<15:8>(v3145)
  t387 = (v3314 - v3321)
  t388 = (extract<31:0>(v3335) & extract<31:0>(v3261))
  t389 = extract<63:56>(v3338)
  t390 = extract<55:48>(v3338)
  t391 = extract<47:40>(v3338)
  t392 = extract<39:32>(v3338)
  t393 = extract<31:24>(v3337)
  t394 = extract<23:16>(v3337)
  t395 = extract<15:8>(v3337)
  t396 = extract<63:56>(v4075)
  t397 = extract<55:48>(v4075)
  t398 = extract<47:40>(v4075)
  t399 = extract<39:32>(v4075)
  t400 = extract<31:24>(v4075)
  t401 = extract<23:16>(v4075)
  t402 = extract<15:8>(v4075)
  t403 = (v4349 - v4356)
  t404 = extract<63:56>(v4574)
  t405 = extract<55:48>(v4574)
  t406 = extract<47:40>(v4574)
  t407 = extract<39:32>(v4574)
  t408 = extract<31:24>(v4574)
  t409 = extract<23:16>(v4574)
  t410 = extract<15:8>(v4574)
  t411 = extract<63:56>(v4605)
  t412 = extract<55:48>(v4605)
  t413 = extract<47:40>(v4605)
  t414 = extract<39:32>(v4605)
  t415 = extract<31:24>(v4605)
  t416 = extract<23:16>(v4605)
  t417 = extract<15:8>(v4605)
  t418 = extract<63:56>(v4630)
  t419 = extract<55:48>(v4630)
  t420 = extract<47:40>(v4630)
  t421 = extract<39:32>(v4630)
  t422 = extract<31:24>(v4630)
  t423 = extract<23:16>(v4630)
  t424 = extract<15:8>(v4630)
  t425 = extract<63:56>(v4645)
  t426 = extract<55:48>(v4645)
  t427 = extract<47:40>(v4645)
  t428 = extract<39:32>(v4645)
  t429 = extract<31:24>(v4645)
  t430 = extract<23:16>(v4645)
  t431 = extract<15:8>(v4645)
  t432 = extract<63:56>(v4664)
  t433 = extract<55:48>(v4664)
  t434 = extract<47:40>(v4664)
  t435 = extract<39:32>(v4664)
  t436 = extract<31:24>(v4664)
  t437 = extract<23:16>(v4664)
  t438 = extract<15:8>(v4664)
  t439 = extract<63:56>(v4685)
  t440 = extract<55:48>(v4685)
  t441 = extract<47:40>(v4685)
  t442 = extract<39:32>(v4685)
  t443 = extract<31:24>(v4685)
  t444 = extract<23:16>(v4685)
  t445 = extract<15:8>(v4685)
  t446 = extract<63:56>(v4970)
  t447 = extract<55:48>(v4970)
  t448 = extract<47:40>(v4970)
  t449 = extract<39:32>(v4970)
  t450 = extract<31:24>(v4970)
  t451 = extract<23:16>(v4970)
  t452 = extract<15:8>(v4970)
  t453 = extract<63:56>(v4985)
  t454 = extract<55:48>(v4985)
  t455 = extract<47:40>(v4985)
  t456 = extract<39:32>(v4985)
  t457 = extract<31:24>(v4985)
  t458 = extract<23:16>(v4985)
  t459 = extract<15:8>(v4985)
  t460 = extract<63:56>(v4998)
  t461 = extract<55:48>(v4998)
  t462 = extract<47:40>(v4998)
  t463 = extract<39:32>(v4998)
  t464 = extract<31:24>(v4998)
  t465 = extract<23:16>(v4998)
  t466 = extract<15:8>(v4998)
  t467 = extract<63:56>(v5011)
  t468 = extract<55:48>(v5011)
  t469 = extract<47:40>(v5011)
  t470 = extract<39:32>(v5011)
  t471 = extract<31:24>(v5011)
  t472 = extract<23:16>(v5011)
  t473 = extract<15:8>(v5011)
  t474 = extract<63:56>(v5239)
  t475 = extract<55:48>(v5239)
  t476 = extract<47:40>(v5239)
  t477 = extract<39:32>(v5239)
  t478 = extract<31:24>(v5239)
  t479 = extract<23:16>(v5239)
  t480 = extract<15:8>(v5239)
  t481 = extract<63:56>(v5372)
  t482 = extract<55:48>(v5372)
  t483 = extract<47:40>(v5372)
  t484 = extract<39:32>(v5372)
  t485 = extract<31:24>(v5372)
  t486 = extract<23:16>(v5372)
  t487 = extract<15:8>(v5372)
  t488 = extract<63:56>(v5418)
  t489 = extract<55:48>(v5418)
  t490 = extract<47:40>(v5418)
  t491 = extract<39:32>(v5418)
  t492 = extract<31:24>(v5418)
  t493 = extract<23:16>(v5418)
  t494 = extract<15:8>(v5418)
  t495 = extract<63:56>(v5523)
  t496 = extract<55:48>(v5523)
  t497 = extract<47:40>(v5523)
  t498 = extract<39:32>(v5523)
  t499 = extract<31:24>(v5523)
  t500 = extract<23:16>(v5523)
  t501 = extract<15:8>(v5523)
  t502 = extract<63:56>(v5648)
  t503 = extract<55:48>(v5648)
  t504 = extract<47:40>(v5648)
  t505 = extract<39:32>(v5648)
  t506 = extract<31:24>(v5648)
  t507 = extract<23:16>(v5648)
  t508 = extract<15:8>(v5648)
  t509 = (0xa64ec463 * extract<31:0>(v4998))
  t510 = extract<63:56>(v5830)
  t511 = extract<55:48>(v5830)
  t512 = extract<47:40>(v5830)
  t513 = extract<39:32>(v5830)
  t514 = extract<31:24>(v5830)
  t515 = extract<23:16>(v5830)
  t516 = extract<15:8>(v5830)
  t517 = extract<63:56>(v6175)
  t518 = extract<55:48>(v6175)
  t519 = extract<47:40>(v6175)
  t520 = extract<39:32>(v6175)
  t521 = extract<31:24>(v6175)
  t522 = extract<23:16>(v6175)
  t523 = extract<15:8>(v6175)
  t524 = extract<63:56>(v6165)
  t525 = extract<55:48>(v6165)
  t526 = extract<47:40>(v6165)
  t527 = extract<39:32>(v6165)
  t528 = extract<31:24>(v6165)
  t529 = extract<23:16>(v6165)
  t530 = extract<15:8>(v6165)
  t531 = extract<63:56>(v6337)
  t532 = extract<55:48>(v6337)
  t533 = extract<47:40>(v6337)
  t534 = extract<39:32>(v6337)
  t535 = extract<31:24>(v6337)
  t536 = extract<23:16>(v6337)
  t537 = extract<15:8>(v6337)
  t538 = extract<63:56>(v6464)
  t539 = extract<55:48>(v6464)
  t540 = extract<47:40>(v6464)
  t541 = extract<39:32>(v6464)
  t542 = extract<31:24>(v6464)
  t543 = extract<23:16>(v6464)
  t544 = extract<15:8>(v6464)
  t545 = extract<63:56>(v6547)
  t546 = extract<55:48>(v6547)
  t547 = extract<47:40>(v6547)
  t548 = extract<39:32>(v6547)
  t549 = extract<31:24>(v6547)
  t550 = extract<23:16>(v6547)
  t551 = extract<15:8>(v6547)
  t552 = extract<63:56>(v6631)
  t553 = extract<55:48>(v6631)
  t554 = extract<47:40>(v6631)
  t555 = extract<39:32>(v6631)
  t556 = extract<31:24>(v6631)
  t557 = extract<23:16>(v6631)
  t558 = extract<15:8>(v6631)
  t559 = extract<63:56>(v6908)
  t560 = extract<55:48>(v6908)
  t561 = extract<47:40>(v6908)
  t562 = extract<39:32>(v6908)
  t563 = extract<31:24>(v6908)
  t564 = extract<23:16>(v6908)
  t565 = extract<15:8>(v6908)
  t566 = extract<63:56>(v7099)
  t567 = extract<55:48>(v7099)
  t568 = extract<47:40>(v7099)
  t569 = extract<39:32>(v7099)
  t570 = extract<31:24>(v7099)
  t571 = extract<23:16>(v7099)
  t572 = extract<15:8>(v7099)
  t573 = extract<63:56>(v7103)
  t574 = extract<55:48>(v7103)
  t575 = extract<47:40>(v7103)
  t576 = extract<39:32>(v7103)
  t577 = extract<31:24>(v7103)
  t578 = extract<23:16>(v7103)
  t579 = extract<15:8>(v7103)
  t580 = extract<63:56>(v7123)
  t581 = extract<55:48>(v7123)
  t582 = extract<47:40>(v7123)
  t583 = extract<39:32>(v7123)
  t584 = extract<31:24>(v7123)
  t585 = extract<23:16>(v7123)
  t586 = extract<15:8>(v7123)
  t587 = extract<63:56>(v7119)
  t588 = extract<55:48>(v7119)
  t589 = extract<47:40>(v7119)
  t590 = extract<39:32>(v7119)
  t591 = extract<31:24>(v7119)
  t592 = extract<23:16>(v7119)
  t593 = extract<15:8>(v7119)
  t594 = extract<63:56>(v7077)
  t595 = extract<55:48>(v7077)
  t596 = extract<47:40>(v7077)
  t597 = extract<39:32>(v7077)
  t598 = extract<31:24>(v7077)
  t599 = extract<23:16>(v7077)
  t600 = extract<15:8>(v7077)
  t601 = extract<63:56>(v7133)
  t602 = extract<55:48>(v7133)
  t603 = extract<47:40>(v7133)
  t604 = extract<39:32>(v7133)
  t605 = extract<31:24>(v7133)
  t606 = extract<23:16>(v7133)
  t607 = extract<15:8>(v7133)
  t608 = extract<63:56>(v7111)
  t609 = extract<55:48>(v7111)
  t610 = extract<47:40>(v7111)
  t611 = extract<39:32>(v7111)
  t612 = extract<31:24>(v7111)
  t613 = extract<23:16>(v7111)
  t614 = extract<15:8>(v7111)
  t615 = extract<31:0>(v7091)
  t616 = extract<63:56>(v7363)
  t617 = extract<55:48>(v7363)
  t618 = extract<47:40>(v7363)
  t619 = extract<39:32>(v7363)
  t620 = extract<31:24>(v7363)
  t621 = extract<23:16>(v7363)
  t622 = extract<15:8>(v7363)
  t623 = extract<63:56>(v7083)
  t624 = extract<55:48>(v7083)
  t625 = extract<47:40>(v7083)
  t626 = extract<39:32>(v7083)
  t627 = extract<31:24>(v7083)
  t628 = extract<23:16>(v7083)
  t629 = extract<15:8>(v7083)
  t630 = extract<63:56>(v7357)
  t631 = extract<55:48>(v7357)
  t632 = extract<47:40>(v7357)
  t633 = extract<39:32>(v7357)
  t634 = extract<31:24>(v7357)
  t635 = extract<23:16>(v7357)
  t636 = extract<15:8>(v7357)
  t637 = extract<63:56>(v7317)
  t638 = extract<55:48>(v7317)
  t639 = extract<47:40>(v7317)
  t640 = extract<39:32>(v7317)
  t641 = extract<31:24>(v7317)
  t642 = extract<23:16>(v7317)
  t643 = extract<15:8>(v7317)
  t644 = extract<63:56>(v7323)
  t645 = extract<55:48>(v7323)
  t646 = extract<47:40>(v7323)
  t647 = extract<39:32>(v7323)
  t648 = extract<31:24>(v7323)
  t649 = extract<23:16>(v7323)
  t650 = extract<15:8>(v7323)
  t651 = extract<63:56>(v7378)
  t652 = extract<55:48>(v7378)
  t653 = extract<47:40>(v7378)
  t654 = extract<39:32>(v7378)
  t655 = extract<31:24>(v7378)
  t656 = extract<23:16>(v7378)
  t657 = extract<15:8>(v7378)
  t658 = extract<63:56>(v7375)
  t659 = extract<55:48>(v7375)
  t660 = extract<47:40>(v7375)
  t661 = extract<39:32>(v7375)
  t662 = extract<31:24>(v7375)
  t663 = extract<23:16>(v7375)
  t664 = extract<15:8>(v7375)
  t665 = extract<63:56>(v7105)
  t666 = extract<55:48>(v7105)
  t667 = extract<47:40>(v7105)
  t668 = extract<39:32>(v7105)
  t669 = extract<31:24>(v7105)
  t670 = extract<23:16>(v7105)
  t671 = extract<15:8>(v7105)
  t672 = extract<63:56>(v7570)
  t673 = extract<55:48>(v7570)
  t674 = extract<47:40>(v7570)
  t675 = extract<39:32>(v7570)
  t676 = extract<31:24>(v7570)
  t677 = extract<23:16>(v7570)
  t678 = extract<15:8>(v7570)
  t679 = extract<63:56>(v7366)
  t680 = extract<55:48>(v7366)
  t681 = extract<47:40>(v7366)
  t682 = extract<39:32>(v7366)
  t683 = extract<31:24>(v7366)
  t684 = extract<23:16>(v7366)
  t685 = extract<15:8>(v7366)
  t686 = extract<63:56>(v7372)
  t687 = extract<55:48>(v7372)
  t688 = extract<47:40>(v7372)
  t689 = extract<39:32>(v7372)
  t690 = extract<31:24>(v7372)
  t691 = extract<23:16>(v7372)
  t692 = extract<15:8>(v7372)
  t693 = extract<63:56>(v7360)
  t694 = extract<55:48>(v7360)
  t695 = extract<47:40>(v7360)
  t696 = extract<39:32>(v7360)
  t697 = extract<31:24>(v7360)
  t698 = extract<23:16>(v7360)
  t699 = extract<15:8>(v7360)
  t700 = extract<63:56>(v8130)
  t701 = extract<55:48>(v8130)
  t702 = extract<47:40>(v8130)
  t703 = extract<39:32>(v8130)
  t704 = extract<31:24>(v8130)
  t705 = extract<23:16>(v8130)
  t706 = extract<15:8>(v8130)
  t707 = (v8156 - v8143)
  t708 = (extract<31:0>(v8147) + zext<?>(v8165))
  t709 = extract<63:56>(v8270)
  t710 = extract<55:48>(v8270)
  t711 = extract<47:40>(v8270)
  t712 = extract<39:32>(v8270)
  t713 = extract<31:24>(v8270)
  t714 = extract<23:16>(v8270)
  t715 = extract<15:8>(v8270)
  t716 = extract<63:56>(v8322)
  t717 = extract<55:48>(v8322)
  t718 = extract<47:40>(v8322)
  t719 = extract<39:32>(v8322)
  t720 = extract<31:24>(v8322)
  t721 = extract<23:16>(v8322)
  t722 = extract<15:8>(v8322)
  t723 = extract<63:56>(v8348)
  t724 = extract<55:48>(v8348)
  t725 = extract<47:40>(v8348)
  t726 = extract<39:32>(v8348)
  t727 = extract<31:24>(v8348)
  t728 = extract<23:16>(v8348)
  t729 = extract<15:8>(v8348)
  t730 = extract<63:56>(v8361)
  t731 = extract<55:48>(v8361)
  t732 = extract<47:40>(v8361)
  t733 = extract<39:32>(v8361)
  t734 = extract<31:24>(v8361)
  t735 = extract<23:16>(v8361)
  t736 = extract<15:8>(v8361)
  t737 = extract<63:56>(v8374)
  t738 = extract<55:48>(v8374)
  t739 = extract<47:40>(v8374)
  t740 = extract<39:32>(v8374)
  t741 = extract<31:24>(v8374)
  t742 = extract<23:16>(v8374)
  t743 = extract<15:8>(v8374)
  t744 = extract<63:56>(v8400)
  t745 = extract<55:48>(v8400)
  t746 = extract<47:40>(v8400)
  t747 = extract<39:32>(v8400)
  t748 = extract<31:24>(v8400)
  t749 = extract<23:16>(v8400)
  t750 = extract<15:8>(v8400)
  t751 = extract<63:56>(v8426)
  t752 = extract<55:48>(v8426)
  t753 = extract<47:40>(v8426)
  t754 = extract<39:32>(v8426)
  t755 = extract<31:24>(v8426)
  t756 = extract<23:16>(v8426)
  t757 = extract<15:8>(v8426)
  t758 = extract<63:56>(v8452)
  t759 = extract<55:48>(v8452)
  t760 = extract<47:40>(v8452)
  t761 = extract<39:32>(v8452)
  t762 = extract<31:24>(v8452)
  t763 = extract<23:16>(v8452)
  t764 = extract<15:8>(v8452)
  t765 = (v10188 - v10195)
  t766 = (extract<31:0>(v10322) & extract<31:0>(v10104))
  t767 = extract<63:56>(v10336)
  t768 = extract<55:48>(v10336)
  t769 = extract<47:40>(v10336)
  t770 = extract<39:32>(v10336)
  t771 = extract<31:24>(v10336)
  t772 = extract<23:16>(v10336)
  t773 = extract<15:8>(v10336)
  t774 = extract<63:56>(v11754)
  t775 = extract<55:48>(v11754)
  t776 = extract<47:40>(v11754)
  t777 = extract<39:32>(v11754)
  t778 = extract<31:24>(v11754)
  t779 = extract<23:16>(v11754)
  t780 = extract<15:8>(v11754)
  t781 = extract<63:56>(v11762)
  t782 = extract<55:48>(v11762)
  t783 = extract<47:40>(v11762)
  t784 = extract<39:32>(v11762)
  t785 = extract<31:24>(v11762)
  t786 = extract<23:16>(v11762)
  t787 = extract<15:8>(v11762)
  t788 = extract<63:56>(v11878)
  t789 = extract<55:48>(v11878)
  t790 = extract<47:40>(v11878)
  t791 = extract<39:32>(v11878)
  t792 = extract<31:24>(v11878)
  t793 = extract<23:16>(v11878)
  t794 = extract<15:8>(v11878)
  t795 = extract<63:56>(v12051)
  t796 = extract<55:48>(v12051)
  t797 = extract<47:40>(v12051)
  t798 = extract<39:32>(v12051)
  t799 = extract<31:24>(v12051)
  t800 = extract<23:16>(v12051)
  t801 = extract<15:8>(v12051)
  t802 = extract<63:56>(v12262)
  t803 = extract<55:48>(v12262)
  t804 = extract<47:40>(v12262)
  t805 = extract<39:32>(v12262)
  t806 = extract<31:24>(v12262)
  t807 = extract<23:16>(v12262)
  t808 = extract<15:8>(v12262)
  t809 = extract<63:56>(v12407)
  t810 = extract<55:48>(v12407)
  t811 = extract<47:40>(v12407)
  t812 = extract<39:32>(v12407)
  t813 = extract<31:24>(v12407)
  t814 = extract<23:16>(v12407)
  t815 = extract<15:8>(v12407)
  t816 = extract<63:56>(v12477)
  t817 = extract<55:48>(v12477)
  t818 = extract<47:40>(v12477)
  t819 = extract<39:32>(v12477)
  t820 = extract<31:24>(v12477)
  t821 = extract<23:16>(v12477)
  t822 = extract<15:8>(v12477)
  t823 = extract<63:56>(v12568)
  t824 = extract<55:48>(v12568)
  t825 = extract<47:40>(v12568)
  t826 = extract<39:32>(v12568)
  t827 = extract<31:24>(v12568)
  t828 = extract<23:16>(v12568)
  t829 = extract<15:8>(v12568)
  t830 = extract<63:56>(v12870)
  t831 = extract<55:48>(v12870)
  t832 = extract<47:40>(v12870)
  t833 = extract<39:32>(v12870)
  t834 = extract<31:24>(v12870)
  t835 = extract<23:16>(v12870)
  t836 = extract<15:8>(v12870)
  t837 = extract<63:56>(v13066)
  t838 = extract<55:48>(v13066)
  t839 = extract<47:40>(v13066)
  t840 = extract<39:32>(v13066)
  t841 = extract<31:24>(v13066)
  t842 = extract<23:16>(v13066)
  t843 = extract<15:8>(v13066)
  t844 = extract<63:56>(v13346)
  t845 = extract<55:48>(v13346)
  t846 = extract<47:40>(v13346)
  t847 = extract<39:32>(v13346)
  t848 = extract<31:24>(v13346)
  t849 = extract<23:16>(v13346)
  t850 = extract<15:8>(v13346)
  t851 = extract<63:56>(v13304)
  t852 = extract<55:48>(v13304)
  t853 = extract<47:40>(v13304)
  t854 = extract<39:32>(v13304)
  t855 = extract<31:24>(v13304)
  t856 = extract<23:16>(v13304)
  t857 = extract<15:8>(v13304)
  t858 = extract<63:56>(v13338)
  t859 = extract<55:48>(v13338)
  t860 = extract<47:40>(v13338)
  t861 = extract<39:32>(v13338)
  t862 = extract<31:24>(v13338)
  t863 = extract<23:16>(v13338)
  t864 = extract<15:8>(v13338)
  t865 = (v13496 & v13481)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18102051c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18128fbdd: mov rbp, rsp
    rbp = v2783;

    // 0x18128fbe7: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x18128fbec: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x18128fbf4: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x18128fc27: mov r10, rcx
    r10 = v2858;

    // 0x18128fc36: mov rcx, rdx
    rcx = v2807;

    // 0x18128fc39: mov rdi, rdx
    rdi = v2807;

    // 0x18128fc51: mov rsi, rcx
    rsi = v2921;

    // 0x18128fc5b: mov rsi, rdi
    rsi = v2884;

    // 0x18128fc8d: mov rsi, rcx
    rsi = v3011;

    // 0x18128fc9a: mov rdx, r8
    rdx = v2805;

    // 0x18128fc9d: xor rdx, rax
    rdx = t1;

    // 0x18128fca0: imul rdx, rax
    rdx = t2;

    // 0x18128fca4: mov rcx, rdx
    rcx = v3032;

    // 0x18128fca7: shr rcx, 0x3c
    rcx = t3;

    // 0x18128fcab: mov rdi, rdx
    rdi = v3032;

    // 0x18128fcae: shr rdi, 0x20
    rdi = t4;

    // 0x18128fcb2: shr rdi, cl
    rdi = t5;

    // 0x18128fcbd: xor rdi, rdx
    rdi = t6;

    // 0x18128fcc0: imul rdi, rax
    rdi = t7;

    // 0x18128fcce: mov rdx, r8
    rdx = v2805;

    // 0x18128fcd1: xor rdx, rax
    rdx = t8;

    // 0x18128fcd4: imul rdx, rax
    rdx = t9;

    // 0x18128fcd8: mov rcx, rdx
    rcx = v3098;

    // 0x18128fcdb: shr rcx, 0x3c
    rcx = t10;

    // 0x18128fcdf: mov rsi, rdx
    rsi = v3098;

    // 0x18128fce2: shr rsi, 0x20
    rsi = t11;

    // 0x18128fce6: shr rsi, cl
    rsi = t12;

    // 0x18128fce9: xor rsi, rdx
    rsi = t13;

    // 0x18128fcec: imul rsi, rax
    rsi = t14;

    // 0x18128fcf0: xor rsi, rdi
    rsi = t15;

    // 0x18128fcf3: mov r10, rdi
    r10 = v3083;

    // 0x18128fd00: xor rdx, rsi
    rdx = t16;

    // 0x18128fd0d: mov rdi, r8
    rdi = v2805;

    // 0x18128fd14: mov rsi, r8
    rsi = v2805;

    // 0x18128fd17: xor rsi, rax
    rsi = t17;

    // 0x18128fd1a: imul rsi, rax
    rsi = t18;

    // 0x18128fd1e: mov rcx, rsi
    rcx = v3180;

    // 0x18128fd21: shr rcx, 0x3c
    rcx = t19;

    // 0x18128fd25: mov r8, rsi
    r8 = v3180;

    // 0x18128fd28: shr r8, 0x20
    r8 = t20;

    // 0x18128fd2c: shr r8, cl
    r8 = t21;

    // 0x18128fd2f: xor r8, rsi
    r8 = t22;

    // 0x18128fd32: imul r8, rax
    r8 = t23;

    // 0x18128fd36: xor r8, r10
    r8 = t24;

    // 0x18128fd47: xor rcx, r8
    rcx = t25;

    // 0x18128fd4c: or rcx, rdx
    rcx = t26;

    // 0x18128fd4f: sete al
    rax = t27;

    // 0x18128fd5c: mov rsi, rdi
    rsi = v3158;

    // 0x18128fd5f: xor rsi, rdx
    rsi = t28;

    // 0x18128fd62: imul rsi, rdx
    rsi = t29;

    // 0x18128fd66: mov rcx, rsi
    rcx = v3274;

    // 0x18128fd69: shr rcx, 0x3c
    rcx = t30;

    // 0x18128fd6d: mov r8, rsi
    r8 = v3274;

    // 0x18128fd70: shr r8, 0x20
    r8 = t31;

    // 0x18128fd74: shr r8, cl
    r8 = t32;

    // 0x18128fd77: xor r8, rsi
    r8 = t33;

    // 0x18128fd7a: imul r8, rdx
    r8 = t34;

    // 0x18128fd7e: xor r8, r10
    r8 = t35;

    // 0x18128fd8e: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x18128fd9b: sete cl
    rcx = t36;

    // 0x18128fd9e: and ecx, eax
    rcx = t37;

    // 0x18128fdc2: mov rsi, r8
    rsi = v3331;

    // 0x18128fdc5: xor rsi, rdx
    rsi = v3375;

    // 0x18128fdcc: mov rcx, rsi
    rcx = v3386;

    // 0x18128fdd3: mov rax, rsi
    rax = v3386;

    // 0x18128fdea: mov r10, r8
    r10 = v3331;

    // 0x18128fded: xor r10, rsi
    r10 = v3422;

    // 0x18128fdf4: mov rcx, r10
    rcx = v3433;

    // 0x18128fdfb: mov r11, r10
    r11 = v3433;

    // 0x18128fe37: mov rdx, r8
    rdx = v3331;

    // 0x18128fe3a: xor rdx, rax
    rdx = v3524;

    // 0x18128fe41: mov rcx, rdx
    rcx = v3535;

    // 0x18128fe48: mov rsi, rdx
    rsi = v3535;

    // 0x18128fe80: mov rdx, r8
    rdx = v3331;

    // 0x18128fe83: xor rdx, rax
    rdx = v3622;

    // 0x18128fe8a: mov rcx, rdx
    rcx = v3633;

    // 0x18128fe91: mov rsi, rdx
    rsi = v3633;

    // 0x18128fece: mov r10, r12
    r10 = v2673;

    // 0x18128fee5: mov rsi, r8
    rsi = v3331;

    // 0x18128fee8: xor rsi, r15
    rsi = v3751;

    // 0x18128feef: mov rcx, rsi
    rcx = v3762;

    // 0x18128fef6: mov rdi, rsi
    rdi = v3762;

    // 0x18128ff0a: mov rax, r8
    rax = v3331;

    // 0x18128ff0d: xor rax, rdx
    rax = v3791;

    // 0x18128ff14: mov rcx, rax
    rcx = v3802;

    // 0x18128ff1b: mov r13, rax
    r13 = v3802;

    // 0x18128ff54: mov rsi, r8
    rsi = v3331;

    // 0x18128ff57: xor rsi, rdx
    rsi = v3869;

    // 0x18128ff5e: mov rcx, rsi
    rcx = v3891;

    // 0x18128ff65: mov r15, rsi
    r15 = v3891;

    // 0x18128ffa3: mov rsi, r8
    rsi = v3331;

    // 0x18128ffa6: xor rsi, rdx
    rsi = v3976;

    // 0x18128ffad: mov rcx, rsi
    rcx = v3987;

    // 0x18128ffb4: mov r13, rsi
    r13 = v3987;

    // 0x18128ffed: mov r8, qword ptr [r10 + 0xc8]
    r8 = v2051;

    // 0x18128fffe: mov rax, r8
    rax = v4075;

    // 0x181290001: xor rax, rdx
    rax = t38;

    // 0x181290004: imul rax, rdx
    rax = t39;

    // 0x181290008: mov rcx, rax
    rcx = v4088;

    // 0x18129000b: shr rcx, 0x3c
    rcx = t40;

    // 0x18129000f: mov r12, rax
    r12 = v4088;

    // 0x181290012: shr r12, 0x20
    r12 = t41;

    // 0x181290016: shr r12, cl
    r12 = t42;

    // 0x181290023: mov r13, r8
    r13 = v4075;

    // 0x181290026: xor r13, rsi
    r13 = t43;

    // 0x181290029: imul r13, rsi
    r13 = t44;

    // 0x18129002d: mov rcx, r13
    rcx = v4128;

    // 0x181290030: shr rcx, 0x3c
    rcx = t45;

    // 0x181290034: mov rbx, r13
    rbx = v4128;

    // 0x181290037: shr rbx, 0x20
    rbx = t46;

    // 0x18129003b: shr rbx, cl
    rbx = t47;

    // 0x18129003e: xor r12, rax
    r12 = t48;

    // 0x181290041: imul r12, rdx
    r12 = t49;

    // 0x181290045: xor rbx, r13
    rbx = t50;

    // 0x181290048: imul rbx, rsi
    rbx = t51;

    // 0x18129004c: xor r12, rbx
    r12 = t52;

    // 0x181290059: xor rax, r12
    rax = t53;

    // 0x18129006d: mov rsi, r8
    rsi = v4075;

    // 0x181290070: xor rsi, rdx
    rsi = t54;

    // 0x181290073: imul rsi, rdx
    rsi = t55;

    // 0x181290077: mov rcx, rsi
    rcx = v4217;

    // 0x18129007a: shr rcx, 0x3c
    rcx = t56;

    // 0x18129007e: mov r12, rsi
    r12 = v4217;

    // 0x181290081: shr r12, 0x20
    r12 = t57;

    // 0x181290085: shr r12, cl
    r12 = t58;

    // 0x181290088: xor r12, rsi
    r12 = t59;

    // 0x18129008b: imul r12, rdx
    r12 = t60;

    // 0x18129008f: xor r12, rbx
    r12 = t61;

    // 0x18129009c: xor rcx, r12
    rcx = t62;

    // 0x1812900a2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2858;

    // 0x1812900a9: or rcx, rax
    rcx = t63;

    // 0x1812900ac: sete al
    rax = t64;

    // 0x1812900b9: xor r8, rdi
    r8 = t65;

    // 0x1812900bc: imul r8, rdi
    r8 = t66;

    // 0x1812900c0: mov rcx, r8
    rcx = v4302;

    // 0x1812900c3: shr rcx, 0x3c
    rcx = t67;

    // 0x1812900c7: mov r13, r8
    r13 = v4302;

    // 0x1812900ca: shr r13, 0x20
    r13 = t68;

    // 0x1812900ce: shr r13, cl
    r13 = t69;

    // 0x1812900d1: xor r13, r8
    r13 = t70;

    // 0x1812900d4: imul r13, rdi
    r13 = t71;

    // 0x1812900d8: and al, dl
    rax = t72;

    // 0x1812900da: xor r13, rbx
    r13 = t73;

    // 0x1812900ef: sete cl
    rcx = t74;

    // 0x181290109: or r14, rax
    r14 = v4390;

    // 0x18129010c: or r14, qword ptr [rbp - 0x10]
    r14 = v3609;

    // 0x181290114: or r14, qword ptr [rbp - 0x40]
    r14 = v4417;

    // 0x181290120: or rcx, rax
    rcx = v4431;

    // 0x18129012a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4057;

    // 0x181290131: or r14, r13
    r14 = v4424;

    // 0x181290134: or r14, rcx
    r14 = v4464;

    // 0x181290141: imul rax, r14
    rax = v4478;

    // 0x181290152: mov r8, rcx
    r8 = v4486;

    // 0x181290175: mov rsi, qword ptr [rbp - 8]
    rsi = v2805;

    // 0x181290179: xor rsi, rax
    rsi = t75;

    // 0x18129017c: imul rsi, rax
    rsi = t76;

    // 0x181290180: mov rcx, rsi
    rcx = v4534;

    // 0x181290183: shr rcx, 0x3c
    rcx = t77;

    // 0x181290187: mov rdx, rsi
    rdx = v4534;

    // 0x18129018a: shr rdx, 0x20
    rdx = t78;

    // 0x18129018e: shr rdx, cl
    rdx = t79;

    // 0x181290191: xor rdx, rsi
    rdx = t80;

    // 0x181290194: imul rdx, rax
    rdx = t81;

    // 0x181290198: xor rdx, qword ptr [rbp - 0x28]
    rdx = t82;

    // 0x1812901b0: mov rax, qword ptr [r10 + 0x80]
    rax = v2049;

    // 0x1812901b7: mov r12, r10
    r12 = v3732;

    // 0x1812901ba: sub rax, rcx
    rax = t83;

    // 0x1812901cb: lea r10, [rax + rdi]
    r10 = t84;

    // 0x1812901cf: mov rax, qword ptr [rbp - 0x60]
    rax = v3338;

    // 0x1812901d3: imul r10, rax
    r10 = t85;

    // 0x1812901db: add rcx, r10
    rcx = t86;

    // 0x1812901e2: sub rdi, rcx
    rdi = t87;

    // 0x1812901ec: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1812901f4: add rcx, rdi
    rcx = t88;

    // 0x1812901fb: imul r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x181290215: add rdi, rdx
    rdi = t89;

    // 0x181290218: imul rdi, rax
    rdi = t90;

    // 0x181290245: sub r10, rdi
    r10 = t91;

    // 0x181290248: imul r10, rax
    r10 = v4785;

    // 0x18129024c: mov rax, qword ptr [rbp - 0x48]
    rax = v3591;

    // 0x18129025c: mov r8, qword ptr [rbp - 0x18]
    r8 = v3704;

    // 0x181290271: mov r15, qword ptr [rbp - 0x98]
    r15 = v3331;

    // 0x181290278: mov rax, r15
    rax = v4839;

    // 0x18129027b: xor rax, rsi
    rax = v4837;

    // 0x181290282: mov rcx, rax
    rcx = v4850;

    // 0x181290289: mov rdx, rax
    rdx = v4850;

    // 0x1812902a1: add r10, rdi
    r10 = t92;

    // 0x1812902a4: sub rdx, r10
    rdx = t93;

    // 0x1812902b1: add rdi, rdx
    rdi = t94;

    // 0x1812902c7: mov rax, r12
    rax = v4603;

    // 0x1812902d1: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1812902d5: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1812902de: mov r12, qword ptr [r12 + 0x50]
    r12 = v2234;

    // 0x1812902e3: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x1812902ee: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x1812902f9: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x181290319: mov rax, qword ptr [rbp - 0x20]
    rax = v3061;

    // 0x181290338: mov rdx, r15
    rdx = v4839;

    // 0x18129033b: xor rdx, rax
    rdx = v5067;

    // 0x181290342: mov rcx, rdx
    rcx = v5078;

    // 0x181290349: mov r11, rdx
    r11 = v5078;

    // 0x181290350: shr r11, cl
    r11 = v5093;

    // 0x18129035e: add rdi, r10
    rdi = v4908;

    // 0x181290379: sub rax, rdi
    rax = t95;

    // 0x18129037c: mov r14, qword ptr [rbp - 0x90]
    r14 = v4390;

    // 0x181290387: sub r11, rdi
    r11 = t96;

    // 0x18129038a: sub r11, rax
    r11 = v5162;

    // 0x181290397: add rdx, r11
    rdx = t97;

    // 0x1812903a4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4075;

    // 0x1812903ab: xor r10, r9
    r10 = t98;

    // 0x1812903ae: imul r10, r9
    r10 = t99;

    // 0x1812903b2: mov rcx, r10
    rcx = v5199;

    // 0x1812903b5: shr rcx, 0x3c
    rcx = t100;

    // 0x1812903b9: mov rsi, r10
    rsi = v5199;

    // 0x1812903bc: shr rsi, 0x20
    rsi = t101;

    // 0x1812903c0: shr rsi, cl
    rsi = t102;

    // 0x1812903c3: xor rsi, r10
    rsi = t103;

    // 0x1812903c6: imul rsi, r9
    rsi = t104;

    // 0x1812903ca: xor rsi, rbx
    rsi = t105;

    // 0x1812903dc: add r9, rdi
    r9 = v5120;

    // 0x1812903df: mov rcx, rsi
    rcx = v5239;

    // 0x1812903e2: sub rcx, rdi
    rcx = t106;

    // 0x1812903e5: sub rcx, rax
    rcx = v5273;

    // 0x1812903e8: sub rcx, rdx
    rcx = v5281;

    // 0x1812903f5: sub rax, r9
    rax = t107;

    // 0x1812903fd: sub rcx, rax
    rcx = v5289;

    // 0x18129040a: add rdx, rcx
    rdx = t108;

    // 0x18129040d: add r9, r8
    r9 = t109;

    // 0x181290410: mov r11, r8
    r11 = v4968;

    // 0x18129041a: add r9, rax
    r9 = v5329;

    // 0x18129042f: add r9, rax
    r9 = t110;

    // 0x181290432: add r9, rdx
    r9 = v5364;

    // 0x181290443: mov rax, qword ptr [rbp - 0x68]
    rax = v2809;

    // 0x181290454: mov rcx, r12
    rcx = v4983;

    // 0x181290465: mov r9, qword ptr [rbp - 0x60]
    r9 = v3338;

    // 0x181290469: imul rsi, r9
    rsi = t111;

    // 0x18129046d: add rsi, r12
    rsi = t112;

    // 0x181290477: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4970;

    // 0x18129047b: sub rcx, rsi
    rcx = t113;

    // 0x18129047e: add rcx, rdx
    rcx = t114;

    // 0x18129048b: add rdx, rcx
    rdx = t115;

    // 0x18129048e: mov r15, qword ptr [rbp - 0x40]
    r15 = v4765;

    // 0x181290492: imul rdx, r15
    rdx = v5457;

    // 0x181290496: add rsi, rdx
    rsi = t116;

    // 0x181290499: sub r13, rsi
    r13 = t117;

    // 0x1812904a6: add rcx, r13
    rcx = t118;

    // 0x1812904a9: mov r8, qword ptr [rbp - 0x18]
    r8 = v4819;

    // 0x1812904b1: mov r10, qword ptr [rbp - 0x30]
    r10 = v4496;

    // 0x1812904b5: sub r10, rsi
    r10 = t119;

    // 0x1812904b8: lea r13, [rsi + rcx]
    r13 = v5471;

    // 0x1812904bc: add rdx, rcx
    rdx = v5467;

    // 0x1812904bf: sub r10, rcx
    r10 = v5505;

    // 0x1812904d3: sub rcx, qword ptr [rbp - 0x58]
    rcx = t120;

    // 0x1812904e1: add rsi, rcx
    rsi = t121;

    // 0x1812904e4: mov rcx, r8
    rcx = v5497;

    // 0x1812904e7: or rcx, r15
    rcx = v5465;

    // 0x1812904f1: imul rsi, rcx
    rsi = v5561;

    // 0x1812904f5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4630;

    // 0x1812904f9: add rcx, rsi
    rcx = t122;

    // 0x1812904fc: mov rdi, qword ptr [rbp - 8]
    rdi = v4605;

    // 0x181290500: sub rdi, rcx
    rdi = t123;

    // 0x181290503: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4685;

    // 0x181290507: sub rcx, rsi
    rcx = t124;

    // 0x181290512: sub rdi, rcx
    rdi = v5605;

    // 0x18129051f: add rdi, rcx
    rdi = t125;

    // 0x181290551: imul r10d, dword ptr [rbp - 0x50]
    r10 = t126;

    // 0x181290556: xor r10, rdi
    r10 = t127;

    // 0x18129056a: mov r11, rcx
    r11 = v5725;

    // 0x1812905a4: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4057;

    // 0x1812905ab: mov rbx, rdi
    rbx = v5786;

    // 0x1812905ae: mov rax, r8
    rax = v5497;

    // 0x1812905b1: or rbx, r8
    rbx = v5497;

    // 0x1812905c6: imul r8, r9
    r8 = t128;

    // 0x1812905d4: add r9, r8
    r9 = t129;

    // 0x1812905d7: imul r9, r15
    r9 = v5822;

    // 0x1812905df: sub r8, r9
    r8 = t130;

    // 0x1812905ec: add r11, r8
    r11 = t131;

    // 0x1812905f7: mov r15, rax
    r15 = v5790;

    // 0x1812905fa: mov rax, qword ptr [rbp - 0x98]
    rax = v3331;

    // 0x18129061a: mov r12, r9
    r12 = v5899;

    // 0x18129061d: sub r12, rax
    r12 = v5903;

    // 0x181290620: mov r15, qword ptr [rbp - 8]
    r15 = v5648;

    // 0x181290624: mov rax, rdi
    rax = v5786;

    // 0x181290643: add r10, r12
    r10 = v5708;

    // 0x181290646: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4390;

    // 0x181290651: sub r9, r10
    r9 = v5899;

    // 0x181290654: mov rdi, r9
    rdi = v5968;

    // 0x181290662: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5054;

    // 0x181290666: or rdi, r15
    rdi = v5993;

    // 0x181290669: or rdi, rax
    rdi = v5995;

    // 0x181290670: sub r8, r11
    r8 = v5845;

    // 0x18129067d: add rdi, r8
    rdi = t132;

    // 0x181290688: mov r11, rcx
    r11 = v5962;

    // 0x18129068b: sub r8, rdi
    r8 = v6020;

    // 0x181290698: add rcx, r8
    rcx = t133;

    // 0x1812906a3: mov rcx, rax
    rcx = v5915;

    // 0x1812906a6: or rcx, r11
    rcx = v6053;

    // 0x1812906a9: neg rdx
    rdx = t134;

    // 0x1812906ac: mov rax, rdx
    rax = v6097;

    // 0x1812906b3: add r13, rax
    r13 = v5513;

    // 0x1812906b6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5523;

    // 0x1812906ba: sub rdi, rax
    rdi = v6119;

    // 0x1812906bd: sub rdx, rax
    rdx = v6097;

    // 0x1812906c0: mov rax, rdi
    rax = v6121;

    // 0x1812906c8: add r13, rax
    r13 = v6111;

    // 0x1812906cb: sub rdx, rax
    rdx = v6129;

    // 0x1812906ce: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4372;

    // 0x1812906d9: add rdx, r13
    rdx = v6143;

    // 0x1812906dc: mov r13, qword ptr [rbp - 0x100]
    r13 = v4603;

    // 0x1812906e3: mov rax, qword ptr [rbp - 0x48]
    rax = v5372;

    // 0x1812906ef: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4985;

    // 0x1812906f6: mov r11, qword ptr [rbp - 0x110]
    r11 = v5011;

    // 0x1812906fd: sub rdi, r11
    rdi = t135;

    // 0x181290700: mov rax, rdi
    rax = v6203;

    // 0x181290703: imul rax, qword ptr [rbp - 0x60]
    rax = t136;

    // 0x181290708: add r11, rax
    r11 = t137;

    // 0x18129070b: sub r14, r11
    r14 = t138;

    // 0x181290718: add rdx, r14
    rdx = t139;

    // 0x18129071b: imul rdx, qword ptr [rbp - 0xd0]
    rdx = v6235;

    // 0x181290723: add rax, rdx
    rax = t140;

    // 0x181290726: sub rdi, rax
    rdi = t141;

    // 0x181290729: mov r14, qword ptr [rbp - 0x120]
    r14 = v5041;

    // 0x181290730: sub r14, r11
    r14 = t142;

    // 0x181290733: lea rax, [r11 + rdx]
    rax = t143;

    // 0x181290737: sub r14, rdx
    r14 = t144;

    // 0x18129073e: add rax, rcx
    rax = v6273;

    // 0x181290741: sub r14, rcx
    r14 = v6275;

    // 0x181290744: sub rdi, rcx
    rdi = v6255;

    // 0x181290747: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4431;

    // 0x18129074f: add rax, r14
    rax = v6287;

    // 0x181290752: sub rdi, r14
    rdi = v6303;

    // 0x181290759: add rdi, rax
    rdi = v6317;

    // 0x181290760: mov rax, qword ptr [rbp - 0x108]
    rax = v5107;

    // 0x181290767: add rax, qword ptr [rbp - 0x130]
    rax = v4664;

    // 0x18129076e: sub rax, rsi
    rax = t145;

    // 0x181290771: add rsi, qword ptr [rbp - 0x58]
    rsi = t146;

    // 0x181290775: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5623;

    // 0x181290779: sub rax, rdi
    rax = v6366;

    // 0x18129077c: add rsi, rdi
    rsi = v6374;

    // 0x18129077f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5917;

    // 0x181290786: sub rax, rdi
    rax = v6384;

    // 0x181290789: mov r11, qword ptr [rbp - 8]
    r11 = v5648;

    // 0x18129078d: sub r11, rdi
    r11 = v6410;

    // 0x181290790: add rsi, rdi
    rsi = v6392;

    // 0x181290797: mov rdi, rcx
    rdi = v6311;

    // 0x18129079a: sub r11, rax
    r11 = v6412;

    // 0x18129079d: add rsi, rax
    rsi = v6420;

    // 0x1812907aa: add rax, rsi
    rax = t147;

    // 0x1812907b1: add rax, r11
    rax = v6452;

    // 0x1812907bb: mov rax, qword ptr [rbp - 0x60]
    rax = v3338;

    // 0x1812907bf: or rax, qword ptr [rbp - 0x40]
    rax = t148;

    // 0x1812907c3: or rax, qword ptr [rbp - 0x90]
    rax = v6485;

    // 0x1812907ca: mov r11, qword ptr [rbp - 0x148]
    r11 = v4444;

    // 0x1812907d1: or rax, r11
    rax = v6492;

    // 0x1812907d4: or rbx, rax
    rbx = v6501;

    // 0x1812907e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3331;

    // 0x1812907f0: add rax, rcx
    rax = v6521;

    // 0x1812907f5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4998;

    // 0x1812907f9: sub rdx, rcx
    rdx = v6533;

    // 0x1812907fc: imul rbx, rdx
    rbx = t149;

    // 0x181290800: add rbx, rcx
    rbx = v6543;

    // 0x18129080a: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4704;

    // 0x181290818: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4075;

    // 0x18129081f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5746;

    // 0x181290826: sub rdx, rbx
    rdx = t150;

    // 0x181290833: add rcx, rdx
    rcx = t151;

    // 0x181290836: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2828;

    // 0x18129083d: or rdx, qword ptr [rbp - 0xc0]
    rdx = v6601;

    // 0x181290844: or rdx, r15
    rdx = v6603;

    // 0x181290847: imul rdx, rcx
    rdx = v6593;

    // 0x181290858: add rcx, rdx
    rcx = t152;

    // 0x181290862: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2807;

    // 0x181290869: add r12, rcx
    r12 = v6650;

    // 0x18129086c: sub r12, r10
    r12 = v6652;

    // 0x18129086f: add rax, r10
    rax = v5964;

    // 0x181290872: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5978;

    // 0x181290879: sub r12, rdx
    r12 = v6660;

    // 0x18129087c: sub r9, rdx
    r9 = v5968;

    // 0x18129087f: add rax, rdx
    rax = v6676;

    // 0x181290886: sub r9, r12
    r9 = v6686;

    // 0x181290889: add rax, r12
    rax = v6702;

    // 0x181290890: add rax, r9
    rax = v6722;

    // 0x18129089a: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5024;

    // 0x1812908a1: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5766;

    // 0x1812908b8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6002;

    // 0x1812908bc: or rsi, r11
    rsi = v6767;

    // 0x1812908bf: imul rsi, rax
    rsi = v6759;

    // 0x1812908da: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5799;

    // 0x1812908de: sub rcx, rsi
    rcx = v6650;

    // 0x1812908f8: add rcx, rsi
    rcx = v6829;

    // 0x1812908ff: add rcx, rax
    rcx = v6831;

    // 0x181290909: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4574;

    // 0x181290910: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5239;

    // 0x181290917: sub rsi, rcx
    rsi = t153;

    // 0x181290924: add rax, rsi
    rax = t154;

    // 0x181290927: add rcx, qword ptr [rbp - 0xf0]
    rcx = t155;

    // 0x18129092e: mov rsi, rcx
    rsi = v6884;

    // 0x18129093b: add rcx, rsi
    rcx = t156;

    // 0x181290942: add rcx, rax
    rcx = v6896;

    // 0x18129094c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6073;

    // 0x181290950: sub r8, rsi
    r8 = v6055;

    // 0x18129095d: add rax, r8
    rax = t157;

    // 0x181290964: sub r8, rax
    r8 = v6929;

    // 0x181290971: add rcx, r8
    rcx = t158;

    // 0x181290974: add rcx, 0x48126
    rcx = t159;

    // 0x18129097f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5418;

    // 0x181290986: add rdx, qword ptr [rbp - 0x80]
    rdx = t160;

    // 0x18129098a: add rdx, qword ptr [rbp - 0x70]
    rdx = v6983;

    // 0x18129098e: add rdx, qword ptr [rbp - 0x18]
    rdx = v6991;

    // 0x181290992: add rdx, rsi
    rdx = v6999;

    // 0x181290995: add rdx, rax
    rdx = v7007;

    // 0x181290998: add rdx, rcx
    rdx = v7015;

    // 0x1812909a5: add rax, rdx
    rax = t161;

    // 0x1812909a8: add rax, qword ptr [rbp - 0x48]
    rax = t162;

    // 0x1812909ac: mov r12, r13
    r12 = v6173;

    // 0x1812909b6: pop rbp
    rbp = v2057;

    // 0x1803b9a3f: mov rsp, r12
    rsp = v7049;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6165;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6337;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6464;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6547;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6631;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6726;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6790;

    // 0x180196f3b: mov rsi, rdx
    rsi = v7093;

    // 0x180196f3e: mov ebx, ecx
    rbx = t163;

    // 0x180196f4a: imul rdx, rax
    rdx = t164;

    // 0x180196f4e: mov r13, rdx
    r13 = v7266;

    // 0x180196f51: shr r13, 0x20
    r13 = t165;

    // 0x180196f55: mov rcx, rdx
    rcx = v7266;

    // 0x180196f58: shr rcx, 0x3c
    rcx = t166;

    // 0x180196f5c: shr r13, cl
    r13 = t167;

    // 0x180196f5f: xor r13, rdx
    r13 = t168;

    // 0x180196f62: imul r13, rax
    r13 = t169;

    // 0x180196f66: xor r13, rsi
    r13 = t170;

    // 0x180196f7c: imul rcx, r13
    rcx = t171;

    // 0x180196f8a: xor rdx, rcx
    rdx = t172;

    // 0x18019707b: mov rax, r14
    rax = v7340;

    // 0x180197082: pop rbx
    rbx = v7111;

    // 0x180197083: pop rbp
    rbp = v7133;

    // 0x180197084: pop rdi
    rdi = v7077;

    // 0x180197085: pop rsi
    rsi = v7119;

    // 0x180197086: pop r12
    r12 = v7113;

    // 0x180197088: pop r13
    r13 = v7123;

    // 0x18019708a: pop r14
    r14 = v7103;

    // 0x18019708c: pop r15
    r15 = v7099;

    // 0x180390143: pop rax
    rax = v7347;

    // 0x18039025e: pop rbx
    rbx = v7357;

    // 0x18039025f: pop rax
    rax = v7446;

    // 0x1803901b4: pop rax
    rax = v7573;

    // 0x180eb3ce3: mov rax, qword ptr [r12]
    rax = v8000;

    // 0x18152372d: mov rbp, rsp
    rbp = v8093;

    // 0x181523737: mov r13, r12
    r13 = v7996;

    // 0x18152373a: mov rax, qword ptr [r12]
    rax = v8033;

    // 0x181523745: mov rax, qword ptr [r12 + 0x120]
    rax = v7366;

    // 0x181523759: lea rdx, [rax + rcx]
    rdx = t173;

    // 0x18152375d: shr rax, 0x29
    rax = t174;

    // 0x18152376b: and rdx, rsi
    rdx = t175;

    // 0x181523771: adc eax, 0
    rax = t176;

    // 0x181523774: mov r11, qword ptr [r12 + 0x198]
    r11 = v8054;

    // 0x18152377c: shl rax, 0x29
    rax = t177;

    // 0x181523780: or rax, rdx
    rax = t178;

    // 0x1815237c1: mov rcx, qword ptr [r12 + 8]
    rcx = v7363;

    // 0x1815237e9: sub rcx, rax
    rcx = t179;

    // 0x1815237ec: imul rcx, rdx
    rcx = v8310;

    // 0x1815237f0: mov rsi, qword ptr [r12 + 0x38]
    rsi = v7083;

    // 0x1815237fc: mov rbx, qword ptr [r12 + 0x50]
    rbx = v7557;

    // 0x181523808: mov rsi, qword ptr [r12 + 0x78]
    rsi = v7317;

    // 0x181523814: mov rsi, qword ptr [r12 + 0x80]
    rsi = v7323;

    // 0x181523823: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v7375;

    // 0x181523832: mov r15, qword ptr [r12 + 0xc0]
    r15 = v7721;

    // 0x181523841: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v7570;

    // 0x181523850: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v7369;

    // 0x18152385f: mov rsi, qword ptr [r12 + 0x138]
    rsi = v7372;

    // 0x18152386e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7734;

    // 0x18152387d: mov rsi, qword ptr [r12 + 0x178]
    rsi = v7360;

    // 0x18152389a: mov rsi, rcx
    rsi = v8465;

    // 0x18152389d: mov r14, rcx
    r14 = v8465;

    // 0x1815238a0: xor rsi, r8
    rsi = v8467;

    // 0x1815238a7: mov rcx, rsi
    rcx = v8480;

    // 0x1815238ae: mov rdi, rsi
    rdi = v8480;

    // 0x1815238c5: mov r10, r14
    r10 = v8471;

    // 0x1815238c8: xor r10, r9
    r10 = v8516;

    // 0x1815238cf: mov rcx, r10
    rcx = v8527;

    // 0x1815238d6: mov rsi, r10
    rsi = v8527;

    // 0x1815238f8: mov r9, r14
    r9 = v8471;

    // 0x181523902: xor r9, r8
    r9 = v8578;

    // 0x181523909: mov rcx, r9
    rcx = v8600;

    // 0x181523910: mov r10, r9
    r10 = v8600;

    // 0x181523945: sub rax, r12
    rax = t180;

    // 0x18152395b: mov r9, r14
    r9 = v8471;

    // 0x18152395e: xor r9, r8
    r9 = v8691;

    // 0x181523965: mov rcx, r9
    rcx = v8702;

    // 0x18152396c: mov r10, r9
    r10 = v8702;

    // 0x1815239a3: mov rax, r14
    rax = v8785;

    // 0x1815239a9: sub rax, rcx
    rax = v8789;

    // 0x1815239ac: imul rax, rdx
    rax = v8797;

    // 0x1815239d2: mov rax, rdi
    rax = v8844;

    // 0x1815239e2: mov rcx, rdi
    rcx = v8844;

    // 0x1815239ed: mov r8, rdi
    r8 = v8844;

    // 0x181523a2b: mov r15, r14
    r15 = v8785;

    // 0x181523a2e: mov rsi, r14
    rsi = v8785;

    // 0x181523a34: imul rsi, rdx
    rsi = v8956;

    // 0x181523a5d: mov rsi, r14
    rsi = v8785;

    // 0x181523a63: imul rsi, rdx
    rsi = v9033;

    // 0x181523a88: mov rsi, r14
    rsi = v8785;

    // 0x181523a8e: imul rsi, rdx
    rsi = v9110;

    // 0x181523ab0: mov rsi, r14
    rsi = v8785;

    // 0x181523ab6: imul rsi, rdx
    rsi = v9187;

    // 0x181523ad8: mov rsi, r14
    rsi = v8785;

    // 0x181523ade: imul rsi, rdx
    rsi = v9264;

    // 0x181523afe: mov rsi, r14
    rsi = v8785;

    // 0x181523b04: imul rsi, rdx
    rsi = v9330;

    // 0x181523b26: mov r14, qword ptr [rbp - 0x18]
    r14 = v8257;

    // 0x181523b2a: imul rsi, r14
    rsi = v9395;

    // 0x181523b2e: mov rdx, rbx
    rdx = v8335;

    // 0x181523b54: mov r9, qword ptr [rbp - 0x10]
    r9 = v8227;

    // 0x181523b58: imul r10, r9
    r10 = v9446;

    // 0x181523b85: mov rbx, rdi
    rbx = v9485;

    // 0x181523b8c: mov rdi, r8
    rdi = v8870;

    // 0x181523bb9: imul rsi, r14
    rsi = v9590;

    // 0x181523be4: imul r8, r9
    r8 = v9640;

    // 0x181523c34: imul rax, r14
    rax = v9737;

    // 0x181523c48: imul rdi, r9
    rdi = v9776;

    // 0x181523c59: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8361;

    // 0x181523c60: mov r9, rdx
    r9 = v9798;

    // 0x181523c63: xor r9, rax
    r9 = t181;

    // 0x181523c66: imul r9, rax
    r9 = t182;

    // 0x181523c6a: mov rcx, r9
    rcx = v9809;

    // 0x181523c6d: shr rcx, 0x3c
    rcx = t183;

    // 0x181523c71: mov rsi, r9
    rsi = v9809;

    // 0x181523c74: shr rsi, 0x20
    rsi = t184;

    // 0x181523c78: shr rsi, cl
    rsi = t185;

    // 0x181523c7b: xor rsi, r9
    rsi = t186;

    // 0x181523c88: mov rbx, rdx
    rbx = v9798;

    // 0x181523c8b: xor rbx, r9
    rbx = t187;

    // 0x181523c8e: imul rbx, r9
    rbx = t188;

    // 0x181523c92: mov rcx, rbx
    rcx = v9856;

    // 0x181523c95: shr rcx, 0x3c
    rcx = t189;

    // 0x181523c99: mov r11, rbx
    r11 = v9856;

    // 0x181523c9c: shr r11, 0x20
    r11 = t190;

    // 0x181523ca0: shr r11, cl
    r11 = t191;

    // 0x181523ca3: imul rsi, rax
    rsi = t192;

    // 0x181523ca7: xor r11, rbx
    r11 = t193;

    // 0x181523caa: imul r11, r9
    r11 = t194;

    // 0x181523cae: xor r11, rsi
    r11 = t195;

    // 0x181523cbb: mov rax, rdx
    rax = v9798;

    // 0x181523cbe: xor rax, r9
    rax = t196;

    // 0x181523cc1: imul rax, r9
    rax = t197;

    // 0x181523cc5: mov rcx, rax
    rcx = v9918;

    // 0x181523cc8: shr rcx, 0x3c
    rcx = t198;

    // 0x181523ccc: mov rbx, rax
    rbx = v9918;

    // 0x181523ccf: shr rbx, 0x20
    rbx = t199;

    // 0x181523cd3: shr rbx, cl
    rbx = t200;

    // 0x181523ce0: add r15, r11
    r15 = t201;

    // 0x181523ce3: xor rbx, rax
    rbx = t202;

    // 0x181523ce6: imul rbx, r9
    rbx = t203;

    // 0x181523cea: xor rbx, rsi
    rbx = t204;

    // 0x181523cf7: xor rax, rbx
    rax = t205;

    // 0x181523d04: mov r11, rdx
    r11 = v9798;

    // 0x181523d07: xor r11, r14
    r11 = t206;

    // 0x181523d0a: imul r11, r14
    r11 = t207;

    // 0x181523d0e: mov rcx, r11
    rcx = v9995;

    // 0x181523d11: shr rcx, 0x3c
    rcx = t208;

    // 0x181523d15: mov rbx, r11
    rbx = v9995;

    // 0x181523d18: shr rbx, 0x20
    rbx = t209;

    // 0x181523d1c: shr rbx, cl
    rbx = t210;

    // 0x181523d1f: xor rbx, r11
    rbx = t211;

    // 0x181523d22: imul rbx, r14
    rbx = t212;

    // 0x181523d26: xor rbx, rsi
    rbx = t213;

    // 0x181523d33: xor rcx, rbx
    rcx = t214;

    // 0x181523d4f: or rcx, rax
    rcx = t215;

    // 0x181523d59: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8770;

    // 0x181523d5d: lea r13, [rcx + rax]
    r13 = v10098;

    // 0x181523d61: sete bl
    rbx = t216;

    // 0x181523d6e: xor rdx, r11
    rdx = t217;

    // 0x181523d71: imul rdx, r11
    rdx = t218;

    // 0x181523d75: mov rcx, rdx
    rcx = v10115;

    // 0x181523d78: shr rcx, 0x3c
    rcx = t219;

    // 0x181523d7c: mov rax, rdx
    rax = v10115;

    // 0x181523d7f: shr rax, 0x20
    rax = t220;

    // 0x181523d83: shr rax, cl
    rax = t221;

    // 0x181523d86: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8822;

    // 0x181523d90: mov r9, qword ptr [rbp - 0x20]
    r9 = v8805;

    // 0x181523d98: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8933;

    // 0x181523d9f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8904;

    // 0x181523da6: mov r13, qword ptr [rbp - 0x98]
    r13 = v8964;

    // 0x181523db2: xor rax, rdx
    rax = t222;

    // 0x181523db5: imul rax, r11
    rax = t223;

    // 0x181523db9: xor rax, rsi
    rax = t224;

    // 0x181523dc9: mov rax, qword ptr [rbp - 0x90]
    rax = v9013;

    // 0x181523dd0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9041;

    // 0x181523dd7: mov rax, qword ptr [rcx + rax]
    rax = v10160;

    // 0x181523de2: mov rax, qword ptr [rbp - 0x80]
    rax = v9090;

    // 0x181523de6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9118;

    // 0x181523dea: mov rax, qword ptr [rcx + rax]
    rax = v10160;

    // 0x181523df5: mov rax, qword ptr [rbp - 0x70]
    rax = v9167;

    // 0x181523df9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9195;

    // 0x181523dfd: mov rax, qword ptr [rcx + rax]
    rax = v10160;

    // 0x181523e05: mov rax, qword ptr [rbp - 0x60]
    rax = v9244;

    // 0x181523e09: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9272;

    // 0x181523e0d: mov rax, qword ptr [rcx + rax]
    rax = v10160;

    // 0x181523e18: mov rax, qword ptr [rbp - 0x50]
    rax = v9338;

    // 0x181523e1c: mov rax, qword ptr [rax + r12]
    rax = v10160;

    // 0x181523e27: mov rax, qword ptr [rbp - 0x48]
    rax = v9489;

    // 0x181523e33: mov rax, qword ptr [rbp - 0x40]
    rax = v9675;

    // 0x181523e48: sete al
    rax = t225;

    // 0x181523e4b: and eax, ebx
    rax = t226;

    // 0x181523e4d: imul rax, r15
    rax = t227;

    // 0x181523e51: mov r9, rax
    r9 = v10332;

    // 0x181523e5e: mov rsi, r10
    rsi = v10318;

    // 0x181523e61: xor rsi, rdx
    rsi = v10338;

    // 0x181523e68: mov rcx, rsi
    rcx = v10349;

    // 0x181523e6f: mov rax, rsi
    rax = v10349;

    // 0x181523e86: mov r8, r10
    r8 = v10318;

    // 0x181523e89: xor r8, rdi
    r8 = v10385;

    // 0x181523e90: mov rcx, r8
    rcx = v10396;

    // 0x181523e97: mov rsi, r8
    rsi = v10396;

    // 0x181523eb9: mov rdi, r10
    rdi = v10318;

    // 0x181523ebc: xor rdi, rdx
    rdi = v10447;

    // 0x181523ec3: mov rcx, rdi
    rcx = v10458;

    // 0x181523eca: mov r8, rdi
    r8 = v10458;

    // 0x181523ef8: mov r14, qword ptr [rbp - 0xb8]
    r14 = v8180;

    // 0x181523f02: mov r11, qword ptr [rbp - 0x18]
    r11 = v8257;

    // 0x181523f17: mov rsi, r9
    rsi = v10336;

    // 0x181523f21: sub rdx, r9
    rdx = t228;

    // 0x181523f24: add rdx, 0x6af
    rdx = t229;

    // 0x181523f2b: imul rdx, r8
    rdx = v10570;

    // 0x181523f43: mov r8, r10
    r8 = v10318;

    // 0x181523f4a: xor r8, rdi
    r8 = v10602;

    // 0x181523f51: mov rcx, r8
    rcx = v10624;

    // 0x181523f58: mov r9, r8
    r9 = v10624;

    // 0x181523f6c: mov rbx, r11
    rbx = v10664;

    // 0x181523f88: mov r9, rcx
    r9 = v10707;

    // 0x181523f95: mov r8, r10
    r8 = v10318;

    // 0x181523f98: xor r8, rdi
    r8 = v10711;

    // 0x181523f9f: mov rcx, r8
    rcx = v10722;

    // 0x181523fa6: mov r11, r8
    r11 = v10722;

    // 0x181523fcb: add rdx, rsi
    rdx = t230;

    // 0x181523fce: mov rax, r11
    rax = v10782;

    // 0x181523fd1: sub rax, rdx
    rax = t231;

    // 0x181523fde: add r15, rax
    r15 = t232;

    // 0x181523fe5: add r15, rdx
    r15 = v10800;

    // 0x181523ff2: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8439;

    // 0x181523ff9: mov r8, r11
    r8 = v10842;

    // 0x181523ffc: xor r8, rdi
    r8 = v10840;

    // 0x181524003: mov rcx, r8
    rcx = v10853;

    // 0x18152400a: mov rdx, r8
    rdx = v10853;

    // 0x18152401e: mov rbx, r11
    rbx = v10842;

    // 0x181524021: xor rbx, r9
    rbx = v10882;

    // 0x181524028: mov rcx, rbx
    rcx = v10893;

    // 0x18152402f: mov rax, rbx
    rax = v10893;

    // 0x181524061: mov r8, r11
    r8 = v10842;

    // 0x181524064: xor r8, rdx
    r8 = v10960;

    // 0x18152406b: mov rcx, r8
    rcx = v10971;

    // 0x181524072: mov r9, r8
    r9 = v10971;

    // 0x181524096: mov r10, r14
    r10 = v10523;

    // 0x181524099: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8227;

    // 0x1815240aa: sub r14, r15
    r14 = t233;

    // 0x1815240b4: imul r14, rdx
    r14 = v11042;

    // 0x1815240c8: mov r8, r11
    r8 = v10842;

    // 0x1815240cb: xor r8, rdi
    r8 = v11076;

    // 0x1815240d2: mov rcx, r8
    rcx = v11087;

    // 0x1815240d9: mov r9, r8
    r9 = v11087;

    // 0x18152410b: mov rbx, rsi
    rbx = v11157;

    // 0x18152411c: mov rdi, r11
    rdi = v10842;

    // 0x18152411f: xor rdi, rdx
    rdi = v11177;

    // 0x181524126: mov rcx, rdi
    rcx = v11188;

    // 0x18152412d: mov rsi, rdi
    rsi = v11188;

    // 0x181524145: mov rax, rsi
    rax = v11228;

    // 0x181524148: sub rax, r15
    rax = t234;

    // 0x18152414b: sub rax, r14
    rax = t235;

    // 0x181524158: add r8, rax
    r8 = t236;

    // 0x181524165: mov r9, r11
    r9 = v10842;

    // 0x181524168: xor r9, rdi
    r9 = v11274;

    // 0x18152416f: mov rcx, r9
    rcx = v11285;

    // 0x181524176: mov rsi, r9
    rsi = v11285;

    // 0x18152418d: mov rax, r11
    rax = v10842;

    // 0x181524190: xor rax, r12
    rax = v11321;

    // 0x181524197: mov rcx, rax
    rcx = v11332;

    // 0x18152419e: mov r9, rax
    r9 = v11332;

    // 0x1815241c0: mov rdi, r11
    rdi = v10842;

    // 0x1815241c3: xor rdi, rax
    rdi = v11383;

    // 0x1815241ca: mov rcx, rdi
    rcx = v11394;

    // 0x1815241d1: mov r12, rdi
    r12 = v11394;

    // 0x181524206: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9485;

    // 0x18152420d: lea rdi, [r14 + r8]
    rdi = v11063;

    // 0x181524211: add rdi, r15
    rdi = t237;

    // 0x18152421e: sub r12, rdi
    r12 = t238;

    // 0x18152423f: mov rdx, r11
    rdx = v10842;

    // 0x181524242: xor rdx, r9
    rdx = v11527;

    // 0x181524249: mov rcx, rdx
    rcx = v11538;

    // 0x181524250: mov rax, rdx
    rax = v11538;

    // 0x181524285: xor r11, rax
    r11 = v11613;

    // 0x18152428c: mov rcx, r11
    rcx = v11622;

    // 0x181524293: mov rbx, r11
    rbx = v11622;

    // 0x1815242a7: sub rbx, r15
    rbx = t239;

    // 0x1815242aa: sub rbx, r14
    rbx = t240;

    // 0x1815242ad: sub rbx, r8
    rbx = v11677;

    // 0x1815242b0: sub rbx, r12
    rbx = v11685;

    // 0x1815242bd: add rax, rbx
    rax = t241;

    // 0x1815242c0: add rdi, qword ptr [rbp - 0xd8]
    rdi = t242;

    // 0x1815242c7: add rdi, r12
    rdi = v11711;

    // 0x1815242ca: mov r15, rdx
    r15 = v11606;

    // 0x1815242df: add rdi, rcx
    rdi = t243;

    // 0x1815242e2: add rdi, rax
    rdi = v11746;

    // 0x1815242e5: mov r8, rdi
    r8 = v11754;

    // 0x1815242ec: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8270;

    // 0x1815242f3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10243;

    // 0x1815242f7: sub rsi, rdi
    rsi = t244;

    // 0x1815242ff: mov r12, qword ptr [rbp - 0xd0]
    r12 = v8822;

    // 0x181524309: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10689;

    // 0x181524318: or r15, r13
    r15 = v11494;

    // 0x18152431b: mov rbx, r15
    rbx = v11825;

    // 0x18152431e: mov r10, qword ptr [rbp - 0x10]
    r10 = v11157;

    // 0x181524322: or rbx, r10
    rbx = v11834;

    // 0x18152432c: mov r14, qword ptr [rbp - 0x40]
    r14 = v11050;

    // 0x181524330: or rbx, r14
    rbx = v11854;

    // 0x181524337: or rbx, r13
    rbx = v11856;

    // 0x18152433a: mov rax, rsi
    rax = v11779;

    // 0x18152433d: imul rax, rbx
    rax = v11872;

    // 0x181524341: add rax, rdi
    rax = t245;

    // 0x181524344: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8115;

    // 0x181524352: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10529;

    // 0x181524356: or rsi, qword ptr [rbp - 0x18]
    rsi = v11910;

    // 0x18152435e: mov r11, qword ptr [rbp - 0x100]
    r11 = v8322;

    // 0x181524365: imul rsi, r11
    rsi = v11930;

    // 0x181524373: imul rax, rsi
    rax = t246;

    // 0x181524381: imul rdx, rsi
    rdx = t247;

    // 0x18152438f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8180;

    // 0x181524399: sub rsi, r11
    rsi = t248;

    // 0x1815243a6: add r8, rsi
    r8 = t249;

    // 0x1815243a9: add rax, r11
    rax = t250;

    // 0x1815243b6: imul rsi, r11
    rsi = t251;

    // 0x1815243ba: add r8, rdx
    r8 = t252;

    // 0x1815243bd: imul r8, r14
    r8 = v11991;

    // 0x1815243c1: add rax, r8
    rax = t253;

    // 0x1815243c4: sub rdx, r8
    rdx = t254;

    // 0x1815243c7: add rsi, rdx
    rsi = t255;

    // 0x1815243ce: add rax, rsi
    rax = v12003;

    // 0x1815243d1: sub rdx, rsi
    rdx = v12011;

    // 0x1815243d8: add rdx, rax
    rdx = v12031;

    // 0x1815243df: mov rax, r12
    rax = v11791;

    // 0x1815243e5: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8348;

    // 0x1815243ec: mov r8, qword ptr [rbp - 0x78]
    r8 = v10290;

    // 0x1815243f0: sub rsi, r8
    rsi = v12079;

    // 0x1815243f9: or rax, r10
    rax = v11834;

    // 0x181524400: mov r11, qword ptr [rbp - 0x118]
    r11 = v8413;

    // 0x181524407: mov rdx, r11
    rdx = v12111;

    // 0x18152440a: sub rdx, r8
    rdx = v12113;

    // 0x18152440d: sub rdx, rsi
    rdx = v12115;

    // 0x181524410: add rsi, r8
    rsi = v12081;

    // 0x181524413: mov r10, r8
    r10 = v12081;

    // 0x18152441a: add rdx, rsi
    rdx = v12131;

    // 0x181524421: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8361;

    // 0x181524428: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10318;

    // 0x18152442c: sub rsi, rcx
    rsi = v12164;

    // 0x181524440: sub rax, rcx
    rax = v12182;

    // 0x181524443: sub rax, rsi
    rax = v12189;

    // 0x181524453: add rsi, rcx
    rsi = v12166;

    // 0x18152445a: add rdx, rsi
    rdx = v12215;

    // 0x181524464: mov rax, qword ptr [rbp - 0x128]
    rax = v8374;

    // 0x18152446b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10305;

    // 0x18152446f: sub rax, rcx
    rax = v12246;

    // 0x181524472: imul rax, rbx
    rax = v12250;

    // 0x181524476: add rax, rcx
    rax = v12258;

    // 0x181524480: or r13, r14
    r13 = v11854;

    // 0x181524483: mov rdx, r13
    rdx = v12281;

    // 0x181524486: mov r12, qword ptr [rbp - 0xf8]
    r12 = v8387;

    // 0x18152448d: imul rdx, r12
    rdx = v12290;

    // 0x18152449b: mov rax, rdx
    rax = v12292;

    // 0x1815244cf: mov rdx, r12
    rdx = v12336;

    // 0x1815244d2: mov r12, qword ptr [rbp - 0x10]
    r12 = v11157;

    // 0x1815244da: add rax, r8
    rax = v12304;

    // 0x1815244dd: sub rdx, r8
    rdx = v12344;

    // 0x1815244e4: add rdx, rax
    rdx = v12352;

    // 0x1815244ee: mov rax, qword ptr [rbp - 0x130]
    rax = v8400;

    // 0x1815244f5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10209;

    // 0x1815244fc: sub rax, rdx
    rax = t256;

    // 0x1815244ff: imul rax, rbx
    rax = v12395;

    // 0x181524503: add rax, rdx
    rax = t257;

    // 0x18152450d: mov rax, r11
    rax = v12111;

    // 0x181524510: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10275;

    // 0x18152451a: imul rax, rbx
    rax = v12430;

    // 0x181524528: mov rax, qword ptr [rbp - 0x140]
    rax = v8130;

    // 0x18152452f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10260;

    // 0x181524536: sub rax, rdx
    rax = t258;

    // 0x181524539: imul rax, rbx
    rax = v12465;

    // 0x18152453d: add rax, rdx
    rax = t259;

    // 0x181524547: mov rdx, qword ptr [rbp - 0x138]
    rdx = v8426;

    // 0x18152454e: mov rsi, r10
    rsi = v12139;

    // 0x181524551: sub rsi, rdx
    rsi = t260;

    // 0x181524554: mov r10, qword ptr [rbp - 0x20]
    r10 = v11912;

    // 0x181524558: imul rsi, r10
    rsi = v12500;

    // 0x18152455c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8439;

    // 0x181524563: mov rax, r8
    rax = v12514;

    // 0x181524566: sub rax, rdx
    rax = t260;

    // 0x181524569: sub rax, rsi
    rax = t261;

    // 0x18152456c: imul rax, r14
    rax = v12526;

    // 0x181524570: add rax, rsi
    rax = t262;

    // 0x181524573: add rdx, rax
    rdx = t263;

    // 0x181524576: neg rax
    rax = t264;

    // 0x181524579: mov r11, qword ptr [rbp - 0xb0]
    r11 = v11836;

    // 0x181524584: add rax, rdx
    rax = v12546;

    // 0x18152458e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v8471;

    // 0x1815245a5: mov rax, rsi
    rax = v12587;

    // 0x1815245bc: mov rdx, rax
    rdx = v12680;

    // 0x1815245c9: mov rsi, r8
    rsi = v12514;

    // 0x1815245d9: or rdx, rax
    rdx = v12704;

    // 0x1815245ed: imul r13, rsi
    r13 = v12719;

    // 0x181524601: add rdx, rax
    rdx = v12763;

    // 0x181524604: sub rsi, rax
    rsi = v12755;

    // 0x18152460b: add rsi, rdx
    rsi = v12767;

    // 0x181524615: mov rax, qword ptr [rbp - 0x148]
    rax = v8452;

    // 0x18152461c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10226;

    // 0x181524623: sub rdx, rax
    rdx = t265;

    // 0x181524626: imul rdx, r10
    rdx = v12810;

    // 0x18152462a: sub rcx, rax
    rcx = t266;

    // 0x18152462d: sub rcx, rdx
    rcx = t267;

    // 0x181524630: imul rcx, r14
    rcx = v12830;

    // 0x181524634: add rcx, rdx
    rcx = t268;

    // 0x181524637: add rax, rcx
    rax = t269;

    // 0x18152463a: neg rcx
    rcx = t270;

    // 0x181524641: add rcx, rax
    rcx = v12850;

    // 0x181524655: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8180;

    // 0x18152465f: mov rax, qword ptr [rbp - 0x28]
    rax = v10318;

    // 0x181524673: mov r11, qword ptr [rbp - 0x108]
    r11 = v8335;

    // 0x18152467a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8117;

    // 0x18152468c: imul rdx, r10
    rdx = v12912;

    // 0x181524693: mov r8, rsi
    r8 = v12946;

    // 0x1815246b7: add rcx, rsi
    rcx = v12984;

    // 0x1815246d1: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10336;

    // 0x1815246d8: sub rcx, rsi
    rcx = t271;

    // 0x1815246e5: add rdx, rcx
    rdx = t272;

    // 0x1815246f5: imul rdx, r10
    rdx = v13036;

    // 0x1815246f9: add rsi, rcx
    rsi = t273;

    // 0x1815246fc: add rsi, rdx
    rsi = t274;

    // 0x18152471c: add rax, rcx
    rax = v13046;

    // 0x181524736: imul rax, r10
    rax = v13126;

    // 0x181524744: imul r10, rcx
    r10 = v13132;

    // 0x181524756: imul rdx, r14
    rdx = v13140;

    // 0x181524775: sub r10, rsi
    r10 = v13146;

    // 0x18152478a: sub r10, r8
    r10 = v13176;

    // 0x18152479b: add rax, rsi
    rax = v13226;

    // 0x18152479e: add rax, r8
    rax = v13234;

    // 0x1815247a1: add rax, r10
    rax = v13242;

    // 0x1815247b1: add rcx, qword ptr [rbp - 0x48]
    rcx = t275;

    // 0x1815247b5: mov r12, r9
    r12 = v11886;

    // 0x1815247bf: pop rbp
    rbp = v7360;

    // 0x1803d2b48: mov rsp, r12
    rsp = v13276;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11878;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12051;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12145;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12227;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7095;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7378;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12262;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7105;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12407;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12442;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12477;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12568;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12787;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12870;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7137;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v13320;

    // 0x18000fb7c: mov r9, rcx
    r9 = v13318;

    // 0x18000fb89: mov rdx, r8
    rdx = v13310;

    // 0x18000fb8c: imul rdx, rax
    rdx = t276;

    // 0x18000fb90: mov r10, rdx
    r10 = v13426;

    // 0x18000fb93: shr r10, 0x20
    r10 = t277;

    // 0x18000fb97: mov rcx, rdx
    rcx = v13426;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t278;

    // 0x18000fb9e: shr r10, cl
    r10 = t279;

    // 0x18000fba1: xor r10, rdx
    r10 = t280;

    // 0x18000fba4: imul r10, rax
    r10 = t281;

    // 0x18000fba8: xor r10, r8
    r10 = t282;

    // 0x18000fbb5: imul rax, r10
    rax = t283;

    // 0x18000fbc3: xor rcx, rax
    rcx = t284;

    // 0x18000fbd0: imul rax, r10
    rax = t285;

    // 0x18000fbde: xor r8, rax
    r8 = t286;

    // 0x18000fbeb: imul rax, r10
    rax = t287;

    // 0x18000fbf9: xor rsi, rax
    rsi = t288;

    // 0x18000fbfc: mov r10, rcx
    r10 = v13481;

    // 0x18000fc04: mov rax, r10
    rax = v13518;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t296;
    *(uint8_t*)0x7fff001fee7e = t297;
    *(uint8_t*)0x7fff001fee7d = t298;
    *(uint8_t*)0x7fff001fee7c = t299;
    *(uint8_t*)0x7fff001fee7b = t300;
    *(uint8_t*)0x7fff001fee7a = t301;
    *(uint8_t*)0x7fff001fee79 = t302;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t310;
    *(uint8_t*)0x7fff001feebe = t311;
    *(uint8_t*)0x7fff001feebd = t312;
    *(uint8_t*)0x7fff001feebc = t313;
    *(uint8_t*)0x7fff001feebb = t314;
    *(uint8_t*)0x7fff001feeba = t315;
    *(uint8_t*)0x7fff001feeb9 = t316;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t317;
    *(uint8_t*)0x7fff001feec6 = t318;
    *(uint8_t*)0x7fff001feec5 = t319;
    *(uint8_t*)0x7fff001feec4 = t320;
    *(uint8_t*)0x7fff001feec3 = t321;
    *(uint8_t*)0x7fff001feec2 = t322;
    *(uint8_t*)0x7fff001feec1 = t323;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t324;
    *(uint8_t*)0x7fff001feee6 = t325;
    *(uint8_t*)0x7fff001feee5 = t326;
    *(uint8_t*)0x7fff001feee4 = t327;
    *(uint8_t*)0x7fff001feee3 = t328;
    *(uint8_t*)0x7fff001feee2 = t329;
    *(uint8_t*)0x7fff001feee1 = t330;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t331;
    *(uint8_t*)0x7fff001feefe = t332;
    *(uint8_t*)0x7fff001feefd = t333;
    *(uint8_t*)0x7fff001feefc = t334;
    *(uint8_t*)0x7fff001feefb = t335;
    *(uint8_t*)0x7fff001feefa = t336;
    *(uint8_t*)0x7fff001feef9 = t337;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t338;
    *(uint8_t*)0x7fff001fef0e = t339;
    *(uint8_t*)0x7fff001fef0d = t340;
    *(uint8_t*)0x7fff001fef0c = t341;
    *(uint8_t*)0x7fff001fef0b = t342;
    *(uint8_t*)0x7fff001fef0a = t343;
    *(uint8_t*)0x7fff001fef09 = t344;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t345;
    *(uint8_t*)0x7fff001fef36 = t346;
    *(uint8_t*)0x7fff001fef35 = t347;
    *(uint8_t*)0x7fff001fef34 = t348;
    *(uint8_t*)0x7fff001fef33 = t349;
    *(uint8_t*)0x7fff001fef32 = t350;
    *(uint8_t*)0x7fff001fef31 = t351;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t359;
    *(uint8_t*)0x7fff001fef7e = t360;
    *(uint8_t*)0x7fff001fef7d = t361;
    *(uint8_t*)0x7fff001fef7c = t362;
    *(uint8_t*)0x7fff001fef7b = t363;
    *(uint8_t*)0x7fff001fef7a = t364;
    *(uint8_t*)0x7fff001fef79 = t365;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t366;
    *(uint8_t*)0x7fff001fefbe = t367;
    *(uint8_t*)0x7fff001fefbd = t368;
    *(uint8_t*)0x7fff001fefbc = t369;
    *(uint8_t*)0x7fff001fefbb = t370;
    *(uint8_t*)0x7fff001fefba = t371;
    *(uint8_t*)0x7fff001fefb9 = t372;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a278d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18102052d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18102053b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181020550: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18128fbdc: push rbp
    *(uint8_t*)0x7fff001fee37 = t366;
    *(uint8_t*)0x7fff001fee36 = t367;
    *(uint8_t*)0x7fff001fee35 = t368;
    *(uint8_t*)0x7fff001fee34 = t369;
    *(uint8_t*)0x7fff001fee33 = t370;
    *(uint8_t*)0x7fff001fee32 = t371;
    *(uint8_t*)0x7fff001fee31 = t372;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18128fc08: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8629f99060806641;

    // 0x18128fc0e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2828;

    // 0x18128fc21: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8629f99060806642;

    // 0x18128fc2a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2858;

    // 0x18128fc3c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x30;
    *(uint8_t*)0x7fff001fece6 = 0x7d;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0x85;
    *(uint8_t*)0x7fff001fece3 = 0x23;
    *(uint8_t*)0x7fff001fece2 = 0xc6;
    *(uint8_t*)0x7fff001fece1 = 0x8f;
    *(uint64_t*)0x7fff001fece0 = v2807;

    // 0x18128fc49: cmp eax, 0x40
    *(bytes<0>*)<sym> = 0x468f7d;

    // 0x18128fc64: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7f0a47;

    // 0x18128fcb9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3061;

    // 0x18128fd10: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t373;
    *(uint8_t*)0x7fff001fee2e = t374;
    *(uint8_t*)0x7fff001fee2d = t375;
    *(uint8_t*)0x7fff001fee2c = t376;
    *(uint8_t*)0x7fff001fee2b = t377;
    *(uint8_t*)0x7fff001fee2a = t378;
    *(uint8_t*)0x7fff001fee29 = t379;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x18128fd39: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t380;
    *(uint8_t*)0x7fff001fee0e = t381;
    *(uint8_t*)0x7fff001fee0d = t382;
    *(uint8_t*)0x7fff001fee0c = t383;
    *(uint8_t*)0x7fff001fee0b = t384;
    *(uint8_t*)0x7fff001fee0a = t385;
    *(uint8_t*)0x7fff001fee09 = t386;
    *(uint64_t*)0x7fff001fee08 = v3145;

    // 0x18128fd8b: cmp r8, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x18128fd9e: and ecx, eax
    *(bytes<0>*)<sym> = t388;

    // 0x18128fda0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t389;
    *(uint8_t*)0x7fff001fedd6 = t390;
    *(uint8_t*)0x7fff001fedd5 = t391;
    *(uint8_t*)0x7fff001fedd4 = t392;
    *(uint8_t*)0x7fff001fedd3 = t393;
    *(uint8_t*)0x7fff001fedd2 = t394;
    *(uint8_t*)0x7fff001fedd1 = t395;
    *(uint64_t*)0x7fff001fedd0 = v3338;

    // 0x18128fdb1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x73863090ff35cf;

    // 0x18128fe22: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3493;

    // 0x18128fe29: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3511;

    // 0x18128fe6b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3591;

    // 0x18128fe72: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3609;

    // 0x18128feb3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb7f436c3eae05c18;

    // 0x18128feb9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3704;

    // 0x18128fec0: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3717;

    // 0x18128fed4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd5eaf2472e3580ee;

    // 0x18128ff4d: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3331;

    // 0x18128ff79: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3838;

    // 0x18128ffd5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1e084986efb5cb6d;

    // 0x18128ffe6: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4057;

    // 0x181290066: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t396;
    *(uint8_t*)0x7fff001fed86 = t397;
    *(uint8_t*)0x7fff001fed85 = t398;
    *(uint8_t*)0x7fff001fed84 = t399;
    *(uint8_t*)0x7fff001fed83 = t400;
    *(uint8_t*)0x7fff001fed82 = t401;
    *(uint8_t*)0x7fff001fed81 = t402;
    *(uint64_t*)0x7fff001fed80 = v4075;

    // 0x1812900e7: cmp r13, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x1812900f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4372;

    // 0x181290102: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4390;

    // 0x18129011c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4431;

    // 0x181290123: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4444;

    // 0x18129015c: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4496;

    // 0x18129019c: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t404;
    *(uint8_t*)0x7fff001fecf6 = t405;
    *(uint8_t*)0x7fff001fecf5 = t406;
    *(uint8_t*)0x7fff001fecf4 = t407;
    *(uint8_t*)0x7fff001fecf3 = t408;
    *(uint8_t*)0x7fff001fecf2 = t409;
    *(uint8_t*)0x7fff001fecf1 = t410;
    *(uint64_t*)0x7fff001fecf0 = v4574;

    // 0x1812901bd: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t411;
    *(uint8_t*)0x7fff001fee2e = t412;
    *(uint8_t*)0x7fff001fee2d = t413;
    *(uint8_t*)0x7fff001fee2c = t414;
    *(uint8_t*)0x7fff001fee2b = t415;
    *(uint8_t*)0x7fff001fee2a = t416;
    *(uint8_t*)0x7fff001fee29 = t417;
    *(uint64_t*)0x7fff001fee28 = v4605;

    // 0x1812901d7: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t418;
    *(uint8_t*)0x7fff001fedb6 = t419;
    *(uint8_t*)0x7fff001fedb5 = t420;
    *(uint8_t*)0x7fff001fedb4 = t421;
    *(uint8_t*)0x7fff001fedb3 = t422;
    *(uint8_t*)0x7fff001fedb2 = t423;
    *(uint8_t*)0x7fff001fedb1 = t424;
    *(uint64_t*)0x7fff001fedb0 = v4630;

    // 0x1812901de: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t425;
    *(uint8_t*)0x7fff001fedde = t426;
    *(uint8_t*)0x7fff001feddd = t427;
    *(uint8_t*)0x7fff001feddc = t428;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v4645;

    // 0x1812901e5: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t432;
    *(uint8_t*)0x7fff001fed06 = t433;
    *(uint8_t*)0x7fff001fed05 = t434;
    *(uint8_t*)0x7fff001fed04 = t435;
    *(uint8_t*)0x7fff001fed03 = t436;
    *(uint8_t*)0x7fff001fed02 = t437;
    *(uint8_t*)0x7fff001fed01 = t438;
    *(uint64_t*)0x7fff001fed00 = v4664;

    // 0x1812901f7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t439;
    *(uint8_t*)0x7fff001fee0e = t440;
    *(uint8_t*)0x7fff001fee0d = t441;
    *(uint8_t*)0x7fff001fee0c = t442;
    *(uint8_t*)0x7fff001fee0b = t443;
    *(uint8_t*)0x7fff001fee0a = t444;
    *(uint8_t*)0x7fff001fee09 = t445;
    *(uint64_t*)0x7fff001fee08 = v4685;

    // 0x181290204: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4704;

    // 0x181290228: cmp r9, rax
    *(bytes<0>*)<sym> = 0x73863090ff35d0;

    // 0x181290231: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2809;

    // 0x181290237: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4765;

    // 0x181290263: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4819;

    // 0x18129029d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4890;

    // 0x1812902c4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd5eaf2472e3580ed;

    // 0x1812902ca: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v4603;

    // 0x1812902da: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t446;
    *(uint8_t*)0x7fff001fedbe = t447;
    *(uint8_t*)0x7fff001fedbd = t448;
    *(uint8_t*)0x7fff001fedbc = t449;
    *(uint8_t*)0x7fff001fedbb = t450;
    *(uint8_t*)0x7fff001fedba = t451;
    *(uint8_t*)0x7fff001fedb9 = t452;
    *(uint64_t*)0x7fff001fedb8 = v4970;

    // 0x1812902e7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t453;
    *(uint8_t*)0x7fff001fed1e = t454;
    *(uint8_t*)0x7fff001fed1d = t455;
    *(uint8_t*)0x7fff001fed1c = t456;
    *(uint8_t*)0x7fff001fed1b = t457;
    *(uint8_t*)0x7fff001fed1a = t458;
    *(uint8_t*)0x7fff001fed19 = t459;
    *(uint64_t*)0x7fff001fed18 = v4985;

    // 0x1812902f5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t460;
    *(uint8_t*)0x7fff001fede6 = t461;
    *(uint8_t*)0x7fff001fede5 = t462;
    *(uint8_t*)0x7fff001fede4 = t463;
    *(uint8_t*)0x7fff001fede3 = t464;
    *(uint8_t*)0x7fff001fede2 = t465;
    *(uint8_t*)0x7fff001fede1 = t466;
    *(uint64_t*)0x7fff001fede0 = v4998;

    // 0x181290300: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t467;
    *(uint8_t*)0x7fff001fed26 = t468;
    *(uint8_t*)0x7fff001fed25 = t469;
    *(uint8_t*)0x7fff001fed24 = t470;
    *(uint8_t*)0x7fff001fed23 = t471;
    *(uint8_t*)0x7fff001fed22 = t472;
    *(uint8_t*)0x7fff001fed21 = t473;
    *(uint64_t*)0x7fff001fed20 = v5011;

    // 0x18129030e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v5024;

    // 0x181290320: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5041;

    // 0x18129032a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5054;

    // 0x181290357: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5107;

    // 0x1812903cd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t474;
    *(uint8_t*)0x7fff001fedae = t475;
    *(uint8_t*)0x7fff001fedad = t476;
    *(uint8_t*)0x7fff001fedac = t477;
    *(uint8_t*)0x7fff001fedab = t478;
    *(uint8_t*)0x7fff001fedaa = t479;
    *(uint8_t*)0x7fff001feda9 = t480;
    *(uint64_t*)0x7fff001feda8 = v5239;

    // 0x181290413: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v4968;

    // 0x181290435: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t481;
    *(uint8_t*)0x7fff001fedee = t482;
    *(uint8_t*)0x7fff001feded = t483;
    *(uint8_t*)0x7fff001fedec = t484;
    *(uint8_t*)0x7fff001fedeb = t485;
    *(uint8_t*)0x7fff001fedea = t486;
    *(uint8_t*)0x7fff001fede9 = t487;
    *(uint64_t*)0x7fff001fede8 = v5372;

    // 0x181290470: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t488;
    *(uint8_t*)0x7fff001fed3e = t489;
    *(uint8_t*)0x7fff001fed3d = t490;
    *(uint8_t*)0x7fff001fed3c = t491;
    *(uint8_t*)0x7fff001fed3b = t492;
    *(uint8_t*)0x7fff001fed3a = t493;
    *(uint8_t*)0x7fff001fed39 = t494;
    *(uint64_t*)0x7fff001fed38 = v5418;

    // 0x1812904c2: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t495;
    *(uint8_t*)0x7fff001fee06 = t496;
    *(uint8_t*)0x7fff001fee05 = t497;
    *(uint8_t*)0x7fff001fee04 = t498;
    *(uint8_t*)0x7fff001fee03 = t499;
    *(uint8_t*)0x7fff001fee02 = t500;
    *(uint8_t*)0x7fff001fee01 = t501;
    *(uint64_t*)0x7fff001fee00 = v5523;

    // 0x1812904ea: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5571;

    // 0x18129050e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5623;

    // 0x181290522: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t502;
    *(uint8_t*)0x7fff001fee2e = t503;
    *(uint8_t*)0x7fff001fee2d = t504;
    *(uint8_t*)0x7fff001fee2c = t505;
    *(uint8_t*)0x7fff001fee2b = t506;
    *(uint8_t*)0x7fff001fee2a = t507;
    *(uint8_t*)0x7fff001fee29 = t508;
    *(uint64_t*)0x7fff001fee28 = v5648;

    // 0x181290551: imul r10d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t509;

    // 0x181290587: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5746;

    // 0x18129059b: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5766;

    // 0x1812905b8: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v5799;

    // 0x1812905db: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t510;
    *(uint8_t*)0x7fff001fedb6 = t511;
    *(uint8_t*)0x7fff001fedb5 = t512;
    *(uint8_t*)0x7fff001fedb4 = t513;
    *(uint8_t*)0x7fff001fedb3 = t514;
    *(uint8_t*)0x7fff001fedb2 = t515;
    *(uint8_t*)0x7fff001fedb1 = t516;
    *(uint64_t*)0x7fff001fedb0 = v5830;

    // 0x1812905f3: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v5863;

    // 0x181290605: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v5882;

    // 0x18129062b: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v5917;

    // 0x18129063c: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v5936;

    // 0x18129065b: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5978;

    // 0x18129066c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6002;

    // 0x181290684: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6038;

    // 0x18129069f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6073;

    // 0x1812906e7: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t517;
    *(uint8_t*)0x7fff001fee46 = t518;
    *(uint8_t*)0x7fff001fee45 = t519;
    *(uint8_t*)0x7fff001fee44 = t520;
    *(uint8_t*)0x7fff001fee43 = t521;
    *(uint8_t*)0x7fff001fee42 = t522;
    *(uint8_t*)0x7fff001fee41 = t523;
    *(uint64_t*)0x7fff001fee40 = v6175;

    // 0x1812906eb: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t524;
    *(uint8_t*)0x7fff001fee7e = t525;
    *(uint8_t*)0x7fff001fee7d = t526;
    *(uint8_t*)0x7fff001fee7c = t527;
    *(uint8_t*)0x7fff001fee7b = t528;
    *(uint8_t*)0x7fff001fee7a = t529;
    *(uint8_t*)0x7fff001fee79 = t530;
    *(uint64_t*)0x7fff001fee78 = v6165;

    // 0x18129075c: mov qword ptr [r13 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t531;
    *(uint8_t*)0x7fff001feebe = t532;
    *(uint8_t*)0x7fff001feebd = t533;
    *(uint8_t*)0x7fff001feebc = t534;
    *(uint8_t*)0x7fff001feebb = t535;
    *(uint8_t*)0x7fff001feeba = t536;
    *(uint8_t*)0x7fff001feeb9 = t537;
    *(uint64_t*)0x7fff001feeb8 = v6337;

    // 0x1812907b4: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t538;
    *(uint8_t*)0x7fff001feec6 = t539;
    *(uint8_t*)0x7fff001feec5 = t540;
    *(uint8_t*)0x7fff001feec4 = t541;
    *(uint8_t*)0x7fff001feec3 = t542;
    *(uint8_t*)0x7fff001feec2 = t543;
    *(uint8_t*)0x7fff001feec1 = t544;
    *(uint64_t*)0x7fff001feec0 = v6464;

    // 0x181290803: mov qword ptr [r13 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t545;
    *(uint8_t*)0x7fff001feee6 = t546;
    *(uint8_t*)0x7fff001feee5 = t547;
    *(uint8_t*)0x7fff001feee4 = t548;
    *(uint8_t*)0x7fff001feee3 = t549;
    *(uint8_t*)0x7fff001feee2 = t550;
    *(uint8_t*)0x7fff001feee1 = t551;
    *(uint64_t*)0x7fff001feee0 = v6547;

    // 0x181290811: mov qword ptr [r13 + 0xc0], rcx
    *(uint64_t*)0x7fff001fef00 = v6566;

    // 0x18129085b: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t552;
    *(uint8_t*)0x7fff001fef0e = t553;
    *(uint8_t*)0x7fff001fef0d = t554;
    *(uint8_t*)0x7fff001fef0c = t555;
    *(uint8_t*)0x7fff001fef0b = t556;
    *(uint8_t*)0x7fff001fef0a = t557;
    *(uint8_t*)0x7fff001fef09 = t558;
    *(uint64_t*)0x7fff001fef08 = v6631;

    // 0x181290893: mov qword ptr [r13 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6726;

    // 0x1812908d3: mov qword ptr [r13 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6790;

    // 0x181290902: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6843;

    // 0x181290945: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v6908;

    // 0x180196f2b: push r15
    *(uint8_t*)0x7fff001feff7 = t566;
    *(uint8_t*)0x7fff001feff6 = t567;
    *(uint8_t*)0x7fff001feff5 = t568;
    *(uint8_t*)0x7fff001feff4 = t569;
    *(uint8_t*)0x7fff001feff3 = t570;
    *(uint8_t*)0x7fff001feff2 = t571;
    *(uint8_t*)0x7fff001feff1 = t572;
    *(uint64_t*)0x7fff001feff0 = v7099;

    // 0x180196f2d: push r14
    *(uint8_t*)0x7fff001fefef = t573;
    *(uint8_t*)0x7fff001fefee = t574;
    *(uint8_t*)0x7fff001fefed = t575;
    *(uint8_t*)0x7fff001fefec = t576;
    *(uint8_t*)0x7fff001fefeb = t577;
    *(uint8_t*)0x7fff001fefea = t578;
    *(uint8_t*)0x7fff001fefe9 = t579;
    *(uint64_t*)0x7fff001fefe8 = v7103;

    // 0x180196f2f: push r13
    *(uint8_t*)0x7fff001fefe7 = t580;
    *(uint8_t*)0x7fff001fefe6 = t581;
    *(uint8_t*)0x7fff001fefe5 = t582;
    *(uint8_t*)0x7fff001fefe4 = t583;
    *(uint8_t*)0x7fff001fefe3 = t584;
    *(uint8_t*)0x7fff001fefe2 = t585;
    *(uint8_t*)0x7fff001fefe1 = t586;
    *(uint64_t*)0x7fff001fefe0 = v7123;

    // 0x180196f31: push r12
    *(uint64_t*)0x7fff001fefd8 = v7113;

    // 0x180196f33: push rsi
    *(uint8_t*)0x7fff001fefd7 = t587;
    *(uint8_t*)0x7fff001fefd6 = t588;
    *(uint8_t*)0x7fff001fefd5 = t589;
    *(uint8_t*)0x7fff001fefd4 = t590;
    *(uint8_t*)0x7fff001fefd3 = t591;
    *(uint8_t*)0x7fff001fefd2 = t592;
    *(uint8_t*)0x7fff001fefd1 = t593;
    *(uint64_t*)0x7fff001fefd0 = v7119;

    // 0x180196f34: push rdi
    *(uint8_t*)0x7fff001fefcf = t594;
    *(uint8_t*)0x7fff001fefce = t595;
    *(uint8_t*)0x7fff001fefcd = t596;
    *(uint8_t*)0x7fff001fefcc = t597;
    *(uint8_t*)0x7fff001fefcb = t598;
    *(uint8_t*)0x7fff001fefca = t599;
    *(uint8_t*)0x7fff001fefc9 = t600;
    *(uint64_t*)0x7fff001fefc8 = v7077;

    // 0x180196f35: push rbp
    *(uint8_t*)0x7fff001fefc7 = t601;
    *(uint8_t*)0x7fff001fefc6 = t602;
    *(uint8_t*)0x7fff001fefc5 = t603;
    *(uint8_t*)0x7fff001fefc4 = t604;
    *(uint8_t*)0x7fff001fefc3 = t605;
    *(uint8_t*)0x7fff001fefc2 = t606;
    *(uint8_t*)0x7fff001fefc1 = t607;
    *(uint64_t*)0x7fff001fefc0 = v7133;

    // 0x180196f36: push rbx
    *(uint8_t*)0x7fff001fefbf = t608;
    *(uint8_t*)0x7fff001fefbe = t609;
    *(uint8_t*)0x7fff001fefbd = t610;
    *(uint8_t*)0x7fff001fefbc = t611;
    *(uint8_t*)0x7fff001fefbb = t612;
    *(uint8_t*)0x7fff001fefba = t613;
    *(uint8_t*)0x7fff001fefb9 = t614;
    *(uint64_t*)0x7fff001fefb8 = v7111;

    // 0x180196f3e: mov ebx, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x180196f91: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t616;
    *(uint8_t*)0x7fff001fee4e = t617;
    *(uint8_t*)0x7fff001fee4d = t618;
    *(uint8_t*)0x7fff001fee4c = t619;
    *(uint8_t*)0x7fff001fee4b = t620;
    *(uint8_t*)0x7fff001fee4a = t621;
    *(uint8_t*)0x7fff001fee49 = t622;
    *(uint64_t*)0x7fff001fee48 = v7363;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7347;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7432;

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
    *(uint8_t*)0x7fff001fee7f = t623;
    *(uint8_t*)0x7fff001fee7e = t624;
    *(uint8_t*)0x7fff001fee7d = t625;
    *(uint8_t*)0x7fff001fee7c = t626;
    *(uint8_t*)0x7fff001fee7b = t627;
    *(uint8_t*)0x7fff001fee7a = t628;
    *(uint8_t*)0x7fff001fee79 = t629;
    *(uint64_t*)0x7fff001fee78 = v7083;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7446;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t630;
    *(uint8_t*)0x7fff001fee26 = t631;
    *(uint8_t*)0x7fff001fee25 = t632;
    *(uint8_t*)0x7fff001fee24 = t633;
    *(uint8_t*)0x7fff001fee23 = t634;
    *(uint8_t*)0x7fff001fee22 = t635;
    *(uint8_t*)0x7fff001fee21 = t636;
    *(uint64_t*)0x7fff001fee20 = v7357;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7557;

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
    *(uint8_t*)0x7fff001feebf = t637;
    *(uint8_t*)0x7fff001feebe = t638;
    *(uint8_t*)0x7fff001feebd = t639;
    *(uint8_t*)0x7fff001feebc = t640;
    *(uint8_t*)0x7fff001feebb = t641;
    *(uint8_t*)0x7fff001feeba = t642;
    *(uint8_t*)0x7fff001feeb9 = t643;
    *(uint64_t*)0x7fff001feeb8 = v7317;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t644;
    *(uint8_t*)0x7fff001feec6 = t645;
    *(uint8_t*)0x7fff001feec5 = t646;
    *(uint8_t*)0x7fff001feec4 = t647;
    *(uint8_t*)0x7fff001feec3 = t648;
    *(uint8_t*)0x7fff001feec2 = t649;
    *(uint8_t*)0x7fff001feec1 = t650;
    *(uint64_t*)0x7fff001feec0 = v7323;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7095;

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
    *(uint8_t*)0x7fff001feee7 = t651;
    *(uint8_t*)0x7fff001feee6 = t652;
    *(uint8_t*)0x7fff001feee5 = t653;
    *(uint8_t*)0x7fff001feee4 = t654;
    *(uint8_t*)0x7fff001feee3 = t655;
    *(uint8_t*)0x7fff001feee2 = t656;
    *(uint8_t*)0x7fff001feee1 = t657;
    *(uint64_t*)0x7fff001feee0 = v7378;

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
    *(uint8_t*)0x7fff001feeff = t658;
    *(uint8_t*)0x7fff001feefe = t659;
    *(uint8_t*)0x7fff001feefd = t660;
    *(uint8_t*)0x7fff001feefc = t661;
    *(uint8_t*)0x7fff001feefb = t662;
    *(uint8_t*)0x7fff001feefa = t663;
    *(uint8_t*)0x7fff001feef9 = t664;
    *(uint64_t*)0x7fff001feef8 = v7375;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7573;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v7721;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t665;
    *(uint8_t*)0x7fff001fef0e = t666;
    *(uint8_t*)0x7fff001fef0d = t667;
    *(uint8_t*)0x7fff001fef0c = t668;
    *(uint8_t*)0x7fff001fef0b = t669;
    *(uint8_t*)0x7fff001fef0a = t670;
    *(uint8_t*)0x7fff001fef09 = t671;
    *(uint64_t*)0x7fff001fef08 = v7105;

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
    *(uint8_t*)0x7fff001fef37 = t672;
    *(uint8_t*)0x7fff001fef36 = t673;
    *(uint8_t*)0x7fff001fef35 = t674;
    *(uint8_t*)0x7fff001fef34 = t675;
    *(uint8_t*)0x7fff001fef33 = t676;
    *(uint8_t*)0x7fff001fef32 = t677;
    *(uint8_t*)0x7fff001fef31 = t678;
    *(uint64_t*)0x7fff001fef30 = v7570;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7369;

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
    *(uint8_t*)0x7fff001fef67 = t679;
    *(uint8_t*)0x7fff001fef66 = t680;
    *(uint8_t*)0x7fff001fef65 = t681;
    *(uint8_t*)0x7fff001fef64 = t682;
    *(uint8_t*)0x7fff001fef63 = t683;
    *(uint8_t*)0x7fff001fef62 = t684;
    *(uint8_t*)0x7fff001fef61 = t685;
    *(uint64_t*)0x7fff001fef60 = v7366;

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
    *(uint8_t*)0x7fff001fef7f = t686;
    *(uint8_t*)0x7fff001fef7e = t687;
    *(uint8_t*)0x7fff001fef7d = t688;
    *(uint8_t*)0x7fff001fef7c = t689;
    *(uint8_t*)0x7fff001fef7b = t690;
    *(uint8_t*)0x7fff001fef7a = t691;
    *(uint8_t*)0x7fff001fef79 = t692;
    *(uint64_t*)0x7fff001fef78 = v7372;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint64_t*)0x7fff001fefb0 = v7734;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t693;
    *(uint8_t*)0x7fff001fefbe = t694;
    *(uint8_t*)0x7fff001fefbd = t695;
    *(uint8_t*)0x7fff001fefbc = t696;
    *(uint8_t*)0x7fff001fefbb = t697;
    *(uint8_t*)0x7fff001fefba = t698;
    *(uint8_t*)0x7fff001fefb9 = t699;
    *(uint64_t*)0x7fff001fefb8 = v7360;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7137;

    // 0x1803b9a6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8000;

    // 0x180eb3cf4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8033;

    // 0x180eb3d05: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8054;

    // 0x18152372c: push rbp
    *(uint8_t*)0x7fff001fee37 = t693;
    *(uint8_t*)0x7fff001fee36 = t694;
    *(uint8_t*)0x7fff001fee35 = t695;
    *(uint8_t*)0x7fff001fee34 = t696;
    *(uint8_t*)0x7fff001fee33 = t697;
    *(uint8_t*)0x7fff001fee32 = t698;
    *(uint8_t*)0x7fff001fee31 = t699;
    *(uint64_t*)0x7fff001fee30 = v7360;

    // 0x18152373e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x36;
    *(uint8_t*)0x7fff001fed5e = 0xa8;
    *(uint8_t*)0x7fff001fed5d = 0x9d;
    *(uint8_t*)0x7fff001fed5c = 0xd;
    *(uint8_t*)0x7fff001fed5b = 0xe4;
    *(uint8_t*)0x7fff001fed5a = 0x3c;
    *(uint8_t*)0x7fff001fed59 = 0xe2;
    *(uint64_t*)0x7fff001fed58 = v8117;

    // 0x18152374d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t700;
    *(uint8_t*)0x7fff001fecf6 = t701;
    *(uint8_t*)0x7fff001fecf5 = t702;
    *(uint8_t*)0x7fff001fecf4 = t703;
    *(uint8_t*)0x7fff001fecf3 = t704;
    *(uint8_t*)0x7fff001fecf2 = t705;
    *(uint8_t*)0x7fff001fecf1 = t706;
    *(uint64_t*)0x7fff001fecf0 = v8130;

    // 0x18152376e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t707;

    // 0x181523771: adc eax, 0
    *(bytes<0>*)<sym> = t708;

    // 0x18152378d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x107f0777fa68fe3d;

    // 0x181523790: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1815237a0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x107f0777fa68fe3e;

    // 0x1815237a6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8227;

    // 0x1815237b6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4f9eac8623e9110a;

    // 0x1815237bd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8257;

    // 0x1815237c6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t709;
    *(uint8_t*)0x7fff001fed86 = t710;
    *(uint8_t*)0x7fff001fed85 = t711;
    *(uint8_t*)0x7fff001fed84 = t712;
    *(uint8_t*)0x7fff001fed83 = t713;
    *(uint8_t*)0x7fff001fed82 = t714;
    *(uint8_t*)0x7fff001fed81 = t715;
    *(uint64_t*)0x7fff001fed80 = v8270;

    // 0x1815237d7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4f9eac8623e91109;

    // 0x1815237dd: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815237f5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t716;
    *(uint8_t*)0x7fff001fed36 = t717;
    *(uint8_t*)0x7fff001fed35 = t718;
    *(uint8_t*)0x7fff001fed34 = t719;
    *(uint8_t*)0x7fff001fed33 = t720;
    *(uint8_t*)0x7fff001fed32 = t721;
    *(uint8_t*)0x7fff001fed31 = t722;
    *(uint64_t*)0x7fff001fed30 = v8322;

    // 0x181523801: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v8335;

    // 0x18152380d: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t723;
    *(uint8_t*)0x7fff001fed26 = t724;
    *(uint8_t*)0x7fff001fed25 = t725;
    *(uint8_t*)0x7fff001fed24 = t726;
    *(uint8_t*)0x7fff001fed23 = t727;
    *(uint8_t*)0x7fff001fed22 = t728;
    *(uint8_t*)0x7fff001fed21 = t729;
    *(uint64_t*)0x7fff001fed20 = v8348;

    // 0x18152381c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t730;
    *(uint8_t*)0x7fff001fed76 = t731;
    *(uint8_t*)0x7fff001fed75 = t732;
    *(uint8_t*)0x7fff001fed74 = t733;
    *(uint8_t*)0x7fff001fed73 = t734;
    *(uint8_t*)0x7fff001fed72 = t735;
    *(uint8_t*)0x7fff001fed71 = t736;
    *(uint64_t*)0x7fff001fed70 = v8361;

    // 0x18152382b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t737;
    *(uint8_t*)0x7fff001fed0e = t738;
    *(uint8_t*)0x7fff001fed0d = t739;
    *(uint8_t*)0x7fff001fed0c = t740;
    *(uint8_t*)0x7fff001fed0b = t741;
    *(uint8_t*)0x7fff001fed0a = t742;
    *(uint8_t*)0x7fff001fed09 = t743;
    *(uint64_t*)0x7fff001fed08 = v8374;

    // 0x18152383a: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v8387;

    // 0x181523849: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t744;
    *(uint8_t*)0x7fff001fed06 = t745;
    *(uint8_t*)0x7fff001fed05 = t746;
    *(uint8_t*)0x7fff001fed04 = t747;
    *(uint8_t*)0x7fff001fed03 = t748;
    *(uint8_t*)0x7fff001fed02 = t749;
    *(uint8_t*)0x7fff001fed01 = t750;
    *(uint64_t*)0x7fff001fed00 = v8400;

    // 0x181523858: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v8413;

    // 0x181523867: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t751;
    *(uint8_t*)0x7fff001fecfe = t752;
    *(uint8_t*)0x7fff001fecfd = t753;
    *(uint8_t*)0x7fff001fecfc = t754;
    *(uint8_t*)0x7fff001fecfb = t755;
    *(uint8_t*)0x7fff001fecfa = t756;
    *(uint8_t*)0x7fff001fecf9 = t757;
    *(uint64_t*)0x7fff001fecf8 = v8426;

    // 0x181523876: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8439;

    // 0x181523885: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t758;
    *(uint8_t*)0x7fff001fecee = t759;
    *(uint8_t*)0x7fff001feced = t760;
    *(uint8_t*)0x7fff001fecec = t761;
    *(uint8_t*)0x7fff001feceb = t762;
    *(uint8_t*)0x7fff001fecea = t763;
    *(uint8_t*)0x7fff001fece9 = t764;
    *(uint64_t*)0x7fff001fece8 = v8452;

    // 0x1815238fb: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8471;

    // 0x18152398a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x925389bba6e1df6c;

    // 0x18152399b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8770;

    // 0x1815239b0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8805;

    // 0x1815239b9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xdf;
    *(uint8_t*)0x7fff001fed62 = 0x1d;
    *(uint8_t*)0x7fff001fed61 = 0xa7;
    *(uint64_t*)0x7fff001fed60 = v8822;

    // 0x1815239f3: cmp rsi, 0x40
    *(bytes<0>*)<sym> = 0x1a6e54bd000;

    // 0x181523a03: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v8904;

    // 0x181523a24: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v8933;

    // 0x181523a38: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v8964;

    // 0x181523a46: cmp rsi, 0x48
    *(bytes<0>*)<sym> = 0x1a6e54bd000;

    // 0x181523a56: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v9013;

    // 0x181523a67: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v9041;

    // 0x181523a75: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x50;

    // 0x181523a84: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v9090;

    // 0x181523a92: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v9118;

    // 0x181523a9d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x58;

    // 0x181523aac: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v9167;

    // 0x181523aba: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v9195;

    // 0x181523ac5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x181523ad4: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v9244;

    // 0x181523ae2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9272;

    // 0x181523aed: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x68;

    // 0x181523b08: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9338;

    // 0x181523b13: cmp rsi, 0x70
    *(bytes<0>*)<sym> = 0x1a6e54bd000;

    // 0x181523b6b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfa6a4f8104243024;

    // 0x181523b7a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9489;

    // 0x181523b88: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v9485;

    // 0x181523b8f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x46;
    *(uint8_t*)0x7fff001fed46 = 0xc;
    *(uint8_t*)0x7fff001fed45 = 0x35;
    *(uint8_t*)0x7fff001fed44 = 0xa6;
    *(uint8_t*)0x7fff001fed43 = 0xe5;
    *(uint8_t*)0x7fff001fed42 = 0x4b;
    *(uint8_t*)0x7fff001fed41 = 0xd0;
    *(uint64_t*)0x7fff001fed40 = v8870;

    // 0x181523ba7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x78;

    // 0x181523bca: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xdf;
    *(uint8_t*)0x7fff001fed7e = 0x6d;
    *(uint8_t*)0x7fff001fed7d = 0x6e;
    *(uint8_t*)0x7fff001fed7c = 0xdf;
    *(uint8_t*)0x7fff001fed7b = 0xdf;
    *(uint8_t*)0x7fff001fed7a = 0x1d;
    *(uint8_t*)0x7fff001fed79 = 0xa7;
    *(uint64_t*)0x7fff001fed78 = v8180;

    // 0x181523c09: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9675;

    // 0x181523c14: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x1a6e54bd000;

    // 0x181523d36: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v8115;

    // 0x181523dad: mov qword ptr [r13 + r9], rcx
    *(uint8_t*)0x7fff001fedff = 0xe0;
    *(uint8_t*)0x7fff001fedfe = 0x90;
    *(uint8_t*)0x7fff001fedfd = 0xc8;
    *(uint8_t*)0x7fff001fedfc = 0xe8;
    *(uint8_t*)0x7fff001fedfb = 0x70;
    *(uint8_t*)0x7fff001fedfa = 0x1a;
    *(uint8_t*)0x7fff001fedf9 = 0x2f;
    *(uint64_t*)0x7fff001fedf8 = v10160;

    // 0x181523dc6: cmp rax, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x181523ddb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xe0;
    *(uint8_t*)0x7fff001fed4e = 0x90;
    *(uint8_t*)0x7fff001fed4d = 0xc8;
    *(uint8_t*)0x7fff001fed4c = 0xe8;
    *(uint8_t*)0x7fff001fed4b = 0x70;
    *(uint8_t*)0x7fff001fed4a = 0x1a;
    *(uint8_t*)0x7fff001fed49 = 0x2f;
    *(uint64_t*)0x7fff001fed48 = v10209;

    // 0x181523dee: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xe0;
    *(uint8_t*)0x7fff001fed8e = 0x90;
    *(uint8_t*)0x7fff001fed8d = 0xc8;
    *(uint8_t*)0x7fff001fed8c = 0xe8;
    *(uint8_t*)0x7fff001fed8b = 0x70;
    *(uint8_t*)0x7fff001fed8a = 0x1a;
    *(uint8_t*)0x7fff001fed89 = 0x2f;
    *(uint64_t*)0x7fff001fed88 = v10226;

    // 0x181523e01: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xe0;
    *(uint8_t*)0x7fff001fedce = 0x90;
    *(uint8_t*)0x7fff001fedcd = 0xc8;
    *(uint8_t*)0x7fff001fedcc = 0xe8;
    *(uint8_t*)0x7fff001fedcb = 0x70;
    *(uint8_t*)0x7fff001fedca = 0x1a;
    *(uint8_t*)0x7fff001fedc9 = 0x2f;
    *(uint64_t*)0x7fff001fedc8 = v10243;

    // 0x181523e11: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe0;
    *(uint8_t*)0x7fff001fed9e = 0x90;
    *(uint8_t*)0x7fff001fed9d = 0xc8;
    *(uint8_t*)0x7fff001fed9c = 0xe8;
    *(uint8_t*)0x7fff001fed9b = 0x70;
    *(uint8_t*)0x7fff001fed9a = 0x1a;
    *(uint8_t*)0x7fff001fed99 = 0x2f;
    *(uint64_t*)0x7fff001fed98 = v10260;

    // 0x181523e20: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xe0;
    *(uint8_t*)0x7fff001fedae = 0x90;
    *(uint8_t*)0x7fff001fedad = 0xc8;
    *(uint8_t*)0x7fff001fedac = 0xe8;
    *(uint8_t*)0x7fff001fedab = 0x70;
    *(uint8_t*)0x7fff001fedaa = 0x1a;
    *(uint8_t*)0x7fff001feda9 = 0x2f;
    *(uint64_t*)0x7fff001feda8 = v10275;

    // 0x181523e2f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10290;

    // 0x181523e3b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10305;

    // 0x181523e4b: and eax, ebx
    *(bytes<0>*)<sym> = t766;

    // 0x181523f09: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10529;

    // 0x181523f1a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t767;
    *(uint8_t*)0x7fff001feda6 = t768;
    *(uint8_t*)0x7fff001feda5 = t769;
    *(uint8_t*)0x7fff001feda4 = t770;
    *(uint8_t*)0x7fff001feda3 = t771;
    *(uint8_t*)0x7fff001feda2 = t772;
    *(uint8_t*)0x7fff001feda1 = t773;
    *(uint64_t*)0x7fff001feda0 = v10336;

    // 0x181523f32: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xeb;
    *(uint8_t*)0x7fff001fedd6 = 0x76;
    *(uint8_t*)0x7fff001fedd5 = 0xcf;
    *(uint8_t*)0x7fff001fedd4 = 0x73;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xaf;
    *(uint8_t*)0x7fff001fedd1 = 0xbf;
    *(uint64_t*)0x7fff001fedd0 = v10582;

    // 0x181523f46: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10318;

    // 0x181523f81: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x94;
    *(uint8_t*)0x7fff001fede6 = 0x28;
    *(uint8_t*)0x7fff001fede5 = 0xd1;
    *(uint8_t*)0x7fff001fede4 = 0xc5;
    *(uint8_t*)0x7fff001fede3 = 0x93;
    *(uint8_t*)0x7fff001fede2 = 0x3a;
    *(uint8_t*)0x7fff001fede1 = 0x2;
    *(uint64_t*)0x7fff001fede0 = v10689;

    // 0x181523fb6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10753;

    // 0x181523fc4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xcc;
    *(uint8_t*)0x7fff001fed96 = 0xa4;
    *(uint8_t*)0x7fff001fed95 = 0x71;
    *(uint8_t*)0x7fff001fed94 = 0x74;
    *(uint8_t*)0x7fff001fed93 = 0x4c;
    *(uint8_t*)0x7fff001fed92 = 0x88;
    *(uint8_t*)0x7fff001fed91 = 0x3f;
    *(uint64_t*)0x7fff001fed90 = v10782;

    // 0x1815240b0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11050;

    // 0x1815240fa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4115c7db25747617;

    // 0x18152410e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11157;

    // 0x181524141: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x4b;
    *(uint8_t*)0x7fff001fedc6 = 0xc;
    *(uint8_t*)0x7fff001fedc5 = 0x4a;
    *(uint8_t*)0x7fff001fedc4 = 0xf5;
    *(uint8_t*)0x7fff001fedc3 = 0x58;
    *(uint8_t*)0x7fff001fedc2 = 0xed;
    *(uint8_t*)0x7fff001fedc1 = 0x4d;
    *(uint64_t*)0x7fff001fedc0 = v11228;

    // 0x181524229: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11494;

    // 0x181524270: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xee8ce4d297d19998;

    // 0x1815242cd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11606;

    // 0x1815242e8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t774;
    *(uint8_t*)0x7fff001fedee = t775;
    *(uint8_t*)0x7fff001feded = t776;
    *(uint8_t*)0x7fff001fedec = t777;
    *(uint8_t*)0x7fff001fedeb = t778;
    *(uint8_t*)0x7fff001fedea = t779;
    *(uint8_t*)0x7fff001fede9 = t780;
    *(uint64_t*)0x7fff001fede8 = v11754;

    // 0x181524325: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11836;

    // 0x18152434b: mov qword ptr [r9], r8
    *(uint8_t*)0x7fff001fee47 = t781;
    *(uint8_t*)0x7fff001fee46 = t782;
    *(uint8_t*)0x7fff001fee45 = t783;
    *(uint8_t*)0x7fff001fee44 = t784;
    *(uint8_t*)0x7fff001fee43 = t785;
    *(uint8_t*)0x7fff001fee42 = t786;
    *(uint8_t*)0x7fff001fee41 = t787;
    *(uint64_t*)0x7fff001fee40 = v11762;

    // 0x18152434e: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t788;
    *(uint8_t*)0x7fff001fee4e = t789;
    *(uint8_t*)0x7fff001fee4d = t790;
    *(uint8_t*)0x7fff001fee4c = t791;
    *(uint8_t*)0x7fff001fee4b = t792;
    *(uint8_t*)0x7fff001fee4a = t793;
    *(uint8_t*)0x7fff001fee49 = t794;
    *(uint64_t*)0x7fff001fee48 = v11878;

    // 0x18152435a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11912;

    // 0x1815243db: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t795;
    *(uint8_t*)0x7fff001fee7e = t796;
    *(uint8_t*)0x7fff001fee7d = t797;
    *(uint8_t*)0x7fff001fee7c = t798;
    *(uint8_t*)0x7fff001fee7b = t799;
    *(uint8_t*)0x7fff001fee7a = t800;
    *(uint8_t*)0x7fff001fee79 = t801;
    *(uint64_t*)0x7fff001fee78 = v12051;

    // 0x18152441d: mov qword ptr [r9 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v12145;

    // 0x18152445d: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v12227;

    // 0x181524479: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t802;
    *(uint8_t*)0x7fff001feefe = t803;
    *(uint8_t*)0x7fff001feefd = t804;
    *(uint8_t*)0x7fff001feefc = t805;
    *(uint8_t*)0x7fff001feefb = t806;
    *(uint8_t*)0x7fff001feefa = t807;
    *(uint8_t*)0x7fff001feef9 = t808;
    *(uint64_t*)0x7fff001feef8 = v12262;

    // 0x1815244e7: mov qword ptr [r9 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v12372;

    // 0x181524506: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t809;
    *(uint8_t*)0x7fff001fef36 = t810;
    *(uint8_t*)0x7fff001fef35 = t811;
    *(uint8_t*)0x7fff001fef34 = t812;
    *(uint8_t*)0x7fff001fef33 = t813;
    *(uint8_t*)0x7fff001fef32 = t814;
    *(uint8_t*)0x7fff001fef31 = t815;
    *(uint64_t*)0x7fff001fef30 = v12407;

    // 0x181524521: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12442;

    // 0x181524540: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t816;
    *(uint8_t*)0x7fff001fef66 = t817;
    *(uint8_t*)0x7fff001fef65 = t818;
    *(uint8_t*)0x7fff001fef64 = t819;
    *(uint8_t*)0x7fff001fef63 = t820;
    *(uint8_t*)0x7fff001fef62 = t821;
    *(uint8_t*)0x7fff001fef61 = t822;
    *(uint64_t*)0x7fff001fef60 = v12477;

    // 0x181524587: mov qword ptr [r9 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t823;
    *(uint8_t*)0x7fff001fef7e = t824;
    *(uint8_t*)0x7fff001fef7d = t825;
    *(uint8_t*)0x7fff001fef7c = t826;
    *(uint8_t*)0x7fff001fef7b = t827;
    *(uint8_t*)0x7fff001fef7a = t828;
    *(uint8_t*)0x7fff001fef79 = t829;
    *(uint64_t*)0x7fff001fef78 = v12568;

    // 0x1815245ab: cmp bl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815245b3: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18152460e: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12787;

    // 0x181524644: mov qword ptr [r9 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t830;
    *(uint8_t*)0x7fff001fefbe = t831;
    *(uint8_t*)0x7fff001fefbd = t832;
    *(uint8_t*)0x7fff001fefbc = t833;
    *(uint8_t*)0x7fff001fefbb = t834;
    *(uint8_t*)0x7fff001fefba = t835;
    *(uint8_t*)0x7fff001fefb9 = t836;
    *(uint64_t*)0x7fff001fefb8 = v12870;

    // 0x1815246ba: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12988;

    // 0x1815246ff: mov qword ptr [r9 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t837;
    *(uint8_t*)0x7fff001fefe6 = t838;
    *(uint8_t*)0x7fff001fefe5 = t839;
    *(uint8_t*)0x7fff001fefe4 = t840;
    *(uint8_t*)0x7fff001fefe3 = t841;
    *(uint8_t*)0x7fff001fefe2 = t842;
    *(uint8_t*)0x7fff001fefe1 = t843;
    *(uint64_t*)0x7fff001fefe0 = v13066;

    // 0x181524725: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13107;

    // 0x1803d2b4b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x1803d2b50;

    // 0x1803d2b58: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2b;
    *(uint64_t*)0x7fff001feff8 = 0x1803d2b5d;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t844;
    *(uint8_t*)0x7fff001feff6 = t845;
    *(uint8_t*)0x7fff001feff5 = t846;
    *(uint8_t*)0x7fff001feff4 = t847;
    *(uint8_t*)0x7fff001feff3 = t848;
    *(uint8_t*)0x7fff001feff2 = t849;
    *(uint8_t*)0x7fff001feff1 = t850;
    *(uint64_t*)0x7fff001feff0 = v13346;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t851;
    *(uint8_t*)0x7fff001fefee = t852;
    *(uint8_t*)0x7fff001fefed = t853;
    *(uint8_t*)0x7fff001fefec = t854;
    *(uint8_t*)0x7fff001fefeb = t855;
    *(uint8_t*)0x7fff001fefea = t856;
    *(uint8_t*)0x7fff001fefe9 = t857;
    *(uint64_t*)0x7fff001fefe8 = v13304;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t858;
    *(uint8_t*)0x7fff001fefe6 = t859;
    *(uint8_t*)0x7fff001fefe5 = t860;
    *(uint8_t*)0x7fff001fefe4 = t861;
    *(uint8_t*)0x7fff001fefe3 = t862;
    *(uint8_t*)0x7fff001fefe2 = t863;
    *(uint8_t*)0x7fff001fefe1 = t864;
    *(uint64_t*)0x7fff001fefe0 = v13338;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t865;
```
