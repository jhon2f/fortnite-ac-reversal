# Devirtualized pseudocode — chain bdll_1803cfb39

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cfb39` |
| seed | `0x74f7de2b6eca6811` |
| insns_emulated | `3379` |
| expected_insns | `669` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe612fab571634d0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 684 |
| raw mem_writes | 6221 |
| stmts after lifting | 1779 |
| constant-only writes before fold | 922 |
| constant-only writes after fold  | 922 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 474 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x3f4d2c0edcbd9402
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xe612fab571634d0c
```

## CSE common sub-expressions

```
    t1 = (v2893 ^ v2247)
    t2 = (v2934 ^ v2932)
    t3 = (v2936 * v2932)
    t4 = (v2947 >> 0x3c)
    t5 = (v2956 >> 0x20)
    t6 = (v2958 >> (zext<64>(extract<7:0>(v2949)) & 0x3f))
    t7 = (v2974 ^ v2972)
    t8 = (v2976 * v2972)
    t9 = (v2987 >> 0x3c)
   t10 = (v2996 >> 0x20)
   t11 = (v2998 >> (zext<64>(extract<7:0>(v2989)) & 0x3f))
   t12 = (v2965 ^ v2943)
   t13 = (v3012 * v2932)
   t14 = (v3005 ^ v2983)
   t15 = (v3023 * v2972)
   t16 = (v3030 ^ v3019)
   t17 = (v3041 ^ v3034)
   t18 = (v3063 ^ v3050)
   t19 = (v3065 * v3050)
   t20 = (v3076 >> 0x3c)
   t21 = (v3085 >> 0x20)
   t22 = (v3087 >> (zext<64>(extract<7:0>(v3078)) & 0x3f))
   t23 = (v3094 ^ v3072)
   t24 = (v3101 * v3050)
   t25 = (v3108 ^ v3019)
   t26 = (v3119 ^ v3112)
   t27 = (v3121 | v3043)
   t28 = concat(0x0, ((v3140 == 1) ? 0x1 : 0x0))
   t29 = (v3146 ^ v3144)
   t30 = (v3148 * v3144)
   t31 = (v3159 >> 0x3c)
   t32 = (v3168 >> 0x20)
   t33 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t34 = (v3179 ^ v3155)
   t35 = (v3186 * v3144)
   t36 = (v3193 ^ v3019)
   t37 = concat(0x0, ((v3212 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3218)
   t39 = concat(extract<63:8>(v3219), 0x1)
   t40 = (v3976 ^ v3978)
   t41 = (v3980 * v3978)
   t42 = (v3991 >> 0x3c)
   t43 = (v4000 >> 0x20)
   t44 = (v4002 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t45 = (v4009 ^ v3987)
   t46 = (v4016 * v3978)
   t47 = (v4023 ^ v3019)
   t48 = (v4051 * v4053)
   t49 = (v4055 + v2234)
   t50 = (v4078 + v4027)
   t51 = (v4080 * v4053)
   t52 = (v4140 ^ v4138)
   t53 = (v4142 * v4138)
   t54 = (v4153 >> 0x3c)
   t55 = (v4162 >> 0x20)
   t56 = (v4164 >> (zext<64>(extract<7:0>(v4155)) & 0x3f))
   t57 = (v4171 ^ v4149)
   t58 = (v4178 * v4138)
   t59 = (v4191 ^ v4189)
   t60 = (v4193 * v4189)
   t61 = (v4204 >> 0x3c)
   t62 = (v4213 >> 0x20)
   t63 = (v4215 >> (zext<64>(extract<7:0>(v4206)) & 0x3f))
   t64 = (v4222 ^ v4200)
   t65 = (v4229 * v4189)
   t66 = (v4262 - v4088)
   t67 = (v4236 ^ v4185)
   t68 = (v4283 ^ v4276)
   t69 = concat(0x0, ((v4297 == 0) ? 0x1 : 0x0))
   t70 = (v4314 ^ v4312)
   t71 = (v4316 * v4312)
   t72 = (v4327 >> 0x3c)
   t73 = (v4336 >> 0x20)
   t74 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t75 = (v4345 ^ v4323)
   t76 = (v4421 * v4312)
   t77 = (v4428 ^ v4185)
   t78 = (v4439 ^ v4432)
   t79 = concat(0x0, ((v4453 == 0) ? 0x1 : 0x0))
   t80 = (v4448 | v4292)
   t81 = concat(extract<63:8>(v4292), ((v4464 == 1) ? 0x1 : 0x0))
   t82 = (v4470 ^ v4468)
   t83 = (v4472 * v4468)
   t84 = (v4483 >> 0x3c)
   t85 = (v4492 >> 0x20)
   t86 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t87 = (v4501 ^ v4479)
   t88 = (v4508 * v4468)
   t89 = concat(0x0, (0x1 & ((v4464 == 1) ? 0x1 : 0x0)))
   t90 = (v4515 ^ v4185)
   t91 = concat(0x0, ((v4555 == 0) ? 0x1 : 0x0))
   t92 = concat(0x0, ((v4555 == 1) ? 0x1 : 0x0))
   t93 = (v4136 ^ v4563)
   t94 = (v4565 * v4563)
   t95 = (v4576 >> 0x3c)
   t96 = (v4585 >> 0x20)
   t97 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
   t98 = zext<?>(v4602)
   t99 = zext<?>(v4605)
  t100 = (v4594 ^ v4572)
  t101 = (v4613 * v4563)
  t102 = (v4620 ^ v4185)
  t103 = (v4272 + v4088)
  t104 = (v4639 - v4631)
  t105 = (v4649 + v4641)
  t106 = (v4651 * v4606)
  t107 = (v4668 + v4631)
  t108 = (v4742 - v4716)
  t109 = (v4758 - v4716)
  t110 = (v4760 - v4754)
  t111 = (v4776 + v4768)
  t112 = (v4457 | v4557)
  t113 = (v4806 + v4027)
  t114 = (v4808 * v4816)
  t115 = (v4822 - v4818)
  t116 = (v4834 + v4818)
  t117 = (v4624 - v4838)
  t118 = (v4854 + v4846)
  t119 = (v4856 * v4672)
  t120 = (v4838 + v4877)
  t121 = (v4894 - v4892)
  t122 = (v4906 * v4816)
  t123 = (v4912 + v4908)
  t124 = (v4908 - v4922)
  t125 = (v4949 + v4941)
  t126 = (v4951 * v4864)
  t127 = (v4941 - v4959)
  t128 = (v4982 + v4974)
  t129 = (v5036 | v4299)
  t130 = (v5043 | v4804)
  t131 = (v5164 + v4716)
  t132 = (v5174 - v4716)
  t133 = (v5176 - v4754)
  t134 = (v5200 - v5166)
  t135 = (v5192 - v5210)
  t136 = (v5222 + v5214)
  t137 = (v5166 + v4352)
  t138 = (v5232 + v5210)
  t139 = (v5248 + v5240)
  t140 = (v5283 | v4672)
  t141 = (v5299 * v5306)
  t142 = (v5312 * v5306)
  t143 = (v5320 * v5314)
  t144 = (v5327 + v5308)
  t145 = (v5352 * v5354)
  t146 = (v5290 * v5354)
  t147 = (v5354 * v5375)
  t148 = (v5381 * v5371)
  t149 = (v5371 * v5350)
  t150 = (v5403 + v5377)
  t151 = (v5415 * v5417)
  t152 = (v5407 + v5417)
  t153 = (v5419 + v5407)
  t154 = (v4735 - v4838)
  t155 = (v5464 - v5472)
  t156 = (v5474 - v5482)
  t157 = (v5492 + v5484)
  t158 = (v5151 - v4838)
  t159 = (v5508 - v5472)
  t160 = (v5516 - v5482)
  t161 = (v5540 + v5532)
  t162 = (v4974 - v4992)
  t163 = (v5560 + v5552)
  t164 = (v5582 + v5574)
  t165 = (v5574 - v5594)
  t166 = (v5598 + v5606)
  t167 = (v5425 - v5616)
  t168 = (v5674 * v5676)
  t169 = (v5678 + v2794)
  t170 = (v5314 * v5692)
  t171 = (v5694 + v5690)
  t172 = (v5706 + v5331)
  t173 = (v5744 + v5356)
  t174 = (v5616 + v5746)
  t175 = (v4838 + v4352)
  t176 = (v5844 + v4877)
  t177 = (v5852 + v4926)
  t178 = (v5876 + v5868)
  t179 = (v4922 + v4059)
  t180 = (v5905 + v4959)
  t181 = (v5913 + v4992)
  t182 = (v5929 + v5594)
  t183 = (v5953 + v5945)
  t184 = (v5955 + v5262)
  t185 = (v6015 * v6149)
  t186 = (v6155 >> 0x20)
  t187 = (v6164 >> 0x3c)
  t188 = (v6157 >> (zext<64>(extract<7:0>(v6166)) & 0x3f))
  t189 = (v6173 ^ v6151)
  t190 = (v6180 * v6149)
  t191 = (v6187 ^ v6145)
  t192 = (v6198 * v6191)
  t193 = -(v6200)
  t194 = (v6216 * v6191)
  t195 = -(v6218)
  t196 = (v6234 * v6191)
  t197 = -(v6236)
  t198 = (v6252 * v6191)
  t199 = (v6258 ^ v6145)
  t200 = (v6260 ^ v6254)
  t201 = (v6274 * v6191)
  t202 = (v6280 - v6276)
  t203 = extract<63:56>(v2059)
  t204 = extract<55:48>(v2059)
  t205 = extract<47:40>(v2059)
  t206 = extract<39:32>(v2059)
  t207 = extract<31:24>(v2059)
  t208 = extract<23:16>(v2059)
  t209 = extract<15:8>(v2059)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2056)
  t218 = extract<55:48>(v2056)
  t219 = extract<47:40>(v2056)
  t220 = extract<39:32>(v2056)
  t221 = extract<31:24>(v2056)
  t222 = extract<23:16>(v2056)
  t223 = extract<15:8>(v2056)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2049)
  t232 = extract<55:48>(v2049)
  t233 = extract<47:40>(v2049)
  t234 = extract<39:32>(v2049)
  t235 = extract<31:24>(v2049)
  t236 = extract<23:16>(v2049)
  t237 = extract<15:8>(v2049)
  t238 = extract<63:56>(v2055)
  t239 = extract<55:48>(v2055)
  t240 = extract<47:40>(v2055)
  t241 = extract<39:32>(v2055)
  t242 = extract<31:24>(v2055)
  t243 = extract<23:16>(v2055)
  t244 = extract<15:8>(v2055)
  t245 = extract<63:56>(v2054)
  t246 = extract<55:48>(v2054)
  t247 = extract<47:40>(v2054)
  t248 = extract<39:32>(v2054)
  t249 = extract<31:24>(v2054)
  t250 = extract<23:16>(v2054)
  t251 = extract<15:8>(v2054)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2247)
  t260 = extract<55:48>(v2247)
  t261 = extract<47:40>(v2247)
  t262 = extract<39:32>(v2247)
  t263 = extract<31:24>(v2247)
  t264 = extract<23:16>(v2247)
  t265 = extract<15:8>(v2247)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2053)
  t274 = extract<55:48>(v2053)
  t275 = extract<47:40>(v2053)
  t276 = extract<39:32>(v2053)
  t277 = extract<31:24>(v2053)
  t278 = extract<23:16>(v2053)
  t279 = extract<15:8>(v2053)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v2901)
  t288 = extract<55:48>(v2901)
  t289 = extract<47:40>(v2901)
  t290 = extract<39:32>(v2901)
  t291 = extract<31:24>(v2901)
  t292 = extract<23:16>(v2901)
  t293 = extract<15:8>(v2901)
  t294 = extract<63:56>(v2794)
  t295 = extract<55:48>(v2794)
  t296 = extract<47:40>(v2794)
  t297 = extract<39:32>(v2794)
  t298 = extract<31:24>(v2794)
  t299 = extract<23:16>(v2794)
  t300 = extract<15:8>(v2794)
  t301 = (v3197 - v3204)
  t302 = (extract<31:0>(v3216) & extract<31:0>(v3142))
  t303 = extract<63:56>(v3219)
  t304 = extract<55:48>(v3219)
  t305 = extract<47:40>(v3219)
  t306 = extract<39:32>(v3219)
  t307 = extract<31:24>(v3218)
  t308 = extract<23:16>(v3218)
  t309 = extract<15:8>(v3218)
  t310 = extract<63:56>(v4059)
  t311 = extract<55:48>(v4059)
  t312 = extract<47:40>(v4059)
  t313 = extract<39:32>(v4059)
  t314 = extract<31:24>(v4059)
  t315 = extract<23:16>(v4059)
  t316 = extract<15:8>(v4059)
  t317 = extract<63:56>(v4365)
  t318 = extract<55:48>(v4365)
  t319 = extract<47:40>(v4365)
  t320 = extract<39:32>(v4365)
  t321 = extract<31:24>(v4365)
  t322 = extract<23:16>(v4365)
  t323 = extract<15:8>(v4365)
  t324 = extract<63:56>(v4378)
  t325 = extract<55:48>(v4378)
  t326 = extract<47:40>(v4378)
  t327 = extract<39:32>(v4378)
  t328 = extract<31:24>(v4378)
  t329 = extract<23:16>(v4378)
  t330 = extract<15:8>(v4378)
  t331 = extract<63:56>(v4404)
  t332 = extract<55:48>(v4404)
  t333 = extract<47:40>(v4404)
  t334 = extract<39:32>(v4404)
  t335 = extract<31:24>(v4404)
  t336 = extract<23:16>(v4404)
  t337 = extract<15:8>(v4404)
  t338 = (v4526 - v4533)
  t339 = (0x1 & ((v4464 == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v4601)
  t341 = (extract<31:0>(v4561) & v4602)
  t342 = extract<63:56>(v4778)
  t343 = extract<55:48>(v4778)
  t344 = extract<47:40>(v4778)
  t345 = extract<39:32>(v4778)
  t346 = extract<31:24>(v4778)
  t347 = extract<23:16>(v4778)
  t348 = extract<15:8>(v4778)
  t349 = extract<63:56>(v4672)
  t350 = extract<55:48>(v4672)
  t351 = extract<47:40>(v4672)
  t352 = extract<39:32>(v4672)
  t353 = extract<31:24>(v4605)
  t354 = extract<23:16>(v4605)
  t355 = extract<15:8>(v4605)
  t356 = extract<63:56>(v4877)
  t357 = extract<55:48>(v4877)
  t358 = extract<47:40>(v4877)
  t359 = extract<39:32>(v4877)
  t360 = extract<31:24>(v4877)
  t361 = extract<23:16>(v4877)
  t362 = extract<15:8>(v4877)
  t363 = extract<63:56>(v4926)
  t364 = extract<55:48>(v4926)
  t365 = extract<47:40>(v4926)
  t366 = extract<39:32>(v4926)
  t367 = extract<31:24>(v4926)
  t368 = extract<23:16>(v4926)
  t369 = extract<15:8>(v4926)
  t370 = extract<63:56>(v4959)
  t371 = extract<55:48>(v4959)
  t372 = extract<47:40>(v4959)
  t373 = extract<39:32>(v4959)
  t374 = extract<31:24>(v4959)
  t375 = extract<23:16>(v4959)
  t376 = extract<15:8>(v4959)
  t377 = extract<63:56>(v4992)
  t378 = extract<55:48>(v4992)
  t379 = extract<47:40>(v4992)
  t380 = extract<39:32>(v4992)
  t381 = extract<31:24>(v4992)
  t382 = extract<23:16>(v4992)
  t383 = extract<15:8>(v4992)
  t384 = extract<63:56>(v5262)
  t385 = extract<55:48>(v5262)
  t386 = extract<47:40>(v5262)
  t387 = extract<39:32>(v5262)
  t388 = extract<31:24>(v5262)
  t389 = extract<23:16>(v5262)
  t390 = extract<15:8>(v5262)
  t391 = extract<63:56>(v5331)
  t392 = extract<55:48>(v5331)
  t393 = extract<47:40>(v5331)
  t394 = extract<39:32>(v5331)
  t395 = extract<31:24>(v5331)
  t396 = extract<23:16>(v5331)
  t397 = extract<15:8>(v5331)
  t398 = extract<63:56>(v5356)
  t399 = extract<55:48>(v5356)
  t400 = extract<47:40>(v5356)
  t401 = extract<39:32>(v5356)
  t402 = extract<31:24>(v5356)
  t403 = extract<23:16>(v5356)
  t404 = extract<15:8>(v5356)
  t405 = extract<63:56>(v5388)
  t406 = extract<55:48>(v5388)
  t407 = extract<47:40>(v5388)
  t408 = extract<39:32>(v5388)
  t409 = extract<31:24>(v5388)
  t410 = extract<23:16>(v5388)
  t411 = extract<15:8>(v5388)
  t412 = extract<63:56>(v5720)
  t413 = extract<55:48>(v5720)
  t414 = extract<47:40>(v5720)
  t415 = extract<39:32>(v5720)
  t416 = extract<31:24>(v5720)
  t417 = extract<23:16>(v5720)
  t418 = extract<15:8>(v5720)
  t419 = extract<63:56>(v5710)
  t420 = extract<55:48>(v5710)
  t421 = extract<47:40>(v5710)
  t422 = extract<39:32>(v5710)
  t423 = extract<31:24>(v5710)
  t424 = extract<23:16>(v5710)
  t425 = extract<15:8>(v5710)
  t426 = extract<63:56>(v5762)
  t427 = extract<55:48>(v5762)
  t428 = extract<47:40>(v5762)
  t429 = extract<39:32>(v5762)
  t430 = extract<31:24>(v5762)
  t431 = extract<23:16>(v5762)
  t432 = extract<15:8>(v5762)
  t433 = extract<63:56>(v5886)
  t434 = extract<55:48>(v5886)
  t435 = extract<47:40>(v5886)
  t436 = extract<39:32>(v5886)
  t437 = extract<31:24>(v5886)
  t438 = extract<23:16>(v5886)
  t439 = extract<15:8>(v5886)
  t440 = extract<63:56>(v6021)
  t441 = extract<55:48>(v6021)
  t442 = extract<47:40>(v6021)
  t443 = extract<39:32>(v6021)
  t444 = extract<31:24>(v6021)
  t445 = extract<23:16>(v6021)
  t446 = extract<15:8>(v6021)
  t447 = extract<63:56>(v6025)
  t448 = extract<55:48>(v6025)
  t449 = extract<47:40>(v6025)
  t450 = extract<39:32>(v6025)
  t451 = extract<31:24>(v6025)
  t452 = extract<23:16>(v6025)
  t453 = extract<15:8>(v6025)
  t454 = extract<63:56>(v6041)
  t455 = extract<55:48>(v6041)
  t456 = extract<47:40>(v6041)
  t457 = extract<39:32>(v6041)
  t458 = extract<31:24>(v6041)
  t459 = extract<23:16>(v6041)
  t460 = extract<15:8>(v6041)
  t461 = extract<63:56>(v5999)
  t462 = extract<55:48>(v5999)
  t463 = extract<47:40>(v5999)
  t464 = extract<39:32>(v5999)
  t465 = extract<31:24>(v5999)
  t466 = extract<23:16>(v5999)
  t467 = extract<15:8>(v5999)
  t468 = extract<63:56>(v6033)
  t469 = extract<55:48>(v6033)
  t470 = extract<47:40>(v6033)
  t471 = extract<39:32>(v6033)
  t472 = extract<31:24>(v6033)
  t473 = extract<23:16>(v6033)
  t474 = extract<15:8>(v6033)
  t475 = extract<7:0>(v6276)
  t476 = (0x2 * extract<7:0>(v6276))
  t477 = (0x3 * extract<7:0>(v6276))
  t478 = (0x4 * extract<7:0>(v6276))
  t479 = (0x5 * extract<7:0>(v6276))
  t480 = (0x6 * extract<7:0>(v6276))
  t481 = (0x7 * extract<7:0>(v6276))
  t482 = (0x8 * extract<7:0>(v6276))
  t483 = (0x9 * extract<7:0>(v6276))
  t484 = (0xa * extract<7:0>(v6276))
  t485 = (0xb * extract<7:0>(v6276))
  t486 = (0xc * extract<7:0>(v6276))
  t487 = (0xd * extract<7:0>(v6276))
  t488 = (0xe * extract<7:0>(v6276))
  t489 = (0xf * extract<7:0>(v6276))
  t490 = (0x10 * extract<7:0>(v6276))
  t491 = (0x11 * extract<7:0>(v6276))
  t492 = (0x12 * extract<7:0>(v6276))
  t493 = (0x13 * extract<7:0>(v6276))
  t494 = (0x14 * extract<7:0>(v6276))
  t495 = (0x15 * extract<7:0>(v6276))
  t496 = (0x16 * extract<7:0>(v6276))
  t497 = (0x17 * extract<7:0>(v6276))
  t498 = (0x18 * extract<7:0>(v6276))
  t499 = (0x19 * extract<7:0>(v6276))
  t500 = (0x1a * extract<7:0>(v6276))
  t501 = (0x1b * extract<7:0>(v6276))
  t502 = (0x1c * extract<7:0>(v6276))
  t503 = (0x1d * extract<7:0>(v6276))
  t504 = (0x1e * extract<7:0>(v6276))
  t505 = (0x1f * extract<7:0>(v6276))
  t506 = (0x20 * extract<7:0>(v6276))
  t507 = (0x21 * extract<7:0>(v6276))
  t508 = (0x22 * extract<7:0>(v6276))
  t509 = (0x23 * extract<7:0>(v6276))
  t510 = (0x24 * extract<7:0>(v6276))
  t511 = (0x25 * extract<7:0>(v6276))
  t512 = (0x26 * extract<7:0>(v6276))
  t513 = (0x27 * extract<7:0>(v6276))
  t514 = (0x28 * extract<7:0>(v6276))
  t515 = (0x29 * extract<7:0>(v6276))
  t516 = (0x2a * extract<7:0>(v6276))
  t517 = (0x2b * extract<7:0>(v6276))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b18b29: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d1abf2: mov rbp, rsp
    rbp = v2770;

    // 0x180d1abfc: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180d1ac04: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x180d1ac0c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180d1ac26: mov rsi, rax
    rsi = v2815;

    // 0x180d1ac54: imul rax, rsi
    rax = v2859;

    // 0x180d1ac76: xor rdx, qword ptr [r12 + 0xf0]
    rdx = t1;

    // 0x180d1ac7e: mov rax, r12
    rax = v2673;

    // 0x180d1ac93: mov rsi, r11
    rsi = v2794;

    // 0x180d1ac96: xor rsi, rdx
    rsi = t2;

    // 0x180d1ac99: imul rsi, rdx
    rsi = t3;

    // 0x180d1ac9d: mov rcx, rsi
    rcx = v2943;

    // 0x180d1aca0: shr rcx, 0x3c
    rcx = t4;

    // 0x180d1aca4: mov r12, rsi
    r12 = v2943;

    // 0x180d1aca7: shr r12, 0x20
    r12 = t5;

    // 0x180d1acab: shr r12, cl
    r12 = t6;

    // 0x180d1acb8: mov r9, r11
    r9 = v2794;

    // 0x180d1acbb: xor r9, r8
    r9 = t7;

    // 0x180d1acbe: imul r9, r8
    r9 = t8;

    // 0x180d1acc2: mov rcx, r9
    rcx = v2983;

    // 0x180d1acc5: shr rcx, 0x3c
    rcx = t9;

    // 0x180d1acc9: mov r10, r9
    r10 = v2983;

    // 0x180d1accc: shr r10, 0x20
    r10 = t10;

    // 0x180d1acd0: shr r10, cl
    r10 = t11;

    // 0x180d1acd3: xor r12, rsi
    r12 = t12;

    // 0x180d1acd6: imul r12, rdx
    r12 = t13;

    // 0x180d1acda: xor r10, r9
    r10 = t14;

    // 0x180d1acdd: imul r10, r8
    r10 = t15;

    // 0x180d1ace1: xor r10, r12
    r10 = t16;

    // 0x180d1acee: xor rsi, r10
    rsi = t17;

    // 0x180d1ad02: mov r8, r11
    r8 = v2794;

    // 0x180d1ad05: xor r8, rdx
    r8 = t18;

    // 0x180d1ad08: imul r8, rdx
    r8 = t19;

    // 0x180d1ad0c: mov rcx, r8
    rcx = v3072;

    // 0x180d1ad0f: shr rcx, 0x3c
    rcx = t20;

    // 0x180d1ad13: mov r9, r8
    r9 = v3072;

    // 0x180d1ad16: shr r9, 0x20
    r9 = t21;

    // 0x180d1ad1a: shr r9, cl
    r9 = t22;

    // 0x180d1ad1d: xor r9, r8
    r9 = t23;

    // 0x180d1ad20: imul r9, rdx
    r9 = t24;

    // 0x180d1ad24: xor r9, r12
    r9 = t25;

    // 0x180d1ad31: xor rcx, r9
    rcx = t26;

    // 0x180d1ad36: or rcx, rsi
    rcx = t27;

    // 0x180d1ad39: sete dl
    rdx = t28;

    // 0x180d1ad46: mov r8, r11
    r8 = v2794;

    // 0x180d1ad49: xor r8, rsi
    r8 = t29;

    // 0x180d1ad4c: imul r8, rsi
    r8 = t30;

    // 0x180d1ad50: mov rcx, r8
    rcx = v3155;

    // 0x180d1ad53: shr rcx, 0x3c
    rcx = t31;

    // 0x180d1ad57: mov r9, r8
    r9 = v3155;

    // 0x180d1ad5a: shr r9, 0x20
    r9 = t32;

    // 0x180d1ad5e: mov rbx, qword ptr [rax + 0x170]
    rbx = v2411;

    // 0x180d1ad65: shr r9, cl
    r9 = t33;

    // 0x180d1ad68: xor r9, r8
    r9 = t34;

    // 0x180d1ad6b: imul r9, rsi
    r9 = t35;

    // 0x180d1ad6f: xor r9, r12
    r9 = t36;

    // 0x180d1ad84: sete al
    rax = t37;

    // 0x180d1ad87: and eax, edx
    rax = t38;

    // 0x180d1adad: seta al
    rax = t39;

    // 0x180d1adbd: mov r9, rbx
    r9 = v3177;

    // 0x180d1adc0: xor r9, rsi
    r9 = v3272;

    // 0x180d1adc7: mov rcx, r9
    rcx = v3283;

    // 0x180d1adce: mov r8, r9
    r8 = v3283;

    // 0x180d1ade9: mov r10, rbx
    r10 = v3177;

    // 0x180d1adec: xor r10, r9
    r10 = v3323;

    // 0x180d1adf3: mov rcx, r10
    rcx = v3334;

    // 0x180d1adfa: mov rsi, r10
    rsi = v3334;

    // 0x180d1ae18: mov r10, rbx
    r10 = v3177;

    // 0x180d1ae1b: xor r10, r9
    r10 = v3381;

    // 0x180d1ae22: mov rcx, r10
    rcx = v3392;

    // 0x180d1ae29: mov r11, r10
    r11 = v3392;

    // 0x180d1ae30: shr r11, cl
    r11 = v3407;

    // 0x180d1ae68: mov r10, rbx
    r10 = v3177;

    // 0x180d1ae6b: xor r10, rdx
    r10 = v3466;

    // 0x180d1ae72: mov rcx, r10
    rcx = v3477;

    // 0x180d1ae79: mov r11, r10
    r11 = v3477;

    // 0x180d1aeba: mov r10, rbx
    r10 = v3177;

    // 0x180d1aebd: xor r10, r9
    r10 = v3565;

    // 0x180d1aec4: mov rcx, r10
    rcx = v3576;

    // 0x180d1aecb: mov rdx, r10
    rdx = v3576;

    // 0x180d1aedf: mov r14, rbx
    r14 = v3177;

    // 0x180d1aee2: xor r14, r11
    r14 = v3605;

    // 0x180d1aee9: mov rcx, r14
    rcx = v3616;

    // 0x180d1aef0: mov r15, r14
    r15 = v3616;

    // 0x180d1af22: mov rax, rbx
    rax = v3177;

    // 0x180d1af2c: mov r11, rbx
    r11 = v3177;

    // 0x180d1af2f: xor r11, r9
    r11 = v3683;

    // 0x180d1af36: mov rcx, r11
    rcx = v3707;

    // 0x180d1af3d: mov r14, r11
    r14 = v3707;

    // 0x180d1af62: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2815;

    // 0x180d1af7d: mov r14, rax
    r14 = v3685;

    // 0x180d1af80: xor r14, r11
    r14 = v3794;

    // 0x180d1af87: mov rcx, r14
    rcx = v3805;

    // 0x180d1af8e: mov r15, r14
    r15 = v3805;

    // 0x180d1afd3: or rdi, rax
    rdi = v3899;

    // 0x180d1afde: or rdi, rax
    rdi = v3924;

    // 0x180d1afe1: or rdi, rsi
    rdi = v3937;

    // 0x180d1afe4: or rdi, rcx
    rdi = v3944;

    // 0x180d1aff1: imul rax, rdi
    rax = v3958;

    // 0x180d1b002: mov rsi, rcx
    rsi = v3966;

    // 0x180d1b005: mov rax, qword ptr [rbp - 0x98]
    rax = v2794;

    // 0x180d1b016: xor rax, rdi
    rax = t40;

    // 0x180d1b019: imul rax, rdi
    rax = t41;

    // 0x180d1b01d: mov rcx, rax
    rcx = v3987;

    // 0x180d1b020: shr rcx, 0x3c
    rcx = t42;

    // 0x180d1b024: mov rdx, rax
    rdx = v3987;

    // 0x180d1b027: shr rdx, 0x20
    rdx = t43;

    // 0x180d1b02b: shr rdx, cl
    rdx = t44;

    // 0x180d1b02e: xor rdx, rax
    rdx = t45;

    // 0x180d1b031: imul rdx, rdi
    rdx = t46;

    // 0x180d1b035: xor rdx, r12
    rdx = t47;

    // 0x180d1b038: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x180d1b055: mov rcx, qword ptr [rbp - 8]
    rcx = v3219;

    // 0x180d1b059: imul rax, rcx
    rax = t48;

    // 0x180d1b05d: add rax, qword ptr [rbx + 0x50]
    rax = t49;

    // 0x180d1b072: add rsi, rdx
    rsi = t50;

    // 0x180d1b075: imul rsi, rcx
    rsi = t51;

    // 0x180d1b0a1: mov r9, qword ptr [rbx + 0x178]
    r9 = v2057;

    // 0x180d1b0b2: mov r10, r9
    r10 = v4136;

    // 0x180d1b0b5: xor r10, rax
    r10 = t52;

    // 0x180d1b0b8: imul r10, rax
    r10 = t53;

    // 0x180d1b0bc: mov rcx, r10
    rcx = v4149;

    // 0x180d1b0bf: shr rcx, 0x3c
    rcx = t54;

    // 0x180d1b0c3: mov r11, r10
    r11 = v4149;

    // 0x180d1b0c6: shr r11, 0x20
    r11 = t55;

    // 0x180d1b0ca: shr r11, cl
    r11 = t56;

    // 0x180d1b0cd: xor r11, r10
    r11 = t57;

    // 0x180d1b0d0: imul r11, rax
    r11 = t58;

    // 0x180d1b0de: mov r10, r9
    r10 = v4136;

    // 0x180d1b0e1: xor r10, rax
    r10 = t59;

    // 0x180d1b0e4: imul r10, rax
    r10 = t60;

    // 0x180d1b0e8: mov rcx, r10
    rcx = v4200;

    // 0x180d1b0eb: shr rcx, 0x3c
    rcx = t61;

    // 0x180d1b0ef: mov r14, r10
    r14 = v4200;

    // 0x180d1b0f2: shr r14, 0x20
    r14 = t62;

    // 0x180d1b0f6: shr r14, cl
    r14 = t63;

    // 0x180d1b0f9: xor r14, r10
    r14 = t64;

    // 0x180d1b0fc: imul r14, rax
    r14 = t65;

    // 0x180d1b116: sub r10, rsi
    r10 = t66;

    // 0x180d1b119: imul r10, rax
    r10 = v4264;

    // 0x180d1b11d: xor r14, r11
    r14 = t67;

    // 0x180d1b12c: xor rax, r14
    rax = t68;

    // 0x180d1b12f: setne cl
    rcx = t69;

    // 0x180d1b140: mov r15, r9
    r15 = v4136;

    // 0x180d1b143: xor r15, r14
    r15 = t70;

    // 0x180d1b146: imul r15, r14
    r15 = t71;

    // 0x180d1b14a: mov rcx, r15
    rcx = v4323;

    // 0x180d1b14d: shr rcx, 0x3c
    rcx = t72;

    // 0x180d1b151: mov r12, r15
    r12 = v4323;

    // 0x180d1b154: shr r12, 0x20
    r12 = t73;

    // 0x180d1b158: shr r12, cl
    r12 = t74;

    // 0x180d1b15b: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x180d1b165: mov rcx, qword ptr [rbx + 0x78]
    rcx = v2048;

    // 0x180d1b16d: mov rcx, qword ptr [rbx + 0x80]
    rcx = v2049;

    // 0x180d1b186: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2901;

    // 0x180d1b191: mov r13, qword ptr [rbp - 0x20]
    r13 = v2867;

    // 0x180d1b19a: xor r12, r15
    r12 = t75;

    // 0x180d1b19d: imul r12, r14
    r12 = t76;

    // 0x180d1b1a1: xor r12, r11
    r12 = t77;

    // 0x180d1b1b0: xor rcx, r12
    rcx = t78;

    // 0x180d1b1b3: setne bl
    rbx = t79;

    // 0x180d1b1b6: mov r12, rbx
    r12 = v4455;

    // 0x180d1b1b9: or rcx, rax
    rcx = t80;

    // 0x180d1b1bc: sete al
    rax = t81;

    // 0x180d1b1c9: mov r14, r9
    r14 = v4136;

    // 0x180d1b1cc: xor r14, rbx
    r14 = t82;

    // 0x180d1b1cf: imul r14, rbx
    r14 = t83;

    // 0x180d1b1d3: mov rcx, r14
    rcx = v4479;

    // 0x180d1b1d6: shr rcx, 0x3c
    rcx = t84;

    // 0x180d1b1da: mov r15, r14
    r15 = v4479;

    // 0x180d1b1dd: shr r15, 0x20
    r15 = t85;

    // 0x180d1b1e1: shr r15, cl
    r15 = t86;

    // 0x180d1b1e4: xor r15, r14
    r15 = t87;

    // 0x180d1b1e7: imul r15, rbx
    r15 = t88;

    // 0x180d1b1eb: and dil, al
    rdi = t89;

    // 0x180d1b1ee: xor r15, r11
    r15 = t90;

    // 0x180d1b203: setne r14b
    r14 = t91;

    // 0x180d1b207: sete cl
    rcx = t92;

    // 0x180d1b20a: mov r15, rcx
    r15 = v4559;

    // 0x180d1b217: xor r9, rbx
    r9 = t93;

    // 0x180d1b21a: imul r9, rbx
    r9 = t94;

    // 0x180d1b21e: mov rcx, r9
    rcx = v4572;

    // 0x180d1b221: shr rcx, 0x3c
    rcx = t95;

    // 0x180d1b225: mov rax, r9
    rax = v4572;

    // 0x180d1b228: shr rax, 0x20
    rax = t96;

    // 0x180d1b22c: shr rax, cl
    rax = t97;

    // 0x180d1b22f: movzx ecx, dil
    rcx = t98;

    // 0x180d1b233: and r15d, ecx
    r15 = t99;

    // 0x180d1b236: xor rax, r9
    rax = t100;

    // 0x180d1b239: imul rax, rbx
    rax = t101;

    // 0x180d1b23d: xor rax, r11
    rax = t102;

    // 0x180d1b240: add r10, rsi
    r10 = t103;

    // 0x180d1b243: mov rcx, rax
    rcx = v4624;

    // 0x180d1b246: sub rcx, r10
    rcx = t104;

    // 0x180d1b253: add r11, rcx
    r11 = t105;

    // 0x180d1b25c: imul r11, r15
    r11 = t106;

    // 0x180d1b260: mov r9, r15
    r9 = v4606;

    // 0x180d1b26d: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3177;

    // 0x180d1b274: mov rdi, r15
    rdi = v4676;

    // 0x180d1b277: xor rdi, rsi
    rdi = v4674;

    // 0x180d1b27e: mov rcx, rdi
    rcx = v4687;

    // 0x180d1b285: mov r13, rdi
    r13 = v4687;

    // 0x180d1b28f: add r11, r10
    r11 = t107;

    // 0x180d1b2a6: sub rdi, r11
    rdi = t108;

    // 0x180d1b2ac: imul rdi, rcx
    rdi = v4744;

    // 0x180d1b2b0: mov rsi, r13
    rsi = v4735;

    // 0x180d1b2b3: sub rsi, r11
    rsi = t109;

    // 0x180d1b2b6: sub rsi, rdi
    rsi = t110;

    // 0x180d1b2c3: add r8, rsi
    r8 = t111;

    // 0x180d1b2ca: or r12, r14
    r12 = t112;

    // 0x180d1b2cd: mov r14, r12
    r14 = v4797;

    // 0x180d1b2da: add rsi, rdx
    rsi = t113;

    // 0x180d1b2dd: mov rdx, qword ptr [rbp - 8]
    rdx = v3219;

    // 0x180d1b2e1: imul rsi, rdx
    rsi = t114;

    // 0x180d1b2ef: sub rbx, rsi
    rbx = t115;

    // 0x180d1b2f2: mov r10, qword ptr [rbp - 0x48]
    r10 = v4249;

    // 0x180d1b2f6: imul rbx, r10
    rbx = v4824;

    // 0x180d1b2fa: add rbx, rsi
    rbx = t116;

    // 0x180d1b2fd: sub rax, rbx
    rax = t117;

    // 0x180d1b30a: add r8, rax
    r8 = t118;

    // 0x180d1b30d: mov rsi, r9
    rsi = v4672;

    // 0x180d1b317: imul r8, r9
    r8 = t119;

    // 0x180d1b31f: lea rax, [rbx + r8]
    rax = t120;

    // 0x180d1b32d: sub r8, rax
    r8 = t121;

    // 0x180d1b330: mov rax, r8
    rax = v4896;

    // 0x180d1b33d: imul r8, rdx
    r8 = t122;

    // 0x180d1b34b: add r9, r8
    r9 = t123;

    // 0x180d1b34e: imul r9, r10
    r9 = v4914;

    // 0x180d1b352: imul rax, rcx
    rax = v4904;

    // 0x180d1b35a: sub r8, r9
    r8 = t124;

    // 0x180d1b367: add rax, r8
    rax = t125;

    // 0x180d1b36a: imul rax, rsi
    rax = t126;

    // 0x180d1b372: sub r8, rax
    r8 = t127;

    // 0x180d1b37f: add rax, r8
    rax = t128;

    // 0x180d1b382: imul rax, rcx
    rax = v4984;

    // 0x180d1b396: mov r12, qword ptr [rbp - 0x80]
    r12 = v3924;

    // 0x180d1b39d: or rdx, qword ptr [rbp - 0x50]
    rdx = t129;

    // 0x180d1b3a1: or rdx, r14
    rdx = t130;

    // 0x180d1b3b1: mov r10, r15
    r10 = v4676;

    // 0x180d1b3bc: mov r14, qword ptr [rbp - 0x68]
    r14 = v3547;

    // 0x180d1b3c0: or rdx, r14
    rdx = v5050;

    // 0x180d1b3df: xor r10, rsi
    r10 = v5102;

    // 0x180d1b3e6: mov rcx, r10
    rcx = v5111;

    // 0x180d1b3ed: mov rax, r10
    rax = v5111;

    // 0x180d1b402: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4778;

    // 0x180d1b40a: lea rcx, [rdi + rsi]
    rcx = v4754;

    // 0x180d1b40e: add rcx, r11
    rcx = t131;

    // 0x180d1b411: mov r10, rax
    r10 = v5151;

    // 0x180d1b414: sub r10, r11
    r10 = t132;

    // 0x180d1b417: sub r10, rdi
    r10 = t133;

    // 0x180d1b41a: sub r10, rsi
    r10 = v5184;

    // 0x180d1b427: sub rdi, rcx
    rdi = t134;

    // 0x180d1b42a: imul rdi, r12
    rdi = v5202;

    // 0x180d1b42e: sub r10, rdi
    r10 = t135;

    // 0x180d1b43b: add r11, r10
    r11 = t136;

    // 0x180d1b43e: add rcx, qword ptr [rbp - 0x90]
    rcx = t137;

    // 0x180d1b445: add rcx, rdi
    rcx = t138;

    // 0x180d1b452: add rsi, rcx
    rsi = t139;

    // 0x180d1b45a: add rsi, r11
    rsi = v5250;

    // 0x180d1b461: mov r10, qword ptr [rbp - 0x28]
    r10 = v5016;

    // 0x180d1b465: or r10, r14
    r10 = v5281;

    // 0x180d1b468: or r10, qword ptr [rbp - 0xa0]
    r10 = t140;

    // 0x180d1b47c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4365;

    // 0x180d1b480: imul rcx, rsi
    rcx = t141;

    // 0x180d1b484: mov r11, r10
    r11 = v5290;

    // 0x180d1b487: imul r11, rsi
    r11 = t142;

    // 0x180d1b498: imul rsi, r11
    rsi = t143;

    // 0x180d1b49c: add rsi, rcx
    rsi = t144;

    // 0x180d1b4b1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4378;

    // 0x180d1b4b5: imul rdi, rsi
    rdi = t145;

    // 0x180d1b4bd: imul r10, rsi
    r10 = t146;

    // 0x180d1b4cb: imul rsi, rdi
    rsi = t147;

    // 0x180d1b4d2: imul rdi, r10
    rdi = t148;

    // 0x180d1b4da: imul r10, rcx
    r10 = t149;

    // 0x180d1b4de: add r10, rsi
    r10 = t150;

    // 0x180d1b4eb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2901;

    // 0x180d1b4ef: imul rsi, rcx
    rsi = t151;

    // 0x180d1b4f3: lea rdi, [r10 + rcx]
    rdi = t152;

    // 0x180d1b4f7: add rsi, r10
    rsi = t153;

    // 0x180d1b51a: add rdx, r15
    rdx = v5098;

    // 0x180d1b51d: sub r13, rbx
    r13 = t154;

    // 0x180d1b520: mov r10, qword ptr [rbp - 0x20]
    r10 = v4877;

    // 0x180d1b524: sub r13, r10
    r13 = t155;

    // 0x180d1b527: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4926;

    // 0x180d1b52b: sub r13, rcx
    r13 = t156;

    // 0x180d1b538: add r15, r13
    r15 = t157;

    // 0x180d1b53b: mov r12, r14
    r12 = v5083;

    // 0x180d1b542: sub rax, rbx
    rax = t158;

    // 0x180d1b545: sub rax, r10
    rax = t159;

    // 0x180d1b548: sub rax, rcx
    rax = t160;

    // 0x180d1b54b: sub rax, r15
    rax = v5524;

    // 0x180d1b558: add rcx, rax
    rcx = t161;

    // 0x180d1b55b: mov r13, rcx
    r13 = v5542;

    // 0x180d1b55e: sub r8, qword ptr [rbp - 8]
    r8 = t162;

    // 0x180d1b56c: add r14, r8
    r14 = t163;

    // 0x180d1b573: sub r8, r14
    r8 = v5552;

    // 0x180d1b580: add r10, r8
    r10 = t164;

    // 0x180d1b583: mov r12, qword ptr [rbp - 0x80]
    r12 = v3924;

    // 0x180d1b587: imul r10, r12
    r10 = v5584;

    // 0x180d1b58b: sub r8, r10
    r8 = t165;

    // 0x180d1b598: add r8, rcx
    r8 = t166;

    // 0x180d1b59b: imul rdi, r12
    rdi = v5423;

    // 0x180d1b59f: sub rsi, rdi
    rsi = t167;

    // 0x180d1b5a2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3875;

    // 0x180d1b5d0: or rcx, r12
    rcx = v5592;

    // 0x180d1b5d3: mov r13, qword ptr [rbp - 0x70]
    r13 = v4365;

    // 0x180d1b5e1: imul r13, r12
    r13 = t168;

    // 0x180d1b5e5: add r13, qword ptr [rbp - 0x98]
    r13 = t169;

    // 0x180d1b5ec: mov r12, r13
    r12 = v5682;

    // 0x180d1b5f9: imul r11, r13
    r11 = t170;

    // 0x180d1b5fd: add r11, r12
    r11 = t171;

    // 0x180d1b600: imul r11, rcx
    r11 = v5698;

    // 0x180d1b604: add r11, qword ptr [rbp - 0x28]
    r11 = t172;

    // 0x180d1b608: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x180d1b60c: mov r12, qword ptr [rbp - 0x18]
    r12 = v5262;

    // 0x180d1b617: mov r11, qword ptr [rbp - 0x58]
    r11 = v5388;

    // 0x180d1b61b: add r11, qword ptr [rbp - 0x50]
    r11 = t173;

    // 0x180d1b61f: add rdi, r11
    rdi = t174;

    // 0x180d1b622: add rdi, rsi
    rdi = v5754;

    // 0x180d1b62c: mov rsi, rcx
    rsi = v5718;

    // 0x180d1b62f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4036;

    // 0x180d1b63d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5435;

    // 0x180d1b641: add rcx, qword ptr [rbp - 0x60]
    rcx = v5068;

    // 0x180d1b645: add rdx, rcx
    rdx = v5798;

    // 0x180d1b64f: add rax, qword ptr [rbp - 0x88]
    rax = v4391;

    // 0x180d1b65d: add rbx, qword ptr [rbp - 0x90]
    rbx = t175;

    // 0x180d1b664: add rbx, qword ptr [rbp - 0x20]
    rbx = t176;

    // 0x180d1b668: add rbx, qword ptr [rbp - 0x10]
    rbx = t177;

    // 0x180d1b66c: add rbx, r15
    rbx = v5860;

    // 0x180d1b679: add rax, rbx
    rax = t178;

    // 0x180d1b67c: add rax, qword ptr [rbp - 0x68]
    rax = v5878;

    // 0x180d1b687: add r9, qword ptr [rbp - 0xb8]
    r9 = t179;

    // 0x180d1b68e: add r9, qword ptr [rbp - 0x48]
    r9 = t180;

    // 0x180d1b692: add r9, qword ptr [rbp - 8]
    r9 = t181;

    // 0x180d1b696: add r9, r14
    r9 = v5921;

    // 0x180d1b699: add r9, r10
    r9 = t182;

    // 0x180d1b69c: add r9, r8
    r9 = v5937;

    // 0x180d1b6a9: add rax, r9
    rax = t183;

    // 0x180d1b6ac: add rax, qword ptr [rbp - 0x18]
    rax = t184;

    // 0x180d1b6b0: mov r12, rsi
    r12 = v5781;

    // 0x180d1b6ba: pop rbp
    rbp = v2057;

    // 0x1803a8b97: mov rsp, r12
    rsp = v5971;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5710;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5762;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5783;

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
    rax = v5806;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5825;

    // 0x1800e6589: mov rdi, rdx
    rdi = v6015;

    // 0x1800e658c: mov rsi, rcx
    rsi = v6013;

    // 0x1800e6599: imul rdx, rax
    rdx = t185;

    // 0x1800e659d: mov r14, rdx
    r14 = v6151;

    // 0x1800e65a0: shr r14, 0x20
    r14 = t186;

    // 0x1800e65a4: mov rcx, rdx
    rcx = v6151;

    // 0x1800e65a7: shr rcx, 0x3c
    rcx = t187;

    // 0x1800e65ab: shr r14, cl
    r14 = t188;

    // 0x1800e65ae: xor r14, rdx
    r14 = t189;

    // 0x1800e65b1: imul r14, rax
    r14 = t190;

    // 0x1800e65b5: xor r14, rdi
    r14 = t191;

    // 0x1800e65c2: imul rax, r14
    rax = t192;

    // 0x1800e65cd: neg rax
    rax = t193;

    // 0x1800e65d0: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e65de: imul rax, r14
    rax = t194;

    // 0x1800e65e9: neg rax
    rax = t195;

    // 0x1800e65ec: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e65fa: imul rax, r14
    rax = t196;

    // 0x1800e6605: neg rax
    rax = t197;

    // 0x1800e6608: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e6616: imul rax, r14
    rax = t198;

    // 0x1800e6624: xor r8, rdi
    r8 = t199;

    // 0x1800e6627: xor r8, rax
    r8 = t200;

    // 0x1800e6634: imul rax, r14
    rax = t201;

    // 0x1800e663f: sub r9, rax
    r9 = t202;

    // 0x1800e6642: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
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
    *(uint8_t*)0x7fff001fee7f = t210;
    *(uint8_t*)0x7fff001fee7e = t211;
    *(uint8_t*)0x7fff001fee7d = t212;
    *(uint8_t*)0x7fff001fee7c = t213;
    *(uint8_t*)0x7fff001fee7b = t214;
    *(uint8_t*)0x7fff001fee7a = t215;
    *(uint8_t*)0x7fff001fee79 = t216;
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
    *(uint8_t*)0x7fff001fee27 = t217;
    *(uint8_t*)0x7fff001fee26 = t218;
    *(uint8_t*)0x7fff001fee25 = t219;
    *(uint8_t*)0x7fff001fee24 = t220;
    *(uint8_t*)0x7fff001fee23 = t221;
    *(uint8_t*)0x7fff001fee22 = t222;
    *(uint8_t*)0x7fff001fee21 = t223;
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
    *(uint8_t*)0x7fff001feebf = t224;
    *(uint8_t*)0x7fff001feebe = t225;
    *(uint8_t*)0x7fff001feebd = t226;
    *(uint8_t*)0x7fff001feebc = t227;
    *(uint8_t*)0x7fff001feebb = t228;
    *(uint8_t*)0x7fff001feeba = t229;
    *(uint8_t*)0x7fff001feeb9 = t230;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t231;
    *(uint8_t*)0x7fff001feec6 = t232;
    *(uint8_t*)0x7fff001feec5 = t233;
    *(uint8_t*)0x7fff001feec4 = t234;
    *(uint8_t*)0x7fff001feec3 = t235;
    *(uint8_t*)0x7fff001feec2 = t236;
    *(uint8_t*)0x7fff001feec1 = t237;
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
    *(uint8_t*)0x7fff001feee7 = t238;
    *(uint8_t*)0x7fff001feee6 = t239;
    *(uint8_t*)0x7fff001feee5 = t240;
    *(uint8_t*)0x7fff001feee4 = t241;
    *(uint8_t*)0x7fff001feee3 = t242;
    *(uint8_t*)0x7fff001feee2 = t243;
    *(uint8_t*)0x7fff001feee1 = t244;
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
    *(uint8_t*)0x7fff001feeff = t245;
    *(uint8_t*)0x7fff001feefe = t246;
    *(uint8_t*)0x7fff001feefd = t247;
    *(uint8_t*)0x7fff001feefc = t248;
    *(uint8_t*)0x7fff001feefb = t249;
    *(uint8_t*)0x7fff001feefa = t250;
    *(uint8_t*)0x7fff001feef9 = t251;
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
    *(uint8_t*)0x7fff001fef0f = t252;
    *(uint8_t*)0x7fff001fef0e = t253;
    *(uint8_t*)0x7fff001fef0d = t254;
    *(uint8_t*)0x7fff001fef0c = t255;
    *(uint8_t*)0x7fff001fef0b = t256;
    *(uint8_t*)0x7fff001fef0a = t257;
    *(uint8_t*)0x7fff001fef09 = t258;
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
    *(uint8_t*)0x7fff001fef37 = t259;
    *(uint8_t*)0x7fff001fef36 = t260;
    *(uint8_t*)0x7fff001fef35 = t261;
    *(uint8_t*)0x7fff001fef34 = t262;
    *(uint8_t*)0x7fff001fef33 = t263;
    *(uint8_t*)0x7fff001fef32 = t264;
    *(uint8_t*)0x7fff001fef31 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef7f = t273;
    *(uint8_t*)0x7fff001fef7e = t274;
    *(uint8_t*)0x7fff001fef7d = t275;
    *(uint8_t*)0x7fff001fef7c = t276;
    *(uint8_t*)0x7fff001fef7b = t277;
    *(uint8_t*)0x7fff001fef7a = t278;
    *(uint8_t*)0x7fff001fef79 = t279;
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
    *(uint8_t*)0x7fff001fefbf = t280;
    *(uint8_t*)0x7fff001fefbe = t281;
    *(uint8_t*)0x7fff001fefbd = t282;
    *(uint8_t*)0x7fff001fefbc = t283;
    *(uint8_t*)0x7fff001fefbb = t284;
    *(uint8_t*)0x7fff001fefba = t285;
    *(uint8_t*)0x7fff001fefb9 = t286;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cfb50: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b18b3a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b18b4b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d1abf1: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d1ac20: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x75a52895f3be3c8;

    // 0x180d1ac29: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2815;

    // 0x180d1ac58: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x180d1ac81: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180d1ac85: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t287;
    *(uint8_t*)0x7fff001fedfe = t288;
    *(uint8_t*)0x7fff001fedfd = t289;
    *(uint8_t*)0x7fff001fedfc = t290;
    *(uint8_t*)0x7fff001fedfb = t291;
    *(uint8_t*)0x7fff001fedfa = t292;
    *(uint8_t*)0x7fff001fedf9 = t293;
    *(uint64_t*)0x7fff001fedf8 = v2901;

    // 0x180d1acfb: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t294;
    *(uint8_t*)0x7fff001fed9e = t295;
    *(uint8_t*)0x7fff001fed9d = t296;
    *(uint8_t*)0x7fff001fed9c = t297;
    *(uint8_t*)0x7fff001fed9b = t298;
    *(uint8_t*)0x7fff001fed9a = t299;
    *(uint8_t*)0x7fff001fed99 = t300;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x180d1ad7c: cmp r9, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x180d1ad87: and eax, edx
    *(bytes<0>*)<sym> = t302;

    // 0x180d1ad89: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t303;
    *(uint8_t*)0x7fff001fee2e = t304;
    *(uint8_t*)0x7fff001fee2d = t305;
    *(uint8_t*)0x7fff001fee2c = t306;
    *(uint8_t*)0x7fff001fee2b = t307;
    *(uint8_t*)0x7fff001fee2a = t308;
    *(uint8_t*)0x7fff001fee29 = t309;
    *(uint64_t*)0x7fff001fee28 = v3219;

    // 0x180d1ad99: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1501cc74b66778b1;

    // 0x180d1adaa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1501cc74b66778b2;

    // 0x180d1ae9a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfc98f809655eb8e5;

    // 0x180d1aeac: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3547;

    // 0x180d1af25: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3177;

    // 0x180d1af51: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3652;

    // 0x180d1afaf: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5435c9238905a849;

    // 0x180d1afc0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3875;

    // 0x180d1afcf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3899;

    // 0x180d1afda: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3924;

    // 0x180d1b044: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4036;

    // 0x180d1b061: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t310;
    *(uint8_t*)0x7fff001fed7e = t311;
    *(uint8_t*)0x7fff001fed7d = t312;
    *(uint8_t*)0x7fff001fed7c = t313;
    *(uint8_t*)0x7fff001fed7b = t314;
    *(uint8_t*)0x7fff001fed7a = t315;
    *(uint8_t*)0x7fff001fed79 = t316;
    *(uint64_t*)0x7fff001fed78 = v4059;

    // 0x180d1b083: cmp r13, rax
    *(bytes<0>*)<sym> = 0x608d308ea8341dcf;

    // 0x180d1b096: cmp r13, rax
    *(bytes<0>*)<sym> = 0x608d308ea8341dd0;

    // 0x180d1b099: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x180d1b108: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4249;

    // 0x180d1b132: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4299;

    // 0x180d1b15e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x21;
    *(uint8_t*)0x7fff001feda6 = 0xad;
    *(uint8_t*)0x7fff001feda5 = 0x86;
    *(uint8_t*)0x7fff001feda4 = 0x4;
    *(uint8_t*)0x7fff001feda3 = 0x29;
    *(uint8_t*)0x7fff001feda2 = 0xeb;
    *(uint8_t*)0x7fff001feda1 = 0x1d;
    *(uint64_t*)0x7fff001feda0 = v4352;

    // 0x180d1b169: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t317;
    *(uint8_t*)0x7fff001fedc6 = t318;
    *(uint8_t*)0x7fff001fedc5 = t319;
    *(uint8_t*)0x7fff001fedc4 = t320;
    *(uint8_t*)0x7fff001fedc3 = t321;
    *(uint8_t*)0x7fff001fedc2 = t322;
    *(uint8_t*)0x7fff001fedc1 = t323;
    *(uint64_t*)0x7fff001fedc0 = v4365;

    // 0x180d1b174: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t324;
    *(uint8_t*)0x7fff001fedde = t325;
    *(uint8_t*)0x7fff001feddd = t326;
    *(uint8_t*)0x7fff001feddc = t327;
    *(uint8_t*)0x7fff001feddb = t328;
    *(uint8_t*)0x7fff001fedda = t329;
    *(uint8_t*)0x7fff001fedd9 = t330;
    *(uint64_t*)0x7fff001fedd8 = v4378;

    // 0x180d1b17f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4391;

    // 0x180d1b195: mov qword ptr [r13 + rbx], rcx
    *(uint8_t*)0x7fff001ff09f = t331;
    *(uint8_t*)0x7fff001ff09e = t332;
    *(uint8_t*)0x7fff001ff09d = t333;
    *(uint8_t*)0x7fff001ff09c = t334;
    *(uint8_t*)0x7fff001ff09b = t335;
    *(uint8_t*)0x7fff001ff09a = t336;
    *(uint8_t*)0x7fff001ff099 = t337;
    *(uint64_t*)0x7fff001ff098 = v4404;

    // 0x180d1b200: cmp r15, rax
    *(bytes<0>*)<sym> = t338;

    // 0x180d1b22f: movzx ecx, dil
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x180d1b233: and r15d, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x180d1b2c6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t342;
    *(uint8_t*)0x7fff001fedf6 = t343;
    *(uint8_t*)0x7fff001fedf5 = t344;
    *(uint8_t*)0x7fff001fedf4 = t345;
    *(uint8_t*)0x7fff001fedf3 = t346;
    *(uint8_t*)0x7fff001fedf2 = t347;
    *(uint8_t*)0x7fff001fedf1 = t348;
    *(uint64_t*)0x7fff001fedf0 = v4778;

    // 0x180d1b310: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t349;
    *(uint8_t*)0x7fff001fed96 = t350;
    *(uint8_t*)0x7fff001fed95 = t351;
    *(uint8_t*)0x7fff001fed94 = t352;
    *(uint8_t*)0x7fff001fed93 = t353;
    *(uint8_t*)0x7fff001fed92 = t354;
    *(uint8_t*)0x7fff001fed91 = t355;
    *(uint64_t*)0x7fff001fed90 = v4672;

    // 0x180d1b31b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t356;
    *(uint8_t*)0x7fff001fee16 = t357;
    *(uint8_t*)0x7fff001fee15 = t358;
    *(uint8_t*)0x7fff001fee14 = t359;
    *(uint8_t*)0x7fff001fee13 = t360;
    *(uint8_t*)0x7fff001fee12 = t361;
    *(uint8_t*)0x7fff001fee11 = t362;
    *(uint64_t*)0x7fff001fee10 = v4877;

    // 0x180d1b356: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v4926;

    // 0x180d1b36e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t370;
    *(uint8_t*)0x7fff001fedee = t371;
    *(uint8_t*)0x7fff001feded = t372;
    *(uint8_t*)0x7fff001fedec = t373;
    *(uint8_t*)0x7fff001fedeb = t374;
    *(uint8_t*)0x7fff001fedea = t375;
    *(uint8_t*)0x7fff001fede9 = t376;
    *(uint64_t*)0x7fff001fede8 = v4959;

    // 0x180d1b386: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t377;
    *(uint8_t*)0x7fff001fee2e = t378;
    *(uint8_t*)0x7fff001fee2d = t379;
    *(uint8_t*)0x7fff001fee2c = t380;
    *(uint8_t*)0x7fff001fee2b = t381;
    *(uint8_t*)0x7fff001fee2a = t382;
    *(uint8_t*)0x7fff001fee29 = t383;
    *(uint64_t*)0x7fff001fee28 = v4992;

    // 0x180d1b392: or qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5016;

    // 0x180d1b3b8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5068;

    // 0x180d1b45d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t384;
    *(uint8_t*)0x7fff001fee1e = t385;
    *(uint8_t*)0x7fff001fee1d = t386;
    *(uint8_t*)0x7fff001fee1c = t387;
    *(uint8_t*)0x7fff001fee1b = t388;
    *(uint8_t*)0x7fff001fee1a = t389;
    *(uint8_t*)0x7fff001fee19 = t390;
    *(uint64_t*)0x7fff001fee18 = v5262;

    // 0x180d1b49f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t391;
    *(uint8_t*)0x7fff001fee0e = t392;
    *(uint8_t*)0x7fff001fee0d = t393;
    *(uint8_t*)0x7fff001fee0c = t394;
    *(uint8_t*)0x7fff001fee0b = t395;
    *(uint8_t*)0x7fff001fee0a = t396;
    *(uint8_t*)0x7fff001fee09 = t397;
    *(uint64_t*)0x7fff001fee08 = v5331;

    // 0x180d1b4b9: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t398;
    *(uint8_t*)0x7fff001fede6 = t399;
    *(uint8_t*)0x7fff001fede5 = t400;
    *(uint8_t*)0x7fff001fede4 = t401;
    *(uint8_t*)0x7fff001fede3 = t402;
    *(uint8_t*)0x7fff001fede2 = t403;
    *(uint8_t*)0x7fff001fede1 = t404;
    *(uint64_t*)0x7fff001fede0 = v5356;

    // 0x180d1b4d6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t405;
    *(uint8_t*)0x7fff001fedde = t406;
    *(uint8_t*)0x7fff001feddd = t407;
    *(uint8_t*)0x7fff001feddc = t408;
    *(uint8_t*)0x7fff001feddb = t409;
    *(uint8_t*)0x7fff001fedda = t410;
    *(uint8_t*)0x7fff001fedd9 = t411;
    *(uint64_t*)0x7fff001fedd8 = v5388;

    // 0x180d1b508: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5435;

    // 0x180d1b5c8: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5648;

    // 0x180d1b610: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t412;
    *(uint8_t*)0x7fff001fee46 = t413;
    *(uint8_t*)0x7fff001fee45 = t414;
    *(uint8_t*)0x7fff001fee44 = t415;
    *(uint8_t*)0x7fff001fee43 = t416;
    *(uint8_t*)0x7fff001fee42 = t417;
    *(uint8_t*)0x7fff001fee41 = t418;
    *(uint64_t*)0x7fff001fee40 = v5720;

    // 0x180d1b613: mov qword ptr [rcx + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t419;
    *(uint8_t*)0x7fff001feebe = t420;
    *(uint8_t*)0x7fff001feebd = t421;
    *(uint8_t*)0x7fff001feebc = t422;
    *(uint8_t*)0x7fff001feebb = t423;
    *(uint8_t*)0x7fff001feeba = t424;
    *(uint8_t*)0x7fff001feeb9 = t425;
    *(uint64_t*)0x7fff001feeb8 = v5710;

    // 0x180d1b625: mov qword ptr [rcx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t426;
    *(uint8_t*)0x7fff001feec6 = t427;
    *(uint8_t*)0x7fff001feec5 = t428;
    *(uint8_t*)0x7fff001feec4 = t429;
    *(uint8_t*)0x7fff001feec3 = t430;
    *(uint8_t*)0x7fff001feec2 = t431;
    *(uint8_t*)0x7fff001feec1 = t432;
    *(uint64_t*)0x7fff001feec0 = v5762;

    // 0x180d1b636: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5783;

    // 0x180d1b648: mov qword ptr [rsi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5806;

    // 0x180d1b656: mov qword ptr [rsi + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v5825;

    // 0x180d1b680: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t433;
    *(uint8_t*)0x7fff001fefde = t434;
    *(uint8_t*)0x7fff001fefdd = t435;
    *(uint8_t*)0x7fff001fefdc = t436;
    *(uint8_t*)0x7fff001fefdb = t437;
    *(uint8_t*)0x7fff001fefda = t438;
    *(uint8_t*)0x7fff001fefd9 = t439;
    *(uint64_t*)0x7fff001fefd8 = v5886;

    // 0x1803a8b9a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x1803a8b9f;

    // 0x1803a8ba7: call 0x1800e657e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x1803a8bac;

    // 0x1800e657e: push r15
    *(uint8_t*)0x7fff001feff7 = t440;
    *(uint8_t*)0x7fff001feff6 = t441;
    *(uint8_t*)0x7fff001feff5 = t442;
    *(uint8_t*)0x7fff001feff4 = t443;
    *(uint8_t*)0x7fff001feff3 = t444;
    *(uint8_t*)0x7fff001feff2 = t445;
    *(uint8_t*)0x7fff001feff1 = t446;
    *(uint64_t*)0x7fff001feff0 = v6021;

    // 0x1800e6580: push r14
    *(uint8_t*)0x7fff001fefef = t447;
    *(uint8_t*)0x7fff001fefee = t448;
    *(uint8_t*)0x7fff001fefed = t449;
    *(uint8_t*)0x7fff001fefec = t450;
    *(uint8_t*)0x7fff001fefeb = t451;
    *(uint8_t*)0x7fff001fefea = t452;
    *(uint8_t*)0x7fff001fefe9 = t453;
    *(uint64_t*)0x7fff001fefe8 = v6025;

    // 0x1800e6582: push rsi
    *(uint8_t*)0x7fff001fefe7 = t454;
    *(uint8_t*)0x7fff001fefe6 = t455;
    *(uint8_t*)0x7fff001fefe5 = t456;
    *(uint8_t*)0x7fff001fefe4 = t457;
    *(uint8_t*)0x7fff001fefe3 = t458;
    *(uint8_t*)0x7fff001fefe2 = t459;
    *(uint8_t*)0x7fff001fefe1 = t460;
    *(uint64_t*)0x7fff001fefe0 = v6041;

    // 0x1800e6583: push rdi
    *(uint8_t*)0x7fff001fefdf = t461;
    *(uint8_t*)0x7fff001fefde = t462;
    *(uint8_t*)0x7fff001fefdd = t463;
    *(uint8_t*)0x7fff001fefdc = t464;
    *(uint8_t*)0x7fff001fefdb = t465;
    *(uint8_t*)0x7fff001fefda = t466;
    *(uint8_t*)0x7fff001fefd9 = t467;
    *(uint64_t*)0x7fff001fefd8 = v5999;

    // 0x1800e6584: push rbx
    *(uint8_t*)0x7fff001fefd7 = t468;
    *(uint8_t*)0x7fff001fefd6 = t469;
    *(uint8_t*)0x7fff001fefd5 = t470;
    *(uint8_t*)0x7fff001fefd4 = t471;
    *(uint8_t*)0x7fff001fefd3 = t472;
    *(uint8_t*)0x7fff001fefd2 = t473;
    *(uint8_t*)0x7fff001fefd1 = t474;
    *(uint64_t*)0x7fff001fefd0 = v6033;

    // 0x1800e6642: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x66;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e6645;

    // 0xe612fab5716338b0: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t475;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t475;

    // 0xe612fab5716338b2: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t476;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t476;

    // 0xe612fab5716338b4: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t477;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t477;

    // 0xe612fab5716338b6: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t478;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t478;

    // 0xe612fab5716338b8: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t479;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t479;

    // 0xe612fab5716338ba: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t480;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t480;

    // 0xe612fab5716338bc: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t481;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t481;

    // 0xe612fab5716338be: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t482;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t482;

    // 0xe612fab5716338c0: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t483;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t483;

    // 0xe612fab5716338c2: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t484;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t484;

    // 0xe612fab5716338c4: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t485;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t485;

    // 0xe612fab5716338c6: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t486;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t486;

    // 0xe612fab5716338c8: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t487;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t487;

    // 0xe612fab5716338ca: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t488;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t488;

    // 0xe612fab5716338cc: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t489;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t489;

    // 0xe612fab5716338ce: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t490;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t490;

    // 0xe612fab5716338d0: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t491;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t491;

    // 0xe612fab5716338d2: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t492;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t492;

    // 0xe612fab5716338d4: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t493;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t493;

    // 0xe612fab5716338d6: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t494;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t494;

    // 0xe612fab5716338d8: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t495;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t495;

    // 0xe612fab5716338da: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t496;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t496;

    // 0xe612fab5716338dc: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t497;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t497;

    // 0xe612fab5716338de: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t498;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t498;

    // 0xe612fab5716338e0: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t499;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t499;

    // 0xe612fab5716338e2: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t500;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t500;

    // 0xe612fab5716338e4: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t501;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t501;

    // 0xe612fab5716338e6: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t502;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t502;

    // 0xe612fab5716338e8: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t503;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t503;

    // 0xe612fab5716338ea: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t504;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t504;

    // 0xe612fab5716338ec: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t505;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t505;

    // 0xe612fab5716338ee: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t506;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t506;

    // 0xe612fab5716338f0: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t507;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t507;

    // 0xe612fab5716338f2: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t508;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t508;

    // 0xe612fab5716338f4: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t509;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t509;

    // 0xe612fab5716338f6: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t510;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t510;

    // 0xe612fab5716338f8: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t511;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t511;

    // 0xe612fab5716338fa: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t512;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t512;

    // 0xe612fab5716338fc: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t513;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t513;

    // 0xe612fab5716338fe: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t514;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t514;

    // 0xe612fab571633900: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t515;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t515;

    // 0xe612fab571633902: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t516;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t516;

    // 0xe612fab571633904: add byte ptr [rax], al
    *(uint8_t*)0x3f4d2c0edcbd9402 = t517;
    *(uint8_t*)0x3f4d2c0edcbd9402 = t517;
```
