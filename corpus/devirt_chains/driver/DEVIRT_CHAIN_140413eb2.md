# Devirtualized pseudocode — chain driver_140413eb2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413eb2` |
| seed | `0x33f5a477646a5733` |
| insns_emulated | `3766` |
| expected_insns | `1077` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe8c7400563de8fa7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1018 |
| raw mem_writes | 6705 |
| stmts after lifting | 2615 |
| constant-only writes before fold | 1500 |
| constant-only writes after fold  | 1500 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 877 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0xe8c7400563de7b5f
   rcx = 0xc2e9da5837369d2e
   rdx = 0xde0dcc8f741d9d00
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xe8c7400563de8fa9
```

## CSE common sub-expressions

```
    t1 = (v2966 + v2958)
    t2 = (v2987 + v2958)
    t3 = (v3892 ^ v3888)
    t4 = (v3894 * v3888)
    t5 = (v3905 >> 0x3c)
    t6 = (v3931 >> 0x20)
    t7 = zext<?>(v3942)
    t8 = (v3935 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
    t9 = (v3945 ^ v3901)
   t10 = (v3962 * v3888)
   t11 = (v3977 ^ v3973)
   t12 = (v3979 * v3973)
   t13 = (v3990 >> 0x3c)
   t14 = (v3999 >> 0x20)
   t15 = zext<?>(v4010)
   t16 = (v4003 >> (zext<64>(extract<7:0>(v3992)) & 0x3f))
   t17 = (v4013 ^ v3986)
   t18 = (v4020 * v3973)
   t19 = (v4033 ^ v4031)
   t20 = (v4035 * v4031)
   t21 = (v4046 >> 0x3c)
   t22 = (v4055 >> 0x20)
   t23 = zext<?>(v4066)
   t24 = (v4059 >> (zext<64>(extract<7:0>(v4048)) & 0x3f))
   t25 = (v4069 ^ v4042)
   t26 = (v4076 * v4031)
   t27 = (v4083 ^ v3969)
   t28 = (v4094 ^ v4087)
   t29 = (v4105 ^ v4103)
   t30 = (v4118 * v4103)
   t31 = (v4129 >> 0x3c)
   t32 = (v4138 >> 0x20)
   t33 = zext<?>(v4149)
   t34 = (v4142 >> (zext<64>(extract<7:0>(v4131)) & 0x3f))
   t35 = (v4152 ^ v4125)
   t36 = (v4159 * v4103)
   t37 = (v4166 ^ v3969)
   t38 = (v4177 ^ v4170)
   t39 = (v4027 ^ v3969)
   t40 = (v4313 + v4295)
   t41 = (v4179 | v4096)
   t42 = concat(0x0, ((v4335 == 1) ? 0x1 : 0x0))
   t43 = (v3975 ^ v4339)
   t44 = (v4341 * v4339)
   t45 = (v4352 >> 0x3c)
   t46 = (v4361 >> 0x20)
   t47 = zext<?>(v4372)
   t48 = (v4365 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t49 = (v4375 ^ v4348)
   t50 = (v4382 * v4339)
   t51 = (v4389 ^ v3969)
   t52 = concat(extract<63:8>(v4295), 0x52)
   t53 = concat(0x0, ((v4415 == 1) ? 0x1 : 0x0))
   t54 = (v4456 ^ v4452)
   t55 = (v4458 * v4452)
   t56 = (v4469 >> 0x3c)
   t57 = (v4497 >> 0x26)
   t58 = zext<?>(v4508)
   t59 = (v4501 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t60 = zext<?>(v4533)
   t61 = (v4511 ^ v4465)
   t62 = (v4552 * v4452)
   t63 = (v4565 ^ v4563)
   t64 = (v4567 * v4563)
   t65 = (v4578 >> 0x3c)
   t66 = (v4587 >> 0x26)
   t67 = zext<?>(v4598)
   t68 = (v4591 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t69 = (v4601 ^ v4574)
   t70 = (v4608 * v4563)
   t71 = (v4615 ^ v4559)
   t72 = (v4626 ^ v4619)
   t73 = (v4637 ^ v4635)
   t74 = (v4641 * v4635)
   t75 = (v4652 >> 0x3c)
   t76 = (v4661 >> 0x26)
   t77 = zext<?>(v4672)
   t78 = (v4665 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
   t79 = (v4675 ^ v4648)
   t80 = (v4682 * v4635)
   t81 = (v4689 ^ v4559)
   t82 = (v4700 ^ v4693)
   t83 = (v4315 * v4534)
   t84 = (v4737 - v4709)
   t85 = (v4702 | v4628)
   t86 = concat(0x139238efc076dc, ((v4756 == 1) ? 0x1 : 0x0))
   t87 = (v4762 ^ v4760)
   t88 = (v4764 * v4760)
   t89 = (v4775 >> 0x3c)
   t90 = (v4784 >> 0x26)
   t91 = zext<?>(v4795)
   t92 = (v4788 >> (zext<64>(extract<7:0>(v4777)) & 0x3f))
   t93 = (v4798 ^ v4771)
   t94 = (v4805 * v4760)
   t95 = (v4812 ^ v4559)
   t96 = concat(0x0, ((v4840 == 1) ? 0x1 : 0x0))
   t97 = (v4870 ^ v4868)
   t98 = (v4872 * v4868)
   t99 = (v4883 >> 0x3c)
  t100 = (v4892 >> 0x26)
  t101 = zext<?>(v4903)
  t102 = (v4896 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
  t103 = (v4906 ^ v4879)
  t104 = (v4913 * v4868)
  t105 = (v4920 ^ v4559)
  t106 = (v4924 - v4931)
  t107 = (v4947 + v4939)
  t108 = concat(extract<63:8>(v4879), 0x0)
  t109 = (v4991 ^ v4987)
  t110 = (v4993 * v4987)
  t111 = (v5004 >> 0x3c)
  t112 = (v5032 >> 0x34)
  t113 = zext<?>(v5043)
  t114 = (v5036 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
  t115 = (v5046 ^ v5000)
  t116 = (v5053 * v4987)
  t117 = (v5066 ^ v5064)
  t118 = (v5068 * v5064)
  t119 = (v5079 >> 0x3c)
  t120 = (v5088 >> 0x34)
  t121 = zext<?>(v5099)
  t122 = (v5092 >> (zext<64>(extract<7:0>(v5081)) & 0x3f))
  t123 = (v5102 ^ v5075)
  t124 = (v5109 * v5064)
  t125 = (v5060 ^ v5116)
  t126 = (v5127 ^ v5120)
  t127 = (v5138 ^ v5136)
  t128 = (v5142 * v5136)
  t129 = (v5153 >> 0x3c)
  t130 = (v5162 >> 0x34)
  t131 = zext<?>(v5173)
  t132 = (v5166 >> (zext<64>(extract<7:0>(v5155)) & 0x3f))
  t133 = (v5176 ^ v5149)
  t134 = (v5183 * v5136)
  t135 = (v5190 ^ v5116)
  t136 = (v5201 ^ v5194)
  t137 = (v5219 - v4985)
  t138 = (v5203 | v5129)
  t139 = concat(extract<63:8>(v5194), ((v5253 == 1) ? 0x1 : 0x0))
  t140 = (v5259 ^ v5257)
  t141 = (v5261 * v5257)
  t142 = (v5272 >> 0x3c)
  t143 = (v5281 >> 0x34)
  t144 = zext<?>(v5292)
  t145 = (v5285 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
  t146 = (v5295 ^ v5268)
  t147 = (v5302 * v5257)
  t148 = concat(extract<63:8>(v5194), 0x0)
  t149 = (v5309 ^ v5116)
  t150 = concat(0x0, ((v5335 == 1) ? 0x1 : 0x0))
  t151 = (v5444 ^ v5442)
  t152 = (v5446 * v5442)
  t153 = (v5457 >> 0x3c)
  t154 = (v5466 >> 0x34)
  t155 = zext<?>(v5477)
  t156 = (v5470 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
  t157 = (v5480 ^ v5453)
  t158 = (v5487 * v5442)
  t159 = (v5494 ^ v5116)
  t160 = (v5516 - v4985)
  t161 = (v5617 + v5548)
  t162 = (v5718 - v5710)
  t163 = (v6050 - v4985)
  t164 = (v6084 + v6076)
  t165 = (v5710 + v3038)
  t166 = (v6110 + v6102)
  t167 = (v6815 * v6817)
  t168 = (v6817 - v6753)
  t169 = (v6819 - v6753)
  t170 = (v6932 - v6930)
  t171 = (v6967 - v6965)
  t172 = (v7018 * v7020)
  t173 = (v7026 - v7022)
  t174 = (v7020 - v7022)
  t175 = (v7022 + v6922)
  t176 = (v7101 - v7099)
  t177 = (v7136 - v7134)
  t178 = (v7171 - v7169)
  t179 = zext<?>(v7321)
  t180 = zext<?>(v7326)
  t181 = zext<?>(v7336)
  t182 = zext<?>(v7339)
  t183 = zext<?>(v7347)
  t184 = zext<?>(v7356)
  t185 = zext<?>(v7365)
  t186 = zext<?>(v7373)
  t187 = zext<?>(v7382)
  t188 = zext<?>(v7391)
  t189 = zext<?>(v7400)
  t190 = (v7408 >> 0x16)
  t191 = zext<?>(v7417)
  t192 = zext<?>(v7420)
  t193 = (v7430 >> 0x15)
  t194 = zext<?>(v7439)
  t195 = concat(0x0, (((~(v7456) & ~(v7460)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7472)
  t197 = zext<?>(v7483)
  t198 = zext<?>(v7492)
  t199 = (v7493 << 0x16)
  t200 = (v7401 | v7503)
  t201 = zext<?>(v7517)
  t202 = zext<?>(v7525)
  t203 = (v7533 >> 0x2c)
  t204 = (v7169 >> 0x2b)
  t205 = zext<?>(v7549)
  t206 = zext<?>(v7557)
  t207 = zext<?>(v7565)
  t208 = concat(0x0, ((v7586 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7590)
  t210 = concat(0x0, (((~(v7607) & ~(v7611)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7615)
  t212 = zext<?>(v7623)
  t213 = zext<?>(v7790)
  t214 = zext<?>(v7799)
  t215 = (v7510 & v7808)
  t216 = zext<?>(v7817)
  t217 = (v7818 << 0x2c)
  t218 = (v7810 | v7826)
  t219 = (v7840 * v7842)
  t220 = (v7842 - v7833)
  t221 = (v7844 - v7833)
  t222 = (v7920 + v7918)
  t223 = (v7911 - v7922)
  t224 = (v7938 + v7930)
  t225 = (v7954 - v7922)
  t226 = (v7974 + v7972)
  t227 = (v7992 + v7984)
  t228 = (v8025 + v5498)
  t229 = (v8170 * v8172)
  t230 = (v8178 * v8172)
  t231 = (v8184 + v8180)
  t232 = (v8206 + v8198)
  t233 = (v8228 + v8220)
  t234 = (v8174 + v8037)
  t235 = (v8274 + v8266)
  t236 = (v8276 + v7640)
  t237 = (v8460 * v8458)
  t238 = (v8466 >> 0x20)
  t239 = (v8475 >> 0x3c)
  t240 = (v8468 >> (zext<64>(extract<7:0>(v8477)) & 0x3f))
  t241 = (v8484 ^ v8462)
  t242 = (v8491 * v8458)
  t243 = (v8498 ^ v8374)
  t244 = (v8522 * v8502)
  t245 = (v8528 ^ v8374)
  t246 = (v8530 ^ v8524)
  t247 = (v8502 * v8456)
  t248 = (v8548 - v8544)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2054)
  t264 = extract<55:48>(v2054)
  t265 = extract<47:40>(v2054)
  t266 = extract<39:32>(v2054)
  t267 = extract<31:24>(v2054)
  t268 = extract<23:16>(v2054)
  t269 = extract<15:8>(v2054)
  t270 = extract<63:56>(v2058)
  t271 = extract<55:48>(v2058)
  t272 = extract<47:40>(v2058)
  t273 = extract<39:32>(v2058)
  t274 = extract<31:24>(v2058)
  t275 = extract<23:16>(v2058)
  t276 = extract<15:8>(v2058)
  t277 = extract<63:56>(v2056)
  t278 = extract<55:48>(v2056)
  t279 = extract<47:40>(v2056)
  t280 = extract<39:32>(v2056)
  t281 = extract<31:24>(v2056)
  t282 = extract<23:16>(v2056)
  t283 = extract<15:8>(v2056)
  t284 = extract<63:56>(v2051)
  t285 = extract<55:48>(v2051)
  t286 = extract<47:40>(v2051)
  t287 = extract<39:32>(v2051)
  t288 = extract<31:24>(v2051)
  t289 = extract<23:16>(v2051)
  t290 = extract<15:8>(v2051)
  t291 = extract<63:56>(v2053)
  t292 = extract<55:48>(v2053)
  t293 = extract<47:40>(v2053)
  t294 = extract<39:32>(v2053)
  t295 = extract<31:24>(v2053)
  t296 = extract<23:16>(v2053)
  t297 = extract<15:8>(v2053)
  t298 = extract<63:56>(v2055)
  t299 = extract<55:48>(v2055)
  t300 = extract<47:40>(v2055)
  t301 = extract<39:32>(v2055)
  t302 = extract<31:24>(v2055)
  t303 = extract<23:16>(v2055)
  t304 = extract<15:8>(v2055)
  t305 = extract<63:56>(v2057)
  t306 = extract<55:48>(v2057)
  t307 = extract<47:40>(v2057)
  t308 = extract<39:32>(v2057)
  t309 = extract<31:24>(v2057)
  t310 = extract<23:16>(v2057)
  t311 = extract<15:8>(v2057)
  t312 = extract<63:56>(v2403)
  t313 = extract<55:48>(v2403)
  t314 = extract<47:40>(v2403)
  t315 = extract<39:32>(v2403)
  t316 = extract<31:24>(v2403)
  t317 = extract<23:16>(v2403)
  t318 = extract<15:8>(v2403)
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2968)
  t334 = extract<55:48>(v2968)
  t335 = extract<47:40>(v2968)
  t336 = extract<39:32>(v2968)
  t337 = extract<31:24>(v2968)
  t338 = extract<23:16>(v2968)
  t339 = extract<15:8>(v2968)
  t340 = extract<63:56>(v2989)
  t341 = extract<55:48>(v2989)
  t342 = extract<47:40>(v2989)
  t343 = extract<39:32>(v2989)
  t344 = extract<31:24>(v2989)
  t345 = extract<23:16>(v2989)
  t346 = extract<15:8>(v2989)
  t347 = extract<63:56>(v3051)
  t348 = extract<55:48>(v3051)
  t349 = extract<47:40>(v3051)
  t350 = extract<39:32>(v3051)
  t351 = extract<31:24>(v3051)
  t352 = extract<23:16>(v3051)
  t353 = extract<15:8>(v3051)
  t354 = extract<63:56>(v3064)
  t355 = extract<55:48>(v3064)
  t356 = extract<47:40>(v3064)
  t357 = extract<39:32>(v3064)
  t358 = extract<31:24>(v3064)
  t359 = extract<23:16>(v3064)
  t360 = extract<15:8>(v3064)
  t361 = extract<63:56>(v3094)
  t362 = extract<55:48>(v3094)
  t363 = extract<47:40>(v3094)
  t364 = extract<39:32>(v3094)
  t365 = extract<31:24>(v3094)
  t366 = extract<23:16>(v3094)
  t367 = extract<15:8>(v3094)
  t368 = extract<63:56>(v3107)
  t369 = extract<55:48>(v3107)
  t370 = extract<47:40>(v3107)
  t371 = extract<39:32>(v3107)
  t372 = extract<31:24>(v3107)
  t373 = extract<23:16>(v3107)
  t374 = extract<15:8>(v3107)
  t375 = extract<63:56>(v3120)
  t376 = extract<55:48>(v3120)
  t377 = extract<47:40>(v3120)
  t378 = extract<39:32>(v3120)
  t379 = extract<31:24>(v3120)
  t380 = extract<23:16>(v3120)
  t381 = extract<15:8>(v3120)
  t382 = extract<63:56>(v3159)
  t383 = extract<55:48>(v3159)
  t384 = extract<47:40>(v3159)
  t385 = extract<39:32>(v3159)
  t386 = extract<31:24>(v3159)
  t387 = extract<23:16>(v3159)
  t388 = extract<15:8>(v3159)
  t389 = extract<31:0>(v3907)
  t390 = extract<31:0>(v3992)
  t391 = extract<31:0>(v4048)
  t392 = extract<63:56>(v3975)
  t393 = extract<55:48>(v3975)
  t394 = extract<47:40>(v3975)
  t395 = extract<39:32>(v3975)
  t396 = extract<31:24>(v3975)
  t397 = extract<23:16>(v3975)
  t398 = extract<15:8>(v3975)
  t399 = extract<31:0>(v4131)
  t400 = extract<63:56>(v4295)
  t401 = extract<55:48>(v4295)
  t402 = extract<47:40>(v4295)
  t403 = extract<39:32>(v4295)
  t404 = extract<31:24>(v4295)
  t405 = extract<23:16>(v4295)
  t406 = extract<15:8>(v4295)
  t407 = extract<31:0>(v4354)
  t408 = (v4393 - v4400)
  t409 = extract<31:0>(v4471)
  t410 = (extract<31:0>(v4450) & extract<31:0>(v4337))
  t411 = extract<63:56>(v4534)
  t412 = extract<55:48>(v4534)
  t413 = extract<47:40>(v4534)
  t414 = extract<39:32>(v4534)
  t415 = extract<31:24>(v4533)
  t416 = extract<23:16>(v4533)
  t417 = extract<15:8>(v4533)
  t418 = extract<31:0>(v4580)
  t419 = extract<31:0>(v4654)
  t420 = extract<31:0>(v4777)
  t421 = (v4825 - v4832)
  t422 = extract<31:0>(v4885)
  t423 = extract<31:0>(v5006)
  t424 = extract<31:0>(v5081)
  t425 = extract<31:0>(v5155)
  t426 = extract<31:0>(v5274)
  t427 = (v5320 - v5327)
  t428 = extract<31:0>(v5459)
  t429 = extract<63:56>(v5498)
  t430 = extract<55:48>(v5498)
  t431 = extract<47:40>(v5498)
  t432 = extract<39:32>(v5498)
  t433 = extract<31:24>(v5498)
  t434 = extract<23:16>(v5498)
  t435 = extract<15:8>(v5498)
  t436 = extract<63:56>(v4985)
  t437 = extract<55:48>(v4985)
  t438 = extract<47:40>(v4985)
  t439 = extract<39:32>(v4985)
  t440 = extract<31:24>(v4985)
  t441 = extract<23:16>(v4985)
  t442 = extract<15:8>(v4985)
  t443 = extract<63:56>(v6144)
  t444 = extract<55:48>(v6144)
  t445 = extract<47:40>(v6144)
  t446 = extract<39:32>(v6144)
  t447 = extract<31:24>(v6144)
  t448 = extract<23:16>(v6144)
  t449 = extract<15:8>(v6144)
  t450 = extract<63:56>(v6946)
  t451 = extract<55:48>(v6946)
  t452 = extract<47:40>(v6946)
  t453 = extract<39:32>(v6946)
  t454 = extract<31:24>(v6946)
  t455 = extract<23:16>(v6946)
  t456 = extract<15:8>(v6946)
  t457 = extract<63:56>(v6981)
  t458 = extract<55:48>(v6981)
  t459 = extract<47:40>(v6981)
  t460 = extract<39:32>(v6981)
  t461 = extract<31:24>(v6981)
  t462 = extract<23:16>(v6981)
  t463 = extract<15:8>(v6981)
  t464 = extract<63:56>(v7115)
  t465 = extract<55:48>(v7115)
  t466 = extract<47:40>(v7115)
  t467 = extract<39:32>(v7115)
  t468 = extract<31:24>(v7115)
  t469 = extract<23:16>(v7115)
  t470 = extract<15:8>(v7115)
  t471 = extract<63:56>(v7150)
  t472 = extract<55:48>(v7150)
  t473 = extract<47:40>(v7150)
  t474 = extract<39:32>(v7150)
  t475 = extract<31:24>(v7150)
  t476 = extract<23:16>(v7150)
  t477 = extract<15:8>(v7150)
  t478 = extract<63:56>(v7185)
  t479 = extract<55:48>(v7185)
  t480 = extract<47:40>(v7185)
  t481 = extract<39:32>(v7185)
  t482 = extract<31:24>(v7185)
  t483 = extract<23:16>(v7185)
  t484 = extract<15:8>(v7185)
  t485 = extract<31:0>(v7169)
  t486 = (v7321 & 0x3fffff)
  t487 = (v7336 & 0x1d9d00)
  t488 = (v7339 + v7339)
  t489 = (0x1d9d00 + extract<31:0>(v7169))
  t490 = (v7356 & 0x3fffff)
  t491 = -(v7347)
  t492 = (v7373 + extract<31:0>(v7169))
  t493 = (v7382 + 0x1d9d00)
  t494 = (v7391 & 0x3fffff)
  t495 = extract<31:0>(v7410)
  t496 = (v7417 & 0x3fffff)
  t497 = (extract<31:0>(v7432) & 0x247ba0)
  t498 = (v7400 - v7365)
  t499 = (v7365 - v7326)
  t500 = ((extract<31:0>(v7410) + 0x323dd0) + zext<?>(v7466))
  t501 = (v7472 - v7439)
  t502 = (v7483 - extract<31:0>(v7462))
  t503 = (v7492 & 0x3fffff)
  t504 = (v7472 & 0x3fffff)
  t505 = (extract<31:0>(v7542) & 0xbc1b9)
  t506 = (v7439 | extract<31:0>(v7462))
  t507 = -(v7557)
  t508 = (v7565 & 0x3fffff)
  t509 = (extract<31:0>(v7588) & extract<31:0>(v7462))
  t510 = (v7517 - v7525)
  t511 = (extract<31:0>(v7613) | v7590)
  t512 = (v7615 + v7549)
  t513 = (v7525 - v7420)
  t514 = extract<63:56>(v7640)
  t515 = extract<55:48>(v7640)
  t516 = extract<47:40>(v7640)
  t517 = extract<39:32>(v7640)
  t518 = extract<31:24>(v7640)
  t519 = extract<23:16>(v7640)
  t520 = extract<15:8>(v7640)
  t521 = extract<63:56>(v7677)
  t522 = extract<55:48>(v7677)
  t523 = extract<47:40>(v7677)
  t524 = extract<39:32>(v7677)
  t525 = extract<31:24>(v7677)
  t526 = extract<23:16>(v7677)
  t527 = extract<15:8>(v7677)
  t528 = extract<63:56>(v7690)
  t529 = extract<55:48>(v7690)
  t530 = extract<47:40>(v7690)
  t531 = extract<39:32>(v7690)
  t532 = extract<31:24>(v7690)
  t533 = extract<23:16>(v7690)
  t534 = extract<15:8>(v7690)
  t535 = extract<63:56>(v7091)
  t536 = extract<55:48>(v7091)
  t537 = extract<47:40>(v7091)
  t538 = extract<39:32>(v7091)
  t539 = extract<31:24>(v7091)
  t540 = extract<23:16>(v7091)
  t541 = extract<15:8>(v7091)
  t542 = extract<63:56>(v7725)
  t543 = extract<55:48>(v7725)
  t544 = extract<47:40>(v7725)
  t545 = extract<39:32>(v7725)
  t546 = extract<31:24>(v7725)
  t547 = extract<23:16>(v7725)
  t548 = extract<15:8>(v7725)
  t549 = extract<63:56>(v7738)
  t550 = extract<55:48>(v7738)
  t551 = extract<47:40>(v7738)
  t552 = extract<39:32>(v7738)
  t553 = extract<31:24>(v7738)
  t554 = extract<23:16>(v7738)
  t555 = extract<15:8>(v7738)
  t556 = extract<63:56>(v7751)
  t557 = extract<55:48>(v7751)
  t558 = extract<47:40>(v7751)
  t559 = extract<39:32>(v7751)
  t560 = extract<31:24>(v7751)
  t561 = extract<23:16>(v7751)
  t562 = extract<15:8>(v7751)
  t563 = (extract<31:0>(v7535) + zext<?>(v7634))
  t564 = (v7790 - v7623)
  t565 = (v7799 + 0xde0dc)
  t566 = extract<63:56>(v7888)
  t567 = extract<55:48>(v7888)
  t568 = extract<47:40>(v7888)
  t569 = extract<39:32>(v7888)
  t570 = extract<31:24>(v7888)
  t571 = extract<23:16>(v7888)
  t572 = extract<15:8>(v7888)
  t573 = extract<63:56>(v8006)
  t574 = extract<55:48>(v8006)
  t575 = extract<47:40>(v8006)
  t576 = extract<39:32>(v8006)
  t577 = extract<31:24>(v8006)
  t578 = extract<23:16>(v8006)
  t579 = extract<15:8>(v8006)
  t580 = extract<63:56>(v8330)
  t581 = extract<55:48>(v8330)
  t582 = extract<47:40>(v8330)
  t583 = extract<39:32>(v8330)
  t584 = extract<31:24>(v8330)
  t585 = extract<23:16>(v8330)
  t586 = extract<15:8>(v8330)
  t587 = extract<63:56>(v8338)
  t588 = extract<55:48>(v8338)
  t589 = extract<47:40>(v8338)
  t590 = extract<39:32>(v8338)
  t591 = extract<31:24>(v8338)
  t592 = extract<23:16>(v8338)
  t593 = extract<15:8>(v8338)
  t594 = extract<63:56>(v8370)
  t595 = extract<55:48>(v8370)
  t596 = extract<47:40>(v8370)
  t597 = extract<39:32>(v8370)
  t598 = extract<31:24>(v8370)
  t599 = extract<23:16>(v8370)
  t600 = extract<15:8>(v8370)
  t601 = extract<63:56>(v8368)
  t602 = extract<55:48>(v8368)
  t603 = extract<47:40>(v8368)
  t604 = extract<39:32>(v8368)
  t605 = extract<31:24>(v8368)
  t606 = extract<23:16>(v8368)
  t607 = extract<15:8>(v8368)
  t608 = extract<7:0>(v8550)
  t609 = (0x2 * extract<7:0>(v8550))
  t610 = (0x3 * extract<7:0>(v8550))
  t611 = (0x4 * extract<7:0>(v8550))
  t612 = (0x5 * extract<7:0>(v8550))
  t613 = (0x6 * extract<7:0>(v8550))
  t614 = (0x7 * extract<7:0>(v8550))
  t615 = (0x8 * extract<7:0>(v8550))
  t616 = (0x9 * extract<7:0>(v8550))
  t617 = (0xa * extract<7:0>(v8550))
  t618 = (0xb * extract<7:0>(v8550))
  t619 = (0xc * extract<7:0>(v8550))
  t620 = (0xd * extract<7:0>(v8550))
  t621 = (0xe * extract<7:0>(v8550))
  t622 = (0xf * extract<7:0>(v8550))
  t623 = (0x10 * extract<7:0>(v8550))
  t624 = (0x11 * extract<7:0>(v8550))
  t625 = (0x12 * extract<7:0>(v8550))
  t626 = (0x13 * extract<7:0>(v8550))
  t627 = (0x14 * extract<7:0>(v8550))
  t628 = (0x15 * extract<7:0>(v8550))
  t629 = (0x16 * extract<7:0>(v8550))
  t630 = (0x17 * extract<7:0>(v8550))
  t631 = (0x18 * extract<7:0>(v8550))
  t632 = (0x19 * extract<7:0>(v8550))
  t633 = (0x1a * extract<7:0>(v8550))
  t634 = (0x1b * extract<7:0>(v8550))
  t635 = (0x1c * extract<7:0>(v8550))
  t636 = (0x1d * extract<7:0>(v8550))
  t637 = (0x1e * extract<7:0>(v8550))
  t638 = (0x1f * extract<7:0>(v8550))
  t639 = (0x20 * extract<7:0>(v8550))
  t640 = (0x21 * extract<7:0>(v8550))
  t641 = (0x22 * extract<7:0>(v8550))
  t642 = (0x23 * extract<7:0>(v8550))
  t643 = (0x24 * extract<7:0>(v8550))
  t644 = (0x25 * extract<7:0>(v8550))
  t645 = (0x26 * extract<7:0>(v8550))
  t646 = (0x27 * extract<7:0>(v8550))
  t647 = (0x28 * extract<7:0>(v8550))
  t648 = (0x29 * extract<7:0>(v8550))
  t649 = (0x2a * extract<7:0>(v8550))
  t650 = (0x2b * extract<7:0>(v8550))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f6d99b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411fe736: mov rbp, rsp
    rbp = v2783;

    // 0x1411fe740: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1411fe748: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x1411fe778: mov rax, rcx
    rax = v2805;

    // 0x1411fe7f5: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1411fe7fa: add r8, rsi
    r8 = t1;

    // 0x1411fe804: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1411fe80c: add r8, rsi
    r8 = t2;

    // 0x1411fe82c: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1411fe837: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1411fe843: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1411fe84f: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1411fe857: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1411fe85f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1411fe86e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1411fe87d: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1411fe88c: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1411fe8b9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1411fe9cb: mov rdx, r10
    rdx = v2837;

    // 0x1411fe9f5: sub rdx, r11
    rdx = v3531;

    // 0x1411fea08: add r12, r11
    r12 = v3557;

    // 0x1411fea0f: add r12, rbx
    r12 = v3565;

    // 0x1411fea5a: add rdx, r11
    rdx = v3650;

    // 0x1411feb20: mov rsi, r15
    rsi = v3077;

    // 0x1411feb23: mov r13, r15
    r13 = v3077;

    // 0x1411feb26: xor r13, r14
    r13 = t3;

    // 0x1411feb29: imul r13, r14
    r13 = t4;

    // 0x1411feb2d: mov rdx, r13
    rdx = v3901;

    // 0x1411feb30: shr rdx, 0x3c
    rdx = t5;

    // 0x1411feb3a: mov r15, r13
    r15 = v3901;

    // 0x1411feb3f: shr r15, cl
    r15 = t6;

    // 0x1411feb42: mov ecx, edx
    rcx = t7;

    // 0x1411feb44: shr r15, cl
    r15 = t8;

    // 0x1411feb54: xor r15, r13
    r15 = t9;

    // 0x1411feb57: imul r15, r14
    r15 = t10;

    // 0x1411feb65: mov rdi, rsi
    rdi = v3890;

    // 0x1411feb68: mov r14, rsi
    r14 = v3890;

    // 0x1411feb6b: xor r14, r11
    r14 = t11;

    // 0x1411feb6e: imul r14, r11
    r14 = t12;

    // 0x1411feb72: mov rdx, r14
    rdx = v3986;

    // 0x1411feb75: shr rdx, 0x3c
    rdx = t13;

    // 0x1411feb79: mov rbx, r14
    rbx = v3986;

    // 0x1411feb7e: shr rbx, cl
    rbx = t14;

    // 0x1411feb81: mov ecx, edx
    rcx = t15;

    // 0x1411feb83: shr rbx, cl
    rbx = t16;

    // 0x1411feb86: xor rbx, r14
    rbx = t17;

    // 0x1411feb89: imul rbx, r11
    rbx = t18;

    // 0x1411feb97: mov r14, rsi
    r14 = v3890;

    // 0x1411feb9a: xor r14, r11
    r14 = t19;

    // 0x1411feb9d: imul r14, r11
    r14 = t20;

    // 0x1411feba1: mov rdx, r14
    rdx = v4042;

    // 0x1411feba4: shr rdx, 0x3c
    rdx = t21;

    // 0x1411feba8: mov r13, r14
    r13 = v4042;

    // 0x1411febad: shr r13, cl
    r13 = t22;

    // 0x1411febb0: mov ecx, edx
    rcx = t23;

    // 0x1411febb2: shr r13, cl
    r13 = t24;

    // 0x1411febb5: xor r13, r14
    r13 = t25;

    // 0x1411febb8: imul r13, r11
    r13 = t26;

    // 0x1411febbc: xor r13, r15
    r13 = t27;

    // 0x1411febc9: xor r11, r13
    r11 = t28;

    // 0x1411febd6: mov rdx, rdi
    rdx = v3975;

    // 0x1411febe0: xor rdx, rsi
    rdx = t29;

    // 0x1411febe3: imul rdx, rsi
    rdx = t30;

    // 0x1411febe7: mov r14, rdx
    r14 = v4125;

    // 0x1411febea: shr r14, 0x3c
    r14 = t31;

    // 0x1411febee: mov r13, rdx
    r13 = v4125;

    // 0x1411febf3: shr r13, cl
    r13 = t32;

    // 0x1411febf6: mov ecx, r14d
    rcx = t33;

    // 0x1411febf9: shr r13, cl
    r13 = t34;

    // 0x1411febfc: xor r13, rdx
    r13 = t35;

    // 0x1411febff: imul r13, rsi
    r13 = t36;

    // 0x1411fec03: xor r13, r15
    r13 = t37;

    // 0x1411fec10: xor rcx, r13
    rcx = t38;

    // 0x1411fec1a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3700;

    // 0x1411fec26: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3738;

    // 0x1411fec32: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3776;

    // 0x1411fec3e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3814;

    // 0x1411fec5a: xor rbx, r15
    rbx = t39;

    // 0x1411fec6e: add r14, rbx
    r14 = t40;

    // 0x1411fec74: or rcx, r11
    rcx = t41;

    // 0x1411fec77: sete r13b
    r13 = t42;

    // 0x1411fec85: xor rdi, r9
    rdi = t43;

    // 0x1411fec88: imul rdi, r9
    rdi = t44;

    // 0x1411fec8c: mov rsi, rdi
    rsi = v4348;

    // 0x1411fec8f: shr rsi, 0x3c
    rsi = t45;

    // 0x1411fec93: mov r11, rdi
    r11 = v4348;

    // 0x1411fec98: shr r11, cl
    r11 = t46;

    // 0x1411fec9b: mov ecx, esi
    rcx = t47;

    // 0x1411fec9d: shr r11, cl
    r11 = t48;

    // 0x1411feca0: xor r11, rdi
    r11 = t49;

    // 0x1411feca3: imul r11, r9
    r11 = t50;

    // 0x1411feca7: xor r11, r15
    r11 = t51;

    // 0x1411fecc0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3393;

    // 0x1411fecc9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3408;

    // 0x1411feccd: mov bl, byte ptr [rbp - 0x30]
    rbx = t52;

    // 0x1411fecd3: sete cl
    rcx = t53;

    // 0x1411fecd6: mov r11, rcx
    r11 = v4448;

    // 0x1411fece3: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3159;

    // 0x1411fecea: mov r9, r10
    r9 = v4454;

    // 0x1411feced: xor r9, rsi
    r9 = t54;

    // 0x1411fecf0: imul r9, rsi
    r9 = t55;

    // 0x1411fecf4: mov rdx, r9
    rdx = v4465;

    // 0x1411fecf7: shr rdx, 0x3c
    rdx = t56;

    // 0x1411fecfb: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2807;

    // 0x1411fed05: mov rdi, r9
    rdi = v4465;

    // 0x1411fed0a: shr rdi, cl
    rdi = t57;

    // 0x1411fed0d: mov ecx, edx
    rcx = t58;

    // 0x1411fed0f: shr rdi, cl
    rdi = t59;

    // 0x1411fed1c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3662;

    // 0x1411fed24: and r11d, r13d
    r11 = t60;

    // 0x1411fed2b: xor rdi, r9
    rdi = t61;

    // 0x1411fed2e: imul rdi, rsi
    rdi = t62;

    // 0x1411fed3c: mov r8, r10
    r8 = v4454;

    // 0x1411fed3f: xor r8, rsi
    r8 = t63;

    // 0x1411fed42: imul r8, rsi
    r8 = t64;

    // 0x1411fed46: mov rdx, r8
    rdx = v4574;

    // 0x1411fed49: shr rdx, 0x3c
    rdx = t65;

    // 0x1411fed4d: mov r9, r8
    r9 = v4574;

    // 0x1411fed52: shr r9, cl
    r9 = t66;

    // 0x1411fed55: mov ecx, edx
    rcx = t67;

    // 0x1411fed57: shr r9, cl
    r9 = t68;

    // 0x1411fed5a: xor r9, r8
    r9 = t69;

    // 0x1411fed5d: imul r9, rsi
    r9 = t70;

    // 0x1411fed61: xor r9, rdi
    r9 = t71;

    // 0x1411fed6e: xor rsi, r9
    rsi = t72;

    // 0x1411fed7b: mov r9, r10
    r9 = v4454;

    // 0x1411fed7e: mov r15, r10
    r15 = v4454;

    // 0x1411fed81: xor r9, r8
    r9 = t73;

    // 0x1411fed84: imul r9, r8
    r9 = t74;

    // 0x1411fed88: mov rdx, r9
    rdx = v4648;

    // 0x1411fed8b: shr rdx, 0x3c
    rdx = t75;

    // 0x1411fed8f: mov r10, r9
    r10 = v4648;

    // 0x1411fed94: shr r10, cl
    r10 = t76;

    // 0x1411fed97: mov ecx, edx
    rcx = t77;

    // 0x1411fed99: shr r10, cl
    r10 = t78;

    // 0x1411fed9c: xor r10, r9
    r10 = t79;

    // 0x1411fed9f: imul r10, r8
    r10 = t80;

    // 0x1411feda3: xor r10, rdi
    r10 = t81;

    // 0x1411fedb0: xor rcx, r10
    rcx = t82;

    // 0x1411fedb3: imul r14, r11
    r14 = t83;

    // 0x1411fedb9: mov r12, rbx
    r12 = v4478;

    // 0x1411fedbc: mov r11, qword ptr [rbp - 0x40]
    r11 = v3470;

    // 0x1411fedd1: sub r10, r14
    r10 = t84;

    // 0x1411fedd8: or rcx, rsi
    rcx = t85;

    // 0x1411feddb: sete bl
    rbx = t86;

    // 0x1411fede8: mov r8, r15
    r8 = v4639;

    // 0x1411fedeb: xor r8, rsi
    r8 = t87;

    // 0x1411fedee: imul r8, rsi
    r8 = t88;

    // 0x1411fedf2: mov rdx, r8
    rdx = v4771;

    // 0x1411fedf5: shr rdx, 0x3c
    rdx = t89;

    // 0x1411fedf9: mov r9, r8
    r9 = v4771;

    // 0x1411fedfe: shr r9, cl
    r9 = t90;

    // 0x1411fee01: mov ecx, edx
    rcx = t91;

    // 0x1411fee03: shr r9, cl
    r9 = t92;

    // 0x1411fee06: xor r9, r8
    r9 = t93;

    // 0x1411fee09: imul r9, rsi
    r9 = t94;

    // 0x1411fee0d: mov rsi, r11
    rsi = v4717;

    // 0x1411fee13: xor r9, rdi
    r9 = t95;

    // 0x1411fee28: sete dl
    rdx = t96;

    // 0x1411fee31: mov r11, rdx
    r11 = v4848;

    // 0x1411fee42: mov r8, r15
    r8 = v4639;

    // 0x1411fee45: xor r8, rsi
    r8 = t97;

    // 0x1411fee48: imul r8, rsi
    r8 = t98;

    // 0x1411fee4c: mov rdx, r8
    rdx = v4879;

    // 0x1411fee4f: shr rdx, 0x3c
    rdx = t99;

    // 0x1411fee53: mov r9, r8
    r9 = v4879;

    // 0x1411fee58: shr r9, cl
    r9 = t100;

    // 0x1411fee5b: mov ecx, edx
    rcx = t101;

    // 0x1411fee5d: shr r9, cl
    r9 = t102;

    // 0x1411fee60: xor r9, r8
    r9 = t103;

    // 0x1411fee63: imul r9, rsi
    r9 = t104;

    // 0x1411fee67: xor r9, rdi
    r9 = t105;

    // 0x1411fee6a: add r10, r14
    r10 = v4709;

    // 0x1411fee6d: sub r9, r10
    r9 = t106;

    // 0x1411fee7a: add rax, r9
    rax = t107;

    // 0x1411fee81: mov rdx, rax
    rdx = v4957;

    // 0x1411fee8e: mov rcx, r12
    rcx = v4715;

    // 0x1411fee94: seta r8b
    r8 = t108;

    // 0x1411fee98: add rdx, r10
    rdx = v4931;

    // 0x1411fee9b: mov rsi, rdx
    rsi = v4977;

    // 0x1411feea8: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3051;

    // 0x1411feeaf: mov r10, rbx
    r10 = v4989;

    // 0x1411feeb2: xor r10, rdi
    r10 = t109;

    // 0x1411feeb5: imul r10, rdi
    r10 = t110;

    // 0x1411feeb9: mov rdx, r10
    rdx = v5000;

    // 0x1411feebc: shr rdx, 0x3c
    rdx = t111;

    // 0x1411feec2: mov r14, r12
    r14 = v4715;

    // 0x1411feec9: mov r9, r10
    r9 = v5000;

    // 0x1411feece: shr r9, cl
    r9 = t112;

    // 0x1411feed1: mov ecx, edx
    rcx = t113;

    // 0x1411feed3: shr r9, cl
    r9 = t114;

    // 0x1411feed6: xor r9, r10
    r9 = t115;

    // 0x1411feed9: imul r9, rdi
    r9 = t116;

    // 0x1411feee7: mov r11, rbx
    r11 = v4989;

    // 0x1411feeea: xor r11, r10
    r11 = t117;

    // 0x1411feeed: imul r11, r10
    r11 = t118;

    // 0x1411feef1: mov rdx, r11
    rdx = v5075;

    // 0x1411feef4: shr rdx, 0x3c
    rdx = t119;

    // 0x1411feef8: mov rdi, r11
    rdi = v5075;

    // 0x1411feefd: shr rdi, cl
    rdi = t120;

    // 0x1411fef00: mov ecx, edx
    rcx = t121;

    // 0x1411fef02: shr rdi, cl
    rdi = t122;

    // 0x1411fef05: xor rdi, r11
    rdi = t123;

    // 0x1411fef08: imul rdi, r10
    rdi = t124;

    // 0x1411fef0c: xor r9, rdi
    r9 = t125;

    // 0x1411fef19: xor r11, r9
    r11 = t126;

    // 0x1411fef26: mov r10, rbx
    r10 = v4989;

    // 0x1411fef29: mov r13, rbx
    r13 = v4989;

    // 0x1411fef2c: xor r10, r9
    r10 = t127;

    // 0x1411fef2f: imul r10, r9
    r10 = t128;

    // 0x1411fef33: mov rdx, r10
    rdx = v5149;

    // 0x1411fef36: shr rdx, 0x3c
    rdx = t129;

    // 0x1411fef3a: mov rbx, r10
    rbx = v5149;

    // 0x1411fef3f: shr rbx, cl
    rbx = t130;

    // 0x1411fef42: mov ecx, edx
    rcx = t131;

    // 0x1411fef44: shr rbx, cl
    rbx = t132;

    // 0x1411fef47: xor rbx, r10
    rbx = t133;

    // 0x1411fef4a: imul rbx, r9
    rbx = t134;

    // 0x1411fef4e: xor rbx, rdi
    rbx = t135;

    // 0x1411fef5b: xor rcx, rbx
    rcx = t136;

    // 0x1411fef6e: sub r9, rsi
    r9 = t137;

    // 0x1411fef7c: mov r10, r9
    r10 = v5242;

    // 0x1411fef7f: or rcx, r11
    rcx = t138;

    // 0x1411fef82: sete bl
    rbx = t139;

    // 0x1411fef8f: mov r11, r13
    r11 = v5140;

    // 0x1411fef92: xor r11, r9
    r11 = t140;

    // 0x1411fef95: imul r11, r9
    r11 = t141;

    // 0x1411fef99: mov rdx, r11
    rdx = v5268;

    // 0x1411fef9c: shr rdx, 0x3c
    rdx = t142;

    // 0x1411fefa0: mov r14, r11
    r14 = v5268;

    // 0x1411fefa5: shr r14, cl
    r14 = t143;

    // 0x1411fefa8: mov ecx, edx
    rcx = t144;

    // 0x1411fefaa: shr r14, cl
    r14 = t145;

    // 0x1411fefad: xor r14, r11
    r14 = t146;

    // 0x1411fefb0: imul r14, r9
    r14 = t147;

    // 0x1411fefb4: and bl, r8b
    rbx = t148;

    // 0x1411fefb7: xor r14, rdi
    r14 = t149;

    // 0x1411fefce: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4199;

    // 0x1411fefda: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4216;

    // 0x1411fefe6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4233;

    // 0x1411feff2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4250;

    // 0x1411feffe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4265;

    // 0x1411ff00a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4280;

    // 0x1411ff017: sete dl
    rdx = t150;

    // 0x1411ff02d: mov r9, r13
    r9 = v5140;

    // 0x1411ff030: xor r9, r8
    r9 = t151;

    // 0x1411ff033: imul r9, r8
    r9 = t152;

    // 0x1411ff037: mov rdx, r9
    rdx = v5453;

    // 0x1411ff03a: shr rdx, 0x3c
    rdx = t153;

    // 0x1411ff03e: mov r11, r9
    r11 = v5453;

    // 0x1411ff043: shr r11, cl
    r11 = t154;

    // 0x1411ff046: mov ecx, edx
    rcx = t155;

    // 0x1411ff048: shr r11, cl
    r11 = t156;

    // 0x1411ff04b: xor r11, r9
    r11 = t157;

    // 0x1411ff04e: imul r11, r8
    r11 = t158;

    // 0x1411ff052: xor r11, rdi
    r11 = t159;

    // 0x1411ff059: mov rdi, r11
    rdi = v5498;

    // 0x1411ff05c: sub rdi, rsi
    rdi = t160;

    // 0x1411ff067: sub rdi, r10
    rdi = v5518;

    // 0x1411ff074: mov r13, r14
    r13 = v5416;

    // 0x1411ff07e: mov rdx, r14
    rdx = v5567;

    // 0x1411ff08c: mov rbx, r14
    rbx = v5567;

    // 0x1411ff0a3: add r11, rdi
    r11 = t161;

    // 0x1411ff0b0: mov r15, r13
    r15 = v5558;

    // 0x1411ff0ba: mov rdx, r15
    rdx = v5638;

    // 0x1411ff0c1: mov r8, r15
    r8 = v5638;

    // 0x1411ff0e4: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2826;

    // 0x1411ff0f2: add rdi, rsi
    rdi = v4985;

    // 0x1411ff0ff: sub r9, rdi
    r9 = t162;

    // 0x1411ff132: mov r14, r13
    r14 = v5558;

    // 0x1411ff13c: mov rdx, r14
    rdx = v5779;

    // 0x1411ff143: mov r15, r14
    r15 = v5779;

    // 0x1411ff17e: mov r15, r13
    r15 = v5558;

    // 0x1411ff188: mov r14, r13
    r14 = v5558;

    // 0x1411ff192: mov rdx, r14
    rdx = v5884;

    // 0x1411ff199: mov r13, r14
    r13 = v5884;

    // 0x1411ff1da: mov r13, r15
    r13 = v5862;

    // 0x1411ff1e4: mov rdx, r13
    rdx = v5988;

    // 0x1411ff1eb: mov r15, r13
    r15 = v5988;

    // 0x1411ff209: mov rax, r15
    rax = v6032;

    // 0x1411ff20c: sub rax, qword ptr [rbp - 0x60]
    rax = t163;

    // 0x1411ff210: sub rax, qword ptr [rbp - 0x68]
    rax = v6052;

    // 0x1411ff214: sub rax, r11
    rax = v6060;

    // 0x1411ff217: sub rax, r9
    rax = v6068;

    // 0x1411ff224: add rcx, rax
    rcx = t164;

    // 0x1411ff227: add rdi, qword ptr [rbp - 0xc0]
    rdi = t165;

    // 0x1411ff22e: add rdi, r9
    rdi = v6094;

    // 0x1411ff23b: add rax, rdi
    rax = t166;

    // 0x1411ff24c: add rax, rcx
    rax = v6112;

    // 0x1411ff258: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3081;

    // 0x1411ff25f: mov rcx, r11
    rcx = v6165;

    // 0x1411ff27e: mov rax, r8
    rax = v6205;

    // 0x1411ff28c: mov rdx, r9
    rdx = v6218;

    // 0x1411ff293: add rdx, rsi
    rdx = v6190;

    // 0x1411ff296: mov r15, rdx
    r15 = v6231;

    // 0x1411ff299: add rdx, rax
    rdx = v6211;

    // 0x1411ff2d1: mov r13, rcx
    r13 = v6258;

    // 0x1411ff33e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3081;

    // 0x1411ff359: mov rax, r11
    rax = v6490;

    // 0x1411ff35c: mov r12, r11
    r12 = v6490;

    // 0x1411ff36f: mov r8, rcx
    r8 = v6258;

    // 0x1411ff3dd: mov rax, qword ptr [rbp - 0x48]
    rax = v4719;

    // 0x1411ff3e1: or rax, qword ptr [rbp - 0x70]
    rax = v4848;

    // 0x1411ff3e5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5229;

    // 0x1411ff3e9: or rcx, qword ptr [rbp - 0x28]
    rcx = v5424;

    // 0x1411ff3ed: mov rdx, rcx
    rdx = v6771;

    // 0x1411ff3f0: mov r8, rcx
    r8 = v6771;

    // 0x1411ff3f7: or rdx, rax
    rdx = v6762;

    // 0x1411ff3fa: mov rcx, rdx
    rcx = v6793;

    // 0x1411ff401: mov r10, rax
    r10 = v6762;

    // 0x1411ff40e: mov rax, qword ptr [rbp - 0xa8]
    rax = v3051;

    // 0x1411ff415: imul rdx, rax
    rdx = t167;

    // 0x1411ff419: sub rax, rdi
    rax = t168;

    // 0x1411ff420: sub rdx, rdi
    rdx = t169;

    // 0x1411ff423: lea rcx, [rax + rdi]
    rcx = v6753;

    // 0x1411ff427: sub rdx, rax
    rdx = v6835;

    // 0x1411ff42a: mov rax, qword ptr [rbp - 0x50]
    rax = v6122;

    // 0x1411ff42e: mov r13, rax
    r13 = v6853;

    // 0x1411ff431: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5728;

    // 0x1411ff438: or r13, rsi
    r13 = v6857;

    // 0x1411ff43f: add rdx, rcx
    rdx = v6843;

    // 0x1411ff442: or rsi, r8
    rsi = v6780;

    // 0x1411ff445: mov r11, rsi
    r11 = v6878;

    // 0x1411ff448: mov r9, rsi
    r9 = v6878;

    // 0x1411ff44b: or r11, r10
    r11 = v6813;

    // 0x1411ff452: or r11, rax
    r11 = v6853;

    // 0x1411ff455: mov rbx, rax
    rbx = v6853;

    // 0x1411ff471: mov rax, qword ptr [rbp - 0x108]
    rax = v3064;

    // 0x1411ff478: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5401;

    // 0x1411ff47c: sub rcx, rax
    rcx = t170;

    // 0x1411ff483: add rcx, rax
    rcx = v6930;

    // 0x1411ff48a: mov rax, qword ptr [rbp - 0xe8]
    rax = v3975;

    // 0x1411ff491: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5386;

    // 0x1411ff495: sub rcx, rax
    rcx = t171;

    // 0x1411ff49c: add rcx, rax
    rcx = v6965;

    // 0x1411ff4b5: add rdi, r12
    rdi = v6528;

    // 0x1411ff4b8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4534;

    // 0x1411ff4bc: mov rax, qword ptr [rbp - 0x118]
    rax = v2989;

    // 0x1411ff4c3: imul rcx, rax
    rcx = t172;

    // 0x1411ff4c7: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3019;

    // 0x1411ff4ce: sub rsi, rcx
    rsi = t173;

    // 0x1411ff4d5: or r9, rbx
    r9 = v6914;

    // 0x1411ff4d8: sub rax, rcx
    rax = t174;

    // 0x1411ff4db: sub rax, rsi
    rax = v7047;

    // 0x1411ff4e2: add r11, r8
    r11 = v6922;

    // 0x1411ff4e5: add rcx, r8
    rcx = t175;

    // 0x1411ff4e8: add rcx, rsi
    rcx = v7075;

    // 0x1411ff4eb: add rcx, rax
    rcx = v7083;

    // 0x1411ff4ee: mov rax, qword ptr [rbp - 0x128]
    rax = v3094;

    // 0x1411ff4f5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5356;

    // 0x1411ff4f9: sub rsi, rax
    rsi = t176;

    // 0x1411ff500: add rsi, rax
    rsi = v7099;

    // 0x1411ff507: mov rax, qword ptr [rbp - 0x130]
    rax = v3107;

    // 0x1411ff50e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5341;

    // 0x1411ff512: sub rsi, rax
    rsi = t177;

    // 0x1411ff519: add rsi, rax
    rsi = v7134;

    // 0x1411ff520: mov rax, qword ptr [rbp - 0x138]
    rax = v3120;

    // 0x1411ff527: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5371;

    // 0x1411ff52b: sub rsi, rax
    rsi = t178;

    // 0x1411ff532: add rsi, rax
    rsi = v7169;

    // 0x1411ff539: mov r9, qword ptr [rbp - 0x88]
    r9 = v2882;

    // 0x1411ff540: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3146;

    // 0x1411ff547: sub r9, rbx
    r9 = v7204;

    // 0x1411ff54a: mov r8, qword ptr [rbp - 0x90]
    r8 = v2903;

    // 0x1411ff551: mov r10, qword ptr [rbp - 0x148]
    r10 = v3133;

    // 0x1411ff558: sbb r8, r10
    r8 = v7216;

    // 0x1411ff565: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2826;

    // 0x1411ff573: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5847;

    // 0x1411ff58a: mov rsi, r9
    rsi = v7208;

    // 0x1411ff591: add rsi, rbx
    rsi = v7206;

    // 0x1411ff5a5: mov esi, eax
    rsi = t179;

    // 0x1411ff5ad: and esi, r14d
    rsi = t180;

    // 0x1411ff5b6: mov r8d, eax
    r8 = t181;

    // 0x1411ff5b9: and r8d, r10d
    r8 = t182;

    // 0x1411ff5bc: add r8d, r8d
    r8 = t183;

    // 0x1411ff5bf: add r10d, eax
    r10 = t184;

    // 0x1411ff5c2: and r10d, r14d
    r10 = t185;

    // 0x1411ff5c5: neg r8d
    r8 = t186;

    // 0x1411ff5c8: add r8d, eax
    r8 = t187;

    // 0x1411ff5cb: add r8d, 0x1d9d00
    r8 = t188;

    // 0x1411ff5d2: and r8d, r14d
    r8 = t189;

    // 0x1411ff5d5: mov r9, rax
    r9 = v7169;

    // 0x1411ff5d8: shr r9, 0x16
    r9 = t190;

    // 0x1411ff5dc: mov ebx, r9d
    rbx = t191;

    // 0x1411ff5df: and ebx, r14d
    rbx = t192;

    // 0x1411ff5e8: mov r14, rax
    r14 = v7169;

    // 0x1411ff5eb: shr r14, 0x15
    r14 = t193;

    // 0x1411ff5ef: and r14d, 0x247ba0
    r14 = t194;

    // 0x1411ff5fc: seta r15b
    r15 = t195;

    // 0x1411ff603: adc r9d, 0x323dd0
    r9 = t196;

    // 0x1411ff60a: mov r10d, r9d
    r10 = t196;

    // 0x1411ff60d: sub r10d, r14d
    r10 = t197;

    // 0x1411ff610: sub r10d, r15d
    r10 = t198;

    // 0x1411ff613: mov esi, r10d
    rsi = t198;

    // 0x1411ff616: shl r10, 0x16
    r10 = t199;

    // 0x1411ff61a: or r8, r10
    r8 = t200;

    // 0x1411ff61d: and esi, r12d
    rsi = t201;

    // 0x1411ff620: and r9d, r12d
    r9 = t202;

    // 0x1411ff623: mov r10, rax
    r10 = v7169;

    // 0x1411ff626: shr r10, 0x2c
    r10 = t203;

    // 0x1411ff62a: shr rax, 0x2b
    rax = t204;

    // 0x1411ff62e: and eax, 0xbc1b9
    rax = t205;

    // 0x1411ff633: or r14d, r15d
    r14 = t206;

    // 0x1411ff636: neg r14d
    r14 = t207;

    // 0x1411ff643: sete r12b
    r12 = t208;

    // 0x1411ff647: and r12d, r15d
    r12 = t209;

    // 0x1411ff650: seta r14b
    r14 = t210;

    // 0x1411ff654: or r14d, r12d
    r14 = t211;

    // 0x1411ff657: add r14d, eax
    r14 = t212;

    // 0x1411ff65d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6144;

    // 0x1411ff661: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x1411ff676: mov rax, qword ptr [rbp - 0x10]
    rax = v6946;

    // 0x1411ff67f: mov rax, qword ptr [rbp - 0x18]
    rax = v6981;

    // 0x1411ff69b: mov rax, qword ptr [rbp - 0x38]
    rax = v7115;

    // 0x1411ff6a7: mov rax, qword ptr [rbp - 0x40]
    rax = v7150;

    // 0x1411ff6b3: mov rax, qword ptr [rbp - 0x20]
    rax = v7185;

    // 0x1411ff6bf: mov rax, qword ptr [rbp - 0x88]
    rax = v7283;

    // 0x1411ff6ce: mov rax, qword ptr [rbp - 0x90]
    rax = v7302;

    // 0x1411ff6dd: adc r10d, 0
    r10 = t213;

    // 0x1411ff6e1: sub r10d, r14d
    r10 = t214;

    // 0x1411ff6ee: and r8, rax
    r8 = t215;

    // 0x1411ff6f1: add r10d, 0xde0dc
    r10 = t216;

    // 0x1411ff6f8: shl r10, 0x2c
    r10 = t217;

    // 0x1411ff6fc: or r8, r10
    r8 = t218;

    // 0x1411ff709: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3159;

    // 0x1411ff710: imul rax, rcx
    rax = t219;

    // 0x1411ff714: sub rcx, r8
    rcx = t220;

    // 0x1411ff71c: sub rax, r8
    rax = t221;

    // 0x1411ff71f: sub rax, rcx
    rax = v7860;

    // 0x1411ff726: add rax, rcx
    rax = v7856;

    // 0x1411ff729: add rax, r8
    rax = v7833;

    // 0x1411ff73e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x1411ff745: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3038;

    // 0x1411ff74c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4295;

    // 0x1411ff753: add rdx, rsi
    rdx = t222;

    // 0x1411ff756: sub rax, rdx
    rax = t223;

    // 0x1411ff763: add rcx, rax
    rcx = t224;

    // 0x1411ff766: mov r10, qword ptr [rbp - 0x30]
    r10 = v6771;

    // 0x1411ff76e: mov rax, qword ptr [rbp - 0xd8]
    rax = v5558;

    // 0x1411ff775: sub rax, rdx
    rax = t225;

    // 0x1411ff778: sub rax, rcx
    rax = v7956;

    // 0x1411ff77b: mov r8, rax
    r8 = v7964;

    // 0x1411ff788: add rax, r8
    rax = t226;

    // 0x1411ff78b: add rcx, rdx
    rcx = v7922;

    // 0x1411ff798: add rdx, rcx
    rdx = t227;

    // 0x1411ff79f: add rdx, rax
    rdx = v7994;

    // 0x1411ff7b4: add rax, qword ptr [rbp - 0x78]
    rax = t228;

    // 0x1411ff7b8: mov rdx, rsi
    rdx = v7918;

    // 0x1411ff7bb: mov r9, qword ptr [rbp - 0x150]
    r9 = v3079;

    // 0x1411ff7da: mov rsi, rdx
    rsi = v8039;

    // 0x1411ff7dd: sub rcx, rax
    rcx = v8060;

    // 0x1411ff7fe: add rax, rcx
    rax = v8090;

    // 0x1411ff801: add rax, rdx
    rax = v8102;

    // 0x1411ff822: add rax, rcx
    rax = v8090;

    // 0x1411ff83d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4534;

    // 0x1411ff841: imul rax, rdx
    rax = t229;

    // 0x1411ff84f: imul rcx, rdx
    rcx = t230;

    // 0x1411ff85d: add rdx, rcx
    rdx = t231;

    // 0x1411ff865: sub rcx, rdx
    rcx = v8180;

    // 0x1411ff872: add rsi, rcx
    rsi = t232;

    // 0x1411ff879: sub rcx, rsi
    rcx = v8198;

    // 0x1411ff886: add r8, rcx
    r8 = t233;

    // 0x1411ff88d: add rax, r9
    rax = t234;

    // 0x1411ff890: add rax, rdx
    rax = v8242;

    // 0x1411ff893: add rax, rsi
    rax = v8250;

    // 0x1411ff896: add rax, r8
    rax = v8258;

    // 0x1411ff8a3: add rcx, rax
    rcx = t235;

    // 0x1411ff8a6: add rcx, rbx
    rcx = t236;

    // 0x1411ff8b0: pop rbp
    rbp = v2057;

    // 0x14044196b: mov rsp, r12
    rsp = v7642;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6870;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7067;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7677;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7690;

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
    rax = v7010;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7091;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7725;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7738;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7751;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7888;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e4f9: mov rsi, r8
    rsi = v8324;

    // 0x14010e4fc: mov rax, rcx
    rax = v8318;

    // 0x14010e4ff: movabs r8, 0xa54ed725191fd339
    r8 = 0xa54ed725191fd339;

    // 0x14010e509: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14010e513: mov r10, rdx
    r10 = v8374;

    // 0x14010e516: imul r10, r9
    r10 = t237;

    // 0x14010e51a: mov rbx, r10
    rbx = v8462;

    // 0x14010e51d: shr rbx, 0x20
    rbx = t238;

    // 0x14010e521: mov rcx, r10
    rcx = v8462;

    // 0x14010e524: shr rcx, 0x3c
    rcx = t239;

    // 0x14010e528: shr rbx, cl
    rbx = t240;

    // 0x14010e52b: xor rbx, r10
    rbx = t241;

    // 0x14010e52e: imul rbx, r9
    rbx = t242;

    // 0x14010e532: xor rbx, rdx
    rbx = t243;

    // 0x14010e538: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14010e54b: imul rax, rbx
    rax = t244;

    // 0x14010e559: xor rdi, rdx
    rdi = t245;

    // 0x14010e55c: xor rdi, rax
    rdi = t246;

    // 0x14010e55f: imul rbx, r8
    rbx = t247;

    // 0x14010e56a: sub rax, rbx
    rax = t248;

    // 0x14010e56d: mov rcx, rdi
    rcx = v8537;

    // 0x14010e570: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee77 = t256;
    *(uint8_t*)0x7fff001fee76 = t257;
    *(uint8_t*)0x7fff001fee75 = t258;
    *(uint8_t*)0x7fff001fee74 = t259;
    *(uint8_t*)0x7fff001fee73 = t260;
    *(uint8_t*)0x7fff001fee72 = t261;
    *(uint8_t*)0x7fff001fee71 = t262;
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
    *(uint8_t*)0x7fff001fee97 = t263;
    *(uint8_t*)0x7fff001fee96 = t264;
    *(uint8_t*)0x7fff001fee95 = t265;
    *(uint8_t*)0x7fff001fee94 = t266;
    *(uint8_t*)0x7fff001fee93 = t267;
    *(uint8_t*)0x7fff001fee92 = t268;
    *(uint8_t*)0x7fff001fee91 = t269;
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
    *(uint8_t*)0x7fff001feecf = t270;
    *(uint8_t*)0x7fff001feece = t271;
    *(uint8_t*)0x7fff001feecd = t272;
    *(uint8_t*)0x7fff001feecc = t273;
    *(uint8_t*)0x7fff001feecb = t274;
    *(uint8_t*)0x7fff001feeca = t275;
    *(uint8_t*)0x7fff001feec9 = t276;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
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
    *(uint8_t*)0x7fff001fef2f = t284;
    *(uint8_t*)0x7fff001fef2e = t285;
    *(uint8_t*)0x7fff001fef2d = t286;
    *(uint8_t*)0x7fff001fef2c = t287;
    *(uint8_t*)0x7fff001fef2b = t288;
    *(uint8_t*)0x7fff001fef2a = t289;
    *(uint8_t*)0x7fff001fef29 = t290;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t291;
    *(uint8_t*)0x7fff001fef3e = t292;
    *(uint8_t*)0x7fff001fef3d = t293;
    *(uint8_t*)0x7fff001fef3c = t294;
    *(uint8_t*)0x7fff001fef3b = t295;
    *(uint8_t*)0x7fff001fef3a = t296;
    *(uint8_t*)0x7fff001fef39 = t297;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t298;
    *(uint8_t*)0x7fff001fef46 = t299;
    *(uint8_t*)0x7fff001fef45 = t300;
    *(uint8_t*)0x7fff001fef44 = t301;
    *(uint8_t*)0x7fff001fef43 = t302;
    *(uint8_t*)0x7fff001fef42 = t303;
    *(uint8_t*)0x7fff001fef41 = t304;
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
    *(uint8_t*)0x7fff001fef67 = t305;
    *(uint8_t*)0x7fff001fef66 = t306;
    *(uint8_t*)0x7fff001fef65 = t307;
    *(uint8_t*)0x7fff001fef64 = t308;
    *(uint8_t*)0x7fff001fef63 = t309;
    *(uint8_t*)0x7fff001fef62 = t310;
    *(uint8_t*)0x7fff001fef61 = t311;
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
    *(uint8_t*)0x7fff001fef97 = t312;
    *(uint8_t*)0x7fff001fef96 = t313;
    *(uint8_t*)0x7fff001fef95 = t314;
    *(uint8_t*)0x7fff001fef94 = t315;
    *(uint8_t*)0x7fff001fef93 = t316;
    *(uint8_t*)0x7fff001fef92 = t317;
    *(uint8_t*)0x7fff001fef91 = t318;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t319;
    *(uint8_t*)0x7fff001fef9e = t320;
    *(uint8_t*)0x7fff001fef9d = t321;
    *(uint8_t*)0x7fff001fef9c = t322;
    *(uint8_t*)0x7fff001fef9b = t323;
    *(uint8_t*)0x7fff001fef9a = t324;
    *(uint8_t*)0x7fff001fef99 = t325;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t326;
    *(uint8_t*)0x7fff001fefb6 = t327;
    *(uint8_t*)0x7fff001fefb5 = t328;
    *(uint8_t*)0x7fff001fefb4 = t329;
    *(uint8_t*)0x7fff001fefb3 = t330;
    *(uint8_t*)0x7fff001fefb2 = t331;
    *(uint8_t*)0x7fff001fefb1 = t332;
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

    // 0x140413ec9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f6d9ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f6d9ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140f6d9cf: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1411fe735: push rbp
    *(uint8_t*)0x7fff001fee37 = t305;
    *(uint8_t*)0x7fff001fee36 = t306;
    *(uint8_t*)0x7fff001fee35 = t307;
    *(uint8_t*)0x7fff001fee34 = t308;
    *(uint8_t*)0x7fff001fee33 = t309;
    *(uint8_t*)0x7fff001fee32 = t310;
    *(uint8_t*)0x7fff001fee31 = t311;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411fe75d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x822e6d3f7ac02d1a;

    // 0x1411fe7ac: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2882;

    // 0x1411fe7bc: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2903;

    // 0x1411fe7e1: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x61;
    *(uint8_t*)0x7fff001fed26 = 0xd6;
    *(uint8_t*)0x7fff001fed25 = 0x52;
    *(uint8_t*)0x7fff001fed24 = 0xe0;
    *(uint8_t*)0x7fff001fed23 = 0x6;
    *(uint8_t*)0x7fff001fed22 = 0xe2;
    *(uint8_t*)0x7fff001fed21 = 0x22;
    *(uint64_t*)0x7fff001fed20 = v2937;

    // 0x1411fe7fd: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t333;
    *(uint8_t*)0x7fff001fed36 = t334;
    *(uint8_t*)0x7fff001fed35 = t335;
    *(uint8_t*)0x7fff001fed34 = t336;
    *(uint8_t*)0x7fff001fed33 = t337;
    *(uint8_t*)0x7fff001fed32 = t338;
    *(uint8_t*)0x7fff001fed31 = t339;
    *(uint64_t*)0x7fff001fed30 = v2968;

    // 0x1411fe80f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t340;
    *(uint8_t*)0x7fff001fed1e = t341;
    *(uint8_t*)0x7fff001fed1d = t342;
    *(uint8_t*)0x7fff001fed1c = t343;
    *(uint8_t*)0x7fff001fed1b = t344;
    *(uint8_t*)0x7fff001fed1a = t345;
    *(uint8_t*)0x7fff001fed19 = t346;
    *(uint64_t*)0x7fff001fed18 = v2989;

    // 0x1411fe816: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1411fe825: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x76;
    *(uint8_t*)0x7fff001fed16 = 0xa1;
    *(uint8_t*)0x7fff001fed15 = 0x81;
    *(uint8_t*)0x7fff001fed14 = 0xae;
    *(uint8_t*)0x7fff001fed13 = 0xae;
    *(uint8_t*)0x7fff001fed12 = 0x76;
    *(uint8_t*)0x7fff001fed11 = 0xb4;
    *(uint64_t*)0x7fff001fed10 = v3019;

    // 0x1411fe830: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x50;
    *(uint8_t*)0x7fff001fed76 = 0xb4;
    *(uint8_t*)0x7fff001fed75 = 0xaa;
    *(uint8_t*)0x7fff001fed74 = 0x7f;
    *(uint8_t*)0x7fff001fed73 = 0x5f;
    *(uint8_t*)0x7fff001fed72 = 0x4;
    *(uint8_t*)0x7fff001fed71 = 0xce;
    *(uint64_t*)0x7fff001fed70 = v3038;

    // 0x1411fe83c: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t347;
    *(uint8_t*)0x7fff001fed8e = t348;
    *(uint8_t*)0x7fff001fed8d = t349;
    *(uint8_t*)0x7fff001fed8c = t350;
    *(uint8_t*)0x7fff001fed8b = t351;
    *(uint8_t*)0x7fff001fed8a = t352;
    *(uint8_t*)0x7fff001fed89 = t353;
    *(uint64_t*)0x7fff001fed88 = v3051;

    // 0x1411fe848: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t354;
    *(uint8_t*)0x7fff001fed2e = t355;
    *(uint8_t*)0x7fff001fed2d = t356;
    *(uint8_t*)0x7fff001fed2c = t357;
    *(uint8_t*)0x7fff001fed2b = t358;
    *(uint8_t*)0x7fff001fed2a = t359;
    *(uint8_t*)0x7fff001fed29 = t360;
    *(uint64_t*)0x7fff001fed28 = v3064;

    // 0x1411fe867: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3081;

    // 0x1411fe876: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t361;
    *(uint8_t*)0x7fff001fed0e = t362;
    *(uint8_t*)0x7fff001fed0d = t363;
    *(uint8_t*)0x7fff001fed0c = t364;
    *(uint8_t*)0x7fff001fed0b = t365;
    *(uint8_t*)0x7fff001fed0a = t366;
    *(uint8_t*)0x7fff001fed09 = t367;
    *(uint64_t*)0x7fff001fed08 = v3094;

    // 0x1411fe885: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t368;
    *(uint8_t*)0x7fff001fed06 = t369;
    *(uint8_t*)0x7fff001fed05 = t370;
    *(uint8_t*)0x7fff001fed04 = t371;
    *(uint8_t*)0x7fff001fed03 = t372;
    *(uint8_t*)0x7fff001fed02 = t373;
    *(uint8_t*)0x7fff001fed01 = t374;
    *(uint64_t*)0x7fff001fed00 = v3107;

    // 0x1411fe894: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t375;
    *(uint8_t*)0x7fff001fecfe = t376;
    *(uint8_t*)0x7fff001fecfd = t377;
    *(uint8_t*)0x7fff001fecfc = t378;
    *(uint8_t*)0x7fff001fecfb = t379;
    *(uint8_t*)0x7fff001fecfa = t380;
    *(uint8_t*)0x7fff001fecf9 = t381;
    *(uint64_t*)0x7fff001fecf8 = v3120;

    // 0x1411fe8a3: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3133;

    // 0x1411fe8b2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3146;

    // 0x1411fe8c1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t382;
    *(uint8_t*)0x7fff001fed86 = t383;
    *(uint8_t*)0x7fff001fed85 = t384;
    *(uint8_t*)0x7fff001fed84 = t385;
    *(uint8_t*)0x7fff001fed83 = t386;
    *(uint8_t*)0x7fff001fed82 = t387;
    *(uint8_t*)0x7fff001fed81 = t388;
    *(uint64_t*)0x7fff001fed80 = v3159;

    // 0x1411fe989: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3393;

    // 0x1411fe991: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3408;

    // 0x1411fe9bc: cmp rdi, r11
    *(bytes<0>*)<sym> = 0xd06c41afc44b557c;

    // 0x1411fe9c3: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3470;

    // 0x1411fe9c7: mov dword ptr [rdx + r10], ebx
    *(uint32_t*)0x7fff001fecd0 = 0x3dec15ce;

    // 0x1411fea2c: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v3079;

    // 0x1411fea5d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3662;

    // 0x1411fea7e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3700;

    // 0x1411fea9f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3738;

    // 0x1411feac0: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3776;

    // 0x1411feae1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3814;

    // 0x1411feb0c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x13;
    *(uint8_t*)0x7fff001fedb6 = 0x92;
    *(uint8_t*)0x7fff001fedb5 = 0x38;
    *(uint8_t*)0x7fff001fedb4 = 0xef;
    *(uint8_t*)0x7fff001fedb3 = 0xc0;
    *(uint8_t*)0x7fff001fedb2 = 0x76;
    *(uint8_t*)0x7fff001fedb1 = 0xdc;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x1411feb42: mov ecx, edx
    *(bytes<0>*)<sym> = t389;

    // 0x1411feb81: mov ecx, edx
    *(bytes<0>*)<sym> = t390;

    // 0x1411febb0: mov ecx, edx
    *(bytes<0>*)<sym> = t391;

    // 0x1411febd9: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t392;
    *(uint8_t*)0x7fff001fed4e = t393;
    *(uint8_t*)0x7fff001fed4d = t394;
    *(uint8_t*)0x7fff001fed4c = t395;
    *(uint8_t*)0x7fff001fed4b = t396;
    *(uint8_t*)0x7fff001fed4a = t397;
    *(uint8_t*)0x7fff001fed49 = t398;
    *(uint64_t*)0x7fff001fed48 = v3975;

    // 0x1411febf6: mov ecx, r14d
    *(bytes<0>*)<sym> = t399;

    // 0x1411fec13: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2826;

    // 0x1411fec22: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4199;

    // 0x1411fec2e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4216;

    // 0x1411fec3a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4233;

    // 0x1411fec46: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4250;

    // 0x1411fec4e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4265;

    // 0x1411fec56: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4280;

    // 0x1411fec5d: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t400;
    *(uint8_t*)0x7fff001fed3e = t401;
    *(uint8_t*)0x7fff001fed3d = t402;
    *(uint8_t*)0x7fff001fed3c = t403;
    *(uint8_t*)0x7fff001fed3b = t404;
    *(uint8_t*)0x7fff001fed3a = t405;
    *(uint8_t*)0x7fff001fed39 = t406;
    *(uint64_t*)0x7fff001fed38 = v4295;

    // 0x1411fec9b: mov ecx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x1411fecb6: cmp r11, rax
    *(bytes<0>*)<sym> = t408;

    // 0x1411fecc4: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint8_t*)0x7fff001fecd8 = 0xff;
    *(uint8_t*)0x7fff001fecd7 = 0x63;
    *(uint8_t*)0x7fff001fecd6 = 0xa5;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0x8c;
    *(uint8_t*)0x7fff001fecd3 = 0x3d;
    *(uint8_t*)0x7fff001fecd2 = 0xcc;
    *(uint8_t*)0x7fff001fecd1 = 0x16;
    *(uint128_t*)0x7fff001fecd0 = 0xffffffffffffffff63a57f8c3dcc1632;

    // 0x1411fed0d: mov ecx, edx
    *(bytes<0>*)<sym> = t409;

    // 0x1411fed20: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe4;
    *(uint64_t*)0x7fff001ff008 = v4520;

    // 0x1411fed24: and r11d, r13d
    *(bytes<0>*)<sym> = t410;

    // 0x1411fed27: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t411;
    *(uint8_t*)0x7fff001fedde = t412;
    *(uint8_t*)0x7fff001feddd = t413;
    *(uint8_t*)0x7fff001feddc = t414;
    *(uint8_t*)0x7fff001feddb = t415;
    *(uint8_t*)0x7fff001fedda = t416;
    *(uint8_t*)0x7fff001fedd9 = t417;
    *(uint64_t*)0x7fff001fedd8 = v4534;

    // 0x1411fed55: mov ecx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x1411fed97: mov ecx, edx
    *(bytes<0>*)<sym> = t419;

    // 0x1411fedc3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4719;

    // 0x1411fee01: mov ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x1411fee20: cmp r9, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x1411fee34: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4848;

    // 0x1411fee5b: mov ecx, edx
    *(bytes<0>*)<sym> = t422;

    // 0x1411fee91: cmp r12, rax
    *(bytes<0>*)<sym> = 0xab54271c3ae97f92;

    // 0x1411feed1: mov ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1411fef00: mov ecx, edx
    *(bytes<0>*)<sym> = t424;

    // 0x1411fef42: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x1411fef74: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5229;

    // 0x1411fefa8: mov ecx, edx
    *(bytes<0>*)<sym> = t426;

    // 0x1411fefc4: cmp r14, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x1411fefd6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5341;

    // 0x1411fefe2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5356;

    // 0x1411fefee: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5371;

    // 0x1411feffa: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5386;

    // 0x1411ff006: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5401;

    // 0x1411ff01f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5424;

    // 0x1411ff046: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x1411ff055: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t429;
    *(uint8_t*)0x7fff001fedbe = t430;
    *(uint8_t*)0x7fff001fedbd = t431;
    *(uint8_t*)0x7fff001fedbc = t432;
    *(uint8_t*)0x7fff001fedbb = t433;
    *(uint8_t*)0x7fff001fedba = t434;
    *(uint8_t*)0x7fff001fedb9 = t435;
    *(uint64_t*)0x7fff001fedb8 = v5498;

    // 0x1411ff05f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v4985;

    // 0x1411ff063: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5246;

    // 0x1411ff105: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5728;

    // 0x1411ff11d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf48c396e6b5b4deb;

    // 0x1411ff124: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1411ff166: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb2558ef7d948feec;

    // 0x1411ff16d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5847;

    // 0x1411ff181: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x63;
    *(uint8_t*)0x7fff001fed5e = 0xa5;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0x8c;
    *(uint8_t*)0x7fff001fed5b = 0x3d;
    *(uint8_t*)0x7fff001fed5a = 0xcc;
    *(uint8_t*)0x7fff001fed59 = 0x16;
    *(uint64_t*)0x7fff001fed58 = v5558;

    // 0x1411ff1c2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1a1848b3dc1ccd19;

    // 0x1411ff1ca: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1411ff202: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x2a;
    *(uint8_t*)0x7fff001fed56 = 0x69;
    *(uint8_t*)0x7fff001fed55 = 0x3f;
    *(uint8_t*)0x7fff001fed54 = 0x82;
    *(uint8_t*)0x7fff001fed53 = 0xb7;
    *(uint8_t*)0x7fff001fed52 = 0xc;
    *(uint8_t*)0x7fff001fed51 = 0xc0;
    *(uint64_t*)0x7fff001fed50 = v6032;

    // 0x1411ff244: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6122;

    // 0x1411ff24f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t443;
    *(uint8_t*)0x7fff001fedce = t444;
    *(uint8_t*)0x7fff001fedcd = t445;
    *(uint8_t*)0x7fff001fedcc = t446;
    *(uint8_t*)0x7fff001fedcb = t447;
    *(uint8_t*)0x7fff001fedca = t448;
    *(uint8_t*)0x7fff001fedc9 = t449;
    *(uint64_t*)0x7fff001fedc8 = v6144;

    // 0x1411ff273: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6190;

    // 0x1411ff2e4: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ff2ee: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ff31e: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ff32d: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ff378: cmp qword ptr [rbp - 0x60], r15
    *(bytes<0>*)<sym> = v6190;

    // 0x1411ff380: cmp rcx, r15
    *(bytes<0>*)<sym> = v6258;

    // 0x1411ff3a0: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ff3af: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ff3f3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6771;

    // 0x1411ff3fd: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6793;

    // 0x1411ff44e: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6813;

    // 0x1411ff486: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
    *(uint64_t*)0x7fff001fee20 = v6946;

    // 0x1411ff49f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t457;
    *(uint8_t*)0x7fff001fee1e = t458;
    *(uint8_t*)0x7fff001fee1d = t459;
    *(uint8_t*)0x7fff001fee1c = t460;
    *(uint8_t*)0x7fff001fee1b = t461;
    *(uint8_t*)0x7fff001fee1a = t462;
    *(uint8_t*)0x7fff001fee19 = t463;
    *(uint64_t*)0x7fff001fee18 = v6981;

    // 0x1411ff503: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t464;
    *(uint8_t*)0x7fff001fedfe = t465;
    *(uint8_t*)0x7fff001fedfd = t466;
    *(uint8_t*)0x7fff001fedfc = t467;
    *(uint8_t*)0x7fff001fedfb = t468;
    *(uint8_t*)0x7fff001fedfa = t469;
    *(uint8_t*)0x7fff001fedf9 = t470;
    *(uint64_t*)0x7fff001fedf8 = v7115;

    // 0x1411ff51c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t471;
    *(uint8_t*)0x7fff001fedf6 = t472;
    *(uint8_t*)0x7fff001fedf5 = t473;
    *(uint8_t*)0x7fff001fedf4 = t474;
    *(uint8_t*)0x7fff001fedf3 = t475;
    *(uint8_t*)0x7fff001fedf2 = t476;
    *(uint8_t*)0x7fff001fedf1 = t477;
    *(uint64_t*)0x7fff001fedf0 = v7150;

    // 0x1411ff535: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t478;
    *(uint8_t*)0x7fff001fee16 = t479;
    *(uint8_t*)0x7fff001fee15 = t480;
    *(uint8_t*)0x7fff001fee14 = t481;
    *(uint8_t*)0x7fff001fee13 = t482;
    *(uint8_t*)0x7fff001fee12 = t483;
    *(uint8_t*)0x7fff001fee11 = t484;
    *(uint64_t*)0x7fff001fee10 = v7185;

    // 0x1411ff594: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7283;

    // 0x1411ff59e: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7302;

    // 0x1411ff5a5: mov esi, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1411ff5ad: and esi, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x1411ff5b6: mov r8d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1411ff5b9: and r8d, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x1411ff5bc: add r8d, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x1411ff5bf: add r10d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1411ff5c2: and r10d, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x1411ff5c5: neg r8d
    *(bytes<0>*)<sym> = t491;

    // 0x1411ff5c8: add r8d, eax
    *(bytes<0>*)<sym> = t492;

    // 0x1411ff5cb: add r8d, 0x1d9d00
    *(bytes<0>*)<sym> = t493;

    // 0x1411ff5d2: and r8d, r14d
    *(bytes<0>*)<sym> = t494;

    // 0x1411ff5dc: mov ebx, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x1411ff5df: and ebx, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x1411ff5ef: and r14d, 0x247ba0
    *(bytes<0>*)<sym> = t497;

    // 0x1411ff5f9: cmp r8d, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x1411ff600: cmp r10d, esi
    *(bytes<0>*)<sym> = t499;

    // 0x1411ff603: adc r9d, 0x323dd0
    *(bytes<0>*)<sym> = t500;

    // 0x1411ff60d: sub r10d, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x1411ff610: sub r10d, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x1411ff61d: and esi, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x1411ff620: and r9d, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x1411ff62e: and eax, 0xbc1b9
    *(bytes<0>*)<sym> = t505;

    // 0x1411ff633: or r14d, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x1411ff636: neg r14d
    *(bytes<0>*)<sym> = t507;

    // 0x1411ff63c: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t508;

    // 0x1411ff647: and r12d, r15d
    *(bytes<0>*)<sym> = t509;

    // 0x1411ff64d: cmp esi, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x1411ff654: or r14d, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x1411ff657: add r14d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1411ff65a: cmp r9d, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x1411ff668: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t514;
    *(uint8_t*)0x7fff001fee46 = t515;
    *(uint8_t*)0x7fff001fee45 = t516;
    *(uint8_t*)0x7fff001fee44 = t517;
    *(uint8_t*)0x7fff001fee43 = t518;
    *(uint8_t*)0x7fff001fee42 = t519;
    *(uint8_t*)0x7fff001fee41 = t520;
    *(uint64_t*)0x7fff001fee40 = v7640;

    // 0x1411ff66c: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x4c;
    *(uint8_t*)0x7fff001fee4e = 0xe9;
    *(uint8_t*)0x7fff001fee4d = 0xba;
    *(uint8_t*)0x7fff001fee4c = 0x25;
    *(uint8_t*)0x7fff001fee4b = 0xcc;
    *(uint8_t*)0x7fff001fee4a = 0x47;
    *(uint8_t*)0x7fff001fee49 = 0x65;
    *(uint64_t*)0x7fff001fee48 = v6870;

    // 0x1411ff671: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v7067;

    // 0x1411ff67a: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t521;
    *(uint8_t*)0x7fff001fee96 = t522;
    *(uint8_t*)0x7fff001fee95 = t523;
    *(uint8_t*)0x7fff001fee94 = t524;
    *(uint8_t*)0x7fff001fee93 = t525;
    *(uint8_t*)0x7fff001fee92 = t526;
    *(uint8_t*)0x7fff001fee91 = t527;
    *(uint64_t*)0x7fff001fee90 = v7677;

    // 0x1411ff683: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t528;
    *(uint8_t*)0x7fff001feece = t529;
    *(uint8_t*)0x7fff001feecd = t530;
    *(uint8_t*)0x7fff001feecc = t531;
    *(uint8_t*)0x7fff001feecb = t532;
    *(uint8_t*)0x7fff001feeca = t533;
    *(uint8_t*)0x7fff001feec9 = t534;
    *(uint64_t*)0x7fff001feec8 = v7690;

    // 0x1411ff68b: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7010;

    // 0x1411ff693: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t535;
    *(uint8_t*)0x7fff001fef46 = t536;
    *(uint8_t*)0x7fff001fef45 = t537;
    *(uint8_t*)0x7fff001fef44 = t538;
    *(uint8_t*)0x7fff001fef43 = t539;
    *(uint8_t*)0x7fff001fef42 = t540;
    *(uint8_t*)0x7fff001fef41 = t541;
    *(uint64_t*)0x7fff001fef40 = v7091;

    // 0x1411ff69f: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v7725;

    // 0x1411ff6ab: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t549;
    *(uint8_t*)0x7fff001fef96 = t550;
    *(uint8_t*)0x7fff001fef95 = t551;
    *(uint8_t*)0x7fff001fef94 = t552;
    *(uint8_t*)0x7fff001fef93 = t553;
    *(uint8_t*)0x7fff001fef92 = t554;
    *(uint8_t*)0x7fff001fef91 = t555;
    *(uint64_t*)0x7fff001fef90 = v7738;

    // 0x1411ff6b7: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t556;
    *(uint8_t*)0x7fff001fef9e = t557;
    *(uint8_t*)0x7fff001fef9d = t558;
    *(uint8_t*)0x7fff001fef9c = t559;
    *(uint8_t*)0x7fff001fef9b = t560;
    *(uint8_t*)0x7fff001fef9a = t561;
    *(uint8_t*)0x7fff001fef99 = t562;
    *(uint64_t*)0x7fff001fef98 = v7751;

    // 0x1411ff6c6: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7764;

    // 0x1411ff6d5: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v7777;

    // 0x1411ff6dd: adc r10d, 0
    *(bytes<0>*)<sym> = t563;

    // 0x1411ff6e1: sub r10d, r14d
    *(bytes<0>*)<sym> = t564;

    // 0x1411ff6f1: add r10d, 0xde0dc
    *(bytes<0>*)<sym> = t565;

    // 0x1411ff72c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t566;
    *(uint8_t*)0x7fff001fefb6 = t567;
    *(uint8_t*)0x7fff001fefb5 = t568;
    *(uint8_t*)0x7fff001fefb4 = t569;
    *(uint8_t*)0x7fff001fefb3 = t570;
    *(uint8_t*)0x7fff001fefb2 = t571;
    *(uint8_t*)0x7fff001fefb1 = t572;
    *(uint64_t*)0x7fff001fefb0 = v7888;

    // 0x1411ff7a2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t573;
    *(uint8_t*)0x7fff001fefde = t574;
    *(uint8_t*)0x7fff001fefdd = t575;
    *(uint8_t*)0x7fff001fefdc = t576;
    *(uint8_t*)0x7fff001fefdb = t577;
    *(uint8_t*)0x7fff001fefda = t578;
    *(uint8_t*)0x7fff001fefd9 = t579;
    *(uint64_t*)0x7fff001fefd8 = v8006;

    // 0x1411ff804: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8110;

    // 0x1411ff82b: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8151;

    // 0x14044196e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x140441973;

    // 0x14044197b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x14044197f;

    // 0x14010e4f0: push r14
    *(uint8_t*)0x7fff001feff7 = t580;
    *(uint8_t*)0x7fff001feff6 = t581;
    *(uint8_t*)0x7fff001feff5 = t582;
    *(uint8_t*)0x7fff001feff4 = t583;
    *(uint8_t*)0x7fff001feff3 = t584;
    *(uint8_t*)0x7fff001feff2 = t585;
    *(uint8_t*)0x7fff001feff1 = t586;
    *(uint64_t*)0x7fff001feff0 = v8330;

    // 0x14010e4f2: push rsi
    *(uint8_t*)0x7fff001fefef = t587;
    *(uint8_t*)0x7fff001fefee = t588;
    *(uint8_t*)0x7fff001fefed = t589;
    *(uint8_t*)0x7fff001fefec = t590;
    *(uint8_t*)0x7fff001fefeb = t591;
    *(uint8_t*)0x7fff001fefea = t592;
    *(uint8_t*)0x7fff001fefe9 = t593;
    *(uint64_t*)0x7fff001fefe8 = v8338;

    // 0x14010e4f3: push rdi
    *(uint8_t*)0x7fff001fefe7 = t594;
    *(uint8_t*)0x7fff001fefe6 = t595;
    *(uint8_t*)0x7fff001fefe5 = t596;
    *(uint8_t*)0x7fff001fefe4 = t597;
    *(uint8_t*)0x7fff001fefe3 = t598;
    *(uint8_t*)0x7fff001fefe2 = t599;
    *(uint8_t*)0x7fff001fefe1 = t600;
    *(uint64_t*)0x7fff001fefe0 = v8370;

    // 0x14010e4f4: push rbx
    *(uint8_t*)0x7fff001fefdf = t601;
    *(uint8_t*)0x7fff001fefde = t602;
    *(uint8_t*)0x7fff001fefdd = t603;
    *(uint8_t*)0x7fff001fefdc = t604;
    *(uint8_t*)0x7fff001fefdb = t605;
    *(uint8_t*)0x7fff001fefda = t606;
    *(uint8_t*)0x7fff001fefd9 = t607;
    *(uint64_t*)0x7fff001fefd8 = v8368;

    // 0x14010e535: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff037 = 0x4c;
    *(uint8_t*)0x7fff001ff036 = 0xe9;
    *(uint8_t*)0x7fff001ff035 = 0xba;
    *(uint8_t*)0x7fff001ff034 = 0x25;
    *(uint8_t*)0x7fff001ff033 = 0xcc;
    *(uint8_t*)0x7fff001ff032 = 0x47;
    *(uint8_t*)0x7fff001ff031 = 0x65;
    *(uint64_t*)0x7fff001ff030 = v8454;

    // 0x14010e570: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x10;
    *(uint8_t*)0x7fff001fefa9 = 0xe5;
    *(uint64_t*)0x7fff001fefa8 = 0x14010e572;

    // 0xe8c7400563de7b5f: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t608;
    *(uint8_t*)0xe8c7400563de7b5f = t608;

    // 0xe8c7400563de7b61: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t609;
    *(uint8_t*)0xe8c7400563de7b5f = t609;

    // 0xe8c7400563de7b63: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t610;
    *(uint8_t*)0xe8c7400563de7b5f = t610;

    // 0xe8c7400563de7b65: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t611;
    *(uint8_t*)0xe8c7400563de7b5f = t611;

    // 0xe8c7400563de7b67: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t612;
    *(uint8_t*)0xe8c7400563de7b5f = t612;

    // 0xe8c7400563de7b69: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t613;
    *(uint8_t*)0xe8c7400563de7b5f = t613;

    // 0xe8c7400563de7b6b: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t614;
    *(uint8_t*)0xe8c7400563de7b5f = t614;

    // 0xe8c7400563de7b6d: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t615;
    *(uint8_t*)0xe8c7400563de7b5f = t615;

    // 0xe8c7400563de7b6f: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t616;
    *(uint8_t*)0xe8c7400563de7b5f = t616;

    // 0xe8c7400563de7b71: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t617;
    *(uint8_t*)0xe8c7400563de7b5f = t617;

    // 0xe8c7400563de7b73: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t618;
    *(uint8_t*)0xe8c7400563de7b5f = t618;

    // 0xe8c7400563de7b75: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t619;
    *(uint8_t*)0xe8c7400563de7b5f = t619;

    // 0xe8c7400563de7b77: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t620;
    *(uint8_t*)0xe8c7400563de7b5f = t620;

    // 0xe8c7400563de7b79: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t621;
    *(uint8_t*)0xe8c7400563de7b5f = t621;

    // 0xe8c7400563de7b7b: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t622;
    *(uint8_t*)0xe8c7400563de7b5f = t622;

    // 0xe8c7400563de7b7d: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t623;
    *(uint8_t*)0xe8c7400563de7b5f = t623;

    // 0xe8c7400563de7b7f: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t624;
    *(uint8_t*)0xe8c7400563de7b5f = t624;

    // 0xe8c7400563de7b81: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t625;
    *(uint8_t*)0xe8c7400563de7b5f = t625;

    // 0xe8c7400563de7b83: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t626;
    *(uint8_t*)0xe8c7400563de7b5f = t626;

    // 0xe8c7400563de7b85: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t627;
    *(uint8_t*)0xe8c7400563de7b5f = t627;

    // 0xe8c7400563de7b87: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t628;
    *(uint8_t*)0xe8c7400563de7b5f = t628;

    // 0xe8c7400563de7b89: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t629;
    *(uint8_t*)0xe8c7400563de7b5f = t629;

    // 0xe8c7400563de7b8b: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t630;
    *(uint8_t*)0xe8c7400563de7b5f = t630;

    // 0xe8c7400563de7b8d: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t631;
    *(uint8_t*)0xe8c7400563de7b5f = t631;

    // 0xe8c7400563de7b8f: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t632;
    *(uint8_t*)0xe8c7400563de7b5f = t632;

    // 0xe8c7400563de7b91: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t633;
    *(uint8_t*)0xe8c7400563de7b5f = t633;

    // 0xe8c7400563de7b93: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t634;
    *(uint8_t*)0xe8c7400563de7b5f = t634;

    // 0xe8c7400563de7b95: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t635;
    *(uint8_t*)0xe8c7400563de7b5f = t635;

    // 0xe8c7400563de7b97: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t636;
    *(uint8_t*)0xe8c7400563de7b5f = t636;

    // 0xe8c7400563de7b99: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t637;
    *(uint8_t*)0xe8c7400563de7b5f = t637;

    // 0xe8c7400563de7b9b: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t638;
    *(uint8_t*)0xe8c7400563de7b5f = t638;

    // 0xe8c7400563de7b9d: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t639;
    *(uint8_t*)0xe8c7400563de7b5f = t639;

    // 0xe8c7400563de7b9f: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t640;
    *(uint8_t*)0xe8c7400563de7b5f = t640;

    // 0xe8c7400563de7ba1: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t641;
    *(uint8_t*)0xe8c7400563de7b5f = t641;

    // 0xe8c7400563de7ba3: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t642;
    *(uint8_t*)0xe8c7400563de7b5f = t642;

    // 0xe8c7400563de7ba5: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t643;
    *(uint8_t*)0xe8c7400563de7b5f = t643;

    // 0xe8c7400563de7ba7: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t644;
    *(uint8_t*)0xe8c7400563de7b5f = t644;

    // 0xe8c7400563de7ba9: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t645;
    *(uint8_t*)0xe8c7400563de7b5f = t645;

    // 0xe8c7400563de7bab: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t646;
    *(uint8_t*)0xe8c7400563de7b5f = t646;

    // 0xe8c7400563de7bad: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t647;
    *(uint8_t*)0xe8c7400563de7b5f = t647;

    // 0xe8c7400563de7baf: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t648;
    *(uint8_t*)0xe8c7400563de7b5f = t648;

    // 0xe8c7400563de7bb1: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t649;
    *(uint8_t*)0xe8c7400563de7b5f = t649;

    // 0xe8c7400563de7bb3: add byte ptr [rax], al
    *(uint8_t*)0xe8c7400563de7b5f = t650;
    *(uint8_t*)0xe8c7400563de7b5f = t650;
```
