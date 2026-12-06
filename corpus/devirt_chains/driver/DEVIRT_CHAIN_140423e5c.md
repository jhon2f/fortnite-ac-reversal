# Devirtualized pseudocode — chain driver_140423e5c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140423e5c` |
| seed | `0x4b855ed5b25d3dee` |
| insns_emulated | `3567` |
| expected_insns | `934` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xad130736685fff6b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 890 |
| raw mem_writes | 6160 |
| stmts after lifting | 1992 |
| constant-only writes before fold | 1091 |
| constant-only writes after fold  | 1091 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 513 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xad130736685feb55
   rcx = 0xad130736685feb55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xad130736685fff6d
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2818)
    t2 = (v2843 - v2824)
    t3 = (v2853 + v2845)
    t4 = concat(extract<63:8>(v2403), 0x1)
    t5 = (v2824 + v2818)
    t6 = (v2954 + v2950)
    t7 = (v2835 - v3137)
    t8 = (v3152 + v3144)
    t9 = (v3137 + v2962)
   t10 = (v3166 + v3162)
   t11 = (v3932 ^ v3930)
   t12 = (v3934 * v3930)
   t13 = (v3945 >> 0x3c)
   t14 = (v3954 >> 0x20)
   t15 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t16 = (v3963 ^ v3941)
   t17 = (v3980 * v3930)
   t18 = (v3993 ^ v3991)
   t19 = (v3995 * v3991)
   t20 = (v4006 >> 0x3c)
   t21 = (v4015 >> 0x20)
   t22 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t23 = (v4033 ^ v4031)
   t24 = (v4035 * v4031)
   t25 = (v4046 >> 0x3c)
   t26 = (v4055 >> 0x20)
   t27 = (v4057 >> (zext<64>(extract<7:0>(v4048)) & 0x3f))
   t28 = (v4024 ^ v4002)
   t29 = (v4071 * v3991)
   t30 = (v4064 ^ v4042)
   t31 = (v4082 * v4031)
   t32 = (v4089 ^ v3987)
   t33 = (v4100 ^ v4093)
   t34 = (v4111 ^ v4109)
   t35 = (v4113 * v4109)
   t36 = (v4124 >> 0x3c)
   t37 = (v4133 >> 0x20)
   t38 = (v4135 >> (zext<64>(extract<7:0>(v4126)) & 0x3f))
   t39 = (v4142 ^ v4120)
   t40 = (v4149 * v4109)
   t41 = (v4156 ^ v3987)
   t42 = (v4167 ^ v4160)
   t43 = (v4078 ^ v3987)
   t44 = (v4219 + v4201)
   t45 = (v4169 | v4102)
   t46 = concat(0x0, ((v4241 == 1) ? 0x1 : 0x0))
   t47 = (v4247 ^ v4245)
   t48 = (v4249 * v4245)
   t49 = (v4260 >> 0x3c)
   t50 = (v4269 >> 0x20)
   t51 = (v4271 >> (zext<64>(extract<7:0>(v4262)) & 0x3f))
   t52 = (v4278 ^ v4256)
   t53 = (v4285 * v4245)
   t54 = (v4292 ^ v3987)
   t55 = concat(0x0, ((v4318 == 1) ? 0x1 : 0x0))
   t56 = (v4328 ^ v4326)
   t57 = (v4332 * v4326)
   t58 = (v4343 >> 0x3c)
   t59 = (v4352 >> 0x20)
   t60 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t61 = zext<?>(v4368)
   t62 = (v4361 ^ v4339)
   t63 = (v4387 * v4326)
   t64 = (v4400 ^ v4398)
   t65 = (v4402 * v4398)
   t66 = (v4413 >> 0x3c)
   t67 = (v4422 >> 0x20)
   t68 = (v4424 >> (zext<64>(extract<7:0>(v4415)) & 0x3f))
   t69 = (v4431 ^ v4409)
   t70 = (v4438 * v4398)
   t71 = (v4445 ^ v4394)
   t72 = (v4458 ^ v4456)
   t73 = (v4462 * v4456)
   t74 = (v4473 >> 0x3c)
   t75 = (v4482 >> 0x20)
   t76 = (v4484 >> (zext<64>(extract<7:0>(v4475)) & 0x3f))
   t77 = (v4498 ^ v4449)
   t78 = (v4491 ^ v4469)
   t79 = (v4507 * v4456)
   t80 = (v4514 ^ v4394)
   t81 = (v4525 ^ v4518)
   t82 = (v4527 | v4500)
   t83 = (v4543 ^ v4541)
   t84 = (v4558 * v4541)
   t85 = (v4569 >> 0x3c)
   t86 = (v4578 >> 0x20)
   t87 = (v4580 >> (zext<64>(extract<7:0>(v4571)) & 0x3f))
   t88 = (v4587 ^ v4565)
   t89 = (v4594 * v4541)
   t90 = (v4601 ^ v4394)
   t91 = (v4612 ^ v4605)
   t92 = (v4221 * v4369)
   t93 = (v4638 - v4621)
   t94 = (v4614 | v4534)
   t95 = concat(0x0, ((v4670 == 1) ? 0x1 : 0x0))
   t96 = (v4698 ^ v4696)
   t97 = (v4700 * v4696)
   t98 = (v4711 >> 0x3c)
   t99 = (v4720 >> 0x20)
  t100 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
  t101 = (v4729 ^ v4707)
  t102 = (v4736 * v4696)
  t103 = (v4743 ^ v4394)
  t104 = (v4747 - v4754)
  t105 = (v4770 + v4762)
  t106 = (v4913 - v4830)
  t107 = (v5167 ^ v5165)
  t108 = (v5169 * v5165)
  t109 = (v5180 >> 0x3c)
  t110 = (v5189 >> 0x20)
  t111 = (v5191 >> (zext<64>(extract<7:0>(v5182)) & 0x3f))
  t112 = (v5207 ^ v5205)
  t113 = (v5209 * v5205)
  t114 = (v5220 >> 0x3c)
  t115 = (v5229 >> 0x20)
  t116 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
  t117 = (v5198 ^ v5176)
  t118 = (v5245 * v5165)
  t119 = (v5238 ^ v5216)
  t120 = (v5256 * v5205)
  t121 = (v5263 ^ v5252)
  t122 = (v5274 ^ v5267)
  t123 = (v5163 ^ v5283)
  t124 = (v5298 * v5283)
  t125 = (v5309 >> 0x3c)
  t126 = (v5318 >> 0x20)
  t127 = (v5320 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
  t128 = (v5327 ^ v5305)
  t129 = (v5334 * v5283)
  t130 = (v5341 ^ v5252)
  t131 = (v5352 ^ v5345)
  t132 = (v5363 ^ v5361)
  t133 = (v5365 * v5361)
  t134 = (v5376 >> 0x3c)
  t135 = (v5385 >> 0x20)
  t136 = (v5387 >> (zext<64>(extract<7:0>(v5378)) & 0x3f))
  t137 = (v5354 | v5276)
  t138 = (v5394 ^ v5372)
  t139 = (v5408 * v5361)
  t140 = (v5415 ^ v5252)
  t141 = (v5426 ^ v5419)
  t142 = (v5428 | v5401)
  t143 = concat(0x0, ((v5447 == 0) ? 0x1 : 0x0))
  t144 = (v5656 - v4838)
  t145 = (v5676 + v5668)
  t146 = (v5713 ^ v5711)
  t147 = (v5715 * v5711)
  t148 = (v5726 >> 0x3c)
  t149 = (v5735 >> 0x20)
  t150 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
  t151 = (v5744 ^ v5722)
  t152 = (v5768 * v5711)
  t153 = (v5781 ^ v5779)
  t154 = (v5785 * v5779)
  t155 = (v5796 >> 0x3c)
  t156 = (v5805 >> 0x20)
  t157 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
  t158 = (v5814 ^ v5792)
  t159 = (v5821 * v5779)
  t160 = (v5828 ^ v5775)
  t161 = (v5839 ^ v5832)
  t162 = (v5850 ^ v5848)
  t163 = (v5852 * v5848)
  t164 = (v5863 >> 0x3c)
  t165 = (v5872 >> 0x20)
  t166 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
  t167 = (v5881 ^ v5859)
  t168 = (v5888 * v5848)
  t169 = (v5895 ^ v5775)
  t170 = (v5906 ^ v5899)
  t171 = (v5951 - v5943)
  t172 = (v5908 | v5841)
  t173 = concat(extract<63:8>(v5899), ((v5970 == 1) ? 0x1 : 0x0))
  t174 = (v5976 ^ v5974)
  t175 = (v5978 * v5974)
  t176 = (v5989 >> 0x3c)
  t177 = (v5998 >> 0x20)
  t178 = (v6000 >> (zext<64>(extract<7:0>(v5991)) & 0x3f))
  t179 = (v6007 ^ v5985)
  t180 = (v6014 * v5974)
  t181 = (v6021 ^ v5775)
  t182 = concat(0x0, ((v6047 == 1) ? 0x1 : 0x0))
  t183 = (v5783 ^ v6064)
  t184 = (v6066 * v6064)
  t185 = (v6077 >> 0x3c)
  t186 = (v6086 >> 0x20)
  t187 = (v6088 >> (zext<64>(extract<7:0>(v6079)) & 0x3f))
  t188 = (v6095 ^ v6073)
  t189 = (v6102 * v6064)
  t190 = (v6109 ^ v5775)
  t191 = (v6113 - v5941)
  t192 = (v6152 + v6144)
  t193 = (v5943 + v5460)
  t194 = (v6178 + v6170)
  t195 = (v6258 * v5473)
  t196 = (v6224 + v5473)
  t197 = (v6260 + v6224)
  t198 = (v6282 * v6264)
  t199 = (v6266 - v6284)
  t200 = (v6274 - v6284)
  t201 = (v6264 - v6308)
  t202 = (v6215 + v6308)
  t203 = (v6410 + v6402)
  t204 = (v6692 * v6694)
  t205 = (v6721 - v6717)
  t206 = (v6700 - v6717)
  t207 = (v6810 * v6814)
  t208 = (v6831 - v6816)
  t209 = (v6847 + v6839)
  t210 = (v6816 + v6800)
  t211 = (v6866 - v6816)
  t212 = (v6965 + v2818)
  t213 = (v6967 + v6977)
  t214 = zext<?>(v7108)
  t215 = (v7138 + v4201)
  t216 = (v7249 * v6814)
  t217 = (v7255 * v6814)
  t218 = (v7261 + v7257)
  t219 = (v7283 + v7275)
  t220 = (v7305 + v7297)
  t221 = (v7327 + v7319)
  t222 = (v7349 + v7341)
  t223 = (v7371 + v7363)
  t224 = (v7251 + v7146)
  t225 = (v7441 + v7433)
  t226 = (v7443 + v6192)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v2818)
  t312 = extract<55:48>(v2818)
  t313 = extract<47:40>(v2818)
  t314 = extract<39:32>(v2818)
  t315 = extract<31:24>(v2818)
  t316 = extract<23:16>(v2818)
  t317 = extract<15:8>(v2818)
  t318 = extract<63:56>(v2975)
  t319 = extract<55:48>(v2975)
  t320 = extract<47:40>(v2975)
  t321 = extract<39:32>(v2975)
  t322 = extract<31:24>(v2975)
  t323 = extract<23:16>(v2975)
  t324 = extract<15:8>(v2975)
  t325 = extract<63:56>(v3174)
  t326 = extract<55:48>(v3174)
  t327 = extract<47:40>(v3174)
  t328 = extract<39:32>(v3174)
  t329 = extract<31:24>(v3174)
  t330 = extract<23:16>(v3174)
  t331 = extract<15:8>(v3174)
  t332 = extract<63:56>(v4201)
  t333 = extract<55:48>(v4201)
  t334 = extract<47:40>(v4201)
  t335 = extract<39:32>(v4201)
  t336 = extract<31:24>(v4201)
  t337 = extract<23:16>(v4201)
  t338 = extract<15:8>(v4201)
  t339 = (v4296 - v4303)
  t340 = (extract<31:0>(v4320) & extract<31:0>(v4243))
  t341 = extract<63:56>(v4369)
  t342 = extract<55:48>(v4369)
  t343 = extract<47:40>(v4369)
  t344 = extract<39:32>(v4369)
  t345 = extract<31:24>(v4368)
  t346 = extract<23:16>(v4368)
  t347 = extract<15:8>(v4368)
  t348 = extract<63:56>(v4460)
  t349 = extract<55:48>(v4460)
  t350 = extract<47:40>(v4460)
  t351 = extract<39:32>(v4460)
  t352 = extract<31:24>(v4460)
  t353 = extract<23:16>(v4460)
  t354 = extract<15:8>(v4460)
  t355 = extract<63:56>(v4830)
  t356 = extract<55:48>(v4830)
  t357 = extract<47:40>(v4830)
  t358 = extract<39:32>(v4830)
  t359 = extract<31:24>(v4830)
  t360 = extract<23:16>(v4830)
  t361 = extract<15:8>(v4830)
  t362 = extract<63:56>(v5163)
  t363 = extract<55:48>(v5163)
  t364 = extract<47:40>(v5163)
  t365 = extract<39:32>(v5163)
  t366 = extract<31:24>(v5163)
  t367 = extract<23:16>(v5163)
  t368 = extract<15:8>(v5163)
  t369 = extract<63:56>(v5475)
  t370 = extract<55:48>(v5475)
  t371 = extract<47:40>(v5475)
  t372 = extract<39:32>(v5475)
  t373 = extract<31:24>(v5475)
  t374 = extract<23:16>(v5475)
  t375 = extract<15:8>(v5475)
  t376 = extract<63:56>(v5488)
  t377 = extract<55:48>(v5488)
  t378 = extract<47:40>(v5488)
  t379 = extract<39:32>(v5488)
  t380 = extract<31:24>(v5488)
  t381 = extract<23:16>(v5488)
  t382 = extract<15:8>(v5488)
  t383 = (v6032 - v6039)
  t384 = extract<63:56>(v6192)
  t385 = extract<55:48>(v6192)
  t386 = extract<47:40>(v6192)
  t387 = extract<39:32>(v6192)
  t388 = extract<31:24>(v6192)
  t389 = extract<23:16>(v6192)
  t390 = extract<15:8>(v6192)
  t391 = extract<63:56>(v6426)
  t392 = extract<55:48>(v6426)
  t393 = extract<47:40>(v6426)
  t394 = extract<39:32>(v6426)
  t395 = extract<31:24>(v6426)
  t396 = extract<23:16>(v6426)
  t397 = extract<15:8>(v6426)
  t398 = extract<63:56>(v6537)
  t399 = extract<55:48>(v6537)
  t400 = extract<47:40>(v6537)
  t401 = extract<39:32>(v6537)
  t402 = extract<31:24>(v6537)
  t403 = extract<23:16>(v6537)
  t404 = extract<15:8>(v6537)
  t405 = extract<63:56>(v6572)
  t406 = extract<55:48>(v6572)
  t407 = extract<47:40>(v6572)
  t408 = extract<39:32>(v6572)
  t409 = extract<31:24>(v6572)
  t410 = extract<23:16>(v6572)
  t411 = extract<15:8>(v6572)
  t412 = extract<63:56>(v6779)
  t413 = extract<55:48>(v6779)
  t414 = extract<47:40>(v6779)
  t415 = extract<39:32>(v6779)
  t416 = extract<31:24>(v6779)
  t417 = extract<23:16>(v6779)
  t418 = extract<15:8>(v6779)
  t419 = extract<63:56>(v6911)
  t420 = extract<55:48>(v6911)
  t421 = extract<47:40>(v6911)
  t422 = extract<39:32>(v6911)
  t423 = extract<31:24>(v6911)
  t424 = extract<23:16>(v6911)
  t425 = extract<15:8>(v6911)
  t426 = extract<63:56>(v6946)
  t427 = extract<55:48>(v6946)
  t428 = extract<47:40>(v6946)
  t429 = extract<39:32>(v6946)
  t430 = extract<31:24>(v6946)
  t431 = extract<23:16>(v6946)
  t432 = extract<15:8>(v6946)
  t433 = (extract<31:0>(v7106) + 0x8d111bf5)
  t434 = extract<63:56>(v7228)
  t435 = extract<55:48>(v7228)
  t436 = extract<47:40>(v7228)
  t437 = extract<39:32>(v7228)
  t438 = extract<31:24>(v7228)
  t439 = extract<23:16>(v7228)
  t440 = extract<15:8>(v7228)
  t441 = extract<7:0>(v7517)
  t442 = (0x2 * extract<7:0>(v7517))
  t443 = (0x3 * extract<7:0>(v7517))
  t444 = (0x4 * extract<7:0>(v7517))
  t445 = (0x5 * extract<7:0>(v7517))
  t446 = (0x6 * extract<7:0>(v7517))
  t447 = (0x7 * extract<7:0>(v7517))
  t448 = (0x8 * extract<7:0>(v7517))
  t449 = (0x9 * extract<7:0>(v7517))
  t450 = (0xa * extract<7:0>(v7517))
  t451 = (0xb * extract<7:0>(v7517))
  t452 = (0xc * extract<7:0>(v7517))
  t453 = (0xd * extract<7:0>(v7517))
  t454 = (0xe * extract<7:0>(v7517))
  t455 = (0xf * extract<7:0>(v7517))
  t456 = (0x10 * extract<7:0>(v7517))
  t457 = (0x11 * extract<7:0>(v7517))
  t458 = (0x12 * extract<7:0>(v7517))
  t459 = (0x13 * extract<7:0>(v7517))
  t460 = (0x14 * extract<7:0>(v7517))
  t461 = (0x15 * extract<7:0>(v7517))
  t462 = (0x16 * extract<7:0>(v7517))
  t463 = (0x17 * extract<7:0>(v7517))
  t464 = (0x18 * extract<7:0>(v7517))
  t465 = (0x19 * extract<7:0>(v7517))
  t466 = (0x1a * extract<7:0>(v7517))
  t467 = (0x1b * extract<7:0>(v7517))
  t468 = (0x1c * extract<7:0>(v7517))
  t469 = (0x1d * extract<7:0>(v7517))
  t470 = (0x1e * extract<7:0>(v7517))
  t471 = (0x1f * extract<7:0>(v7517))
  t472 = (0x20 * extract<7:0>(v7517))
  t473 = (0x21 * extract<7:0>(v7517))
  t474 = (0x22 * extract<7:0>(v7517))
  t475 = (0x23 * extract<7:0>(v7517))
  t476 = (0x24 * extract<7:0>(v7517))
  t477 = (0x25 * extract<7:0>(v7517))
  t478 = (0x26 * extract<7:0>(v7517))
  t479 = (0x27 * extract<7:0>(v7517))
  t480 = (0x28 * extract<7:0>(v7517))
  t481 = (0x29 * extract<7:0>(v7517))
  t482 = (0x2a * extract<7:0>(v7517))
  t483 = (0x2b * extract<7:0>(v7517))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b93a67: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141964f67: mov rbp, rsp
    rbp = v2796;

    // 0x141964f71: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x141964f79: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x141964f95: mov rdx, rcx
    rdx = v2831;

    // 0x141964f98: sub rdx, r10
    rdx = t1;

    // 0x141964f9b: mov rax, rdx
    rax = v2835;

    // 0x141964f9e: sub rax, r14
    rax = t2;

    // 0x141964fab: add rdi, rax
    rdi = t3;

    // 0x141964fda: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141964fef: setb bl
    rbx = t4;

    // 0x141964ff5: or bl, r13b
    rbx = t4;

    // 0x141964fff: imul rdi, rsi
    rdi = v2855;

    // 0x141965003: add r14, r10
    r14 = t5;

    // 0x141965006: mov rbx, r10
    rbx = v2818;

    // 0x141965010: add r14, rdi
    r14 = t6;

    // 0x141965024: mov rdi, rcx
    rdi = v2831;

    // 0x141965027: mov r10, r8
    r10 = v2912;

    // 0x14196502d: mov r8, rdi
    r8 = v3007;

    // 0x141965040: imul r9, rsi
    r9 = v3027;

    // 0x14196506f: imul r8, rsi
    r8 = v3096;

    // 0x14196508a: sub rdx, rax
    rdx = t7;

    // 0x141965097: add rdi, rdx
    rdi = t8;

    // 0x14196509a: imul rdi, rsi
    rdi = v3154;

    // 0x14196509e: add rax, rbx
    rax = t9;

    // 0x1419650a1: add rax, rdi
    rax = t10;

    // 0x1419650dd: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1419650e5: sub rcx, rsi
    rcx = v3244;

    // 0x1419650fb: add rax, rsi
    rax = v3280;

    // 0x141965102: add rax, rdi
    rax = v3288;

    // 0x14196510c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141965119: mov r11, rax
    r11 = v3319;

    // 0x14196511f: mov r13, r12
    r13 = v2673;

    // 0x141965122: mov r12, rax
    r12 = v3319;

    // 0x14196513a: mov r10, r8
    r10 = v3361;

    // 0x141965148: add r10, r9
    r10 = v3374;

    // 0x141965152: mov rsi, r15
    rsi = v3386;

    // 0x141965159: add rsi, r10
    rsi = v3378;

    // 0x1419651c7: mov r11, rdx
    r11 = v3416;

    // 0x14196528f: mov r11, rax
    r11 = v3881;

    // 0x141965299: mov r14, r13
    r14 = v3332;

    // 0x14196529c: mov r13, qword ptr [r13 + 0x158]
    r13 = v2059;

    // 0x1419652ad: mov r8, r13
    r8 = v3928;

    // 0x1419652b0: xor r8, rdi
    r8 = t11;

    // 0x1419652b3: imul r8, rdi
    r8 = t12;

    // 0x1419652b7: mov rcx, r8
    rcx = v3941;

    // 0x1419652ba: shr rcx, 0x3c
    rcx = t13;

    // 0x1419652be: mov rsi, r8
    rsi = v3941;

    // 0x1419652c1: shr rsi, 0x20
    rsi = t14;

    // 0x1419652c5: shr rsi, cl
    rsi = t15;

    // 0x1419652d5: xor rsi, r8
    rsi = t16;

    // 0x1419652d8: imul rsi, rdi
    rsi = t17;

    // 0x1419652e6: mov rdi, r13
    rdi = v3928;

    // 0x1419652e9: xor rdi, rdx
    rdi = t18;

    // 0x1419652ec: imul rdi, rdx
    rdi = t19;

    // 0x1419652f0: mov rcx, rdi
    rcx = v4002;

    // 0x1419652f3: shr rcx, 0x3c
    rcx = t20;

    // 0x1419652f7: mov rax, rdi
    rax = v4002;

    // 0x1419652fa: shr rax, 0x20
    rax = t21;

    // 0x1419652fe: shr rax, cl
    rax = t22;

    // 0x14196530b: mov r9, r13
    r9 = v3928;

    // 0x14196530e: xor r9, r8
    r9 = t23;

    // 0x141965311: imul r9, r8
    r9 = t24;

    // 0x141965315: mov rcx, r9
    rcx = v4042;

    // 0x141965318: shr rcx, 0x3c
    rcx = t25;

    // 0x14196531c: mov r10, r9
    r10 = v4042;

    // 0x14196531f: shr r10, 0x20
    r10 = t26;

    // 0x141965323: shr r10, cl
    r10 = t27;

    // 0x141965326: xor rax, rdi
    rax = t28;

    // 0x141965329: imul rax, rdx
    rax = t29;

    // 0x14196532d: xor r10, r9
    r10 = t30;

    // 0x141965330: imul r10, r8
    r10 = t31;

    // 0x141965334: xor r10, rsi
    r10 = t32;

    // 0x141965341: xor r8, r10
    r8 = t33;

    // 0x14196534e: mov rdi, r13
    rdi = v3928;

    // 0x141965351: xor rdi, rdx
    rdi = t34;

    // 0x141965354: imul rdi, rdx
    rdi = t35;

    // 0x141965358: mov rcx, rdi
    rcx = v4120;

    // 0x14196535b: shr rcx, 0x3c
    rcx = t36;

    // 0x14196535f: mov r9, rdi
    r9 = v4120;

    // 0x141965362: shr r9, 0x20
    r9 = t37;

    // 0x141965366: shr r9, cl
    r9 = t38;

    // 0x141965369: xor r9, rdi
    r9 = t39;

    // 0x14196536c: imul r9, rdx
    r9 = t40;

    // 0x141965370: xor r9, rsi
    r9 = t41;

    // 0x14196537d: xor rcx, r9
    rcx = t42;

    // 0x141965380: mov r15, qword ptr [rbp - 0x28]
    r15 = v2899;

    // 0x141965388: add rbx, r11
    rbx = v3913;

    // 0x14196538f: xor rax, rsi
    rax = t43;

    // 0x1419653a3: add rdx, rax
    rdx = t44;

    // 0x1419653a8: or rcx, r8
    rcx = t45;

    // 0x1419653ab: sete dil
    rdi = t46;

    // 0x1419653b9: mov r9, r13
    r9 = v3928;

    // 0x1419653bc: xor r9, r8
    r9 = t47;

    // 0x1419653bf: imul r9, r8
    r9 = t48;

    // 0x1419653c3: mov rcx, r9
    rcx = v4256;

    // 0x1419653c6: shr rcx, 0x3c
    rcx = t49;

    // 0x1419653ca: mov r10, r9
    r10 = v4256;

    // 0x1419653cd: shr r10, 0x20
    r10 = t50;

    // 0x1419653d1: shr r10, cl
    r10 = t51;

    // 0x1419653d4: xor r10, r9
    r10 = t52;

    // 0x1419653d7: imul r10, r8
    r10 = t53;

    // 0x1419653db: xor r10, rsi
    r10 = t54;

    // 0x1419653ed: sete al
    rax = t55;

    // 0x1419653f0: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2054;

    // 0x1419653f4: mov r12, r14
    r12 = v3926;

    // 0x141965401: mov r9, rcx
    r9 = v4322;

    // 0x141965404: mov r10, rcx
    r10 = v4322;

    // 0x141965407: xor r9, r8
    r9 = t56;

    // 0x14196540a: imul r9, r8
    r9 = t57;

    // 0x14196540e: mov rcx, r9
    rcx = v4339;

    // 0x141965411: shr rcx, 0x3c
    rcx = t58;

    // 0x141965415: mov rsi, r9
    rsi = v4339;

    // 0x141965418: shr rsi, 0x20
    rsi = t59;

    // 0x14196541c: shr rsi, cl
    rsi = t60;

    // 0x14196541f: and eax, edi
    rax = t61;

    // 0x141965425: xor rsi, r9
    rsi = t62;

    // 0x141965428: imul rsi, r8
    rsi = t63;

    // 0x141965436: mov r9, r10
    r9 = v4330;

    // 0x141965439: xor r9, r8
    r9 = t64;

    // 0x14196543c: imul r9, r8
    r9 = t65;

    // 0x141965440: mov rcx, r9
    rcx = v4409;

    // 0x141965443: shr rcx, 0x3c
    rcx = t66;

    // 0x141965447: mov rdi, r9
    rdi = v4409;

    // 0x14196544a: shr rdi, 0x20
    rdi = t67;

    // 0x14196544e: shr rdi, cl
    rdi = t68;

    // 0x141965451: xor rdi, r9
    rdi = t69;

    // 0x141965454: imul rdi, r8
    rdi = t70;

    // 0x141965458: xor rdi, rsi
    rdi = t71;

    // 0x141965465: mov r9, r10
    r9 = v4330;

    // 0x141965468: mov r11, r10
    r11 = v4330;

    // 0x14196546b: xor r9, r8
    r9 = t72;

    // 0x14196546e: imul r9, r8
    r9 = t73;

    // 0x141965472: mov rcx, r9
    rcx = v4469;

    // 0x141965475: shr rcx, 0x3c
    rcx = t74;

    // 0x141965479: mov r10, r9
    r10 = v4469;

    // 0x14196547c: shr r10, 0x20
    r10 = t75;

    // 0x141965480: shr r10, cl
    r10 = t76;

    // 0x14196548d: xor rcx, rdi
    rcx = t77;

    // 0x141965490: xor r10, r9
    r10 = t78;

    // 0x141965493: imul r10, r8
    r10 = t79;

    // 0x141965497: xor r10, rsi
    r10 = t80;

    // 0x1419654a4: xor r8, r10
    r8 = t81;

    // 0x1419654a7: or r8, rcx
    r8 = t82;

    // 0x1419654b4: mov r9, r11
    r9 = v4460;

    // 0x1419654b7: mov r14, r11
    r14 = v4460;

    // 0x1419654c1: xor r9, rdi
    r9 = t83;

    // 0x1419654c4: imul r9, rdi
    r9 = t84;

    // 0x1419654c8: mov rcx, r9
    rcx = v4565;

    // 0x1419654cb: shr rcx, 0x3c
    rcx = t85;

    // 0x1419654cf: mov r10, r9
    r10 = v4565;

    // 0x1419654d2: shr r10, 0x20
    r10 = t86;

    // 0x1419654d6: shr r10, cl
    r10 = t87;

    // 0x1419654d9: xor r10, r9
    r10 = t88;

    // 0x1419654dc: imul r10, rdi
    r10 = t89;

    // 0x1419654e0: xor r10, rsi
    r10 = t90;

    // 0x1419654ed: xor rcx, r10
    rcx = t91;

    // 0x1419654f0: imul rdx, rax
    rdx = t92;

    // 0x1419654f4: mov r9, r15
    r9 = v4176;

    // 0x1419654fa: mov r10, qword ptr [rbp - 0x10]
    r10 = v2820;

    // 0x14196550b: sub rdi, rdx
    rdi = t93;

    // 0x141965519: or rcx, r8
    rcx = t94;

    // 0x141965521: sete al
    rax = t95;

    // 0x141965527: mov r11, rax
    r11 = v4676;

    // 0x141965538: mov r8, r14
    r8 = v4545;

    // 0x14196553b: xor r8, rax
    r8 = t96;

    // 0x14196553e: imul r8, rax
    r8 = t97;

    // 0x141965542: mov rcx, r8
    rcx = v4707;

    // 0x141965545: shr rcx, 0x3c
    rcx = t98;

    // 0x141965549: mov r9, r8
    r9 = v4707;

    // 0x14196554c: shr r9, 0x20
    r9 = t99;

    // 0x141965550: shr r9, cl
    r9 = t100;

    // 0x141965553: xor r9, r8
    r9 = t101;

    // 0x141965556: imul r9, rax
    r9 = t102;

    // 0x14196555a: xor r9, rsi
    r9 = t103;

    // 0x14196555d: add rdi, rdx
    rdi = v4621;

    // 0x141965560: sub r9, rdi
    r9 = t104;

    // 0x14196556d: add rax, r9
    rax = t105;

    // 0x141965574: mov r8, rax
    r8 = v4780;

    // 0x141965577: mov r11, r12
    r11 = v4324;

    // 0x14196557a: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2742;

    // 0x14196558c: mov rsi, r14
    rsi = v4788;

    // 0x141965596: mov rcx, rsi
    rcx = v4801;

    // 0x14196559d: mov rdx, rsi
    rdx = v4801;

    // 0x1419655a7: add r8, rdi
    r8 = v4754;

    // 0x1419655aa: mov r12, r8
    r12 = v4830;

    // 0x1419655be: mov rdi, r14
    rdi = v4788;

    // 0x1419655c8: mov rcx, rdi
    rcx = v4862;

    // 0x1419655cf: mov rax, rdi
    rax = v4862;

    // 0x1419655e3: mov r9, qword ptr [rbp - 0x68]
    r9 = v2880;

    // 0x1419655f4: sub rsi, r8
    rsi = t106;

    // 0x14196562d: mov rdi, r14
    rdi = v4788;

    // 0x141965637: mov rcx, rdi
    rcx = v4999;

    // 0x14196563e: mov r8, rdi
    r8 = v4999;

    // 0x141965672: mov r8, r14
    r8 = v4788;

    // 0x14196567c: mov rcx, r8
    rcx = v5083;

    // 0x141965683: mov r9, r8
    r9 = v5083;

    // 0x1419656ad: mov r9, qword ptr [r11 + 0x170]
    r9 = v2049;

    // 0x1419656be: mov r8, r9
    r8 = v5163;

    // 0x1419656c1: xor r8, r10
    r8 = t107;

    // 0x1419656c4: imul r8, r10
    r8 = t108;

    // 0x1419656c8: mov rcx, r8
    rcx = v5176;

    // 0x1419656cb: shr rcx, 0x3c
    rcx = t109;

    // 0x1419656cf: mov rsi, r8
    rsi = v5176;

    // 0x1419656d2: shr rsi, 0x20
    rsi = t110;

    // 0x1419656d6: shr rsi, cl
    rsi = t111;

    // 0x1419656e3: mov rbx, r9
    rbx = v5163;

    // 0x1419656e6: xor rbx, rdi
    rbx = t112;

    // 0x1419656e9: imul rbx, rdi
    rbx = t113;

    // 0x1419656ed: mov rcx, rbx
    rcx = v5216;

    // 0x1419656f0: shr rcx, 0x3c
    rcx = t114;

    // 0x1419656f4: mov r15, rbx
    r15 = v5216;

    // 0x1419656f7: shr r15, 0x20
    r15 = t115;

    // 0x1419656fb: shr r15, cl
    r15 = t116;

    // 0x1419656fe: xor rsi, r8
    rsi = t117;

    // 0x141965701: imul rsi, r10
    rsi = t118;

    // 0x141965705: xor r15, rbx
    r15 = t119;

    // 0x141965708: imul r15, rdi
    r15 = t120;

    // 0x14196570c: xor r15, rsi
    r15 = t121;

    // 0x141965719: xor rdi, r15
    rdi = t122;

    // 0x141965726: mov r10, r9
    r10 = v5163;

    // 0x141965730: xor r9, r8
    r9 = t123;

    // 0x141965733: imul r9, r8
    r9 = t124;

    // 0x141965737: mov rcx, r9
    rcx = v5305;

    // 0x14196573a: shr rcx, 0x3c
    rcx = t125;

    // 0x14196573e: mov rbx, r9
    rbx = v5305;

    // 0x141965741: shr rbx, 0x20
    rbx = t126;

    // 0x141965745: shr rbx, cl
    rbx = t127;

    // 0x141965748: xor rbx, r9
    rbx = t128;

    // 0x14196574b: imul rbx, r8
    rbx = t129;

    // 0x14196574f: xor rbx, rsi
    rbx = t130;

    // 0x14196575c: xor r8, rbx
    r8 = t131;

    // 0x141965769: mov rbx, r10
    rbx = v5285;

    // 0x14196576c: xor rbx, r9
    rbx = t132;

    // 0x14196576f: imul rbx, r9
    rbx = t133;

    // 0x141965773: mov rcx, rbx
    rcx = v5372;

    // 0x141965776: shr rcx, 0x3c
    rcx = t134;

    // 0x14196577a: mov r15, rbx
    r15 = v5372;

    // 0x14196577d: shr r15, 0x20
    r15 = t135;

    // 0x141965781: shr r15, cl
    r15 = t136;

    // 0x141965784: or r8, rdi
    r8 = t137;

    // 0x141965787: xor r15, rbx
    r15 = t138;

    // 0x14196578a: imul r15, r9
    r15 = t139;

    // 0x14196578e: xor r15, rsi
    r15 = t140;

    // 0x14196579b: xor rcx, r15
    rcx = t141;

    // 0x1419657a0: or rcx, r8
    rcx = t142;

    // 0x1419657aa: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1419657b1: mov r15, qword ptr [r11 + 8]
    r15 = v2048;

    // 0x1419657b5: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x1419657bd: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1419657d5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2975;

    // 0x1419657ee: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3058;

    // 0x141965804: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3116;

    // 0x14196581a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3174;

    // 0x141965829: setne dil
    rdi = t143;

    // 0x14196583e: mov rcx, r14
    rcx = v5580;

    // 0x141965845: mov r8, r14
    r8 = v5580;

    // 0x141965869: mov rax, r8
    rax = v5638;

    // 0x14196586c: sub rax, r12
    rax = t144;

    // 0x14196586f: mov r10, qword ptr [rbp - 0x88]
    r10 = v4947;

    // 0x141965876: sub rax, r10
    rax = v5658;

    // 0x141965883: add r8, rax
    r8 = t145;

    // 0x141965896: mov r14, qword ptr [rbp - 0x10]
    r14 = v2820;

    // 0x1419658ab: mov rsi, r13
    rsi = v3928;

    // 0x1419658ae: xor rsi, rdx
    rsi = t146;

    // 0x1419658b1: imul rsi, rdx
    rsi = t147;

    // 0x1419658b5: mov rcx, rsi
    rcx = v5722;

    // 0x1419658b8: shr rcx, 0x3c
    rcx = t148;

    // 0x1419658bc: mov rax, rsi
    rax = v5722;

    // 0x1419658bf: shr rax, 0x20
    rax = t149;

    // 0x1419658c3: shr rax, cl
    rax = t150;

    // 0x1419658d0: mov r9, qword ptr [rbp - 0x30]
    r9 = v4182;

    // 0x1419658d4: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3300;

    // 0x1419658df: xor rax, rsi
    rax = t151;

    // 0x1419658e2: imul rax, rdx
    rax = t152;

    // 0x1419658f0: mov rsi, r13
    rsi = v3928;

    // 0x1419658f3: mov r9, r13
    r9 = v3928;

    // 0x1419658f6: xor rsi, rdx
    rsi = t153;

    // 0x1419658f9: imul rsi, rdx
    rsi = t154;

    // 0x1419658fd: mov rcx, rsi
    rcx = v5792;

    // 0x141965900: shr rcx, 0x3c
    rcx = t155;

    // 0x141965904: mov rbx, rsi
    rbx = v5792;

    // 0x141965907: shr rbx, 0x20
    rbx = t156;

    // 0x14196590b: shr rbx, cl
    rbx = t157;

    // 0x14196590e: xor rbx, rsi
    rbx = t158;

    // 0x141965911: imul rbx, rdx
    rbx = t159;

    // 0x141965915: xor rbx, rax
    rbx = t160;

    // 0x141965922: xor r13, rbx
    r13 = t161;

    // 0x14196592f: mov rsi, r9
    rsi = v5783;

    // 0x141965932: xor rsi, rdx
    rsi = t162;

    // 0x141965935: imul rsi, rdx
    rsi = t163;

    // 0x141965939: mov rcx, rsi
    rcx = v5859;

    // 0x14196593c: shr rcx, 0x3c
    rcx = t164;

    // 0x141965940: mov rbx, rsi
    rbx = v5859;

    // 0x141965943: shr rbx, 0x20
    rbx = t165;

    // 0x141965947: shr rbx, cl
    rbx = t166;

    // 0x14196594a: xor rbx, rsi
    rbx = t167;

    // 0x14196594d: imul rbx, rdx
    rbx = t168;

    // 0x141965951: xor rbx, rax
    rbx = t169;

    // 0x14196595e: xor rcx, rbx
    rcx = t170;

    // 0x141965972: mov r14, r10
    r14 = v5666;

    // 0x141965975: mov r10, qword ptr [rbp - 0x80]
    r10 = v4830;

    // 0x141965979: add rdx, r10
    rdx = v5941;

    // 0x141965986: sub rsi, rdx
    rsi = t171;

    // 0x14196598d: or rcx, r13
    rcx = t172;

    // 0x141965990: sete bl
    rbx = t173;

    // 0x14196599d: mov r12, r9
    r12 = v5783;

    // 0x1419659a0: xor r12, r13
    r12 = t174;

    // 0x1419659a3: imul r12, r13
    r12 = t175;

    // 0x1419659a7: mov rcx, r12
    rcx = v5985;

    // 0x1419659aa: shr rcx, 0x3c
    rcx = t176;

    // 0x1419659ae: mov r11, r12
    r11 = v5985;

    // 0x1419659b1: shr r11, 0x20
    r11 = t177;

    // 0x1419659b5: shr r11, cl
    r11 = t178;

    // 0x1419659b8: xor r11, r12
    r11 = t179;

    // 0x1419659bb: imul r11, r13
    r11 = t180;

    // 0x1419659c2: xor r11, rax
    r11 = t181;

    // 0x1419659d8: sete r11b
    r11 = t182;

    // 0x1419659e3: mov r12, r11
    r12 = v6055;

    // 0x1419659f0: xor r9, rdi
    r9 = t183;

    // 0x1419659f3: imul r9, rdi
    r9 = t184;

    // 0x1419659f7: mov rcx, r9
    rcx = v6073;

    // 0x1419659fa: shr rcx, 0x3c
    rcx = t185;

    // 0x1419659fe: mov r11, r9
    r11 = v6073;

    // 0x141965a01: shr r11, 0x20
    r11 = t186;

    // 0x141965a05: shr r11, cl
    r11 = t187;

    // 0x141965a08: xor r11, r9
    r11 = t188;

    // 0x141965a0b: imul r11, rdi
    r11 = t189;

    // 0x141965a0f: xor r11, rax
    r11 = t190;

    // 0x141965a12: sub r11, r10
    r11 = t191;

    // 0x141965a15: sub r11, r14
    r11 = v6120;

    // 0x141965a18: sub r11, r8
    r11 = v6128;

    // 0x141965a1b: sub r11, rsi
    r11 = v6136;

    // 0x141965a28: add rcx, r11
    rcx = t192;

    // 0x141965a2b: add rdx, qword ptr [rbp - 0x48]
    rdx = t193;

    // 0x141965a2f: add rdx, rsi
    rdx = v6162;

    // 0x141965a3c: add rbx, rdx
    rbx = t194;

    // 0x141965a43: add rbx, rcx
    rbx = v6180;

    // 0x141965a54: mov r11, qword ptr [rbp - 0x10]
    r11 = v2820;

    // 0x141965a71: mov r10, qword ptr [rbp - 0x20]
    r10 = v5522;

    // 0x141965a82: imul rdi, r15
    rdi = t195;

    // 0x141965a86: lea rsi, [r8 + r15]
    rsi = t196;

    // 0x141965a8a: add r10, r8
    r10 = v6224;

    // 0x141965a8d: add rdi, r8
    rdi = t197;

    // 0x141965a90: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4369;

    // 0x141965a94: imul rcx, rsi
    rcx = t198;

    // 0x141965a98: sub r10, rcx
    r10 = t199;

    // 0x141965aa0: sub rdi, rcx
    rdi = t200;

    // 0x141965aa3: add rcx, r10
    rcx = v6284;

    // 0x141965aa6: sub rdi, r10
    rdi = v6300;

    // 0x141965aa9: sub rsi, rcx
    rsi = t201;

    // 0x141965aac: add rdx, rcx
    rdx = t202;

    // 0x141965aaf: mov r14, qword ptr [rbp - 0x28]
    r14 = v4676;

    // 0x141965ab3: or r14, qword ptr [rbp - 0x60]
    r14 = v4934;

    // 0x141965ab7: mov r8, r14
    r8 = v6342;

    // 0x141965aba: mov r13, qword ptr [rbp - 0x90]
    r13 = v5609;

    // 0x141965ac1: or r8, r13
    r8 = v6351;

    // 0x141965ac8: sub rdi, r8
    rdi = v6316;

    // 0x141965acb: sub rsi, r8
    rsi = v6324;

    // 0x141965ace: add rdx, r8
    rdx = v6332;

    // 0x141965ad1: mov rax, qword ptr [rbp - 0x18]
    rax = v5924;

    // 0x141965ad9: sub rsi, rdi
    rsi = v6372;

    // 0x141965adc: add rdx, rdi
    rdx = v6380;

    // 0x141965ae9: add rdi, rdx
    rdi = t203;

    // 0x141965aec: mov r15, r12
    r15 = v6062;

    // 0x141965af3: add rdi, rsi
    rdi = v6412;

    // 0x141965af6: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4786;

    // 0x141965b0c: mov r8, qword ptr [rbp - 0x50]
    r8 = v5475;

    // 0x141965b10: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5556;

    // 0x141965b17: sub r8, rcx
    r8 = v6469;

    // 0x141965b20: or rdi, r14
    rdi = v6483;

    // 0x141965b23: mov rsi, rax
    rsi = v6388;

    // 0x141965b26: or rsi, r12
    rsi = v6062;

    // 0x141965b2d: mov rdx, rsi
    rdx = v6499;

    // 0x141965b30: or rdx, r13
    rdx = v6351;

    // 0x141965b33: or rdx, rdi
    rdx = v6490;

    // 0x141965b36: imul r8, rdx
    r8 = v6473;

    // 0x141965b3a: add r8, rcx
    r8 = v6533;

    // 0x141965b41: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4460;

    // 0x141965b48: mov rax, qword ptr [rbp - 0xb0]
    rax = v5505;

    // 0x141965b4f: sub rcx, rax
    rcx = v6556;

    // 0x141965b52: imul rcx, rdx
    rcx = v6560;

    // 0x141965b56: add rcx, rax
    rcx = v6568;

    // 0x141965b59: mov rax, qword ptr [rbp - 0x20]
    rax = v5522;

    // 0x141965b5d: mov r10, rax
    r10 = v6580;

    // 0x141965b78: and r11, r12
    r11 = v6602;

    // 0x141965b9d: or r8, rax
    r8 = v6636;

    // 0x141965baa: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5488;

    // 0x141965bb1: imul r10, r11
    r10 = t204;

    // 0x141965bb5: sub r11, r8
    r11 = v6694;

    // 0x141965bb8: mov rax, r13
    rax = v6351;

    // 0x141965bbb: or rdi, r13
    rdi = v6490;

    // 0x141965bbe: imul rdi, r11
    rdi = v6700;

    // 0x141965bc2: sub r10, r8
    r10 = v6696;

    // 0x141965bc5: add r8, rdi
    r8 = v6717;

    // 0x141965bc8: sub r10, rdi
    r10 = t205;

    // 0x141965bcb: sub r11, rdi
    r11 = t206;

    // 0x141965bce: mov r12, qword ptr [rbp - 0x18]
    r12 = v5924;

    // 0x141965bd6: add r8, r10
    r8 = v6729;

    // 0x141965bd9: sub r11, r10
    r11 = v6745;

    // 0x141965be0: add r11, r8
    r11 = v6759;

    // 0x141965bea: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3319;

    // 0x141965bf1: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3881;

    // 0x141965bfb: mov rdi, r8
    rdi = v6802;

    // 0x141965bfe: mov r11, r8
    r11 = v6802;

    // 0x141965c01: mov r13, qword ptr [rbp - 0x58]
    r13 = v4369;

    // 0x141965c05: imul rdi, r13
    rdi = t207;

    // 0x141965c13: mov r15, qword ptr [rbp - 0x10]
    r15 = v2820;

    // 0x141965c1d: sub r8, rdi
    r8 = t208;

    // 0x141965c2a: add r10, r8
    r10 = t209;

    // 0x141965c2d: or rsi, r14
    rsi = v6342;

    // 0x141965c30: lea rcx, [rdi + rbx]
    rcx = t210;

    // 0x141965c34: mov r8, r11
    r8 = v6812;

    // 0x141965c37: sub r8, rdi
    r8 = t211;

    // 0x141965c3a: mov r11, qword ptr [rbp - 0x70]
    r11 = v4648;

    // 0x141965c42: add rcx, r10
    rcx = v6864;

    // 0x141965c45: sub r8, r10
    r8 = v6868;

    // 0x141965c48: mov rdi, rax
    rdi = v6708;

    // 0x141965c4b: or rsi, rax
    rsi = v6708;

    // 0x141965c52: add r8, rcx
    r8 = v6882;

    // 0x141965c5c: mov rax, qword ptr [rbp - 0xc8]
    rax = v5163;

    // 0x141965c63: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5539;

    // 0x141965c67: sub rax, rcx
    rax = v6930;

    // 0x141965c6a: imul rax, rdx
    rax = v6934;

    // 0x141965c6e: add rax, rcx
    rax = v6942;

    // 0x141965c82: add rcx, qword ptr [rbp - 0xf0]
    rcx = t212;

    // 0x141965c96: mov r8, r15
    r8 = v6822;

    // 0x141965c99: add rcx, rdx
    rcx = t213;

    // 0x141965c9c: mov r10, qword ptr [rbp - 0x60]
    r10 = v4934;

    // 0x141965ca4: mov rax, qword ptr [rbp - 0x48]
    rax = v5460;

    // 0x141965ca8: mov rdx, rax
    rdx = v7000;

    // 0x141965cab: sub rdx, rcx
    rdx = v7002;

    // 0x141965cc6: mov r15, rdi
    r15 = v6898;

    // 0x141965cc9: sub rdx, rsi
    rdx = v7004;

    // 0x141965cd9: add rsi, rcx
    rsi = v6996;

    // 0x141965ce6: add rcx, rsi
    rcx = v7062;

    // 0x141965ced: mov r14, r12
    r14 = v6753;

    // 0x141965cf0: add rcx, rdi
    rcx = v7064;

    // 0x141965cfa: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2880;

    // 0x141965d01: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5475;

    // 0x141965d05: add ecx, 0x8d111bf5
    rcx = t214;

    // 0x141965d28: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3005;

    // 0x141965d77: add rcx, qword ptr [rbp - 0xe0]
    rcx = t215;

    // 0x141965d85: mov r12, r9
    r12 = v6434;

    // 0x141965d92: imul rcx, r13
    rcx = t216;

    // 0x141965da0: imul rsi, r13
    rsi = t217;

    // 0x141965dae: add rdx, rsi
    rdx = t218;

    // 0x141965db5: sub rsi, rdx
    rsi = v7257;

    // 0x141965dc2: add rdi, rsi
    rdi = t219;

    // 0x141965dca: sub rsi, rdi
    rsi = v7275;

    // 0x141965dd7: add r8, rsi
    r8 = t220;

    // 0x141965dde: sub rsi, r8
    rsi = v7297;

    // 0x141965deb: add r9, rsi
    r9 = t221;

    // 0x141965df2: sub rsi, r9
    rsi = v7319;

    // 0x141965dff: add r10, rsi
    r10 = t222;

    // 0x141965e06: sub rsi, r10
    rsi = v7341;

    // 0x141965e13: add r11, rsi
    r11 = t223;

    // 0x141965e1b: add rcx, rbx
    rcx = t224;

    // 0x141965e1e: add rcx, rdx
    rcx = v7385;

    // 0x141965e21: add rcx, rdi
    rcx = v7393;

    // 0x141965e24: add rcx, r8
    rcx = v7401;

    // 0x141965e27: add rcx, r9
    rcx = v7409;

    // 0x141965e2a: add rcx, r10
    rcx = v7417;

    // 0x141965e2d: add rcx, r11
    rcx = v7425;

    // 0x141965e3a: add rdx, rcx
    rdx = t225;

    // 0x141965e3d: add rdx, qword ptr [rbp - 0x38]
    rdx = t226;

    // 0x141965e48: pop rbp
    rbp = v2057;

    // 0x140421dff: mov rsp, r12
    rsp = v7247;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6426;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6537;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6572;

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
    r9 = v6779;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6911;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6946;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140421e0f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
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
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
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

    // 0x140423e73: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b93a78: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b93a86: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b93a98: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142b93aad: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141964f66: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141964fbb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7f181287af1bc97c;

    // 0x141964fcf: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xed96dad741825a8a;

    // 0x141964fd6: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2899;

    // 0x141964fec: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xed96dad741825a89;

    // 0x141964ff2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141964ff8: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2880;

    // 0x141965009: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t311;
    *(uint8_t*)0x7fff001fed46 = t312;
    *(uint8_t*)0x7fff001fed45 = t313;
    *(uint8_t*)0x7fff001fed44 = t314;
    *(uint8_t*)0x7fff001fed43 = t315;
    *(uint8_t*)0x7fff001fed42 = t316;
    *(uint8_t*)0x7fff001fed41 = t317;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x141965013: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t318;
    *(uint8_t*)0x7fff001fee16 = t319;
    *(uint8_t*)0x7fff001fee15 = t320;
    *(uint8_t*)0x7fff001fee14 = t321;
    *(uint8_t*)0x7fff001fee13 = t322;
    *(uint8_t*)0x7fff001fee12 = t323;
    *(uint8_t*)0x7fff001fee11 = t324;
    *(uint64_t*)0x7fff001fee10 = v2975;

    // 0x141965047: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3005;

    // 0x14196504e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3058;

    // 0x141965079: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3116;

    // 0x1419650a4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t325;
    *(uint8_t*)0x7fff001fedfe = t326;
    *(uint8_t*)0x7fff001fedfd = t327;
    *(uint8_t*)0x7fff001fedfc = t328;
    *(uint8_t*)0x7fff001fedfb = t329;
    *(uint8_t*)0x7fff001fedfa = t330;
    *(uint8_t*)0x7fff001fedf9 = t331;
    *(uint64_t*)0x7fff001fedf8 = v3174;

    // 0x1419650b2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x22;
    *(uint8_t*)0x7fff001fee26 = 0x69;
    *(uint8_t*)0x7fff001fee25 = 0x23;
    *(uint8_t*)0x7fff001fee24 = 0xe6;
    *(uint8_t*)0x7fff001fee23 = 0xe5;
    *(uint8_t*)0x7fff001fee22 = 0xdd;
    *(uint8_t*)0x7fff001fee21 = 0xba;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x141965105: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x81;
    *(uint8_t*)0x7fff001fed7e = 0x3b;
    *(uint8_t*)0x7fff001fed7d = 0xcf;
    *(uint8_t*)0x7fff001fed7c = 0x4;
    *(uint8_t*)0x7fff001fed7b = 0x60;
    *(uint8_t*)0x7fff001fed7a = 0x64;
    *(uint8_t*)0x7fff001fed79 = 0x68;
    *(uint64_t*)0x7fff001fed78 = v3300;

    // 0x141965125: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3319;

    // 0x141965194: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419651d1: cmp r9, r10
    *(bytes<0>*)<sym> = v3374;

    // 0x1419651d8: cmp rdx, r10
    *(bytes<0>*)<sym> = v3416;

    // 0x141965202: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x5feb55;

    // 0x14196523a: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141965249: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141965254: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x1839b34;

    // 0x141965292: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xad;
    *(uint8_t*)0x7fff001fed5e = 0x13;
    *(uint8_t*)0x7fff001fed5d = 0x7;
    *(uint8_t*)0x7fff001fed5c = 0x36;
    *(uint8_t*)0x7fff001fed5b = 0x68;
    *(uint8_t*)0x7fff001fed5a = 0x5f;
    *(uint8_t*)0x7fff001fed59 = 0xeb;
    *(uint64_t*)0x7fff001fed58 = v3881;

    // 0x14196538b: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4182;

    // 0x141965392: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t332;
    *(uint8_t*)0x7fff001fed56 = t333;
    *(uint8_t*)0x7fff001fed55 = t334;
    *(uint8_t*)0x7fff001fed54 = t335;
    *(uint8_t*)0x7fff001fed53 = t336;
    *(uint8_t*)0x7fff001fed52 = t337;
    *(uint8_t*)0x7fff001fed51 = t338;
    *(uint64_t*)0x7fff001fed50 = v4201;

    // 0x1419653ea: cmp r10, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x14196541f: and eax, edi
    *(bytes<0>*)<sym> = t340;

    // 0x141965421: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t341;
    *(uint8_t*)0x7fff001fedde = t342;
    *(uint8_t*)0x7fff001feddd = t343;
    *(uint8_t*)0x7fff001feddc = t344;
    *(uint8_t*)0x7fff001feddb = t345;
    *(uint8_t*)0x7fff001fedda = t346;
    *(uint8_t*)0x7fff001fedd9 = t347;
    *(uint64_t*)0x7fff001fedd8 = v4369;

    // 0x1419654ba: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t348;
    *(uint8_t*)0x7fff001fed66 = t349;
    *(uint8_t*)0x7fff001fed65 = t350;
    *(uint8_t*)0x7fff001fed64 = t351;
    *(uint8_t*)0x7fff001fed63 = t352;
    *(uint8_t*)0x7fff001fed62 = t353;
    *(uint8_t*)0x7fff001fed61 = t354;
    *(uint64_t*)0x7fff001fed60 = v4460;

    // 0x141965511: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4648;

    // 0x14196552a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4676;

    // 0x1419655f7: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t355;
    *(uint8_t*)0x7fff001fedb6 = t356;
    *(uint8_t*)0x7fff001fedb5 = t357;
    *(uint8_t*)0x7fff001fedb4 = t358;
    *(uint8_t*)0x7fff001fedb3 = t359;
    *(uint8_t*)0x7fff001fedb2 = t360;
    *(uint8_t*)0x7fff001fedb1 = t361;
    *(uint64_t*)0x7fff001fedb0 = v4830;

    // 0x1419655fe: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4934;

    // 0x141965606: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4947;

    // 0x14196561c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xea36723d2afa3c7;

    // 0x141965661: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd4ee6bb280136f95;

    // 0x1419656a3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x53bfca03122cad4a;

    // 0x141965729: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t362;
    *(uint8_t*)0x7fff001fed6e = t363;
    *(uint8_t*)0x7fff001fed6d = t364;
    *(uint8_t*)0x7fff001fed6c = t365;
    *(uint8_t*)0x7fff001fed6b = t366;
    *(uint8_t*)0x7fff001fed6a = t367;
    *(uint8_t*)0x7fff001fed69 = t368;
    *(uint64_t*)0x7fff001fed68 = v5163;

    // 0x1419657a3: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v4786;

    // 0x1419657ad: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x3e;
    *(uint8_t*)0x7fff001fedee = 0xaa;
    *(uint8_t*)0x7fff001feded = 0xf7;
    *(uint8_t*)0x7fff001fedec = 0x68;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0x59;
    *(uint8_t*)0x7fff001fede9 = 0xed;
    *(uint64_t*)0x7fff001fede8 = v5460;

    // 0x1419657b9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t369;
    *(uint8_t*)0x7fff001fede6 = t370;
    *(uint8_t*)0x7fff001fede5 = t371;
    *(uint8_t*)0x7fff001fede4 = t372;
    *(uint8_t*)0x7fff001fede3 = t373;
    *(uint8_t*)0x7fff001fede2 = t374;
    *(uint8_t*)0x7fff001fede1 = t375;
    *(uint64_t*)0x7fff001fede0 = v5475;

    // 0x1419657c4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t376;
    *(uint8_t*)0x7fff001fed76 = t377;
    *(uint8_t*)0x7fff001fed75 = t378;
    *(uint8_t*)0x7fff001fed74 = t379;
    *(uint8_t*)0x7fff001fed73 = t380;
    *(uint8_t*)0x7fff001fed72 = t381;
    *(uint8_t*)0x7fff001fed71 = t382;
    *(uint64_t*)0x7fff001fed70 = v5488;

    // 0x1419657dd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5505;

    // 0x1419657f6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5522;

    // 0x14196580c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5539;

    // 0x141965822: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5556;

    // 0x141965851: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5609;

    // 0x141965862: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x75;
    *(uint8_t*)0x7fff001fed9e = 0xcc;
    *(uint8_t*)0x7fff001fed9d = 0xfb;
    *(uint8_t*)0x7fff001fed9c = 0x98;
    *(uint8_t*)0x7fff001fed9b = 0xd2;
    *(uint8_t*)0x7fff001fed9a = 0x48;
    *(uint8_t*)0x7fff001fed99 = 0xbe;
    *(uint64_t*)0x7fff001fed98 = v5638;

    // 0x14196589a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x52cc464357bb7980;

    // 0x1419658db: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0xad;
    *(uint8_t*)0x7fff001ff00e = 0x13;
    *(uint8_t*)0x7fff001ff00d = 0x7;
    *(uint8_t*)0x7fff001ff00c = 0x36;
    *(uint8_t*)0x7fff001ff00b = 0x68;
    *(uint8_t*)0x7fff001ff00a = 0x5f;
    *(uint8_t*)0x7fff001ff009 = 0xeb;
    *(uint64_t*)0x7fff001ff008 = v5753;

    // 0x14196596a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5924;

    // 0x1419659cf: cmp r11, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x141965a46: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t384;
    *(uint8_t*)0x7fff001fedfe = t385;
    *(uint8_t*)0x7fff001fedfd = t386;
    *(uint8_t*)0x7fff001fedfc = t387;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v6192;

    // 0x141965afd: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t384;
    *(uint8_t*)0x7fff001fee46 = t385;
    *(uint8_t*)0x7fff001fee45 = t386;
    *(uint8_t*)0x7fff001fee44 = t387;
    *(uint8_t*)0x7fff001fee43 = t388;
    *(uint8_t*)0x7fff001fee42 = t389;
    *(uint8_t*)0x7fff001fee41 = t390;
    *(uint64_t*)0x7fff001fee40 = v6192;

    // 0x141965b00: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
    *(uint64_t*)0x7fff001fee48 = v6426;

    // 0x141965b29: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6062;

    // 0x141965b3d: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t398;
    *(uint8_t*)0x7fff001fee76 = t399;
    *(uint8_t*)0x7fff001fee75 = t400;
    *(uint8_t*)0x7fff001fee74 = t401;
    *(uint8_t*)0x7fff001fee73 = t402;
    *(uint8_t*)0x7fff001fee72 = t403;
    *(uint8_t*)0x7fff001fee71 = t404;
    *(uint64_t*)0x7fff001fee70 = v6537;

    // 0x141965b7e: cmp r11, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x141965b8b: cmp r11, rax
    *(bytes<0>*)<sym> = v6604;

    // 0x141965b91: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t405;
    *(uint8_t*)0x7fff001fee96 = t406;
    *(uint8_t*)0x7fff001fee95 = t407;
    *(uint8_t*)0x7fff001fee94 = t408;
    *(uint8_t*)0x7fff001fee93 = t409;
    *(uint8_t*)0x7fff001fee92 = t410;
    *(uint8_t*)0x7fff001fee91 = t411;
    *(uint64_t*)0x7fff001fee90 = v6572;

    // 0x141965be3: mov qword ptr [r9 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v6779;

    // 0x141965c55: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t419;
    *(uint8_t*)0x7fff001fef36 = t420;
    *(uint8_t*)0x7fff001fef35 = t421;
    *(uint8_t*)0x7fff001fef34 = t422;
    *(uint8_t*)0x7fff001fef33 = t423;
    *(uint8_t*)0x7fff001fef32 = t424;
    *(uint8_t*)0x7fff001fef31 = t425;
    *(uint64_t*)0x7fff001fef30 = v6911;

    // 0x141965c71: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
    *(uint64_t*)0x7fff001fefb0 = v6946;

    // 0x141965cf3: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xc2;
    *(uint8_t*)0x7fff001fefde = 0x2d;
    *(uint8_t*)0x7fff001fefdd = 0x14;
    *(uint8_t*)0x7fff001fefdc = 0xe7;
    *(uint8_t*)0x7fff001fefdb = 0xf2;
    *(uint8_t*)0x7fff001fefda = 0xd0;
    *(uint8_t*)0x7fff001fefd9 = 0x48;
    *(uint64_t*)0x7fff001fefd8 = v7078;

    // 0x141965d05: add ecx, 0x8d111bf5
    *(bytes<0>*)<sym> = t433;

    // 0x141965d14: mov dword ptr [r9 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = 0x72;
    *(uint8_t*)0x7fff001fefe2 = 0xee;
    *(uint8_t*)0x7fff001fefe1 = 0xe4;
    *(uint32_t*)0x7fff001fefe0 = 0x72eee40b;

    // 0x141965d4b: mov dword ptr [r9 + 0x1a4], edx
    *(uint8_t*)0x7fff001fefe7 = 0x78;
    *(uint8_t*)0x7fff001fefe6 = 0x24;
    *(uint8_t*)0x7fff001fefe5 = 0x25;
    *(uint8_t*)0x7fff001fefe4 = 0x89;
    *(uint32_t*)0x7fff001fefe4 = 0x78242589;

    // 0x141965d65: mov dword ptr [r9 + 0x1a8], esi
    *(uint8_t*)0x7fff001fefeb = 0x4c;
    *(uint8_t*)0x7fff001fefea = 0xaf;
    *(uint8_t*)0x7fff001fefe9 = 0x64;
    *(uint32_t*)0x7fff001fefe8 = 0x4caf649c;

    // 0x141965d6c: mov dword ptr [r9 + 0x1ac], 0x233af01e
    *(uint8_t*)0x7fff001fefef = 0x23;
    *(uint8_t*)0x7fff001fefee = 0x3a;
    *(uint8_t*)0x7fff001fefed = 0xf0;
    *(uint8_t*)0x7fff001fefec = 0x1e;
    *(uint32_t*)0x7fff001fefec = 0x233af01e;

    // 0x141965d7e: mov qword ptr [r9 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t434;
    *(uint8_t*)0x7fff001feff6 = t435;
    *(uint8_t*)0x7fff001feff5 = t436;
    *(uint8_t*)0x7fff001feff4 = t437;
    *(uint8_t*)0x7fff001feff3 = t438;
    *(uint8_t*)0x7fff001feff2 = t439;
    *(uint8_t*)0x7fff001feff1 = t440;
    *(uint64_t*)0x7fff001feff0 = v7228;

    // 0x140421e02: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x140421e07;

    // 0x140421e0f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x140421e13;

    // 0xad130736685feb55: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t441;
    *(uint8_t*)0xad130736685feb55 = t441;

    // 0xad130736685feb57: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t442;
    *(uint8_t*)0xad130736685feb55 = t442;

    // 0xad130736685feb59: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t443;
    *(uint8_t*)0xad130736685feb55 = t443;

    // 0xad130736685feb5b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t444;
    *(uint8_t*)0xad130736685feb55 = t444;

    // 0xad130736685feb5d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t445;
    *(uint8_t*)0xad130736685feb55 = t445;

    // 0xad130736685feb5f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t446;
    *(uint8_t*)0xad130736685feb55 = t446;

    // 0xad130736685feb61: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t447;
    *(uint8_t*)0xad130736685feb55 = t447;

    // 0xad130736685feb63: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t448;
    *(uint8_t*)0xad130736685feb55 = t448;

    // 0xad130736685feb65: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t449;
    *(uint8_t*)0xad130736685feb55 = t449;

    // 0xad130736685feb67: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t450;
    *(uint8_t*)0xad130736685feb55 = t450;

    // 0xad130736685feb69: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t451;
    *(uint8_t*)0xad130736685feb55 = t451;

    // 0xad130736685feb6b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t452;
    *(uint8_t*)0xad130736685feb55 = t452;

    // 0xad130736685feb6d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t453;
    *(uint8_t*)0xad130736685feb55 = t453;

    // 0xad130736685feb6f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t454;
    *(uint8_t*)0xad130736685feb55 = t454;

    // 0xad130736685feb71: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t455;
    *(uint8_t*)0xad130736685feb55 = t455;

    // 0xad130736685feb73: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t456;
    *(uint8_t*)0xad130736685feb55 = t456;

    // 0xad130736685feb75: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t457;
    *(uint8_t*)0xad130736685feb55 = t457;

    // 0xad130736685feb77: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t458;
    *(uint8_t*)0xad130736685feb55 = t458;

    // 0xad130736685feb79: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t459;
    *(uint8_t*)0xad130736685feb55 = t459;

    // 0xad130736685feb7b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t460;
    *(uint8_t*)0xad130736685feb55 = t460;

    // 0xad130736685feb7d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t461;
    *(uint8_t*)0xad130736685feb55 = t461;

    // 0xad130736685feb7f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t462;
    *(uint8_t*)0xad130736685feb55 = t462;

    // 0xad130736685feb81: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t463;
    *(uint8_t*)0xad130736685feb55 = t463;

    // 0xad130736685feb83: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t464;
    *(uint8_t*)0xad130736685feb55 = t464;

    // 0xad130736685feb85: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t465;
    *(uint8_t*)0xad130736685feb55 = t465;

    // 0xad130736685feb87: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t466;
    *(uint8_t*)0xad130736685feb55 = t466;

    // 0xad130736685feb89: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t467;
    *(uint8_t*)0xad130736685feb55 = t467;

    // 0xad130736685feb8b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t468;
    *(uint8_t*)0xad130736685feb55 = t468;

    // 0xad130736685feb8d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t469;
    *(uint8_t*)0xad130736685feb55 = t469;

    // 0xad130736685feb8f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t470;
    *(uint8_t*)0xad130736685feb55 = t470;

    // 0xad130736685feb91: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t471;
    *(uint8_t*)0xad130736685feb55 = t471;

    // 0xad130736685feb93: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t472;
    *(uint8_t*)0xad130736685feb55 = t472;

    // 0xad130736685feb95: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t473;
    *(uint8_t*)0xad130736685feb55 = t473;

    // 0xad130736685feb97: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t474;
    *(uint8_t*)0xad130736685feb55 = t474;

    // 0xad130736685feb99: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t475;
    *(uint8_t*)0xad130736685feb55 = t475;

    // 0xad130736685feb9b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t476;
    *(uint8_t*)0xad130736685feb55 = t476;

    // 0xad130736685feb9d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t477;
    *(uint8_t*)0xad130736685feb55 = t477;

    // 0xad130736685feb9f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t478;
    *(uint8_t*)0xad130736685feb55 = t478;

    // 0xad130736685feba1: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t479;
    *(uint8_t*)0xad130736685feb55 = t479;

    // 0xad130736685feba3: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t480;
    *(uint8_t*)0xad130736685feb55 = t480;

    // 0xad130736685feba5: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t481;
    *(uint8_t*)0xad130736685feb55 = t481;

    // 0xad130736685feba7: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t482;
    *(uint8_t*)0xad130736685feb55 = t482;

    // 0xad130736685feba9: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t483;
    *(uint8_t*)0xad130736685feb55 = t483;
```
