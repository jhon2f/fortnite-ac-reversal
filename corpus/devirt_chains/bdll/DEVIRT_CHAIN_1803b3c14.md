# Devirtualized pseudocode — chain bdll_1803b3c14

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b3c14` |
| seed | `0x742ceb70f8066689` |
| insns_emulated | `8888` |
| expected_insns | `6342` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948804` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 5826 |
| raw mem_writes | 8148 |
| stmts after lifting | 9216 |
| constant-only writes before fold | 7367 |
| constant-only writes after fold  | 7367 |
| byte-stores coalesced | 443 |
| stmts killed by DCE | 5819 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948806
```

## CSE common sub-expressions

```
    t1 = (v2905 * v2833)
    t2 = (v2907 - v2911)
    t3 = (v2913 + v2897)
    t4 = (v2929 + v2921)
    t5 = (v4051 ^ v4049)
    t6 = (v4053 * v4049)
    t7 = (v4064 >> 0x3c)
    t8 = (v4073 >> 0x20)
    t9 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t10 = (v4082 ^ v4060)
   t11 = (v4089 * v4049)
   t12 = (v4102 ^ v4100)
   t13 = (v4104 * v4100)
   t14 = (v4115 >> 0x3c)
   t15 = (v4124 >> 0x20)
   t16 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t17 = (v4133 ^ v4111)
   t18 = (v4140 * v4100)
   t19 = (v4096 ^ v4147)
   t20 = (v4160 ^ v4151)
   t21 = (v4171 ^ v4169)
   t22 = (v4184 * v4169)
   t23 = (v4195 >> 0x3c)
   t24 = (v4204 >> 0x20)
   t25 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t26 = (v4213 ^ v4191)
   t27 = (v4220 * v4169)
   t28 = (v4227 ^ v4158)
   t29 = (v4253 ^ v4251)
   t30 = (v4255 * v4251)
   t31 = (v4266 >> 0x3c)
   t32 = (v4275 >> 0x20)
   t33 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
   t34 = (v4291 ^ v4231)
   t35 = (v4293 | v4162)
   t36 = (v4284 ^ v4262)
   t37 = (v4307 * v4251)
   t38 = (v4314 ^ v4238)
   t39 = (v4325 ^ v4318)
   t40 = (v4327 | v4300)
   t41 = concat(0x0, ((v4370 == 1) ? 0x1 : 0x0))
   t42 = (v4389 * v4374)
   t43 = (v4402 ^ v4400)
   t44 = (v4404 * v4400)
   t45 = (v4415 >> 0x3c)
   t46 = (v4424 >> 0x20)
   t47 = (v4426 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
   t48 = (v4433 ^ v4411)
   t49 = (v4458 * v4400)
   t50 = (v4471 ^ v4469)
   t51 = (v4473 * v4469)
   t52 = (v4484 >> 0x3c)
   t53 = (v4493 >> 0x20)
   t54 = (v4495 >> (zext<64>(extract<7:0>(v4486)) & 0x3f))
   t55 = (v4502 ^ v4480)
   t56 = (v4509 * v4469)
   t57 = (v4465 ^ v4516)
   t58 = concat(0x1b2b527aaba0e2, ((v4546 == 1) ? 0x1 : 0x0))
   t59 = (v4556 ^ v4554)
   t60 = (v4558 * v4554)
   t61 = (v4569 >> 0x3c)
   t62 = (v4578 >> 0x20)
   t63 = (v4580 >> (zext<64>(extract<7:0>(v4571)) & 0x3f))
   t64 = (v4587 ^ v4565)
   t65 = (v4594 * v4554)
   t66 = (v4601 ^ v4516)
   t67 = concat(extract<63:8>(v4605), ((v4620 == 1) ? 0x1 : 0x0))
   t68 = (v4396 ^ v4628)
   t69 = (v4630 * v4628)
   t70 = (v4641 >> 0x3c)
   t71 = (v4650 >> 0x20)
   t72 = (v4652 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
   t73 = (v4659 ^ v4637)
   t74 = (v4666 * v4628)
   t75 = (v4673 ^ v4516)
   t76 = zext<?>(v4684)
   t77 = concat(extract<63:8>(v4685), (((v4620 == 1) ? 0x1 : 0x0) & ((v4546 == 1) ? 0x1 : 0x0)))
   t78 = concat(0x1b2b527aaba0e2, ((v4702 == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v4685), ((((v4620 == 1) ? 0x1 : 0x0) & ((v4546 == 1) ? 0x1 : 0x0)) & ((v4702 == 1) ? 0x1 : 0x0)))
   t80 = zext<?>(v4732)
   t81 = (v20943 ^ v20941)
   t82 = (v20945 * v20941)
   t83 = (v20956 >> 0x3c)
   t84 = (v20965 >> 0x20)
   t85 = (v20967 >> (zext<64>(extract<7:0>(v20958)) & 0x3f))
   t86 = concat(0xb26b9a933988b5, ((v4546 == 1) ? 0x1 : 0x0))
   t87 = concat(0xb26b9a933988b5, (((v4546 == 1) ? 0x1 : 0x0) & ((v4702 == 1) ? 0x1 : 0x0)))
   t88 = concat(0xb26b9a933988b5, ((((v4546 == 1) ? 0x1 : 0x0) & ((v4702 == 1) ? 0x1 : 0x0)) & ((v4620 == 1) ? 0x1 : 0x0)))
   t89 = concat(0x0, ((((v4546 == 1) ? 0x1 : 0x0) & ((v4702 == 1) ? 0x1 : 0x0)) & ((v4620 == 1) ? 0x1 : 0x0)))
   t90 = (v21332 ^ v20952)
   t91 = (v21334 * v21341)
   t92 = (v21343 ^ v4158)
   t93 = (v21421 + v21413)
   t94 = (v21594 * v21596)
   t95 = zext<?>(v21661)
   t96 = -(v33259)
   t97 = (v33344 - v33346)
   t98 = -(v33346)
   t99 = (v33407 - v33411)
  t100 = (v33447 ^ v33449)
  t101 = (v33409 - v33451)
  t102 = (v33437 - v33470)
  t103 = (v33443 - v33470)
  t104 = (v33642 & v33644)
  t105 = (v33646 * 0x2)
  t106 = (v33644 + v33657)
  t107 = (v33659 - v33655)
  t108 = (v33661 & v33671)
  t109 = (v33680 >> 0x24)
  t110 = (v33689 >> 0x23)
  t111 = zext<?>(v33698)
  t112 = zext<?>(v33714)
  t113 = (v33663 & v33671)
  t114 = zext<?>(v33738)
  t115 = zext<?>(v33758)
  t116 = (v33759 << 0x24)
  t117 = (v33767 | v33723)
  t118 = (v33781 - v33644)
  t119 = (v33449 - v33451)
  t120 = (v33830 - v33451)
  t121 = (v33861 + v33853)
  t122 = (v33896 - v33903)
  t123 = (v33913 + v33905)
  t124 = (v33774 - v33946)
  t125 = (v34085 - v34077)
  t126 = (v34095 + v34087)
  t127 = (v34299 * v34297)
  t128 = (v35013 * v35011)
  t129 = (v35019 >> 0x20)
  t130 = (v35028 >> 0x3c)
  t131 = (v35021 >> (zext<64>(extract<7:0>(v35030)) & 0x3f))
  t132 = (v35037 ^ v35015)
  t133 = (v35048 * v35011)
  t134 = (v35057 ^ v34995)
  t135 = (v35055 * v35061)
  t136 = (v35046 ^ v34995)
  t137 = (v35091 ^ v35087)
  t138 = (v35044 * v35061)
  t139 = (v35003 ^ v34995)
  t140 = (v35109 ^ v35105)
  t141 = (v35001 * v35061)
  t142 = (v35123 ^ v34999)
  t143 = (v35009 * v35061)
  t144 = -(v35134)
  t145 = (v35150 * v35061)
  t146 = -(v35152)
  t147 = (v35168 * v35061)
  t148 = -(v35170)
  t149 = (v35007 * v35061)
  t150 = -(v35186)
  t151 = (v35005 * v35061)
  t152 = (v35206 - v35202)
  t153 = extract<63:56>(v2059)
  t154 = extract<55:48>(v2059)
  t155 = extract<47:40>(v2059)
  t156 = extract<39:32>(v2059)
  t157 = extract<31:24>(v2059)
  t158 = extract<23:16>(v2059)
  t159 = extract<15:8>(v2059)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2056)
  t168 = extract<55:48>(v2056)
  t169 = extract<47:40>(v2056)
  t170 = extract<39:32>(v2056)
  t171 = extract<31:24>(v2056)
  t172 = extract<23:16>(v2056)
  t173 = extract<15:8>(v2056)
  t174 = extract<63:56>(v2048)
  t175 = extract<55:48>(v2048)
  t176 = extract<47:40>(v2048)
  t177 = extract<39:32>(v2048)
  t178 = extract<31:24>(v2048)
  t179 = extract<23:16>(v2048)
  t180 = extract<15:8>(v2048)
  t181 = extract<63:56>(v2049)
  t182 = extract<55:48>(v2049)
  t183 = extract<47:40>(v2049)
  t184 = extract<39:32>(v2049)
  t185 = extract<31:24>(v2049)
  t186 = extract<23:16>(v2049)
  t187 = extract<15:8>(v2049)
  t188 = extract<63:56>(v2055)
  t189 = extract<55:48>(v2055)
  t190 = extract<47:40>(v2055)
  t191 = extract<39:32>(v2055)
  t192 = extract<31:24>(v2055)
  t193 = extract<23:16>(v2055)
  t194 = extract<15:8>(v2055)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2051)
  t203 = extract<55:48>(v2051)
  t204 = extract<47:40>(v2051)
  t205 = extract<39:32>(v2051)
  t206 = extract<31:24>(v2051)
  t207 = extract<23:16>(v2051)
  t208 = extract<15:8>(v2051)
  t209 = extract<63:56>(v2247)
  t210 = extract<55:48>(v2247)
  t211 = extract<47:40>(v2247)
  t212 = extract<39:32>(v2247)
  t213 = extract<31:24>(v2247)
  t214 = extract<23:16>(v2247)
  t215 = extract<15:8>(v2247)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2057)
  t231 = extract<55:48>(v2057)
  t232 = extract<47:40>(v2057)
  t233 = extract<39:32>(v2057)
  t234 = extract<31:24>(v2057)
  t235 = extract<23:16>(v2057)
  t236 = extract<15:8>(v2057)
  t237 = extract<63:56>(v2833)
  t238 = extract<55:48>(v2833)
  t239 = extract<47:40>(v2833)
  t240 = extract<39:32>(v2833)
  t241 = extract<31:24>(v2833)
  t242 = extract<23:16>(v2833)
  t243 = extract<15:8>(v2833)
  t244 = extract<63:56>(v4047)
  t245 = extract<55:48>(v4047)
  t246 = extract<47:40>(v4047)
  t247 = extract<39:32>(v4047)
  t248 = extract<31:24>(v4047)
  t249 = extract<23:16>(v4047)
  t250 = extract<15:8>(v4047)
  t251 = extract<63:56>(v4158)
  t252 = extract<55:48>(v4158)
  t253 = extract<47:40>(v4158)
  t254 = extract<39:32>(v4158)
  t255 = extract<31:24>(v4158)
  t256 = extract<23:16>(v4158)
  t257 = extract<15:8>(v4158)
  t258 = extract<63:56>(v4374)
  t259 = extract<55:48>(v4374)
  t260 = extract<47:40>(v4374)
  t261 = extract<39:32>(v4374)
  t262 = extract<31:24>(v4374)
  t263 = extract<23:16>(v4374)
  t264 = extract<15:8>(v4374)
  t265 = (v4531 - v4538)
  t266 = (v4605 - v4612)
  t267 = extract<31:0>(v4622)
  t268 = (v4677 - v4694)
  t269 = ((((v4620 == 1) ? 0x1 : 0x0) & ((v4546 == 1) ? 0x1 : 0x0)) & ((v4702 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v4731)
  t271 = extract<63:56>(v4963)
  t272 = extract<55:48>(v4963)
  t273 = extract<47:40>(v4963)
  t274 = extract<39:32>(v4963)
  t275 = extract<31:24>(v4963)
  t276 = extract<23:16>(v4963)
  t277 = extract<15:8>(v4963)
  t278 = extract<63:56>(v5002)
  t279 = extract<55:48>(v5002)
  t280 = extract<47:40>(v5002)
  t281 = extract<39:32>(v5002)
  t282 = extract<31:24>(v5002)
  t283 = extract<23:16>(v5002)
  t284 = extract<15:8>(v5002)
  t285 = extract<63:56>(v5015)
  t286 = extract<55:48>(v5015)
  t287 = extract<47:40>(v5015)
  t288 = extract<39:32>(v5015)
  t289 = extract<31:24>(v5015)
  t290 = extract<23:16>(v5015)
  t291 = extract<15:8>(v5015)
  t292 = extract<63:56>(v5041)
  t293 = extract<55:48>(v5041)
  t294 = extract<47:40>(v5041)
  t295 = extract<39:32>(v5041)
  t296 = extract<31:24>(v5041)
  t297 = extract<23:16>(v5041)
  t298 = extract<15:8>(v5041)
  t299 = extract<63:56>(v5054)
  t300 = extract<55:48>(v5054)
  t301 = extract<47:40>(v5054)
  t302 = extract<39:32>(v5054)
  t303 = extract<31:24>(v5054)
  t304 = extract<23:16>(v5054)
  t305 = extract<15:8>(v5054)
  t306 = extract<63:56>(v5067)
  t307 = extract<55:48>(v5067)
  t308 = extract<47:40>(v5067)
  t309 = extract<39:32>(v5067)
  t310 = extract<31:24>(v5067)
  t311 = extract<23:16>(v5067)
  t312 = extract<15:8>(v5067)
  t313 = extract<63:56>(v5080)
  t314 = extract<55:48>(v5080)
  t315 = extract<47:40>(v5080)
  t316 = extract<39:32>(v5080)
  t317 = extract<31:24>(v5080)
  t318 = extract<23:16>(v5080)
  t319 = extract<15:8>(v5080)
  t320 = extract<63:56>(v20974)
  t321 = extract<55:48>(v20974)
  t322 = extract<47:40>(v20974)
  t323 = extract<39:32>(v20974)
  t324 = extract<31:24>(v20974)
  t325 = extract<23:16>(v20974)
  t326 = extract<15:8>(v20974)
  t327 = ((((v4546 == 1) ? 0x1 : 0x0) & ((v4702 == 1) ? 0x1 : 0x0)) & ((v4620 == 1) ? 0x1 : 0x0))
  t328 = extract<31:0>(v21059)
  t329 = extract<63:56>(v21347)
  t330 = extract<55:48>(v21347)
  t331 = extract<47:40>(v21347)
  t332 = extract<39:32>(v21347)
  t333 = extract<31:24>(v21347)
  t334 = extract<23:16>(v21347)
  t335 = extract<15:8>(v21347)
  t336 = extract<63:56>(v21606)
  t337 = extract<55:48>(v21606)
  t338 = extract<47:40>(v21606)
  t339 = extract<39:32>(v21606)
  t340 = extract<31:24>(v21606)
  t341 = extract<23:16>(v21606)
  t342 = extract<15:8>(v21606)
  t343 = zext<?>(v21070)
  t344 = extract<63:56>(v31446)
  t345 = extract<55:48>(v31446)
  t346 = extract<47:40>(v31446)
  t347 = extract<39:32>(v31446)
  t348 = extract<31:24>(v31446)
  t349 = extract<23:16>(v31446)
  t350 = extract<15:8>(v31446)
  t351 = extract<63:56>(v33116)
  t352 = extract<55:48>(v33116)
  t353 = extract<47:40>(v33116)
  t354 = extract<39:32>(v33116)
  t355 = extract<31:24>(v33116)
  t356 = extract<23:16>(v33116)
  t357 = extract<15:8>(v33116)
  t358 = extract<63:56>(v33275)
  t359 = extract<55:48>(v33275)
  t360 = extract<47:40>(v33275)
  t361 = extract<39:32>(v33275)
  t362 = extract<31:24>(v33275)
  t363 = extract<23:16>(v33275)
  t364 = extract<15:8>(v33275)
  t365 = extract<63:56>(v33388)
  t366 = extract<55:48>(v33388)
  t367 = extract<47:40>(v33388)
  t368 = extract<39:32>(v33388)
  t369 = extract<31:24>(v33388)
  t370 = extract<23:16>(v33388)
  t371 = extract<15:8>(v33388)
  t372 = extract<63:56>(v33557)
  t373 = extract<55:48>(v33557)
  t374 = extract<47:40>(v33557)
  t375 = extract<39:32>(v33557)
  t376 = extract<31:24>(v33557)
  t377 = extract<23:16>(v33557)
  t378 = extract<15:8>(v33557)
  t379 = extract<63:56>(v33603)
  t380 = extract<55:48>(v33603)
  t381 = extract<47:40>(v33603)
  t382 = extract<39:32>(v33603)
  t383 = extract<31:24>(v33603)
  t384 = extract<23:16>(v33603)
  t385 = extract<15:8>(v33603)
  t386 = (extract<31:0>(v33691) & 0x44444ad)
  t387 = (v33673 - v33657)
  t388 = (extract<31:0>(v33682) + zext<?>(v33708))
  t389 = (v33673 - v33723)
  t390 = (v33714 - (v33698 + zext<?>(v33732)))
  t391 = (v33738 + 0x2222256)
  t392 = extract<63:56>(v33795)
  t393 = extract<55:48>(v33795)
  t394 = extract<47:40>(v33795)
  t395 = extract<39:32>(v33795)
  t396 = extract<31:24>(v33795)
  t397 = extract<23:16>(v33795)
  t398 = extract<15:8>(v33795)
  t399 = extract<63:56>(v33875)
  t400 = extract<55:48>(v33875)
  t401 = extract<47:40>(v33875)
  t402 = extract<39:32>(v33875)
  t403 = extract<31:24>(v33875)
  t404 = extract<23:16>(v33875)
  t405 = extract<15:8>(v33875)
  t406 = extract<63:56>(v33927)
  t407 = extract<55:48>(v33927)
  t408 = extract<47:40>(v33927)
  t409 = extract<39:32>(v33927)
  t410 = extract<31:24>(v33927)
  t411 = extract<23:16>(v33927)
  t412 = extract<15:8>(v33927)
  t413 = extract<63:56>(v33960)
  t414 = extract<55:48>(v33960)
  t415 = extract<47:40>(v33960)
  t416 = extract<39:32>(v33960)
  t417 = extract<31:24>(v33960)
  t418 = extract<23:16>(v33960)
  t419 = extract<15:8>(v33960)
  t420 = extract<63:56>(v34309)
  t421 = extract<55:48>(v34309)
  t422 = extract<47:40>(v34309)
  t423 = extract<39:32>(v34309)
  t424 = extract<31:24>(v34309)
  t425 = extract<23:16>(v34309)
  t426 = extract<15:8>(v34309)
  t427 = extract<63:56>(v34835)
  t428 = extract<55:48>(v34835)
  t429 = extract<47:40>(v34835)
  t430 = extract<39:32>(v34835)
  t431 = extract<31:24>(v34835)
  t432 = extract<23:16>(v34835)
  t433 = extract<15:8>(v34835)
  t434 = extract<63:56>(v34839)
  t435 = extract<55:48>(v34839)
  t436 = extract<47:40>(v34839)
  t437 = extract<39:32>(v34839)
  t438 = extract<31:24>(v34839)
  t439 = extract<23:16>(v34839)
  t440 = extract<15:8>(v34839)
  t441 = extract<63:56>(v34859)
  t442 = extract<55:48>(v34859)
  t443 = extract<47:40>(v34859)
  t444 = extract<39:32>(v34859)
  t445 = extract<31:24>(v34859)
  t446 = extract<23:16>(v34859)
  t447 = extract<15:8>(v34859)
  t448 = extract<63:56>(v34855)
  t449 = extract<55:48>(v34855)
  t450 = extract<47:40>(v34855)
  t451 = extract<39:32>(v34855)
  t452 = extract<31:24>(v34855)
  t453 = extract<23:16>(v34855)
  t454 = extract<15:8>(v34855)
  t455 = extract<63:56>(v34813)
  t456 = extract<55:48>(v34813)
  t457 = extract<47:40>(v34813)
  t458 = extract<39:32>(v34813)
  t459 = extract<31:24>(v34813)
  t460 = extract<23:16>(v34813)
  t461 = extract<15:8>(v34813)
  t462 = extract<63:56>(v34869)
  t463 = extract<55:48>(v34869)
  t464 = extract<47:40>(v34869)
  t465 = extract<39:32>(v34869)
  t466 = extract<31:24>(v34869)
  t467 = extract<23:16>(v34869)
  t468 = extract<15:8>(v34869)
  t469 = extract<63:56>(v34847)
  t470 = extract<55:48>(v34847)
  t471 = extract<47:40>(v34847)
  t472 = extract<39:32>(v34847)
  t473 = extract<31:24>(v34847)
  t474 = extract<23:16>(v34847)
  t475 = extract<15:8>(v34847)
  t476 = extract<63:56>(v34997)
  t477 = extract<55:48>(v34997)
  t478 = extract<47:40>(v34997)
  t479 = extract<39:32>(v34997)
  t480 = extract<31:24>(v34997)
  t481 = extract<23:16>(v34997)
  t482 = extract<15:8>(v34997)
  t483 = extract<7:0>(v35208)
  t484 = (0x2 * extract<7:0>(v35208))
  t485 = (0x3 * extract<7:0>(v35208))
  t486 = (0x4 * extract<7:0>(v35208))
  t487 = (0x5 * extract<7:0>(v35208))
  t488 = (0x6 * extract<7:0>(v35208))
  t489 = (0x7 * extract<7:0>(v35208))
  t490 = (0x8 * extract<7:0>(v35208))
  t491 = (0x9 * extract<7:0>(v35208))
  t492 = (0xa * extract<7:0>(v35208))
  t493 = (0xb * extract<7:0>(v35208))
  t494 = (0xc * extract<7:0>(v35208))
  t495 = (0xd * extract<7:0>(v35208))
  t496 = (0xe * extract<7:0>(v35208))
  t497 = (0xf * extract<7:0>(v35208))
  t498 = (0x10 * extract<7:0>(v35208))
  t499 = (0x11 * extract<7:0>(v35208))
  t500 = (0x12 * extract<7:0>(v35208))
  t501 = (0x13 * extract<7:0>(v35208))
  t502 = (0x14 * extract<7:0>(v35208))
  t503 = (0x15 * extract<7:0>(v35208))
  t504 = (0x16 * extract<7:0>(v35208))
  t505 = (0x17 * extract<7:0>(v35208))
  t506 = (0x18 * extract<7:0>(v35208))
  t507 = (0x19 * extract<7:0>(v35208))
  t508 = (0x1a * extract<7:0>(v35208))
  t509 = (0x1b * extract<7:0>(v35208))
  t510 = (0x1c * extract<7:0>(v35208))
  t511 = (0x1d * extract<7:0>(v35208))
  t512 = (0x1e * extract<7:0>(v35208))
  t513 = (0x1f * extract<7:0>(v35208))
  t514 = (0x20 * extract<7:0>(v35208))
  t515 = (0x21 * extract<7:0>(v35208))
  t516 = (0x22 * extract<7:0>(v35208))
  t517 = (0x23 * extract<7:0>(v35208))
  t518 = (0x24 * extract<7:0>(v35208))
  t519 = (0x25 * extract<7:0>(v35208))
  t520 = (0x26 * extract<7:0>(v35208))
  t521 = (0x27 * extract<7:0>(v35208))
  t522 = (0x28 * extract<7:0>(v35208))
  t523 = (0x29 * extract<7:0>(v35208))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800c9c73: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ae46d9: mov rbp, rsp
    rbp = v2809;

    // 0x180ae46e3: mov r13, r12
    r13 = v2673;

    // 0x180ae46e6: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180ae46f2: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180ae46fa: mov r12, qword ptr [r12 + 0x1b0]
    r12 = v2770;

    // 0x180ae4714: mov r8, rcx
    r8 = v2867;

    // 0x180ae4739: add rcx, rax
    rcx = v2890;

    // 0x180ae4746: imul rdx, rsi
    rdx = t1;

    // 0x180ae4751: sub rdx, rax
    rdx = t2;

    // 0x180ae4754: add rdx, rcx
    rdx = t3;

    // 0x180ae4761: add rax, rdx
    rax = t4;

    // 0x180ae4764: mov r10, rax
    r10 = v2931;

    // 0x180ae477f: mov rdi, rax
    rdi = v2943;

    // 0x180ae4782: xor rdi, rsi
    rdi = v2947;

    // 0x180ae4789: mov rcx, rdi
    rcx = v2958;

    // 0x180ae4790: mov rdx, rdi
    rdx = v2958;

    // 0x180ae47b3: mov rdi, rax
    rdi = v2943;

    // 0x180ae47b6: mov r8, rax
    r8 = v2943;

    // 0x180ae47b9: xor rdi, rsi
    rdi = v3013;

    // 0x180ae47c0: mov rcx, rdi
    rcx = v3026;

    // 0x180ae47c7: mov rax, rdi
    rax = v3026;

    // 0x180ae47f2: mov rdi, r8
    rdi = v3017;

    // 0x180ae47f5: mov r10, r8
    r10 = v3017;

    // 0x180ae47ff: xor rdi, rdx
    rdi = v3082;

    // 0x180ae4806: mov rcx, rdi
    rcx = v3106;

    // 0x180ae480d: mov r8, rdi
    r8 = v3106;

    // 0x180ae484f: mov rsi, r10
    rsi = v3086;

    // 0x180ae4852: xor rsi, rdx
    rsi = v3198;

    // 0x180ae4859: mov rcx, rsi
    rcx = v3209;

    // 0x180ae4860: mov rdi, rsi
    rdi = v3209;

    // 0x180ae4896: mov rsi, r9
    rsi = v2846;

    // 0x180ae4899: xor rsi, rdx
    rsi = v3284;

    // 0x180ae48a0: mov rcx, rsi
    rcx = v3295;

    // 0x180ae48a7: mov rax, rsi
    rax = v3295;

    // 0x180ae48c2: mov rsi, r9
    rsi = v2846;

    // 0x180ae48c5: xor rsi, rdx
    rsi = v3335;

    // 0x180ae48cc: mov rcx, rsi
    rcx = v3346;

    // 0x180ae48d3: mov r8, rsi
    r8 = v3346;

    // 0x180ae4913: mov r8, r9
    r8 = v2846;

    // 0x180ae4916: mov r10, r9
    r10 = v2846;

    // 0x180ae4920: xor r8, rsi
    r8 = v3442;

    // 0x180ae4927: mov rcx, r8
    rcx = v3466;

    // 0x180ae492e: mov r9, r8
    r9 = v3466;

    // 0x180ae496d: mov r8, r10
    r8 = v3446;

    // 0x180ae4970: xor r8, rdi
    r8 = v3558;

    // 0x180ae4977: mov rcx, r8
    rcx = v3569;

    // 0x180ae497e: mov r9, r8
    r9 = v3569;

    // 0x180ae49c8: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x180ae49d9: mov r8, rcx
    r8 = v3676;

    // 0x180ae49dc: mov r15, rcx
    r15 = v3676;

    // 0x180ae49e6: mov rcx, r8
    rcx = v3691;

    // 0x180ae49ed: mov r9, r8
    r9 = v3691;

    // 0x180ae4a04: mov r14, r15
    r14 = v3682;

    // 0x180ae4a0e: mov rcx, r14
    rcx = v3738;

    // 0x180ae4a15: mov r8, r14
    r8 = v3738;

    // 0x180ae4a37: mov r11, r15
    r11 = v3682;

    // 0x180ae4a48: mov rcx, r11
    rcx = v3811;

    // 0x180ae4a4f: mov r14, r11
    r14 = v3811;

    // 0x180ae4a8a: mov r11, r15
    r11 = v3682;

    // 0x180ae4a94: mov rcx, r11
    rcx = v3894;

    // 0x180ae4a9b: mov r14, r11
    r14 = v3894;

    // 0x180ae4b03: mov r14, r8
    r14 = v4043;

    // 0x180ae4b06: mov rax, qword ptr [r13 + 0xb8]
    rax = v2054;

    // 0x180ae4b17: mov r10, rax
    r10 = v4047;

    // 0x180ae4b1a: xor r10, r8
    r10 = t5;

    // 0x180ae4b1d: imul r10, r8
    r10 = t6;

    // 0x180ae4b21: mov rcx, r10
    rcx = v4060;

    // 0x180ae4b24: shr rcx, 0x3c
    rcx = t7;

    // 0x180ae4b28: mov r9, r10
    r9 = v4060;

    // 0x180ae4b2b: shr r9, 0x20
    r9 = t8;

    // 0x180ae4b2f: shr r9, cl
    r9 = t9;

    // 0x180ae4b32: xor r9, r10
    r9 = t10;

    // 0x180ae4b35: imul r9, r8
    r9 = t11;

    // 0x180ae4b43: mov r10, rax
    r10 = v4047;

    // 0x180ae4b46: xor r10, r8
    r10 = t12;

    // 0x180ae4b49: imul r10, r8
    r10 = t13;

    // 0x180ae4b4d: mov rcx, r10
    rcx = v4111;

    // 0x180ae4b50: shr rcx, 0x3c
    rcx = t14;

    // 0x180ae4b54: mov r11, r10
    r11 = v4111;

    // 0x180ae4b57: shr r11, 0x20
    r11 = t15;

    // 0x180ae4b5b: shr r11, cl
    r11 = t16;

    // 0x180ae4b5e: xor r11, r10
    r11 = t17;

    // 0x180ae4b61: imul r11, r8
    r11 = t18;

    // 0x180ae4b65: xor r9, r11
    r9 = t19;

    // 0x180ae4b68: mov rbx, r11
    rbx = v4147;

    // 0x180ae4b75: xor r8, r9
    r8 = t20;

    // 0x180ae4b82: mov r11, rax
    r11 = v4047;

    // 0x180ae4b8c: xor r11, r10
    r11 = t21;

    // 0x180ae4b8f: imul r11, r10
    r11 = t22;

    // 0x180ae4b93: mov rcx, r11
    rcx = v4191;

    // 0x180ae4b96: shr rcx, 0x3c
    rcx = t23;

    // 0x180ae4b9a: mov r9, r11
    r9 = v4191;

    // 0x180ae4b9d: shr r9, 0x20
    r9 = t24;

    // 0x180ae4ba1: shr r9, cl
    r9 = t25;

    // 0x180ae4ba4: xor r9, r11
    r9 = t26;

    // 0x180ae4ba7: imul r9, r10
    r9 = t27;

    // 0x180ae4bab: xor r9, rbx
    r9 = t28;

    // 0x180ae4bae: mov r15, rbx
    r15 = v4158;

    // 0x180ae4bc2: mov r11, rax
    r11 = v4047;

    // 0x180ae4bc5: xor r11, r10
    r11 = t29;

    // 0x180ae4bc8: imul r11, r10
    r11 = t30;

    // 0x180ae4bcc: mov rcx, r11
    rcx = v4262;

    // 0x180ae4bcf: shr rcx, 0x3c
    rcx = t31;

    // 0x180ae4bd3: mov rbx, r11
    rbx = v4262;

    // 0x180ae4bd6: shr rbx, 0x20
    rbx = t32;

    // 0x180ae4bda: shr rbx, cl
    rbx = t33;

    // 0x180ae4be7: xor rcx, r9
    rcx = t34;

    // 0x180ae4bea: or rcx, r8
    rcx = t35;

    // 0x180ae4bed: xor rbx, r11
    rbx = t36;

    // 0x180ae4bf0: imul rbx, r10
    rbx = t37;

    // 0x180ae4bf4: xor rbx, r15
    rbx = t38;

    // 0x180ae4c01: xor r9, rbx
    r9 = t39;

    // 0x180ae4c04: mov rax, r12
    rax = v2848;

    // 0x180ae4c10: mov r12, r14
    r12 = v4045;

    // 0x180ae4c19: or r9, rcx
    r9 = t40;

    // 0x180ae4c1c: sete r8b
    r8 = t41;

    // 0x180ae4c20: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x180ae4c3b: imul r9, rcx
    r9 = t42;

    // 0x180ae4c49: mov r14, r9
    r14 = v4396;

    // 0x180ae4c4c: xor r14, r10
    r14 = t43;

    // 0x180ae4c4f: imul r14, r10
    r14 = t44;

    // 0x180ae4c53: mov rcx, r14
    rcx = v4411;

    // 0x180ae4c56: shr rcx, 0x3c
    rcx = t45;

    // 0x180ae4c5a: mov r11, r14
    r11 = v4411;

    // 0x180ae4c5d: shr r11, 0x20
    r11 = t46;

    // 0x180ae4c61: shr r11, cl
    r11 = t47;

    // 0x180ae4c6e: xor r11, r14
    r11 = t48;

    // 0x180ae4c71: imul r11, r10
    r11 = t49;

    // 0x180ae4c7f: mov r14, r9
    r14 = v4396;

    // 0x180ae4c82: xor r14, r8
    r14 = t50;

    // 0x180ae4c85: imul r14, r8
    r14 = t51;

    // 0x180ae4c89: mov rcx, r14
    rcx = v4480;

    // 0x180ae4c8c: shr rcx, 0x3c
    rcx = t52;

    // 0x180ae4c90: mov r10, r14
    r10 = v4480;

    // 0x180ae4c93: shr r10, 0x20
    r10 = t53;

    // 0x180ae4c97: shr r10, cl
    r10 = t54;

    // 0x180ae4c9a: xor r10, r14
    r10 = t55;

    // 0x180ae4c9d: imul r10, r8
    r10 = t56;

    // 0x180ae4ca1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2867;

    // 0x180ae4cae: xor r11, r10
    r11 = t57;

    // 0x180ae4cbe: sete al
    rax = t58;

    // 0x180ae4cd1: mov r14, r9
    r14 = v4396;

    // 0x180ae4cd4: xor r14, r11
    r14 = t59;

    // 0x180ae4cd7: imul r14, r11
    r14 = t60;

    // 0x180ae4cdb: mov rcx, r14
    rcx = v4565;

    // 0x180ae4cde: shr rcx, 0x3c
    rcx = t61;

    // 0x180ae4ce2: mov r15, r14
    r15 = v4565;

    // 0x180ae4ce5: shr r15, 0x20
    r15 = t62;

    // 0x180ae4ce9: shr r15, cl
    r15 = t63;

    // 0x180ae4cec: xor r15, r14
    r15 = t64;

    // 0x180ae4cef: imul r15, r11
    r15 = t65;

    // 0x180ae4cf3: xor r15, r10
    r15 = t66;

    // 0x180ae4d03: sete r15b
    r15 = t67;

    // 0x180ae4d18: xor r9, r11
    r9 = t68;

    // 0x180ae4d1b: imul r9, r11
    r9 = t69;

    // 0x180ae4d1f: mov rcx, r9
    rcx = v4637;

    // 0x180ae4d22: shr rcx, 0x3c
    rcx = t70;

    // 0x180ae4d26: mov r14, r9
    r14 = v4637;

    // 0x180ae4d29: shr r14, 0x20
    r14 = t71;

    // 0x180ae4d2d: shr r14, cl
    r14 = t72;

    // 0x180ae4d30: xor r14, r9
    r14 = t73;

    // 0x180ae4d33: imul r14, r11
    r14 = t74;

    // 0x180ae4d37: xor r14, r10
    r14 = t75;

    // 0x180ae4d3a: mov ecx, r15d
    rcx = t76;

    // 0x180ae4d3d: and cl, al
    rcx = t77;

    // 0x180ae4d4c: sete al
    rax = t78;

    // 0x180ae4d55: or rdx, qword ptr [rbp - 0x30]
    rdx = v3540;

    // 0x180ae4d5c: and cl, al
    rcx = t79;

    // 0x180ae4d5e: movzx ecx, cl
    rcx = t80;

    // 0x180ae4d61: or ecx, dword ptr [rbp - 0xe8]
    rcx = t80;

    // 0x180ae4d69: mov r9, rcx
    r9 = v4742;

    // 0x180ae4d88: or rcx, rdx
    rcx = v4762;

    // 0x180ae4d8b: or rcx, r12
    rcx = v4440;

    // 0x180ae4d95: or rcx, qword ptr [rbp - 0x270]
    rcx = v3952;

    // 0x180ae4da3: or rdi, rcx
    rdi = v4717;

    // 0x180ae4da6: or rdi, qword ptr [rbp - 0x2e8]
    rdi = v4831;

    // 0x180ae4dad: or rdi, r9
    rdi = v4838;

    // 0x180ae4dba: imul rcx, rdi
    rcx = v4852;

    // 0x180ae4dd5: imul rcx, rdi
    rcx = v4868;

    // 0x180ae4e1d: add rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x180ae4e28: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x180ae4e33: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x180ae4e54: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x180ae4e5f: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x180ae4e6d: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2398;

    // 0x180ae4e7b: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x180ae4e89: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x180ae4e97: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x180ae4ea5: mov rax, qword ptr [r13 + 0x138]
    rax = v2053;

    // 0x180ae4ee4: mov rax, qword ptr [r13 + 0x1a0]
    rax = v2742;

    // 0x180ae4ef9: mov rax, qword ptr [rbp - 0x28]
    rax = v2987;

    // 0x180ae4f24: mov r13, qword ptr [rbp - 0x230]
    r13 = v2848;

    // 0x180ae4f4c: mov rax, qword ptr [rbp - 0x128]
    rax = v3017;

    // 0x180ae4f53: add rax, rcx
    rax = v5181;

    // 0x180ae4f8c: mov rsi, rcx
    rsi = v5272;

    // 0x180ae4f99: mov r9, r8
    r9 = v5132;

    // 0x180ae4fa1: mov rdi, rcx
    rdi = v5327;

    // 0x180ae4faf: mov r15, rdx
    r15 = v5348;

    // 0x180ae503d: mov rcx, rsi
    rcx = v5303;

    // 0x180ae5107: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5457;

    // 0x180ae5149: mov r12, qword ptr [rbp - 0x40]
    r12 = v5327;

    // 0x180ae51f5: mov r9, rsi
    r9 = v6268;

    // 0x180ae51f8: xor r9, rax
    r9 = v6275;

    // 0x180ae51ff: mov rcx, r9
    rcx = v6286;

    // 0x180ae5206: mov rdx, r9
    rdx = v6286;

    // 0x180ae521d: mov r11, rsi
    r11 = v6268;

    // 0x180ae5220: xor r11, r10
    r11 = v6322;

    // 0x180ae5227: mov rcx, r11
    rcx = v6333;

    // 0x180ae522e: mov r9, r11
    r9 = v6333;

    // 0x180ae5250: mov r10, rsi
    r10 = v6268;

    // 0x180ae5253: xor r10, rax
    r10 = v6384;

    // 0x180ae525a: mov rcx, r10
    rcx = v6395;

    // 0x180ae5261: mov r11, r10
    r11 = v6395;

    // 0x180ae529c: xor rsi, rax
    rsi = v6467;

    // 0x180ae52a3: mov rcx, rsi
    rcx = v6476;

    // 0x180ae52aa: mov r10, rsi
    r10 = v6476;

    // 0x180ae52ea: mov r8, qword ptr [rbp - 0x88]
    r8 = v5303;

    // 0x180ae52f7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5323;

    // 0x180ae5347: mov rax, qword ptr [rbp - 0x230]
    rax = v2848;

    // 0x180ae5354: mov rsi, qword ptr [rbp - 0x228]
    rsi = v5511;

    // 0x180ae5382: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5348;

    // 0x180ae53a1: mov r13, rsi
    r13 = v6813;

    // 0x180ae53b1: mov rdi, r8
    rdi = v6587;

    // 0x180ae53b8: mov r8, r10
    r8 = v6598;

    // 0x180ae53d6: mov r9, r10
    r9 = v6598;

    // 0x180ae53e1: mov rsi, rdi
    rsi = v6884;

    // 0x180ae5431: mov rbx, r13
    rbx = v6862;

    // 0x180ae5434: mov rax, r13
    rax = v6862;

    // 0x180ae544d: mov rax, rbx
    rax = v7087;

    // 0x180ae545b: mov rax, rsi
    rax = v6957;

    // 0x180ae5586: mov r8, rdi
    r8 = v7642;

    // 0x180ae5589: xor r8, rax
    r8 = v7649;

    // 0x180ae5590: mov rcx, r8
    rcx = v7660;

    // 0x180ae5597: mov r11, r8
    r11 = v7660;

    // 0x180ae55ab: mov r10, rdi
    r10 = v7642;

    // 0x180ae55ae: xor r10, r13
    r10 = v7689;

    // 0x180ae55b5: mov rcx, r10
    rcx = v7700;

    // 0x180ae55bc: mov rsi, r10
    rsi = v7700;

    // 0x180ae55d0: mov rax, rdi
    rax = v7642;

    // 0x180ae55d3: xor rax, r14
    rax = v7729;

    // 0x180ae55da: mov rcx, rax
    rcx = v7740;

    // 0x180ae55e1: mov r9, rax
    r9 = v7740;

    // 0x180ae55f5: xor rdi, r12
    rdi = v7769;

    // 0x180ae55fc: mov rcx, rdi
    rcx = v7778;

    // 0x180ae5603: mov rdx, rdi
    rdx = v7778;

    // 0x180ae560d: mov r15, qword ptr [rbp - 0x58]
    r15 = v6939;

    // 0x180ae56af: mov rax, qword ptr [rbp - 0x40]
    rax = v6712;

    // 0x180ae56b9: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7055;

    // 0x180ae56ef: mov rdx, r8
    rdx = v8113;

    // 0x180ae56f2: xor rdx, rax
    rdx = v8120;

    // 0x180ae56f9: mov rcx, rdx
    rcx = v8131;

    // 0x180ae5700: mov rsi, rdx
    rsi = v8131;

    // 0x180ae5714: mov r10, r8
    r10 = v8113;

    // 0x180ae5717: xor r10, r9
    r10 = v8160;

    // 0x180ae571e: mov rcx, r10
    rcx = v8171;

    // 0x180ae5725: mov r14, r10
    r14 = v8171;

    // 0x180ae5739: mov r12, r8
    r12 = v8113;

    // 0x180ae573c: xor r12, r15
    r12 = v8200;

    // 0x180ae5743: mov rcx, r12
    rcx = v8211;

    // 0x180ae574a: mov r13, r12
    r13 = v8211;

    // 0x180ae575e: xor r8, rdi
    r8 = v8240;

    // 0x180ae5765: mov rcx, r8
    rcx = v8249;

    // 0x180ae576c: mov rax, r8
    rax = v8249;

    // 0x180ae57ed: mov r12, qword ptr [rbp - 0x58]
    r12 = v7809;

    // 0x180ae5800: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v7016;

    // 0x180ae583a: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v5457;

    // 0x180ae5877: mov rdi, qword ptr [rbp - 0x218]
    rdi = v7538;

    // 0x180ae589a: mov r10, qword ptr [rbp - 0x220]
    r10 = v5305;

    // 0x180ae590f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5323;

    // 0x180ae5919: mov r9, qword ptr [rbp - 0x88]
    r9 = v5303;

    // 0x180ae5986: mov rax, r8
    rax = v8836;

    // 0x180ae598d: mov rcx, r9
    rcx = v8840;

    // 0x180ae599b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5348;

    // 0x180ae599f: mov rax, rsi
    rax = v9080;

    // 0x180ae59d1: mov rcx, r8
    rcx = v8836;

    // 0x180ae59d4: mov r14, r8
    r14 = v8836;

    // 0x180ae59e2: mov rax, rsi
    rax = v9080;

    // 0x180ae59e5: mov rdx, rsi
    rdx = v9080;

    // 0x180ae59f3: mov rax, r9
    rax = v8840;

    // 0x180ae59f6: mov r8, r9
    r8 = v8840;

    // 0x180ae5a1d: mov rax, rdx
    rax = v9193;

    // 0x180ae5a36: mov r15, rcx
    r15 = v9169;

    // 0x180ae5a39: mov r12, rcx
    r12 = v9169;

    // 0x180ae5a40: mov rax, rdx
    rax = v9193;

    // 0x180ae5a4e: mov rdx, r8
    rdx = v9215;

    // 0x180ae5ad6: mov rax, qword ptr [rbp - 0xc8]
    rax = v9111;

    // 0x180ae5bce: mov rdi, r8
    rdi = v9930;

    // 0x180ae5bd1: xor rdi, rax
    rdi = v9937;

    // 0x180ae5bd8: mov rcx, rdi
    rcx = v9948;

    // 0x180ae5bdf: mov rsi, rdi
    rsi = v9948;

    // 0x180ae5bf3: mov r10, r8
    r10 = v9930;

    // 0x180ae5bf6: xor r10, rax
    r10 = v9977;

    // 0x180ae5bfd: mov rcx, r10
    rcx = v9988;

    // 0x180ae5c04: mov r11, r10
    r11 = v9988;

    // 0x180ae5c18: mov r15, r8
    r15 = v9930;

    // 0x180ae5c1b: xor r15, r14
    r15 = v10017;

    // 0x180ae5c22: mov rcx, r15
    rcx = v10028;

    // 0x180ae5c29: mov r12, r15
    r12 = v10028;

    // 0x180ae5c3d: xor r8, r13
    r8 = v10057;

    // 0x180ae5c44: mov rcx, r8
    rcx = v10066;

    // 0x180ae5c4b: mov rdx, r8
    rdx = v10066;

    // 0x180ae5c55: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9173;

    // 0x180ae5cf1: mov rdx, qword ptr [rbp - 0x328]
    rdx = v9130;

    // 0x180ae5d72: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5323;

    // 0x180ae5d79: mov rcx, rbx
    rcx = v10491;

    // 0x180ae5d80: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5303;

    // 0x180ae5d87: mov rdx, rdi
    rdx = v10502;

    // 0x180ae5daa: mov r10, qword ptr [rbp - 0x50]
    r10 = v5348;

    // 0x180ae5dae: mov rcx, r10
    rcx = v10554;

    // 0x180ae5dc9: mov rcx, r10
    rcx = v10554;

    // 0x180ae5dd7: mov r13, rdi
    r13 = v10502;

    // 0x180ae5dde: mov rcx, rbx
    rcx = v10491;

    // 0x180ae5e0c: mov r15, r10
    r15 = v10554;

    // 0x180ae5e14: mov r9, qword ptr [rbp - 0x100]
    r9 = v5119;

    // 0x180ae5e1b: mov rdx, r9
    rdx = v10709;

    // 0x180ae5e3b: mov rdx, rdi
    rdx = v10502;

    // 0x180ae5e4a: mov r15, qword ptr [rbp - 0x138]
    r15 = v10669;

    // 0x180ae5e86: mov rdx, r10
    rdx = v10554;

    // 0x180ae5e94: mov r14, r9
    r14 = v10709;

    // 0x180ae5f10: mov r10, r15
    r10 = v10794;

    // 0x180ae5f6e: mov rdi, qword ptr [rbp - 0x210]
    rdi = v10526;

    // 0x180ae5ff1: mov r9, r8
    r9 = v11419;

    // 0x180ae5ff4: xor r9, rax
    r9 = v11426;

    // 0x180ae5ffb: mov rcx, r9
    rcx = v11437;

    // 0x180ae6002: mov rdi, r9
    rdi = v11437;

    // 0x180ae6016: mov r15, r8
    r15 = v11419;

    // 0x180ae6019: xor r15, rax
    r15 = v11466;

    // 0x180ae6020: mov rcx, r15
    rcx = v11477;

    // 0x180ae6027: mov r13, r15
    r13 = v11477;

    // 0x180ae603b: mov rsi, r8
    rsi = v11419;

    // 0x180ae603e: xor rsi, r14
    rsi = v11506;

    // 0x180ae6045: mov rcx, rsi
    rcx = v11517;

    // 0x180ae604c: mov rdx, rsi
    rdx = v11517;

    // 0x180ae6066: xor r8, r11
    r8 = v11560;

    // 0x180ae606d: mov rcx, r8
    rcx = v11569;

    // 0x180ae6074: mov r12, r8
    r12 = v11569;

    // 0x180ae607e: mov r10, qword ptr [rbp - 0x68]
    r10 = v10713;

    // 0x180ae6131: mov rsi, qword ptr [rbp - 0x150]
    rsi = v10837;

    // 0x180ae6163: mov rsi, rax
    rsi = v11882;

    // 0x180ae6166: xor rsi, rdx
    rsi = v11889;

    // 0x180ae616d: mov rcx, rsi
    rcx = v11900;

    // 0x180ae6174: mov rdi, rsi
    rdi = v11900;

    // 0x180ae6188: mov r9, rax
    r9 = v11882;

    // 0x180ae618b: xor r9, rcx
    r9 = v11929;

    // 0x180ae6192: mov rcx, r9
    rcx = v11940;

    // 0x180ae6199: mov r8, r9
    r8 = v11940;

    // 0x180ae61ad: mov r11, rax
    r11 = v11882;

    // 0x180ae61b0: xor r11, r10
    r11 = v11969;

    // 0x180ae61b7: mov rcx, r11
    rcx = v11980;

    // 0x180ae61be: mov rbx, r11
    rbx = v11980;

    // 0x180ae61d2: xor rax, r14
    rax = v12009;

    // 0x180ae61d9: mov rcx, rax
    rcx = v12018;

    // 0x180ae61e0: mov r12, rax
    r12 = v12018;

    // 0x180ae6264: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11600;

    // 0x180ae6277: mov rdx, qword ptr [rbp - 0x198]
    rdx = v10798;

    // 0x180ae62a7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9634;

    // 0x180ae62d0: mov r9, qword ptr [rbp - 0x210]
    r9 = v11324;

    // 0x180ae6354: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5323;

    // 0x180ae63bd: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10363;

    // 0x180ae63d5: mov rax, rdi
    rax = v12740;

    // 0x180ae63ec: mov r8, qword ptr [rbp - 0x190]
    r8 = v9833;

    // 0x180ae6461: mov rcx, qword ptr [rbp - 0x260]
    rcx = v5106;

    // 0x180ae647f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5348;

    // 0x180ae6483: mov rax, rdi
    rax = v12998;

    // 0x180ae64b8: mov r8, qword ptr [rbp - 0x100]
    r8 = v5119;

    // 0x180ae64c5: mov rax, rdi
    rax = v12998;

    // 0x180ae64f6: mov rax, r8
    rax = v13080;

    // 0x180ae64fc: mov r11, qword ptr [rbp - 0x188]
    r11 = v5365;

    // 0x180ae65a6: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5676;

    // 0x180ae65d2: mov r14, r12
    r14 = v13397;

    // 0x180ae6624: mov r8, r14
    r8 = v13455;

    // 0x180ae66ce: mov rdi, rax
    rdi = v13836;

    // 0x180ae66d1: xor rdi, rcx
    rdi = v13843;

    // 0x180ae66d8: mov rcx, rdi
    rcx = v13854;

    // 0x180ae66df: mov r8, rdi
    r8 = v13854;

    // 0x180ae66f3: mov r11, rax
    r11 = v13836;

    // 0x180ae66f6: xor r11, rsi
    r11 = v13883;

    // 0x180ae66fd: mov rcx, r11
    rcx = v13894;

    // 0x180ae6704: mov r9, r11
    r9 = v13894;

    // 0x180ae6718: mov r15, rax
    r15 = v13836;

    // 0x180ae671b: xor r15, r14
    r15 = v13923;

    // 0x180ae6722: mov rcx, r15
    rcx = v13934;

    // 0x180ae6729: mov r12, r15
    r12 = v13934;

    // 0x180ae6758: xor rax, rdx
    rax = v14002;

    // 0x180ae675f: mov rcx, rax
    rcx = v14011;

    // 0x180ae6766: mov r13, rax
    r13 = v14011;

    // 0x180ae67fc: mov rdi, qword ptr [rbp - 0x158]
    rdi = v13281;

    // 0x180ae6803: mov rax, qword ptr [rbp - 0x40]
    rax = v6712;

    // 0x180ae6814: mov r10, qword ptr [rbp - 0x100]
    r10 = v5119;

    // 0x180ae6822: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6817;

    // 0x180ae6832: mov r8, rsi
    r8 = v14281;

    // 0x180ae686d: mov rdi, qword ptr [rbp - 0x180]
    rdi = v6864;

    // 0x180ae6892: mov rdx, rdi
    rdx = v14388;

    // 0x180ae68cb: mov rdi, r10
    rdi = v14264;

    // 0x180ae68db: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7091;

    // 0x180ae68ea: mov r8, qword ptr [rbp - 0x88]
    r8 = v12560;

    // 0x180ae6904: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v7127;

    // 0x180ae6911: mov rcx, rdx
    rcx = v14425;

    // 0x180ae6a49: mov r8, rsi
    r8 = v15091;

    // 0x180ae6a4c: xor r8, rax
    r8 = v15098;

    // 0x180ae6a53: mov rcx, r8
    rcx = v15109;

    // 0x180ae6a5a: mov r9, r8
    r9 = v15109;

    // 0x180ae6a6e: mov r13, rsi
    r13 = v15091;

    // 0x180ae6a71: xor r13, r12
    r13 = v15138;

    // 0x180ae6a78: mov rcx, r13
    rcx = v15149;

    // 0x180ae6a7f: mov rbx, r13
    rbx = v15149;

    // 0x180ae6a93: mov rdx, rsi
    rdx = v15091;

    // 0x180ae6a96: xor rdx, r10
    rdx = v15178;

    // 0x180ae6a9d: mov rcx, rdx
    rcx = v15189;

    // 0x180ae6aa4: mov rax, rdx
    rax = v15189;

    // 0x180ae6abb: xor rsi, r11
    rsi = v15225;

    // 0x180ae6ac2: mov rcx, rsi
    rcx = v15234;

    // 0x180ae6ac9: mov r15, rsi
    r15 = v15234;

    // 0x180ae6ad3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v14512;

    // 0x180ae6b80: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v14478;

    // 0x180ae6bb8: mov rdx, rdi
    rdx = v15552;

    // 0x180ae6bbb: xor rdx, rax
    rdx = v15559;

    // 0x180ae6bc2: mov rcx, rdx
    rcx = v15570;

    // 0x180ae6bc9: mov r9, rdx
    r9 = v15570;

    // 0x180ae6bdd: mov r15, rdi
    r15 = v15552;

    // 0x180ae6be0: xor r15, r14
    r15 = v15599;

    // 0x180ae6be7: mov rcx, r15
    rcx = v15610;

    // 0x180ae6bee: mov r10, r15
    r10 = v15610;

    // 0x180ae6c02: mov r12, rdi
    r12 = v15552;

    // 0x180ae6c05: xor r12, r11
    r12 = v15639;

    // 0x180ae6c0c: mov rcx, r12
    rcx = v15650;

    // 0x180ae6c13: mov r13, r12
    r13 = v15650;

    // 0x180ae6c27: xor rdi, rsi
    rdi = v15679;

    // 0x180ae6c2e: mov rcx, rdi
    rcx = v15688;

    // 0x180ae6c35: mov rax, rdi
    rax = v15688;

    // 0x180ae6cae: mov r12, qword ptr [rbp - 0x88]
    r12 = v12560;

    // 0x180ae6cbd: mov r15, qword ptr [rbp - 0xa0]
    r15 = v15265;

    // 0x180ae6ccd: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v13245;

    // 0x180ae6d08: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v14989;

    // 0x180ae6d36: mov r9, qword ptr [rbp - 0x200]
    r9 = v13111;

    // 0x180ae6d92: mov rdx, qword ptr [rbp - 0x188]
    rdx = v14439;

    // 0x180ae6dd2: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5119;

    // 0x180ae6e26: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14241;

    // 0x180ae6e3b: mov rax, rcx
    rax = v16459;

    // 0x180ae6e49: mov rcx, rdi
    rcx = v16279;

    // 0x180ae6e56: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9195;

    // 0x180ae6e76: mov rax, rcx
    rax = v16482;

    // 0x180ae6e79: mov rsi, rcx
    rsi = v16482;

    // 0x180ae6e80: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9084;

    // 0x180ae6eb1: mov r11, rsi
    r11 = v16559;

    // 0x180ae6eb4: mov r8, rsi
    r8 = v16559;

    // 0x180ae6ecf: mov rax, qword ptr [rbp - 0x130]
    rax = v9322;

    // 0x180ae6f04: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v9275;

    // 0x180ae6f41: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16615;

    // 0x180ae6ff7: mov rax, qword ptr [rbp - 0x60]
    rax = v16484;

    // 0x180ae706a: mov rdi, rax
    rdi = v17293;

    // 0x180ae706d: xor rdi, rsi
    rdi = v17300;

    // 0x180ae7074: mov rcx, rdi
    rcx = v17311;

    // 0x180ae707b: mov r8, rdi
    r8 = v17311;

    // 0x180ae708f: mov r11, rax
    r11 = v17293;

    // 0x180ae7092: xor r11, r10
    r11 = v17340;

    // 0x180ae7099: mov rcx, r11
    rcx = v17351;

    // 0x180ae70a0: mov r9, r11
    r9 = v17351;

    // 0x180ae70b4: mov r15, rax
    r15 = v17293;

    // 0x180ae70b7: xor r15, r14
    r15 = v17380;

    // 0x180ae70be: mov rcx, r15
    rcx = v17391;

    // 0x180ae70c5: mov r12, r15
    r12 = v17391;

    // 0x180ae70d9: xor rax, rdx
    rax = v17420;

    // 0x180ae70e0: mov rcx, rax
    rcx = v17429;

    // 0x180ae70e7: mov r13, rax
    r13 = v17429;

    // 0x180ae714a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17134;

    // 0x180ae71da: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5119;

    // 0x180ae71e1: mov rax, rsi
    rax = v17804;

    // 0x180ae71e8: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10558;

    // 0x180ae71f6: mov rax, rdx
    rax = v17821;

    // 0x180ae720f: mov rax, rsi
    rax = v17804;

    // 0x180ae7212: mov rdi, rsi
    rdi = v17804;

    // 0x180ae7219: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v10601;

    // 0x180ae723b: mov r12, rdi
    r12 = v17872;

    // 0x180ae723e: mov r15, rdi
    r15 = v17872;

    // 0x180ae7248: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10871;

    // 0x180ae725a: mov rdx, rsi
    rdx = v17881;

    // 0x180ae7291: mov rdi, qword ptr [rbp - 0x290]
    rdi = v10898;

    // 0x180ae729d: mov r14, r15
    r14 = v17920;

    // 0x180ae7365: mov rax, qword ptr [rbp - 0xc8]
    rax = v10871;

    // 0x180ae73f1: mov r8, rax
    r8 = v18600;

    // 0x180ae73f4: xor r8, r15
    r8 = v18607;

    // 0x180ae73fb: mov rcx, r8
    rcx = v18618;

    // 0x180ae7402: mov rdi, r8
    rdi = v18618;

    // 0x180ae7416: mov rbx, rax
    rbx = v18600;

    // 0x180ae7419: xor rbx, r14
    rbx = v18647;

    // 0x180ae7420: mov rcx, rbx
    rcx = v18658;

    // 0x180ae7427: mov r10, rbx
    r10 = v18658;

    // 0x180ae743b: mov rsi, rax
    rsi = v18600;

    // 0x180ae743e: xor rsi, r9
    rsi = v18687;

    // 0x180ae7445: mov rcx, rsi
    rcx = v18698;

    // 0x180ae744c: mov rdx, rsi
    rdx = v18698;

    // 0x180ae7460: xor rax, r12
    rax = v18727;

    // 0x180ae7467: mov rcx, rax
    rcx = v18736;

    // 0x180ae746e: mov r13, rax
    r13 = v18736;

    // 0x180ae74d3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v18415;

    // 0x180ae74e3: mov rdx, rcx
    rdx = v18882;

    // 0x180ae74f4: mov rsi, qword ptr [rbp - 0x398]
    rsi = v18010;

    // 0x180ae7523: mov rdi, rax
    rdi = v18977;

    // 0x180ae7526: xor rdi, rsi
    rdi = v18984;

    // 0x180ae752d: mov rcx, rdi
    rcx = v18995;

    // 0x180ae7534: mov rdx, rdi
    rdx = v18995;

    // 0x180ae7548: mov r9, rax
    r9 = v18977;

    // 0x180ae754b: xor r9, r8
    r9 = v19024;

    // 0x180ae7552: mov rcx, r9
    rcx = v19035;

    // 0x180ae7559: mov r10, r9
    r10 = v19035;

    // 0x180ae756d: mov r14, rax
    r14 = v18977;

    // 0x180ae7570: xor r14, rbx
    r14 = v19064;

    // 0x180ae7577: mov rcx, r14
    rcx = v19075;

    // 0x180ae757e: mov r15, r14
    r15 = v19075;

    // 0x180ae7592: xor rax, r12
    rax = v19104;

    // 0x180ae7599: mov rcx, rax
    rcx = v19113;

    // 0x180ae75a0: mov r13, rax
    r13 = v19113;

    // 0x180ae760f: mov r9, qword ptr [rbp - 0x88]
    r9 = v12560;

    // 0x180ae761e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v18415;

    // 0x180ae762e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v16954;

    // 0x180ae7664: mov rdi, qword ptr [rbp - 0x148]
    rdi = v18486;

    // 0x180ae768b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v16572;

    // 0x180ae7724: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5119;

    // 0x180ae773c: mov rdi, r9
    rdi = v19263;

    // 0x180ae778f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17134;

    // 0x180ae77b3: mov rsi, qword ptr [rbp - 0x3a0]
    rsi = v17674;

    // 0x180ae77c7: mov rax, rsi
    rax = v19969;

    // 0x180ae77e3: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v10384;

    // 0x180ae7835: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v16539;

    // 0x180ae7867: mov rax, qword ptr [rbp - 0x260]
    rax = v5106;

    // 0x180ae78af: mov rcx, qword ptr [rbp - 0x140]
    rcx = v17697;

    // 0x180ae796d: mov r9, qword ptr [rbp - 0x260]
    r9 = v5106;

    // 0x180ae7974: mov rcx, r9
    rcx = v20577;

    // 0x180ae797d: mov rcx, r9
    rcx = v20577;

    // 0x180ae79f2: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v5248;

    // 0x180ae7a04: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v5201;

    // 0x180ae7a1c: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3388;

    // 0x180ae7a27: add rcx, rdx
    rcx = v20808;

    // 0x180ae7a47: mov rax, rsi
    rax = v20845;

    // 0x180ae7a68: mov r9, qword ptr [rbp - 0x378]
    r9 = v2846;

    // 0x180ae7a6f: xor r9, rax
    r9 = v20901;

    // 0x180ae7a76: mov rcx, r9
    rcx = v20912;

    // 0x180ae7a7d: mov rdi, r9
    rdi = v20912;

    // 0x180ae7a91: mov r8, qword ptr [rbp - 0x350]
    r8 = v4047;

    // 0x180ae7a98: xor r8, rax
    r8 = t81;

    // 0x180ae7a9b: imul r8, rax
    r8 = t82;

    // 0x180ae7a9f: mov rcx, r8
    rcx = v20952;

    // 0x180ae7aa2: shr rcx, 0x3c
    rcx = t83;

    // 0x180ae7aa6: mov rax, r8
    rax = v20952;

    // 0x180ae7aa9: shr rax, 0x20
    rax = t84;

    // 0x180ae7aad: shr rax, cl
    rax = t85;

    // 0x180ae7ac1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3017;

    // 0x180ae7ac8: mov r14, rbx
    r14 = v20994;

    // 0x180ae7acb: xor r14, rax
    r14 = v20992;

    // 0x180ae7ad2: mov rcx, r14
    rcx = v21005;

    // 0x180ae7ad9: mov r11, r14
    r11 = v21005;

    // 0x180ae7ae3: mov al, byte ptr [rbp - 0x240]
    rax = t86;

    // 0x180ae7ae9: and al, byte ptr [rbp - 0x2c8]
    rax = t87;

    // 0x180ae7aef: and al, byte ptr [rbp - 0x1d8]
    rax = t88;

    // 0x180ae7afe: or cl, al
    rcx = t89;

    // 0x180ae7b0d: mov r12, rbx
    r12 = v20994;

    // 0x180ae7b10: xor r12, r15
    r12 = v21073;

    // 0x180ae7b17: mov rcx, r12
    rcx = v21084;

    // 0x180ae7b1e: mov r13, r12
    r13 = v21084;

    // 0x180ae7b32: xor rbx, rax
    rbx = v21113;

    // 0x180ae7b39: mov rcx, rbx
    rcx = v21122;

    // 0x180ae7b40: mov r10, rbx
    r10 = v21122;

    // 0x180ae7b4e: mov rcx, rdx
    rcx = v20871;

    // 0x180ae7b5b: add rcx, rsi
    rcx = v21162;

    // 0x180ae7b5e: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v5162;

    // 0x180ae7b89: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3388;

    // 0x180ae7b98: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20808;

    // 0x180ae7b9c: add rcx, rdx
    rcx = v21225;

    // 0x180ae7ba6: add rax, rdx
    rax = v21225;

    // 0x180ae7bee: sub rax, rcx
    rax = v21310;

    // 0x180ae7bf9: add rax, rcx
    rax = v21306;

    // 0x180ae7bfc: mov r9, qword ptr [rbp - 0x208]
    r9 = v20974;

    // 0x180ae7c03: xor r9, r8
    r9 = t90;

    // 0x180ae7c10: imul r9, rcx
    r9 = t91;

    // 0x180ae7c14: xor r9, qword ptr [rbp - 0x1c0]
    r9 = t92;

    // 0x180ae7c1b: mov rdi, r9
    rdi = v21347;

    // 0x180ae7c2f: sub rcx, rax
    rcx = v21367;

    // 0x180ae7c48: sub rsi, rdx
    rsi = v21383;

    // 0x180ae7c53: sub rdi, rax
    rdi = v21354;

    // 0x180ae7c56: sub rdi, rcx
    rdi = v21397;

    // 0x180ae7c59: sub rdi, rsi
    rdi = v21405;

    // 0x180ae7c66: add r8, rdi
    r8 = t93;

    // 0x180ae7c78: sub rdx, rdi
    rdx = v21431;

    // 0x180ae7c85: add r9, rdx
    r9 = v21453;

    // 0x180ae7ca0: sub r11, rax
    r11 = v21476;

    // 0x180ae7ca3: sub r11, rcx
    r11 = v21483;

    // 0x180ae7ca6: sub r11, rsi
    r11 = v21491;

    // 0x180ae7ca9: sub r11, r8
    r11 = v21499;

    // 0x180ae7cb4: sub r11, r9
    r11 = v21507;

    // 0x180ae7cc4: add rax, qword ptr [rbp - 0x368]
    rax = v4950;

    // 0x180ae7ccb: add rax, rcx
    rax = v21537;

    // 0x180ae7cce: add rax, rdi
    rax = v21545;

    // 0x180ae7cd1: add rax, r9
    rax = v21553;

    // 0x180ae7cd4: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v4742;

    // 0x180ae7cdf: add rax, rdx
    rax = v21561;

    // 0x180ae7cf3: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4963;

    // 0x180ae7cfa: imul rax, rdx
    rax = t94;

    // 0x180ae7d02: add rax, rdx
    rax = v21596;

    // 0x180ae7d0c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2867;

    // 0x180ae7d13: mov rax, qword ptr [rbp - 0x1d8]
    rax = v21227;

    // 0x180ae7d25: mov rax, qword ptr [rbp - 0x1e0]
    rax = v21246;

    // 0x180ae7d37: movzx eax, byte ptr [rbp - 0xc]
    rax = t95;

    // 0x180ae7d65: mov rax, qword ptr [rbp - 0x268]
    rax = v3972;

    // 0x180ae7da0: mov rdx, rcx
    rdx = v21795;

    // 0x180ae7dc8: mov rdi, rax
    rdi = v21852;

    // 0x180ae7ddf: mov rsi, rcx
    rsi = v21887;

    // 0x180ae7df5: mov rax, qword ptr [rbp - 0x258]
    rax = v6161;

    // 0x180ae7ea2: mov rsi, rdx
    rsi = v22159;

    // 0x180ae7eac: mov rcx, rsi
    rcx = v22177;

    // 0x180ae7eb3: mov r9, rsi
    r9 = v22177;

    // 0x180ae7ec7: mov rbx, rdx
    rbx = v22159;

    // 0x180ae7ed1: mov rcx, rbx
    rcx = v22217;

    // 0x180ae7ed8: mov r10, rbx
    r10 = v22217;

    // 0x180ae7eec: mov r14, rdx
    r14 = v22159;

    // 0x180ae7ef6: mov rcx, r14
    rcx = v22257;

    // 0x180ae7efd: mov r15, r14
    r15 = v22257;

    // 0x180ae7f18: mov rcx, rdx
    rcx = v22295;

    // 0x180ae7f1f: mov r13, rdx
    r13 = v22295;

    // 0x180ae7ff4: mov rax, qword ptr [rbp - 0xd0]
    rax = v21706;

    // 0x180ae8035: mov rdx, qword ptr [rbp - 0x40]
    rdx = v21753;

    // 0x180ae8054: mov rax, qword ptr [rbp - 0x218]
    rax = v7538;

    // 0x180ae805b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v21795;

    // 0x180ae806e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21887;

    // 0x180ae8092: mov rax, qword ptr [rbp - 0x30]
    rax = v21852;

    // 0x180ae80b8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7809;

    // 0x180ae8113: mov r8, r12
    r8 = v22976;

    // 0x180ae811d: mov rcx, r8
    rcx = v22994;

    // 0x180ae8124: mov r14, r8
    r14 = v22994;

    // 0x180ae8138: mov rdi, r12
    rdi = v22976;

    // 0x180ae8142: mov rcx, rdi
    rcx = v23034;

    // 0x180ae8149: mov rax, rdi
    rax = v23034;

    // 0x180ae8150: shr rax, cl
    rax = v23049;

    // 0x180ae815d: mov rsi, r12
    rsi = v22976;

    // 0x180ae8167: mov rcx, rsi
    rcx = v23074;

    // 0x180ae816e: mov rdx, rsi
    rdx = v23074;

    // 0x180ae8189: mov rcx, r12
    rcx = v23112;

    // 0x180ae8190: mov r10, r12
    r10 = v23112;

    // 0x180ae8207: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7809;

    // 0x180ae8221: mov rax, qword ptr [rbp - 0x80]
    rax = v22570;

    // 0x180ae8242: mov rdx, qword ptr [rbp - 0x40]
    rdx = v21753;

    // 0x180ae824e: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v8457;

    // 0x180ae8289: mov r13, rdx
    r13 = v23354;

    // 0x180ae8296: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v8530;

    // 0x180ae82e6: mov rsi, qword ptr [rbp - 0x218]
    rsi = v7538;

    // 0x180ae8320: mov rsi, qword ptr [rbp - 0x220]
    rsi = v8648;

    // 0x180ae838c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v21887;

    // 0x180ae83b3: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v8457;

    // 0x180ae83c0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v21852;

    // 0x180ae845e: mov rax, r14
    rax = v24093;

    // 0x180ae8468: mov rcx, rax
    rcx = v24111;

    // 0x180ae846f: mov rdi, rax
    rdi = v24111;

    // 0x180ae8483: mov r12, r14
    r12 = v24093;

    // 0x180ae848d: mov rcx, r12
    rcx = v24151;

    // 0x180ae8494: mov r8, r12
    r8 = v24151;

    // 0x180ae84a8: mov r11, r14
    r11 = v24093;

    // 0x180ae84b2: mov rcx, r11
    rcx = v24191;

    // 0x180ae84b9: mov r13, r11
    r13 = v24191;

    // 0x180ae84d4: mov rcx, r14
    rcx = v24229;

    // 0x180ae84db: mov rsi, r14
    rsi = v24229;

    // 0x180ae8564: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v21706;

    // 0x180ae8584: mov rdi, qword ptr [rbp - 0x280]
    rdi = v22616;

    // 0x180ae858e: mov rcx, qword ptr [rbp - 0x228]
    rcx = v5511;

    // 0x180ae8595: mov rsi, qword ptr [rbp - 0x240]
    rsi = v22555;

    // 0x180ae85c5: mov rax, qword ptr [rbp - 0x40]
    rax = v21753;

    // 0x180ae85dd: mov rax, qword ptr [rbp - 0x190]
    rax = v9833;

    // 0x180ae85e4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v21795;

    // 0x180ae85f7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21887;

    // 0x180ae861b: mov rax, qword ptr [rbp - 0x30]
    rax = v21852;

    // 0x180ae868e: mov rdi, rdx
    rdi = v24833;

    // 0x180ae8698: mov rcx, rdi
    rcx = v24851;

    // 0x180ae869f: mov r9, rdi
    r9 = v24851;

    // 0x180ae86b3: mov rbx, rdx
    rbx = v24833;

    // 0x180ae86bd: mov rcx, rbx
    rcx = v24891;

    // 0x180ae86c4: mov r10, rbx
    r10 = v24891;

    // 0x180ae86d8: mov r14, rdx
    r14 = v24833;

    // 0x180ae86e2: mov rcx, r14
    rcx = v24931;

    // 0x180ae86e9: mov r15, r14
    r15 = v24931;

    // 0x180ae8704: mov rcx, rdx
    rcx = v24969;

    // 0x180ae870b: mov r13, rdx
    r13 = v24969;

    // 0x180ae8715: mov r8, qword ptr [rbp - 0xf8]
    r8 = v10097;

    // 0x180ae87b8: mov rax, qword ptr [rbp - 0x80]
    rax = v22570;

    // 0x180ae87bc: mov rdx, qword ptr [rbp - 0x250]
    rdx = v10412;

    // 0x180ae880a: mov rax, qword ptr [rbp - 0x210]
    rax = v11324;

    // 0x180ae8811: mov rcx, qword ptr [rbp - 0x98]
    rcx = v21795;

    // 0x180ae8825: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21887;

    // 0x180ae884b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v21852;

    // 0x180ae88be: mov r9, r10
    r9 = v25559;

    // 0x180ae88c8: mov rcx, r9
    rcx = v25577;

    // 0x180ae88cf: mov rdi, r9
    rdi = v25577;

    // 0x180ae88e3: mov r8, r10
    r8 = v25559;

    // 0x180ae88ed: mov rcx, r8
    rcx = v25617;

    // 0x180ae88f4: mov r13, r8
    r13 = v25617;

    // 0x180ae8908: mov rdx, r10
    rdx = v25559;

    // 0x180ae8912: mov rcx, rdx
    rcx = v25657;

    // 0x180ae8919: mov r14, rdx
    r14 = v25657;

    // 0x180ae8920: shr r14, cl
    r14 = v25672;

    // 0x180ae8934: mov rcx, r10
    rcx = v25695;

    // 0x180ae893b: mov rsi, r10
    rsi = v25695;

    // 0x180ae8945: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11600;

    // 0x180ae8a03: mov rdx, qword ptr [rbp - 0x198]
    rdx = v12224;

    // 0x180ae8a2c: mov r10, qword ptr [rbp - 0x120]
    r10 = v12295;

    // 0x180ae8a33: mov rax, qword ptr [rbp - 0x1c0]
    rax = v23441;

    // 0x180ae8a3e: mov r9, qword ptr [rbp - 0xf8]
    r9 = v25174;

    // 0x180ae8a4c: mov rax, r10
    rax = v26011;

    // 0x180ae8a5f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v21753;

    // 0x180ae8a65: mov r12, qword ptr [rbp - 0x210]
    r12 = v11324;

    // 0x180ae8a75: mov r11, qword ptr [rbp - 0x2d0]
    r11 = v10384;

    // 0x180ae8a94: mov r8, qword ptr [rbp - 0x328]
    r8 = v9130;

    // 0x180ae8ae9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21887;

    // 0x180ae8b0b: mov r8, qword ptr [rbp - 0x198]
    r8 = v12224;

    // 0x180ae8b18: mov rsi, qword ptr [rbp - 0x30]
    rsi = v21852;

    // 0x180ae8b48: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12573;

    // 0x180ae8b61: mov r12, qword ptr [rbp - 0x68]
    r12 = v11600;

    // 0x180ae8bad: mov r11, r9
    r11 = v26532;

    // 0x180ae8bb7: mov rcx, r11
    rcx = v26550;

    // 0x180ae8bbe: mov r10, r11
    r10 = v26550;

    // 0x180ae8bd2: mov r13, r9
    r13 = v26532;

    // 0x180ae8bdc: mov rcx, r13
    rcx = v26590;

    // 0x180ae8be3: mov r15, r13
    r15 = v26590;

    // 0x180ae8bf7: mov rdi, r9
    rdi = v26532;

    // 0x180ae8c01: mov rcx, rdi
    rcx = v26630;

    // 0x180ae8c08: mov rsi, rdi
    rsi = v26630;

    // 0x180ae8c37: mov rcx, r9
    rcx = v26702;

    // 0x180ae8c3e: mov rdx, r9
    rdx = v26702;

    // 0x180ae8cce: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v21706;

    // 0x180ae8cd7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12573;

    // 0x180ae8ce5: mov rdi, rdx
    rdi = v26908;

    // 0x180ae8d39: mov rax, qword ptr [rbp - 0x40]
    rax = v21753;

    // 0x180ae8d68: mov rdx, qword ptr [rbp - 0x3c8]
    rdx = v13735;

    // 0x180ae8d71: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21887;

    // 0x180ae8d77: mov rsi, rdx
    rsi = v27105;

    // 0x180ae8d93: mov rax, qword ptr [rbp - 0x3d0]
    rax = v13773;

    // 0x180ae8d9c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v21852;

    // 0x180ae8da3: mov r9, rax
    r9 = v27169;

    // 0x180ae8e06: mov r9, rdx
    r9 = v27316;

    // 0x180ae8e10: mov rcx, r9
    rcx = v27334;

    // 0x180ae8e17: mov r10, r9
    r10 = v27334;

    // 0x180ae8e1e: shr r10, cl
    r10 = v27349;

    // 0x180ae8e2b: mov r8, rdx
    r8 = v27316;

    // 0x180ae8e35: mov rcx, r8
    rcx = v27374;

    // 0x180ae8e3c: mov r11, r8
    r11 = v27374;

    // 0x180ae8e46: mov rbx, rdx
    rbx = v27316;

    // 0x180ae8e5a: mov rcx, rbx
    rcx = v27414;

    // 0x180ae8e61: mov r15, rbx
    r15 = v27414;

    // 0x180ae8e7c: mov rcx, rdx
    rcx = v27452;

    // 0x180ae8e83: mov r12, rdx
    r12 = v27452;

    // 0x180ae8f2f: mov rax, qword ptr [rbp - 0x80]
    rax = v22570;

    // 0x180ae8f33: mov rdx, qword ptr [rbp - 0x158]
    rdx = v13281;

    // 0x180ae8f7f: mov rax, qword ptr [rbp - 0x1f8]
    rax = v14989;

    // 0x180ae8f86: mov rcx, qword ptr [rbp - 0x98]
    rcx = v21795;

    // 0x180ae8f9c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21887;

    // 0x180ae8fc4: mov rax, qword ptr [rbp - 0x30]
    rax = v21852;

    // 0x180ae8ff0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v15265;

    // 0x180ae9047: mov rsi, r12
    rsi = v28072;

    // 0x180ae905b: mov rcx, rsi
    rcx = v28090;

    // 0x180ae9062: mov r13, rsi
    r13 = v28090;

    // 0x180ae9076: mov r8, r12
    r8 = v28072;

    // 0x180ae9080: mov rcx, r8
    rcx = v28130;

    // 0x180ae9087: mov rax, r8
    rax = v28130;

    // 0x180ae909b: mov rdx, r12
    rdx = v28072;

    // 0x180ae90a5: mov rcx, rdx
    rcx = v28170;

    // 0x180ae90ac: mov r11, rdx
    r11 = v28170;

    // 0x180ae90c7: mov rcx, r12
    rcx = v28208;

    // 0x180ae90ce: mov r15, r12
    r15 = v28208;

    // 0x180ae9147: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v15265;

    // 0x180ae9181: mov rsi, qword ptr [rbp - 0x188]
    rsi = v16159;

    // 0x180ae91ae: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v15878;

    // 0x180ae91b5: mov rax, qword ptr [rbp - 0x1c0]
    rax = v23441;

    // 0x180ae91e9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v21753;

    // 0x180ae91ef: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v14989;

    // 0x180ae9221: mov rsi, qword ptr [rbp - 0x200]
    rsi = v16017;

    // 0x180ae924c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21887;

    // 0x180ae9279: mov rdx, qword ptr [rbp - 0x188]
    rdx = v16159;

    // 0x180ae9288: mov rcx, qword ptr [rbp - 0x30]
    rcx = v21852;

    // 0x180ae928e: mov rdi, rdx
    rdi = v28780;

    // 0x180ae931c: mov r10, r14
    r10 = v28974;

    // 0x180ae9326: mov rcx, r10
    rcx = v28992;

    // 0x180ae932d: mov r12, r10
    r12 = v28992;

    // 0x180ae9341: mov r8, r14
    r8 = v28974;

    // 0x180ae934b: mov rcx, r8
    rcx = v29032;

    // 0x180ae9352: mov r13, r8
    r13 = v29032;

    // 0x180ae9366: mov rdi, r14
    rdi = v28974;

    // 0x180ae9370: mov rcx, rdi
    rcx = v29072;

    // 0x180ae9377: mov rsi, rdi
    rsi = v29072;

    // 0x180ae93a6: mov rcx, r14
    rcx = v29144;

    // 0x180ae93ad: mov rdx, r14
    rdx = v29144;

    // 0x180ae943d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v21706;

    // 0x180ae949b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v27033;

    // 0x180ae94ae: mov rax, qword ptr [rbp - 0x40]
    rax = v21753;

    // 0x180ae94dd: mov rdx, qword ptr [rbp - 0x3c0]
    rdx = v17064;

    // 0x180ae94e6: mov rax, qword ptr [rbp - 0x20]
    rax = v21887;

    // 0x180ae94ec: mov rsi, rdx
    rsi = v29545;

    // 0x180ae950b: mov rdx, qword ptr [rbp - 0x298]
    rdx = v17230;

    // 0x180ae9515: mov rcx, qword ptr [rbp - 0x30]
    rcx = v21852;

    // 0x180ae951b: mov r9, rdx
    r9 = v29609;

    // 0x180ae957a: mov rsi, rdi
    rsi = v29762;

    // 0x180ae9584: mov rcx, rsi
    rcx = v29780;

    // 0x180ae958b: mov r9, rsi
    r9 = v29780;

    // 0x180ae959f: mov r11, rdi
    r11 = v29762;

    // 0x180ae95a9: mov rcx, r11
    rcx = v29820;

    // 0x180ae95b0: mov r10, r11
    r10 = v29820;

    // 0x180ae95c4: mov rdx, rdi
    rdx = v29762;

    // 0x180ae95ce: mov rcx, rdx
    rcx = v29860;

    // 0x180ae95d5: mov r13, rdx
    r13 = v29860;

    // 0x180ae95df: mov r14, qword ptr [rbp - 0x60]
    r14 = v17134;

    // 0x180ae9607: mov rcx, rdi
    rcx = v29932;

    // 0x180ae960e: mov rax, rdi
    rax = v29932;

    // 0x180ae96a2: mov rax, qword ptr [rbp - 0x80]
    rax = v22570;

    // 0x180ae96f3: mov r9, qword ptr [rbp - 0x98]
    r9 = v21795;

    // 0x180ae970c: mov rdx, qword ptr [rbp - 0x3b8]
    rdx = v18499;

    // 0x180ae9715: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21887;

    // 0x180ae971b: mov rdi, rdx
    rdi = v30285;

    // 0x180ae9737: mov rax, qword ptr [rbp - 0x290]
    rax = v18537;

    // 0x180ae9740: mov rdx, qword ptr [rbp - 0x30]
    rdx = v21852;

    // 0x180ae9747: mov r8, rax
    r8 = v30349;

    // 0x180ae9765: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v18415;

    // 0x180ae97c2: mov rdi, r11
    rdi = v30523;

    // 0x180ae97cc: mov rcx, rdi
    rcx = v30541;

    // 0x180ae97d3: mov r15, rdi
    r15 = v30541;

    // 0x180ae97da: shr r15, cl
    r15 = v30556;

    // 0x180ae97e7: mov r13, r11
    r13 = v30523;

    // 0x180ae97f1: mov rcx, r13
    rcx = v30581;

    // 0x180ae97f8: mov r8, r13
    r8 = v30581;

    // 0x180ae980c: mov rdx, r11
    rdx = v30523;

    // 0x180ae9816: mov rcx, rdx
    rcx = v30621;

    // 0x180ae981d: mov rax, rdx
    rax = v30621;

    // 0x180ae9824: shr rax, cl
    rax = v30636;

    // 0x180ae9838: mov rcx, r11
    rcx = v30659;

    // 0x180ae983f: mov rsi, r11
    rsi = v30659;

    // 0x180ae98b6: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v18415;

    // 0x180ae990e: mov rcx, rdx
    rcx = v30809;

    // 0x180ae9914: mov rsi, qword ptr [rbp - 0x130]
    rsi = v19301;

    // 0x180ae991b: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v23441;

    // 0x180ae9925: mov rdi, qword ptr [rbp - 0x60]
    rdi = v30103;

    // 0x180ae9947: mov r13, qword ptr [rbp - 0x40]
    r13 = v21753;

    // 0x180ae994e: mov r14, qword ptr [rbp - 0x148]
    r14 = v18486;

    // 0x180ae9960: mov r8, qword ptr [rbp - 0x140]
    r8 = v17697;

    // 0x180ae998f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v19438;

    // 0x180ae99b4: mov r12, rcx
    r12 = v30916;

    // 0x180ae99c7: mov r10, qword ptr [rbp - 0x20]
    r10 = v21887;

    // 0x180ae9a06: mov r8, qword ptr [rbp - 0x30]
    r8 = v21852;

    // 0x180ae9a6c: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v21629;

    // 0x180ae9a85: mov rdi, rdx
    rdi = v31382;

    // 0x180ae9a8f: mov rcx, rdi
    rcx = v31417;

    // 0x180ae9a96: mov r8, rdi
    r8 = v31417;

    // 0x180ae9aa0: mov rcx, qword ptr [rbp - 0x348]
    rcx = v5041;

    // 0x180ae9aa7: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v21646;

    // 0x180ae9ac3: mov r9, rdx
    r9 = v31382;

    // 0x180ae9acd: mov rcx, r9
    rcx = v31483;

    // 0x180ae9ad4: mov rsi, r9
    rsi = v31483;

    // 0x180ae9aff: mov r9, rdx
    r9 = v31382;

    // 0x180ae9b09: mov rcx, r9
    rcx = v31550;

    // 0x180ae9b10: mov r10, r9
    r10 = v31550;

    // 0x180ae9b42: mov rcx, rdx
    rcx = v31615;

    // 0x180ae9b49: mov r10, rdx
    r10 = v31615;

    // 0x180ae9b6d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v19708;

    // 0x180ae9b8d: mov r9, r12
    r9 = v31114;

    // 0x180ae9bc7: mov rax, qword ptr [rbp - 0xd0]
    rax = v21706;

    // 0x180ae9bfa: mov r9, qword ptr [rbp - 0xd8]
    r9 = v30179;

    // 0x180ae9c01: mov rax, qword ptr [rbp - 0x80]
    rax = v30160;

    // 0x180ae9c2d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v30129;

    // 0x180ae9c34: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v17723;

    // 0x180ae9c55: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v29473;

    // 0x180ae9c64: mov rcx, qword ptr [rbp - 0x90]
    rcx = v27013;

    // 0x180ae9c6f: or rsi, rcx
    rsi = v32032;

    // 0x180ae9c7f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v27000;

    // 0x180ae9c8a: or rcx, rsi
    rcx = v32057;

    // 0x180ae9c9a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v29442;

    // 0x180ae9ca5: or rsi, rcx
    rsi = v32082;

    // 0x180ae9cb5: mov rsi, r10
    rsi = v32003;

    // 0x180ae9cbc: or rcx, rsi
    rcx = v32107;

    // 0x180ae9cbf: mov rsi, rcx
    rsi = v32114;

    // 0x180ae9cc2: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v24474;

    // 0x180ae9cea: mov rdi, rsi
    rdi = v32121;

    // 0x180ae9ced: mov r13, rsi
    r13 = v32121;

    // 0x180ae9cf7: mov rsi, qword ptr [rbp - 0x260]
    rsi = v5106;

    // 0x180ae9cfe: add rdi, rsi
    rdi = v32210;

    // 0x180ae9d05: mov rdx, qword ptr [rbp - 0x330]
    rdx = v5093;

    // 0x180ae9d1b: mov rbx, qword ptr [rbp - 0x248]
    rbx = v23705;

    // 0x180ae9d26: mov r11, qword ptr [rbp - 0x220]
    r11 = v23684;

    // 0x180ae9d60: mov rcx, qword ptr [rbp - 0x88]
    rcx = v12560;

    // 0x180ae9d75: sub rdi, rdx
    rdi = v32212;

    // 0x180ae9d7f: sbb r9, rax
    r9 = v32233;

    // 0x180ae9d82: mov rax, qword ptr [rbp - 0x2e0]
    rax = v5484;

    // 0x180ae9d8b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v21753;

    // 0x180ae9df3: mov rax, qword ptr [rbp - 0x1b0]
    rax = v23499;

    // 0x180ae9e3e: mov rax, qword ptr [rbp - 0x2e0]
    rax = v32405;

    // 0x180ae9e5a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v27000;

    // 0x180ae9e6d: mov rax, qword ptr [rbp - 0xa0]
    rax = v29442;

    // 0x180ae9e94: mov rdi, qword ptr [rbp - 0x90]
    rdi = v27013;

    // 0x180ae9e9b: mov rbx, rdi
    rbx = v32763;

    // 0x180ae9ea2: or r8, rbx
    r8 = v32767;

    // 0x180ae9eb2: mov r8, rsi
    r8 = v32700;

    // 0x180ae9eb9: or rbx, r8
    rbx = v32792;

    // 0x180ae9ec9: mov r8, rax
    r8 = v32713;

    // 0x180ae9ed0: or r14, r8
    r14 = v32817;

    // 0x180ae9ed3: mov r15, qword ptr [rbp - 0x330]
    r15 = v5093;

    // 0x180ae9eda: mov r8, r15
    r8 = v32831;

    // 0x180ae9ee1: mov rbx, r10
    rbx = v32003;

    // 0x180ae9ee8: add rbx, r8
    rbx = v32835;

    // 0x180ae9f34: or rdx, rdi
    rdx = v32943;

    // 0x180ae9f48: or r10, rsi
    r10 = v32973;

    // 0x180ae9f5c: or rdx, rax
    rdx = v32996;

    // 0x180ae9f5f: mov rax, qword ptr [rbp - 0x28]
    rax = v31960;

    // 0x180ae9f81: or rsi, rax
    rsi = v33047;

    // 0x180ae9f8b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v32212;

    // 0x180ae9f96: mov rdi, qword ptr [rbp - 0x50]
    rdi = v32313;

    // 0x180ae9f9a: mov rax, rdi
    rax = v33085;

    // 0x180ae9f9d: sbb rax, qword ptr [rbp - 0x20]
    rax = v33087;

    // 0x180ae9fab: mov rax, qword ptr [rbp - 0x2a8]
    rax = v21575;

    // 0x180ae9fba: mov r15, qword ptr [rbp - 0x338]
    r15 = v2831;

    // 0x180ae9fc4: mov rcx, qword ptr [rbp - 0x288]
    rcx = v21606;

    // 0x180ae9fd6: mov rax, qword ptr [rbp - 0xa8]
    rax = v32376;

    // 0x180ae9fe0: sbb rdi, r9
    rdi = v33085;

    // 0x180ae9fe3: sbb r8, rsi
    r8 = v33129;

    // 0x180ae9fea: mov rcx, qword ptr [rbp - 0x3d8]
    rcx = v4989;

    // 0x180ae9ff1: mov rsi, rax
    rsi = v33144;

    // 0x180ae9ff4: sub rsi, rcx
    rsi = v33179;

    // 0x180ae9ff7: mov rax, qword ptr [rbp - 0x3e0]
    rax = v4976;

    // 0x180ae9ffe: sbb r9, rax
    r9 = v33137;

    // 0x180aea001: add r9, r8
    r9 = v33170;

    // 0x180aea004: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v21664;

    // 0x180aea013: add rsi, rcx
    rsi = v33177;

    // 0x180aea021: mov rdi, qword ptr [rbp - 0x30]
    rdi = v31393;

    // 0x180aea025: mov rcx, rdi
    rcx = v33255;

    // 0x180aea028: mov rax, qword ptr [rbp - 0x3e8]
    rax = v5002;

    // 0x180aea02f: sub rcx, rax
    rcx = t96;

    // 0x180aea032: mov r12, qword ptr [rbp - 0x2d8]
    r12 = v4742;

    // 0x180aea03d: add rcx, rax
    rcx = v33259;

    // 0x180aea044: mov r9, qword ptr [rbp - 0x278]
    r9 = v3639;

    // 0x180aea04b: mov rdx, r9
    rdx = v33294;

    // 0x180aea04e: mov r13, qword ptr [rbp - 0x2e8]
    r13 = v4008;

    // 0x180aea055: or rdx, r13
    rdx = v33298;

    // 0x180aea058: or rdx, qword ptr [rbp - 0x400]
    rdx = v4813;

    // 0x180aea05f: mov rax, qword ptr [rbp - 0x230]
    rax = v2848;

    // 0x180aea06e: mov rsi, rdi
    rsi = v33255;

    // 0x180aea071: mov r11, rdi
    r11 = v33255;

    // 0x180aea077: mov rcx, qword ptr [rbp - 0x448]
    rcx = v2833;

    // 0x180aea07e: mov rax, qword ptr [rbp - 0x350]
    rax = v4047;

    // 0x180aea085: sub rcx, rax
    rcx = t97;

    // 0x180aea08c: sub rsi, rax
    rsi = t98;

    // 0x180aea08f: sub rsi, rcx
    rsi = v33360;

    // 0x180aea092: add rcx, rax
    rcx = v33346;

    // 0x180aea099: add rsi, rcx
    rsi = v33376;

    // 0x180aea0a0: mov rcx, qword ptr [rbp - 0x3f8]
    rcx = v5015;

    // 0x180aea0a7: mov rsi, rcx
    rsi = v33407;

    // 0x180aea0aa: mov rdi, qword ptr [rbp - 0x3f0]
    rdi = v5134;

    // 0x180aea0b1: sub rcx, rdi
    rcx = t99;

    // 0x180aea0b4: mov rbx, qword ptr [rbp - 0x268]
    rbx = v21726;

    // 0x180aea0bf: add rcx, rdi
    rcx = v33411;

    // 0x180aea0de: mov rcx, qword ptr [rbp - 0x340]
    rcx = v5067;

    // 0x180aea0e5: mov r14, qword ptr [rbp - 0x408]
    r14 = v5054;

    // 0x180aea0ec: xor rcx, r14
    rcx = t100;

    // 0x180aea0ef: sub rsi, rcx
    rsi = t101;

    // 0x180aea0f6: lea r10, [r9 + rcx]
    r10 = v33451;

    // 0x180aea0fa: sub rdi, r10
    rdi = t102;

    // 0x180aea105: sub r8, r10
    r8 = t103;

    // 0x180aea108: add r10, rdi
    r10 = v33470;

    // 0x180aea10b: sub r8, rdi
    r8 = v33484;

    // 0x180aea10e: add rdi, r9
    rdi = v33466;

    // 0x180aea111: sub rsi, rdi
    rsi = v33458;

    // 0x180aea118: add r10, r8
    r10 = v33492;

    // 0x180aea11b: sub rsi, r8
    rsi = v33516;

    // 0x180aea11e: mov rdi, qword ptr [rbp - 0x420]
    rdi = v4795;

    // 0x180aea125: or rdi, r12
    rdi = v33269;

    // 0x180aea12c: add rsi, r10
    rsi = v33528;

    // 0x180aea136: mov rsi, qword ptr [rbp - 0x418]
    rsi = v4874;

    // 0x180aea144: mov rsi, r11
    rsi = v33335;

    // 0x180aea147: sub rsi, rax
    rsi = t98;

    // 0x180aea14e: add rsi, rax
    rsi = v33346;

    // 0x180aea162: mov rsi, qword ptr [rbp - 0x410]
    rsi = v5028;

    // 0x180aea171: add r11, rsi
    r11 = v33624;

    // 0x180aea17e: mov rax, qword ptr [rbp - 0x348]
    rax = v5041;

    // 0x180aea185: and rsi, rax
    rsi = t104;

    // 0x180aea188: mov rdi, qword ptr [rbp - 0x88]
    rdi = v32356;

    // 0x180aea18f: lea rsi, [rdi + rsi*2]
    rsi = t105;

    // 0x180aea19d: lea rdi, [rax + rbx]
    rdi = t106;

    // 0x180aea1a1: mov r9, rdi
    r9 = v33659;

    // 0x180aea1a4: sub rdi, rsi
    rdi = t107;

    // 0x180aea1b1: and r9, r8
    r9 = t108;

    // 0x180aea1b4: mov rsi, rax
    rsi = v33644;

    // 0x180aea1b7: shr rsi, 0x24
    rsi = t109;

    // 0x180aea1bb: mov r10, rax
    r10 = v33644;

    // 0x180aea1be: shr r10, 0x23
    r10 = t110;

    // 0x180aea1c2: and r10d, 0x44444ad
    r10 = t111;

    // 0x180aea1cc: adc esi, 0
    rsi = t112;

    // 0x180aea1cf: and rdi, r8
    rdi = t113;

    // 0x180aea1d5: sbb esi, r10d
    rsi = t114;

    // 0x180aea1df: add esi, 0x2222256
    rsi = t115;

    // 0x180aea1e5: shl rsi, 0x24
    rsi = t116;

    // 0x180aea1e9: or rsi, rdi
    rsi = t117;

    // 0x180aea1ec: mov rdi, rsi
    rdi = v33774;

    // 0x180aea1ef: sub rdi, rax
    rdi = t118;

    // 0x180aea1f6: add rdi, rax
    rdi = v33644;

    // 0x180aea200: sub r14, rcx
    r14 = t119;

    // 0x180aea211: mov r8, qword ptr [rbp - 0x230]
    r8 = v2848;

    // 0x180aea21b: sub rdx, rcx
    rdx = t120;

    // 0x180aea21e: add rcx, r14
    rcx = v33451;

    // 0x180aea221: sub rdx, r14
    rdx = v33837;

    // 0x180aea22e: add rdi, rdx
    rdi = t121;

    // 0x180aea235: add rdi, rcx
    rdi = v33845;

    // 0x180aea24c: mov rax, qword ptr [rbp - 0x340]
    rax = v5067;

    // 0x180aea253: sub rcx, rax
    rcx = t122;

    // 0x180aea260: add rdx, rcx
    rdx = t123;

    // 0x180aea267: add rdx, rax
    rdx = v33903;

    // 0x180aea271: mov rax, qword ptr [rbp - 0x428]
    rax = v5080;

    // 0x180aea278: sub rsi, rax
    rsi = t124;

    // 0x180aea27f: add rsi, rax
    rsi = v33946;

    // 0x180aea293: mov rdx, qword ptr [rbp - 0x278]
    rdx = v3639;

    // 0x180aea29e: mov rsi, qword ptr [rbp - 0x378]
    rsi = v2846;

    // 0x180aea2c5: add rdi, rsi
    rdi = v33987;

    // 0x180aea2c8: mov r8, r10
    r8 = v34001;

    // 0x180aea2cb: sub r8, rsi
    r8 = v34013;

    // 0x180aea2ce: mov rdx, rsi
    rdx = v33987;

    // 0x180aea2d1: mov rsi, qword ptr [rbp - 0x450]
    rsi = v3682;

    // 0x180aea2e3: add rdx, rsi
    rdx = v34025;

    // 0x180aea30c: mov rdx, qword ptr [rbp - 0x2c8]
    rdx = v21278;

    // 0x180aea316: mov rax, qword ptr [rbp - 0x358]
    rax = v4762;

    // 0x180aea321: add r9, rdx
    r9 = v34061;

    // 0x180aea324: mov rdx, qword ptr [rbp - 0x208]
    rdx = v21347;

    // 0x180aea32b: sub rdx, r9
    rdx = t125;

    // 0x180aea338: add rsi, rdx
    rsi = t126;

    // 0x180aea33b: mov rdx, qword ptr [rbp - 0x360]
    rdx = v4440;

    // 0x180aea346: or rdx, rax
    rdx = v34071;

    // 0x180aea349: add r11, r8
    r11 = v34049;

    // 0x180aea34c: mov r12, qword ptr [rbp - 0x270]
    r12 = v3952;

    // 0x180aea357: add rbx, r8
    rbx = v34055;

    // 0x180aea35a: sub rbx, r11
    rbx = v34132;

    // 0x180aea361: sub r10, r11
    r10 = v34001;

    // 0x180aea364: sub r10, rbx
    r10 = v34152;

    // 0x180aea367: mov r14, r10
    r14 = v34160;

    // 0x180aea36e: sub r10, r14
    r10 = v34160;

    // 0x180aea37b: add r15, r10
    r15 = v34182;

    // 0x180aea37e: add r8, qword ptr [rbp - 0x2b0]
    r8 = v20845;

    // 0x180aea385: add rdi, r11
    rdi = v34128;

    // 0x180aea388: sub r8, r11
    r8 = v34192;

    // 0x180aea38b: add rdi, rbx
    rdi = v34148;

    // 0x180aea38e: sub r8, rbx
    r8 = v34208;

    // 0x180aea391: add rdi, r14
    rdi = v34170;

    // 0x180aea394: sub r8, r14
    r8 = v34224;

    // 0x180aea397: mov rax, qword ptr [rbp - 0x370]
    rax = v4775;

    // 0x180aea3a2: add rdi, r15
    rdi = v34250;

    // 0x180aea3a5: sub r8, r15
    r8 = v34240;

    // 0x180aea3a8: mov r14, qword ptr [rbp - 0x2d8]
    r14 = v4742;

    // 0x180aea3b3: add r8, rdi
    r8 = v34254;

    // 0x180aea3b6: mov r11, qword ptr [rbp - 0x338]
    r11 = v2831;

    // 0x180aea3c4: mov rdi, qword ptr [rbp - 0x440]
    rdi = v4374;

    // 0x180aea3d5: imul r8, rdi
    r8 = t127;

    // 0x180aea3dd: add r8, rdi
    r8 = v34297;

    // 0x180aea3e7: mov rdi, qword ptr [rbp - 0x430]
    rdi = v4910;

    // 0x180aea3ff: mov r10, qword ptr [rbp - 0x368]
    r10 = v4950;

    // 0x180aea40d: add rsi, r9
    rsi = v34077;

    // 0x180aea420: mov r9, r10
    r9 = v34343;

    // 0x180aea423: sub r9, r8
    r9 = v34383;

    // 0x180aea437: add r10, r8
    r10 = v34353;

    // 0x180aea444: sub r8, r10
    r8 = v34415;

    // 0x180aea44b: add r8, r10
    r8 = v34407;

    // 0x180aea458: sub r9, r8
    r9 = v34437;

    // 0x180aea465: add r10, r8
    r10 = v34447;

    // 0x180aea46c: add r10, r9
    r10 = v34449;

    // 0x180aea48e: add r9, r8
    r9 = v34486;

    // 0x180aea4a9: add r10, r8
    r10 = v34502;

    // 0x180aea4b0: add r10, r9
    r10 = v34504;

    // 0x180aea4d2: add r9, r8
    r9 = v34541;

    // 0x180aea4ed: add r10, r8
    r10 = v34557;

    // 0x180aea4f4: add r10, r9
    r10 = v34559;

    // 0x180aea50f: mov r15, rax
    r15 = v34248;

    // 0x180aea512: add r8, rdi
    r8 = v34592;

    // 0x180aea526: add rsi, rcx
    rsi = v34625;

    // 0x180aea52d: sub rcx, rsi
    rcx = v33983;

    // 0x180aea53a: add rdi, rcx
    rdi = v34647;

    // 0x180aea541: sub rcx, rdi
    rcx = v34639;

    // 0x180aea54e: add r8, rcx
    r8 = v34669;

    // 0x180aea555: sub rcx, r8
    rcx = v34661;

    // 0x180aea562: add rax, rcx
    rax = v34691;

    // 0x180aea569: sub rcx, rax
    rcx = v34683;

    // 0x180aea576: add rdx, rcx
    rdx = v34713;

    // 0x180aea57d: add rsi, qword ptr [rbp - 0x438]
    rsi = v4931;

    // 0x180aea584: add rsi, rdi
    rsi = v34727;

    // 0x180aea587: add rsi, r8
    rsi = v34735;

    // 0x180aea58a: add rsi, rax
    rsi = v34743;

    // 0x180aea58d: add rsi, rdx
    rsi = v34751;

    // 0x180aea5a0: mov r12, r11
    r12 = v34284;

    // 0x180aea5aa: pop rbp
    rbp = v2057;

    // 0x180403346: mov rsp, r12
    rsp = v34785;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v33116;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v33275;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v33388;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v33557;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v33576;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v33603;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v33795;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v33875;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v33927;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v33960;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v34276;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v34309;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v34328;

    // 0x180185c29: mov r15, rdx
    r15 = v34829;

    // 0x180185c2c: mov r8, rcx
    r8 = v34827;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v34995;

    // 0x180185c78: imul rax, rdx
    rax = t128;

    // 0x180185c7c: mov rbp, rax
    rbp = v35015;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t129;

    // 0x180185c83: mov rcx, rax
    rcx = v35015;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t130;

    // 0x180185c8a: shr rbp, cl
    rbp = t131;

    // 0x180185ca1: xor rbp, rax
    rbp = t132;

    // 0x180185cae: imul rbp, rdx
    rbp = t133;

    // 0x180185cb2: xor rbp, r15
    rbp = t134;

    // 0x180185e2a: imul rax, rbp
    rax = t135;

    // 0x180185e2e: xor r14, r15
    r14 = t136;

    // 0x180185e31: xor r14, rax
    r14 = t137;

    // 0x180185e34: imul rsi, rbp
    rsi = t138;

    // 0x180185e38: xor rbx, r15
    rbx = t139;

    // 0x180185e3b: xor rbx, rsi
    rbx = t140;

    // 0x180185e3e: imul rdi, rbp
    rdi = t141;

    // 0x180185e42: xor rdi, r10
    rdi = t142;

    // 0x180185e45: imul r12, rbp
    r12 = t143;

    // 0x180185e50: neg r12
    r12 = t144;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t145;

    // 0x180185e6c: neg rax
    rax = t146;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t147;

    // 0x180185e88: neg rax
    rax = t148;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t149;

    // 0x180185e9a: neg r13
    r13 = t150;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t151;

    // 0x180185eac: sub rax, r9
    rax = t152;

    // 0x180185eaf: mov r8, r14
    r8 = v35098;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee7f = t160;
    *(uint8_t*)0x7fff001fee7e = t161;
    *(uint8_t*)0x7fff001fee7d = t162;
    *(uint8_t*)0x7fff001fee7c = t163;
    *(uint8_t*)0x7fff001fee7b = t164;
    *(uint8_t*)0x7fff001fee7a = t165;
    *(uint8_t*)0x7fff001fee79 = t166;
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
    *(uint8_t*)0x7fff001fee27 = t167;
    *(uint8_t*)0x7fff001fee26 = t168;
    *(uint8_t*)0x7fff001fee25 = t169;
    *(uint8_t*)0x7fff001fee24 = t170;
    *(uint8_t*)0x7fff001fee23 = t171;
    *(uint8_t*)0x7fff001fee22 = t172;
    *(uint8_t*)0x7fff001fee21 = t173;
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
    *(uint8_t*)0x7fff001feebf = t174;
    *(uint8_t*)0x7fff001feebe = t175;
    *(uint8_t*)0x7fff001feebd = t176;
    *(uint8_t*)0x7fff001feebc = t177;
    *(uint8_t*)0x7fff001feebb = t178;
    *(uint8_t*)0x7fff001feeba = t179;
    *(uint8_t*)0x7fff001feeb9 = t180;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t181;
    *(uint8_t*)0x7fff001feec6 = t182;
    *(uint8_t*)0x7fff001feec5 = t183;
    *(uint8_t*)0x7fff001feec4 = t184;
    *(uint8_t*)0x7fff001feec3 = t185;
    *(uint8_t*)0x7fff001feec2 = t186;
    *(uint8_t*)0x7fff001feec1 = t187;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t188;
    *(uint8_t*)0x7fff001feee6 = t189;
    *(uint8_t*)0x7fff001feee5 = t190;
    *(uint8_t*)0x7fff001feee4 = t191;
    *(uint8_t*)0x7fff001feee3 = t192;
    *(uint8_t*)0x7fff001feee2 = t193;
    *(uint8_t*)0x7fff001feee1 = t194;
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
    *(uint8_t*)0x7fff001feeff = t195;
    *(uint8_t*)0x7fff001feefe = t196;
    *(uint8_t*)0x7fff001feefd = t197;
    *(uint8_t*)0x7fff001feefc = t198;
    *(uint8_t*)0x7fff001feefb = t199;
    *(uint8_t*)0x7fff001feefa = t200;
    *(uint8_t*)0x7fff001feef9 = t201;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t202;
    *(uint8_t*)0x7fff001fef0e = t203;
    *(uint8_t*)0x7fff001fef0d = t204;
    *(uint8_t*)0x7fff001fef0c = t205;
    *(uint8_t*)0x7fff001fef0b = t206;
    *(uint8_t*)0x7fff001fef0a = t207;
    *(uint8_t*)0x7fff001fef09 = t208;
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
    *(uint8_t*)0x7fff001fef37 = t209;
    *(uint8_t*)0x7fff001fef36 = t210;
    *(uint8_t*)0x7fff001fef35 = t211;
    *(uint8_t*)0x7fff001fef34 = t212;
    *(uint8_t*)0x7fff001fef33 = t213;
    *(uint8_t*)0x7fff001fef32 = t214;
    *(uint8_t*)0x7fff001fef31 = t215;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t223;
    *(uint8_t*)0x7fff001fef7e = t224;
    *(uint8_t*)0x7fff001fef7d = t225;
    *(uint8_t*)0x7fff001fef7c = t226;
    *(uint8_t*)0x7fff001fef7b = t227;
    *(uint8_t*)0x7fff001fef7a = t228;
    *(uint8_t*)0x7fff001fef79 = t229;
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
    *(uint8_t*)0x7fff001fefbf = t230;
    *(uint8_t*)0x7fff001fefbe = t231;
    *(uint8_t*)0x7fff001fefbd = t232;
    *(uint8_t*)0x7fff001fefbc = t233;
    *(uint8_t*)0x7fff001fefbb = t234;
    *(uint8_t*)0x7fff001fefba = t235;
    *(uint8_t*)0x7fff001fefb9 = t236;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b3c2b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c9c84: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c9c92: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800c9ca4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1800c9cb6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1800c9ccb: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180ae46d8: push rbp
    *(uint8_t*)0x7fff001fee37 = t230;
    *(uint8_t*)0x7fff001fee36 = t231;
    *(uint8_t*)0x7fff001fee35 = t232;
    *(uint8_t*)0x7fff001fee34 = t233;
    *(uint8_t*)0x7fff001fee33 = t234;
    *(uint8_t*)0x7fff001fee32 = t235;
    *(uint8_t*)0x7fff001fee31 = t236;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ae46eb: mov qword ptr [rbp - 0x448], rsi
    *(uint8_t*)0x7fff001fe9ef = t237;
    *(uint8_t*)0x7fff001fe9ee = t238;
    *(uint8_t*)0x7fff001fe9ed = t239;
    *(uint8_t*)0x7fff001fe9ec = t240;
    *(uint8_t*)0x7fff001fe9eb = t241;
    *(uint8_t*)0x7fff001fe9ea = t242;
    *(uint8_t*)0x7fff001fe9e9 = t243;
    *(uint64_t*)0x7fff001fe9e8 = v2833;

    // 0x180ae470e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xab33e3a9d9800728;

    // 0x180ae4717: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2867;

    // 0x180ae479e: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x180ae47f8: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3017;

    // 0x180ae4821: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x6c;
    *(uint8_t*)0x7fff001fec66 = 0x20;
    *(uint8_t*)0x7fff001fec65 = 0xba;
    *(uint8_t*)0x7fff001fec64 = 0x83;
    *(uint8_t*)0x7fff001fec63 = 0x4d;
    *(uint8_t*)0x7fff001fec62 = 0xb5;
    *(uint8_t*)0x7fff001fec61 = 0xdb;
    *(uint64_t*)0x7fff001fec60 = v3062;

    // 0x180ae483f: mov dword ptr [rbp - 0x1e0], edx
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180ae4880: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1fb83e83d49782cd;

    // 0x180ae48e9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3388;

    // 0x180ae4905: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3429;

    // 0x180ae4919: mov qword ptr [rbp - 0x378], r9
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v2846;

    // 0x180ae4942: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x80;
    *(uint8_t*)0x7fff001fec6e = 0x91;
    *(uint8_t*)0x7fff001fec6d = 0x7c;
    *(uint8_t*)0x7fff001fec6c = 0x16;
    *(uint8_t*)0x7fff001fec6b = 0xdd;
    *(uint8_t*)0x7fff001fec6a = 0x9f;
    *(uint8_t*)0x7fff001fec69 = 0x1c;
    *(uint64_t*)0x7fff001fec68 = v3331;

    // 0x180ae499e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcd9c30ce36e62bd6;

    // 0x180ae49af: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3639;

    // 0x180ae49c2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfec9fffe3fde70d6;

    // 0x180ae4a3a: mov qword ptr [rbp - 0x450], r15
    *(uint8_t*)0x7fff001fe9e7 = 0xa3;
    *(uint8_t*)0x7fff001fe9e6 = 0x5b;
    *(uint8_t*)0x7fff001fe9e5 = 0xe0;
    *(uint8_t*)0x7fff001fe9e4 = 0x4d;
    *(uint8_t*)0x7fff001fe9e3 = 0x2b;
    *(uint8_t*)0x7fff001fe9e2 = 0x88;
    *(uint8_t*)0x7fff001fe9e1 = 0x84;
    *(uint64_t*)0x7fff001fe9e0 = v3682;

    // 0x180ae4ac1: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3952;

    // 0x180ae4ad2: mov qword ptr [rbp - 0x268], rax
    *(uint64_t*)0x7fff001febc8 = v3972;

    // 0x180ae4ae8: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v4008;

    // 0x180ae4afc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe20be3628089a43e;

    // 0x180ae4b85: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = t244;
    *(uint8_t*)0x7fff001feae6 = t245;
    *(uint8_t*)0x7fff001feae5 = t246;
    *(uint8_t*)0x7fff001feae4 = t247;
    *(uint8_t*)0x7fff001feae3 = t248;
    *(uint8_t*)0x7fff001feae2 = t249;
    *(uint8_t*)0x7fff001feae1 = t250;
    *(uint64_t*)0x7fff001feae0 = v4047;

    // 0x180ae4bb1: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = t251;
    *(uint8_t*)0x7fff001fec76 = t252;
    *(uint8_t*)0x7fff001fec75 = t253;
    *(uint8_t*)0x7fff001fec74 = t254;
    *(uint8_t*)0x7fff001fec73 = t255;
    *(uint8_t*)0x7fff001fec72 = t256;
    *(uint8_t*)0x7fff001fec71 = t257;
    *(uint64_t*)0x7fff001fec70 = v4158;

    // 0x180ae4c07: mov qword ptr [rbp - 0x230], r12
    *(uint8_t*)0x7fff001fec07 = 0x1b;
    *(uint8_t*)0x7fff001fec06 = 0x2b;
    *(uint8_t*)0x7fff001fec05 = 0x52;
    *(uint8_t*)0x7fff001fec04 = 0x7a;
    *(uint8_t*)0x7fff001fec03 = 0xab;
    *(uint8_t*)0x7fff001fec02 = 0xa0;
    *(uint8_t*)0x7fff001fec01 = 0xe2;
    *(uint64_t*)0x7fff001fec00 = v2848;

    // 0x180ae4c27: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = t258;
    *(uint8_t*)0x7fff001fe9f6 = t259;
    *(uint8_t*)0x7fff001fe9f5 = t260;
    *(uint8_t*)0x7fff001fe9f4 = t261;
    *(uint8_t*)0x7fff001fe9f3 = t262;
    *(uint8_t*)0x7fff001fe9f2 = t263;
    *(uint8_t*)0x7fff001fe9f1 = t264;
    *(uint64_t*)0x7fff001fe9f0 = v4374;

    // 0x180ae4c67: mov qword ptr [rbp - 0x360], r12
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v4440;

    // 0x180ae4cbb: cmp r11, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x180ae4d00: cmp r15, rcx
    *(bytes<0>*)<sym> = t266;

    // 0x180ae4d3a: mov ecx, r15d
    *(bytes<0>*)<sym> = t267;

    // 0x180ae4d49: cmp r14, r9
    *(bytes<0>*)<sym> = t268;

    // 0x180ae4d5e: movzx ecx, cl
    *(bytes<0>*)<sym> = t269;
    *(bytes<0>*)<sym> = t270;

    // 0x180ae4d6c: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v4742;

    // 0x180ae4d76: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v4762;

    // 0x180ae4d81: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v4775;

    // 0x180ae4d8e: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v4795;

    // 0x180ae4d9c: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v4813;

    // 0x180ae4de1: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v4874;

    // 0x180ae4df5: mov qword ptr [rbp - 0x338], r13
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xee;
    *(uint64_t*)0x7fff001feaf8 = v2831;

    // 0x180ae4e04: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v4910;

    // 0x180ae4e21: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x1;
    *(uint8_t*)0x7fff001fe9fb = 0x7f;
    *(uint8_t*)0x7fff001fe9fa = 0xff;
    *(uint8_t*)0x7fff001fe9f9 = 0xb6;
    *(uint64_t*)0x7fff001fe9f8 = v4931;

    // 0x180ae4e2c: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x21;
    *(uint8_t*)0x7fff001feace = 0xc0;
    *(uint8_t*)0x7fff001feacd = 0xbc;
    *(uint8_t*)0x7fff001feacc = 0x28;
    *(uint8_t*)0x7fff001feacb = 0x30;
    *(uint8_t*)0x7fff001feaca = 0x62;
    *(uint8_t*)0x7fff001feac9 = 0x95;
    *(uint64_t*)0x7fff001feac8 = v4950;

    // 0x180ae4e37: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t271;
    *(uint8_t*)0x7fff001fec7e = t272;
    *(uint8_t*)0x7fff001fec7d = t273;
    *(uint8_t*)0x7fff001fec7c = t274;
    *(uint8_t*)0x7fff001fec7b = t275;
    *(uint8_t*)0x7fff001fec7a = t276;
    *(uint8_t*)0x7fff001fec79 = t277;
    *(uint64_t*)0x7fff001fec78 = v4963;

    // 0x180ae4e42: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v4976;

    // 0x180ae4e4d: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v4989;

    // 0x180ae4e58: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = t278;
    *(uint8_t*)0x7fff001fea4e = t279;
    *(uint8_t*)0x7fff001fea4d = t280;
    *(uint8_t*)0x7fff001fea4c = t281;
    *(uint8_t*)0x7fff001fea4b = t282;
    *(uint8_t*)0x7fff001fea4a = t283;
    *(uint8_t*)0x7fff001fea49 = t284;
    *(uint64_t*)0x7fff001fea48 = v5002;

    // 0x180ae4e66: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = t285;
    *(uint8_t*)0x7fff001fea3e = t286;
    *(uint8_t*)0x7fff001fea3d = t287;
    *(uint8_t*)0x7fff001fea3c = t288;
    *(uint8_t*)0x7fff001fea3b = t289;
    *(uint8_t*)0x7fff001fea3a = t290;
    *(uint8_t*)0x7fff001fea39 = t291;
    *(uint64_t*)0x7fff001fea38 = v5015;

    // 0x180ae4e74: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x7f;
    *(uint8_t*)0x7fff001fea24 = 0xff;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x1f;
    *(uint8_t*)0x7fff001fea21 = 0xf0;
    *(uint64_t*)0x7fff001fea20 = v5028;

    // 0x180ae4e82: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = t292;
    *(uint8_t*)0x7fff001feaee = t293;
    *(uint8_t*)0x7fff001feaed = t294;
    *(uint8_t*)0x7fff001feaec = t295;
    *(uint8_t*)0x7fff001feaeb = t296;
    *(uint8_t*)0x7fff001feaea = t297;
    *(uint8_t*)0x7fff001feae9 = t298;
    *(uint64_t*)0x7fff001feae8 = v5041;

    // 0x180ae4e90: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = t299;
    *(uint8_t*)0x7fff001fea2e = t300;
    *(uint8_t*)0x7fff001fea2d = t301;
    *(uint8_t*)0x7fff001fea2c = t302;
    *(uint8_t*)0x7fff001fea2b = t303;
    *(uint8_t*)0x7fff001fea2a = t304;
    *(uint8_t*)0x7fff001fea29 = t305;
    *(uint64_t*)0x7fff001fea28 = v5054;

    // 0x180ae4e9e: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = t306;
    *(uint8_t*)0x7fff001feaf6 = t307;
    *(uint8_t*)0x7fff001feaf5 = t308;
    *(uint8_t*)0x7fff001feaf4 = t309;
    *(uint8_t*)0x7fff001feaf3 = t310;
    *(uint8_t*)0x7fff001feaf2 = t311;
    *(uint8_t*)0x7fff001feaf1 = t312;
    *(uint64_t*)0x7fff001feaf0 = v5067;

    // 0x180ae4eac: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = t313;
    *(uint8_t*)0x7fff001fea0e = t314;
    *(uint8_t*)0x7fff001fea0d = t315;
    *(uint8_t*)0x7fff001fea0c = t316;
    *(uint8_t*)0x7fff001fea0b = t317;
    *(uint8_t*)0x7fff001fea0a = t318;
    *(uint8_t*)0x7fff001fea09 = t319;
    *(uint64_t*)0x7fff001fea08 = v5080;

    // 0x180ae4eba: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v5093;

    // 0x180ae4ec8: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v5106;

    // 0x180ae4ed6: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5119;

    // 0x180ae4eeb: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea47 = 0x84;
    *(uint8_t*)0x7fff001fea46 = 0xd9;
    *(uint8_t*)0x7fff001fea45 = 0x5;
    *(uint8_t*)0x7fff001fea44 = 0xfc;
    *(uint8_t*)0x7fff001fea43 = 0xbe;
    *(uint8_t*)0x7fff001fea42 = 0x9d;
    *(uint8_t*)0x7fff001fea41 = 0xad;
    *(uint64_t*)0x7fff001fea40 = v5134;

    // 0x180ae4f13: mov qword ptr [rbp - 0x2c0], rax
    *(uint64_t*)0x7fff001feb70 = v5162;

    // 0x180ae4f2e: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v5181;

    // 0x180ae4f42: mov qword ptr [rbp - 0x2b0], rdi
    *(uint64_t*)0x7fff001feb80 = v5201;

    // 0x180ae4f62: mov qword ptr [rbp - 0x2a8], rdi
    *(uint64_t*)0x7fff001feb88 = v5248;

    // 0x180ae4f7d: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180ae4f92: mov qword ptr [rbp - 0x220], rdi
    *(uint64_t*)0x7fff001fec10 = v5305;

    // 0x180ae4fa4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5327;

    // 0x180ae4fb2: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5348;

    // 0x180ae4fb9: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v5365;

    // 0x180ae4fd9: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae4fe8: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae4ffb: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v5457;

    // 0x180ae500b: mov qword ptr [rbp - 0x2e0], rax
    *(uint64_t*)0x7fff001feb50 = v5484;

    // 0x180ae5019: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v5511;

    // 0x180ae5037: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180ae5040: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5303;

    // 0x180ae504a: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5323;

    // 0x180ae507d: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5676;

    // 0x180ae50a0: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50af: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50b9: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50d5: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae50df: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5102: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5110: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae512c: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5138: test r15b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5152: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x180ae515c: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5169: cmp al, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae516e: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae517c: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae519d: mov dword ptr [rbp - 0x2b8], eax
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x180ae51a7: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint64_t*)0x7fff001febd8 = v6161;

    // 0x180ae51ba: mov dword ptr [rbp - 0x170], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x180ae51d2: mov dword ptr [rbp - 0xec], eax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x180ae5343: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180ae5350: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6712;

    // 0x180ae538b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6817;

    // 0x180ae53a7: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6864;

    // 0x180ae53c7: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae53cd: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae53dd: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6939;

    // 0x180ae53e8: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v6959;

    // 0x180ae540e: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v7016;

    // 0x180ae5422: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v7055;

    // 0x180ae543b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7091;

    // 0x180ae5454: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v7127;

    // 0x180ae546a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5472: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae548d: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5498: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54ba: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54c2: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54da: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54e3: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae54f2: cmp byte ptr [rbp - 2], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae5502: cmp dl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5508: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5516: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae552c: mov dword ptr [rbp - 0x318], edx
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x180ae5536: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7538;

    // 0x180ae5541: mov dword ptr [rbp - 0x31c], eax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0x0;

    // 0x180ae5690: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7809;

    // 0x180ae56d7: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180ae580e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v8457;

    // 0x180ae5848: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v8530;

    // 0x180ae58a8: mov qword ptr [rbp - 0x220], r10
    *(uint64_t*)0x7fff001fec10 = v8648;

    // 0x180ae58dd: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae58ed: cmp r9b, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae58f4: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae58ff: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5926: mov dword ptr [rbp - 0x168], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x180ae59a6: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v9084;

    // 0x180ae59b5: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9111;

    // 0x180ae59be: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v9130;

    // 0x180ae59db: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v9173;

    // 0x180ae59ec: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v9195;

    // 0x180ae59fd: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9217;

    // 0x180ae5a24: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v9275;

    // 0x180ae5a47: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v9322;

    // 0x180ae5a5d: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5a6e: mov dword ptr [rbp - 0x60], r8d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180ae5a7a: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5a85: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5a9e: cmp r14b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5aa8: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5abf: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5ae1: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae5ae7: mov dword ptr [rbp - 0x310], r8d
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x180ae5af6: mov byte ptr [rbp - 0x72], r12b
    *(uint8_t*)0x7fff001fedbe = 0x0;

    // 0x180ae5afa: cmp r12b, dil
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae5b06: cmp r12b, byte ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5b10: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v9634;

    // 0x180ae5b1c: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5b33: mov byte ptr [rbp - 0x73], dl
    *(uint8_t*)0x7fff001fedbd = 0x0;

    // 0x180ae5b3f: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae5b46: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5b52: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5b70: mov dword ptr [rbp - 0x30c], edx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x180ae5b7d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9833;

    // 0x180ae5b98: mov dword ptr [rbp - 0x314], eax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x180ae5ce5: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v10097;

    // 0x180ae5d15: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180ae5d29: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10363;

    // 0x180ae5d39: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10384;

    // 0x180ae5d5c: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10412;

    // 0x180ae5d9c: mov qword ptr [rbp - 0x210], r8
    *(uint64_t*)0x7fff001fec20 = v10526;

    // 0x180ae5db5: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v10558;

    // 0x180ae5dd0: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10601;

    // 0x180ae5deb: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v10639;

    // 0x180ae5df2: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5dfc: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10669;

    // 0x180ae5e03: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5e23: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v10713;

    // 0x180ae5e2c: mov qword ptr [rbp - 0x1f0], r15
    *(uint64_t*)0x7fff001fec40 = v10702;

    // 0x180ae5e58: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v10798;

    // 0x180ae5e71: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10837;

    // 0x180ae5e8d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v10871;

    // 0x180ae5ea0: mov qword ptr [rbp - 0x290], r10
    *(uint64_t*)0x7fff001feba0 = v10898;

    // 0x180ae5eb5: cmp r12b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5ec6: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5ecf: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5eea: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5ef5: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f1c: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f22: mov byte ptr [rbp - 0x6f], dl
    *(uint8_t*)0x7fff001fedc1 = 0x0;

    // 0x180ae5f2b: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f42: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f44: mov byte ptr [rbp - 0x70], dl
    *(uint8_t*)0x7fff001fedc0 = 0x0;

    // 0x180ae5f4f: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae5f64: mov dword ptr [rbp - 0x300], esi
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x180ae5f7a: cmp al, byte ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae5f84: cmp r9b, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae5f93: cmp dl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae5f99: mov dword ptr [rbp - 0x304], ecx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0x0;

    // 0x180ae5fa3: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v11324;

    // 0x180ae5fbb: mov dword ptr [rbp - 0x308], ecx
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0x0;

    // 0x180ae610c: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11600;

    // 0x180ae612b: mov byte ptr [rbp - 0x45], dl
    *(uint8_t*)0x7fff001fedeb = 0x0;

    // 0x180ae6285: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12224;

    // 0x180ae62b1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12295;

    // 0x180ae631c: cmp r9b, 1
    *(bytes<0>*)<sym> = 0x1e;

    // 0x180ae632f: cmp dil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6337: test al, 0x1f
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180ae6343: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae636a: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v12560;

    // 0x180ae6375: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v12573;

    // 0x180ae637f: mov byte ptr [rbp - 0x71], r8b
    *(uint8_t*)0x7fff001fedbf = 0x4a;

    // 0x180ae648a: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v13002;

    // 0x180ae6498: mov dword ptr [rbp - 0x288], edx
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x180ae64a0: mov dword ptr [rbp - 0x280], esi
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x180ae64a9: mov dword ptr [rbp - 0x34], r10d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x180ae64b2: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180ae64cc: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180ae64db: mov qword ptr [rbp - 0x200], rax
    *(uint64_t*)0x7fff001fec30 = v13111;

    // 0x180ae6509: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae650f: cmp r13b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6549: mov qword ptr [rbp - 0x1f0], rcx
    *(uint64_t*)0x7fff001fec40 = v13245;

    // 0x180ae6550: mov byte ptr [rbp - 0x46], dil
    *(uint8_t*)0x7fff001fedea = 0x0;

    // 0x180ae655b: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13281;

    // 0x180ae658e: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6598: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae65bb: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae65c6: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae65ea: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae65f7: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae660f: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae661a: mov dword ptr [rbp - 0x234], r10d
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x180ae662d: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6640: cmp r13b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae6650: cmp dl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6656: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6663: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae667a: mov dword ptr [rbp - 0x2fc], ebx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x180ae6684: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v13735;

    // 0x180ae669c: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v13773;

    // 0x180ae67f9: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180ae680e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14241;

    // 0x180ae684e: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180ae687a: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6881: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae68a2: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v14439;

    // 0x180ae68bb: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v14478;

    // 0x180ae68d2: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v14512;

    // 0x180ae691e: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6927: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae693e: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6948: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6966: mov byte ptr [rbp - 0x6d], al
    *(uint8_t*)0x7fff001fedc3 = 0x0;

    // 0x180ae6969: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6972: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6984: mov byte ptr [rbp - 0x6e], al
    *(uint8_t*)0x7fff001fedc2 = 0x0;

    // 0x180ae6987: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6993: test r14b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae69a4: cmp byte ptr [rbp - 0x150], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae69b2: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae69c2: cmp dl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae69ce: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae69ef: mov dword ptr [rbp - 0x2f8], edx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x180ae69fc: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v14989;

    // 0x180ae6a07: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x180ae6a18: mov dword ptr [rbp - 0x164], eax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x180ae6b5d: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v15265;

    // 0x180ae6b7a: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180ae6b9f: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180ae6cda: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v15878;

    // 0x180ae6d44: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v16017;

    // 0x180ae6d7a: cmp al, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae6d83: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae6da0: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16159;

    // 0x180ae6dc7: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae6de1: mov dword ptr [rbp - 0x10c], edx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180ae6e50: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v16484;

    // 0x180ae6e69: mov byte ptr [rbp - 0x6c], al
    *(uint8_t*)0x7fff001fedc4 = 0x0;

    // 0x180ae6e6f: mov qword ptr [rbp - 0x3a8], rdx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v16539;

    // 0x180ae6e8c: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v16572;

    // 0x180ae6e9a: mov dword ptr [rbp - 0x2ec], ebx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x180ae6ea5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v16615;

    // 0x180ae6ecd: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6eeb: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6ef6: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f19: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f24: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f4c: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f6f: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae6f7d: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae6f8a: cmp r15b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6f94: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v16954;

    // 0x180ae6fa1: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6fc4: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae6fce: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae6fd5: mov qword ptr [rbp - 0x3c0], r11
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v17064;

    // 0x180ae6fe4: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7001: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v17134;

    // 0x180ae701a: mov dword ptr [rbp - 0x2f4], edi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x180ae7023: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180ae7038: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v17230;

    // 0x180ae7159: mov byte ptr [rbp - 0x6a], dil
    *(uint8_t*)0x7fff001fedc6 = 0x0;

    // 0x180ae718e: mov byte ptr [rbp - 0x6b], bl
    *(uint8_t*)0x7fff001fedc5 = 0x0;

    // 0x180ae7194: mov qword ptr [rbp - 0x3a0], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v17674;

    // 0x180ae71a6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17697;

    // 0x180ae71c7: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v17723;

    // 0x180ae71d7: mov byte ptr [rbp - 0x69], al
    *(uint8_t*)0x7fff001fedc7 = 0x0;

    // 0x180ae71fe: mov dword ptr [rbp - 0x148], edi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x180ae7226: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae722c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7283: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v18010;

    // 0x180ae72ae: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72b8: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72d1: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72db: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72f2: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae72fa: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7310: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae731c: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7330: cmp byte ptr [rbp - 0xd0], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae7344: cmp dil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae734b: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7359: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae736f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18415;

    // 0x180ae7390: mov dword ptr [rbp - 0x2f0], edi
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x180ae739d: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18486;

    // 0x180ae73a8: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v18499;

    // 0x180ae73bf: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v18537;

    // 0x180ae7639: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v19301;

    // 0x180ae7699: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v19438;

    // 0x180ae76ca: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ae76d2: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180ae7715: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180ae7735: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v19708;

    // 0x180ae787e: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180ae7891: cmp word ptr [rbp - 0x288], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae789f: cmp word ptr [rbp - 0x34], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7984: cmp word ptr [rbp - 0x30], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae7996: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae79a7: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae79b5: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae79f9: mov dword ptr [rcx + rax], r11d
    *(uint32_t*)0x7fff001feaa0 = 0x0;

    // 0x180ae7a18: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v20808;

    // 0x180ae7a36: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v20845;

    // 0x180ae7a58: cmp rdx, rax
    *(bytes<0>*)<sym> = v20871;

    // 0x180ae7ab0: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t320;
    *(uint8_t*)0x7fff001fec2e = t321;
    *(uint8_t*)0x7fff001fec2d = t322;
    *(uint8_t*)0x7fff001fec2c = t323;
    *(uint8_t*)0x7fff001fec2b = t324;
    *(uint8_t*)0x7fff001fec2a = t325;
    *(uint8_t*)0x7fff001fec29 = t326;
    *(uint64_t*)0x7fff001fec28 = v20974;

    // 0x180ae7b00: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint32_t*)0x7fff001fee24 = t328;

    // 0x180ae7b9f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v21227;

    // 0x180ae7ba9: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v21246;

    // 0x180ae7bc8: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0xc2;
    *(uint8_t*)0x7fff001feb6e = 0xd1;
    *(uint8_t*)0x7fff001feb6d = 0xd;
    *(uint8_t*)0x7fff001feb6c = 0x14;
    *(uint8_t*)0x7fff001feb6b = 0x87;
    *(uint8_t*)0x7fff001feb6a = 0xb1;
    *(uint8_t*)0x7fff001feb69 = 0x6d;
    *(uint64_t*)0x7fff001feb68 = v21278;

    // 0x180ae7c1e: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = t329;
    *(uint8_t*)0x7fff001fec2e = t330;
    *(uint8_t*)0x7fff001fec2d = t331;
    *(uint8_t*)0x7fff001fec2c = t332;
    *(uint8_t*)0x7fff001fec2b = t333;
    *(uint8_t*)0x7fff001fec2a = t334;
    *(uint8_t*)0x7fff001fec29 = t335;
    *(uint64_t*)0x7fff001fec28 = v21347;

    // 0x180ae7ce2: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x21;
    *(uint8_t*)0x7fff001feb8e = 0xc0;
    *(uint8_t*)0x7fff001feb8d = 0xbc;
    *(uint8_t*)0x7fff001feb8c = 0x28;
    *(uint8_t*)0x7fff001feb8b = 0x30;
    *(uint8_t*)0x7fff001feb8a = 0x62;
    *(uint8_t*)0x7fff001feb89 = 0x95;
    *(uint64_t*)0x7fff001feb88 = v21575;

    // 0x180ae7d05: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = t336;
    *(uint8_t*)0x7fff001febae = t337;
    *(uint8_t*)0x7fff001febad = t338;
    *(uint8_t*)0x7fff001febac = t339;
    *(uint8_t*)0x7fff001febab = t340;
    *(uint8_t*)0x7fff001febaa = t341;
    *(uint8_t*)0x7fff001feba9 = t342;
    *(uint64_t*)0x7fff001feba8 = v21606;

    // 0x180ae7d1e: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v21629;

    // 0x180ae7d30: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21646;

    // 0x180ae7d37: movzx eax, byte ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t343;

    // 0x180ae7d3d: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v21664;

    // 0x180ae7d5e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xd1;
    *(uint8_t*)0x7fff001fed62 = 0xb1;
    *(uint8_t*)0x7fff001fed61 = 0xa1;
    *(uint64_t*)0x7fff001fed60 = v21706;

    // 0x180ae7d6f: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v21726;

    // 0x180ae7d7c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0xd1;
    *(uint8_t*)0x7fff001fedf2 = 0xb1;
    *(uint8_t*)0x7fff001fedf1 = 0xa1;
    *(uint64_t*)0x7fff001fedf0 = v21753;

    // 0x180ae7da3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0xd1;
    *(uint8_t*)0x7fff001fed9a = 0xb2;
    *(uint8_t*)0x7fff001fed99 = 0x2d;
    *(uint64_t*)0x7fff001fed98 = v21795;

    // 0x180ae7dcb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v21852;

    // 0x180ae7de2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v21887;

    // 0x180ae7df2: mov byte ptr [rbp - 0x34], al
    *(uint8_t*)0x7fff001fedfc = 0x8;

    // 0x180ae7e03: cmp byte ptr [rbp - 0xf0], al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae7e1f: cmp byte ptr [rbp - 0xf], bl
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae7e25: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae7e42: cmp byte ptr [rbp - 0x174], bl
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae7e4b: test al, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x180ae7e61: mov dword ptr [rbp - 0x15c], ecx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x88;
    *(uint32_t*)0x7fff001fecd4 = 0x88;

    // 0x180ae7f37: mov dword ptr [rbp - 0x28], r11d
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180ae7fd9: mov dword ptr [rbp - 0xac], r11d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180ae7fed: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v22555;

    // 0x180ae7ffd: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v22570;

    // 0x180ae8014: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0xd1;
    *(uint8_t*)0x7fff001febb2 = 0xb1;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v22616;

    // 0x180ae8025: mov byte ptr [rbp - 0xd], dl
    *(uint8_t*)0x7fff001fee23 = 0x76;

    // 0x180ae8068: cmp byte ptr [rbp - 2], al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae8082: cmp byte ptr [rbp - 0xe], bl
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae8088: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae80a6: cmp byte ptr [rbp - 3], bl
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae80ac: test al, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x180ae824b: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1d;

    // 0x180ae828f: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0xd1;
    *(uint8_t*)0x7fff001fec72 = 0xb1;
    *(uint8_t*)0x7fff001fec71 = 0xa1;
    *(uint64_t*)0x7fff001fec70 = v23441;

    // 0x180ae82a0: mov dword ptr [rbp - 0x174], esi
    *(uint8_t*)0x7fff001fecbf = 0xd1;
    *(uint8_t*)0x7fff001fecbe = 0xb1;
    *(uint8_t*)0x7fff001fecbd = 0xa1;
    *(uint8_t*)0x7fff001fecbc = 0x3;
    *(uint32_t*)0x7fff001fecbc = 0xd1b1a103;

    // 0x180ae82c6: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v23499;

    // 0x180ae82d0: mov byte ptr [rbp - 0x170], al
    *(uint8_t*)0x7fff001fecc0 = 0x0;

    // 0x180ae82e0: mov byte ptr [rbp - 0xf], al
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x180ae82f9: mov dword ptr [rbp - 0xf0], r8d
    *(uint8_t*)0x7fff001fed43 = 0xd1;
    *(uint8_t*)0x7fff001fed42 = 0xb1;
    *(uint8_t*)0x7fff001fed41 = 0xa1;
    *(uint8_t*)0x7fff001fed40 = 0x87;
    *(uint32_t*)0x7fff001fed40 = 0xd1b1a187;

    // 0x180ae832b: mov dword ptr [rbp - 0x218], edi
    *(uint8_t*)0x7fff001fec1b = 0xd1;
    *(uint8_t*)0x7fff001fec1a = 0xb1;
    *(uint8_t*)0x7fff001fec19 = 0xa1;
    *(uint32_t*)0x7fff001fec18 = 0xd1b1a176;

    // 0x180ae8339: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v23663;

    // 0x180ae8346: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v23684;

    // 0x180ae8351: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v23705;

    // 0x180ae836d: mov dword ptr [rbp - 0x258], r8d
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x180ae8386: cmp dil, al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae839c: cmp sil, r8b
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae83a7: test dil, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae83d1: cmp sil, al
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae83db: test al, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x180ae855e: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180ae859e: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v24474;

    // 0x180ae85b8: mov byte ptr [rbp - 0x11], dl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x180ae85bf: mov byte ptr [rbp - 0xec], al
    *(uint8_t*)0x7fff001fed44 = 0x0;

    // 0x180ae85f1: cmp byte ptr [rbp - 0x44], al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae860b: cmp byte ptr [rbp - 0x72], bl
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae8611: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae8631: cmp byte ptr [rbp - 0x73], bl
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae8637: test al, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x180ae864d: mov dword ptr [rbp - 0x16c], ecx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x88;
    *(uint32_t*)0x7fff001fecc4 = 0x88;

    // 0x180ae87a7: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v25174;

    // 0x180ae87c9: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x87;

    // 0x180ae87cf: mov byte ptr [rbp - 0xe], al
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x180ae87d8: mov dword ptr [rbp - 0x250], edx
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x180ae87f0: mov byte ptr [rbp - 0x168], dl
    *(uint8_t*)0x7fff001fecc8 = 0x0;

    // 0x180ae881f: cmp byte ptr [rbp - 0x10], cl
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae883b: cmp byte ptr [rbp - 0x6f], bl
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae8841: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae885f: cmp byte ptr [rbp - 0x70], bl
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae8866: test cl, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x180ae8ae4: cmp al, cl
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae8af8: cmp dl, bl
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae8b01: test cl, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae8b2b: cmp r8b, dl
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae8b33: test sil, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x180ae8d18: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v27000;

    // 0x180ae8d26: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v27013;

    // 0x180ae8d32: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v27033;

    // 0x180ae8d62: cmp byte ptr [rbp - 0x34], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae8d7f: cmp byte ptr [rbp - 0xb8], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae8d88: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae8daa: cmp byte ptr [rbp - 0x128], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae8db3: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae8dc8: mov dword ptr [rbp - 0x198], edx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x88;

    // 0x180ae8f20: mov dword ptr [rbp - 0xd8], edi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180ae8f93: cmp byte ptr [rbp - 0x150], al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x180ae8fb1: cmp byte ptr [rbp - 0x6d], sil
    *(bytes<0>*)<sym> = 0xf4;

    // 0x180ae8fb9: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xc;

    // 0x180ae8fdb: cmp byte ptr [rbp - 0x6e], sil
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180ae8fe3: test al, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x180ae9249: cmp byte ptr [rbp - 0x34], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9260: cmp byte ptr [rbp - 0xb8], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae926d: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9296: cmp byte ptr [rbp - 0x128], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae92a4: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae948b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v29442;

    // 0x180ae94a7: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v29473;

    // 0x180ae94d7: cmp byte ptr [rbp - 0x34], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae94f4: cmp byte ptr [rbp - 0xb8], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae94fd: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9523: cmp byte ptr [rbp - 0x128], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae952c: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9542: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x88;
    *(uint32_t*)0x7fff001fedec = 0x88;

    // 0x180ae9694: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v30103;

    // 0x180ae96ae: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v30129;

    // 0x180ae96b7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xd1;
    *(uint8_t*)0x7fff001fedb2 = 0xb1;
    *(uint8_t*)0x7fff001fedb1 = 0xa1;
    *(uint64_t*)0x7fff001fedb0 = v30160;

    // 0x180ae96c1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0xb1;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v30179;

    // 0x180ae96f0: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180ae9706: cmp byte ptr [rbp - 0x34], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9723: cmp byte ptr [rbp - 0xb8], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae972c: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae974e: cmp byte ptr [rbp - 0x128], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9757: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae99c1: cmp byte ptr [rbp - 0x34], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae99d8: cmp byte ptr [rbp - 0xb8], sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae99e6: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9a15: cmp byte ptr [rbp - 0x128], cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9a21: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae9a77: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v31393;

    // 0x180ae9aae: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001feaa7 = t344;
    *(uint8_t*)0x7fff001feaa6 = t345;
    *(uint8_t*)0x7fff001feaa5 = t346;
    *(uint8_t*)0x7fff001feaa4 = t347;
    *(uint8_t*)0x7fff001feaa3 = t348;
    *(uint8_t*)0x7fff001feaa2 = t349;
    *(uint8_t*)0x7fff001feaa1 = t350;
    *(uint64_t*)0x7fff001feaa0 = v31446;

    // 0x180ae9c3e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v31960;

    // 0x180ae9ce6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v32177;

    // 0x180ae9cf0: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v32121;

    // 0x180ae9d01: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v32212;

    // 0x180ae9d4e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v32313;

    // 0x180ae9d6a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v32356;

    // 0x180ae9d78: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v32376;

    // 0x180ae9d96: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v32405;

    // 0x180ae9e2b: mov byte ptr [rbp - 0xc], al
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x180ae9f8f: cmp rdx, qword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = v33075;

    // 0x180ae9fc1: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0x29;
    *(uint8_t*)0x7fff001fee46 = 0x2e;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0x4e;
    *(uint8_t*)0x7fff001fee43 = 0x3d;
    *(uint8_t*)0x7fff001fee42 = 0x4e;
    *(uint8_t*)0x7fff001fee41 = 0xa1;
    *(uint64_t*)0x7fff001fee40 = v33101;

    // 0x180ae9fcb: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v33116;

    // 0x180ae9fdd: cmp rdx, rax
    *(bytes<0>*)<sym> = v33075;

    // 0x180aea019: mov qword ptr [r15 + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v33217;

    // 0x180aea01d: mov qword ptr [r15 + 0x20], r9
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v33225;

    // 0x180aea040: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t358;
    *(uint8_t*)0x7fff001fee7e = t359;
    *(uint8_t*)0x7fff001fee7d = t360;
    *(uint8_t*)0x7fff001fee7c = t361;
    *(uint8_t*)0x7fff001fee7b = t362;
    *(uint8_t*)0x7fff001fee7a = t363;
    *(uint8_t*)0x7fff001fee79 = t364;
    *(uint64_t*)0x7fff001fee78 = v33275;

    // 0x180aea09c: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t365;
    *(uint8_t*)0x7fff001feebe = t366;
    *(uint8_t*)0x7fff001feebd = t367;
    *(uint8_t*)0x7fff001feebc = t368;
    *(uint8_t*)0x7fff001feebb = t369;
    *(uint8_t*)0x7fff001feeba = t370;
    *(uint8_t*)0x7fff001feeb9 = t371;
    *(uint64_t*)0x7fff001feeb8 = v33388;

    // 0x180aea12f: mov qword ptr [r15 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t372;
    *(uint8_t*)0x7fff001feec6 = t373;
    *(uint8_t*)0x7fff001feec5 = t374;
    *(uint8_t*)0x7fff001feec4 = t375;
    *(uint8_t*)0x7fff001feec3 = t376;
    *(uint8_t*)0x7fff001feec2 = t377;
    *(uint8_t*)0x7fff001feec1 = t378;
    *(uint64_t*)0x7fff001feec0 = v33557;

    // 0x180aea13d: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v33576;

    // 0x180aea151: mov qword ptr [r15 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t379;
    *(uint8_t*)0x7fff001feefe = t380;
    *(uint8_t*)0x7fff001feefd = t381;
    *(uint8_t*)0x7fff001feefc = t382;
    *(uint8_t*)0x7fff001feefb = t383;
    *(uint8_t*)0x7fff001feefa = t384;
    *(uint8_t*)0x7fff001feef9 = t385;
    *(uint64_t*)0x7fff001feef8 = v33603;

    // 0x180aea1c2: and r10d, 0x44444ad
    *(bytes<0>*)<sym> = t386;

    // 0x180aea1c9: cmp r9, rbx
    *(bytes<0>*)<sym> = t387;

    // 0x180aea1cc: adc esi, 0
    *(bytes<0>*)<sym> = t388;

    // 0x180aea1d2: cmp r9, rdi
    *(bytes<0>*)<sym> = t389;

    // 0x180aea1d5: sbb esi, r10d
    *(bytes<0>*)<sym> = t390;

    // 0x180aea1d8: mov qword ptr [r15 + 0xc0], r11
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v33634;

    // 0x180aea1df: add esi, 0x2222256
    *(bytes<0>*)<sym> = t391;

    // 0x180aea1f9: mov qword ptr [r15 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t392;
    *(uint8_t*)0x7fff001fef0e = t393;
    *(uint8_t*)0x7fff001fef0d = t394;
    *(uint8_t*)0x7fff001fef0c = t395;
    *(uint8_t*)0x7fff001fef0b = t396;
    *(uint8_t*)0x7fff001fef0a = t397;
    *(uint8_t*)0x7fff001fef09 = t398;
    *(uint64_t*)0x7fff001fef08 = v33795;

    // 0x180aea238: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
    *(uint64_t*)0x7fff001fef30 = v33875;

    // 0x180aea26a: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v33927;

    // 0x180aea282: mov qword ptr [r15 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t413;
    *(uint8_t*)0x7fff001fef7e = t414;
    *(uint8_t*)0x7fff001fef7d = t415;
    *(uint8_t*)0x7fff001fef7c = t416;
    *(uint8_t*)0x7fff001fef7b = t417;
    *(uint8_t*)0x7fff001fef7a = t418;
    *(uint8_t*)0x7fff001fef79 = t419;
    *(uint64_t*)0x7fff001fef78 = v33960;

    // 0x180aea3bd: mov qword ptr [r11 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v34276;

    // 0x180aea3e0: mov qword ptr [r11 + 0x178], r8
    *(uint8_t*)0x7fff001fefbf = t420;
    *(uint8_t*)0x7fff001fefbe = t421;
    *(uint8_t*)0x7fff001fefbd = t422;
    *(uint8_t*)0x7fff001fefbc = t423;
    *(uint8_t*)0x7fff001fefbb = t424;
    *(uint8_t*)0x7fff001fefba = t425;
    *(uint8_t*)0x7fff001fefb9 = t426;
    *(uint64_t*)0x7fff001fefb8 = v34309;

    // 0x180aea3ee: mov qword ptr [r11 + 0x190], rdi
    *(uint64_t*)0x7fff001fefd0 = v34328;

    // 0x180aea46f: mov qword ptr [r11 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v34461;

    // 0x180aea4b3: mov qword ptr [r11 + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v34516;

    // 0x180aea4f7: mov qword ptr [r11 + 0x1a8], r10
    *(uint64_t*)0x7fff001fefe8 = v34571;

    // 0x180aea515: mov qword ptr [r11 + 0x1b0], r8
    *(uint64_t*)0x7fff001feff0 = v34606;

    // 0x180403349: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x18040334e;

    // 0x180403356: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x18040335b;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t427;
    *(uint8_t*)0x7fff001feff6 = t428;
    *(uint8_t*)0x7fff001feff5 = t429;
    *(uint8_t*)0x7fff001feff4 = t430;
    *(uint8_t*)0x7fff001feff3 = t431;
    *(uint8_t*)0x7fff001feff2 = t432;
    *(uint8_t*)0x7fff001feff1 = t433;
    *(uint64_t*)0x7fff001feff0 = v34835;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t434;
    *(uint8_t*)0x7fff001fefee = t435;
    *(uint8_t*)0x7fff001fefed = t436;
    *(uint8_t*)0x7fff001fefec = t437;
    *(uint8_t*)0x7fff001fefeb = t438;
    *(uint8_t*)0x7fff001fefea = t439;
    *(uint8_t*)0x7fff001fefe9 = t440;
    *(uint64_t*)0x7fff001fefe8 = v34839;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t441;
    *(uint8_t*)0x7fff001fefe6 = t442;
    *(uint8_t*)0x7fff001fefe5 = t443;
    *(uint8_t*)0x7fff001fefe4 = t444;
    *(uint8_t*)0x7fff001fefe3 = t445;
    *(uint8_t*)0x7fff001fefe2 = t446;
    *(uint8_t*)0x7fff001fefe1 = t447;
    *(uint64_t*)0x7fff001fefe0 = v34859;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v34849;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t448;
    *(uint8_t*)0x7fff001fefd6 = t449;
    *(uint8_t*)0x7fff001fefd5 = t450;
    *(uint8_t*)0x7fff001fefd4 = t451;
    *(uint8_t*)0x7fff001fefd3 = t452;
    *(uint8_t*)0x7fff001fefd2 = t453;
    *(uint8_t*)0x7fff001fefd1 = t454;
    *(uint64_t*)0x7fff001fefd0 = v34855;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t455;
    *(uint8_t*)0x7fff001fefce = t456;
    *(uint8_t*)0x7fff001fefcd = t457;
    *(uint8_t*)0x7fff001fefcc = t458;
    *(uint8_t*)0x7fff001fefcb = t459;
    *(uint8_t*)0x7fff001fefca = t460;
    *(uint8_t*)0x7fff001fefc9 = t461;
    *(uint64_t*)0x7fff001fefc8 = v34813;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t462;
    *(uint8_t*)0x7fff001fefc6 = t463;
    *(uint8_t*)0x7fff001fefc5 = t464;
    *(uint8_t*)0x7fff001fefc4 = t465;
    *(uint8_t*)0x7fff001fefc3 = t466;
    *(uint8_t*)0x7fff001fefc2 = t467;
    *(uint8_t*)0x7fff001fefc1 = t468;
    *(uint64_t*)0x7fff001fefc0 = v34869;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t469;
    *(uint8_t*)0x7fff001fefbe = t470;
    *(uint8_t*)0x7fff001fefbd = t471;
    *(uint8_t*)0x7fff001fefbc = t472;
    *(uint8_t*)0x7fff001fefbb = t473;
    *(uint8_t*)0x7fff001fefba = t474;
    *(uint8_t*)0x7fff001fefb9 = t475;
    *(uint64_t*)0x7fff001fefb8 = v34847;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v34997;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
    *(uint64_t*)0x7fff001fef98 = v34997;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t483;
    *(uint8_t*)0xa7a9e26ed394751e = t483;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t484;
    *(uint8_t*)0xa7a9e26ed394751e = t484;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t485;
    *(uint8_t*)0xa7a9e26ed394751e = t485;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t486;
    *(uint8_t*)0xa7a9e26ed394751e = t486;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t487;
    *(uint8_t*)0xa7a9e26ed394751e = t487;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t488;
    *(uint8_t*)0xa7a9e26ed394751e = t488;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t489;
    *(uint8_t*)0xa7a9e26ed394751e = t489;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t490;
    *(uint8_t*)0xa7a9e26ed394751e = t490;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t491;
    *(uint8_t*)0xa7a9e26ed394751e = t491;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t492;
    *(uint8_t*)0xa7a9e26ed394751e = t492;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t493;
    *(uint8_t*)0xa7a9e26ed394751e = t493;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t494;
    *(uint8_t*)0xa7a9e26ed394751e = t494;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t495;
    *(uint8_t*)0xa7a9e26ed394751e = t495;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t496;
    *(uint8_t*)0xa7a9e26ed394751e = t496;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t497;
    *(uint8_t*)0xa7a9e26ed394751e = t497;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t498;
    *(uint8_t*)0xa7a9e26ed394751e = t498;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t499;
    *(uint8_t*)0xa7a9e26ed394751e = t499;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t500;
    *(uint8_t*)0xa7a9e26ed394751e = t500;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t501;
    *(uint8_t*)0xa7a9e26ed394751e = t501;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t502;
    *(uint8_t*)0xa7a9e26ed394751e = t502;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t503;
    *(uint8_t*)0xa7a9e26ed394751e = t503;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t504;
    *(uint8_t*)0xa7a9e26ed394751e = t504;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t505;
    *(uint8_t*)0xa7a9e26ed394751e = t505;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t506;
    *(uint8_t*)0xa7a9e26ed394751e = t506;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t507;
    *(uint8_t*)0xa7a9e26ed394751e = t507;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t508;
    *(uint8_t*)0xa7a9e26ed394751e = t508;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t509;
    *(uint8_t*)0xa7a9e26ed394751e = t509;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t510;
    *(uint8_t*)0xa7a9e26ed394751e = t510;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t511;
    *(uint8_t*)0xa7a9e26ed394751e = t511;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t512;
    *(uint8_t*)0xa7a9e26ed394751e = t512;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t513;
    *(uint8_t*)0xa7a9e26ed394751e = t513;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t514;
    *(uint8_t*)0xa7a9e26ed394751e = t514;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t515;
    *(uint8_t*)0xa7a9e26ed394751e = t515;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t516;
    *(uint8_t*)0xa7a9e26ed394751e = t516;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t517;
    *(uint8_t*)0xa7a9e26ed394751e = t517;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t518;
    *(uint8_t*)0xa7a9e26ed394751e = t518;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t519;
    *(uint8_t*)0xa7a9e26ed394751e = t519;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t520;
    *(uint8_t*)0xa7a9e26ed394751e = t520;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t521;
    *(uint8_t*)0xa7a9e26ed394751e = t521;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t522;
    *(uint8_t*)0xa7a9e26ed394751e = t522;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t523;
    *(uint8_t*)0xa7a9e26ed394751e = t523;
```
