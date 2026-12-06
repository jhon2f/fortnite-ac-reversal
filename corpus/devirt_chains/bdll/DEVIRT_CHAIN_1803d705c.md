# Devirtualized pseudocode — chain bdll_1803d705c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d705c` |
| seed | `0xf10345c3de861539` |
| insns_emulated | `4000` |
| expected_insns | `1518` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc4b8fb7d855e1518` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1375 |
| raw mem_writes | 6866 |
| stmts after lifting | 3581 |
| constant-only writes before fold | 1643 |
| constant-only writes after fold  | 1643 |
| byte-stores coalesced | 215 |
| stmts killed by DCE | 1130 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x3638db22f1fc046
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feec0
   rip = 0xc4b8fb7d855e151a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v3055 ^ v3053)
    t3 = (v3057 * v3053)
    t4 = (v3068 >> 0x3c)
    t5 = (v3077 >> 0x20)
    t6 = (v3079 >> (zext<64>(extract<7:0>(v3070)) & 0x3f))
    t7 = (v3086 ^ v3064)
    t8 = (v3120 * v3053)
    t9 = (v3133 ^ v3131)
   t10 = (v3135 * v3131)
   t11 = (v3146 >> 0x3c)
   t12 = (v3155 >> 0x20)
   t13 = (v3157 >> (zext<64>(extract<7:0>(v3148)) & 0x3f))
   t14 = (v3164 ^ v3142)
   t15 = (v3171 * v3131)
   t16 = (v3127 ^ v3178)
   t17 = (v3191 ^ v3189)
   t18 = (v3193 * v3189)
   t19 = (v3204 >> 0x3c)
   t20 = (v3213 >> 0x20)
   t21 = (v3215 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t22 = (v3229 + v3182)
   t23 = (v3222 ^ v3200)
   t24 = (v3239 * v3189)
   t25 = (v3246 ^ v3178)
   t26 = (v3259 ^ v3257)
   t27 = (v3272 * v3257)
   t28 = (v3283 >> 0x3c)
   t29 = (v3292 >> 0x20)
   t30 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t31 = (v3308 ^ v3250)
   t32 = (v3301 ^ v3279)
   t33 = (v3317 * v3257)
   t34 = (v3343 + v2050)
   t35 = (v3324 ^ v3178)
   t36 = (v3373 ^ v3366)
   t37 = (v3375 | v3310)
   t38 = concat(0x0, ((v3394 == 1) ? 0x1 : 0x0))
   t39 = (v3400 ^ v3398)
   t40 = (v3402 * v3398)
   t41 = (v3413 >> 0x3c)
   t42 = (v3422 >> 0x20)
   t43 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t44 = (v3431 ^ v3409)
   t45 = (v3438 * v3398)
   t46 = (v3445 ^ v3178)
   t47 = concat(0x0, ((v3473 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3648)
   t49 = (v3649 * v3231)
   t50 = (v3795 - v3656)
   t51 = (v3797 + 0x15cf0)
   t52 = (v3656 + v3486)
   t53 = (v4173 - v4165)
   t54 = (v4183 + v4175)
   t55 = (v4208 - v4165)
   t56 = (v4267 + v4278)
   t57 = (v4280 & v4265)
   t58 = (v4289 >> 0x22)
   t59 = zext<?>(v4313)
   t60 = (v4314 << 0x22)
   t61 = (v4322 | v4282)
   t62 = (v4338 ^ v4336)
   t63 = (v4340 * v4336)
   t64 = (v4351 >> 0x3c)
   t65 = (v4360 >> 0x20)
   t66 = (v4362 >> (zext<64>(extract<7:0>(v4353)) & 0x3f))
   t67 = (v4369 ^ v4347)
   t68 = (v4385 ^ v4383)
   t69 = (v4387 * v4383)
   t70 = (v4398 >> 0x3c)
   t71 = (v4407 >> 0x20)
   t72 = (v4409 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
   t73 = (v4376 * v4336)
   t74 = (v4416 ^ v4394)
   t75 = (v4427 * v4383)
   t76 = (v4434 ^ v4423)
   t77 = concat(0x0, ((v4460 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4464)
   t79 = (v4476 ^ v4474)
   t80 = (v4478 * v4474)
   t81 = (v4489 >> 0x3c)
   t82 = (v4498 >> 0x20)
   t83 = (v4500 >> (zext<64>(extract<7:0>(v4491)) & 0x3f))
   t84 = (v4507 ^ v4485)
   t85 = (v4514 * v4474)
   t86 = (v4521 ^ v4423)
   t87 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
   t88 = (v4566 ^ v4564)
   t89 = (v4579 * v4564)
   t90 = (v4590 >> 0x3c)
   t91 = (v4599 >> 0x20)
   t92 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t93 = (v4608 ^ v4586)
   t94 = (v4615 * v4564)
   t95 = concat(extract<63:8>(v4626), (((v4460 == 1) ? 0x1 : 0x0) & ((v4547 == 1) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v4626), 0x0)
   t97 = (v4622 ^ v4423)
   t98 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
   t99 = (v4677 ^ v4675)
  t100 = (v4679 * v4675)
  t101 = (v4690 >> 0x3c)
  t102 = (v4699 >> 0x20)
  t103 = (v4701 >> (zext<64>(extract<7:0>(v4692)) & 0x3f))
  t104 = (v4708 ^ v4686)
  t105 = (v4715 * v4675)
  t106 = (v4722 ^ v4423)
  t107 = (v4744 - v4165)
  t108 = (v4770 + v4762)
  t109 = (v4784 ^ v4780)
  t110 = (v4786 * v4780)
  t111 = (v4797 >> 0x3c)
  t112 = (v4806 >> 0x20)
  t113 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
  t114 = (v4824 ^ v4822)
  t115 = (v4826 * v4822)
  t116 = (v4837 >> 0x3c)
  t117 = (v4846 >> 0x20)
  t118 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
  t119 = (v4815 ^ v4793)
  t120 = (v4862 * v4780)
  t121 = (v4855 ^ v4833)
  t122 = (v4873 * v4822)
  t123 = (v4869 ^ v4880)
  t124 = concat(0x0, ((v4921 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v4925)
  t126 = (v4937 ^ v4935)
  t127 = (v4939 * v4935)
  t128 = (v4950 >> 0x3c)
  t129 = (v4959 >> 0x20)
  t130 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
  t131 = (v4968 ^ v4946)
  t132 = (v4975 * v4935)
  t133 = (v4982 ^ v4880)
  t134 = concat(0x0, ((v5008 == 1) ? 0x1 : 0x0))
  t135 = (v5027 ^ v5025)
  t136 = (v5029 * v5025)
  t137 = (v5040 >> 0x3c)
  t138 = (v5049 >> 0x20)
  t139 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
  t140 = (v5058 ^ v5036)
  t141 = (v5065 * v5025)
  t142 = concat(extract<63:8>(v5076), (((v4921 == 1) ? 0x1 : 0x0) & ((v5008 == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v5076), 0x0)
  t144 = (v5072 ^ v4880)
  t145 = concat(0x0, ((v5114 == 1) ? 0x1 : 0x0))
  t146 = (v4782 ^ v5159)
  t147 = (v5161 * v5159)
  t148 = (v5172 >> 0x3c)
  t149 = (v5181 >> 0x20)
  t150 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
  t151 = (v5190 ^ v5168)
  t152 = (v5197 * v5159)
  t153 = (v5204 ^ v4880)
  t154 = (v5208 - v4165)
  t155 = (v5251 + v5243)
  t156 = (v5293 + v5285)
  t157 = (v5434 + v5341)
  t158 = -(v5470)
  t159 = (v5488 * v5470)
  t160 = (v5632 * v5612)
  t161 = (v5844 * v5846)
  t162 = (v5852 * v5846)
  t163 = (v5848 + v5870)
  t164 = (v5854 + v5870)
  t165 = -(v6009)
  t166 = (v6137 * v6111)
  t167 = (v6210 & v6212)
  t168 = (v6221 & v6212)
  t169 = (v6111 >> 0x22)
  t170 = zext<?>(v6280)
  t171 = (v6281 << 0x22)
  t172 = (v6289 | v6223)
  t173 = (v6303 * v6296)
  t174 = zext<?>(v6558)
  t175 = zext<?>(v6568)
  t176 = zext<?>(v6603)
  t177 = zext<?>(v6615)
  t178 = (v6759 + v4726)
  t179 = (v6799 + v6797)
  t180 = (v6862 + v4152)
  t181 = (v7008 + v5318)
  t182 = zext<?>(v7071)
  t183 = zext<?>(v7186)
  t184 = zext<?>(v7339)
  t185 = zext<?>(v7378)
  t186 = zext<?>(v7455)
  t187 = zext<?>(v7494)
  t188 = zext<?>(v7533)
  t189 = zext<?>(v7648)
  t190 = zext<?>(v7763)
  t191 = zext<?>(v7802)
  t192 = zext<?>(v7955)
  t193 = (v8091 + v8089)
  t194 = (v8112 + v8089)
  t195 = (v8093 + 0x17fffb669)
  t196 = (v8141 + v8133)
  t197 = (v8214 - v8188)
  t198 = concat(0x0, (((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0))
  t199 = (v8474 * v8216)
  t200 = (v8590 ^ v8588)
  t201 = (v8592 * v8588)
  t202 = (v8603 >> 0x3c)
  t203 = (v8612 >> 0x20)
  t204 = (v8614 >> (zext<64>(extract<7:0>(v8605)) & 0x3f))
  t205 = (v8630 ^ v8628)
  t206 = (v8632 * v8628)
  t207 = (v8643 >> 0x3c)
  t208 = (v8652 >> 0x20)
  t209 = (v8654 >> (zext<64>(extract<7:0>(v8645)) & 0x3f))
  t210 = (v8621 ^ v8599)
  t211 = (v8668 * v8588)
  t212 = (v8661 ^ v8639)
  t213 = (v8679 * v8628)
  t214 = (v8686 ^ v8675)
  t215 = (v8697 ^ v8690)
  t216 = (v8708 ^ v8706)
  t217 = (v8710 * v8706)
  t218 = (v8721 >> 0x3c)
  t219 = (v8730 >> 0x20)
  t220 = (v8732 >> (zext<64>(extract<7:0>(v8723)) & 0x3f))
  t221 = (v8739 ^ v8717)
  t222 = (v8746 * v8706)
  t223 = (v8753 ^ v8675)
  t224 = (v8764 ^ v8757)
  t225 = zext<?>(v8773)
  t226 = concat(extract<63:8>(v8774), ((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8776)))
  t227 = (v8766 | v8699)
  t228 = concat(extract<63:8>(v8699), ((v8790 == 1) ? 0x1 : 0x0))
  t229 = (v8796 ^ v8794)
  t230 = (v8798 * v8794)
  t231 = (v8809 >> 0x3c)
  t232 = (v8818 >> 0x20)
  t233 = (v8820 >> (zext<64>(extract<7:0>(v8811)) & 0x3f))
  t234 = (v8827 ^ v8805)
  t235 = (v8834 * v8794)
  t236 = concat(extract<63:8>(v8699), (((v8790 == 1) ? 0x1 : 0x0) & (((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0)))
  t237 = (v8841 ^ v8675)
  t238 = concat(0x0, ((v8867 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v8874)
  t240 = zext<?>(v8877)
  t241 = zext<?>(v8897)
  t242 = (v8911 | v8898)
  t243 = (v8931 * v8913)
  t244 = (v8937 + v8933)
  t245 = (v8947 ^ v8776)
  t246 = (v8216 - v8949)
  t247 = (v8964 + v8956)
  t248 = (v8966 * v8266)
  t249 = (v8949 + v9020)
  t250 = (v9022 + v9016)
  t251 = (v9175 ^ v8776)
  t252 = (v9177 + v9167)
  t253 = (v9192 + v9184)
  t254 = (v9194 * v8266)
  t255 = (v9217 ^ v8776)
  t256 = (v9219 + v9167)
  t257 = (v9234 + v9226)
  t258 = (v9236 * v8266)
  t259 = (v9259 ^ v8776)
  t260 = (v9261 + v9167)
  t261 = (v9276 + v9268)
  t262 = (v9278 * v8266)
  t263 = (v9301 ^ v8776)
  t264 = (v9303 + v9167)
  t265 = (v9318 + v9310)
  t266 = (v9320 * v8266)
  t267 = (v9345 ^ v8776)
  t268 = (v9347 + v9167)
  t269 = (v9362 + v9354)
  t270 = (v9364 * v8266)
  t271 = (v9389 ^ v8776)
  t272 = (v9391 + v9167)
  t273 = (v9406 + v9398)
  t274 = (v9408 * v8266)
  t275 = (v9433 ^ v8776)
  t276 = (v9435 + v9167)
  t277 = (v9450 + v9442)
  t278 = (v9462 ^ v8776)
  t279 = (v9464 + v9167)
  t280 = (v9479 + v9471)
  t281 = (v9460 * v8266)
  t282 = (v9489 * v8266)
  t283 = (v8586 ^ v9579)
  t284 = (v9581 * v9579)
  t285 = (v9592 >> 0x3c)
  t286 = (v9601 >> 0x20)
  t287 = (v9603 >> (zext<64>(extract<7:0>(v9594)) & 0x3f))
  t288 = (v9610 ^ v9588)
  t289 = (v9617 * v9579)
  t290 = (v9624 ^ v8675)
  t291 = (v9653 * v8898)
  t292 = (v9667 - v9661)
  t293 = (v9683 + v9675)
  t294 = (v9693 + v9661)
  t295 = (v9709 + v9701)
  t296 = (v9685 * v9719)
  t297 = (v9711 + v9721)
  t298 = zext<?>(v9791)
  t299 = concat(extract<63:8>(v9792), ~(extract<7:0>(v8776)))
  t300 = concat(extract<63:8>(v9792), (~(extract<7:0>(v8776)) | ((v8228 == 1) ? 0x1 : 0x0)))
  t301 = (v9803 - v9090)
  t302 = zext<?>(v9814)
  t303 = zext<?>(v9817)
  t304 = (v9818 | v9719)
  t305 = (v9805 * v9825)
  t306 = (v9843 + v9090)
  t307 = (v9972 * v8913)
  t308 = zext<?>(v9994)
  t309 = zext<?>(v9997)
  t310 = zext<?>(v10007)
  t311 = zext<?>(v10010)
  t312 = zext<?>(v10018)
  t313 = zext<?>(v10027)
  t314 = zext<?>(v10036)
  t315 = zext<?>(v10044)
  t316 = zext<?>(v10053)
  t317 = zext<?>(v10056)
  t318 = zext<?>(v10065)
  t319 = (v10073 >> 0x16)
  t320 = zext<?>(v10082)
  t321 = zext<?>(v10085)
  t322 = (v10093 >> 0x15)
  t323 = zext<?>(v10102)
  t324 = concat(0x0, (((~(v10119) & ~(v10123)) == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v10152)
  t326 = zext<?>(v10178)
  t327 = zext<?>(v10187)
  t328 = (v10188 << 0x16)
  t329 = (v10066 | v10198)
  t330 = zext<?>(v10214)
  t331 = zext<?>(v10222)
  t332 = (v10230 >> 0x2c)
  t333 = (v10239 >> 0x2b)
  t334 = zext<?>(v10248)
  t335 = concat(0x0, (((~(v10265) & ~(v10269)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v10273)
  t337 = zext<?>(v10281)
  t338 = concat(0x0, ((v10302 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v10306)
  t340 = zext<?>(v10314)
  t341 = zext<?>(v10322)
  t342 = zext<?>(v10377)
  t343 = zext<?>(v10386)
  t344 = (v10395 & v10205)
  t345 = zext<?>(v10404)
  t346 = (v10405 << 0x2c)
  t347 = (v10397 - v10420)
  t348 = (v10422 + v10413)
  t349 = (v10430 * v10438)
  t350 = (v10444 - v10446)
  t351 = (v10448 * v10456)
  t352 = (v10458 + v10446)
  t353 = (v10472 - v10420)
  t354 = (v10440 + v10420)
  t355 = (v10474 - v10440)
  t356 = (v10484 * v10492)
  t357 = (v10494 + v10482)
  t358 = (v10517 ^ v8201)
  t359 = (v10526 + v10519)
  t360 = (v10536 - v10519)
  t361 = (v10546 + v10538)
  t362 = (v10548 * v10456)
  t363 = (v10556 + v10528)
  t364 = (v10570 * v10438)
  t365 = (v10582 - v10578)
  t366 = (v10598 * v10492)
  t367 = (v10606 + v10590)
  t368 = (v10653 * v8913)
  t369 = (v10657 + v8278)
  t370 = (v9628 - v9572)
  t371 = (v10701 + v10693)
  t372 = (v9572 + v9038)
  t373 = (v10719 + v10711)
  t374 = (v10703 * v10492)
  t375 = (v10721 + v10729)
  t376 = (v10760 * v10438)
  t377 = -(v10768)
  t378 = (v10780 + v10772)
  t379 = (v10782 * v10492)
  t380 = (v10768 + v8997)
  t381 = (v10794 + v10790)
  t382 = (v10802 + v10340)
  t383 = (v10818 + v10810)
  t384 = (v11018 * v11016)
  t385 = (v11024 >> 0x20)
  t386 = (v11033 >> 0x3c)
  t387 = (v11026 >> (zext<64>(extract<7:0>(v11035)) & 0x3f))
  t388 = (v11042 ^ v11020)
  t389 = (v11049 * v11016)
  t390 = (v11056 ^ v11014)
  t391 = (v11067 * v11060)
  t392 = -(v11069)
  t393 = (v11085 * v11060)
  t394 = -(v11087)
  t395 = (v11103 * v11060)
  t396 = -(v11105)
  t397 = (v11121 * v11060)
  t398 = -(v11123)
  t399 = (v11139 * v11060)
  t400 = (v11145 ^ v11014)
  t401 = (v11147 ^ v11141)
  t402 = (v11161 * v11060)
  t403 = (v11167 - v11163)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2050)
  t412 = extract<55:48>(v2050)
  t413 = extract<47:40>(v2050)
  t414 = extract<39:32>(v2050)
  t415 = extract<31:24>(v2050)
  t416 = extract<23:16>(v2050)
  t417 = extract<15:8>(v2050)
  t418 = extract<63:56>(v2056)
  t419 = extract<55:48>(v2056)
  t420 = extract<47:40>(v2056)
  t421 = extract<39:32>(v2056)
  t422 = extract<31:24>(v2056)
  t423 = extract<23:16>(v2056)
  t424 = extract<15:8>(v2056)
  t425 = extract<63:56>(v2048)
  t426 = extract<55:48>(v2048)
  t427 = extract<47:40>(v2048)
  t428 = extract<39:32>(v2048)
  t429 = extract<31:24>(v2048)
  t430 = extract<23:16>(v2048)
  t431 = extract<15:8>(v2048)
  t432 = extract<63:56>(v2049)
  t433 = extract<55:48>(v2049)
  t434 = extract<47:40>(v2049)
  t435 = extract<39:32>(v2049)
  t436 = extract<31:24>(v2049)
  t437 = extract<23:16>(v2049)
  t438 = extract<15:8>(v2049)
  t439 = extract<63:56>(v2055)
  t440 = extract<55:48>(v2055)
  t441 = extract<47:40>(v2055)
  t442 = extract<39:32>(v2055)
  t443 = extract<31:24>(v2055)
  t444 = extract<23:16>(v2055)
  t445 = extract<15:8>(v2055)
  t446 = extract<63:56>(v2054)
  t447 = extract<55:48>(v2054)
  t448 = extract<47:40>(v2054)
  t449 = extract<39:32>(v2054)
  t450 = extract<31:24>(v2054)
  t451 = extract<23:16>(v2054)
  t452 = extract<15:8>(v2054)
  t453 = extract<63:56>(v2051)
  t454 = extract<55:48>(v2051)
  t455 = extract<47:40>(v2051)
  t456 = extract<39:32>(v2051)
  t457 = extract<31:24>(v2051)
  t458 = extract<23:16>(v2051)
  t459 = extract<15:8>(v2051)
  t460 = extract<63:56>(v2247)
  t461 = extract<55:48>(v2247)
  t462 = extract<47:40>(v2247)
  t463 = extract<39:32>(v2247)
  t464 = extract<31:24>(v2247)
  t465 = extract<23:16>(v2247)
  t466 = extract<15:8>(v2247)
  t467 = extract<63:56>(v2058)
  t468 = extract<55:48>(v2058)
  t469 = extract<47:40>(v2058)
  t470 = extract<39:32>(v2058)
  t471 = extract<31:24>(v2058)
  t472 = extract<23:16>(v2058)
  t473 = extract<15:8>(v2058)
  t474 = extract<63:56>(v2053)
  t475 = extract<55:48>(v2053)
  t476 = extract<47:40>(v2053)
  t477 = extract<39:32>(v2053)
  t478 = extract<31:24>(v2053)
  t479 = extract<23:16>(v2053)
  t480 = extract<15:8>(v2053)
  t481 = extract<63:56>(v2057)
  t482 = extract<55:48>(v2057)
  t483 = extract<47:40>(v2057)
  t484 = extract<39:32>(v2057)
  t485 = extract<31:24>(v2057)
  t486 = extract<23:16>(v2057)
  t487 = extract<15:8>(v2057)
  t488 = extract<63:56>(v2794)
  t489 = extract<55:48>(v2794)
  t490 = extract<47:40>(v2794)
  t491 = extract<39:32>(v2794)
  t492 = extract<31:24>(v2794)
  t493 = extract<23:16>(v2794)
  t494 = extract<15:8>(v2794)
  t495 = extract<63:56>(v3347)
  t496 = extract<55:48>(v3347)
  t497 = extract<47:40>(v3347)
  t498 = extract<39:32>(v3347)
  t499 = extract<31:24>(v3347)
  t500 = extract<23:16>(v3347)
  t501 = extract<15:8>(v3347)
  t502 = (v3449 - v3456)
  t503 = extract<63:56>(v3499)
  t504 = extract<55:48>(v3499)
  t505 = extract<47:40>(v3499)
  t506 = extract<39:32>(v3499)
  t507 = extract<31:24>(v3499)
  t508 = extract<23:16>(v3499)
  t509 = extract<15:8>(v3499)
  t510 = extract<63:56>(v3512)
  t511 = extract<55:48>(v3512)
  t512 = extract<47:40>(v3512)
  t513 = extract<39:32>(v3512)
  t514 = extract<31:24>(v3512)
  t515 = extract<23:16>(v3512)
  t516 = extract<15:8>(v3512)
  t517 = extract<63:56>(v3525)
  t518 = extract<55:48>(v3525)
  t519 = extract<47:40>(v3525)
  t520 = extract<39:32>(v3525)
  t521 = extract<31:24>(v3525)
  t522 = extract<23:16>(v3525)
  t523 = extract<15:8>(v3525)
  t524 = extract<63:56>(v3538)
  t525 = extract<55:48>(v3538)
  t526 = extract<47:40>(v3538)
  t527 = extract<39:32>(v3538)
  t528 = extract<31:24>(v3538)
  t529 = extract<23:16>(v3538)
  t530 = extract<15:8>(v3538)
  t531 = extract<63:56>(v3551)
  t532 = extract<55:48>(v3551)
  t533 = extract<47:40>(v3551)
  t534 = extract<39:32>(v3551)
  t535 = extract<31:24>(v3551)
  t536 = extract<23:16>(v3551)
  t537 = extract<15:8>(v3551)
  t538 = extract<63:56>(v3564)
  t539 = extract<55:48>(v3564)
  t540 = extract<47:40>(v3564)
  t541 = extract<39:32>(v3564)
  t542 = extract<31:24>(v3564)
  t543 = extract<23:16>(v3564)
  t544 = extract<15:8>(v3564)
  t545 = extract<63:56>(v3577)
  t546 = extract<55:48>(v3577)
  t547 = extract<47:40>(v3577)
  t548 = extract<39:32>(v3577)
  t549 = extract<31:24>(v3577)
  t550 = extract<23:16>(v3577)
  t551 = extract<15:8>(v3577)
  t552 = extract<63:56>(v3603)
  t553 = extract<55:48>(v3603)
  t554 = extract<47:40>(v3603)
  t555 = extract<39:32>(v3603)
  t556 = extract<31:24>(v3603)
  t557 = extract<23:16>(v3603)
  t558 = extract<15:8>(v3603)
  t559 = (extract<31:0>(v3646) & extract<31:0>(v3396))
  t560 = extract<63:56>(v4152)
  t561 = extract<55:48>(v4152)
  t562 = extract<47:40>(v4152)
  t563 = extract<39:32>(v4152)
  t564 = extract<31:24>(v4152)
  t565 = extract<23:16>(v4152)
  t566 = extract<15:8>(v4152)
  t567 = (v4282 - v4271)
  t568 = ((0x1800 + extract<31:0>(v4291)) + zext<?>(v4307))
  t569 = (v4438 - v4445)
  t570 = extract<31:0>(v4462)
  t571 = (v4525 - v4532)
  t572 = extract<63:56>(v4329)
  t573 = extract<55:48>(v4329)
  t574 = extract<47:40>(v4329)
  t575 = extract<39:32>(v4329)
  t576 = extract<31:24>(v4329)
  t577 = extract<23:16>(v4329)
  t578 = extract<15:8>(v4329)
  t579 = (v4642 - v4649)
  t580 = ((v4664 == 1) ? 0x1 : 0x0)
  t581 = extract<31:0>(v4666)
  t582 = extract<63:56>(v4726)
  t583 = extract<55:48>(v4726)
  t584 = extract<47:40>(v4726)
  t585 = extract<39:32>(v4726)
  t586 = extract<31:24>(v4726)
  t587 = extract<23:16>(v4726)
  t588 = extract<15:8>(v4726)
  t589 = (v4899 - v4906)
  t590 = extract<31:0>(v4923)
  t591 = ((v4921 == 1) ? 0x1 : 0x0)
  t592 = (v4986 - v4993)
  t593 = (v5092 - v5099)
  t594 = ((v5114 == 1) ? 0x1 : 0x0)
  t595 = extract<31:0>(v5150)
  t596 = extract<63:56>(v5318)
  t597 = extract<55:48>(v5318)
  t598 = extract<47:40>(v5318)
  t599 = extract<39:32>(v5318)
  t600 = extract<31:24>(v5318)
  t601 = extract<23:16>(v5318)
  t602 = extract<15:8>(v5318)
  t603 = extract<63:56>(v5438)
  t604 = extract<55:48>(v5438)
  t605 = extract<47:40>(v5438)
  t606 = extract<39:32>(v5438)
  t607 = extract<31:24>(v5438)
  t608 = extract<23:16>(v5438)
  t609 = extract<15:8>(v5438)
  t610 = extract<63:56>(v5554)
  t611 = extract<55:48>(v5554)
  t612 = extract<47:40>(v5554)
  t613 = extract<39:32>(v5554)
  t614 = extract<31:24>(v5554)
  t615 = extract<23:16>(v5554)
  t616 = extract<15:8>(v5554)
  t617 = extract<63:56>(v5589)
  t618 = extract<55:48>(v5589)
  t619 = extract<47:40>(v5589)
  t620 = extract<39:32>(v5589)
  t621 = extract<31:24>(v5589)
  t622 = extract<23:16>(v5589)
  t623 = extract<15:8>(v5589)
  t624 = extract<63:56>(v5676)
  t625 = extract<55:48>(v5676)
  t626 = extract<47:40>(v5676)
  t627 = extract<39:32>(v5676)
  t628 = extract<31:24>(v5676)
  t629 = extract<23:16>(v5676)
  t630 = extract<15:8>(v5676)
  t631 = extract<63:56>(v5711)
  t632 = extract<55:48>(v5711)
  t633 = extract<47:40>(v5711)
  t634 = extract<39:32>(v5711)
  t635 = extract<31:24>(v5711)
  t636 = extract<23:16>(v5711)
  t637 = extract<15:8>(v5711)
  t638 = extract<63:56>(v5780)
  t639 = extract<55:48>(v5780)
  t640 = extract<47:40>(v5780)
  t641 = extract<39:32>(v5780)
  t642 = extract<31:24>(v5780)
  t643 = extract<23:16>(v5780)
  t644 = extract<15:8>(v5780)
  t645 = extract<63:56>(v6090)
  t646 = extract<55:48>(v6090)
  t647 = extract<47:40>(v6090)
  t648 = extract<39:32>(v6090)
  t649 = extract<31:24>(v6090)
  t650 = extract<23:16>(v6090)
  t651 = extract<15:8>(v6090)
  t652 = extract<63:56>(v6175)
  t653 = extract<55:48>(v6175)
  t654 = extract<47:40>(v6175)
  t655 = extract<39:32>(v6175)
  t656 = extract<31:24>(v6175)
  t657 = extract<23:16>(v6175)
  t658 = extract<15:8>(v6175)
  t659 = extract<31:0>(v6265)
  t660 = (extract<31:0>(v6556) & extract<31:0>(v4923))
  t661 = (extract<31:0>(v6613) & extract<31:0>(v4666))
  t662 = extract<63:56>(v6492)
  t663 = extract<55:48>(v6492)
  t664 = extract<47:40>(v6492)
  t665 = extract<39:32>(v6492)
  t666 = extract<31:24>(v6492)
  t667 = extract<23:16>(v6492)
  t668 = extract<15:8>(v6492)
  t669 = extract<63:56>(v6870)
  t670 = extract<55:48>(v6870)
  t671 = extract<47:40>(v6870)
  t672 = extract<39:32>(v6870)
  t673 = extract<31:24>(v6870)
  t674 = extract<23:16>(v6870)
  t675 = extract<15:8>(v6870)
  t676 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5449, v5450, v5451, v5452, v5453, v5454, v5455, v5456)
  t677 = concat(v5460, v5461, v5462, v5463, v5464, v5465, v5466, v5467, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t678 = concat(v5563, v5564, v5565, v5566, v5567, v5568, v5569, v5570, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t679 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5598, v5599, v5600, v5601, v5602, v5603, v5604, v5605)
  t680 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v5685, v5686, v5687, v5688, v5689, v5690, v5691, v5692)
  t681 = concat(v5720, v5721, v5722, v5723, v5724, v5725, v5726, v5727, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t682 = concat(v5785, v5786, v5787, v5788, v5789, v5790, v5791, v5792, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t683 = concat(v5988, v5989, v5990, v5991, v5992, v5993, v5994, v5995, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t684 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v6099, v6100, v6101, v6102, v6103, v6104, v6105, v6106)
  t685 = concat(v6184, v6185, v6186, v6187, v6188, v6189, v6190, v6191, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t686 = concat(v6684, v6685, v6686, v6687, v6688, v6689, v6690, v6691, v6412, v6413, v6414, v6415, v6416, v6417, v6418, v6419)
  t687 = extract<63:56>(v8093)
  t688 = extract<55:48>(v8093)
  t689 = extract<47:40>(v8093)
  t690 = extract<39:32>(v8093)
  t691 = extract<31:24>(v8093)
  t692 = extract<23:16>(v8093)
  t693 = extract<15:8>(v8093)
  t694 = extract<63:56>(v8114)
  t695 = extract<55:48>(v8114)
  t696 = extract<47:40>(v8114)
  t697 = extract<39:32>(v8114)
  t698 = extract<31:24>(v8114)
  t699 = extract<23:16>(v8114)
  t700 = extract<15:8>(v8114)
  t701 = extract<63:56>(v7034)
  t702 = extract<55:48>(v7034)
  t703 = extract<47:40>(v7034)
  t704 = extract<39:32>(v7034)
  t705 = extract<31:24>(v7034)
  t706 = extract<23:16>(v7034)
  t707 = extract<15:8>(v7034)
  t708 = extract<63:56>(v8188)
  t709 = extract<55:48>(v8188)
  t710 = extract<47:40>(v8188)
  t711 = extract<39:32>(v8188)
  t712 = extract<31:24>(v8188)
  t713 = extract<23:16>(v8188)
  t714 = extract<15:8>(v8188)
  t715 = extract<63:56>(v8201)
  t716 = extract<55:48>(v8201)
  t717 = extract<47:40>(v8201)
  t718 = extract<39:32>(v8201)
  t719 = extract<31:24>(v8201)
  t720 = extract<23:16>(v8201)
  t721 = extract<15:8>(v8201)
  t722 = (v8201 - v8224)
  t723 = (v8201 - v8238)
  t724 = extract<31:0>(v8266)
  t725 = (v8852 - v8859)
  t726 = (((v8790 == 1) ? 0x1 : 0x0) & (((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0))
  t727 = zext<?>(v8873)
  t728 = (extract<31:0>(v8871) & v8874)
  t729 = extract<63:56>(v8878)
  t730 = extract<55:48>(v8878)
  t731 = extract<47:40>(v8878)
  t732 = extract<39:32>(v8878)
  t733 = extract<31:24>(v8877)
  t734 = extract<23:16>(v8877)
  t735 = extract<15:8>(v8877)
  t736 = ((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8776))
  t737 = zext<?>(v8896)
  t738 = extract<63:56>(v8898)
  t739 = extract<55:48>(v8898)
  t740 = extract<47:40>(v8898)
  t741 = extract<39:32>(v8898)
  t742 = extract<31:24>(v8897)
  t743 = extract<23:16>(v8897)
  t744 = extract<15:8>(v8897)
  t745 = extract<63:56>(v8913)
  t746 = extract<55:48>(v8913)
  t747 = extract<47:40>(v8913)
  t748 = extract<39:32>(v8913)
  t749 = extract<31:24>(v8913)
  t750 = extract<23:16>(v8913)
  t751 = extract<15:8>(v8913)
  t752 = extract<63:56>(v9038)
  t753 = extract<55:48>(v9038)
  t754 = extract<47:40>(v9038)
  t755 = extract<39:32>(v9038)
  t756 = extract<31:24>(v9038)
  t757 = extract<23:16>(v9038)
  t758 = extract<15:8>(v9038)
  t759 = extract<63:56>(v9051)
  t760 = extract<55:48>(v9051)
  t761 = extract<47:40>(v9051)
  t762 = extract<39:32>(v9051)
  t763 = extract<31:24>(v9051)
  t764 = extract<23:16>(v9051)
  t765 = extract<15:8>(v9051)
  t766 = extract<63:56>(v9064)
  t767 = extract<55:48>(v9064)
  t768 = extract<47:40>(v9064)
  t769 = extract<39:32>(v9064)
  t770 = extract<31:24>(v9064)
  t771 = extract<23:16>(v9064)
  t772 = extract<15:8>(v9064)
  t773 = extract<63:56>(v9077)
  t774 = extract<55:48>(v9077)
  t775 = extract<47:40>(v9077)
  t776 = extract<39:32>(v9077)
  t777 = extract<31:24>(v9077)
  t778 = extract<23:16>(v9077)
  t779 = extract<15:8>(v9077)
  t780 = extract<63:56>(v9092)
  t781 = extract<55:48>(v9092)
  t782 = extract<47:40>(v9092)
  t783 = extract<39:32>(v9092)
  t784 = extract<31:24>(v9092)
  t785 = extract<23:16>(v9092)
  t786 = extract<15:8>(v9092)
  t787 = extract<63:56>(v9105)
  t788 = extract<55:48>(v9105)
  t789 = extract<47:40>(v9105)
  t790 = extract<39:32>(v9105)
  t791 = extract<31:24>(v9105)
  t792 = extract<23:16>(v9105)
  t793 = extract<15:8>(v9105)
  t794 = extract<63:56>(v9120)
  t795 = extract<55:48>(v9120)
  t796 = extract<47:40>(v9120)
  t797 = extract<39:32>(v9120)
  t798 = extract<31:24>(v9120)
  t799 = extract<23:16>(v9120)
  t800 = extract<15:8>(v9120)
  t801 = extract<63:56>(v9133)
  t802 = extract<55:48>(v9133)
  t803 = extract<47:40>(v9133)
  t804 = extract<39:32>(v9133)
  t805 = extract<31:24>(v9133)
  t806 = extract<23:16>(v9133)
  t807 = extract<15:8>(v9133)
  t808 = extract<63:56>(v9146)
  t809 = extract<55:48>(v9146)
  t810 = extract<47:40>(v9146)
  t811 = extract<39:32>(v9146)
  t812 = extract<31:24>(v9146)
  t813 = extract<23:16>(v9146)
  t814 = extract<15:8>(v9146)
  t815 = extract<63:56>(v9376)
  t816 = extract<55:48>(v9376)
  t817 = extract<47:40>(v9376)
  t818 = extract<39:32>(v9376)
  t819 = extract<31:24>(v9376)
  t820 = extract<23:16>(v9376)
  t821 = extract<15:8>(v9376)
  t822 = extract<63:56>(v9420)
  t823 = extract<55:48>(v9420)
  t824 = extract<47:40>(v9420)
  t825 = extract<39:32>(v9420)
  t826 = extract<31:24>(v9420)
  t827 = extract<23:16>(v9420)
  t828 = extract<15:8>(v9420)
  t829 = extract<63:56>(v9531)
  t830 = extract<55:48>(v9531)
  t831 = extract<47:40>(v9531)
  t832 = extract<39:32>(v9531)
  t833 = extract<31:24>(v9531)
  t834 = extract<23:16>(v9531)
  t835 = extract<15:8>(v9531)
  t836 = extract<63:56>(v9546)
  t837 = extract<55:48>(v9546)
  t838 = extract<47:40>(v9546)
  t839 = extract<39:32>(v9546)
  t840 = extract<31:24>(v9546)
  t841 = extract<23:16>(v9546)
  t842 = extract<15:8>(v9546)
  t843 = extract<63:56>(v9725)
  t844 = extract<55:48>(v9725)
  t845 = extract<47:40>(v9725)
  t846 = extract<39:32>(v9725)
  t847 = extract<31:24>(v9725)
  t848 = extract<23:16>(v9725)
  t849 = extract<15:8>(v9725)
  t850 = extract<31:0>(v8776)
  t851 = (~(extract<7:0>(v8776)) | ((v8228 == 1) ? 0x1 : 0x0))
  t852 = zext<?>(v9813)
  t853 = (v9814 & 0x1)
  t854 = extract<63:56>(v9825)
  t855 = extract<55:48>(v9825)
  t856 = extract<47:40>(v9825)
  t857 = extract<39:32>(v9825)
  t858 = extract<31:24>(v9825)
  t859 = extract<23:16>(v9825)
  t860 = extract<15:8>(v9825)
  t861 = extract<63:56>(v9847)
  t862 = extract<55:48>(v9847)
  t863 = extract<47:40>(v9847)
  t864 = extract<39:32>(v9847)
  t865 = extract<31:24>(v9847)
  t866 = extract<23:16>(v9847)
  t867 = extract<15:8>(v9847)
  t868 = extract<31:0>(v9090)
  t869 = (v9994 & 0x3fffff)
  t870 = (v10007 & 0x1e3bcc)
  t871 = (v10010 + v10010)
  t872 = (0x1e3bcc + extract<31:0>(v9090))
  t873 = (v10027 & 0x3fffff)
  t874 = -(v10018)
  t875 = extract<31:0>((v9090 + v10045))
  t876 = (v10053 + 0x1e3bcc)
  t877 = (v10056 & 0x3fffff)
  t878 = extract<31:0>(v10075)
  t879 = (v10082 & 0x3fffff)
  t880 = (extract<31:0>(v10095) & 0x143514)
  t881 = (v10065 - v10036)
  t882 = extract<63:56>(v10127)
  t883 = extract<55:48>(v10127)
  t884 = extract<47:40>(v10127)
  t885 = extract<39:32>(v10127)
  t886 = extract<31:24>(v10127)
  t887 = extract<23:16>(v10127)
  t888 = extract<15:8>(v10127)
  t889 = (v10036 - v9997)
  t890 = ((extract<31:0>(v10075) + 0xa1a8a) + zext<?>(v10146))
  t891 = extract<63:56>(v10161)
  t892 = extract<55:48>(v10161)
  t893 = extract<47:40>(v10161)
  t894 = extract<39:32>(v10161)
  t895 = extract<31:24>(v10161)
  t896 = extract<23:16>(v10161)
  t897 = extract<15:8>(v10161)
  t898 = (v10152 - v10102)
  t899 = (v10178 - extract<31:0>(v10125))
  t900 = (v10187 & 0x3fffff)
  t901 = (v10152 & 0x3fffff)
  t902 = (extract<31:0>(v10241) & 0xce470)
  t903 = (v10214 - v10222)
  t904 = (v10102 | extract<31:0>(v10125))
  t905 = -(v10273)
  t906 = (v10281 & 0x3fffff)
  t907 = (extract<31:0>(v10304) & extract<31:0>(v10125))
  t908 = (v10306 | extract<31:0>(v10271))
  t909 = (v10314 | v10248)
  t910 = (v10222 - v10085)
  t911 = extract<63:56>(v10340)
  t912 = extract<55:48>(v10340)
  t913 = extract<47:40>(v10340)
  t914 = extract<39:32>(v10340)
  t915 = extract<31:24>(v10340)
  t916 = extract<23:16>(v10340)
  t917 = extract<15:8>(v10340)
  t918 = extract<63:56>(v10353)
  t919 = extract<55:48>(v10353)
  t920 = extract<47:40>(v10353)
  t921 = extract<39:32>(v10353)
  t922 = extract<31:24>(v10353)
  t923 = extract<23:16>(v10353)
  t924 = extract<15:8>(v10353)
  t925 = extract<63:56>(v9984)
  t926 = extract<55:48>(v9984)
  t927 = extract<47:40>(v9984)
  t928 = extract<39:32>(v9984)
  t929 = extract<31:24>(v9984)
  t930 = extract<23:16>(v9984)
  t931 = extract<15:8>(v9984)
  t932 = (extract<31:0>(v10232) + zext<?>(v10332))
  t933 = (v10377 - v10322)
  t934 = (v10386 + 0x67238)
  t935 = extract<63:56>(v10498)
  t936 = extract<55:48>(v10498)
  t937 = extract<47:40>(v10498)
  t938 = extract<39:32>(v10498)
  t939 = extract<31:24>(v10498)
  t940 = extract<23:16>(v10498)
  t941 = extract<15:8>(v10498)
  t942 = extract<63:56>(v10610)
  t943 = extract<55:48>(v10610)
  t944 = extract<47:40>(v10610)
  t945 = extract<39:32>(v10610)
  t946 = extract<31:24>(v10610)
  t947 = extract<23:16>(v10610)
  t948 = extract<15:8>(v10610)
  t949 = extract<63:56>(v10560)
  t950 = extract<55:48>(v10560)
  t951 = extract<47:40>(v10560)
  t952 = extract<39:32>(v10560)
  t953 = extract<31:24>(v10560)
  t954 = extract<23:16>(v10560)
  t955 = extract<15:8>(v10560)
  t956 = extract<63:56>(v10470)
  t957 = extract<55:48>(v10470)
  t958 = extract<47:40>(v10470)
  t959 = extract<39:32>(v10470)
  t960 = extract<31:24>(v10470)
  t961 = extract<23:16>(v10470)
  t962 = extract<15:8>(v10470)
  t963 = extract<63:56>(v10661)
  t964 = extract<55:48>(v10661)
  t965 = extract<47:40>(v10661)
  t966 = extract<39:32>(v10661)
  t967 = extract<31:24>(v10661)
  t968 = extract<23:16>(v10661)
  t969 = extract<15:8>(v10661)
  t970 = extract<63:56>(v10733)
  t971 = extract<55:48>(v10733)
  t972 = extract<47:40>(v10733)
  t973 = extract<39:32>(v10733)
  t974 = extract<31:24>(v10733)
  t975 = extract<23:16>(v10733)
  t976 = extract<15:8>(v10733)
  t977 = extract<63:56>(v10876)
  t978 = extract<55:48>(v10876)
  t979 = extract<47:40>(v10876)
  t980 = extract<39:32>(v10876)
  t981 = extract<31:24>(v10876)
  t982 = extract<23:16>(v10876)
  t983 = extract<15:8>(v10876)
  t984 = extract<63:56>(v10880)
  t985 = extract<55:48>(v10880)
  t986 = extract<47:40>(v10880)
  t987 = extract<39:32>(v10880)
  t988 = extract<31:24>(v10880)
  t989 = extract<23:16>(v10880)
  t990 = extract<15:8>(v10880)
  t991 = extract<63:56>(v10890)
  t992 = extract<55:48>(v10890)
  t993 = extract<47:40>(v10890)
  t994 = extract<39:32>(v10890)
  t995 = extract<31:24>(v10890)
  t996 = extract<23:16>(v10890)
  t997 = extract<15:8>(v10890)
  t998 = extract<63:56>(v10896)
  t999 = extract<55:48>(v10896)
  t1000 = extract<47:40>(v10896)
  t1001 = extract<39:32>(v10896)
  t1002 = extract<31:24>(v10896)
  t1003 = extract<23:16>(v10896)
  t1004 = extract<15:8>(v10896)
  t1005 = extract<63:56>(v10854)
  t1006 = extract<55:48>(v10854)
  t1007 = extract<47:40>(v10854)
  t1008 = extract<39:32>(v10854)
  t1009 = extract<31:24>(v10854)
  t1010 = extract<23:16>(v10854)
  t1011 = extract<15:8>(v10854)
  t1012 = extract<63:56>(v10888)
  t1013 = extract<55:48>(v10888)
  t1014 = extract<47:40>(v10888)
  t1015 = extract<39:32>(v10888)
  t1016 = extract<31:24>(v10888)
  t1017 = extract<23:16>(v10888)
  t1018 = extract<15:8>(v10888)
  t1019 = extract<7:0>(v11163)
  t1020 = (0x2 * extract<7:0>(v11163))
  t1021 = (0x3 * extract<7:0>(v11163))
  t1022 = (0x4 * extract<7:0>(v11163))
  t1023 = (0x5 * extract<7:0>(v11163))
  t1024 = (0x6 * extract<7:0>(v11163))
  t1025 = (0x7 * extract<7:0>(v11163))
  t1026 = (0x8 * extract<7:0>(v11163))
  t1027 = (0x9 * extract<7:0>(v11163))
  t1028 = (0xa * extract<7:0>(v11163))
  t1029 = (0xb * extract<7:0>(v11163))
  t1030 = (0xc * extract<7:0>(v11163))
  t1031 = (0xd * extract<7:0>(v11163))
  t1032 = (0xe * extract<7:0>(v11163))
  t1033 = (0xf * extract<7:0>(v11163))
  t1034 = (0x10 * extract<7:0>(v11163))
  t1035 = (0x11 * extract<7:0>(v11163))
  t1036 = (0x12 * extract<7:0>(v11163))
  t1037 = (0x13 * extract<7:0>(v11163))
  t1038 = (0x14 * extract<7:0>(v11163))
  t1039 = (0x15 * extract<7:0>(v11163))
  t1040 = (0x16 * extract<7:0>(v11163))
  t1041 = (0x17 * extract<7:0>(v11163))
  t1042 = (0x18 * extract<7:0>(v11163))
  t1043 = (0x19 * extract<7:0>(v11163))
  t1044 = (0x1a * extract<7:0>(v11163))
  t1045 = (0x1b * extract<7:0>(v11163))
  t1046 = (0x1c * extract<7:0>(v11163))
  t1047 = (0x1d * extract<7:0>(v11163))
  t1048 = (0x1e * extract<7:0>(v11163))
  t1049 = (0x1f * extract<7:0>(v11163))
  t1050 = (0x20 * extract<7:0>(v11163))
  t1051 = (0x21 * extract<7:0>(v11163))
  t1052 = (0x22 * extract<7:0>(v11163))
  t1053 = (0x23 * extract<7:0>(v11163))
  t1054 = (0x24 * extract<7:0>(v11163))
  t1055 = (0x25 * extract<7:0>(v11163))
  t1056 = (0x26 * extract<7:0>(v11163))
  t1057 = (0x27 * extract<7:0>(v11163))
  t1058 = (0x28 * extract<7:0>(v11163))
  t1059 = (0x29 * extract<7:0>(v11163))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ef9ae8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180afe1b9: mov rbp, rsp
    rbp = v2770;

    // 0x180afe1c3: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180afe1c8: mov r14, qword ptr [r12 + 0xc8]
    r14 = v2051;

    // 0x180afe1d0: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180afe221: setb bl
    rbx = t1;

    // 0x180afe23e: mov rsi, rcx
    rsi = v2886;

    // 0x180afe251: or bl, r9b
    rbx = t1;

    // 0x180afe257: imul rdi, rsi
    rdi = v2906;

    // 0x180afe25b: mov r9, r8
    r9 = v2792;

    // 0x180afe26e: mov r11, r10
    r11 = v2796;

    // 0x180afe274: mov rdi, rcx
    rdi = v2886;

    // 0x180afe287: imul r8, rsi
    r8 = v2968;

    // 0x180afe28e: mov r10, r9
    r10 = v2927;

    // 0x180afe2ac: mov r15, r11
    r15 = v2947;

    // 0x180afe2bf: imul rdi, rsi
    rdi = v3041;

    // 0x180afe2cd: mov r9, r14
    r9 = v2794;

    // 0x180afe2d0: xor r9, rsi
    r9 = t2;

    // 0x180afe2d3: imul r9, rsi
    r9 = t3;

    // 0x180afe2d7: mov rcx, r9
    rcx = v3064;

    // 0x180afe2da: shr rcx, 0x3c
    rcx = t4;

    // 0x180afe2de: mov r8, r9
    r8 = v3064;

    // 0x180afe2e1: shr r8, 0x20
    r8 = t5;

    // 0x180afe2e5: shr r8, cl
    r8 = t6;

    // 0x180afe2f2: xor r8, r9
    r8 = t7;

    // 0x180afe2f5: imul r8, rsi
    r8 = t8;

    // 0x180afe303: mov r9, r14
    r9 = v2794;

    // 0x180afe306: xor r9, rdi
    r9 = t9;

    // 0x180afe309: imul r9, rdi
    r9 = t10;

    // 0x180afe30d: mov rcx, r9
    rcx = v3142;

    // 0x180afe310: shr rcx, 0x3c
    rcx = t11;

    // 0x180afe314: mov rsi, r9
    rsi = v3142;

    // 0x180afe317: shr rsi, 0x20
    rsi = t12;

    // 0x180afe31b: shr rsi, cl
    rsi = t13;

    // 0x180afe31e: xor rsi, r9
    rsi = t14;

    // 0x180afe321: imul rsi, rdi
    rsi = t15;

    // 0x180afe325: xor r8, rsi
    r8 = t16;

    // 0x180afe332: mov r11, r14
    r11 = v2794;

    // 0x180afe335: xor r11, r10
    r11 = t17;

    // 0x180afe338: imul r11, r10
    r11 = t18;

    // 0x180afe33c: mov rcx, r11
    rcx = v3200;

    // 0x180afe33f: shr rcx, 0x3c
    rcx = t19;

    // 0x180afe343: mov r9, r11
    r9 = v3200;

    // 0x180afe346: shr r9, 0x20
    r9 = t20;

    // 0x180afe34a: shr r9, cl
    r9 = t21;

    // 0x180afe357: add rdi, r8
    rdi = t22;

    // 0x180afe35a: xor r9, r11
    r9 = t23;

    // 0x180afe35d: imul r9, r10
    r9 = t24;

    // 0x180afe361: xor r9, rsi
    r9 = t25;

    // 0x180afe36e: mov r10, r14
    r10 = v2794;

    // 0x180afe378: xor r10, r8
    r10 = t26;

    // 0x180afe37b: imul r10, r8
    r10 = t27;

    // 0x180afe37f: mov rcx, r10
    rcx = v3279;

    // 0x180afe382: shr rcx, 0x3c
    rcx = t28;

    // 0x180afe386: mov r11, r10
    r11 = v3279;

    // 0x180afe389: shr r11, 0x20
    r11 = t29;

    // 0x180afe38d: shr r11, cl
    r11 = t30;

    // 0x180afe39a: xor rcx, r9
    rcx = t31;

    // 0x180afe39d: xor r11, r10
    r11 = t32;

    // 0x180afe3a0: imul r11, r8
    r11 = t33;

    // 0x180afe3be: add r9, qword ptr [r12 + 0x38]
    r9 = t34;

    // 0x180afe3ca: xor r11, rsi
    r11 = t35;

    // 0x180afe3d7: xor r8, r11
    r8 = t36;

    // 0x180afe3dc: or r8, rcx
    r8 = t37;

    // 0x180afe3df: sete bl
    rbx = t38;

    // 0x180afe3ec: mov r9, r14
    r9 = v2794;

    // 0x180afe3ef: xor r9, r8
    r9 = t39;

    // 0x180afe3f2: imul r9, r8
    r9 = t40;

    // 0x180afe3f6: mov rcx, r9
    rcx = v3409;

    // 0x180afe3f9: shr rcx, 0x3c
    rcx = t41;

    // 0x180afe3fd: mov r10, r9
    r10 = v3409;

    // 0x180afe400: shr r10, 0x20
    r10 = t42;

    // 0x180afe404: shr r10, cl
    r10 = t43;

    // 0x180afe407: xor r10, r9
    r10 = t44;

    // 0x180afe40a: imul r10, r8
    r10 = t45;

    // 0x180afe40e: xor r10, rsi
    r10 = t46;

    // 0x180afe41b: mov rsi, r12
    rsi = v2673;

    // 0x180afe42b: mov r14, qword ptr [rsi]
    r14 = v2710;

    // 0x180afe435: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x180afe440: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x180afe44e: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x180afe459: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v2054;

    // 0x180afe467: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2247;

    // 0x180afe472: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2058;

    // 0x180afe480: mov rcx, qword ptr [rsi + 0x138]
    rcx = v2053;

    // 0x180afe48e: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2411;

    // 0x180afe49c: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x180afe4d4: sete r12b
    r12 = t47;

    // 0x180afe4d8: and r12d, ebx
    r12 = t48;

    // 0x180afe4db: imul r12, rdi
    r12 = t49;

    // 0x180afe4e9: mov r8, rax
    r8 = v3644;

    // 0x180afe4ec: xor r8, rdi
    r8 = v3660;

    // 0x180afe4f3: mov rcx, r8
    rcx = v3671;

    // 0x180afe4fa: mov rsi, r8
    rsi = v3671;

    // 0x180afe50e: mov r11, rax
    r11 = v3644;

    // 0x180afe511: mov rbx, rax
    rbx = v3644;

    // 0x180afe514: xor r11, r10
    r11 = v3700;

    // 0x180afe51b: mov rcx, r11
    rcx = v3713;

    // 0x180afe522: mov rax, r11
    rax = v3713;

    // 0x180afe551: sub r9, r12
    r9 = t50;

    // 0x180afe554: add r9, 0x15cf0
    r9 = t51;

    // 0x180afe582: mov rdi, rbx
    rdi = v3704;

    // 0x180afe585: mov r10, rbx
    r10 = v3704;

    // 0x180afe588: xor r10, rsi
    r10 = v3853;

    // 0x180afe58f: mov rcx, r10
    rcx = v3866;

    // 0x180afe596: mov r11, r10
    r11 = v3866;

    // 0x180afe5d1: mov r8, rdi
    r8 = v3855;

    // 0x180afe5db: xor r8, rsi
    r8 = v3951;

    // 0x180afe5e2: mov rcx, r8
    rcx = v3973;

    // 0x180afe5e9: mov r10, r8
    r10 = v3973;

    // 0x180afe624: mov r8, rsi
    r8 = v4063;

    // 0x180afe635: mov rsi, rdi
    rsi = v3855;

    // 0x180afe638: xor rsi, rdx
    rsi = v4083;

    // 0x180afe63f: mov rcx, rsi
    rcx = v4094;

    // 0x180afe646: mov rdi, rsi
    rdi = v4094;

    // 0x180afe661: lea rax, [r12 + r14]
    rax = t52;

    // 0x180afe669: add r12, r9
    r12 = v3656;

    // 0x180afe66c: mov rax, rdi
    rax = v4134;

    // 0x180afe66f: sub rax, r12
    rax = t53;

    // 0x180afe67c: add r13, rax
    r13 = t54;

    // 0x180afe694: sub r14, r12
    r14 = t55;

    // 0x180afe697: sub r14, r13
    r14 = v4210;

    // 0x180afe6c0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3328;

    // 0x180afe6c4: mov rax, r15
    rax = v4267;

    // 0x180afe6ca: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3525;

    // 0x180afe6ce: lea rcx, [r15 + rsi]
    rcx = t56;

    // 0x180afe6d2: and rcx, rdx
    rcx = t57;

    // 0x180afe6d5: mov rdx, rsi
    rdx = v4278;

    // 0x180afe6d8: shr rdx, 0x22
    rdx = t58;

    // 0x180afe6e3: adc r15d, edx
    r15 = t59;

    // 0x180afe6e6: shl r15, 0x22
    r15 = t60;

    // 0x180afe6ea: or r15, rcx
    r15 = t61;

    // 0x180afe6f7: mov rsi, r15
    rsi = v4329;

    // 0x180afe6fa: xor rsi, rdx
    rsi = t62;

    // 0x180afe6fd: imul rsi, rdx
    rsi = t63;

    // 0x180afe701: mov rcx, rsi
    rcx = v4347;

    // 0x180afe704: shr rcx, 0x3c
    rcx = t64;

    // 0x180afe708: mov rax, rsi
    rax = v4347;

    // 0x180afe70b: shr rax, 0x20
    rax = t65;

    // 0x180afe70f: shr rax, cl
    rax = t66;

    // 0x180afe712: xor rax, rsi
    rax = t67;

    // 0x180afe71f: mov r8, r15
    r8 = v4329;

    // 0x180afe722: xor r8, rsi
    r8 = t68;

    // 0x180afe725: imul r8, rsi
    r8 = t69;

    // 0x180afe729: mov rcx, r8
    rcx = v4394;

    // 0x180afe72c: shr rcx, 0x3c
    rcx = t70;

    // 0x180afe730: mov rbx, r8
    rbx = v4394;

    // 0x180afe733: shr rbx, 0x20
    rbx = t71;

    // 0x180afe737: shr rbx, cl
    rbx = t72;

    // 0x180afe73a: imul rax, rdx
    rax = t73;

    // 0x180afe73e: xor rbx, r8
    rbx = t74;

    // 0x180afe741: imul rbx, rsi
    rbx = t75;

    // 0x180afe745: xor rbx, rax
    rbx = t76;

    // 0x180afe757: sete dl
    rdx = t77;

    // 0x180afe75a: mov edi, edx
    rdi = t78;

    // 0x180afe769: mov rsi, r15
    rsi = v4329;

    // 0x180afe76c: xor rsi, rdx
    rsi = t79;

    // 0x180afe76f: imul rsi, rdx
    rsi = t80;

    // 0x180afe773: mov rcx, rsi
    rcx = v4485;

    // 0x180afe776: shr rcx, 0x3c
    rcx = t81;

    // 0x180afe77a: mov r8, rsi
    r8 = v4485;

    // 0x180afe77d: shr r8, 0x20
    r8 = t82;

    // 0x180afe781: shr r8, cl
    r8 = t83;

    // 0x180afe784: xor r8, rsi
    r8 = t84;

    // 0x180afe787: imul r8, rdx
    r8 = t85;

    // 0x180afe78b: xor r8, rax
    r8 = t86;

    // 0x180afe79d: sete dl
    rdx = t87;

    // 0x180afe7a0: mov r10, rdx
    r10 = v4549;

    // 0x180afe7b4: mov rsi, r15
    rsi = v4329;

    // 0x180afe7be: xor rsi, rdx
    rsi = t88;

    // 0x180afe7c1: imul rsi, rdx
    rsi = t89;

    // 0x180afe7c5: mov rcx, rsi
    rcx = v4586;

    // 0x180afe7c8: shr rcx, 0x3c
    rcx = t90;

    // 0x180afe7cc: mov r8, rsi
    r8 = v4586;

    // 0x180afe7cf: shr r8, 0x20
    r8 = t91;

    // 0x180afe7d3: shr r8, cl
    r8 = t92;

    // 0x180afe7d6: xor r8, rsi
    r8 = t93;

    // 0x180afe7d9: imul r8, rdx
    r8 = t94;

    // 0x180afe7dd: mov ebx, edi
    rbx = t78;

    // 0x180afe7df: and bl, r10b
    rbx = t95;

    // 0x180afe7e2: and bl, r11b
    rbx = t96;

    // 0x180afe7e5: xor r8, rax
    r8 = t97;

    // 0x180afe7f8: sete r11b
    r11 = t98;

    // 0x180afe80a: mov rsi, r15
    rsi = v4329;

    // 0x180afe80d: xor rsi, rdx
    rsi = t99;

    // 0x180afe810: imul rsi, rdx
    rsi = t100;

    // 0x180afe814: mov rcx, rsi
    rcx = v4686;

    // 0x180afe817: shr rcx, 0x3c
    rcx = t101;

    // 0x180afe81b: mov rdi, rsi
    rdi = v4686;

    // 0x180afe81e: shr rdi, 0x20
    rdi = t102;

    // 0x180afe822: shr rdi, cl
    rdi = t103;

    // 0x180afe825: xor rdi, rsi
    rdi = t104;

    // 0x180afe828: imul rdi, rdx
    rdi = t105;

    // 0x180afe82c: xor rdi, rax
    rdi = t106;

    // 0x180afe836: mov rax, rdi
    rax = v4726;

    // 0x180afe839: sub rax, r12
    rax = t107;

    // 0x180afe83c: sub rax, r13
    rax = v4746;

    // 0x180afe83f: sub rax, r14
    rax = v4754;

    // 0x180afe84c: add r8, rax
    r8 = t108;

    // 0x180afe859: mov r13, qword ptr [rbp - 0x18]
    r13 = v3551;

    // 0x180afe85d: mov r14, r13
    r14 = v4782;

    // 0x180afe860: xor r14, r10
    r14 = t109;

    // 0x180afe863: imul r14, r10
    r14 = t110;

    // 0x180afe867: mov rcx, r14
    rcx = v4793;

    // 0x180afe86a: shr rcx, 0x3c
    rcx = t111;

    // 0x180afe86e: mov rax, r14
    rax = v4793;

    // 0x180afe871: shr rax, 0x20
    rax = t112;

    // 0x180afe875: shr rax, cl
    rax = t113;

    // 0x180afe882: mov rdx, r13
    rdx = v4782;

    // 0x180afe885: xor rdx, rdi
    rdx = t114;

    // 0x180afe888: imul rdx, rdi
    rdx = t115;

    // 0x180afe88c: mov rcx, rdx
    rcx = v4833;

    // 0x180afe88f: shr rcx, 0x3c
    rcx = t116;

    // 0x180afe893: mov rsi, rdx
    rsi = v4833;

    // 0x180afe896: shr rsi, 0x20
    rsi = t117;

    // 0x180afe89a: shr rsi, cl
    rsi = t118;

    // 0x180afe89d: xor rax, r14
    rax = t119;

    // 0x180afe8a0: imul rax, r10
    rax = t120;

    // 0x180afe8a4: xor rsi, rdx
    rsi = t121;

    // 0x180afe8a7: imul rsi, rdi
    rsi = t122;

    // 0x180afe8b5: mov r10, rcx
    r10 = v4886;

    // 0x180afe8b8: xor rax, rsi
    rax = t123;

    // 0x180afe8ca: sete dl
    rdx = t124;

    // 0x180afe8cd: mov ebx, edx
    rbx = t125;

    // 0x180afe8dc: mov rdx, r13
    rdx = v4782;

    // 0x180afe8df: xor rdx, rax
    rdx = t126;

    // 0x180afe8e2: imul rdx, rax
    rdx = t127;

    // 0x180afe8e6: mov rcx, rdx
    rcx = v4946;

    // 0x180afe8e9: shr rcx, 0x3c
    rcx = t128;

    // 0x180afe8ed: mov rdi, rdx
    rdi = v4946;

    // 0x180afe8f0: shr rdi, 0x20
    rdi = t129;

    // 0x180afe8f4: shr rdi, cl
    rdi = t130;

    // 0x180afe8f7: xor rdi, rdx
    rdi = t131;

    // 0x180afe8fa: imul rdi, rax
    rdi = t132;

    // 0x180afe8fe: xor rdi, rsi
    rdi = t133;

    // 0x180afe910: sete cl
    rcx = t134;

    // 0x180afe913: mov r11, rcx
    r11 = v5010;

    // 0x180afe927: mov rdx, r13
    rdx = v4782;

    // 0x180afe92a: xor rdx, rax
    rdx = t135;

    // 0x180afe92d: imul rdx, rax
    rdx = t136;

    // 0x180afe931: mov rcx, rdx
    rcx = v5036;

    // 0x180afe934: shr rcx, 0x3c
    rcx = t137;

    // 0x180afe938: mov rdi, rdx
    rdi = v5036;

    // 0x180afe93b: shr rdi, 0x20
    rdi = t138;

    // 0x180afe93f: shr rdi, cl
    rdi = t139;

    // 0x180afe942: xor rdi, rdx
    rdi = t140;

    // 0x180afe945: imul rdi, rax
    rdi = t141;

    // 0x180afe949: mov eax, ebx
    rax = t125;

    // 0x180afe94b: and al, r11b
    rax = t142;

    // 0x180afe94e: and al, byte ptr [rbp - 8]
    rax = t143;

    // 0x180afe951: xor rdi, rsi
    rdi = t144;

    // 0x180afe96d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3001;

    // 0x180afe986: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3101;

    // 0x180afe995: sete bl
    rbx = t145;

    // 0x180afe9a5: xor r13, rdx
    r13 = t146;

    // 0x180afe9a8: imul r13, rdx
    r13 = t147;

    // 0x180afe9ac: mov rcx, r13
    rcx = v5168;

    // 0x180afe9af: shr rcx, 0x3c
    rcx = t148;

    // 0x180afe9b3: mov rdi, r13
    rdi = v5168;

    // 0x180afe9b6: shr rdi, 0x20
    rdi = t149;

    // 0x180afe9ba: shr rdi, cl
    rdi = t150;

    // 0x180afe9bd: xor rdi, r13
    rdi = t151;

    // 0x180afe9c0: imul rdi, rdx
    rdi = t152;

    // 0x180afe9c4: xor rdi, rsi
    rdi = t153;

    // 0x180afe9c7: sub rdi, r12
    rdi = t154;

    // 0x180afe9ca: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4193;

    // 0x180afe9d1: sub rdi, rcx
    rdi = v5215;

    // 0x180afe9d4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4250;

    // 0x180afe9db: sub rdi, rsi
    rdi = v5225;

    // 0x180afe9de: sub rdi, r8
    rdi = v5235;

    // 0x180afe9eb: add rdx, rdi
    rdx = t155;

    // 0x180afe9ee: add r9, qword ptr [rbp - 0x80]
    r9 = v4152;

    // 0x180afe9f2: add r9, rcx
    r9 = v5261;

    // 0x180afe9f5: add r9, rsi
    r9 = v5269;

    // 0x180afe9f8: add r9, r8
    r9 = v5277;

    // 0x180afea05: add rcx, r9
    rcx = t156;

    // 0x180afea11: mov r14, rax
    r14 = v5305;

    // 0x180afea14: add rcx, rdx
    rcx = v5295;

    // 0x180afea2e: mov r12, qword ptr [rbp - 0x40]
    r12 = v4237;

    // 0x180afea38: mov rax, qword ptr [rbp - 0x68]
    rax = v3029;

    // 0x180afea53: or r9, r14
    r9 = v5387;

    // 0x180afea56: or rdi, r9
    rdi = v5400;

    // 0x180afea59: mov rax, r10
    rax = v4897;

    // 0x180afea5c: or rdi, r10
    rdi = v5407;

    // 0x180afea5f: mov r8, qword ptr [rbp - 0x48]
    r8 = v4063;

    // 0x180afea63: or rdi, r8
    rdi = v5416;

    // 0x180afea66: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3347;

    // 0x180afea6d: imul rdx, rdi
    rdx = v5432;

    // 0x180afea71: add rdx, rsi
    rdx = t157;

    // 0x180afea74: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3458;

    // 0x180afea83: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3499;

    // 0x180afea8a: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3855;

    // 0x180afea91: sub r11, rsi
    r11 = t158;

    // 0x180afea94: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3777;

    // 0x180afeaa6: imul r10, rsi
    r10 = t159;

    // 0x180afeaaa: sub r10, r11
    r10 = v5490;

    // 0x180afeab1: add r10, r11
    r10 = v5484;

    // 0x180afeab4: add rsi, r10
    rsi = v5470;

    // 0x180afeab7: mov rcx, rsi
    rcx = v5514;

    // 0x180afeabd: mov rsi, r14
    rsi = v5316;

    // 0x180afeac0: or rsi, r12
    rsi = v5345;

    // 0x180afeac3: or rsi, rax
    rsi = v5414;

    // 0x180afeac6: mov r12, rax
    r12 = v5414;

    // 0x180afeacd: add r10, rcx
    r10 = v5522;

    // 0x180afead4: mov rax, qword ptr [rbp - 0xd8]
    rax = v3512;

    // 0x180afeadb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5137;

    // 0x180afeae2: sub rax, rcx
    rax = v5573;

    // 0x180afeae5: imul rax, rdi
    rax = v5577;

    // 0x180afeae9: add rax, rcx
    rax = v5585;

    // 0x180afeaf3: mov r10, rdx
    r10 = v5482;

    // 0x180afeaf6: mov rcx, rdx
    rcx = v5482;

    // 0x180afeaf9: mov rax, qword ptr [rbp - 0x50]
    rax = v3525;

    // 0x180afeb0f: add r11, rax
    r11 = v5612;

    // 0x180afeb1c: imul rbx, rax
    rbx = t160;

    // 0x180afeb2e: add rbx, r14
    rbx = v5634;

    // 0x180afeb35: add r11, rbx
    r11 = v5624;

    // 0x180afeb38: sub r14, rbx
    r14 = v5640;

    // 0x180afeb3f: add r14, r11
    r14 = v5656;

    // 0x180afeb49: mov rax, qword ptr [rbp - 0xe8]
    rax = v3538;

    // 0x180afeb50: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5120;

    // 0x180afeb57: sub rax, rdx
    rax = v5695;

    // 0x180afeb5a: imul rax, rdi
    rax = v5699;

    // 0x180afeb5e: add rax, rdx
    rax = v5707;

    // 0x180afeb68: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4044;

    // 0x180afeb6c: or rdi, r9
    rdi = v5730;

    // 0x180afeb6f: mov r9, qword ptr [rbp - 0x78]
    r9 = v3929;

    // 0x180afeb7a: mov r14, r12
    r14 = v5548;

    // 0x180afeb7d: or rdi, r12
    rdi = v5748;

    // 0x180afeb8a: imul r9, rdi
    r9 = v5764;

    // 0x180afeb9b: imul rdi, qword ptr [rbp - 0x100]
    rdi = v2794;

    // 0x180afebaa: mov rdi, rcx
    rdi = v5610;

    // 0x180afebad: mov r9, qword ptr [rbp - 0x28]
    r9 = v3328;

    // 0x180afebca: add r15, r9
    r15 = v5797;

    // 0x180afebdb: mov r10, rax
    r10 = v5816;

    // 0x180afebeb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4329;

    // 0x180afebf2: imul r9, rdx
    r9 = t161;

    // 0x180afec00: imul r11, rdx
    r11 = t162;

    // 0x180afec04: add rdi, rax
    rdi = v5830;

    // 0x180afec0b: sub r10, rdi
    r10 = v5836;

    // 0x180afec0e: add r9, r10
    r9 = t163;

    // 0x180afec11: add r11, r10
    r11 = t164;

    // 0x180afec14: mov r12, qword ptr [rbp - 0x40]
    r12 = v4237;

    // 0x180afec1c: sub rax, rdi
    rax = v5816;

    // 0x180afec1f: sub rax, r9
    rax = v5900;

    // 0x180afec22: add rdi, r15
    rdi = v5820;

    // 0x180afec25: sub r11, r9
    r11 = v5886;

    // 0x180afec28: add rdi, r9
    rdi = v5916;

    // 0x180afec2f: mov rdx, r14
    rdx = v5755;

    // 0x180afec39: sub rax, r11
    rax = v5908;

    // 0x180afec3c: add rdi, r11
    rdi = v5932;

    // 0x180afec3f: mov r11, qword ptr [rbp - 0x10]
    r11 = v5316;

    // 0x180afec47: add rdi, rax
    rdi = v5965;

    // 0x180afec51: mov rdi, r8
    rdi = v5423;

    // 0x180afec54: mov rbx, r8
    rbx = v5423;

    // 0x180afec57: or rdi, rcx
    rdi = v5610;

    // 0x180afec5a: mov rax, qword ptr [rbp - 0x108]
    rax = v3564;

    // 0x180afec73: add r8, rax
    r8 = v6009;

    // 0x180afec76: mov r14, qword ptr [rbp - 0x110]
    r14 = v3590;

    // 0x180afec7d: mov r9, r14
    r9 = v6029;

    // 0x180afec80: sub r9, rax
    r9 = t165;

    // 0x180afec91: add r9, r10
    r9 = v6033;

    // 0x180afec94: mov rdi, rdx
    rdi = v5944;

    // 0x180afec97: or rdi, r12
    rdi = v5894;

    // 0x180afec9e: add r8, rdi
    r8 = v6021;

    // 0x180afeca1: sub r10, rdi
    r10 = v6043;

    // 0x180afeca8: mov rdx, r11
    rdx = v5973;

    // 0x180afecab: add r10, r8
    r10 = v6068;

    // 0x180afecb5: mov rdi, rcx
    rdi = v5610;

    // 0x180afecb8: mov rax, qword ptr [rbp - 0x118]
    rax = v3577;

    // 0x180afecdf: add r8, rax
    r8 = v6111;

    // 0x180afecec: imul rdi, rax
    rdi = t166;

    // 0x180afecf0: add rdi, r9
    rdi = v6139;

    // 0x180afecf7: add r8, rdi
    r8 = v6129;

    // 0x180afecfa: sub r9, rdi
    r9 = v6125;

    // 0x180afed01: add r9, r8
    r9 = v6155;

    // 0x180afed2b: mov r10, rax
    r10 = v6111;

    // 0x180afed38: and r10, rcx
    r10 = t167;

    // 0x180afed3b: lea r11, [r14 + rax]
    r11 = v6111;

    // 0x180afed3f: and r11, rcx
    r11 = t168;

    // 0x180afed42: add r8, r14
    r8 = v6029;

    // 0x180afed53: add r9, rdi
    r9 = v6206;

    // 0x180afed5a: mov rbx, r14
    rbx = v6029;

    // 0x180afed61: shr rax, 0x22
    rax = t169;

    // 0x180afed68: adc eax, ebx
    rax = t170;

    // 0x180afed6a: shl rax, 0x22
    rax = t171;

    // 0x180afed6e: or rax, r11
    rax = t172;

    // 0x180afed7b: imul r10, rax
    r10 = t173;

    // 0x180afed7f: sub rdi, r9
    rdi = v6206;

    // 0x180afed82: mov r11, rdi
    r11 = v6309;

    // 0x180afed85: sub r11, r14
    r11 = v6317;

    // 0x180afed88: add r11, r10
    r11 = v6305;

    // 0x180afed99: add r9, r8
    r9 = v6230;

    // 0x180afeda0: sub rdi, r11
    rdi = v6309;

    // 0x180afeda3: add r9, r11
    r9 = v6349;

    // 0x180afeda6: add r10, rdi
    r10 = v6353;

    // 0x180afeda9: mov r15, qword ptr [rbp - 0x88]
    r15 = v5755;

    // 0x180afedb4: sub rdi, r10
    rdi = v6353;

    // 0x180afedb7: add r9, r10
    r9 = v6379;

    // 0x180afedbe: add r9, rdi
    r9 = v6399;

    // 0x180afedc8: mov rax, qword ptr [rbp - 0x60]
    rax = v3840;

    // 0x180afedd3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3929;

    // 0x180afeddc: mov rax, qword ptr [rbp - 0x18]
    rax = v5367;

    // 0x180afedea: or rdi, rsi
    rdi = v6467;

    // 0x180afedf7: imul r8, rdi
    r8 = v6476;

    // 0x180afee08: imul rsi, qword ptr [rbp - 0x130]
    rsi = v3603;

    // 0x180afee1a: mov r11, qword ptr [rbp - 0x68]
    r11 = v3029;

    // 0x180afee21: mov r10, qword ptr [rbp - 0x138]
    r10 = v3629;

    // 0x180afee35: mov r14, qword ptr [rbp - 0x140]
    r14 = v3616;

    // 0x180afee54: mov rax, qword ptr [rbp - 0xc8]
    rax = v5010;

    // 0x180afee5b: and eax, dword ptr [rbp - 0x30]
    rax = t174;

    // 0x180afee62: mov ecx, dword ptr [rbp - 0x2c]
    rcx = t175;

    // 0x180afee70: or rax, rdx
    rax = v6587;

    // 0x180afee73: mov rcx, rax
    rcx = v6594;

    // 0x180afee76: mov eax, dword ptr [rbp - 0x38]
    rax = t176;

    // 0x180afee7c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4549;

    // 0x180afee83: and edx, dword ptr [rbp - 0x34]
    rdx = t177;

    // 0x180afee88: or rdx, rcx
    rdx = v6601;

    // 0x180afee8b: imul r14, rdx
    r14 = v6539;

    // 0x180afee8f: imul rdx, r9
    rdx = v6531;

    // 0x180afee96: mov rax, rdx
    rax = v6645;

    // 0x180afeed8: mov r8, qword ptr [rbp - 0x120]
    r8 = v3486;

    // 0x180afeef6: mov r10, qword ptr [rbp - 0x48]
    r10 = v4063;

    // 0x180afeefe: sub r8, rsi
    r8 = v6727;

    // 0x180afef0e: add r8, qword ptr [rbp - 0xf8]
    r8 = t178;

    // 0x180afef19: sub r8, rdi
    r8 = v6777;

    // 0x180afef1c: mov r9, r8
    r9 = v6789;

    // 0x180afef29: add r8, r9
    r8 = t179;

    // 0x180afef2c: add rsi, rdx
    rsi = v6718;

    // 0x180afef2f: add rsi, rdi
    rsi = v6809;

    // 0x180afef43: add rdx, r8
    rdx = v6827;

    // 0x180afef57: mov r8, qword ptr [rbp - 0x148]
    r8 = v2927;

    // 0x180afef61: add rdx, qword ptr [rbp - 0x80]
    rdx = t180;

    // 0x180afef76: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3777;

    // 0x180afef8c: mov r9, r10
    r9 = v6753;

    // 0x180afef8f: or r9, r12
    r9 = v5894;

    // 0x180afef9c: add rsi, rdi
    rsi = v6912;

    // 0x180afefa3: sub rdi, r9
    rdi = v6899;

    // 0x180afefa6: mov r10, r9
    r10 = v6922;

    // 0x180afefb3: add rsi, rdi
    rsi = v6936;

    // 0x180afefba: sub rdi, rsi
    rdi = v6926;

    // 0x180afefbd: mov r9, rdi
    r9 = v6950;

    // 0x180afefca: add rdi, r9
    rdi = v6960;

    // 0x180afefd2: add rdx, r8
    rdx = v6860;

    // 0x180afefd5: add rdx, r10
    rdx = v6974;

    // 0x180afefd8: add rdx, rsi
    rdx = v6982;

    // 0x180afefdb: add rdx, rdi
    rdx = v6990;

    // 0x180afefeb: add rax, qword ptr [rbp - 0x20]
    rax = t181;

    // 0x180afefef: mov r12, r13
    r12 = v5446;

    // 0x180afeff9: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v6839;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v6870;

    // 0x18039059f: mov rsp, r12
    rsp = v7024;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;

    // 0x1803905d6: mov r12, rsp
    r12 = v7056;

    // 0x18167afef: mov rax, qword ptr [r12]
    rax = v5318;

    // 0x18167affd: add rcx, rax
    rcx = t193;

    // 0x18167b00e: add rdx, rax
    rdx = t194;

    // 0x18167b019: add rcx, qword ptr [r12 + 0x50]
    rcx = t195;

    // 0x18167b028: add rax, rcx
    rax = t196;

    // 0x18073ff84: mov rbp, rsp
    rbp = v8153;

    // 0x18073ff9a: mov rcx, qword ptr [r12 + 0x178]
    rcx = v6492;

    // 0x18073ffa6: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8114;

    // 0x18073ffb6: sub rax, rcx
    rax = t197;

    // 0x18073ffdd: seta sil
    rsi = t198;

    // 0x18073fff9: mov rdi, rcx
    rdi = v8270;

    // 0x18073fffc: mov r9, rcx
    r9 = v8270;

    // 0x180740006: mov rcx, rdi
    rcx = v8287;

    // 0x18074000d: mov r10, rdi
    r10 = v8287;

    // 0x180740028: mov r8, r9
    r8 = v8278;

    // 0x180740032: mov rcx, r8
    rcx = v8338;

    // 0x180740039: mov rdx, r8
    rdx = v8338;

    // 0x180740057: mov r8, r9
    r8 = v8278;

    // 0x18074005a: mov r11, r9
    r11 = v8278;

    // 0x180740068: mov rcx, r8
    rcx = v8409;

    // 0x18074006f: mov r9, r8
    r9 = v8409;

    // 0x18074009d: mov rdi, rsi
    rdi = v8266;

    // 0x1807400a0: imul rdi, rax
    rdi = t199;

    // 0x1807400b6: mov r9, r11
    r9 = v8389;

    // 0x1807400c0: mov rcx, r9
    rcx = v8507;

    // 0x1807400c7: mov r11, r9
    r11 = v8507;

    // 0x1807400f9: mov r9, qword ptr [r12 + 0xc8]
    r9 = v5780;

    // 0x18074010b: mov r11, r9
    r11 = v8586;

    // 0x18074010e: xor r11, r8
    r11 = t200;

    // 0x180740111: imul r11, r8
    r11 = t201;

    // 0x180740115: mov rcx, r11
    rcx = v8599;

    // 0x180740118: shr rcx, 0x3c
    rcx = t202;

    // 0x18074011c: mov rdx, r11
    rdx = v8599;

    // 0x18074011f: shr rdx, 0x20
    rdx = t203;

    // 0x180740123: shr rdx, cl
    rdx = t204;

    // 0x180740130: mov r14, r9
    r14 = v8586;

    // 0x180740133: xor r14, rbx
    r14 = t205;

    // 0x180740136: imul r14, rbx
    r14 = t206;

    // 0x18074013a: mov rcx, r14
    rcx = v8639;

    // 0x18074013d: shr rcx, 0x3c
    rcx = t207;

    // 0x180740141: mov r15, r14
    r15 = v8639;

    // 0x180740144: shr r15, 0x20
    r15 = t208;

    // 0x180740148: shr r15, cl
    r15 = t209;

    // 0x18074014b: xor rdx, r11
    rdx = t210;

    // 0x18074014e: imul rdx, r8
    rdx = t211;

    // 0x180740152: xor r15, r14
    r15 = t212;

    // 0x180740155: imul r15, rbx
    r15 = t213;

    // 0x180740159: xor r15, rdx
    r15 = t214;

    // 0x180740166: xor r8, r15
    r8 = t215;

    // 0x180740173: mov rbx, r9
    rbx = v8586;

    // 0x180740176: xor rbx, r11
    rbx = t216;

    // 0x180740179: imul rbx, r11
    rbx = t217;

    // 0x18074017d: mov rcx, rbx
    rcx = v8717;

    // 0x180740180: shr rcx, 0x3c
    rcx = t218;

    // 0x180740184: mov r14, rbx
    r14 = v8717;

    // 0x180740187: shr r14, 0x20
    r14 = t219;

    // 0x18074018b: shr r14, cl
    r14 = t220;

    // 0x18074018e: xor r14, rbx
    r14 = t221;

    // 0x180740191: imul r14, r11
    r14 = t222;

    // 0x180740195: xor r14, rdx
    r14 = t223;

    // 0x1807401a2: xor rcx, r14
    rcx = t224;

    // 0x1807401a5: mov ebx, esi
    rbx = t225;

    // 0x1807401a7: mov r12, qword ptr [rbp - 0x28]
    r12 = v8201;

    // 0x1807401ab: and bl, r12b
    rbx = t226;

    // 0x1807401ae: or rcx, r8
    rcx = t227;

    // 0x1807401b1: sete r8b
    r8 = t228;

    // 0x1807401bf: mov r14, r9
    r14 = v8586;

    // 0x1807401c2: xor r14, r11
    r14 = t229;

    // 0x1807401c5: imul r14, r11
    r14 = t230;

    // 0x1807401c9: mov rcx, r14
    rcx = v8805;

    // 0x1807401cc: shr rcx, 0x3c
    rcx = t231;

    // 0x1807401d0: mov r15, r14
    r15 = v8805;

    // 0x1807401d3: shr r15, 0x20
    r15 = t232;

    // 0x1807401d7: shr r15, cl
    r15 = t233;

    // 0x1807401da: xor r15, r14
    r15 = t234;

    // 0x1807401dd: imul r15, r11
    r15 = t235;

    // 0x1807401e1: and r8b, sil
    r8 = t236;

    // 0x1807401e4: xor r15, rdx
    r15 = t237;

    // 0x1807401fa: sete r11b
    r11 = t238;

    // 0x1807401fe: movzx ecx, r8b
    rcx = t239;

    // 0x180740202: and r11d, ecx
    r11 = t240;

    // 0x180740209: movzx ecx, bl
    rcx = t241;

    // 0x180740210: mov r8, r11
    r8 = v8878;

    // 0x180740213: or r8, rcx
    r8 = t242;

    // 0x180740224: imul rcx, r8
    rcx = t243;

    // 0x180740232: add r8, rcx
    r8 = t244;

    // 0x18074023f: xor rbx, r12
    rbx = t245;

    // 0x180740242: sub rax, rbx
    rax = t246;

    // 0x18074024f: add rcx, rax
    rcx = t247;

    // 0x180740252: mov r11, qword ptr [rbp - 0x40]
    r11 = v8070;

    // 0x18074027e: imul rcx, rsi
    rcx = t248;

    // 0x180740282: mov rax, qword ptr [rbp - 0x38]
    rax = v8188;

    // 0x180740286: add rbx, rax
    rbx = t249;

    // 0x180740289: add rbx, rcx
    rbx = t250;

    // 0x18074028c: mov rcx, qword ptr [r11]
    rcx = v8093;

    // 0x180740293: mov rcx, qword ptr [r11 + 8]
    rcx = v2059;

    // 0x18074029b: mov rcx, qword ptr [r11 + 0x38]
    rcx = v5438;

    // 0x1807402a6: mov rcx, qword ptr [r11 + 0x78]
    rcx = v5554;

    // 0x1807402b1: mov r15, qword ptr [r11 + 0x80]
    r15 = v5589;

    // 0x1807402b8: mov r14, qword ptr [r11 + 0xa0]
    r14 = v5676;

    // 0x1807402c6: mov r13, qword ptr [r11 + 0xb8]
    r13 = v5711;

    // 0x1807402db: mov r8, qword ptr [r11 + 0xf0]
    r8 = v2247;

    // 0x1807402e9: mov r8, qword ptr [r11 + 0x120]
    r8 = v6090;

    // 0x1807402f4: mov r8, qword ptr [r11 + 0x138]
    r8 = v6175;

    // 0x180740322: xor rdi, r12
    rdi = t251;

    // 0x180740325: add rdi, rcx
    rdi = t252;

    // 0x180740332: add r11, rdi
    r11 = t253;

    // 0x180740335: imul r11, rsi
    r11 = t254;

    // 0x180740347: xor rdi, r12
    rdi = t255;

    // 0x18074034a: add rdi, rcx
    rdi = t256;

    // 0x180740357: add r11, rdi
    r11 = t257;

    // 0x18074035a: imul r11, rsi
    r11 = t258;

    // 0x18074036c: xor rdi, r12
    rdi = t259;

    // 0x18074036f: add rdi, rcx
    rdi = t260;

    // 0x18074037c: add r11, rdi
    r11 = t261;

    // 0x18074037f: imul r11, rsi
    r11 = t262;

    // 0x180740391: xor rdi, r12
    rdi = t263;

    // 0x180740394: add rdi, rcx
    rdi = t264;

    // 0x1807403a1: add r8, rdi
    r8 = t265;

    // 0x1807403a4: imul r8, rsi
    r8 = t266;

    // 0x1807403a8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8175;

    // 0x1807403ba: xor rdi, r12
    rdi = t267;

    // 0x1807403bd: add rdi, rcx
    rdi = t268;

    // 0x1807403ca: add r8, rdi
    r8 = t269;

    // 0x1807403cd: imul r8, rsi
    r8 = t270;

    // 0x1807403d1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9133;

    // 0x1807403e3: xor rdi, r12
    rdi = t271;

    // 0x1807403e6: add rdi, rcx
    rdi = t272;

    // 0x1807403f3: add r8, rdi
    r8 = t273;

    // 0x1807403f6: imul r8, rsi
    r8 = t274;

    // 0x1807403fa: mov r11, qword ptr [rbp - 0x10]
    r11 = v9051;

    // 0x18074040c: xor rdi, r12
    rdi = t275;

    // 0x18074040f: add rdi, rcx
    rdi = t276;

    // 0x18074041c: add r8, rdi
    r8 = t277;

    // 0x18074041f: mov rbx, r8
    rbx = v9452;

    // 0x18074042c: xor rdi, r12
    rdi = t278;

    // 0x18074042f: add rdi, rcx
    rdi = t279;

    // 0x18074043c: add rcx, rdi
    rcx = t280;

    // 0x18074043f: mov r14, rcx
    r14 = v9481;

    // 0x18074044c: mov r8, qword ptr [rbp - 0x68]
    r8 = v8278;

    // 0x180740457: mov rcx, r8
    rcx = v9502;

    // 0x18074045e: mov r13, r8
    r13 = v9502;

    // 0x180740468: imul rbx, rsi
    rbx = t281;

    // 0x180740473: imul r14, rsi
    r14 = t282;

    // 0x180740492: xor r9, rsi
    r9 = t283;

    // 0x180740495: imul r9, rsi
    r9 = t284;

    // 0x180740499: mov rcx, r9
    rcx = v9588;

    // 0x18074049c: shr rcx, 0x3c
    rcx = t285;

    // 0x1807404a0: mov r14, r9
    r14 = v9588;

    // 0x1807404a3: shr r14, 0x20
    r14 = t286;

    // 0x1807404a7: shr r14, cl
    r14 = t287;

    // 0x1807404aa: xor r14, r9
    r14 = t288;

    // 0x1807404ad: imul r14, rsi
    r14 = t289;

    // 0x1807404b1: xor r14, rdx
    r14 = t290;

    // 0x1807404c1: mov r8, qword ptr [rbp - 0x30]
    r8 = v8568;

    // 0x1807404d3: sub rdx, rcx
    rdx = v9651;

    // 0x1807404d6: imul rdx, qword ptr [rbp - 0x50]
    rdx = t291;

    // 0x1807404db: mov rsi, r14
    rsi = v9628;

    // 0x1807404de: sub rsi, rcx
    rsi = v9665;

    // 0x1807404e1: sub rsi, rdx
    rsi = t292;

    // 0x1807404ee: add rdi, rsi
    rdi = t293;

    // 0x1807404f1: add rcx, qword ptr [rbp - 0x58]
    rcx = v9038;

    // 0x1807404f5: add rcx, rdx
    rcx = t294;

    // 0x180740502: add rdx, rcx
    rdx = t295;

    // 0x180740505: mov r9, qword ptr [rbp - 0x20]
    r9 = v8878;

    // 0x180740509: imul rdi, r9
    rdi = t296;

    // 0x18074050d: add rdx, rdi
    rdx = t297;

    // 0x18074051e: mov rdi, rax
    rdi = v9163;

    // 0x180740524: mov r10, qword ptr [rbp - 0x18]
    r10 = v9148;

    // 0x180740528: mov rdx, r10
    rdx = v9755;

    // 0x180740531: mov rcx, rax
    rcx = v9163;

    // 0x180740534: sub rcx, r10
    rcx = v9774;

    // 0x18074053a: mov ebx, r12d
    rbx = t298;

    // 0x18074053d: not bl
    rbx = t299;

    // 0x18074053f: or bl, byte ptr [rbp - 8]
    rbx = t300;

    // 0x180740542: mov rsi, r11
    rsi = v9420;

    // 0x180740545: sub rsi, r15
    rsi = t301;

    // 0x180740548: movzx r11d, bl
    r11 = t302;

    // 0x18074054c: and r11d, 1
    r11 = t303;

    // 0x180740550: or r11, r9
    r11 = t304;

    // 0x180740557: imul rsi, r11
    rsi = t305;

    // 0x18074055b: add rsi, r15
    rsi = t306;

    // 0x180740566: mov rsi, r10
    rsi = v9755;

    // 0x180740580: or rax, rcx
    rax = v9784;

    // 0x180740583: mov rdx, rax
    rdx = v9929;

    // 0x180740598: add rsi, rax
    rsi = v9929;

    // 0x18074059b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9064;

    // 0x1807405a2: sub rcx, rax
    rcx = v9956;

    // 0x1807405b3: add r8, rcx
    r8 = v9958;

    // 0x1807405b6: imul r8, qword ptr [rbp - 0x60]
    r8 = t307;

    // 0x1807405bb: add r8, rsi
    r8 = v9980;

    // 0x1807405c3: mov edi, r15d
    rdi = t308;

    // 0x1807405c6: and edi, ecx
    rdi = t309;

    // 0x1807405cd: mov edx, r15d
    rdx = t310;

    // 0x1807405d0: and edx, eax
    rdx = t311;

    // 0x1807405d2: add edx, edx
    rdx = t312;

    // 0x1807405d4: add eax, r15d
    rax = t313;

    // 0x1807405d7: and eax, ecx
    rax = t314;

    // 0x1807405d9: neg edx
    rdx = t315;

    // 0x1807405db: lea r9d, [r15 + rdx]
    r9 = t316;

    // 0x1807405df: add r9d, 0x1e3bcc
    r9 = t317;

    // 0x1807405e6: and r9d, ecx
    r9 = t318;

    // 0x1807405e9: mov r10, r15
    r10 = v9090;

    // 0x1807405ec: shr r10, 0x16
    r10 = t319;

    // 0x1807405f0: mov r11d, r10d
    r11 = t320;

    // 0x1807405f3: and r11d, ecx
    r11 = t321;

    // 0x1807405f6: mov rdx, r15
    rdx = v9090;

    // 0x1807405f9: shr rdx, 0x15
    rdx = t322;

    // 0x1807405fd: and edx, 0x143514
    rdx = t323;

    // 0x180740608: seta sil
    rsi = t324;

    // 0x18074060c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8188;

    // 0x180740614: mov rbx, qword ptr [rbp - 0x88]
    rbx = v9531;

    // 0x180740621: adc r10d, 0xa1a8a
    r10 = t325;

    // 0x180740628: mov rax, qword ptr [rbp - 0xa0]
    rax = v9120;

    // 0x18074062f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9546;

    // 0x18074063a: mov eax, r10d
    rax = t325;

    // 0x18074063d: sub eax, edx
    rax = t326;

    // 0x18074063f: sub eax, esi
    rax = t327;

    // 0x180740641: mov edi, eax
    rdi = t327;

    // 0x180740643: shl rax, 0x16
    rax = t328;

    // 0x180740647: or r9, rax
    r9 = t329;

    // 0x18074064f: and edi, eax
    rdi = t330;

    // 0x180740651: and r10d, eax
    r10 = t331;

    // 0x180740654: mov rbx, r15
    rbx = v9090;

    // 0x180740657: shr rbx, 0x2c
    rbx = t332;

    // 0x18074065b: mov rax, r15
    rax = v9090;

    // 0x18074065e: shr rax, 0x2b
    rax = t333;

    // 0x180740662: and eax, 0xce470
    rax = t334;

    // 0x18074066c: seta cl
    rcx = t335;

    // 0x18074066f: or edx, esi
    rdx = t336;

    // 0x180740671: neg edx
    rdx = t337;

    // 0x18074067b: sete dil
    rdi = t338;

    // 0x18074067f: and edi, esi
    rdi = t339;

    // 0x180740681: or edi, ecx
    rdi = t340;

    // 0x180740683: or edi, eax
    rdi = t341;

    // 0x180740688: mov r12, qword ptr [rbp - 0x40]
    r12 = v8070;

    // 0x18074068c: mov r10, qword ptr [rbp - 0x80]
    r10 = v9725;

    // 0x180740694: mov rax, qword ptr [rbp - 0x10]
    rax = v9847;

    // 0x1807406a2: adc ebx, 0
    rbx = t342;

    // 0x1807406a5: sub ebx, edi
    rbx = t343;

    // 0x1807406b1: and rax, r9
    rax = t344;

    // 0x1807406b4: add ebx, 0x67238
    rbx = t345;

    // 0x1807406ba: shl rbx, 0x2c
    rbx = t346;

    // 0x1807406be: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9133;

    // 0x1807406c2: sub rax, rsi
    rax = t347;

    // 0x1807406c5: add rax, rbx
    rax = t348;

    // 0x1807406c8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8898;

    // 0x1807406cc: imul rax, rdi
    rax = t349;

    // 0x1807406d0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9105;

    // 0x1807406d7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9077;

    // 0x1807406de: sub rcx, rdx
    rcx = t350;

    // 0x1807406e1: mov r9, qword ptr [rbp - 8]
    r9 = v9825;

    // 0x1807406e5: imul rcx, r9
    rcx = t351;

    // 0x1807406e9: add rcx, rdx
    rcx = t352;

    // 0x1807406ec: mov r8, rcx
    r8 = v10462;

    // 0x1807406ef: mov rcx, rdx
    rcx = v10446;

    // 0x1807406f2: sub rcx, rsi
    rcx = t353;

    // 0x1807406f5: lea rdx, [rax + rsi]
    rdx = t354;

    // 0x1807406f9: sub rcx, rax
    rcx = t355;

    // 0x1807406fc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8878;

    // 0x180740700: imul rcx, rsi
    rcx = t356;

    // 0x180740704: add rcx, rdx
    rcx = t357;

    // 0x180740716: xor rax, qword ptr [rbp - 0x28]
    rax = t358;

    // 0x180740724: add rcx, rax
    rcx = t359;

    // 0x180740727: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9092;

    // 0x18074072e: sub rdx, rax
    rdx = t360;

    // 0x18074073b: add rax, rdx
    rax = t361;

    // 0x18074073e: imul rax, r9
    rax = t362;

    // 0x180740742: add rax, rcx
    rax = t363;

    // 0x180740745: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9148;

    // 0x180740749: sub rcx, rdx
    rcx = v10528;

    // 0x18074074c: imul rcx, rdi
    rcx = t364;

    // 0x180740750: sub r15, rdx
    r15 = v9090;

    // 0x180740753: add rdx, rcx
    rdx = v10578;

    // 0x180740756: sub r15, rcx
    r15 = t365;

    // 0x180740759: imul r15, rsi
    r15 = t366;

    // 0x18074075d: add r15, rdx
    r15 = t367;

    // 0x180740787: imul rax, qword ptr [rbp - 0x60]
    rax = t368;

    // 0x18074078c: add rax, qword ptr [rbp - 0x68]
    rax = t369;

    // 0x180740798: mov rax, qword ptr [rbp - 0xc0]
    rax = v8976;

    // 0x1807407a7: sub r14, r13
    r14 = t370;

    // 0x1807407b4: add rax, r14
    rax = t371;

    // 0x1807407b7: add r13, qword ptr [rbp - 0x58]
    r13 = t372;

    // 0x1807407c5: add rcx, r13
    rcx = t373;

    // 0x1807407c8: imul rax, rsi
    rax = t374;

    // 0x1807407cc: add rcx, rax
    rcx = t375;

    // 0x1807407f0: add rcx, rax
    rcx = v10758;

    // 0x1807407f3: imul rcx, rdi
    rcx = t376;

    // 0x1807407f7: sub rax, rcx
    rax = t377;

    // 0x180740804: add rdx, rax
    rdx = t378;

    // 0x180740807: imul rdx, rsi
    rdx = t379;

    // 0x18074080b: add rcx, qword ptr [rbp - 0xc8]
    rcx = t380;

    // 0x180740812: add rcx, rdx
    rcx = t381;

    // 0x180740815: add rcx, r10
    rcx = t382;

    // 0x180740822: add rax, rcx
    rax = t383;

    // 0x18074082c: pop rbp
    rbp = v7034;

    // 0x1803a1ce9: mov rsp, r12
    rsp = v10338;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10353;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9984;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10498;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10610;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10560;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10470;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5780;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10661;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6090;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6175;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10680;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6492;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10870;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10868;

    // 0x180185aad: mov rdx, rcx
    rdx = v10868;

    // 0x180185ab0: imul rdx, rax
    rdx = t384;

    // 0x180185ab4: mov r15, rdx
    r15 = v11020;

    // 0x180185ab7: shr r15, 0x20
    r15 = t385;

    // 0x180185abb: mov rcx, rdx
    rcx = v11020;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t386;

    // 0x180185ac2: shr r15, cl
    r15 = t387;

    // 0x180185ac5: xor r15, rdx
    r15 = t388;

    // 0x180185ac8: imul r15, rax
    r15 = t389;

    // 0x180185acc: xor r15, rbx
    r15 = t390;

    // 0x180185ad9: imul rax, r15
    rax = t391;

    // 0x180185ae4: neg rax
    rax = t392;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t393;

    // 0x180185b00: neg rax
    rax = t394;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t395;

    // 0x180185b1c: neg rax
    rax = t396;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t397;

    // 0x180185b38: neg rax
    rax = t398;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t399;

    // 0x180185b57: xor r8, rbx
    r8 = t400;

    // 0x180185b5a: xor r8, rax
    r8 = t401;

    // 0x180185b67: imul rax, r15
    rax = t402;

    // 0x180185b72: sub r9, rax
    r9 = t403;

    // 0x180185b75: call r9
    rsp = 0x7fff001feec0;

    // 0x1803d7064: call 0x180390136
    *(uint64_t*)0x7fff001fee38 = 0x1803d7069;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t411;
    *(uint8_t*)0x7fff001fee7e = t412;
    *(uint8_t*)0x7fff001fee7d = t413;
    *(uint8_t*)0x7fff001fee7c = t414;
    *(uint8_t*)0x7fff001fee7b = t415;
    *(uint8_t*)0x7fff001fee7a = t416;
    *(uint8_t*)0x7fff001fee79 = t417;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t422;
    *(uint8_t*)0x7fff001fee22 = t423;
    *(uint8_t*)0x7fff001fee21 = t424;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t425;
    *(uint8_t*)0x7fff001feebe = t426;
    *(uint8_t*)0x7fff001feebd = t427;
    *(uint8_t*)0x7fff001feebc = t428;
    *(uint8_t*)0x7fff001feebb = t429;
    *(uint8_t*)0x7fff001feeba = t430;
    *(uint8_t*)0x7fff001feeb9 = t431;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t432;
    *(uint8_t*)0x7fff001feec6 = t433;
    *(uint8_t*)0x7fff001feec5 = t434;
    *(uint8_t*)0x7fff001feec4 = t435;
    *(uint8_t*)0x7fff001feec3 = t436;
    *(uint8_t*)0x7fff001feec2 = t437;
    *(uint8_t*)0x7fff001feec1 = t438;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t439;
    *(uint8_t*)0x7fff001feee6 = t440;
    *(uint8_t*)0x7fff001feee5 = t441;
    *(uint8_t*)0x7fff001feee4 = t442;
    *(uint8_t*)0x7fff001feee3 = t443;
    *(uint8_t*)0x7fff001feee2 = t444;
    *(uint8_t*)0x7fff001feee1 = t445;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t446;
    *(uint8_t*)0x7fff001feefe = t447;
    *(uint8_t*)0x7fff001feefd = t448;
    *(uint8_t*)0x7fff001feefc = t449;
    *(uint8_t*)0x7fff001feefb = t450;
    *(uint8_t*)0x7fff001feefa = t451;
    *(uint8_t*)0x7fff001feef9 = t452;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t453;
    *(uint8_t*)0x7fff001fef0e = t454;
    *(uint8_t*)0x7fff001fef0d = t455;
    *(uint8_t*)0x7fff001fef0c = t456;
    *(uint8_t*)0x7fff001fef0b = t457;
    *(uint8_t*)0x7fff001fef0a = t458;
    *(uint8_t*)0x7fff001fef09 = t459;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t460;
    *(uint8_t*)0x7fff001fef36 = t461;
    *(uint8_t*)0x7fff001fef35 = t462;
    *(uint8_t*)0x7fff001fef34 = t463;
    *(uint8_t*)0x7fff001fef33 = t464;
    *(uint8_t*)0x7fff001fef32 = t465;
    *(uint8_t*)0x7fff001fef31 = t466;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t467;
    *(uint8_t*)0x7fff001fef66 = t468;
    *(uint8_t*)0x7fff001fef65 = t469;
    *(uint8_t*)0x7fff001fef64 = t470;
    *(uint8_t*)0x7fff001fef63 = t471;
    *(uint8_t*)0x7fff001fef62 = t472;
    *(uint8_t*)0x7fff001fef61 = t473;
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
    *(uint8_t*)0x7fff001fef7f = t474;
    *(uint8_t*)0x7fff001fef7e = t475;
    *(uint8_t*)0x7fff001fef7d = t476;
    *(uint8_t*)0x7fff001fef7c = t477;
    *(uint8_t*)0x7fff001fef7b = t478;
    *(uint8_t*)0x7fff001fef7a = t479;
    *(uint8_t*)0x7fff001fef79 = t480;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t481;
    *(uint8_t*)0x7fff001fefbe = t482;
    *(uint8_t*)0x7fff001fefbd = t483;
    *(uint8_t*)0x7fff001fefbc = t484;
    *(uint8_t*)0x7fff001fefbb = t485;
    *(uint8_t*)0x7fff001fefba = t486;
    *(uint8_t*)0x7fff001fefb9 = t487;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d7073: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ef9af9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ef9b0a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180afe1b8: push rbp
    *(uint8_t*)0x7fff001fee37 = t481;
    *(uint8_t*)0x7fff001fee36 = t482;
    *(uint8_t*)0x7fff001fee35 = t483;
    *(uint8_t*)0x7fff001fee34 = t484;
    *(uint8_t*)0x7fff001fee33 = t485;
    *(uint8_t*)0x7fff001fee32 = t486;
    *(uint8_t*)0x7fff001fee31 = t487;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180afe1e2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6b424c6318cb543d;

    // 0x180afe1f5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xebce7a87d6aef8e8;

    // 0x180afe207: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6b424c6318cb543e;

    // 0x180afe211: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180afe21e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xebce7a87d6aef8e7;

    // 0x180afe291: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v2927;

    // 0x180afe29b: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3001;

    // 0x180afe2ee: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3101;

    // 0x180afe371: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t488;
    *(uint8_t*)0x7fff001fed36 = t489;
    *(uint8_t*)0x7fff001fed35 = t490;
    *(uint8_t*)0x7fff001fed34 = t491;
    *(uint8_t*)0x7fff001fed33 = t492;
    *(uint8_t*)0x7fff001fed32 = t493;
    *(uint8_t*)0x7fff001fed31 = t494;
    *(uint64_t*)0x7fff001fed30 = v2794;

    // 0x180afe3ac: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3328;

    // 0x180afe3c3: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t495;
    *(uint8_t*)0x7fff001fed56 = t496;
    *(uint8_t*)0x7fff001fed55 = t497;
    *(uint8_t*)0x7fff001fed54 = t498;
    *(uint8_t*)0x7fff001fed53 = t499;
    *(uint8_t*)0x7fff001fed52 = t500;
    *(uint8_t*)0x7fff001fed51 = t501;
    *(uint64_t*)0x7fff001fed50 = v3347;

    // 0x180afe421: cmp r10, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x180afe424: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3458;

    // 0x180afe42e: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v3486;

    // 0x180afe439: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t503;
    *(uint8_t*)0x7fff001fed66 = t504;
    *(uint8_t*)0x7fff001fed65 = t505;
    *(uint8_t*)0x7fff001fed64 = t506;
    *(uint8_t*)0x7fff001fed63 = t507;
    *(uint8_t*)0x7fff001fed62 = t508;
    *(uint8_t*)0x7fff001fed61 = t509;
    *(uint64_t*)0x7fff001fed60 = v3499;

    // 0x180afe447: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t510;
    *(uint8_t*)0x7fff001fed5e = t511;
    *(uint8_t*)0x7fff001fed5d = t512;
    *(uint8_t*)0x7fff001fed5c = t513;
    *(uint8_t*)0x7fff001fed5b = t514;
    *(uint8_t*)0x7fff001fed5a = t515;
    *(uint8_t*)0x7fff001fed59 = t516;
    *(uint64_t*)0x7fff001fed58 = v3512;

    // 0x180afe455: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t517;
    *(uint8_t*)0x7fff001fede6 = t518;
    *(uint8_t*)0x7fff001fede5 = t519;
    *(uint8_t*)0x7fff001fede4 = t520;
    *(uint8_t*)0x7fff001fede3 = t521;
    *(uint8_t*)0x7fff001fede2 = t522;
    *(uint8_t*)0x7fff001fede1 = t523;
    *(uint64_t*)0x7fff001fede0 = v3525;

    // 0x180afe460: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t524;
    *(uint8_t*)0x7fff001fed4e = t525;
    *(uint8_t*)0x7fff001fed4d = t526;
    *(uint8_t*)0x7fff001fed4c = t527;
    *(uint8_t*)0x7fff001fed4b = t528;
    *(uint8_t*)0x7fff001fed4a = t529;
    *(uint8_t*)0x7fff001fed49 = t530;
    *(uint64_t*)0x7fff001fed48 = v3538;

    // 0x180afe46e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t531;
    *(uint8_t*)0x7fff001fee1e = t532;
    *(uint8_t*)0x7fff001fee1d = t533;
    *(uint8_t*)0x7fff001fee1c = t534;
    *(uint8_t*)0x7fff001fee1b = t535;
    *(uint8_t*)0x7fff001fee1a = t536;
    *(uint8_t*)0x7fff001fee19 = t537;
    *(uint64_t*)0x7fff001fee18 = v3551;

    // 0x180afe479: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t538;
    *(uint8_t*)0x7fff001fed2e = t539;
    *(uint8_t*)0x7fff001fed2d = t540;
    *(uint8_t*)0x7fff001fed2c = t541;
    *(uint8_t*)0x7fff001fed2b = t542;
    *(uint8_t*)0x7fff001fed2a = t543;
    *(uint8_t*)0x7fff001fed29 = t544;
    *(uint64_t*)0x7fff001fed28 = v3564;

    // 0x180afe487: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t545;
    *(uint8_t*)0x7fff001fed1e = t546;
    *(uint8_t*)0x7fff001fed1d = t547;
    *(uint8_t*)0x7fff001fed1c = t548;
    *(uint8_t*)0x7fff001fed1b = t549;
    *(uint8_t*)0x7fff001fed1a = t550;
    *(uint8_t*)0x7fff001fed19 = t551;
    *(uint64_t*)0x7fff001fed18 = v3577;

    // 0x180afe495: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3590;

    // 0x180afe4a3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t552;
    *(uint8_t*)0x7fff001fed06 = t553;
    *(uint8_t*)0x7fff001fed05 = t554;
    *(uint8_t*)0x7fff001fed04 = t555;
    *(uint8_t*)0x7fff001fed03 = t556;
    *(uint8_t*)0x7fff001fed02 = t557;
    *(uint8_t*)0x7fff001fed01 = t558;
    *(uint64_t*)0x7fff001fed00 = v3603;

    // 0x180afe4b1: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3616;

    // 0x180afe4bf: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3629;

    // 0x180afe4d8: and r12d, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x180afe53a: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3029;

    // 0x180afe543: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3777;

    // 0x180afe574: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3840;

    // 0x180afe5bd: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3929;

    // 0x180afe5d4: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3855;

    // 0x180afe60b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xae31d8101cca7c72;

    // 0x180afe612: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4044;

    // 0x180afe627: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4063;

    // 0x180afe65a: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4134;

    // 0x180afe665: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t560;
    *(uint8_t*)0x7fff001fedb6 = t561;
    *(uint8_t*)0x7fff001fedb5 = t562;
    *(uint8_t*)0x7fff001fedb4 = t563;
    *(uint8_t*)0x7fff001fedb3 = t564;
    *(uint8_t*)0x7fff001fedb2 = t565;
    *(uint8_t*)0x7fff001fedb1 = t566;
    *(uint64_t*)0x7fff001fedb0 = v4152;

    // 0x180afe683: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4193;

    // 0x180afe6a7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4237;

    // 0x180afe6af: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v4250;

    // 0x180afe6e0: cmp rcx, rax
    *(bytes<0>*)<sym> = t567;

    // 0x180afe6e3: adc r15d, edx
    *(bytes<0>*)<sym> = t568;

    // 0x180afe754: cmp rbx, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x180afe75a: mov edi, edx
    *(bytes<0>*)<sym> = t570;

    // 0x180afe75c: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = t570;

    // 0x180afe79a: cmp r8, rcx
    *(bytes<0>*)<sym> = t571;

    // 0x180afe7a3: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v4549;

    // 0x180afe7b7: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t572;
    *(uint8_t*)0x7fff001fed9e = t573;
    *(uint8_t*)0x7fff001fed9d = t574;
    *(uint8_t*)0x7fff001fed9c = t575;
    *(uint8_t*)0x7fff001fed9b = t576;
    *(uint8_t*)0x7fff001fed9a = t577;
    *(uint8_t*)0x7fff001fed99 = t578;
    *(uint64_t*)0x7fff001fed98 = v4329;

    // 0x180afe7f5: cmp r8, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x180afe7fc: mov dword ptr [rbp - 0x34], r11d
    *(uint8_t*)0x7fff001fedfc = t580;
    *(uint32_t*)0x7fff001fedfc = t581;

    // 0x180afe82f: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t582;
    *(uint8_t*)0x7fff001fed3e = t583;
    *(uint8_t*)0x7fff001fed3d = t584;
    *(uint8_t*)0x7fff001fed3c = t585;
    *(uint8_t*)0x7fff001fed3b = t586;
    *(uint8_t*)0x7fff001fed3a = t587;
    *(uint8_t*)0x7fff001fed39 = t588;
    *(uint64_t*)0x7fff001fed38 = v4726;

    // 0x180afe8c7: cmp rax, rcx
    *(bytes<0>*)<sym> = t589;

    // 0x180afe8cd: mov ebx, edx
    *(bytes<0>*)<sym> = t590;

    // 0x180afe8cf: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee00 = t591;
    *(uint32_t*)0x7fff001fee00 = t590;

    // 0x180afe90d: cmp rdi, rax
    *(bytes<0>*)<sym> = t592;

    // 0x180afe916: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5010;

    // 0x180afe960: cmp rdi, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x180afe975: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5120;

    // 0x180afe98e: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5137;

    // 0x180afe998: mov dword ptr [rbp - 0x2c], ebx
    *(uint8_t*)0x7fff001fee04 = t594;
    *(uint32_t*)0x7fff001fee04 = t595;

    // 0x180afea17: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t596;
    *(uint8_t*)0x7fff001fee16 = t597;
    *(uint8_t*)0x7fff001fee15 = t598;
    *(uint8_t*)0x7fff001fee14 = t599;
    *(uint8_t*)0x7fff001fee13 = t600;
    *(uint8_t*)0x7fff001fee12 = t601;
    *(uint8_t*)0x7fff001fee11 = t602;
    *(uint64_t*)0x7fff001fee10 = v5318;

    // 0x180afea44: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5367;

    // 0x180afea4f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5316;

    // 0x180afea7b: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t596;
    *(uint8_t*)0x7fff001fee46 = t597;
    *(uint8_t*)0x7fff001fee45 = t598;
    *(uint8_t*)0x7fff001fee44 = t599;
    *(uint8_t*)0x7fff001fee43 = t600;
    *(uint8_t*)0x7fff001fee42 = t601;
    *(uint8_t*)0x7fff001fee41 = t602;
    *(uint64_t*)0x7fff001fee40 = v5318;

    // 0x180afea7f: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t603;
    *(uint8_t*)0x7fff001fee7e = t604;
    *(uint8_t*)0x7fff001fee7d = t605;
    *(uint8_t*)0x7fff001fee7c = t606;
    *(uint8_t*)0x7fff001fee7b = t607;
    *(uint8_t*)0x7fff001fee7a = t608;
    *(uint8_t*)0x7fff001fee79 = t609;
    *(uint64_t*)0x7fff001fee78 = v5438;

    // 0x180afead0: mov qword ptr [r13 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t610;
    *(uint8_t*)0x7fff001feebe = t611;
    *(uint8_t*)0x7fff001feebd = t612;
    *(uint8_t*)0x7fff001feebc = t613;
    *(uint8_t*)0x7fff001feebb = t614;
    *(uint8_t*)0x7fff001feeba = t615;
    *(uint8_t*)0x7fff001feeb9 = t616;
    *(uint64_t*)0x7fff001feeb8 = v5554;

    // 0x180afeaec: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t617;
    *(uint8_t*)0x7fff001feec6 = t618;
    *(uint8_t*)0x7fff001feec5 = t619;
    *(uint8_t*)0x7fff001feec4 = t620;
    *(uint8_t*)0x7fff001feec3 = t621;
    *(uint8_t*)0x7fff001feec2 = t622;
    *(uint8_t*)0x7fff001feec1 = t623;
    *(uint64_t*)0x7fff001feec0 = v5589;

    // 0x180afeb42: mov qword ptr [r13 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t624;
    *(uint8_t*)0x7fff001feee6 = t625;
    *(uint8_t*)0x7fff001feee5 = t626;
    *(uint8_t*)0x7fff001feee4 = t627;
    *(uint8_t*)0x7fff001feee3 = t628;
    *(uint8_t*)0x7fff001feee2 = t629;
    *(uint8_t*)0x7fff001feee1 = t630;
    *(uint64_t*)0x7fff001feee0 = v5676;

    // 0x180afeb61: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t631;
    *(uint8_t*)0x7fff001feefe = t632;
    *(uint8_t*)0x7fff001feefd = t633;
    *(uint8_t*)0x7fff001feefc = t634;
    *(uint8_t*)0x7fff001feefb = t635;
    *(uint8_t*)0x7fff001feefa = t636;
    *(uint8_t*)0x7fff001feef9 = t637;
    *(uint64_t*)0x7fff001feef8 = v5711;

    // 0x180afeba3: mov qword ptr [r13 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t638;
    *(uint8_t*)0x7fff001fef0e = t639;
    *(uint8_t*)0x7fff001fef0d = t640;
    *(uint8_t*)0x7fff001fef0c = t641;
    *(uint8_t*)0x7fff001fef0b = t642;
    *(uint8_t*)0x7fff001fef0a = t643;
    *(uint8_t*)0x7fff001fef09 = t644;
    *(uint64_t*)0x7fff001fef08 = v5780;

    // 0x180afec32: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5755;

    // 0x180afec4a: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5979;

    // 0x180afecae: mov qword ptr [r13 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t645;
    *(uint8_t*)0x7fff001fef66 = t646;
    *(uint8_t*)0x7fff001fef65 = t647;
    *(uint8_t*)0x7fff001fef64 = t648;
    *(uint8_t*)0x7fff001fef63 = t649;
    *(uint8_t*)0x7fff001fef62 = t650;
    *(uint8_t*)0x7fff001fef61 = t651;
    *(uint64_t*)0x7fff001fef60 = v6090;

    // 0x180afed04: mov qword ptr [r13 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t652;
    *(uint8_t*)0x7fff001fef7e = t653;
    *(uint8_t*)0x7fff001fef7d = t654;
    *(uint8_t*)0x7fff001fef7c = t655;
    *(uint8_t*)0x7fff001fef7b = t656;
    *(uint8_t*)0x7fff001fef7a = t657;
    *(uint8_t*)0x7fff001fef79 = t658;
    *(uint64_t*)0x7fff001fef78 = v6175;

    // 0x180afed65: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180afed68: adc eax, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x180afedc1: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6403;

    // 0x180afee5b: and eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t660;

    // 0x180afee62: mov ecx, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t595;

    // 0x180afee76: mov eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t570;

    // 0x180afee83: and edx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t661;

    // 0x180afeeb6: mov qword ptr [r13 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t662;
    *(uint8_t*)0x7fff001fefbe = t663;
    *(uint8_t*)0x7fff001fefbd = t664;
    *(uint8_t*)0x7fff001fefbc = t665;
    *(uint8_t*)0x7fff001fefbb = t666;
    *(uint8_t*)0x7fff001fefba = t667;
    *(uint8_t*)0x7fff001fefb9 = t668;
    *(uint64_t*)0x7fff001fefb8 = v6492;

    // 0x180afeebd: mov qword ptr [r13 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v6665;

    // 0x180afeec4: mov qword ptr [r13 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v6675;

    // 0x180afef46: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6839;

    // 0x180afef65: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t669;
    *(uint8_t*)0x7fff001fefe6 = t670;
    *(uint8_t*)0x7fff001fefe5 = t671;
    *(uint8_t*)0x7fff001fefe4 = t672;
    *(uint8_t*)0x7fff001fefe3 = t673;
    *(uint8_t*)0x7fff001fefe2 = t674;
    *(uint8_t*)0x7fff001fefe1 = t675;
    *(uint64_t*)0x7fff001fefe0 = v6870;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v7038;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t676;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed77 = v2075;
    *(uint8_t*)0x7fff001fed76 = v2076;
    *(uint8_t*)0x7fff001fed75 = v2077;
    *(uint8_t*)0x7fff001fed74 = v2078;
    *(uint8_t*)0x7fff001fed73 = v2079;
    *(uint8_t*)0x7fff001fed72 = v2080;
    *(uint8_t*)0x7fff001fed71 = v2081;
    *(uint8_t*)0x7fff001fed6f = v5449;
    *(uint8_t*)0x7fff001fed6e = v5450;
    *(uint8_t*)0x7fff001fed6d = v5451;
    *(uint8_t*)0x7fff001fed6c = v5452;
    *(uint8_t*)0x7fff001fed6b = v5453;
    *(uint8_t*)0x7fff001fed6a = v5454;
    *(uint8_t*)0x7fff001fed69 = v5455;
    *(uint128_t*)0x7fff001fed68 = v7071;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint128_t*)0x7fff001fed78 = 0x2;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t677;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feda7 = v5460;
    *(uint8_t*)0x7fff001feda6 = v5461;
    *(uint8_t*)0x7fff001feda5 = v5462;
    *(uint8_t*)0x7fff001feda4 = v5463;
    *(uint8_t*)0x7fff001feda3 = v5464;
    *(uint8_t*)0x7fff001feda2 = v5465;
    *(uint8_t*)0x7fff001feda1 = v5466;
    *(uint8_t*)0x7fff001fed9f = v2146;
    *(uint8_t*)0x7fff001fed9e = v2147;
    *(uint8_t*)0x7fff001fed9d = v2148;
    *(uint8_t*)0x7fff001fed9c = v2149;
    *(uint8_t*)0x7fff001fed9b = v2150;
    *(uint8_t*)0x7fff001fed9a = v2151;
    *(uint8_t*)0x7fff001fed99 = v2152;
    *(uint128_t*)0x7fff001fed98 = v7186;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint128_t*)0x7fff001fedb8 = 0x17fffb669;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t678;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = v5563;
    *(uint8_t*)0x7fff001fede6 = v5564;
    *(uint8_t*)0x7fff001fede5 = v5565;
    *(uint8_t*)0x7fff001fede4 = v5566;
    *(uint8_t*)0x7fff001fede3 = v5567;
    *(uint8_t*)0x7fff001fede2 = v5568;
    *(uint8_t*)0x7fff001fede1 = v5569;
    *(uint8_t*)0x7fff001feddf = v2275;
    *(uint8_t*)0x7fff001fedde = v2276;
    *(uint8_t*)0x7fff001feddd = v2277;
    *(uint8_t*)0x7fff001feddc = v2278;
    *(uint8_t*)0x7fff001feddb = v2279;
    *(uint8_t*)0x7fff001fedda = v2280;
    *(uint8_t*)0x7fff001fedd9 = v2281;
    *(uint128_t*)0x7fff001fedd8 = v7339;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t679;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = v2316;
    *(uint8_t*)0x7fff001fedf6 = v2317;
    *(uint8_t*)0x7fff001fedf5 = v2318;
    *(uint8_t*)0x7fff001fedf4 = v2319;
    *(uint8_t*)0x7fff001fedf3 = v2320;
    *(uint8_t*)0x7fff001fedf2 = v2321;
    *(uint8_t*)0x7fff001fedf1 = v2322;
    *(uint8_t*)0x7fff001fedef = v5598;
    *(uint8_t*)0x7fff001fedee = v5599;
    *(uint8_t*)0x7fff001feded = v5600;
    *(uint8_t*)0x7fff001fedec = v5601;
    *(uint8_t*)0x7fff001fedeb = v5602;
    *(uint8_t*)0x7fff001fedea = v5603;
    *(uint8_t*)0x7fff001fede9 = v5604;
    *(uint128_t*)0x7fff001fede8 = v7378;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t680;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2365;
    *(uint8_t*)0x7fff001fee16 = v2366;
    *(uint8_t*)0x7fff001fee15 = v2367;
    *(uint8_t*)0x7fff001fee14 = v2368;
    *(uint8_t*)0x7fff001fee13 = v2369;
    *(uint8_t*)0x7fff001fee12 = v2370;
    *(uint8_t*)0x7fff001fee11 = v2371;
    *(uint8_t*)0x7fff001fee0f = v5685;
    *(uint8_t*)0x7fff001fee0e = v5686;
    *(uint8_t*)0x7fff001fee0d = v5687;
    *(uint8_t*)0x7fff001fee0c = v5688;
    *(uint8_t*)0x7fff001fee0b = v5689;
    *(uint8_t*)0x7fff001fee0a = v5690;
    *(uint8_t*)0x7fff001fee09 = v5691;
    *(uint128_t*)0x7fff001fee08 = v7455;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t681;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = v5720;
    *(uint8_t*)0x7fff001fee26 = v5721;
    *(uint8_t*)0x7fff001fee25 = v5722;
    *(uint8_t*)0x7fff001fee24 = v5723;
    *(uint8_t*)0x7fff001fee23 = v5724;
    *(uint8_t*)0x7fff001fee22 = v5725;
    *(uint8_t*)0x7fff001fee21 = v5726;
    *(uint8_t*)0x7fff001fee1f = v2357;
    *(uint8_t*)0x7fff001fee1e = v2358;
    *(uint8_t*)0x7fff001fee1d = v2359;
    *(uint8_t*)0x7fff001fee1c = v2360;
    *(uint8_t*)0x7fff001fee1b = v2361;
    *(uint8_t*)0x7fff001fee1a = v2362;
    *(uint8_t*)0x7fff001fee19 = v2363;
    *(uint128_t*)0x7fff001fee18 = v7494;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t682;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v5785;
    *(uint8_t*)0x7fff001fee36 = v5786;
    *(uint8_t*)0x7fff001fee35 = v5787;
    *(uint8_t*)0x7fff001fee34 = v5788;
    *(uint8_t*)0x7fff001fee33 = v5789;
    *(uint8_t*)0x7fff001fee32 = v5790;
    *(uint8_t*)0x7fff001fee31 = v5791;
    *(uint8_t*)0x7fff001fee2f = v2401;
    *(uint8_t*)0x7fff001fee2e = v2402;
    *(uint8_t*)0x7fff001fee2d = v2403;
    *(uint8_t*)0x7fff001fee2c = v2404;
    *(uint8_t*)0x7fff001fee2b = v2405;
    *(uint8_t*)0x7fff001fee2a = v2406;
    *(uint8_t*)0x7fff001fee29 = v2407;
    *(uint128_t*)0x7fff001fee28 = v7533;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t683;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = v5988;
    *(uint8_t*)0x7fff001fee66 = v5989;
    *(uint8_t*)0x7fff001fee65 = v5990;
    *(uint8_t*)0x7fff001fee64 = v5991;
    *(uint8_t*)0x7fff001fee63 = v5992;
    *(uint8_t*)0x7fff001fee62 = v5993;
    *(uint8_t*)0x7fff001fee61 = v5994;
    *(uint8_t*)0x7fff001fee5f = v2464;
    *(uint8_t*)0x7fff001fee5e = v2465;
    *(uint8_t*)0x7fff001fee5d = v2466;
    *(uint8_t*)0x7fff001fee5c = v2467;
    *(uint8_t*)0x7fff001fee5b = v2468;
    *(uint8_t*)0x7fff001fee5a = v2469;
    *(uint8_t*)0x7fff001fee59 = v2470;
    *(uint128_t*)0x7fff001fee58 = v7648;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t684;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v2543;
    *(uint8_t*)0x7fff001fee96 = v2544;
    *(uint8_t*)0x7fff001fee95 = v2545;
    *(uint8_t*)0x7fff001fee94 = v2546;
    *(uint8_t*)0x7fff001fee93 = v2547;
    *(uint8_t*)0x7fff001fee92 = v2548;
    *(uint8_t*)0x7fff001fee91 = v2549;
    *(uint8_t*)0x7fff001fee8f = v6099;
    *(uint8_t*)0x7fff001fee8e = v6100;
    *(uint8_t*)0x7fff001fee8d = v6101;
    *(uint8_t*)0x7fff001fee8c = v6102;
    *(uint8_t*)0x7fff001fee8b = v6103;
    *(uint8_t*)0x7fff001fee8a = v6104;
    *(uint8_t*)0x7fff001fee89 = v6105;
    *(uint128_t*)0x7fff001fee88 = v7763;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t685;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = v6184;
    *(uint8_t*)0x7fff001feea6 = v6185;
    *(uint8_t*)0x7fff001feea5 = v6186;
    *(uint8_t*)0x7fff001feea4 = v6187;
    *(uint8_t*)0x7fff001feea3 = v6188;
    *(uint8_t*)0x7fff001feea2 = v6189;
    *(uint8_t*)0x7fff001feea1 = v6190;
    *(uint8_t*)0x7fff001feea0 = v6191;
    *(uint8_t*)0x7fff001fee9f = v2535;
    *(uint8_t*)0x7fff001fee9e = v2536;
    *(uint8_t*)0x7fff001fee9d = v2537;
    *(uint8_t*)0x7fff001fee9c = v2538;
    *(uint8_t*)0x7fff001fee9b = v2539;
    *(uint8_t*)0x7fff001fee9a = v2540;
    *(uint8_t*)0x7fff001fee99 = v2541;
    *(uint128_t*)0x7fff001fee98 = v7802;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t686;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v6684;
    *(uint8_t*)0x7fff001feee6 = v6685;
    *(uint8_t*)0x7fff001feee5 = v6686;
    *(uint8_t*)0x7fff001feee4 = v6687;
    *(uint8_t*)0x7fff001feee3 = v6688;
    *(uint8_t*)0x7fff001feee2 = v6689;
    *(uint8_t*)0x7fff001feee1 = v6690;
    *(uint8_t*)0x7fff001feedf = v6412;
    *(uint8_t*)0x7fff001feede = v6413;
    *(uint8_t*)0x7fff001feedd = v6414;
    *(uint8_t*)0x7fff001feedc = v6415;
    *(uint8_t*)0x7fff001feedb = v6416;
    *(uint8_t*)0x7fff001feeda = v6417;
    *(uint8_t*)0x7fff001feed9 = v6418;
    *(uint128_t*)0x7fff001feed8 = v7955;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feef8 = 0xffffffffffffff280000000000000000;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18167b000: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fed6f = t687;
    *(uint8_t*)0x7fff001fed6e = t688;
    *(uint8_t*)0x7fff001fed6d = t689;
    *(uint8_t*)0x7fff001fed6c = t690;
    *(uint8_t*)0x7fff001fed6b = t691;
    *(uint8_t*)0x7fff001fed6a = t692;
    *(uint8_t*)0x7fff001fed69 = t693;
    *(uint64_t*)0x7fff001fed68 = v8093;

    // 0x18167b011: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef07 = t694;
    *(uint8_t*)0x7fff001fef06 = t695;
    *(uint8_t*)0x7fff001fef05 = t696;
    *(uint8_t*)0x7fff001fef04 = t697;
    *(uint8_t*)0x7fff001fef03 = t698;
    *(uint8_t*)0x7fff001fef02 = t699;
    *(uint8_t*)0x7fff001fef01 = t700;
    *(uint64_t*)0x7fff001fef00 = v8114;

    // 0x18073ff83: push rbp
    *(uint8_t*)0x7fff001fed57 = t701;
    *(uint8_t*)0x7fff001fed56 = t702;
    *(uint8_t*)0x7fff001fed55 = t703;
    *(uint8_t*)0x7fff001fed54 = t704;
    *(uint8_t*)0x7fff001fed53 = t705;
    *(uint8_t*)0x7fff001fed52 = t706;
    *(uint8_t*)0x7fff001fed51 = t707;
    *(uint64_t*)0x7fff001fed50 = v7034;

    // 0x18073ff96: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v8175;

    // 0x18073ffa2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fed1f = t708;
    *(uint8_t*)0x7fff001fed1e = t709;
    *(uint8_t*)0x7fff001fed1d = t710;
    *(uint8_t*)0x7fff001fed1c = t711;
    *(uint8_t*)0x7fff001fed1b = t712;
    *(uint8_t*)0x7fff001fed1a = t713;
    *(uint8_t*)0x7fff001fed19 = t714;
    *(uint64_t*)0x7fff001fed18 = v8188;

    // 0x18073ffae: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fed2f = t715;
    *(uint8_t*)0x7fff001fed2e = t716;
    *(uint8_t*)0x7fff001fed2d = t717;
    *(uint8_t*)0x7fff001fed2c = t718;
    *(uint8_t*)0x7fff001fed2b = t719;
    *(uint8_t*)0x7fff001fed2a = t720;
    *(uint8_t*)0x7fff001fed29 = t721;
    *(uint64_t*)0x7fff001fed28 = v8201;

    // 0x18073ffc3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t722;

    // 0x18073ffd6: cmp rdi, rcx
    *(bytes<0>*)<sym> = t723;

    // 0x18073ffd9: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xed;
    *(uint64_t*)0x7fff001fed10 = v8070;

    // 0x18074005d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fecef = 0xfb;
    *(uint8_t*)0x7fff001fecee = 0xb5;
    *(uint8_t*)0x7fff001feced = 0xb9;
    *(uint8_t*)0x7fff001fecec = 0x31;
    *(uint8_t*)0x7fff001feceb = 0xd0;
    *(uint8_t*)0x7fff001fecea = 0x16;
    *(uint8_t*)0x7fff001fece9 = 0x8c;
    *(uint64_t*)0x7fff001fece8 = v8278;

    // 0x1807400e5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1842ba6b29a7a120;

    // 0x1807400f5: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8568;

    // 0x1807401a5: mov ebx, esi
    *(bytes<0>*)<sym> = t724;

    // 0x1807401f1: cmp r15, rcx
    *(bytes<0>*)<sym> = t725;

    // 0x1807401fe: movzx ecx, r8b
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x180740202: and r11d, ecx
    *(bytes<0>*)<sym> = t728;

    // 0x180740205: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fed37 = t729;
    *(uint8_t*)0x7fff001fed36 = t730;
    *(uint8_t*)0x7fff001fed35 = t731;
    *(uint8_t*)0x7fff001fed34 = t732;
    *(uint8_t*)0x7fff001fed33 = t733;
    *(uint8_t*)0x7fff001fed32 = t734;
    *(uint8_t*)0x7fff001fed31 = t735;
    *(uint64_t*)0x7fff001fed30 = v8878;

    // 0x180740209: movzx ecx, bl
    *(bytes<0>*)<sym> = t736;
    *(bytes<0>*)<sym> = t737;

    // 0x18074020c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fed07 = t738;
    *(uint8_t*)0x7fff001fed06 = t739;
    *(uint8_t*)0x7fff001fed05 = t740;
    *(uint8_t*)0x7fff001fed04 = t741;
    *(uint8_t*)0x7fff001fed03 = t742;
    *(uint8_t*)0x7fff001fed02 = t743;
    *(uint8_t*)0x7fff001fed01 = t744;
    *(uint64_t*)0x7fff001fed00 = v8898;

    // 0x180740216: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fecf7 = t745;
    *(uint8_t*)0x7fff001fecf6 = t746;
    *(uint8_t*)0x7fff001fecf5 = t747;
    *(uint8_t*)0x7fff001fecf4 = t748;
    *(uint8_t*)0x7fff001fecf3 = t749;
    *(uint8_t*)0x7fff001fecf2 = t750;
    *(uint8_t*)0x7fff001fecf1 = t751;
    *(uint64_t*)0x7fff001fecf0 = v8913;

    // 0x18074025e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8976;

    // 0x180740277: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v8997;

    // 0x18074028f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fecff = t752;
    *(uint8_t*)0x7fff001fecfe = t753;
    *(uint8_t*)0x7fff001fecfd = t754;
    *(uint8_t*)0x7fff001fecfc = t755;
    *(uint8_t*)0x7fff001fecfb = t756;
    *(uint8_t*)0x7fff001fecfa = t757;
    *(uint8_t*)0x7fff001fecf9 = t758;
    *(uint64_t*)0x7fff001fecf8 = v9038;

    // 0x180740297: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fed47 = t759;
    *(uint8_t*)0x7fff001fed46 = t760;
    *(uint8_t*)0x7fff001fed45 = t761;
    *(uint8_t*)0x7fff001fed44 = t762;
    *(uint8_t*)0x7fff001fed43 = t763;
    *(uint8_t*)0x7fff001fed42 = t764;
    *(uint8_t*)0x7fff001fed41 = t765;
    *(uint64_t*)0x7fff001fed40 = v9051;

    // 0x18074029f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fecbf = t766;
    *(uint8_t*)0x7fff001fecbe = t767;
    *(uint8_t*)0x7fff001fecbd = t768;
    *(uint8_t*)0x7fff001fecbc = t769;
    *(uint8_t*)0x7fff001fecbb = t770;
    *(uint8_t*)0x7fff001fecba = t771;
    *(uint8_t*)0x7fff001fecb9 = t772;
    *(uint64_t*)0x7fff001fecb8 = v9064;

    // 0x1807402aa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fec9f = t773;
    *(uint8_t*)0x7fff001fec9e = t774;
    *(uint8_t*)0x7fff001fec9d = t775;
    *(uint8_t*)0x7fff001fec9c = t776;
    *(uint8_t*)0x7fff001fec9b = t777;
    *(uint8_t*)0x7fff001fec9a = t778;
    *(uint8_t*)0x7fff001fec99 = t779;
    *(uint64_t*)0x7fff001fec98 = v9077;

    // 0x1807402bf: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001feca7 = t780;
    *(uint8_t*)0x7fff001feca6 = t781;
    *(uint8_t*)0x7fff001feca5 = t782;
    *(uint8_t*)0x7fff001feca4 = t783;
    *(uint8_t*)0x7fff001feca3 = t784;
    *(uint8_t*)0x7fff001feca2 = t785;
    *(uint8_t*)0x7fff001feca1 = t786;
    *(uint64_t*)0x7fff001feca0 = v9092;

    // 0x1807402cd: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fecaf = t787;
    *(uint8_t*)0x7fff001fecae = t788;
    *(uint8_t*)0x7fff001fecad = t789;
    *(uint8_t*)0x7fff001fecac = t790;
    *(uint8_t*)0x7fff001fecab = t791;
    *(uint8_t*)0x7fff001fecaa = t792;
    *(uint8_t*)0x7fff001feca9 = t793;
    *(uint64_t*)0x7fff001feca8 = v9105;

    // 0x1807402e2: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fecb7 = t794;
    *(uint8_t*)0x7fff001fecb6 = t795;
    *(uint8_t*)0x7fff001fecb5 = t796;
    *(uint8_t*)0x7fff001fecb4 = t797;
    *(uint8_t*)0x7fff001fecb3 = t798;
    *(uint8_t*)0x7fff001fecb2 = t799;
    *(uint8_t*)0x7fff001fecb1 = t800;
    *(uint64_t*)0x7fff001fecb0 = v9120;

    // 0x1807402f0: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fed0f = t801;
    *(uint8_t*)0x7fff001fed0e = t802;
    *(uint8_t*)0x7fff001fed0d = t803;
    *(uint8_t*)0x7fff001fed0c = t804;
    *(uint8_t*)0x7fff001fed0b = t805;
    *(uint8_t*)0x7fff001fed0a = t806;
    *(uint8_t*)0x7fff001fed09 = t807;
    *(uint64_t*)0x7fff001fed08 = v9133;

    // 0x1807402ff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9148;

    // 0x180740339: mov qword ptr [r11 + rbx], r14
    *(uint8_t*)0x7fff001fefff = t780;
    *(uint8_t*)0x7fff001feffe = t781;
    *(uint8_t*)0x7fff001feffd = t782;
    *(uint8_t*)0x7fff001feffc = t783;
    *(uint8_t*)0x7fff001feffb = t784;
    *(uint8_t*)0x7fff001feffa = t785;
    *(uint8_t*)0x7fff001feff9 = t786;
    *(uint64_t*)0x7fff001feff8 = v9092;

    // 0x18074035e: mov qword ptr [r11 + rbx], r13
    *(uint8_t*)0x7fff001feff7 = t787;
    *(uint8_t*)0x7fff001feff6 = t788;
    *(uint8_t*)0x7fff001feff5 = t789;
    *(uint8_t*)0x7fff001feff4 = t790;
    *(uint8_t*)0x7fff001feff3 = t791;
    *(uint8_t*)0x7fff001feff2 = t792;
    *(uint8_t*)0x7fff001feff1 = t793;
    *(uint64_t*)0x7fff001feff0 = v9105;

    // 0x180740383: mov qword ptr [r11 + rbx], r8
    *(uint8_t*)0x7fff001fefef = t808;
    *(uint8_t*)0x7fff001fefee = t809;
    *(uint8_t*)0x7fff001fefed = t810;
    *(uint8_t*)0x7fff001fefec = t811;
    *(uint8_t*)0x7fff001fefeb = t812;
    *(uint8_t*)0x7fff001fefea = t813;
    *(uint8_t*)0x7fff001fefe9 = t814;
    *(uint64_t*)0x7fff001fefe8 = v9146;

    // 0x1807403ac: mov qword ptr [r8 + rbx], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9332;

    // 0x1807403d5: mov qword ptr [r8 + rbx], rdi
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v9376;

    // 0x1807403fe: mov qword ptr [r8 + rbx], r11
    *(uint8_t*)0x7fff001fefd7 = t822;
    *(uint8_t*)0x7fff001fefd6 = t823;
    *(uint8_t*)0x7fff001fefd5 = t824;
    *(uint8_t*)0x7fff001fefd4 = t825;
    *(uint8_t*)0x7fff001fefd3 = t826;
    *(uint8_t*)0x7fff001fefd2 = t827;
    *(uint8_t*)0x7fff001fefd1 = t828;
    *(uint64_t*)0x7fff001fefd0 = v9420;

    // 0x18074046c: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001feccf = t829;
    *(uint8_t*)0x7fff001fecce = t830;
    *(uint8_t*)0x7fff001feccd = t831;
    *(uint8_t*)0x7fff001feccc = t832;
    *(uint8_t*)0x7fff001feccb = t833;
    *(uint8_t*)0x7fff001fecca = t834;
    *(uint8_t*)0x7fff001fecc9 = t835;
    *(uint64_t*)0x7fff001fecc8 = v9531;

    // 0x180740477: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001fecc7 = t836;
    *(uint8_t*)0x7fff001fecc6 = t837;
    *(uint8_t*)0x7fff001fecc5 = t838;
    *(uint8_t*)0x7fff001fecc4 = t839;
    *(uint8_t*)0x7fff001fecc3 = t840;
    *(uint8_t*)0x7fff001fecc2 = t841;
    *(uint8_t*)0x7fff001fecc1 = t842;
    *(uint64_t*)0x7fff001fecc0 = v9546;

    // 0x180740510: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fecd7 = t843;
    *(uint8_t*)0x7fff001fecd6 = t844;
    *(uint8_t*)0x7fff001fecd5 = t845;
    *(uint8_t*)0x7fff001fecd4 = t846;
    *(uint8_t*)0x7fff001fecd3 = t847;
    *(uint8_t*)0x7fff001fecd2 = t848;
    *(uint8_t*)0x7fff001fecd1 = t849;
    *(uint64_t*)0x7fff001fecd0 = v9725;

    // 0x18074053a: mov ebx, r12d
    *(bytes<0>*)<sym> = t850;

    // 0x180740548: movzx r11d, bl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x18074054c: and r11d, 1
    *(bytes<0>*)<sym> = t853;

    // 0x180740553: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fed4f = t854;
    *(uint8_t*)0x7fff001fed4e = t855;
    *(uint8_t*)0x7fff001fed4d = t856;
    *(uint8_t*)0x7fff001fed4c = t857;
    *(uint8_t*)0x7fff001fed4b = t858;
    *(uint8_t*)0x7fff001fed4a = t859;
    *(uint8_t*)0x7fff001fed49 = t860;
    *(uint64_t*)0x7fff001fed48 = v9825;

    // 0x18074055e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fed47 = t861;
    *(uint8_t*)0x7fff001fed46 = t862;
    *(uint8_t*)0x7fff001fed45 = t863;
    *(uint8_t*)0x7fff001fed44 = t864;
    *(uint8_t*)0x7fff001fed43 = t865;
    *(uint8_t*)0x7fff001fed42 = t866;
    *(uint8_t*)0x7fff001fed41 = t867;
    *(uint64_t*)0x7fff001fed40 = v9847;

    // 0x18074056d: cmp rcx, rdi
    *(bytes<0>*)<sym> = v9784;

    // 0x180740573: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1807405c3: mov edi, r15d
    *(bytes<0>*)<sym> = t868;

    // 0x1807405c6: and edi, ecx
    *(bytes<0>*)<sym> = t869;

    // 0x1807405cd: mov edx, r15d
    *(bytes<0>*)<sym> = t868;

    // 0x1807405d0: and edx, eax
    *(bytes<0>*)<sym> = t870;

    // 0x1807405d2: add edx, edx
    *(bytes<0>*)<sym> = t871;

    // 0x1807405d4: add eax, r15d
    *(bytes<0>*)<sym> = t872;

    // 0x1807405d7: and eax, ecx
    *(bytes<0>*)<sym> = t873;

    // 0x1807405d9: neg edx
    *(bytes<0>*)<sym> = t874;

    // 0x1807405db: lea r9d, [r15 + rdx]
    *(bytes<0>*)<sym> = t875;

    // 0x1807405df: add r9d, 0x1e3bcc
    *(bytes<0>*)<sym> = t876;

    // 0x1807405e6: and r9d, ecx
    *(bytes<0>*)<sym> = t877;

    // 0x1807405f0: mov r11d, r10d
    *(bytes<0>*)<sym> = t878;

    // 0x1807405f3: and r11d, ecx
    *(bytes<0>*)<sym> = t879;

    // 0x1807405fd: and edx, 0x143514
    *(bytes<0>*)<sym> = t880;

    // 0x180740605: cmp r9d, eax
    *(bytes<0>*)<sym> = t881;

    // 0x18074061b: mov qword ptr [rbx + r12], rcx
    *(uint8_t*)0x7fff001fefcf = t882;
    *(uint8_t*)0x7fff001fefce = t883;
    *(uint8_t*)0x7fff001fefcd = t884;
    *(uint8_t*)0x7fff001fefcc = t885;
    *(uint8_t*)0x7fff001fefcb = t886;
    *(uint8_t*)0x7fff001fefca = t887;
    *(uint8_t*)0x7fff001fefc9 = t888;
    *(uint64_t*)0x7fff001fefc8 = v10127;

    // 0x18074061f: cmp eax, edi
    *(bytes<0>*)<sym> = t889;

    // 0x180740621: adc r10d, 0xa1a8a
    *(bytes<0>*)<sym> = t890;

    // 0x180740636: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001fefc7 = t891;
    *(uint8_t*)0x7fff001fefc6 = t892;
    *(uint8_t*)0x7fff001fefc5 = t893;
    *(uint8_t*)0x7fff001fefc4 = t894;
    *(uint8_t*)0x7fff001fefc3 = t895;
    *(uint8_t*)0x7fff001fefc2 = t896;
    *(uint8_t*)0x7fff001fefc1 = t897;
    *(uint64_t*)0x7fff001fefc0 = v10161;

    // 0x18074063d: sub eax, edx
    *(bytes<0>*)<sym> = t898;

    // 0x18074063f: sub eax, esi
    *(bytes<0>*)<sym> = t899;

    // 0x18074064f: and edi, eax
    *(bytes<0>*)<sym> = t900;

    // 0x180740651: and r10d, eax
    *(bytes<0>*)<sym> = t901;

    // 0x180740662: and eax, 0xce470
    *(bytes<0>*)<sym> = t902;

    // 0x180740669: cmp edi, r10d
    *(bytes<0>*)<sym> = t903;

    // 0x18074066f: or edx, esi
    *(bytes<0>*)<sym> = t904;

    // 0x180740671: neg edx
    *(bytes<0>*)<sym> = t905;

    // 0x180740675: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t906;

    // 0x18074067f: and edi, esi
    *(bytes<0>*)<sym> = t907;

    // 0x180740681: or edi, ecx
    *(bytes<0>*)<sym> = t908;

    // 0x180740683: or edi, eax
    *(bytes<0>*)<sym> = t909;

    // 0x180740685: cmp r10d, r11d
    *(bytes<0>*)<sym> = t910;

    // 0x180740690: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fed6f = t911;
    *(uint8_t*)0x7fff001fed6e = t912;
    *(uint8_t*)0x7fff001fed6d = t913;
    *(uint8_t*)0x7fff001fed6c = t914;
    *(uint8_t*)0x7fff001fed6b = t915;
    *(uint8_t*)0x7fff001fed6a = t916;
    *(uint8_t*)0x7fff001fed69 = t917;
    *(uint64_t*)0x7fff001fed68 = v10340;

    // 0x180740698: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fed77 = t918;
    *(uint8_t*)0x7fff001fed76 = t919;
    *(uint8_t*)0x7fff001fed75 = t920;
    *(uint8_t*)0x7fff001fed74 = t921;
    *(uint8_t*)0x7fff001fed73 = t922;
    *(uint8_t*)0x7fff001fed72 = t923;
    *(uint8_t*)0x7fff001fed71 = t924;
    *(uint64_t*)0x7fff001fed70 = v10353;

    // 0x18074069d: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001feda7 = t925;
    *(uint8_t*)0x7fff001feda6 = t926;
    *(uint8_t*)0x7fff001feda5 = t927;
    *(uint8_t*)0x7fff001feda4 = t928;
    *(uint8_t*)0x7fff001feda3 = t929;
    *(uint8_t*)0x7fff001feda2 = t930;
    *(uint8_t*)0x7fff001feda1 = t931;
    *(uint64_t*)0x7fff001feda0 = v9984;

    // 0x1807406a2: adc ebx, 0
    *(bytes<0>*)<sym> = t932;

    // 0x1807406a5: sub ebx, edi
    *(bytes<0>*)<sym> = t933;

    // 0x1807406b4: add ebx, 0x67238
    *(bytes<0>*)<sym> = t934;

    // 0x180740707: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001fede7 = t935;
    *(uint8_t*)0x7fff001fede6 = t936;
    *(uint8_t*)0x7fff001fede5 = t937;
    *(uint8_t*)0x7fff001fede4 = t938;
    *(uint8_t*)0x7fff001fede3 = t939;
    *(uint8_t*)0x7fff001fede2 = t940;
    *(uint8_t*)0x7fff001fede1 = t941;
    *(uint64_t*)0x7fff001fede0 = v10498;

    // 0x180740760: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001fedef = t942;
    *(uint8_t*)0x7fff001fedee = t943;
    *(uint8_t*)0x7fff001feded = t944;
    *(uint8_t*)0x7fff001fedec = t945;
    *(uint8_t*)0x7fff001fedeb = t946;
    *(uint8_t*)0x7fff001fedea = t947;
    *(uint8_t*)0x7fff001fede9 = t948;
    *(uint64_t*)0x7fff001fede8 = v10610;

    // 0x180740768: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001fee0f = t949;
    *(uint8_t*)0x7fff001fee0e = t950;
    *(uint8_t*)0x7fff001fee0d = t951;
    *(uint8_t*)0x7fff001fee0c = t952;
    *(uint8_t*)0x7fff001fee0b = t953;
    *(uint8_t*)0x7fff001fee0a = t954;
    *(uint8_t*)0x7fff001fee09 = t955;
    *(uint64_t*)0x7fff001fee08 = v10560;

    // 0x180740770: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001fee27 = t956;
    *(uint8_t*)0x7fff001fee26 = t957;
    *(uint8_t*)0x7fff001fee25 = t958;
    *(uint8_t*)0x7fff001fee24 = t959;
    *(uint8_t*)0x7fff001fee23 = t960;
    *(uint8_t*)0x7fff001fee22 = t961;
    *(uint8_t*)0x7fff001fee21 = t962;
    *(uint64_t*)0x7fff001fee20 = v10470;

    // 0x180740790: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fee67 = t963;
    *(uint8_t*)0x7fff001fee66 = t964;
    *(uint8_t*)0x7fff001fee65 = t965;
    *(uint8_t*)0x7fff001fee64 = t966;
    *(uint8_t*)0x7fff001fee63 = t967;
    *(uint8_t*)0x7fff001fee62 = t968;
    *(uint8_t*)0x7fff001fee61 = t969;
    *(uint64_t*)0x7fff001fee60 = v10661;

    // 0x18074079f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v10680;

    // 0x1807407cf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fef07 = t970;
    *(uint8_t*)0x7fff001fef06 = t971;
    *(uint8_t*)0x7fff001fef05 = t972;
    *(uint8_t*)0x7fff001fef04 = t973;
    *(uint8_t*)0x7fff001fef03 = t974;
    *(uint8_t*)0x7fff001fef02 = t975;
    *(uint8_t*)0x7fff001fef01 = t976;
    *(uint64_t*)0x7fff001fef00 = v10733;

    // 0x1803a1cec: call 0x180390039
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0x3a;
    *(uint8_t*)0x7fff001fed61 = 0x1c;
    *(uint64_t*)0x7fff001fed60 = 0x1803a1cf1;

    // 0x1803a1cf9: call 0x180185a90
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x80;
    *(uint8_t*)0x7fff001fef22 = 0x3a;
    *(uint8_t*)0x7fff001fef21 = 0x1c;
    *(uint64_t*)0x7fff001fef20 = 0x1803a1cfe;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef1f = t977;
    *(uint8_t*)0x7fff001fef1e = t978;
    *(uint8_t*)0x7fff001fef1d = t979;
    *(uint8_t*)0x7fff001fef1c = t980;
    *(uint8_t*)0x7fff001fef1b = t981;
    *(uint8_t*)0x7fff001fef1a = t982;
    *(uint8_t*)0x7fff001fef19 = t983;
    *(uint64_t*)0x7fff001fef18 = v10876;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef17 = t984;
    *(uint8_t*)0x7fff001fef16 = t985;
    *(uint8_t*)0x7fff001fef15 = t986;
    *(uint8_t*)0x7fff001fef14 = t987;
    *(uint8_t*)0x7fff001fef13 = t988;
    *(uint8_t*)0x7fff001fef12 = t989;
    *(uint8_t*)0x7fff001fef11 = t990;
    *(uint64_t*)0x7fff001fef10 = v10880;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef0f = t991;
    *(uint8_t*)0x7fff001fef0e = t992;
    *(uint8_t*)0x7fff001fef0d = t993;
    *(uint8_t*)0x7fff001fef0c = t994;
    *(uint8_t*)0x7fff001fef0b = t995;
    *(uint8_t*)0x7fff001fef0a = t996;
    *(uint8_t*)0x7fff001fef09 = t997;
    *(uint64_t*)0x7fff001fef08 = v10890;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef07 = t998;
    *(uint8_t*)0x7fff001fef06 = t999;
    *(uint8_t*)0x7fff001fef05 = t1000;
    *(uint8_t*)0x7fff001fef04 = t1001;
    *(uint8_t*)0x7fff001fef03 = t1002;
    *(uint8_t*)0x7fff001fef02 = t1003;
    *(uint8_t*)0x7fff001fef01 = t1004;
    *(uint64_t*)0x7fff001fef00 = v10896;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001feeff = t1005;
    *(uint8_t*)0x7fff001feefe = t1006;
    *(uint8_t*)0x7fff001feefd = t1007;
    *(uint8_t*)0x7fff001feefc = t1008;
    *(uint8_t*)0x7fff001feefb = t1009;
    *(uint8_t*)0x7fff001feefa = t1010;
    *(uint8_t*)0x7fff001feef9 = t1011;
    *(uint64_t*)0x7fff001feef8 = v10854;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001feef7 = t1012;
    *(uint8_t*)0x7fff001feef6 = t1013;
    *(uint8_t*)0x7fff001feef5 = t1014;
    *(uint8_t*)0x7fff001feef4 = t1015;
    *(uint8_t*)0x7fff001feef3 = t1016;
    *(uint8_t*)0x7fff001feef2 = t1017;
    *(uint8_t*)0x7fff001feef1 = t1018;
    *(uint64_t*)0x7fff001feef0 = v10888;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x18;
    *(uint8_t*)0x7fff001feec1 = 0x5b;
    *(uint64_t*)0x7fff001feec0 = 0x180185b78;

    // 0xc4b8fb7d855e0294: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1019;
    *(uint8_t*)0x3638db22f1fc046 = t1019;

    // 0xc4b8fb7d855e0296: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1020;
    *(uint8_t*)0x3638db22f1fc046 = t1020;

    // 0xc4b8fb7d855e0298: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1021;
    *(uint8_t*)0x3638db22f1fc046 = t1021;

    // 0xc4b8fb7d855e029a: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1022;
    *(uint8_t*)0x3638db22f1fc046 = t1022;

    // 0xc4b8fb7d855e029c: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1023;
    *(uint8_t*)0x3638db22f1fc046 = t1023;

    // 0xc4b8fb7d855e029e: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1024;
    *(uint8_t*)0x3638db22f1fc046 = t1024;

    // 0xc4b8fb7d855e02a0: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1025;
    *(uint8_t*)0x3638db22f1fc046 = t1025;

    // 0xc4b8fb7d855e02a2: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1026;
    *(uint8_t*)0x3638db22f1fc046 = t1026;

    // 0xc4b8fb7d855e02a4: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1027;
    *(uint8_t*)0x3638db22f1fc046 = t1027;

    // 0xc4b8fb7d855e02a6: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1028;
    *(uint8_t*)0x3638db22f1fc046 = t1028;

    // 0xc4b8fb7d855e02a8: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1029;
    *(uint8_t*)0x3638db22f1fc046 = t1029;

    // 0xc4b8fb7d855e02aa: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1030;
    *(uint8_t*)0x3638db22f1fc046 = t1030;

    // 0xc4b8fb7d855e02ac: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1031;
    *(uint8_t*)0x3638db22f1fc046 = t1031;

    // 0xc4b8fb7d855e02ae: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1032;
    *(uint8_t*)0x3638db22f1fc046 = t1032;

    // 0xc4b8fb7d855e02b0: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1033;
    *(uint8_t*)0x3638db22f1fc046 = t1033;

    // 0xc4b8fb7d855e02b2: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1034;
    *(uint8_t*)0x3638db22f1fc046 = t1034;

    // 0xc4b8fb7d855e02b4: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1035;
    *(uint8_t*)0x3638db22f1fc046 = t1035;

    // 0xc4b8fb7d855e02b6: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1036;
    *(uint8_t*)0x3638db22f1fc046 = t1036;

    // 0xc4b8fb7d855e02b8: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1037;
    *(uint8_t*)0x3638db22f1fc046 = t1037;

    // 0xc4b8fb7d855e02ba: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1038;
    *(uint8_t*)0x3638db22f1fc046 = t1038;

    // 0xc4b8fb7d855e02bc: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1039;
    *(uint8_t*)0x3638db22f1fc046 = t1039;

    // 0xc4b8fb7d855e02be: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1040;
    *(uint8_t*)0x3638db22f1fc046 = t1040;

    // 0xc4b8fb7d855e02c0: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1041;
    *(uint8_t*)0x3638db22f1fc046 = t1041;

    // 0xc4b8fb7d855e02c2: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1042;
    *(uint8_t*)0x3638db22f1fc046 = t1042;

    // 0xc4b8fb7d855e02c4: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1043;
    *(uint8_t*)0x3638db22f1fc046 = t1043;

    // 0xc4b8fb7d855e02c6: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1044;
    *(uint8_t*)0x3638db22f1fc046 = t1044;

    // 0xc4b8fb7d855e02c8: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1045;
    *(uint8_t*)0x3638db22f1fc046 = t1045;

    // 0xc4b8fb7d855e02ca: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1046;
    *(uint8_t*)0x3638db22f1fc046 = t1046;

    // 0xc4b8fb7d855e02cc: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1047;
    *(uint8_t*)0x3638db22f1fc046 = t1047;

    // 0xc4b8fb7d855e02ce: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1048;
    *(uint8_t*)0x3638db22f1fc046 = t1048;

    // 0xc4b8fb7d855e02d0: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1049;
    *(uint8_t*)0x3638db22f1fc046 = t1049;

    // 0xc4b8fb7d855e02d2: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1050;
    *(uint8_t*)0x3638db22f1fc046 = t1050;

    // 0xc4b8fb7d855e02d4: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1051;
    *(uint8_t*)0x3638db22f1fc046 = t1051;

    // 0xc4b8fb7d855e02d6: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1052;
    *(uint8_t*)0x3638db22f1fc046 = t1052;

    // 0xc4b8fb7d855e02d8: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1053;
    *(uint8_t*)0x3638db22f1fc046 = t1053;

    // 0xc4b8fb7d855e02da: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1054;
    *(uint8_t*)0x3638db22f1fc046 = t1054;

    // 0xc4b8fb7d855e02dc: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1055;
    *(uint8_t*)0x3638db22f1fc046 = t1055;

    // 0xc4b8fb7d855e02de: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1056;
    *(uint8_t*)0x3638db22f1fc046 = t1056;

    // 0xc4b8fb7d855e02e0: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1057;
    *(uint8_t*)0x3638db22f1fc046 = t1057;

    // 0xc4b8fb7d855e02e2: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1058;
    *(uint8_t*)0x3638db22f1fc046 = t1058;

    // 0xc4b8fb7d855e02e4: add byte ptr [rax], al
    *(uint8_t*)0x3638db22f1fc046 = t1059;
    *(uint8_t*)0x3638db22f1fc046 = t1059;
```
