# Devirtualized pseudocode — chain driver_1403eef31

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eef31` |
| seed | `0x41104a7bde32af1e` |
| insns_emulated | `3565` |
| expected_insns | `950` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd33c89baad3a8644` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 931 |
| raw mem_writes | 6203 |
| stmts after lifting | 2186 |
| constant-only writes before fold | 1165 |
| constant-only writes after fold  | 1165 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 600 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x281fc27482fc7148
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xd33c89baad3a8646
```

## CSE common sub-expressions

```
    t1 = (v3994 ^ v3992)
    t2 = (v3998 * v3992)
    t3 = (v4009 >> 0x3c)
    t4 = (v4018 >> 0x20)
    t5 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
    t6 = (v4036 ^ v4034)
    t7 = (v4038 * v4034)
    t8 = (v4049 >> 0x3c)
    t9 = (v4058 >> 0x20)
   t10 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t11 = (v4027 ^ v4005)
   t12 = (v4074 * v3992)
   t13 = (v4067 ^ v4045)
   t14 = (v4085 * v4034)
   t15 = (v4098 ^ v4096)
   t16 = (v4100 * v4096)
   t17 = (v4111 >> 0x3c)
   t18 = (v4120 >> 0x20)
   t19 = (v4122 >> (zext<64>(extract<7:0>(v4113)) & 0x3f))
   t20 = (v4129 ^ v4107)
   t21 = (v4136 * v4096)
   t22 = (v4143 ^ v4081)
   t23 = (v4156 ^ v4154)
   t24 = (v4171 * v4154)
   t25 = (v4182 >> 0x3c)
   t26 = (v4191 >> 0x20)
   t27 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
   t28 = (v4207 ^ v4147)
   t29 = (v4200 ^ v4178)
   t30 = (v4216 * v4154)
   t31 = (v4223 ^ v4081)
   t32 = (v4234 ^ v4227)
   t33 = (v4092 ^ v4081)
   t34 = (v4261 + v4243)
   t35 = (v4236 | v4209)
   t36 = concat(0x0, ((v4283 == 1) ? 0x1 : 0x0))
   t37 = (v4289 ^ v4287)
   t38 = (v4291 * v4287)
   t39 = (v4302 >> 0x3c)
   t40 = (v4311 >> 0x20)
   t41 = (v4313 >> (zext<64>(extract<7:0>(v4304)) & 0x3f))
   t42 = (v4320 ^ v4298)
   t43 = (v4327 * v4287)
   t44 = (v4334 ^ v4081)
   t45 = concat(extract<63:8>(v4304), 0x9f)
   t46 = concat(0x0, ((v4360 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4526)
   t48 = (v4263 * v4527)
   t49 = (v4826 - v4809)
   t50 = (v4849 + v4809)
   t51 = (v4944 - v4951)
   t52 = (v4967 + v4959)
   t53 = (v5187 - v4981)
   t54 = (v5411 - v4981)
   t55 = (v5413 - v5210)
   t56 = (v4461 ^ v5440)
   t57 = (v5444 * v5440)
   t58 = (v5455 >> 0x3c)
   t59 = (v5464 >> 0x20)
   t60 = (v5466 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t61 = (v5480 + v5421)
   t62 = (v5473 ^ v5451)
   t63 = (v5490 * v5440)
   t64 = (v5503 ^ v5501)
   t65 = (v5505 * v5501)
   t66 = (v5516 >> 0x3c)
   t67 = (v5525 >> 0x20)
   t68 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
   t69 = (v5534 ^ v5512)
   t70 = (v5541 * v5501)
   t71 = (v5548 ^ v5497)
   t72 = (v5561 ^ v5559)
   t73 = (v5563 * v5559)
   t74 = (v5574 >> 0x3c)
   t75 = (v5583 >> 0x20)
   t76 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
   t77 = (v5599 ^ v5552)
   t78 = (v5592 ^ v5570)
   t79 = (v5608 * v5559)
   t80 = (v5615 ^ v5497)
   t81 = (v5626 ^ v5619)
   t82 = (v5650 + v4981)
   t83 = (v5660 - v5652)
   t84 = (v5628 | v5601)
   t85 = concat(0x42c3e525635fce, ((v5692 == 1) ? 0x1 : 0x0))
   t86 = (v5715 ^ v5713)
   t87 = (v5719 * v5713)
   t88 = (v5730 >> 0x3c)
   t89 = (v5739 >> 0x20)
   t90 = (v5741 >> (zext<64>(extract<7:0>(v5732)) & 0x3f))
   t91 = (v5748 ^ v5726)
   t92 = (v5779 * v5713)
   t93 = (v5786 ^ v5497)
   t94 = concat(0x0, ((v5805 == 1) ? 0x1 : 0x0))
   t95 = (v5833 ^ v5820)
   t96 = (v5835 * v5820)
   t97 = (v5846 >> 0x3c)
   t98 = (v5855 >> 0x20)
   t99 = (v5857 >> (zext<64>(extract<7:0>(v5848)) & 0x3f))
  t100 = (v5864 ^ v5842)
  t101 = (v5871 * v5820)
  t102 = (v5878 ^ v5497)
  t103 = (v5882 - v4981)
  t104 = (v5889 - v5210)
  t105 = (v5921 + v5913)
  t106 = (v5652 + v4368)
  t107 = (v5947 + v5939)
  t108 = (v6005 - v6003)
  t109 = (v6017 * v6007)
  t110 = (v6003 + v6019)
  t111 = (v5995 ^ v5717)
  t112 = (v6040 - v6023)
  t113 = (v6019 + v6055)
  t114 = (v6007 - v6098)
  t115 = -(v6023)
  t116 = (v6122 - v6023)
  t117 = (v6023 + v6055)
  t118 = (v6114 - v6055)
  t119 = (v6124 - v6055)
  t120 = (v6132 + v6152)
  t121 = (v6164 - v6152)
  t122 = (v6142 - v6152)
  t123 = (v6287 << 0x34)
  t124 = (v6296 - v6289)
  t125 = (v6298 * v6015)
  t126 = (v6323 - v6289)
  t127 = (v6330 - v6317)
  t128 = (v6346 + v6338)
  t129 = (v6356 + v6317)
  t130 = (v6368 & v6370)
  t131 = (v6372 + v6372)
  t132 = (v6370 + v6387)
  t133 = (v6389 - v6379)
  t134 = (v6391 & v6401)
  t135 = (v6410 >> 0x24)
  t136 = (v6370 >> 0x23)
  t137 = zext<?>(v6426)
  t138 = zext<?>(v6442)
  t139 = (v6393 & v6401)
  t140 = zext<?>(v6466)
  t141 = zext<?>(v6475)
  t142 = (v6476 << 0x24)
  t143 = (v6451 - v6289)
  t144 = (v6504 + v6484)
  t145 = (v6531 - v6360)
  t146 = (v6541 - v6360)
  t147 = (v6360 + v6491)
  t148 = (v6551 + v6561)
  t149 = (v6543 - v6561)
  t150 = (v6691 - v6698)
  t151 = (v6681 & v6401)
  t152 = (v6670 >> 0x24)
  t153 = zext<?>(v6744)
  t154 = zext<?>(v6760)
  t155 = zext<?>(v6784)
  t156 = (v6785 << 0x24)
  t157 = -(v6698)
  t158 = (v6800 - v6708)
  t159 = (v6808 + v6793)
  t160 = (v6824 + v6708)
  t161 = (v6698 + v6830)
  t162 = -(v6830)
  t163 = concat(extract<63:8>(v6838), 0x9f)
  t164 = concat(extract<63:8>(v6721), 0x0)
  t165 = concat(extract<63:8>(v6858), 0x1)
  t166 = (v6976 * v6978)
  t167 = (v6984 + v6980)
  t168 = (v6980 - v6994)
  t169 = (v7006 + v6998)
  t170 = concat(extract<63:8>(v6858), 0x0)
  t171 = (v7034 - v6289)
  t172 = (v7057 - v7055)
  t173 = (v7078 * v7059)
  t174 = (v7055 + v7080)
  t175 = (v7109 - v7084)
  t176 = (v7124 | v6978)
  t177 = (v7130 * v7036)
  t178 = (v7141 - v7137)
  t179 = -(v7084)
  t180 = (v7157 - v7126)
  t181 = (v7196 + v7188)
  t182 = (v7305 + v7137)
  t183 = (v7315 - v7137)
  t184 = (v7307 + v7151)
  t185 = (v7317 - v7151)
  t186 = (v7084 + v7126)
  t187 = (v7126 + v7080)
  t188 = (v7384 - v7376)
  t189 = (v7368 + v7394)
  t190 = (v7386 - v7394)
  t191 = (v7437 - v7435)
  t192 = (v7447 + v7439)
  t193 = (v7435 + v4368)
  t194 = (v7467 + v7465)
  t195 = (v7502 * v7500)
  t196 = (v7188 - v7206)
  t197 = (v7500 + v7508)
  t198 = (v7536 + v7528)
  t199 = (v7558 + v7550)
  t200 = (v7504 + v2796)
  t201 = (v7572 + v6994)
  t202 = (v7588 + v7206)
  t203 = (v7628 + v7620)
  t204 = (v7630 + v5963)
  t205 = (v7812 * v7810)
  t206 = (v7818 >> 0x20)
  t207 = (v7827 >> 0x3c)
  t208 = (v7820 >> (zext<64>(extract<7:0>(v7829)) & 0x3f))
  t209 = (v7836 ^ v7814)
  t210 = (v7845 * v7810)
  t211 = (v7852 ^ v7806)
  t212 = (v7808 << 0x30)
  t213 = (v7863 | v7702)
  t214 = (v7877 * v7856)
  t215 = -(v7879)
  t216 = (v7895 * v7856)
  t217 = (v7901 ^ v7806)
  t218 = (v7903 ^ v7897)
  t219 = (v7917 * v7856)
  t220 = (v7923 - v7919)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2054)
  t236 = extract<55:48>(v2054)
  t237 = extract<47:40>(v2054)
  t238 = extract<39:32>(v2054)
  t239 = extract<31:24>(v2054)
  t240 = extract<23:16>(v2054)
  t241 = extract<15:8>(v2054)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2056)
  t250 = extract<55:48>(v2056)
  t251 = extract<47:40>(v2056)
  t252 = extract<39:32>(v2056)
  t253 = extract<31:24>(v2056)
  t254 = extract<23:16>(v2056)
  t255 = extract<15:8>(v2056)
  t256 = extract<63:56>(v2051)
  t257 = extract<55:48>(v2051)
  t258 = extract<47:40>(v2051)
  t259 = extract<39:32>(v2051)
  t260 = extract<31:24>(v2051)
  t261 = extract<23:16>(v2051)
  t262 = extract<15:8>(v2051)
  t263 = extract<63:56>(v2053)
  t264 = extract<55:48>(v2053)
  t265 = extract<47:40>(v2053)
  t266 = extract<39:32>(v2053)
  t267 = extract<31:24>(v2053)
  t268 = extract<23:16>(v2053)
  t269 = extract<15:8>(v2053)
  t270 = extract<63:56>(v2055)
  t271 = extract<55:48>(v2055)
  t272 = extract<47:40>(v2055)
  t273 = extract<39:32>(v2055)
  t274 = extract<31:24>(v2055)
  t275 = extract<23:16>(v2055)
  t276 = extract<15:8>(v2055)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2403)
  t285 = extract<55:48>(v2403)
  t286 = extract<47:40>(v2403)
  t287 = extract<39:32>(v2403)
  t288 = extract<31:24>(v2403)
  t289 = extract<23:16>(v2403)
  t290 = extract<15:8>(v2403)
  t291 = extract<63:56>(v2059)
  t292 = extract<55:48>(v2059)
  t293 = extract<47:40>(v2059)
  t294 = extract<39:32>(v2059)
  t295 = extract<31:24>(v2059)
  t296 = extract<23:16>(v2059)
  t297 = extract<15:8>(v2059)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v3996)
  t306 = extract<55:48>(v3996)
  t307 = extract<47:40>(v3996)
  t308 = extract<39:32>(v3996)
  t309 = extract<31:24>(v3996)
  t310 = extract<23:16>(v3996)
  t311 = extract<15:8>(v3996)
  t312 = extract<63:56>(v4243)
  t313 = extract<55:48>(v4243)
  t314 = extract<47:40>(v4243)
  t315 = extract<39:32>(v4243)
  t316 = extract<31:24>(v4243)
  t317 = extract<23:16>(v4243)
  t318 = extract<15:8>(v4243)
  t319 = (v4338 - v4345)
  t320 = extract<63:56>(v4381)
  t321 = extract<55:48>(v4381)
  t322 = extract<47:40>(v4381)
  t323 = extract<39:32>(v4381)
  t324 = extract<31:24>(v4381)
  t325 = extract<23:16>(v4381)
  t326 = extract<15:8>(v4381)
  t327 = extract<63:56>(v4394)
  t328 = extract<55:48>(v4394)
  t329 = extract<47:40>(v4394)
  t330 = extract<39:32>(v4394)
  t331 = extract<31:24>(v4394)
  t332 = extract<23:16>(v4394)
  t333 = extract<15:8>(v4394)
  t334 = extract<63:56>(v4409)
  t335 = extract<55:48>(v4409)
  t336 = extract<47:40>(v4409)
  t337 = extract<39:32>(v4409)
  t338 = extract<31:24>(v4409)
  t339 = extract<23:16>(v4409)
  t340 = extract<15:8>(v4409)
  t341 = extract<63:56>(v4422)
  t342 = extract<55:48>(v4422)
  t343 = extract<47:40>(v4422)
  t344 = extract<39:32>(v4422)
  t345 = extract<31:24>(v4422)
  t346 = extract<23:16>(v4422)
  t347 = extract<15:8>(v4422)
  t348 = extract<63:56>(v4435)
  t349 = extract<55:48>(v4435)
  t350 = extract<47:40>(v4435)
  t351 = extract<39:32>(v4435)
  t352 = extract<31:24>(v4435)
  t353 = extract<23:16>(v4435)
  t354 = extract<15:8>(v4435)
  t355 = extract<63:56>(v4448)
  t356 = extract<55:48>(v4448)
  t357 = extract<47:40>(v4448)
  t358 = extract<39:32>(v4448)
  t359 = extract<31:24>(v4448)
  t360 = extract<23:16>(v4448)
  t361 = extract<15:8>(v4448)
  t362 = extract<63:56>(v4463)
  t363 = extract<55:48>(v4463)
  t364 = extract<47:40>(v4463)
  t365 = extract<39:32>(v4463)
  t366 = extract<31:24>(v4463)
  t367 = extract<23:16>(v4463)
  t368 = extract<15:8>(v4463)
  t369 = (extract<31:0>(v4484) & extract<31:0>(v4285))
  t370 = extract<63:56>(v4527)
  t371 = extract<55:48>(v4527)
  t372 = extract<47:40>(v4527)
  t373 = extract<39:32>(v4527)
  t374 = extract<31:24>(v4526)
  t375 = extract<23:16>(v4526)
  t376 = extract<15:8>(v4526)
  t377 = extract<63:56>(v5210)
  t378 = extract<55:48>(v5210)
  t379 = extract<47:40>(v5210)
  t380 = extract<39:32>(v5210)
  t381 = extract<31:24>(v5210)
  t382 = extract<23:16>(v5210)
  t383 = extract<15:8>(v5210)
  t384 = (v5790 - v5797)
  t385 = extract<63:56>(v5717)
  t386 = extract<55:48>(v5717)
  t387 = extract<47:40>(v5717)
  t388 = extract<39:32>(v5717)
  t389 = extract<31:24>(v5717)
  t390 = extract<23:16>(v5717)
  t391 = extract<15:8>(v5717)
  t392 = extract<63:56>(v5963)
  t393 = extract<55:48>(v5963)
  t394 = extract<47:40>(v5963)
  t395 = extract<39:32>(v5963)
  t396 = extract<31:24>(v5963)
  t397 = extract<23:16>(v5963)
  t398 = extract<15:8>(v5963)
  t399 = extract<63:56>(v6251)
  t400 = extract<55:48>(v6251)
  t401 = extract<47:40>(v6251)
  t402 = extract<39:32>(v6251)
  t403 = extract<31:24>(v6251)
  t404 = extract<23:16>(v6251)
  t405 = extract<15:8>(v6251)
  t406 = extract<63:56>(v6298)
  t407 = extract<55:48>(v6298)
  t408 = extract<47:40>(v6298)
  t409 = extract<39:32>(v6298)
  t410 = extract<31:24>(v6298)
  t411 = extract<23:16>(v6298)
  t412 = extract<15:8>(v6298)
  t413 = (extract<31:0>(v6419) & 0x80b61f)
  t414 = (v6403 - v6387)
  t415 = (extract<31:0>(v6412) + zext<?>(v6436))
  t416 = (v6403 - v6451)
  t417 = (v6442 - (v6426 + zext<?>(v6460)))
  t418 = (v6466 + 0x8405b0f)
  t419 = extract<63:56>(v6289)
  t420 = extract<55:48>(v6289)
  t421 = extract<47:40>(v6289)
  t422 = extract<39:32>(v6289)
  t423 = extract<31:24>(v6289)
  t424 = extract<23:16>(v6289)
  t425 = extract<15:8>(v6289)
  t426 = extract<63:56>(v6512)
  t427 = extract<55:48>(v6512)
  t428 = extract<47:40>(v6512)
  t429 = extract<39:32>(v6512)
  t430 = extract<31:24>(v6512)
  t431 = extract<23:16>(v6512)
  t432 = extract<15:8>(v6512)
  t433 = extract<31:0>(v6735)
  t434 = (extract<31:0>(v6735) + zext<?>(v6754))
  t435 = (v6760 - (v6744 + zext<?>(v6778)))
  t436 = extract<63:56>(v6926)
  t437 = extract<55:48>(v6926)
  t438 = extract<47:40>(v6926)
  t439 = extract<39:32>(v6926)
  t440 = extract<31:24>(v6926)
  t441 = extract<23:16>(v6926)
  t442 = extract<15:8>(v6926)
  t443 = extract<63:56>(v6939)
  t444 = extract<55:48>(v6939)
  t445 = extract<47:40>(v6939)
  t446 = extract<39:32>(v6939)
  t447 = extract<31:24>(v6939)
  t448 = extract<23:16>(v6939)
  t449 = extract<15:8>(v6939)
  t450 = extract<63:56>(v6612)
  t451 = extract<55:48>(v6612)
  t452 = extract<47:40>(v6612)
  t453 = extract<39:32>(v6612)
  t454 = extract<31:24>(v6612)
  t455 = extract<23:16>(v6612)
  t456 = extract<15:8>(v6612)
  t457 = extract<63:56>(v6858)
  t458 = extract<55:48>(v6858)
  t459 = extract<47:40>(v6858)
  t460 = extract<39:32>(v6858)
  t461 = extract<31:24>(v6858)
  t462 = extract<23:16>(v6858)
  t463 = extract<15:8>(v6858)
  t464 = extract<63:56>(v7036)
  t465 = extract<55:48>(v7036)
  t466 = extract<47:40>(v7036)
  t467 = extract<39:32>(v7036)
  t468 = extract<31:24>(v7036)
  t469 = extract<23:16>(v7036)
  t470 = extract<15:8>(v7036)
  t471 = extract<63:56>(v7059)
  t472 = extract<55:48>(v7059)
  t473 = extract<47:40>(v7059)
  t474 = extract<39:32>(v7059)
  t475 = extract<31:24>(v7059)
  t476 = extract<23:16>(v7059)
  t477 = extract<15:8>(v7059)
  t478 = extract<63:56>(v7173)
  t479 = extract<55:48>(v7173)
  t480 = extract<47:40>(v7173)
  t481 = extract<39:32>(v7173)
  t482 = extract<31:24>(v7173)
  t483 = extract<23:16>(v7173)
  t484 = extract<15:8>(v7173)
  t485 = extract<63:56>(v7347)
  t486 = extract<55:48>(v7347)
  t487 = extract<47:40>(v7347)
  t488 = extract<39:32>(v7347)
  t489 = extract<31:24>(v7347)
  t490 = extract<23:16>(v7347)
  t491 = extract<15:8>(v7347)
  t492 = extract<63:56>(v7416)
  t493 = extract<55:48>(v7416)
  t494 = extract<47:40>(v7416)
  t495 = extract<39:32>(v7416)
  t496 = extract<31:24>(v7416)
  t497 = extract<23:16>(v7416)
  t498 = extract<15:8>(v7416)
  t499 = extract<63:56>(v7481)
  t500 = extract<55:48>(v7481)
  t501 = extract<47:40>(v7481)
  t502 = extract<39:32>(v7481)
  t503 = extract<31:24>(v7481)
  t504 = extract<23:16>(v7481)
  t505 = extract<63:56>(v7684)
  t506 = extract<55:48>(v7684)
  t507 = extract<47:40>(v7684)
  t508 = extract<39:32>(v7684)
  t509 = extract<31:24>(v7684)
  t510 = extract<23:16>(v7684)
  t511 = extract<15:8>(v7684)
  t512 = extract<63:56>(v7692)
  t513 = extract<55:48>(v7692)
  t514 = extract<47:40>(v7692)
  t515 = extract<39:32>(v7692)
  t516 = extract<31:24>(v7692)
  t517 = extract<23:16>(v7692)
  t518 = extract<15:8>(v7692)
  t519 = extract<63:56>(v7724)
  t520 = extract<55:48>(v7724)
  t521 = extract<47:40>(v7724)
  t522 = extract<39:32>(v7724)
  t523 = extract<31:24>(v7724)
  t524 = extract<23:16>(v7724)
  t525 = extract<15:8>(v7724)
  t526 = extract<63:56>(v7722)
  t527 = extract<55:48>(v7722)
  t528 = extract<47:40>(v7722)
  t529 = extract<39:32>(v7722)
  t530 = extract<31:24>(v7722)
  t531 = extract<23:16>(v7722)
  t532 = extract<7:0>(v7870)
  t533 = (0x2 * extract<7:0>(v7870))
  t534 = (0x3 * extract<7:0>(v7870))
  t535 = (0x4 * extract<7:0>(v7870))
  t536 = (0x5 * extract<7:0>(v7870))
  t537 = (0x6 * extract<7:0>(v7870))
  t538 = (0x7 * extract<7:0>(v7870))
  t539 = (0x8 * extract<7:0>(v7870))
  t540 = (0x9 * extract<7:0>(v7870))
  t541 = (0xa * extract<7:0>(v7870))
  t542 = (0xb * extract<7:0>(v7870))
  t543 = (0xc * extract<7:0>(v7870))
  t544 = (0xd * extract<7:0>(v7870))
  t545 = (0xe * extract<7:0>(v7870))
  t546 = (0xf * extract<7:0>(v7870))
  t547 = (0x10 * extract<7:0>(v7870))
  t548 = (0x11 * extract<7:0>(v7870))
  t549 = (0x12 * extract<7:0>(v7870))
  t550 = (0x13 * extract<7:0>(v7870))
  t551 = (0x14 * extract<7:0>(v7870))
  t552 = (0x15 * extract<7:0>(v7870))
  t553 = (0x16 * extract<7:0>(v7870))
  t554 = (0x17 * extract<7:0>(v7870))
  t555 = (0x18 * extract<7:0>(v7870))
  t556 = (0x19 * extract<7:0>(v7870))
  t557 = (0x1a * extract<7:0>(v7870))
  t558 = (0x1b * extract<7:0>(v7870))
  t559 = (0x1c * extract<7:0>(v7870))
  t560 = (0x1d * extract<7:0>(v7870))
  t561 = (0x1e * extract<7:0>(v7870))
  t562 = (0x1f * extract<7:0>(v7870))
  t563 = (0x20 * extract<7:0>(v7870))
  t564 = (0x21 * extract<7:0>(v7870))
  t565 = (0x22 * extract<7:0>(v7870))
  t566 = (0x23 * extract<7:0>(v7870))
  t567 = (0x24 * extract<7:0>(v7870))
  t568 = (0x25 * extract<7:0>(v7870))
  t569 = (0x26 * extract<7:0>(v7870))
  t570 = (0x27 * extract<7:0>(v7870))
  t571 = (0x28 * extract<7:0>(v7870))
  t572 = (0x29 * extract<7:0>(v7870))
  t573 = (0x2a * extract<7:0>(v7870))
  t574 = (0x2b * extract<7:0>(v7870))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142728ab7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d494d1: mov rbp, rsp
    rbp = v2774;

    // 0x141d494db: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141d494e3: mov r8, qword ptr [r12 + 0x199]
    r8 = v2735;

    // 0x141d4951c: mov r10, rdx
    r10 = v2845;

    // 0x141d49531: mov r9, rcx
    r9 = v2826;

    // 0x141d49545: mov rdx, rcx
    rdx = v2885;

    // 0x141d49566: add r11, rsi
    r11 = v2917;

    // 0x141d49591: add rsi, rdx
    rsi = v2986;

    // 0x141d495e5: imul rsi, rdx
    rsi = v3074;

    // 0x141d495e9: mov rdi, rdx
    rdi = v3053;

    // 0x141d49610: imul rax, r10
    rax = v3126;

    // 0x141d49614: mov r11, r10
    r11 = v2847;

    // 0x141d4963b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141d49654: add rsi, rdx
    rsi = v3211;

    // 0x141d4968c: imul rdx, rdi
    rdx = v3277;

    // 0x141d496b4: mov r8, rcx
    r8 = v3327;

    // 0x141d496b7: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141d496c4: mov rcx, r12
    rcx = v3337;

    // 0x141d496ca: mov rax, r12
    rax = v3337;

    // 0x141d496df: mov rdi, r15
    rdi = v3377;

    // 0x141d496ed: mov r9, r10
    r9 = v3390;

    // 0x141d496fb: add r9, r13
    r9 = v3403;

    // 0x141d496fe: mov rsi, r9
    rsi = v3407;

    // 0x141d49701: add r9, rdi
    r9 = v3383;

    // 0x141d49704: imul r8, r11
    r8 = v3335;

    // 0x141d4977c: mov rcx, r8
    rcx = v3449;

    // 0x141d4982f: mov rax, rsi
    rax = v3901;

    // 0x141d49854: add rax, rcx
    rax = v3957;

    // 0x141d4985b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2673;

    // 0x141d4985f: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x141d49870: mov rsi, rcx
    rsi = v3990;

    // 0x141d49873: mov r10, rcx
    r10 = v3990;

    // 0x141d49876: xor rsi, rax
    rsi = t1;

    // 0x141d49879: imul rsi, rax
    rsi = t2;

    // 0x141d4987d: mov rcx, rsi
    rcx = v4005;

    // 0x141d49880: shr rcx, 0x3c
    rcx = t3;

    // 0x141d49884: mov rdx, rsi
    rdx = v4005;

    // 0x141d49887: shr rdx, 0x20
    rdx = t4;

    // 0x141d4988b: shr rdx, cl
    rdx = t5;

    // 0x141d49898: mov r8, r10
    r8 = v3996;

    // 0x141d4989b: xor r8, rdi
    r8 = t6;

    // 0x141d4989e: imul r8, rdi
    r8 = t7;

    // 0x141d498a2: mov rcx, r8
    rcx = v4045;

    // 0x141d498a5: shr rcx, 0x3c
    rcx = t8;

    // 0x141d498a9: mov r9, r8
    r9 = v4045;

    // 0x141d498ac: shr r9, 0x20
    r9 = t9;

    // 0x141d498b0: shr r9, cl
    r9 = t10;

    // 0x141d498b3: xor rdx, rsi
    rdx = t11;

    // 0x141d498b6: imul rdx, rax
    rdx = t12;

    // 0x141d498ba: xor r9, r8
    r9 = t13;

    // 0x141d498bd: imul r9, rdi
    r9 = t14;

    // 0x141d498cb: mov rdi, r10
    rdi = v3996;

    // 0x141d498ce: xor rdi, rsi
    rdi = t15;

    // 0x141d498d1: imul rdi, rsi
    rdi = t16;

    // 0x141d498d5: mov rcx, rdi
    rcx = v4107;

    // 0x141d498d8: shr rcx, 0x3c
    rcx = t17;

    // 0x141d498dc: mov rax, rdi
    rax = v4107;

    // 0x141d498df: shr rax, 0x20
    rax = t18;

    // 0x141d498e3: shr rax, cl
    rax = t19;

    // 0x141d498e6: xor rax, rdi
    rax = t20;

    // 0x141d498e9: imul rax, rsi
    rax = t21;

    // 0x141d498ed: xor rax, rdx
    rax = t22;

    // 0x141d498fa: mov rdi, r10
    rdi = v3996;

    // 0x141d498fd: mov r11, r10
    r11 = v3996;

    // 0x141d49904: xor rdi, rsi
    rdi = t23;

    // 0x141d49907: imul rdi, rsi
    rdi = t24;

    // 0x141d4990b: mov rcx, rdi
    rcx = v4178;

    // 0x141d4990e: shr rcx, 0x3c
    rcx = t25;

    // 0x141d49912: mov r8, rdi
    r8 = v4178;

    // 0x141d49915: shr r8, 0x20
    r8 = t26;

    // 0x141d49919: shr r8, cl
    r8 = t27;

    // 0x141d49926: xor rcx, rax
    rcx = t28;

    // 0x141d49929: xor r8, rdi
    r8 = t29;

    // 0x141d4992c: imul r8, rsi
    r8 = t30;

    // 0x141d49930: xor r8, rdx
    r8 = t31;

    // 0x141d4993d: xor rax, r8
    rax = t32;

    // 0x141d49940: xor r9, rdx
    r9 = t33;

    // 0x141d49954: add r10, r9
    r10 = t34;

    // 0x141d49959: or rax, rcx
    rax = t35;

    // 0x141d4995c: sete dil
    rdi = t36;

    // 0x141d4996a: mov rsi, r11
    rsi = v4158;

    // 0x141d4996d: xor rsi, rax
    rsi = t37;

    // 0x141d49970: imul rsi, rax
    rsi = t38;

    // 0x141d49974: mov rcx, rsi
    rcx = v4298;

    // 0x141d49977: shr rcx, 0x3c
    rcx = t39;

    // 0x141d4997b: mov r8, rsi
    r8 = v4298;

    // 0x141d4997e: shr r8, 0x20
    r8 = t40;

    // 0x141d49982: shr r8, cl
    r8 = t41;

    // 0x141d49985: xor r8, rsi
    r8 = t42;

    // 0x141d49988: imul r8, rax
    r8 = t43;

    // 0x141d4998c: xor r8, rdx
    r8 = t44;

    // 0x141d4999e: mov cl, byte ptr [rbx + 0x198]
    rcx = t45;

    // 0x141d499a7: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x141d499b1: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x141d499b9: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x141d499c5: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x141d499d0: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x141d499de: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x141d499e9: mov rcx, qword ptr [rbx + 0x100]
    rcx = v2055;

    // 0x141d499f4: mov r12, qword ptr [rbx + 0x158]
    r12 = v2059;

    // 0x141d499fb: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x141d49a10: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2936;

    // 0x141d49a18: sete dl
    rdx = t46;

    // 0x141d49a1b: mov rbx, rdx
    rbx = v4482;

    // 0x141d49a28: mov rsi, r11
    rsi = v4407;

    // 0x141d49a32: mov rcx, rsi
    rcx = v4497;

    // 0x141d49a39: mov rax, rsi
    rax = v4497;

    // 0x141d49a43: and ebx, edi
    rbx = t47;

    // 0x141d49a5a: mov rsi, r11
    rsi = v4407;

    // 0x141d49a64: mov rcx, rsi
    rcx = v4567;

    // 0x141d49a6b: mov rdi, rsi
    rdi = v4567;

    // 0x141d49a8c: mov r14, rcx
    r14 = v4616;

    // 0x141d49aa0: mov rdi, r11
    rdi = v4407;

    // 0x141d49aaa: mov rcx, rdi
    rcx = v4647;

    // 0x141d49ab1: mov rdx, rdi
    rdx = v4647;

    // 0x141d49acf: mov rdi, r11
    rdi = v4407;

    // 0x141d49ad2: mov r8, r11
    r8 = v4407;

    // 0x141d49ae3: mov rcx, rdi
    rcx = v4718;

    // 0x141d49aea: mov r11, rdi
    r11 = v4718;

    // 0x141d49b01: mov r15, rcx
    r15 = v4749;

    // 0x141d49b22: mov rsi, rcx
    rsi = v4789;

    // 0x141d49b2c: imul r10, rbx
    r10 = t48;

    // 0x141d49b30: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3053;

    // 0x141d49b36: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2798;

    // 0x141d49b49: sub rdx, r10
    rdx = t49;

    // 0x141d49b56: imul rdx, rcx
    rdx = v4828;

    // 0x141d49b5a: mov rcx, r15
    rcx = v4756;

    // 0x141d49b6d: mov r14, rcx
    r14 = v4873;

    // 0x141d49b7e: mov rdi, r8
    rdi = v4698;

    // 0x141d49b88: mov rcx, rdi
    rcx = v4904;

    // 0x141d49b8f: mov r11, rdi
    r11 = v4904;

    // 0x141d49ba3: add rdx, r10
    rdx = t50;

    // 0x141d49ba6: sub r11, rdx
    r11 = t51;

    // 0x141d49bb3: add r10, r11
    r10 = t52;

    // 0x141d49bba: add r10, rdx
    r10 = v4951;

    // 0x141d49bc7: mov rdi, r9
    rdi = v4480;

    // 0x141d49bca: xor rdi, rsi
    rdi = v4989;

    // 0x141d49bd1: mov rcx, rdi
    rcx = v5000;

    // 0x141d49bd8: mov rdx, rdi
    rdx = v5000;

    // 0x141d49bec: mov r15, r9
    r15 = v4480;

    // 0x141d49bef: xor r15, r11
    r15 = v5029;

    // 0x141d49bf6: mov rcx, r15
    rcx = v5040;

    // 0x141d49bfd: mov rax, r15
    rax = v5040;

    // 0x141d49c2f: mov rdi, r9
    rdi = v4480;

    // 0x141d49c32: xor rdi, rdx
    rdi = v5107;

    // 0x141d49c39: mov rcx, rdi
    rcx = v5118;

    // 0x141d49c40: mov r11, rdi
    r11 = v5118;

    // 0x141d49c63: mov r14, rbx
    r14 = v4817;

    // 0x141d49c66: mov r8, qword ptr [rbp - 0x20]
    r8 = v2847;

    // 0x141d49c77: sub rdi, r10
    rdi = t53;

    // 0x141d49c84: imul rdi, rdx
    rdi = v5189;

    // 0x141d49c98: mov r11, r9
    r11 = v4480;

    // 0x141d49ca2: xor r11, rsi
    r11 = v5223;

    // 0x141d49ca9: mov rcx, r11
    rcx = v5245;

    // 0x141d49cb0: mov r15, r11
    r15 = v5245;

    // 0x141d49cda: mov r8, rsi
    r8 = v5316;

    // 0x141d49ce7: mov r11, r9
    r11 = v4480;

    // 0x141d49cea: xor r11, rsi
    r11 = v5320;

    // 0x141d49cf1: mov rcx, r11
    rcx = v5331;

    // 0x141d49cf8: mov rbx, r11
    rbx = v5331;

    // 0x141d49d08: mov r9, r8
    r9 = v5362;

    // 0x141d49d23: mov rdx, rbx
    rdx = v5393;

    // 0x141d49d26: sub rdx, r10
    rdx = t54;

    // 0x141d49d29: sub rdx, rdi
    rdx = t55;

    // 0x141d49d3d: mov r8, r12
    r8 = v4461;

    // 0x141d49d40: xor r12, r11
    r12 = t56;

    // 0x141d49d43: imul r12, r11
    r12 = t57;

    // 0x141d49d47: mov rcx, r12
    rcx = v5451;

    // 0x141d49d4a: shr rcx, 0x3c
    rcx = t58;

    // 0x141d49d4e: mov rax, r12
    rax = v5451;

    // 0x141d49d51: shr rax, 0x20
    rax = t59;

    // 0x141d49d55: shr rax, cl
    rax = t60;

    // 0x141d49d62: add rsi, rdx
    rsi = t61;

    // 0x141d49d65: xor rax, r12
    rax = t62;

    // 0x141d49d68: imul rax, r11
    rax = t63;

    // 0x141d49d76: mov r12, r8
    r12 = v5442;

    // 0x141d49d79: xor r12, r11
    r12 = t64;

    // 0x141d49d7c: imul r12, r11
    r12 = t65;

    // 0x141d49d80: mov rcx, r12
    rcx = v5512;

    // 0x141d49d83: shr rcx, 0x3c
    rcx = t66;

    // 0x141d49d87: mov rdx, r12
    rdx = v5512;

    // 0x141d49d8a: shr rdx, 0x20
    rdx = t67;

    // 0x141d49d8e: shr rdx, cl
    rdx = t68;

    // 0x141d49d91: xor rdx, r12
    rdx = t69;

    // 0x141d49d94: imul rdx, r11
    rdx = t70;

    // 0x141d49d98: xor rdx, rax
    rdx = t71;

    // 0x141d49da5: mov r12, r8
    r12 = v5442;

    // 0x141d49da8: xor r12, r11
    r12 = t72;

    // 0x141d49dab: imul r12, r11
    r12 = t73;

    // 0x141d49daf: mov rcx, r12
    rcx = v5570;

    // 0x141d49db2: shr rcx, 0x3c
    rcx = t74;

    // 0x141d49db6: mov r13, r12
    r13 = v5570;

    // 0x141d49db9: shr r13, 0x20
    r13 = t75;

    // 0x141d49dbd: shr r13, cl
    r13 = t76;

    // 0x141d49dca: xor rcx, rdx
    rcx = t77;

    // 0x141d49dcd: xor r13, r12
    r13 = t78;

    // 0x141d49dd0: imul r13, r11
    r13 = t79;

    // 0x141d49dd4: xor r13, rax
    r13 = t80;

    // 0x141d49de1: xor r11, r13
    r11 = t81;

    // 0x141d49deb: mov r15, qword ptr [rbp - 0x18]
    r15 = v2826;

    // 0x141d49df2: lea r13, [rdi + rsi]
    r13 = v5210;

    // 0x141d49df6: add r13, r10
    r13 = t82;

    // 0x141d49e03: sub rdx, r13
    rdx = t83;

    // 0x141d49e12: or r11, rcx
    r11 = t84;

    // 0x141d49e1f: mov r11, qword ptr [rbp - 0x30]
    r11 = v2994;

    // 0x141d49e2b: sete r11b
    r11 = t85;

    // 0x141d49e39: mov r14, r8
    r14 = v5442;

    // 0x141d49e3c: mov rdi, r8
    rdi = v5442;

    // 0x141d49e3f: xor r14, r12
    r14 = t86;

    // 0x141d49e42: imul r14, r12
    r14 = t87;

    // 0x141d49e46: mov rcx, r14
    rcx = v5726;

    // 0x141d49e49: shr rcx, 0x3c
    rcx = t88;

    // 0x141d49e4d: mov rbx, r14
    rbx = v5726;

    // 0x141d49e50: shr rbx, 0x20
    rbx = t89;

    // 0x141d49e54: shr rbx, cl
    rbx = t90;

    // 0x141d49e61: mov r8, qword ptr [rbp - 0x50]
    r8 = v3219;

    // 0x141d49e65: mov r9, qword ptr [rbp - 0x48]
    r9 = v3969;

    // 0x141d49e70: xor rbx, r14
    rbx = t91;

    // 0x141d49e73: imul rbx, r12
    rbx = t92;

    // 0x141d49e77: xor rbx, rax
    rbx = t93;

    // 0x141d49e8d: sete r8b
    r8 = t94;

    // 0x141d49ea9: mov rbx, rdi
    rbx = v5717;

    // 0x141d49eac: xor rbx, r11
    rbx = t95;

    // 0x141d49eaf: imul rbx, r11
    rbx = t96;

    // 0x141d49eb3: mov rcx, rbx
    rcx = v5842;

    // 0x141d49eb6: shr rcx, 0x3c
    rcx = t97;

    // 0x141d49eba: mov r14, rbx
    r14 = v5842;

    // 0x141d49ebd: shr r14, 0x20
    r14 = t98;

    // 0x141d49ec1: shr r14, cl
    r14 = t99;

    // 0x141d49ec4: xor r14, rbx
    r14 = t100;

    // 0x141d49ec7: imul r14, r11
    r14 = t101;

    // 0x141d49ecb: xor r14, rax
    r14 = t102;

    // 0x141d49ece: sub r14, r10
    r14 = t103;

    // 0x141d49ed1: sub r14, qword ptr [rbp - 0xb8]
    r14 = t104;

    // 0x141d49ed8: sub r14, rsi
    r14 = v5897;

    // 0x141d49edb: sub r14, rdx
    r14 = v5905;

    // 0x141d49ee8: add rax, r14
    rax = t105;

    // 0x141d49eeb: add r13, qword ptr [rbp - 0xa8]
    r13 = t106;

    // 0x141d49ef2: add r13, rdx
    r13 = v5931;

    // 0x141d49eff: add rcx, r13
    rcx = t107;

    // 0x141d49f06: mov r9, r8
    r9 = v5813;

    // 0x141d49f09: add rcx, rax
    rcx = v5949;

    // 0x141d49f1a: mov r13, qword ptr [rbp - 0x98]
    r13 = v2798;

    // 0x141d49f31: mov r8, qword ptr [rbp - 0x60]
    r8 = v3996;

    // 0x141d49f35: mov r10, qword ptr [rbp - 0x68]
    r10 = v4381;

    // 0x141d49f39: sub r10, r8
    r10 = t108;

    // 0x141d49f3c: mov r14, qword ptr [rbp - 0x28]
    r14 = v4527;

    // 0x141d49f40: mov rsi, r14
    rsi = v6015;

    // 0x141d49f43: imul rsi, r10
    rsi = t109;

    // 0x141d49f47: add r8, rsi
    r8 = t110;

    // 0x141d49f4a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4873;

    // 0x141d49f4e: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4836;

    // 0x141d49f55: xor rax, rdi
    rax = t111;

    // 0x141d49f58: sub rax, r8
    rax = t112;

    // 0x141d49f5b: imul rax, rcx
    rax = v6047;

    // 0x141d49f5f: mov r11, rcx
    r11 = v6033;

    // 0x141d49f6f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4480;

    // 0x141d49f79: add rsi, rax
    rsi = t113;

    // 0x141d49f7c: sub r10, rsi
    r10 = t114;

    // 0x141d49f7f: sub rdx, r8
    rdx = t115;

    // 0x141d49f82: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4435;

    // 0x141d49f86: sub rsi, r8
    rsi = t116;

    // 0x141d49f89: lea rcx, [r8 + rax]
    rcx = t117;

    // 0x141d49f8d: sub rdx, rax
    rdx = t118;

    // 0x141d49f90: sub rsi, rax
    rsi = t119;

    // 0x141d49f93: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5197;

    // 0x141d49f9a: imul rdx, r12
    rdx = v6134;

    // 0x141d49f9e: add rcx, rdx
    rcx = t120;

    // 0x141d49fa1: mov r8, r10
    r8 = v6106;

    // 0x141d49fa4: sub r8, rdx
    r8 = t121;

    // 0x141d49fa7: sub rsi, rdx
    rsi = t122;

    // 0x141d49faa: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5362;

    // 0x141d49fb1: mov rax, rbx
    rax = v6182;

    // 0x141d49fb8: add rcx, rax
    rcx = v6156;

    // 0x141d49fbb: sub rsi, rax
    rsi = v6174;

    // 0x141d49fbe: sub r8, rax
    r8 = v6166;

    // 0x141d49fc1: mov r15, qword ptr [rbp - 0x20]
    r15 = v5670;

    // 0x141d49fc9: add rcx, rsi
    rcx = v6190;

    // 0x141d49fcc: sub r8, rsi
    r8 = v6206;

    // 0x141d49fd7: add r8, rcx
    r8 = v6220;

    // 0x141d49fe7: mov r8, qword ptr [rbp - 0x10]
    r8 = v4448;

    // 0x141d49feb: shl r8, cl
    r8 = t123;

    // 0x141d49fee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4394;

    // 0x141d49ff2: sub rcx, r8
    rcx = t124;

    // 0x141d49ff9: imul rcx, r14
    rcx = t125;

    // 0x141d4a00a: sub rdx, r8
    rdx = t126;

    // 0x141d4a00d: sub rdx, rcx
    rdx = t127;

    // 0x141d4a01a: add rax, rdx
    rax = t128;

    // 0x141d4a01d: imul rax, r11
    rax = v6348;

    // 0x141d4a021: add rax, rcx
    rax = t129;

    // 0x141d4a02e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5717;

    // 0x141d4a035: and rcx, r14
    rcx = t130;

    // 0x141d4a038: add rcx, rcx
    rcx = t131;

    // 0x141d4a045: lea r10, [r14 + rdx]
    r10 = t132;

    // 0x141d4a049: mov rsi, r10
    rsi = v6389;

    // 0x141d4a04c: sub r10, rcx
    r10 = t133;

    // 0x141d4a059: and rsi, r11
    rsi = t134;

    // 0x141d4a05c: mov rdi, r14
    rdi = v6370;

    // 0x141d4a05f: shr rdi, 0x24
    rdi = t135;

    // 0x141d4a063: shr r14, 0x23
    r14 = t136;

    // 0x141d4a067: and r14d, 0x80b61f
    r14 = t137;

    // 0x141d4a071: adc edi, 0
    rdi = t138;

    // 0x141d4a074: and r10, r11
    r10 = t139;

    // 0x141d4a07a: sbb edi, r14d
    rdi = t140;

    // 0x141d4a07d: add edi, 0x8405b0f
    rdi = t141;

    // 0x141d4a083: shl rdi, 0x24
    rdi = t142;

    // 0x141d4a087: mov rcx, r8
    rcx = v6289;

    // 0x141d4a08e: sub r10, r8
    r10 = t143;

    // 0x141d4a091: add r10, rdi
    r10 = t144;

    // 0x141d4a098: mov rdx, r10
    rdx = v6512;

    // 0x141d4a09b: sub rdx, rax
    rdx = t145;

    // 0x141d4a09e: mov r8, qword ptr [rbp - 0x38]
    r8 = v6298;

    // 0x141d4a0a2: sub r8, rax
    r8 = t146;

    // 0x141d4a0a5: add rax, rcx
    rax = t147;

    // 0x141d4a0a8: mov rcx, r12
    rcx = v6150;

    // 0x141d4a0ab: imul rdx, r12
    rdx = v6533;

    // 0x141d4a0af: add rax, rdx
    rax = t148;

    // 0x141d4a0b2: sub r8, rdx
    r8 = t149;

    // 0x141d4a0b5: mov r10, r9
    r10 = v5961;

    // 0x141d4a0b8: or r10, r15
    r10 = v6214;

    // 0x141d4a0bb: or r10, rbx
    r10 = v6182;

    // 0x141d4a0c6: add r8, rax
    r8 = v6565;

    // 0x141d4a104: mov r9, qword ptr [rbp - 0x90]
    r9 = v4480;

    // 0x141d4a10b: mov rbx, r9
    rbx = v6666;

    // 0x141d4a10e: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4409;

    // 0x141d4a115: or rbx, r15
    rbx = v6670;

    // 0x141d4a118: lea rdi, [r9 + r15]
    rdi = v6670;

    // 0x141d4a11c: mov r14, rdi
    r14 = v6679;

    // 0x141d4a125: mov rax, qword ptr [rbp - 0xf8]
    rax = v4422;

    // 0x141d4a12c: sub rsi, rax
    rsi = t150;

    // 0x141d4a12f: imul rsi, qword ptr [rbp - 0x48]
    rsi = v6700;

    // 0x141d4a134: mov rbx, r9
    rbx = v6666;

    // 0x141d4a13a: and r14, r11
    r14 = t151;

    // 0x141d4a141: shr r15, 0x24
    r15 = t152;

    // 0x141d4a148: or r12d, r15d
    r12 = t153;

    // 0x141d4a14e: adc r9d, r15d
    r9 = t154;

    // 0x141d4a157: sbb r9d, r12d
    r9 = t155;

    // 0x141d4a15a: shl r9, 0x24
    r9 = t156;

    // 0x141d4a15e: sub rdi, rax
    rdi = t157;

    // 0x141d4a161: sub rdi, rsi
    rdi = t158;

    // 0x141d4a164: add rdi, r9
    rdi = t159;

    // 0x141d4a167: imul rdi, rcx
    rdi = v6816;

    // 0x141d4a16b: mov r12, rcx
    r12 = v6559;

    // 0x141d4a16e: add rdi, rsi
    rdi = t160;

    // 0x141d4a171: add rax, rdi
    rax = t161;

    // 0x141d4a174: neg rdi
    rdi = t162;

    // 0x141d4a17b: add rdi, rax
    rdi = v6838;

    // 0x141d4a17e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4789;

    // 0x141d4a18c: mov r9, qword ptr [rbp - 0x80]
    r9 = v3337;

    // 0x141d4a190: mov rsi, r9
    rsi = v6875;

    // 0x141d4a193: mov al, byte ptr [rbp - 1]
    rax = t163;

    // 0x141d4a19c: mov r11, r13
    r11 = v5984;

    // 0x141d4a1a8: mov r14b, byte ptr [rbp - 2]
    r14 = t164;

    // 0x141d4a1b6: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x141d4a1ba: mov rax, qword ptr [rbp - 0x18]
    rax = v5963;

    // 0x141d4a1c1: mov rax, qword ptr [rbp - 0x68]
    rax = v6251;

    // 0x141d4a1d4: setne dil
    rdi = t165;

    // 0x141d4a1e2: mov r15, qword ptr [rbp - 0x28]
    r15 = v4527;

    // 0x141d4a1e6: imul rbx, r15
    rbx = t166;

    // 0x141d4a1f4: add r9, rbx
    r9 = t167;

    // 0x141d4a1f7: imul r9, qword ptr [rbp - 0xa0]
    r9 = v6986;

    // 0x141d4a1ff: sub rbx, r9
    rbx = t168;

    // 0x141d4a20c: add r13, rbx
    r13 = t169;

    // 0x141d4a214: or dil, r14b
    rdi = t165;

    // 0x141d4a217: and dil, cl
    rdi = t170;

    // 0x141d4a21a: mov r8, qword ptr [rbp - 0x10]
    r8 = v4448;

    // 0x141d4a21e: sub r8, qword ptr [rbp - 0x40]
    r8 = t171;

    // 0x141d4a226: mov rax, qword ptr [rbp - 0x100]
    rax = v4407;

    // 0x141d4a22d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4463;

    // 0x141d4a231: sub rcx, rax
    rcx = t172;

    // 0x141d4a238: mov r14, r15
    r14 = v6978;

    // 0x141d4a23b: imul r14, rcx
    r14 = t173;

    // 0x141d4a23f: add rax, r14
    rax = t174;

    // 0x141d4a250: sub rdx, rax
    rdx = t175;

    // 0x141d4a253: mov r10, qword ptr [rbp - 0x48]
    r10 = v6033;

    // 0x141d4a257: imul rdx, r10
    rdx = v7116;

    // 0x141d4a25b: or r10, r15
    r10 = t176;

    // 0x141d4a25e: imul r10, r8
    r10 = t177;

    // 0x141d4a262: mov r11, qword ptr [rbp - 0x60]
    r11 = v6512;

    // 0x141d4a266: sub r11, r10
    r11 = t178;

    // 0x141d4a269: imul r11, r12
    r11 = v7143;

    // 0x141d4a26d: mov r8, qword ptr [rbp - 0x30]
    r8 = v5698;

    // 0x141d4a271: sub r8, rax
    r8 = t179;

    // 0x141d4a274: sub r8, rdx
    r8 = t180;

    // 0x141d4a277: imul r8, r12
    r8 = v7165;

    // 0x141d4a27f: sub rbx, r13
    rbx = v6998;

    // 0x141d4a28c: add r8, rbx
    r8 = t181;

    // 0x141d4a28f: imul r8, r12
    r8 = v7198;

    // 0x141d4a29a: mov r15, qword ptr [rbp - 0x88]
    r15 = v5362;

    // 0x141d4a2a1: or rdi, r15
    rdi = v7217;

    // 0x141d4a2a4: mov r12, qword ptr [rbp - 0x80]
    r12 = v6889;

    // 0x141d4a2a8: imul rdi, r12
    rdi = v7228;

    // 0x141d4a2b2: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3901;

    // 0x141d4a2b9: sub rdi, rsi
    rdi = v7250;

    // 0x141d4a2c1: add rsi, rdi
    rsi = v7260;

    // 0x141d4a2c4: sub r12, rdi
    r12 = v7242;

    // 0x141d4a2cc: add r12, rsi
    r12 = v7264;

    // 0x141d4a2cf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x141d4a2da: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6289;

    // 0x141d4a2de: add rdi, r10
    rdi = t182;

    // 0x141d4a2e1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7036;

    // 0x141d4a2e5: sub rsi, r10
    rsi = t183;

    // 0x141d4a2e8: add rdi, r11
    rdi = t184;

    // 0x141d4a2eb: sub rsi, r11
    rsi = t185;

    // 0x141d4a2ee: mov r10, qword ptr [rbp - 0x38]
    r10 = v6590;

    // 0x141d4a2f6: add rsi, rdi
    rsi = v7325;

    // 0x141d4a2f9: mov r12, rcx
    r12 = v7292;

    // 0x141d4a303: add rax, rdx
    rax = t186;

    // 0x141d4a306: add rdx, r14
    rdx = t187;

    // 0x141d4a309: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7059;

    // 0x141d4a30d: sub rsi, rdx
    rsi = t188;

    // 0x141d4a310: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7173;

    // 0x141d4a314: add rax, rcx
    rax = t189;

    // 0x141d4a317: sub rsi, rcx
    rsi = t190;

    // 0x141d4a31e: add rsi, rax
    rsi = v7396;

    // 0x141d4a329: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4243;

    // 0x141d4a330: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5393;

    // 0x141d4a337: sub rsi, rdx
    rsi = t191;

    // 0x141d4a344: add rax, rsi
    rax = t192;

    // 0x141d4a347: add rdx, qword ptr [rbp - 0xa8]
    rdx = t193;

    // 0x141d4a34e: mov rsi, rdx
    rsi = v7457;

    // 0x141d4a35b: add rdx, rsi
    rdx = t194;

    // 0x141d4a362: add rdx, rax
    rdx = v7469;

    // 0x141d4a377: mov rax, qword ptr [rbp - 0x28]
    rax = v4527;

    // 0x141d4a37b: imul rax, rdx
    rax = t195;

    // 0x141d4a37f: sub rbx, r8
    rbx = t196;

    // 0x141d4a382: add rdx, rbx
    rdx = t197;

    // 0x141d4a389: sub rbx, rdx
    rbx = v7508;

    // 0x141d4a396: add rsi, rbx
    rsi = t198;

    // 0x141d4a39e: sub rbx, rsi
    rbx = v7528;

    // 0x141d4a3ab: add rdi, rbx
    rdi = t199;

    // 0x141d4a3b3: add rax, qword ptr [rbp - 0xb0]
    rax = t200;

    // 0x141d4a3ba: add rax, r9
    rax = t201;

    // 0x141d4a3bd: add rax, r13
    rax = v7580;

    // 0x141d4a3c0: add rax, r8
    rax = t202;

    // 0x141d4a3c3: add rax, rdx
    rax = v7596;

    // 0x141d4a3c6: add rax, rsi
    rax = v7604;

    // 0x141d4a3c9: add rax, rdi
    rax = v7612;

    // 0x141d4a3d6: add rcx, rax
    rcx = t203;

    // 0x141d4a3d9: add rcx, qword ptr [rbp - 0x18]
    rcx = t204;

    // 0x141d4a3e4: pop rbp
    rbp = v2057;

    // 0x140413a05: mov rsp, r12
    rsp = v7355;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6939;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6612;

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
    r9 = v6858;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7284;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7347;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7416;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7678;

    // 0x14014ff7b: mov rax, rcx
    rax = v7672;

    // 0x14014ff88: mov r10, rsi
    r10 = v7806;

    // 0x14014ff8b: imul r10, r8
    r10 = t205;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7814;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t206;

    // 0x14014ff96: mov rcx, r10
    rcx = v7814;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t207;

    // 0x14014ff9d: shr rbx, cl
    rbx = t208;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7728;

    // 0x14014ffa3: xor rbx, r10
    rbx = t209;

    // 0x14014ffa6: imul rbx, r8
    rbx = t210;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t211;

    // 0x14014ffad: shl rax, 0x30
    rax = t212;

    // 0x14014ffb1: or rax, r9
    rax = t213;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t214;

    // 0x14014ffc9: neg rcx
    rcx = t215;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t216;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t217;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t218;

    // 0x14014fff8: imul rdx, rbx
    rdx = t219;

    // 0x140150003: sub r9, rdx
    r9 = t220;

    // 0x140150006: mov rdx, rax
    rdx = v7870;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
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
    *(uint8_t*)0x7fff001fee77 = t228;
    *(uint8_t*)0x7fff001fee76 = t229;
    *(uint8_t*)0x7fff001fee75 = t230;
    *(uint8_t*)0x7fff001fee74 = t231;
    *(uint8_t*)0x7fff001fee73 = t232;
    *(uint8_t*)0x7fff001fee72 = t233;
    *(uint8_t*)0x7fff001fee71 = t234;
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
    *(uint8_t*)0x7fff001fee97 = t235;
    *(uint8_t*)0x7fff001fee96 = t236;
    *(uint8_t*)0x7fff001fee95 = t237;
    *(uint8_t*)0x7fff001fee94 = t238;
    *(uint8_t*)0x7fff001fee93 = t239;
    *(uint8_t*)0x7fff001fee92 = t240;
    *(uint8_t*)0x7fff001fee91 = t241;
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
    *(uint8_t*)0x7fff001feecf = t242;
    *(uint8_t*)0x7fff001feece = t243;
    *(uint8_t*)0x7fff001feecd = t244;
    *(uint8_t*)0x7fff001feecc = t245;
    *(uint8_t*)0x7fff001feecb = t246;
    *(uint8_t*)0x7fff001feeca = t247;
    *(uint8_t*)0x7fff001feec9 = t248;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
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
    *(uint8_t*)0x7fff001fef2f = t256;
    *(uint8_t*)0x7fff001fef2e = t257;
    *(uint8_t*)0x7fff001fef2d = t258;
    *(uint8_t*)0x7fff001fef2c = t259;
    *(uint8_t*)0x7fff001fef2b = t260;
    *(uint8_t*)0x7fff001fef2a = t261;
    *(uint8_t*)0x7fff001fef29 = t262;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t263;
    *(uint8_t*)0x7fff001fef3e = t264;
    *(uint8_t*)0x7fff001fef3d = t265;
    *(uint8_t*)0x7fff001fef3c = t266;
    *(uint8_t*)0x7fff001fef3b = t267;
    *(uint8_t*)0x7fff001fef3a = t268;
    *(uint8_t*)0x7fff001fef39 = t269;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t270;
    *(uint8_t*)0x7fff001fef46 = t271;
    *(uint8_t*)0x7fff001fef45 = t272;
    *(uint8_t*)0x7fff001fef44 = t273;
    *(uint8_t*)0x7fff001fef43 = t274;
    *(uint8_t*)0x7fff001fef42 = t275;
    *(uint8_t*)0x7fff001fef41 = t276;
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
    *(uint8_t*)0x7fff001fef67 = t277;
    *(uint8_t*)0x7fff001fef66 = t278;
    *(uint8_t*)0x7fff001fef65 = t279;
    *(uint8_t*)0x7fff001fef64 = t280;
    *(uint8_t*)0x7fff001fef63 = t281;
    *(uint8_t*)0x7fff001fef62 = t282;
    *(uint8_t*)0x7fff001fef61 = t283;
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
    *(uint8_t*)0x7fff001fef97 = t284;
    *(uint8_t*)0x7fff001fef96 = t285;
    *(uint8_t*)0x7fff001fef95 = t286;
    *(uint8_t*)0x7fff001fef94 = t287;
    *(uint8_t*)0x7fff001fef93 = t288;
    *(uint8_t*)0x7fff001fef92 = t289;
    *(uint8_t*)0x7fff001fef91 = t290;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t291;
    *(uint8_t*)0x7fff001fef9e = t292;
    *(uint8_t*)0x7fff001fef9d = t293;
    *(uint8_t*)0x7fff001fef9c = t294;
    *(uint8_t*)0x7fff001fef9b = t295;
    *(uint8_t*)0x7fff001fef9a = t296;
    *(uint8_t*)0x7fff001fef99 = t297;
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
    *(uint8_t*)0x7fff001fefb7 = t298;
    *(uint8_t*)0x7fff001fefb6 = t299;
    *(uint8_t*)0x7fff001fefb5 = t300;
    *(uint8_t*)0x7fff001fefb4 = t301;
    *(uint8_t*)0x7fff001fefb3 = t302;
    *(uint8_t*)0x7fff001fefb2 = t303;
    *(uint8_t*)0x7fff001fefb1 = t304;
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

    // 0x1403eef48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142728ac8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142728ae2: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x141d494d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d49504: cmp r8, rax
    *(bytes<0>*)<sym> = 0xea4fece8787e13ee;

    // 0x141d49516: cmp r8, rax
    *(bytes<0>*)<sym> = 0x50dea5002d435832;

    // 0x141d49529: cmp r8, rax
    *(bytes<0>*)<sym> = 0x50dea5002d435831;

    // 0x141d49534: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x141d4955f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2796;

    // 0x141d49569: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2936;

    // 0x141d49594: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2994;

    // 0x141d495af: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8fb89f2fff1faba1;

    // 0x141d495b2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141d495c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8fb89f2fff1faba2;

    // 0x141d495ec: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3053;

    // 0x141d49617: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2847;

    // 0x141d49643: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3186;

    // 0x141d49657: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3219;

    // 0x141d49675: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xcf;
    *(uint8_t*)0x7fff001fed9e = 0xf3;
    *(uint8_t*)0x7fff001fed9d = 0x61;
    *(uint8_t*)0x7fff001fed9c = 0x49;
    *(uint8_t*)0x7fff001fed9b = 0x3c;
    *(uint8_t*)0x7fff001fed9a = 0x92;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2798;

    // 0x141d496a3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141d496cd: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v3337;

    // 0x141d49708: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3425;

    // 0x141d4974b: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d49786: cmp r13, rsi
    *(bytes<0>*)<sym> = v3403;

    // 0x141d4978d: cmp r8, rsi
    *(bytes<0>*)<sym> = v3449;

    // 0x141d497b3: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x141d497e3: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d497f1: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d497fc: cmp esi, eax
    *(bytes<0>*)<sym> = 0x73ee7ac;

    // 0x141d4981d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x73;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0x7a;
    *(uint8_t*)0x7fff001fed1b = 0xc7;
    *(uint8_t*)0x7fff001fed1a = 0xc8;
    *(uint8_t*)0x7fff001fed19 = 0xba;
    *(uint64_t*)0x7fff001fed18 = v3901;

    // 0x141d49857: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3969;

    // 0x141d49900: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t305;
    *(uint8_t*)0x7fff001fedd6 = t306;
    *(uint8_t*)0x7fff001fedd5 = t307;
    *(uint8_t*)0x7fff001fedd4 = t308;
    *(uint8_t*)0x7fff001fedd3 = t309;
    *(uint8_t*)0x7fff001fedd2 = t310;
    *(uint8_t*)0x7fff001fedd1 = t311;
    *(uint64_t*)0x7fff001fedd0 = v3996;

    // 0x141d49943: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t312;
    *(uint8_t*)0x7fff001fed2e = t313;
    *(uint8_t*)0x7fff001fed2d = t314;
    *(uint8_t*)0x7fff001fed2c = t315;
    *(uint8_t*)0x7fff001fed2b = t316;
    *(uint8_t*)0x7fff001fed2a = t317;
    *(uint8_t*)0x7fff001fed29 = t318;
    *(uint64_t*)0x7fff001fed28 = v4243;

    // 0x141d4999b: cmp r8, rax
    *(bytes<0>*)<sym> = t319;

    // 0x141d499a4: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x9f;

    // 0x141d499aa: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xd2;
    *(uint8_t*)0x7fff001fed8e = 0x34;
    *(uint8_t*)0x7fff001fed8d = 0x73;
    *(uint8_t*)0x7fff001fed8c = 0x91;
    *(uint8_t*)0x7fff001fed8b = 0xa0;
    *(uint8_t*)0x7fff001fed8a = 0x6c;
    *(uint8_t*)0x7fff001fed89 = 0x83;
    *(uint64_t*)0x7fff001fed88 = v4368;

    // 0x141d499b5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t320;
    *(uint8_t*)0x7fff001fedce = t321;
    *(uint8_t*)0x7fff001fedcd = t322;
    *(uint8_t*)0x7fff001fedcc = t323;
    *(uint8_t*)0x7fff001fedcb = t324;
    *(uint8_t*)0x7fff001fedca = t325;
    *(uint8_t*)0x7fff001fedc9 = t326;
    *(uint64_t*)0x7fff001fedc8 = v4381;

    // 0x141d499bd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t327;
    *(uint8_t*)0x7fff001fedfe = t328;
    *(uint8_t*)0x7fff001fedfd = t329;
    *(uint8_t*)0x7fff001fedfc = t330;
    *(uint8_t*)0x7fff001fedfb = t331;
    *(uint8_t*)0x7fff001fedfa = t332;
    *(uint8_t*)0x7fff001fedf9 = t333;
    *(uint64_t*)0x7fff001fedf8 = v4394;

    // 0x141d499c9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t334;
    *(uint8_t*)0x7fff001fed46 = t335;
    *(uint8_t*)0x7fff001fed45 = t336;
    *(uint8_t*)0x7fff001fed44 = t337;
    *(uint8_t*)0x7fff001fed43 = t338;
    *(uint8_t*)0x7fff001fed42 = t339;
    *(uint8_t*)0x7fff001fed41 = t340;
    *(uint64_t*)0x7fff001fed40 = v4409;

    // 0x141d499d7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t341;
    *(uint8_t*)0x7fff001fed3e = t342;
    *(uint8_t*)0x7fff001fed3d = t343;
    *(uint8_t*)0x7fff001fed3c = t344;
    *(uint8_t*)0x7fff001fed3b = t345;
    *(uint8_t*)0x7fff001fed3a = t346;
    *(uint8_t*)0x7fff001fed39 = t347;
    *(uint64_t*)0x7fff001fed38 = v4422;

    // 0x141d499e5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t348;
    *(uint8_t*)0x7fff001fedf6 = t349;
    *(uint8_t*)0x7fff001fedf5 = t350;
    *(uint8_t*)0x7fff001fedf4 = t351;
    *(uint8_t*)0x7fff001fedf3 = t352;
    *(uint8_t*)0x7fff001fedf2 = t353;
    *(uint8_t*)0x7fff001fedf1 = t354;
    *(uint64_t*)0x7fff001fedf0 = v4435;

    // 0x141d499f0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
    *(uint64_t*)0x7fff001fee20 = v4448;

    // 0x141d49a02: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t362;
    *(uint8_t*)0x7fff001fedbe = t363;
    *(uint8_t*)0x7fff001fedbd = t364;
    *(uint8_t*)0x7fff001fedbc = t365;
    *(uint8_t*)0x7fff001fedbb = t366;
    *(uint8_t*)0x7fff001fedba = t367;
    *(uint8_t*)0x7fff001fedb9 = t368;
    *(uint64_t*)0x7fff001fedb8 = v4463;

    // 0x141d49a43: and ebx, edi
    *(bytes<0>*)<sym> = t369;

    // 0x141d49a45: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t370;
    *(uint8_t*)0x7fff001fee0e = t371;
    *(uint8_t*)0x7fff001fee0d = t372;
    *(uint8_t*)0x7fff001fee0c = t373;
    *(uint8_t*)0x7fff001fee0b = t374;
    *(uint8_t*)0x7fff001fee0a = t375;
    *(uint8_t*)0x7fff001fee09 = t376;
    *(uint64_t*)0x7fff001fee08 = v4527;

    // 0x141d49a8f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xcf;
    *(uint8_t*)0x7fff001fed5e = 0xb5;
    *(uint8_t*)0x7fff001fed5d = 0xf4;
    *(uint8_t*)0x7fff001fed5c = 0x7b;
    *(uint8_t*)0x7fff001fed5b = 0x37;
    *(uint8_t*)0x7fff001fed5a = 0x96;
    *(uint8_t*)0x7fff001fed59 = 0xc3;
    *(uint64_t*)0x7fff001fed58 = v4616;

    // 0x141d49ad5: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v4407;

    // 0x141d49b04: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xcb;
    *(uint8_t*)0x7fff001fed56 = 0xc7;
    *(uint8_t*)0x7fff001fed55 = 0xba;
    *(uint8_t*)0x7fff001fed54 = 0x49;
    *(uint8_t*)0x7fff001fed53 = 0xd4;
    *(uint8_t*)0x7fff001fed52 = 0x9e;
    *(uint8_t*)0x7fff001fed51 = 0xe2;
    *(uint64_t*)0x7fff001fed50 = v4749;

    // 0x141d49b25: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xde;
    *(uint8_t*)0x7fff001fed66 = 0xc7;
    *(uint8_t*)0x7fff001fed65 = 0xce;
    *(uint8_t*)0x7fff001fed64 = 0xa6;
    *(uint8_t*)0x7fff001fed63 = 0xfb;
    *(uint8_t*)0x7fff001fed62 = 0xa9;
    *(uint8_t*)0x7fff001fed61 = 0x27;
    *(uint64_t*)0x7fff001fed60 = v4789;

    // 0x141d49b4f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4836;

    // 0x141d49b70: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4873;

    // 0x141d49c7d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5197;

    // 0x141d49c9b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4480;

    // 0x141d49cd3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x448bfe790312de0b;

    // 0x141d49d0b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5362;

    // 0x141d49d1c: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x9a;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x4b;
    *(uint8_t*)0x7fff001fed4c = 0xab;
    *(uint8_t*)0x7fff001fed4b = 0xd1;
    *(uint8_t*)0x7fff001fed4a = 0x60;
    *(uint8_t*)0x7fff001fed49 = 0xf7;
    *(uint64_t*)0x7fff001fed48 = v5393;

    // 0x141d49d2c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t377;
    *(uint8_t*)0x7fff001fed7e = t378;
    *(uint8_t*)0x7fff001fed7d = t379;
    *(uint8_t*)0x7fff001fed7c = t380;
    *(uint8_t*)0x7fff001fed7b = t381;
    *(uint8_t*)0x7fff001fed7a = t382;
    *(uint8_t*)0x7fff001fed79 = t383;
    *(uint64_t*)0x7fff001fed78 = v5210;

    // 0x141d49e0a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5670;

    // 0x141d49e27: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5698;

    // 0x141d49e69: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5759;

    // 0x141d49e84: cmp rbx, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x141d49ea2: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t385;
    *(uint8_t*)0x7fff001fed76 = t386;
    *(uint8_t*)0x7fff001fed75 = t387;
    *(uint8_t*)0x7fff001fed74 = t388;
    *(uint8_t*)0x7fff001fed73 = t389;
    *(uint8_t*)0x7fff001fed72 = t390;
    *(uint8_t*)0x7fff001fed71 = t391;
    *(uint64_t*)0x7fff001fed70 = v5717;

    // 0x141d49f0c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t392;
    *(uint8_t*)0x7fff001fee1e = t393;
    *(uint8_t*)0x7fff001fee1d = t394;
    *(uint8_t*)0x7fff001fee1c = t395;
    *(uint8_t*)0x7fff001fee1b = t396;
    *(uint8_t*)0x7fff001fee1a = t397;
    *(uint8_t*)0x7fff001fee19 = t398;
    *(uint64_t*)0x7fff001fee18 = v5963;

    // 0x141d49f62: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6033;

    // 0x141d49fd3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5961;

    // 0x141d49fda: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t399;
    *(uint8_t*)0x7fff001fedce = t400;
    *(uint8_t*)0x7fff001fedcd = t401;
    *(uint8_t*)0x7fff001fedcc = t402;
    *(uint8_t*)0x7fff001fedcb = t403;
    *(uint8_t*)0x7fff001fedca = t404;
    *(uint8_t*)0x7fff001fedc9 = t405;
    *(uint64_t*)0x7fff001fedc8 = v6251;

    // 0x141d49ff5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t406;
    *(uint8_t*)0x7fff001fedfe = t407;
    *(uint8_t*)0x7fff001fedfd = t408;
    *(uint8_t*)0x7fff001fedfc = t409;
    *(uint8_t*)0x7fff001fedfb = t410;
    *(uint8_t*)0x7fff001fedfa = t411;
    *(uint8_t*)0x7fff001fedf9 = t412;
    *(uint64_t*)0x7fff001fedf8 = v6298;

    // 0x141d4a067: and r14d, 0x80b61f
    *(bytes<0>*)<sym> = t413;

    // 0x141d4a06e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t414;

    // 0x141d4a071: adc edi, 0
    *(bytes<0>*)<sym> = t415;

    // 0x141d4a077: cmp rsi, r10
    *(bytes<0>*)<sym> = t416;

    // 0x141d4a07a: sbb edi, r14d
    *(bytes<0>*)<sym> = t417;

    // 0x141d4a07d: add edi, 0x8405b0f
    *(bytes<0>*)<sym> = t418;

    // 0x141d4a08a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t419;
    *(uint8_t*)0x7fff001fedf6 = t420;
    *(uint8_t*)0x7fff001fedf5 = t421;
    *(uint8_t*)0x7fff001fedf4 = t422;
    *(uint8_t*)0x7fff001fedf3 = t423;
    *(uint8_t*)0x7fff001fedf2 = t424;
    *(uint8_t*)0x7fff001fedf1 = t425;
    *(uint64_t*)0x7fff001fedf0 = v6289;

    // 0x141d4a094: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t426;
    *(uint8_t*)0x7fff001fedd6 = t427;
    *(uint8_t*)0x7fff001fedd5 = t428;
    *(uint8_t*)0x7fff001fedd4 = t429;
    *(uint8_t*)0x7fff001fedd3 = t430;
    *(uint8_t*)0x7fff001fedd2 = t431;
    *(uint8_t*)0x7fff001fedd1 = t432;
    *(uint64_t*)0x7fff001fedd0 = v6512;

    // 0x141d4a0c2: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6590;

    // 0x141d4a148: or r12d, r15d
    *(bytes<0>*)<sym> = t433;

    // 0x141d4a14b: cmp r14, rbx
    *(bytes<0>*)<sym> = v6721;

    // 0x141d4a14e: adc r9d, r15d
    *(bytes<0>*)<sym> = t434;

    // 0x141d4a154: cmp r14, rdi
    *(bytes<0>*)<sym> = v6721;

    // 0x141d4a157: sbb r9d, r12d
    *(bytes<0>*)<sym> = t435;

    // 0x141d4a1a4: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v6889;

    // 0x141d4a1be: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t436;
    *(uint8_t*)0x7fff001fee46 = t437;
    *(uint8_t*)0x7fff001fee45 = t438;
    *(uint8_t*)0x7fff001fee44 = t439;
    *(uint8_t*)0x7fff001fee43 = t440;
    *(uint8_t*)0x7fff001fee42 = t441;
    *(uint8_t*)0x7fff001fee41 = t442;
    *(uint64_t*)0x7fff001fee40 = v6926;

    // 0x141d4a1c5: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v6939;

    // 0x141d4a1c9: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t450;
    *(uint8_t*)0x7fff001fee76 = t451;
    *(uint8_t*)0x7fff001fee75 = t452;
    *(uint8_t*)0x7fff001fee74 = t453;
    *(uint8_t*)0x7fff001fee73 = t454;
    *(uint8_t*)0x7fff001fee72 = t455;
    *(uint8_t*)0x7fff001fee71 = t456;
    *(uint64_t*)0x7fff001fee70 = v6612;

    // 0x141d4a1cd: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t457;
    *(uint8_t*)0x7fff001fef2e = t458;
    *(uint8_t*)0x7fff001fef2d = t459;
    *(uint8_t*)0x7fff001fef2c = t460;
    *(uint8_t*)0x7fff001fef2b = t461;
    *(uint8_t*)0x7fff001fef2a = t462;
    *(uint8_t*)0x7fff001fef29 = t463;
    *(uint64_t*)0x7fff001fef28 = v6858;

    // 0x141d4a222: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t464;
    *(uint8_t*)0x7fff001fee26 = t465;
    *(uint8_t*)0x7fff001fee25 = t466;
    *(uint8_t*)0x7fff001fee24 = t467;
    *(uint8_t*)0x7fff001fee23 = t468;
    *(uint8_t*)0x7fff001fee22 = t469;
    *(uint8_t*)0x7fff001fee21 = t470;
    *(uint64_t*)0x7fff001fee20 = v7036;

    // 0x141d4a234: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t471;
    *(uint8_t*)0x7fff001fedbe = t472;
    *(uint8_t*)0x7fff001fedbd = t473;
    *(uint8_t*)0x7fff001fedbc = t474;
    *(uint8_t*)0x7fff001fedbb = t475;
    *(uint8_t*)0x7fff001fedba = t476;
    *(uint8_t*)0x7fff001fedb9 = t477;
    *(uint64_t*)0x7fff001fedb8 = v7059;

    // 0x141d4a27b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t478;
    *(uint8_t*)0x7fff001fee06 = t479;
    *(uint8_t*)0x7fff001fee05 = t480;
    *(uint8_t*)0x7fff001fee04 = t481;
    *(uint8_t*)0x7fff001fee03 = t482;
    *(uint8_t*)0x7fff001fee02 = t483;
    *(uint8_t*)0x7fff001fee01 = t484;
    *(uint64_t*)0x7fff001fee00 = v7173;

    // 0x141d4a2d3: mov qword ptr [rcx + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7284;

    // 0x141d4a2fc: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t485;
    *(uint8_t*)0x7fff001fef46 = t486;
    *(uint8_t*)0x7fff001fef45 = t487;
    *(uint8_t*)0x7fff001fef44 = t488;
    *(uint8_t*)0x7fff001fef43 = t489;
    *(uint8_t*)0x7fff001fef42 = t490;
    *(uint8_t*)0x7fff001fef41 = t491;
    *(uint64_t*)0x7fff001fef40 = v7347;

    // 0x141d4a321: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t492;
    *(uint8_t*)0x7fff001fefb6 = t493;
    *(uint8_t*)0x7fff001fefb5 = t494;
    *(uint8_t*)0x7fff001fefb4 = t495;
    *(uint8_t*)0x7fff001fefb3 = t496;
    *(uint8_t*)0x7fff001fefb2 = t497;
    *(uint8_t*)0x7fff001fefb1 = t498;
    *(uint64_t*)0x7fff001fefb0 = v7416;

    // 0x141d4a365: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t499;
    *(uint8_t*)0x7fff001fefde = t500;
    *(uint8_t*)0x7fff001fefdd = t501;
    *(uint8_t*)0x7fff001fefdc = t502;
    *(uint8_t*)0x7fff001fefdb = t503;
    *(uint8_t*)0x7fff001fefda = t504;
    *(uint64_t*)0x7fff001fefd8 = v7481;

    // 0x140413a08: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140413a0d;

    // 0x140413a15: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x140413a19;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t505;
    *(uint8_t*)0x7fff001feff6 = t506;
    *(uint8_t*)0x7fff001feff5 = t507;
    *(uint8_t*)0x7fff001feff4 = t508;
    *(uint8_t*)0x7fff001feff3 = t509;
    *(uint8_t*)0x7fff001feff2 = t510;
    *(uint8_t*)0x7fff001feff1 = t511;
    *(uint64_t*)0x7fff001feff0 = v7684;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t512;
    *(uint8_t*)0x7fff001fefee = t513;
    *(uint8_t*)0x7fff001fefed = t514;
    *(uint8_t*)0x7fff001fefec = t515;
    *(uint8_t*)0x7fff001fefeb = t516;
    *(uint8_t*)0x7fff001fefea = t517;
    *(uint8_t*)0x7fff001fefe9 = t518;
    *(uint64_t*)0x7fff001fefe8 = v7692;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t519;
    *(uint8_t*)0x7fff001fefe6 = t520;
    *(uint8_t*)0x7fff001fefe5 = t521;
    *(uint8_t*)0x7fff001fefe4 = t522;
    *(uint8_t*)0x7fff001fefe3 = t523;
    *(uint8_t*)0x7fff001fefe2 = t524;
    *(uint8_t*)0x7fff001fefe1 = t525;
    *(uint64_t*)0x7fff001fefe0 = v7724;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t526;
    *(uint8_t*)0x7fff001fefde = t527;
    *(uint8_t*)0x7fff001fefdd = t528;
    *(uint8_t*)0x7fff001fefdc = t529;
    *(uint8_t*)0x7fff001fefdb = t530;
    *(uint8_t*)0x7fff001fefda = t531;
    *(uint64_t*)0x7fff001fefd8 = v7722;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xd33c89baad3a729c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xd33c89baad3a729e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xd33c89baad3a72a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xd33c89baad3a72a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xd33c89baad3a72a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xd33c89baad3a72a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xd33c89baad3a72a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xd33c89baad3a72aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xd33c89baad3a72ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xd33c89baad3a72ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xd33c89baad3a72b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xd33c89baad3a72b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xd33c89baad3a72b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xd33c89baad3a72b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xd33c89baad3a72b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xd33c89baad3a72ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xd33c89baad3a72bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xd33c89baad3a72be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xd33c89baad3a72c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xd33c89baad3a72c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xd33c89baad3a72c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xd33c89baad3a72c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xd33c89baad3a72c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xd33c89baad3a72ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xd33c89baad3a72cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xd33c89baad3a72ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xd33c89baad3a72d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xd33c89baad3a72d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xd33c89baad3a72d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xd33c89baad3a72d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xd33c89baad3a72d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xd33c89baad3a72da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xd33c89baad3a72dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xd33c89baad3a72de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xd33c89baad3a72e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xd33c89baad3a72e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xd33c89baad3a72e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xd33c89baad3a72e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xd33c89baad3a72e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xd33c89baad3a72ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xd33c89baad3a72ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xd33c89baad3a72ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xd33c89baad3a72f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;
```
