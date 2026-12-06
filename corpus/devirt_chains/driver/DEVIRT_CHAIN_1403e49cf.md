# Devirtualized pseudocode — chain driver_1403e49cf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e49cf` |
| seed | `0x567d7d5d8b4cb9ab` |
| insns_emulated | `4000` |
| expected_insns | `1254` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25754` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1599 |
| raw mem_writes | 6070 |
| stmts after lifting | 3331 |
| constant-only writes before fold | 2014 |
| constant-only writes after fold  | 2014 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 1356 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25756
```

## CSE common sub-expressions

```
    t1 = (v4415 ^ v4411)
    t2 = (v4417 * v4411)
    t3 = (v4428 >> 0x3c)
    t4 = (v4437 >> 0x20)
    t5 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
    t6 = (v4446 ^ v4424)
    t7 = (v4465 * v4411)
    t8 = (v4478 ^ v4476)
    t9 = (v4482 * v4476)
   t10 = (v4493 >> 0x3c)
   t11 = (v4502 >> 0x20)
   t12 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
   t13 = (v4511 ^ v4489)
   t14 = (v4518 * v4476)
   t15 = (v4525 ^ v4472)
   t16 = concat(0x0, ((v4611 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v4615)
   t18 = (v4627 ^ v4625)
   t19 = (v4631 * v4625)
   t20 = (v4642 >> 0x3c)
   t21 = (v4651 >> 0x20)
   t22 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t23 = (v4660 ^ v4638)
   t24 = (v4667 * v4625)
   t25 = (v4674 ^ v4472)
   t26 = concat(0x0, ((v4700 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4704)
   t28 = (v4716 ^ v4714)
   t29 = (v4718 * v4714)
   t30 = (v4729 >> 0x3c)
   t31 = (v4738 >> 0x20)
   t32 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t33 = (v4747 ^ v4725)
   t34 = (v4767 * v4714)
   t35 = (v4774 ^ v4472)
   t36 = concat(0x0, ((v4793 == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v4806), (((v4700 == 1) ? 0x1 : 0x0) & ((v4611 == 1) ? 0x1 : 0x0)))
   t38 = zext<?>(v4823)
   t39 = (v4848 ^ v4846)
   t40 = (v4850 * v4846)
   t41 = (v4861 >> 0x3c)
   t42 = (v4870 >> 0x20)
   t43 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
   t44 = (v4879 ^ v4857)
   t45 = (v4886 * v4846)
   t46 = (v4893 ^ v4472)
   t47 = (v4915 - v4457)
   t48 = (v4933 + v4925)
   t49 = (v6500 * v6507)
   t50 = -(v6525)
   t51 = (v6513 - v6543)
   t52 = (v6509 - v6543)
   t53 = (v6747 - v6749)
   t54 = (v6777 + v6749)
   t55 = zext<?>(v6910)
   t56 = zext<?>(v6918)
   t57 = zext<?>(v6942)
   t58 = (v6973 >> 0x17)
   t59 = zext<?>(v6982)
   t60 = zext<?>(v6985)
   t61 = concat(0x0, (((~(v7002) & ~(v7006)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, (((~(v7019) & ~(v7023)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v7027)
   t64 = zext<?>(v7038)
   t65 = zext<?>(v7046)
   t66 = zext<?>(v7055)
   t67 = zext<?>(v7064)
   t68 = (v7056 << 0x17)
   t69 = (v6908 >> 0x2e)
   t70 = zext<?>(v7113)
   t71 = concat(0x0, (((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v7138)
   t73 = concat(0x0, ((v7159 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v7163)
   t75 = zext<?>(v7171)
   t76 = concat(0x0, (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v7259)
   t78 = zext<?>(v7268)
   t79 = concat(0x0, ((v7289 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v7293)
   t81 = zext<?>(v7301)
   t82 = zext<?>(v7309)
   t83 = zext<?>(v7320)
   t84 = zext<?>(v7329)
   t85 = zext<?>(v7338)
   t86 = (v7347 & v7079)
   t87 = (v7339 << 0x2e)
   t88 = (v7349 | v7356)
   t89 = (v7372 * v7370)
   t90 = (v7378 * v7385)
   t91 = (v7385 - v7363)
   t92 = (v7374 - v7403)
   t93 = (v7391 - v7421)
   t94 = (v7387 - v7421)
   t95 = (v7421 + v7363)
   t96 = (v7437 - v7363)
   t97 = (v7935 * v7937)
   t98 = (v7939 + v7949)
   t99 = (v7928 + v7965)
  t100 = (v7975 - v7979)
  t101 = (v7995 + v7987)
  t102 = (v8009 * v7937)
  t103 = (v8016 - v7945)
  t104 = (v8022 - v7965)
  t105 = (v8038 + v8046)
  t106 = (v8018 + v7949)
  t107 = (v8056 - v7965)
  t108 = (v8107 - v7965)
  t109 = (v8147 + v8139)
  t110 = (v7965 + v7945)
  t111 = (v8225 + v8217)
  t112 = zext<?>(v8354)
  t113 = zext<?>(v8357)
  t114 = zext<?>(v8367)
  t115 = (v8393 + v4897)
  t116 = zext<?>(v8487)
  t117 = zext<?>(v8490)
  t118 = (v8401 >> 0x20)
  t119 = zext<?>(v8793)
  t120 = (v9373 ^ v2403)
  t121 = (v9993 - v10657)
  t122 = -(v10697)
  t123 = (v10697 + v10721)
  t124 = (v10725 - v10721)
  t125 = (v10785 - v10787)
  t126 = (v10806 + v10787)
  t127 = (v10843 & v10841)
  t128 = (v10831 & v10841)
  t129 = (v10859 >> 0x24)
  t130 = zext<?>(v10877)
  t131 = zext<?>(v10893)
  t132 = zext<?>(v10917)
  t133 = (v10918 << 0x24)
  t134 = (v10820 - v10944)
  t135 = (v11040 * v10944)
  t136 = (v10944 - v11046)
  t137 = (v11042 - v11046)
  t138 = (v11046 + v11056)
  t139 = (v11060 - v11056)
  t140 = (v11168 * v11164)
  t141 = (v11170 + v11162)
  t142 = (v11182 * v11162)
  t143 = (v11188 * v11164)
  t144 = (v11190 + v11184)
  t145 = (v11262 - v11260)
  t146 = -(v11260)
  t147 = (v11302 + v11286)
  t148 = (v11713 * v11711)
  t149 = (v11719 >> 0x20)
  t150 = (v11728 >> 0x3c)
  t151 = (v11721 >> (zext<64>(extract<7:0>(v11730)) & 0x3f))
  t152 = (v11737 ^ v11715)
  t153 = (v11746 * v11711)
  t154 = (v11753 ^ v11707)
  t155 = (v11709 << 0x30)
  t156 = (v11764 | v11603)
  t157 = (v11778 * v11757)
  t158 = -(v11780)
  t159 = (v11796 * v11757)
  t160 = (v11802 ^ v11707)
  t161 = (v11804 ^ v11798)
  t162 = (v11818 * v11757)
  t163 = (v11824 - v11820)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v3279)
  t249 = extract<55:48>(v3279)
  t250 = extract<47:40>(v3279)
  t251 = extract<39:32>(v3279)
  t252 = extract<31:24>(v3279)
  t253 = extract<23:16>(v3279)
  t254 = extract<15:8>(v3279)
  t255 = extract<63:56>(v3292)
  t256 = extract<55:48>(v3292)
  t257 = extract<47:40>(v3292)
  t258 = extract<39:32>(v3292)
  t259 = extract<31:24>(v3292)
  t260 = extract<23:16>(v3292)
  t261 = extract<15:8>(v3292)
  t262 = extract<63:56>(v3318)
  t263 = extract<55:48>(v3318)
  t264 = extract<47:40>(v3318)
  t265 = extract<39:32>(v3318)
  t266 = extract<31:24>(v3318)
  t267 = extract<23:16>(v3318)
  t268 = extract<15:8>(v3318)
  t269 = extract<63:56>(v3331)
  t270 = extract<55:48>(v3331)
  t271 = extract<47:40>(v3331)
  t272 = extract<39:32>(v3331)
  t273 = extract<31:24>(v3331)
  t274 = extract<23:16>(v3331)
  t275 = extract<15:8>(v3331)
  t276 = extract<63:56>(v3346)
  t277 = extract<55:48>(v3346)
  t278 = extract<47:40>(v3346)
  t279 = extract<39:32>(v3346)
  t280 = extract<31:24>(v3346)
  t281 = extract<23:16>(v3346)
  t282 = extract<15:8>(v3346)
  t283 = extract<63:56>(v3359)
  t284 = extract<55:48>(v3359)
  t285 = extract<47:40>(v3359)
  t286 = extract<39:32>(v3359)
  t287 = extract<31:24>(v3359)
  t288 = extract<23:16>(v3359)
  t289 = extract<15:8>(v3359)
  t290 = extract<63:56>(v3372)
  t291 = extract<55:48>(v3372)
  t292 = extract<47:40>(v3372)
  t293 = extract<39:32>(v3372)
  t294 = extract<31:24>(v3372)
  t295 = extract<23:16>(v3372)
  t296 = extract<15:8>(v3372)
  t297 = extract<63:56>(v3385)
  t298 = extract<55:48>(v3385)
  t299 = extract<47:40>(v3385)
  t300 = extract<39:32>(v3385)
  t301 = extract<31:24>(v3385)
  t302 = extract<23:16>(v3385)
  t303 = extract<15:8>(v3385)
  t304 = (v4589 - v4596)
  t305 = extract<31:0>(v4613)
  t306 = ((v4611 == 1) ? 0x1 : 0x0)
  t307 = (v4678 - v4685)
  t308 = extract<31:0>(v4702)
  t309 = ((v4700 == 1) ? 0x1 : 0x0)
  t310 = (v4778 - v4785)
  t311 = extract<31:0>(v4797)
  t312 = (((v4700 == 1) ? 0x1 : 0x0) & ((v4611 == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v4822)
  t314 = extract<63:56>(v4897)
  t315 = extract<55:48>(v4897)
  t316 = extract<47:40>(v4897)
  t317 = extract<39:32>(v4897)
  t318 = extract<31:24>(v4897)
  t319 = extract<23:16>(v4897)
  t320 = extract<15:8>(v4897)
  t321 = extract<63:56>(v6781)
  t322 = extract<55:48>(v6781)
  t323 = extract<47:40>(v6781)
  t324 = extract<39:32>(v6781)
  t325 = extract<31:24>(v6781)
  t326 = extract<23:16>(v6781)
  t327 = extract<15:8>(v6781)
  t328 = extract<31:0>(v6908)
  t329 = (v6918 & 0x7fffff)
  t330 = extract<31:0>(v6975)
  t331 = -(v6942)
  t332 = (v6982 + extract<31:0>(v7008))
  t333 = (v7027 & 0x7fffff)
  t334 = (v7027 - v6985)
  t335 = (v7046 - extract<31:0>(v7025))
  t336 = (0x7fffff & v7055)
  t337 = extract<31:0>(v7086)
  t338 = -(v7038)
  t339 = (extract<31:0>(v6975) + extract<31:0>(v7008))
  t340 = (v7138 & 0x7fffff)
  t341 = (extract<31:0>(v7161) & extract<31:0>(v7008))
  t342 = (v7163 | extract<31:0>(v7136))
  t343 = (v7064 - v7038)
  t344 = extract<63:56>(v6668)
  t345 = extract<55:48>(v6668)
  t346 = extract<47:40>(v6668)
  t347 = extract<39:32>(v6668)
  t348 = extract<31:24>(v6668)
  t349 = extract<23:16>(v6668)
  t350 = extract<15:8>(v6668)
  t351 = extract<63:56>(v7220)
  t352 = extract<55:48>(v7220)
  t353 = extract<47:40>(v7220)
  t354 = extract<39:32>(v7220)
  t355 = extract<31:24>(v7220)
  t356 = extract<23:16>(v7220)
  t357 = extract<15:8>(v7220)
  t358 = extract<63:56>(v6900)
  t359 = extract<55:48>(v6900)
  t360 = extract<47:40>(v6900)
  t361 = extract<39:32>(v6900)
  t362 = extract<31:24>(v6900)
  t363 = extract<23:16>(v6900)
  t364 = extract<15:8>(v6900)
  t365 = (v6985 + extract<31:0>(v7025))
  t366 = -(v7259)
  t367 = (v7268 & 0x7fffff)
  t368 = (extract<31:0>(v7291) & extract<31:0>(v7025))
  t369 = (v7293 | extract<31:0>(v7257))
  t370 = (v7301 + v7113)
  t371 = (v7320 + v7171)
  t372 = (v7329 - v7309)
  t373 = extract<63:56>(v7519)
  t374 = extract<55:48>(v7519)
  t375 = extract<47:40>(v7519)
  t376 = extract<39:32>(v7519)
  t377 = extract<31:24>(v7519)
  t378 = extract<23:16>(v7519)
  t379 = extract<15:8>(v7519)
  t380 = extract<63:56>(v7736)
  t381 = extract<55:48>(v7736)
  t382 = extract<47:40>(v7736)
  t383 = extract<39:32>(v7736)
  t384 = extract<31:24>(v7736)
  t385 = extract<23:16>(v7736)
  t386 = extract<15:8>(v7736)
  t387 = extract<63:56>(v8239)
  t388 = extract<55:48>(v8239)
  t389 = extract<47:40>(v8239)
  t390 = extract<39:32>(v8239)
  t391 = extract<31:24>(v8239)
  t392 = extract<23:16>(v8239)
  t393 = extract<15:8>(v8239)
  t394 = extract<63:56>(v8260)
  t395 = extract<55:48>(v8260)
  t396 = extract<47:40>(v8260)
  t397 = extract<39:32>(v8260)
  t398 = extract<31:24>(v8260)
  t399 = extract<23:16>(v8260)
  t400 = extract<15:8>(v8260)
  t401 = (v8354 & extract<31:0>(v4797))
  t402 = extract<31:0>(v8401)
  t403 = (v8487 - 0x7912447f)
  t404 = (extract<31:0>(v8786) - 0xc689a36c)
  t405 = extract<63:56>(v9231)
  t406 = extract<55:48>(v9231)
  t407 = extract<47:40>(v9231)
  t408 = extract<39:32>(v9231)
  t409 = extract<31:24>(v9231)
  t410 = extract<23:16>(v9231)
  t411 = extract<15:8>(v9231)
  t412 = extract<63:56>(v9820)
  t413 = extract<55:48>(v9820)
  t414 = extract<47:40>(v9820)
  t415 = extract<39:32>(v9820)
  t416 = extract<31:24>(v9820)
  t417 = extract<23:16>(v9820)
  t418 = extract<15:8>(v9820)
  t419 = extract<63:56>(v9995)
  t420 = extract<55:48>(v9995)
  t421 = extract<47:40>(v9995)
  t422 = extract<39:32>(v9995)
  t423 = extract<31:24>(v9995)
  t424 = extract<23:16>(v9995)
  t425 = extract<15:8>(v9995)
  t426 = extract<63:56>(v10008)
  t427 = extract<55:48>(v10008)
  t428 = extract<47:40>(v10008)
  t429 = extract<39:32>(v10008)
  t430 = extract<31:24>(v10008)
  t431 = extract<23:16>(v10008)
  t432 = extract<15:8>(v10008)
  t433 = extract<63:56>(v10021)
  t434 = extract<55:48>(v10021)
  t435 = extract<47:40>(v10021)
  t436 = extract<39:32>(v10021)
  t437 = extract<31:24>(v10021)
  t438 = extract<23:16>(v10021)
  t439 = extract<15:8>(v10021)
  t440 = extract<63:56>(v10034)
  t441 = extract<55:48>(v10034)
  t442 = extract<47:40>(v10034)
  t443 = extract<39:32>(v10034)
  t444 = extract<31:24>(v10034)
  t445 = extract<23:16>(v10034)
  t446 = extract<15:8>(v10034)
  t447 = extract<63:56>(v10047)
  t448 = extract<55:48>(v10047)
  t449 = extract<47:40>(v10047)
  t450 = extract<39:32>(v10047)
  t451 = extract<31:24>(v10047)
  t452 = extract<23:16>(v10047)
  t453 = extract<15:8>(v10047)
  t454 = extract<63:56>(v10060)
  t455 = extract<55:48>(v10060)
  t456 = extract<47:40>(v10060)
  t457 = extract<39:32>(v10060)
  t458 = extract<31:24>(v10060)
  t459 = extract<23:16>(v10060)
  t460 = extract<15:8>(v10060)
  t461 = extract<63:56>(v10073)
  t462 = extract<55:48>(v10073)
  t463 = extract<47:40>(v10073)
  t464 = extract<39:32>(v10073)
  t465 = extract<31:24>(v10073)
  t466 = extract<23:16>(v10073)
  t467 = extract<15:8>(v10073)
  t468 = extract<63:56>(v10086)
  t469 = extract<55:48>(v10086)
  t470 = extract<47:40>(v10086)
  t471 = extract<39:32>(v10086)
  t472 = extract<31:24>(v10086)
  t473 = extract<23:16>(v10086)
  t474 = extract<15:8>(v10086)
  t475 = extract<63:56>(v10753)
  t476 = extract<55:48>(v10753)
  t477 = extract<47:40>(v10753)
  t478 = extract<39:32>(v10753)
  t479 = extract<31:24>(v10753)
  t480 = extract<23:16>(v10753)
  t481 = extract<15:8>(v10753)
  t482 = extract<31:0>(v10861)
  t483 = (v10852 - v10845)
  t484 = (extract<31:0>(v10861) + zext<?>(v10887))
  t485 = (v10893 - (v10877 + zext<?>(v10911)))
  t486 = extract<63:56>(v10810)
  t487 = extract<55:48>(v10810)
  t488 = extract<47:40>(v10810)
  t489 = extract<39:32>(v10810)
  t490 = extract<31:24>(v10810)
  t491 = extract<23:16>(v10810)
  t492 = extract<15:8>(v10810)
  t493 = extract<63:56>(v10990)
  t494 = extract<55:48>(v10990)
  t495 = extract<47:40>(v10990)
  t496 = extract<39:32>(v10990)
  t497 = extract<31:24>(v10990)
  t498 = extract<23:16>(v10990)
  t499 = extract<15:8>(v10990)
  t500 = extract<63:56>(v11088)
  t501 = extract<55:48>(v11088)
  t502 = extract<47:40>(v11088)
  t503 = extract<39:32>(v11088)
  t504 = extract<31:24>(v11088)
  t505 = extract<23:16>(v11088)
  t506 = extract<15:8>(v11088)
  t507 = extract<63:56>(v11206)
  t508 = extract<55:48>(v11206)
  t509 = extract<47:40>(v11206)
  t510 = extract<39:32>(v11206)
  t511 = extract<31:24>(v11206)
  t512 = extract<23:16>(v11206)
  t513 = extract<15:8>(v11206)
  t514 = extract<63:56>(v11241)
  t515 = extract<55:48>(v11241)
  t516 = extract<47:40>(v11241)
  t517 = extract<39:32>(v11241)
  t518 = extract<31:24>(v11241)
  t519 = extract<23:16>(v11241)
  t520 = extract<15:8>(v11241)
  t521 = extract<63:56>(v11306)
  t522 = extract<55:48>(v11306)
  t523 = extract<47:40>(v11306)
  t524 = extract<39:32>(v11306)
  t525 = extract<31:24>(v11306)
  t526 = extract<23:16>(v11306)
  t527 = extract<15:8>(v11306)
  t528 = extract<63:56>(v11585)
  t529 = extract<55:48>(v11585)
  t530 = extract<47:40>(v11585)
  t531 = extract<39:32>(v11585)
  t532 = extract<31:24>(v11585)
  t533 = extract<23:16>(v11585)
  t534 = extract<15:8>(v11585)
  t535 = extract<63:56>(v11593)
  t536 = extract<55:48>(v11593)
  t537 = extract<47:40>(v11593)
  t538 = extract<39:32>(v11593)
  t539 = extract<31:24>(v11593)
  t540 = extract<23:16>(v11593)
  t541 = extract<15:8>(v11593)
  t542 = extract<63:56>(v11625)
  t543 = extract<55:48>(v11625)
  t544 = extract<47:40>(v11625)
  t545 = extract<39:32>(v11625)
  t546 = extract<31:24>(v11625)
  t547 = extract<23:16>(v11625)
  t548 = extract<15:8>(v11625)
  t549 = extract<63:56>(v11623)
  t550 = extract<55:48>(v11623)
  t551 = extract<47:40>(v11623)
  t552 = extract<39:32>(v11623)
  t553 = extract<31:24>(v11623)
  t554 = extract<23:16>(v11623)
  t555 = extract<15:8>(v11623)
  t556 = extract<7:0>(v11771)
  t557 = (0x2 * extract<7:0>(v11771))
  t558 = (0x3 * extract<7:0>(v11771))
  t559 = (0x4 * extract<7:0>(v11771))
  t560 = (0x5 * extract<7:0>(v11771))
  t561 = (0x6 * extract<7:0>(v11771))
  t562 = (0x7 * extract<7:0>(v11771))
  t563 = (0x8 * extract<7:0>(v11771))
  t564 = (0x9 * extract<7:0>(v11771))
  t565 = (0xa * extract<7:0>(v11771))
  t566 = (0xb * extract<7:0>(v11771))
  t567 = (0xc * extract<7:0>(v11771))
  t568 = (0xd * extract<7:0>(v11771))
  t569 = (0xe * extract<7:0>(v11771))
  t570 = (0xf * extract<7:0>(v11771))
  t571 = (0x10 * extract<7:0>(v11771))
  t572 = (0x11 * extract<7:0>(v11771))
  t573 = (0x12 * extract<7:0>(v11771))
  t574 = (0x13 * extract<7:0>(v11771))
  t575 = (0x14 * extract<7:0>(v11771))
  t576 = (0x15 * extract<7:0>(v11771))
  t577 = (0x16 * extract<7:0>(v11771))
  t578 = (0x17 * extract<7:0>(v11771))
  t579 = (0x18 * extract<7:0>(v11771))
  t580 = (0x19 * extract<7:0>(v11771))
  t581 = (0x1a * extract<7:0>(v11771))
  t582 = (0x1b * extract<7:0>(v11771))
  t583 = (0x1c * extract<7:0>(v11771))
  t584 = (0x1d * extract<7:0>(v11771))
  t585 = (0x1e * extract<7:0>(v11771))
  t586 = (0x1f * extract<7:0>(v11771))
  t587 = (0x20 * extract<7:0>(v11771))
  t588 = (0x21 * extract<7:0>(v11771))
  t589 = (0x22 * extract<7:0>(v11771))
  t590 = (0x23 * extract<7:0>(v11771))
  t591 = (0x24 * extract<7:0>(v11771))
  t592 = (0x25 * extract<7:0>(v11771))
  t593 = (0x26 * extract<7:0>(v11771))
  t594 = (0x27 * extract<7:0>(v11771))
  t595 = (0x28 * extract<7:0>(v11771))
  t596 = (0x29 * extract<7:0>(v11771))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ef9ce6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fe908a: mov rbp, rsp
    rbp = v2770;

    // 0x140fe9098: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140fe90a0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fe90a8: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fe90c4: mov rdx, rax
    rdx = v2818;

    // 0x140fe90de: mov r10, rcx
    r10 = v2805;

    // 0x140fe90e1: mov r11, rcx
    r11 = v2805;

    // 0x140fe90e4: xor r10, r9
    r10 = v2832;

    // 0x140fe90eb: mov rcx, r10
    rcx = v2845;

    // 0x140fe90f2: mov rdi, r10
    rdi = v2845;

    // 0x140fe9110: mov r10, r11
    r10 = v2836;

    // 0x140fe9113: mov r15, r11
    r15 = v2836;

    // 0x140fe9116: xor r10, r9
    r10 = v2893;

    // 0x140fe911d: mov rcx, r10
    rcx = v2906;

    // 0x140fe9124: mov r11, r10
    r11 = v2906;

    // 0x140fe9138: mov r13, r11
    r13 = v2942;

    // 0x140fe9152: mov r10, r15
    r10 = v2897;

    // 0x140fe9159: xor r10, rdi
    r10 = v2964;

    // 0x140fe9160: mov rcx, r10
    rcx = v2986;

    // 0x140fe9167: mov r11, r10
    r11 = v2986;

    // 0x140fe9191: or rcx, r9
    rcx = v2957;

    // 0x140fe91a2: mov r10, r15
    r10 = v2897;

    // 0x140fe91a5: xor r10, r9
    r10 = v3069;

    // 0x140fe91ac: mov rcx, r10
    rcx = v3080;

    // 0x140fe91b3: mov r11, r10
    r11 = v3080;

    // 0x140fe91e5: imul rcx, r9
    rcx = v3137;

    // 0x140fe91e9: mov r15, r9
    r15 = v3143;

    // 0x140fe920d: mov r10, rbx
    r10 = v2807;

    // 0x140fe9214: mov rdi, r9
    rdi = v3189;

    // 0x140fe921e: mov r9, r13
    r9 = v3193;

    // 0x140fe9234: add rsi, r8
    rsi = v3229;

    // 0x140fe923d: mov r11, r12
    r11 = v2673;

    // 0x140fe9240: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140fe924b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140fe9254: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140fe9269: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fe9275: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140fe9284: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x140fe928c: mov r8, qword ptr [r11 + 0xe8]
    r8 = v2051;

    // 0x140fe929a: mov r8, qword ptr [r11 + 0x100]
    r8 = v2055;

    // 0x140fe92a8: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x140fe92b6: mov r8, qword ptr [r11 + 0x170]
    r8 = v2049;

    // 0x140fe92d9: mov r11, r10
    r11 = v3187;

    // 0x140fe92f0: imul r10, r15
    r10 = v3425;

    // 0x140fe9304: add rsi, r8
    rsi = v3455;

    // 0x140fe9326: mov rbx, r11
    rbx = v3406;

    // 0x140fe9339: imul rdx, r15
    rdx = v3511;

    // 0x140fe933d: mov rcx, r15
    rcx = v3154;

    // 0x140fe9340: mov r11, r12
    r11 = v3344;

    // 0x140fe9353: mov r15, rbx
    r15 = v3499;

    // 0x140fe938e: sub r8, rbx
    r8 = v3614;

    // 0x140fe93a1: add rsi, rbx
    rsi = v3657;

    // 0x140fe93af: add rsi, r8
    rsi = v3665;

    // 0x140fe93ed: imul rax, rcx
    rax = v3738;

    // 0x140fe93f1: mov r12, rcx
    r12 = v3523;

    // 0x140fe9402: add rdx, rsi
    rdx = v3795;

    // 0x140fe9436: mov r9, qword ptr [rbp - 0x70]
    r9 = v2897;

    // 0x140fe943a: xor r9, r8
    r9 = v3859;

    // 0x140fe9441: mov rcx, r9
    rcx = v3870;

    // 0x140fe9448: mov rdi, r9
    rdi = v3870;

    // 0x140fe9455: imul rcx, r13
    rcx = v3842;

    // 0x140fe9464: mov r14, rdi
    r14 = v3923;

    // 0x140fe9475: mov rbx, r10
    rbx = v3698;

    // 0x140fe9478: mov r8, r10
    r8 = v3698;

    // 0x140fe947b: xor r8, rdi
    r8 = v3940;

    // 0x140fe9482: mov rcx, r8
    rcx = v3953;

    // 0x140fe9489: mov r10, r8
    r10 = v3953;

    // 0x140fe94a0: mov r11, rbx
    r11 = v3942;

    // 0x140fe94a3: mov r15, rbx
    r15 = v3942;

    // 0x140fe94a6: xor r11, r9
    r11 = v3989;

    // 0x140fe94ad: mov rcx, r11
    rcx = v4002;

    // 0x140fe94b4: mov r8, r11
    r8 = v4002;

    // 0x140fe94c9: mov r13, qword ptr [rbp - 0x90]
    r13 = v2953;

    // 0x140fe94e7: imul rdi, r12
    rdi = v4068;

    // 0x140fe9510: mov r11, rbx
    r11 = v3942;

    // 0x140fe9513: xor r11, r10
    r11 = v4112;

    // 0x140fe951a: mov rcx, r11
    rcx = v4123;

    // 0x140fe9521: mov rbx, r11
    rbx = v4123;

    // 0x140fe9557: mov rbx, r15
    rbx = v3993;

    // 0x140fe955a: xor rbx, r11
    rbx = v4195;

    // 0x140fe9561: mov rcx, rbx
    rcx = v4206;

    // 0x140fe9568: mov r14, rbx
    r14 = v4206;

    // 0x140fe95ad: mov r10, r15
    r10 = v3993;

    // 0x140fe95b0: xor r10, r9
    r10 = v4304;

    // 0x140fe95b7: mov rcx, r10
    rcx = v4315;

    // 0x140fe95be: mov r14, r10
    r14 = v4315;

    // 0x140fe95e0: mov rcx, r14
    rcx = v4373;

    // 0x140fe95fd: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3279;

    // 0x140fe9601: mov r10, rbx
    r10 = v4413;

    // 0x140fe9604: xor r10, r9
    r10 = t1;

    // 0x140fe9607: imul r10, r9
    r10 = t2;

    // 0x140fe960b: mov rcx, r10
    rcx = v4424;

    // 0x140fe960e: shr rcx, 0x3c
    rcx = t3;

    // 0x140fe9612: mov r8, r10
    r8 = v4424;

    // 0x140fe9615: shr r8, 0x20
    r8 = t4;

    // 0x140fe9619: shr r8, cl
    r8 = t5;

    // 0x140fe9620: add rsi, rdi
    rsi = v4076;

    // 0x140fe9623: xor r8, r10
    r8 = t6;

    // 0x140fe9626: imul r8, r9
    r8 = t7;

    // 0x140fe9634: mov r9, rbx
    r9 = v4413;

    // 0x140fe9637: mov r11, rbx
    r11 = v4413;

    // 0x140fe963a: xor r9, rdi
    r9 = t8;

    // 0x140fe963d: imul r9, rdi
    r9 = t9;

    // 0x140fe9641: mov rcx, r9
    rcx = v4489;

    // 0x140fe9644: shr rcx, 0x3c
    rcx = t10;

    // 0x140fe9648: mov r10, r9
    r10 = v4489;

    // 0x140fe964b: shr r10, 0x20
    r10 = t11;

    // 0x140fe964f: shr r10, cl
    r10 = t12;

    // 0x140fe9652: xor r10, r9
    r10 = t13;

    // 0x140fe9655: imul r10, rdi
    r10 = t14;

    // 0x140fe9659: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3545;

    // 0x140fe965d: mov r14, qword ptr [rbp - 0x98]
    r14 = v3191;

    // 0x140fe9683: mov r13, rdi
    r13 = v4572;

    // 0x140fe968a: xor r10, r8
    r10 = t15;

    // 0x140fe969c: sete dil
    rdi = t16;

    // 0x140fe96a0: mov ebx, edi
    rbx = t17;

    // 0x140fe96af: mov r9, r11
    r9 = v4480;

    // 0x140fe96b2: mov r12, r11
    r12 = v4480;

    // 0x140fe96b5: xor r9, rdi
    r9 = t18;

    // 0x140fe96b8: imul r9, rdi
    r9 = t19;

    // 0x140fe96bc: mov rcx, r9
    rcx = v4638;

    // 0x140fe96bf: shr rcx, 0x3c
    rcx = t20;

    // 0x140fe96c3: mov r10, r9
    r10 = v4638;

    // 0x140fe96c6: shr r10, 0x20
    r10 = t21;

    // 0x140fe96ca: shr r10, cl
    r10 = t22;

    // 0x140fe96cd: xor r10, r9
    r10 = t23;

    // 0x140fe96d0: imul r10, rdi
    r10 = t24;

    // 0x140fe96d4: xor r10, r8
    r10 = t25;

    // 0x140fe96e6: sete dil
    rdi = t26;

    // 0x140fe96ea: mov r11d, edi
    r11 = t27;

    // 0x140fe96fd: mov r9, r12
    r9 = v4629;

    // 0x140fe9700: xor r9, rdi
    r9 = t28;

    // 0x140fe9703: imul r9, rdi
    r9 = t29;

    // 0x140fe9707: mov rcx, r9
    rcx = v4725;

    // 0x140fe970a: shr rcx, 0x3c
    rcx = t30;

    // 0x140fe970e: mov r10, r9
    r10 = v4725;

    // 0x140fe9711: shr r10, 0x20
    r10 = t31;

    // 0x140fe9715: shr r10, cl
    r10 = t32;

    // 0x140fe9726: xor r10, r9
    r10 = t33;

    // 0x140fe9729: imul r10, rdi
    r10 = t34;

    // 0x140fe972d: xor r10, r8
    r10 = t35;

    // 0x140fe9742: sete cl
    rcx = t36;

    // 0x140fe974b: mov eax, r11d
    rax = t27;

    // 0x140fe974e: and al, bl
    rax = t37;

    // 0x140fe9753: movzx eax, al
    rax = t38;

    // 0x140fe9758: mov rdi, rcx
    rdi = v4826;

    // 0x140fe976c: mov rdx, r12
    rdx = v4629;

    // 0x140fe976f: xor rdx, rax
    rdx = t39;

    // 0x140fe9772: imul rdx, rax
    rdx = t40;

    // 0x140fe9776: mov rcx, rdx
    rcx = v4857;

    // 0x140fe9779: shr rcx, 0x3c
    rcx = t41;

    // 0x140fe977d: mov r9, rdx
    r9 = v4857;

    // 0x140fe9780: shr r9, 0x20
    r9 = t42;

    // 0x140fe9784: shr r9, cl
    r9 = t43;

    // 0x140fe9787: xor r9, rdx
    r9 = t44;

    // 0x140fe978a: imul r9, rax
    r9 = t45;

    // 0x140fe978e: xor r9, r8
    r9 = t46;

    // 0x140fe9798: mov rax, r9
    rax = v4897;

    // 0x140fe979b: sub rax, rsi
    rax = t47;

    // 0x140fe979e: sub rax, r13
    rax = v4917;

    // 0x140fe97ab: add rcx, rax
    rcx = t48;

    // 0x140fe97ae: mov rax, qword ptr [rbp - 0x80]
    rax = v3305;

    // 0x140fe97b2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3901;

    // 0x140fe97c2: mov r11, r15
    r11 = v3993;

    // 0x140fe97c5: mov rax, r15
    rax = v3993;

    // 0x140fe97e9: mov r12, r11
    r12 = v4964;

    // 0x140fe98f6: mov rdx, r12
    rdx = v5480;

    // 0x140fe98f9: xor rdx, rax
    rdx = v5487;

    // 0x140fe9900: mov rcx, rdx
    rcx = v5498;

    // 0x140fe9907: mov rdi, rdx
    rdi = v5498;

    // 0x140fe9922: mov rdx, r12
    rdx = v5480;

    // 0x140fe9925: xor rdx, rax
    rdx = v5538;

    // 0x140fe992c: mov rcx, rdx
    rcx = v5549;

    // 0x140fe9933: mov rsi, rdx
    rsi = v5549;

    // 0x140fe994e: mov rax, qword ptr [rbp - 0x30]
    rax = v4572;

    // 0x140fe9952: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4457;

    // 0x140fe9956: lea r14, [rcx + rax]
    r14 = v5609;

    // 0x140fe995a: add r14, qword ptr [rbp - 0x40]
    r14 = v5611;

    // 0x140fe995e: mov rdx, rsi
    rdx = v5589;

    // 0x140fe996e: mov r9, r12
    r9 = v5480;

    // 0x140fe9971: xor r9, r8
    r9 = v5631;

    // 0x140fe9978: mov rcx, r9
    rcx = v5642;

    // 0x140fe997f: mov r10, r9
    r10 = v5642;

    // 0x140fe99d2: mov r8, r12
    r8 = v5480;

    // 0x140fe99d5: xor r8, rdx
    r8 = v5737;

    // 0x140fe99dc: mov rcx, r8
    rcx = v5759;

    // 0x140fe99e3: mov r9, r8
    r9 = v5759;

    // 0x140fe9a2a: mov r9, r12
    r9 = v5480;

    // 0x140fe9a2d: xor r9, r8
    r9 = v5853;

    // 0x140fe9a34: mov rcx, r9
    rcx = v5864;

    // 0x140fe9a3b: mov r10, r9
    r10 = v5864;

    // 0x140fe9a7d: mov rax, qword ptr [rbp - 0x70]
    rax = v2897;

    // 0x140fe9a81: mov r10, rax
    r10 = v5942;

    // 0x140fe9a84: xor r10, r8
    r10 = v5940;

    // 0x140fe9a8b: mov rcx, r10
    rcx = v5953;

    // 0x140fe9a92: mov r9, r10
    r9 = v5953;

    // 0x140fe9ab0: mov r8, rax
    r8 = v5942;

    // 0x140fe9ab3: xor r8, rdx
    r8 = v6000;

    // 0x140fe9aba: mov rcx, r8
    rcx = v6011;

    // 0x140fe9ac1: mov r10, r8
    r10 = v6011;

    // 0x140fe9ac8: shr r10, cl
    r10 = v6026;

    // 0x140fe9ad2: mov r15, r10
    r15 = v6047;

    // 0x140fe9ad9: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3612;

    // 0x140fe9ae3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3545;

    // 0x140fe9ae9: add r14, rsi
    r14 = v5613;

    // 0x140fe9b2c: mov r9, rax
    r9 = v5942;

    // 0x140fe9b2f: xor r9, rdx
    r9 = v6140;

    // 0x140fe9b36: mov rcx, r9
    rcx = v6151;

    // 0x140fe9b3d: mov r10, r9
    r10 = v6151;

    // 0x140fe9b7f: xor rax, r9
    rax = v6235;

    // 0x140fe9b86: mov rcx, rax
    rcx = v6244;

    // 0x140fe9b8d: mov r11, rax
    r11 = v6244;

    // 0x140fe9bc7: mov r9, rcx
    r9 = v6321;

    // 0x140fe9bca: mov rcx, r15
    rcx = v6051;

    // 0x140fe9bd9: sub rcx, qword ptr [rbp - 0x30]
    rcx = v6350;

    // 0x140fe9bdd: sub rcx, qword ptr [rbp - 0x40]
    rcx = v6358;

    // 0x140fe9be1: sub rcx, rsi
    rcx = v6366;

    // 0x140fe9be4: sub rcx, r8
    rcx = v6374;

    // 0x140fe9bfb: add r14, r8
    r14 = v6400;

    // 0x140fe9c0b: mov rax, rcx
    rax = v6418;

    // 0x140fe9c16: mov r11, qword ptr [rbp - 0x20]
    r11 = v3477;

    // 0x140fe9c1a: mov rsi, r11
    rsi = v6445;

    // 0x140fe9c24: mov rbx, r9
    rbx = v6328;

    // 0x140fe9c2e: add rax, rdx
    rax = v6426;

    // 0x140fe9c3f: mov rdx, rsi
    rdx = v6449;

    // 0x140fe9c49: mov rax, qword ptr [rbp - 0x28]
    rax = v3279;

    // 0x140fe9c4d: imul rcx, rax
    rcx = t49;

    // 0x140fe9c51: sub rax, rsi
    rax = v6507;

    // 0x140fe9c54: mov r10, qword ptr [rbp - 0x68]
    r10 = v3523;

    // 0x140fe9c58: mov r8, r10
    r8 = v6521;

    // 0x140fe9c5b: imul r8, rax
    r8 = v6513;

    // 0x140fe9c5f: sub rdx, r8
    rdx = t50;

    // 0x140fe9c67: lea r9, [r8 + rsi]
    r9 = v6525;

    // 0x140fe9c6b: add r8, rdx
    r8 = v6525;

    // 0x140fe9c6e: sub rax, r8
    rax = t51;

    // 0x140fe9c71: sub rcx, r8
    rcx = t52;

    // 0x140fe9c74: sub rcx, rsi
    rcx = v6559;

    // 0x140fe9c77: add rdx, r9
    rdx = v6541;

    // 0x140fe9c7a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4826;

    // 0x140fe9c81: or r8, qword ptr [rbp - 0xf8]
    r8 = v4533;

    // 0x140fe9c88: mov rsi, rax
    rsi = v6551;

    // 0x140fe9c8f: mov r9, r8
    r9 = v6585;

    // 0x140fe9c92: sub rcx, rsi
    rcx = v6567;

    // 0x140fe9c95: sub rax, rsi
    rax = v6551;

    // 0x140fe9c98: add rdx, rsi
    rdx = v6575;

    // 0x140fe9ca6: sub rax, rcx
    rax = v6608;

    // 0x140fe9ca9: add rdx, rcx
    rdx = v6616;

    // 0x140fe9cac: or rbx, qword ptr [rbp - 0x10]
    rbx = v6088;

    // 0x140fe9cb4: mov rcx, rbx
    rcx = v6655;

    // 0x140fe9cb7: add rdx, rax
    rdx = v6647;

    // 0x140fe9cda: mov r10, r9
    r10 = v6598;

    // 0x140fe9ce1: or r10, rcx
    r10 = v6666;

    // 0x140fe9ce4: mov r14, rcx
    r14 = v6666;

    // 0x140fe9ceb: or r10, rax
    r10 = v6700;

    // 0x140fe9cee: mov rax, qword ptr [rbp - 0x88]
    rax = v3292;

    // 0x140fe9cf5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3372;

    // 0x140fe9cfc: sub rax, rcx
    rax = t53;

    // 0x140fe9cff: or r10, r13
    r10 = v6740;

    // 0x140fe9d06: imul rax, r10
    rax = v6751;

    // 0x140fe9d0a: add rax, rcx
    rax = t54;

    // 0x140fe9d20: or rdi, qword ptr [rbp - 0x100]
    rdi = v5824;

    // 0x140fe9d27: or rdi, qword ptr [rbp - 0x108]
    rdi = v5708;

    // 0x140fe9d39: or rax, r14
    rax = v6850;

    // 0x140fe9d46: imul rcx, rax
    rcx = v6864;

    // 0x140fe9d57: imul r13, qword ptr [rbp - 0x80]
    r13 = v3305;

    // 0x140fe9d66: imul rcx, rax
    rcx = v6884;

    // 0x140fe9d77: imul r15, qword ptr [rbp - 0x128]
    r15 = v3318;

    // 0x140fe9d7f: mov r8, r11
    r8 = v6445;

    // 0x140fe9d85: mov r9, qword ptr [rbp - 0x130]
    r9 = v3331;

    // 0x140fe9d8c: or eax, r9d
    rax = t55;

    // 0x140fe9d8f: lea esi, [r11 + r9]
    rsi = t56;

    // 0x140fe9d93: mov ecx, esi
    rcx = t56;

    // 0x140fe9da3: and ecx, r12d
    rcx = t57;

    // 0x140fe9db3: mov r10, r9
    r10 = v6908;

    // 0x140fe9db6: shr r10, 0x17
    r10 = t58;

    // 0x140fe9dba: lea r14d, [r8 + r10]
    r14 = t59;

    // 0x140fe9dbe: or r8d, r10d
    r8 = t60;

    // 0x140fe9dc5: seta al
    rax = t61;

    // 0x140fe9dcd: seta r11b
    r11 = t62;

    // 0x140fe9dd1: add r14d, eax
    r14 = t63;

    // 0x140fe9dd4: mov ecx, r14d
    rcx = t63;

    // 0x140fe9dd7: and ecx, r12d
    rcx = t64;

    // 0x140fe9dda: sub r14d, r8d
    r14 = t65;

    // 0x140fe9ddd: sub r14d, r11d
    r14 = t66;

    // 0x140fe9de0: and r12d, r14d
    r12 = t67;

    // 0x140fe9de3: shl r14, 0x17
    r14 = t68;

    // 0x140fe9de7: or rsi, r14
    rsi = v7072;

    // 0x140fe9dea: shr r9, 0x2e
    r9 = t69;

    // 0x140fe9dee: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3477;

    // 0x140fe9dfa: or edi, r9d
    rdi = t70;

    // 0x140fe9e02: seta r14b
    r14 = t71;

    // 0x140fe9e06: add r10d, eax
    r10 = t72;

    // 0x140fe9e12: sete bl
    rbx = t73;

    // 0x140fe9e15: and ebx, eax
    rbx = t74;

    // 0x140fe9e17: or ebx, r14d
    rbx = t75;

    // 0x140fe9e1f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x140fe9e23: mov r10, qword ptr [rbp - 0x30]
    r10 = v6473;

    // 0x140fe9e2e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6781;

    // 0x140fe9e41: mov r10, rcx
    r10 = v7194;

    // 0x140fe9e44: seta al
    rax = t76;

    // 0x140fe9e47: add r8d, r11d
    r8 = t77;

    // 0x140fe9e4a: neg r8d
    r8 = t78;

    // 0x140fe9e56: sete cl
    rcx = t79;

    // 0x140fe9e59: and ecx, r11d
    rcx = t80;

    // 0x140fe9e5c: or ecx, eax
    rcx = t81;

    // 0x140fe9e5e: add ecx, edi
    rcx = t82;

    // 0x140fe9e60: mov rax, qword ptr [rbp - 0x20]
    rax = v7095;

    // 0x140fe9e64: add eax, r9d
    rax = t83;

    // 0x140fe9e67: add eax, ebx
    rax = t84;

    // 0x140fe9e69: sub eax, ecx
    rax = t85;

    // 0x140fe9e75: and rcx, rsi
    rcx = t86;

    // 0x140fe9e78: shl rax, 0x2e
    rax = t87;

    // 0x140fe9e7c: or rcx, rax
    rcx = t88;

    // 0x140fe9e89: mov rsi, rcx
    rsi = v7363;

    // 0x140fe9e8c: imul rsi, rax
    rsi = t89;

    // 0x140fe9e93: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3346;

    // 0x140fe9e9a: imul rax, rdx
    rax = t90;

    // 0x140fe9e9e: sub rdx, rcx
    rdx = t91;

    // 0x140fe9ea1: mov rdi, rdx
    rdi = v7391;

    // 0x140fe9ea4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3523;

    // 0x140fe9ea8: imul rdi, rbx
    rdi = v7399;

    // 0x140fe9eac: sub rsi, rdi
    rsi = t92;

    // 0x140fe9eaf: mov r15, qword ptr [rbp - 0x78]
    r15 = v4344;

    // 0x140fe9eb7: add rsi, rdi
    rsi = v7403;

    // 0x140fe9eba: sub rdx, rsi
    rdx = t93;

    // 0x140fe9ebd: sub rax, rsi
    rax = t94;

    // 0x140fe9ec0: add rsi, rcx
    rsi = t95;

    // 0x140fe9ec3: sub rax, rcx
    rax = t96;

    // 0x140fe9ec6: mov rcx, rdx
    rcx = v7429;

    // 0x140fe9ec9: mov r12, qword ptr [rbp - 0x28]
    r12 = v6598;

    // 0x140fe9ed1: add rsi, rcx
    rsi = v7445;

    // 0x140fe9ed4: sub rax, rcx
    rax = v7453;

    // 0x140fe9ed7: sub rdx, rcx
    rdx = v7429;

    // 0x140fe9eda: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5982;

    // 0x140fe9ee5: add rsi, rax
    rsi = v7469;

    // 0x140fe9ee8: sub rdx, rax
    rdx = v7485;

    // 0x140fe9ef0: add rdx, rsi
    rdx = v7499;

    // 0x140fe9f04: mov r8, qword ptr [rbp - 0x110]
    r8 = v5480;

    // 0x140fe9f0b: mov rsi, r8
    rsi = v7540;

    // 0x140fe9f0e: xor rsi, rdx
    rsi = v7538;

    // 0x140fe9f15: mov rcx, rsi
    rcx = v7551;

    // 0x140fe9f1c: mov rax, rsi
    rax = v7551;

    // 0x140fe9f32: xor r8, rax
    r8 = v7587;

    // 0x140fe9f39: mov rcx, r8
    rcx = v7596;

    // 0x140fe9f40: mov rdi, r8
    rdi = v7596;

    // 0x140fe9f56: mov r14, qword ptr [rbp - 0x38]
    r14 = v3385;

    // 0x140fe9f5a: mov r10, qword ptr [rbp - 0x118]
    r10 = v4964;

    // 0x140fe9f61: sub r14, r10
    r14 = v7647;

    // 0x140fe9f64: imul r14, qword ptr [rbp - 0x48]
    r14 = v7651;

    // 0x140fe9f69: mov rsi, rbx
    rsi = v7401;

    // 0x140fe9f6c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2897;

    // 0x140fe9f90: add rsi, rcx
    rsi = v7665;

    // 0x140fe9f9d: mov r9, rcx
    r9 = v7665;

    // 0x140fe9fa0: mov r11, rcx
    r11 = v7665;

    // 0x140fe9fa7: add r9, rdx
    r9 = v7673;

    // 0x140fe9fae: add rsi, r9
    rsi = v7709;

    // 0x140fe9fb5: add r14, r10
    r14 = v7659;

    // 0x140fe9fc1: sub rdx, r9
    rdx = v7673;

    // 0x140fe9fcb: mov rax, rdx
    rax = v7764;

    // 0x140fe9fd2: mov rcx, rdx
    rcx = v7764;

    // 0x140fe9fd5: mov r9, r11
    r9 = v7695;

    // 0x140fe9fd8: sub rcx, r11
    rcx = v7789;

    // 0x140fe9fdb: sub rcx, rax
    rcx = v7793;

    // 0x140fe9fde: add rcx, r8
    rcx = v7779;

    // 0x140fe9fe5: mov rdi, r13
    rdi = v7493;

    // 0x140fe9fec: add r9, rdx
    r9 = v7764;

    // 0x140fe9fef: sub r9, rax
    r9 = v7827;

    // 0x140fe9ff2: add rax, rcx
    rax = v7823;

    // 0x140fe9ff5: sub r9, rcx
    r9 = v7835;

    // 0x140fe9ff8: add rsi, rax
    rsi = v7843;

    // 0x140fe9ffb: sub rdx, rax
    rdx = v7764;

    // 0x140fe9ffe: mov r11, qword ptr [rbp - 0x10]
    r11 = v6088;

    // 0x140fea006: add rsi, r9
    rsi = v7877;

    // 0x140fea009: sub rdx, r9
    rdx = v7867;

    // 0x140fea00c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6328;

    // 0x140fea017: add rdx, rsi
    rdx = v7881;

    // 0x140fea01a: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x140fea02f: mov r13, qword ptr [rbp - 0x60]
    r13 = v3545;

    // 0x140fea040: mov r12, qword ptr [rbp - 0x158]
    r12 = v3359;

    // 0x140fea047: imul rax, r12
    rax = t97;

    // 0x140fea04b: mov r10, qword ptr [rbp - 0x150]
    r10 = v2803;

    // 0x140fea063: add rax, r8
    rax = t98;

    // 0x140fea066: imul rax, rbx
    rax = v7957;

    // 0x140fea074: mov r9, r10
    r9 = v7943;

    // 0x140fea077: mov rbx, r10
    rbx = v7943;

    // 0x140fea07e: add rsi, rax
    rsi = t99;

    // 0x140fea081: sub r9, rsi
    r9 = t100;

    // 0x140fea08e: add r10, r9
    r10 = t101;

    // 0x140fea098: mov rsi, r12
    rsi = v7937;

    // 0x140fea09b: imul rdx, r12
    rdx = t102;

    // 0x140fea09f: sub rsi, rcx
    rsi = t103;

    // 0x140fea0a2: sub rsi, rax
    rsi = t104;

    // 0x140fea0a5: sub rsi, r10
    rsi = v8030;

    // 0x140fea0b2: add rsi, r9
    rsi = t105;

    // 0x140fea0b5: add rdx, r8
    rdx = t106;

    // 0x140fea0b8: mov r9, qword ptr [rbp - 0x28]
    r9 = v6598;

    // 0x140fea0c0: sub rdx, rax
    rdx = t107;

    // 0x140fea0c3: sub rdx, r10
    rdx = v8070;

    // 0x140fea0c6: sub rdx, r9
    rdx = v8078;

    // 0x140fea0dd: sub rdi, rax
    rdi = t108;

    // 0x140fea0e0: sub rdi, r10
    rdi = v8115;

    // 0x140fea0e3: sub rdi, r9
    rdi = v8123;

    // 0x140fea0e6: sub rdi, rdx
    rdi = v8131;

    // 0x140fea0f3: add r8, rdi
    r8 = t109;

    // 0x140fea0f6: add rax, rcx
    rax = t110;

    // 0x140fea0f9: add rax, r10
    rax = v8157;

    // 0x140fea0fc: sub rsi, r9
    rsi = v8048;

    // 0x140fea0ff: add rax, r9
    rax = v8165;

    // 0x140fea102: sub rsi, rdx
    rsi = v8173;

    // 0x140fea105: add rax, rdx
    rax = v8181;

    // 0x140fea10c: sub rsi, r8
    rsi = v8189;

    // 0x140fea10f: add rax, r8
    rax = v8197;

    // 0x140fea11c: add rcx, rax
    rcx = t111;

    // 0x140fea123: add rcx, rsi
    rcx = v8227;

    // 0x140fea126: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x140fea131: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7736;

    // 0x140fea146: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3266;

    // 0x140fea157: mov rdx, rax
    rdx = v8285;

    // 0x140fea16a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3523;

    // 0x140fea16e: imul rax, rcx
    rax = v8297;

    // 0x140fea180: imul rcx, rax
    rcx = v8322;

    // 0x140fea197: mov edi, dword ptr [rbp - 0xcc]
    rdi = t112;

    // 0x140fea19d: and edi, dword ptr [rbp - 0xc8]
    rdi = t113;

    // 0x140fea1a3: mov r9, qword ptr [rbp - 0x98]
    r9 = v3191;

    // 0x140fea1aa: mov eax, dword ptr [rbp - 0x14]
    rax = t114;

    // 0x140fea1c2: add rdi, qword ptr [rbp - 0x148]
    rdi = t115;

    // 0x140fea1f8: mov ebx, edi
    rbx = t116;

    // 0x140fea1fa: sub ebx, r11d
    rbx = t117;

    // 0x140fea221: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3612;

    // 0x140fea298: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x140fea2a4: mov r11, qword ptr [rbp - 0x38]
    r11 = v8293;

    // 0x140fea2b4: mov r14, r11
    r14 = v8726;

    // 0x140fea2b7: mov r11, qword ptr [rbp - 0x78]
    r11 = v4344;

    // 0x140fea2ce: shr rdi, 0x20
    rdi = t118;

    // 0x140fea2d2: sub edi, esi
    rdi = t119;

    // 0x140fea331: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4373;

    // 0x140fea338: mov rdi, qword ptr [rbp - 0x140]
    rdi = v5589;

    // 0x140fea356: mov rdi, rsi
    rdi = v8990;

    // 0x140fea366: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5982;

    // 0x140fea371: add rsi, rax
    rsi = v9002;

    // 0x140fea386: mov r9, qword ptr [rbp - 0x20]
    r9 = v8307;

    // 0x140fea392: sub r9, rsi
    r9 = v9037;

    // 0x140fea3aa: sub r9, rdi
    r9 = v9045;

    // 0x140fea3c2: sub r9, r8
    r9 = v9067;

    // 0x140fea3cc: sub r9, rax
    r9 = v9089;

    // 0x140fea3e1: sub r9, rdx
    r9 = v9109;

    // 0x140fea3e4: mov r10, rdx
    r10 = v9127;

    // 0x140fea3e7: mov rdx, r9
    rdx = v9131;

    // 0x140fea3ff: add rcx, rsi
    rcx = v8328;

    // 0x140fea402: add rcx, rdi
    rcx = v9157;

    // 0x140fea405: add rcx, r8
    rcx = v9165;

    // 0x140fea408: add rcx, rax
    rcx = v9173;

    // 0x140fea40b: add rcx, r10
    rcx = v9181;

    // 0x140fea40e: add rcx, r9
    rcx = v9189;

    // 0x140fea429: pop rbp
    rbp = v2057;

    // 0x140232148: mov rbp, rsp
    rbp = v9236;

    // 0x140232152: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140232161: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1402321a3: mov rax, rdx
    rax = v9273;

    // 0x1402321ad: mov rdx, rsi
    rdx = v9271;

    // 0x1402321b0: mov rdi, rsi
    rdi = v9271;

    // 0x14023222e: imul rdx, r13
    rdx = v9436;

    // 0x140232256: mov r11, rax
    r11 = v9317;

    // 0x14023227d: imul rsi, r13
    rsi = v9516;

    // 0x140232288: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7903;

    // 0x14023229a: mov rdi, rdx
    rdi = v9565;

    // 0x14023229d: xor rdi, r9
    rdi = v9567;

    // 0x1402322a4: mov rcx, rdi
    rcx = v9578;

    // 0x1402322ab: mov rsi, rdi
    rsi = v9578;

    // 0x1402322bf: mov rax, rdx
    rax = v9565;

    // 0x1402322c2: xor rax, r8
    rax = v9607;

    // 0x1402322c9: mov rcx, rax
    rcx = v9618;

    // 0x1402322d0: mov r14, rax
    r14 = v9618;

    // 0x1402322e8: mov rax, r14
    rax = v9665;

    // 0x1402322f5: mov r14, rdx
    r14 = v9565;

    // 0x1402322f8: mov r8, rdx
    r8 = v9565;

    // 0x1402322fb: xor r8, rdi
    r8 = v9671;

    // 0x140232302: mov rcx, r8
    rcx = v9684;

    // 0x140232309: mov rdx, r8
    rdx = v9684;

    // 0x140232327: mov r8, r14
    r8 = v9673;

    // 0x14023232a: mov rdi, r14
    rdi = v9673;

    // 0x140232334: xor r8, r9
    r8 = v9731;

    // 0x14023233b: mov rcx, r8
    rcx = v9755;

    // 0x140232342: mov r14, r8
    r14 = v9755;

    // 0x140232370: xor rbx, qword ptr [r12 + 0x150]
    rbx = t120;

    // 0x140232383: imul r10, r13
    r10 = v9354;

    // 0x140232387: imul r15, r13
    r15 = v9400;

    // 0x140232395: mov r9, r12
    r9 = v8715;

    // 0x1402323b7: xor rdi, r8
    rdi = v9903;

    // 0x1402323be: mov rcx, rdi
    rcx = v9912;

    // 0x1402323c5: mov r13, rdi
    r13 = v9912;

    // 0x1402323ea: mov rax, qword ptr [r9]
    rax = v7196;

    // 0x1402323f1: mov r8, qword ptr [r9 + 8]
    r8 = v6668;

    // 0x1402323f5: mov rax, qword ptr [r9 + 0x30]
    rax = v7220;

    // 0x1402323fd: mov rax, qword ptr [r9 + 0x50]
    rax = v6900;

    // 0x140232405: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x140232410: mov rax, qword ptr [r9 + 0xe8]
    rax = v7519;

    // 0x14023241e: mov rax, qword ptr [r9 + 0x100]
    rax = v8239;

    // 0x14023242c: mov rax, qword ptr [r9 + 0x120]
    rax = v2057;

    // 0x14023243a: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140232445: mov rax, qword ptr [r9 + 0x170]
    rax = v8260;

    // 0x14023246c: mov r10, rcx
    r10 = v10109;

    // 0x14023247d: mov rsi, rdi
    rsi = v10103;

    // 0x140232480: xor rsi, rdx
    rsi = v10129;

    // 0x140232487: mov rcx, rsi
    rcx = v10140;

    // 0x14023248e: mov r13, rsi
    r13 = v10140;

    // 0x1402324a2: mov r14, rdi
    r14 = v10103;

    // 0x1402324a5: xor r14, rbx
    r14 = v10169;

    // 0x1402324ac: mov rcx, r14
    rcx = v10180;

    // 0x1402324b3: mov r15, r14
    r15 = v10180;

    // 0x1402324cf: mov r10, qword ptr [rbp - 0x30]
    r10 = v9306;

    // 0x1402324e3: sub rdx, r12
    rdx = v10246;

    // 0x1402324ed: imul rdx, rax
    rdx = v10248;

    // 0x140232514: mov r15, rdi
    r15 = v10103;

    // 0x140232517: mov rbx, rdi
    rbx = v10103;

    // 0x14023251a: xor rbx, r11
    rbx = v10306;

    // 0x140232521: mov rcx, rbx
    rcx = v10319;

    // 0x140232528: mov r14, rbx
    r14 = v10319;

    // 0x14023253c: mov rax, qword ptr [rbp - 0x18]
    rax = v9456;

    // 0x140232540: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9546;

    // 0x140232577: mov r10, r15
    r10 = v10308;

    // 0x14023257e: xor r10, rbx
    r10 = v10418;

    // 0x140232585: mov rcx, r10
    rcx = v10440;

    // 0x14023258c: mov r14, r10
    r14 = v10440;

    // 0x1402325c6: xor r15, r14
    r15 = v10517;

    // 0x1402325cd: mov rcx, r15
    rcx = v10526;

    // 0x1402325d4: mov r10, r15
    r10 = v10526;

    // 0x1402325ea: mov rcx, r10
    rcx = v10573;

    // 0x1402325ed: sub rcx, r12
    rcx = v10580;

    // 0x140232600: add r12, qword ptr [rbp - 0x40]
    r12 = v9980;

    // 0x140232618: add rax, rsi
    rax = v10626;

    // 0x14023261f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10008;

    // 0x140232623: sub r8, rsi
    r8 = t121;

    // 0x140232626: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9317;

    // 0x140232630: mov rdx, r9
    rdx = v10101;

    // 0x14023263b: add r8, rsi
    r8 = v10657;

    // 0x14023264c: sub rdx, r8
    rdx = t122;

    // 0x14023264f: mov r11, qword ptr [rbp - 0x48]
    r11 = v10256;

    // 0x140232653: imul rdx, r11
    rdx = v10711;

    // 0x140232657: sub rcx, r8
    rcx = t122;

    // 0x14023265a: add r8, rdx
    r8 = t123;

    // 0x14023265d: sub rcx, rdx
    rcx = t124;

    // 0x140232664: add rcx, r8
    rcx = v10733;

    // 0x140232667: mov r12, qword ptr [rbp - 0x58]
    r12 = v9875;

    // 0x140232674: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10073;

    // 0x140232678: mov rax, qword ptr [rbp - 0x68]
    rax = v9995;

    // 0x14023267c: sub rcx, rax
    rcx = t125;

    // 0x14023267f: mov r13, rbx
    r13 = v10555;

    // 0x140232682: or r13, r11
    r13 = v10719;

    // 0x140232685: imul rcx, r13
    rcx = v10789;

    // 0x140232689: add rcx, rax
    rcx = t126;

    // 0x14023268c: mov rsi, r9
    rsi = v10101;

    // 0x14023268f: mov rax, qword ptr [rbp - 0x70]
    rax = v10021;

    // 0x140232693: or rsi, rax
    rsi = v10820;

    // 0x140232696: lea rdx, [r9 + rax]
    rdx = v10820;

    // 0x14023269a: mov rdi, rdx
    rdi = v10829;

    // 0x1402326aa: mov r8, rax
    r8 = v10820;

    // 0x1402326ad: and r8, rsi
    r8 = t127;

    // 0x1402326b0: and rdi, rsi
    rdi = t128;

    // 0x1402326b3: mov r14, rax
    r14 = v10820;

    // 0x1402326b6: shr r14, 0x24
    r14 = t129;

    // 0x1402326c1: or r15d, r14d
    r15 = t130;

    // 0x1402326c7: adc r9d, r14d
    r9 = t131;

    // 0x1402326d0: sbb r9d, r15d
    r9 = t132;

    // 0x1402326d8: shl r9, 0x24
    r9 = t133;

    // 0x1402326dc: or r9, rdx
    r9 = v10937;

    // 0x1402326df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9317;

    // 0x1402326e8: sub rax, r9
    rax = t134;

    // 0x1402326f1: or rdx, rbx
    rdx = v10555;

    // 0x1402326f8: add rdx, r9
    rdx = v10944;

    // 0x14023270d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9258;

    // 0x14023271c: add rdx, rsi
    rdx = v11011;

    // 0x140232731: imul rdx, r9
    rdx = t135;

    // 0x140232735: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10034;

    // 0x14023273c: sub r9, rsi
    r9 = t136;

    // 0x14023273f: imul r9, r11
    r9 = v11048;

    // 0x140232743: sub rdx, rsi
    rdx = t137;

    // 0x140232746: add rsi, r9
    rsi = t138;

    // 0x140232749: sub rdx, r9
    rdx = t139;

    // 0x140232750: add rdx, rsi
    rdx = v11068;

    // 0x140232765: mov r14, qword ptr [rbp - 0x90]
    r14 = v9673;

    // 0x140232774: add rax, r14
    rax = v11109;

    // 0x140232789: mov r15, qword ptr [rbp - 0x38]
    r15 = v10109;

    // 0x14023279b: add rax, rdx
    rax = v11146;

    // 0x14023279e: imul rax, r11
    rax = v11148;

    // 0x1402327a2: mov rsi, r11
    rsi = v10719;

    // 0x1402327a5: mov r11, qword ptr [rbp - 0x98]
    r11 = v10047;

    // 0x1402327ac: imul rsi, r11
    rsi = v11162;

    // 0x1402327ba: imul rdi, rsi
    rdi = t140;

    // 0x1402327be: add rdi, r11
    rdi = t141;

    // 0x1402327cb: imul r8, r11
    r8 = t142;

    // 0x1402327d9: imul r11, rsi
    r11 = t143;

    // 0x1402327dd: add r11, r8
    r11 = t144;

    // 0x1402327e4: add r11, rdi
    r11 = v11174;

    // 0x1402327f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10060;

    // 0x1402327f9: sub rdi, rsi
    rdi = v11227;

    // 0x1402327fc: imul rdi, r13
    rdi = v11229;

    // 0x140232800: add rdi, rsi
    rdi = v11237;

    // 0x14023280b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9820;

    // 0x140232812: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10086;

    // 0x140232819: sub r11, rsi
    r11 = t145;

    // 0x140232820: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10308;

    // 0x140232824: sub rdi, rsi
    rdi = t146;

    // 0x140232827: add rsi, r11
    rsi = v11260;

    // 0x14023282a: sub rdi, r11
    rdi = v11278;

    // 0x14023282d: imul rdi, r13
    rdi = v11294;

    // 0x140232831: add rdi, rsi
    rdi = t147;

    // 0x140232846: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9980;

    // 0x1402328df: add rcx, qword ptr [rbp - 0xc8]
    rcx = v9271;

    // 0x1402328e9: add rcx, rsi
    rcx = v11513;

    // 0x140232904: pop rbp
    rbp = v9231;

    // 0x140464527: mov rsp, r12
    rsp = v10761;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10753;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10810;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6880;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6900;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10990;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11088;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11119;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11206;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11241;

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
    rdx = v11306;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11579;

    // 0x14014ff7b: mov rax, rcx
    rax = v11573;

    // 0x14014ff88: mov r10, rsi
    r10 = v11707;

    // 0x14014ff8b: imul r10, r8
    r10 = t148;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11715;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t149;

    // 0x14014ff96: mov rcx, r10
    rcx = v11715;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t150;

    // 0x14014ff9d: shr rbx, cl
    rbx = t151;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11629;

    // 0x14014ffa3: xor rbx, r10
    rbx = t152;

    // 0x14014ffa6: imul rbx, r8
    rbx = t153;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t154;

    // 0x14014ffad: shl rax, 0x30
    rax = t155;

    // 0x14014ffb1: or rax, r9
    rax = t156;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t157;

    // 0x14014ffc9: neg rcx
    rcx = t158;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t159;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t160;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t161;

    // 0x14014fff8: imul rdx, rbx
    rdx = t162;

    // 0x140150003: sub r9, rdx
    r9 = t163;

    // 0x140150006: mov rdx, rax
    rdx = v11771;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x1403e49e6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ef9cf7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ef9d08: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fe9089: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fe9094: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x140fe9155: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2897;

    // 0x140fe917b: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v2953;

    // 0x140fe91d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe91f6: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf88c7678deb91b6d;

    // 0x140fe920a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf88c7678deb91b6e;

    // 0x140fe9244: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3266;

    // 0x140fe9250: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t248;
    *(uint8_t*)0x7fff001fee0e = t249;
    *(uint8_t*)0x7fff001fee0d = t250;
    *(uint8_t*)0x7fff001fee0c = t251;
    *(uint8_t*)0x7fff001fee0b = t252;
    *(uint8_t*)0x7fff001fee0a = t253;
    *(uint8_t*)0x7fff001fee09 = t254;
    *(uint64_t*)0x7fff001fee08 = v3279;

    // 0x140fe9259: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t255;
    *(uint8_t*)0x7fff001fedae = t256;
    *(uint8_t*)0x7fff001fedad = t257;
    *(uint8_t*)0x7fff001fedac = t258;
    *(uint8_t*)0x7fff001fedab = t259;
    *(uint8_t*)0x7fff001fedaa = t260;
    *(uint8_t*)0x7fff001feda9 = t261;
    *(uint64_t*)0x7fff001feda8 = v3292;

    // 0x140fe9265: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3305;

    // 0x140fe926e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t262;
    *(uint8_t*)0x7fff001fed0e = t263;
    *(uint8_t*)0x7fff001fed0d = t264;
    *(uint8_t*)0x7fff001fed0c = t265;
    *(uint8_t*)0x7fff001fed0b = t266;
    *(uint8_t*)0x7fff001fed0a = t267;
    *(uint8_t*)0x7fff001fed09 = t268;
    *(uint64_t*)0x7fff001fed08 = v3318;

    // 0x140fe927d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t269;
    *(uint8_t*)0x7fff001fed06 = t270;
    *(uint8_t*)0x7fff001fed05 = t271;
    *(uint8_t*)0x7fff001fed04 = t272;
    *(uint8_t*)0x7fff001fed03 = t273;
    *(uint8_t*)0x7fff001fed02 = t274;
    *(uint8_t*)0x7fff001fed01 = t275;
    *(uint64_t*)0x7fff001fed00 = v3331;

    // 0x140fe9293: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t276;
    *(uint8_t*)0x7fff001fecfe = t277;
    *(uint8_t*)0x7fff001fecfd = t278;
    *(uint8_t*)0x7fff001fecfc = t279;
    *(uint8_t*)0x7fff001fecfb = t280;
    *(uint8_t*)0x7fff001fecfa = t281;
    *(uint8_t*)0x7fff001fecf9 = t282;
    *(uint64_t*)0x7fff001fecf8 = v3346;

    // 0x140fe92a1: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t283;
    *(uint8_t*)0x7fff001fecde = t284;
    *(uint8_t*)0x7fff001fecdd = t285;
    *(uint8_t*)0x7fff001fecdc = t286;
    *(uint8_t*)0x7fff001fecdb = t287;
    *(uint8_t*)0x7fff001fecda = t288;
    *(uint8_t*)0x7fff001fecd9 = t289;
    *(uint64_t*)0x7fff001fecd8 = v3359;

    // 0x140fe92af: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t290;
    *(uint8_t*)0x7fff001fed16 = t291;
    *(uint8_t*)0x7fff001fed15 = t292;
    *(uint8_t*)0x7fff001fed14 = t293;
    *(uint8_t*)0x7fff001fed13 = t294;
    *(uint8_t*)0x7fff001fed12 = t295;
    *(uint8_t*)0x7fff001fed11 = t296;
    *(uint64_t*)0x7fff001fed10 = v3372;

    // 0x140fe92bd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t297;
    *(uint8_t*)0x7fff001fedfe = t298;
    *(uint8_t*)0x7fff001fedfd = t299;
    *(uint8_t*)0x7fff001fedfc = t300;
    *(uint8_t*)0x7fff001fedfb = t301;
    *(uint8_t*)0x7fff001fedfa = t302;
    *(uint8_t*)0x7fff001fedf9 = t303;
    *(uint64_t*)0x7fff001fedf8 = v3385;

    // 0x140fe9315: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3477;

    // 0x140fe936c: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3191;

    // 0x140fe9384: cmp r15, r10
    *(bytes<0>*)<sym> = 0xdf838e3cffe12ff6;

    // 0x140fe9397: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v2803;

    // 0x140fe93a8: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3612;

    // 0x140fe93ca: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3545;

    // 0x140fe93f4: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3523;

    // 0x140fe9459: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3901;

    // 0x140fe9467: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3923;

    // 0x140fe94d3: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v4048;

    // 0x140fe9500: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x140fe9547: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x140fe958b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x79a2d92ec90dbdc4;

    // 0x140fe9591: mov dword ptr [rbp - 0xa4], ebx
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x140fe95cb: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4344;

    // 0x140fe95d9: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x71;
    *(uint8_t*)0x7fff001fecd6 = 0xb4;
    *(uint8_t*)0x7fff001fecd5 = 0x63;
    *(uint8_t*)0x7fff001fecd4 = 0xce;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0xa;
    *(uint8_t*)0x7fff001fecd1 = 0xad;
    *(uint64_t*)0x7fff001fecd0 = v4373;

    // 0x140fe9667: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4533;

    // 0x140fe967b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4457;

    // 0x140fe9686: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4572;

    // 0x140fe9699: cmp r10, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x140fe96a0: mov ebx, edi
    *(bytes<0>*)<sym> = t305;

    // 0x140fe96a2: mov dword ptr [rbp - 0x14], edi
    *(uint8_t*)0x7fff001fee1c = t306;
    *(uint32_t*)0x7fff001fee1c = t305;

    // 0x140fe96e3: cmp r10, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x140fe96ea: mov r11d, edi
    *(bytes<0>*)<sym> = t308;

    // 0x140fe96ed: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t309;
    *(uint32_t*)0x7fff001fed64 = t308;

    // 0x140fe9722: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x14;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v3834;

    // 0x140fe973a: cmp r10, rax
    *(bytes<0>*)<sym> = t310;

    // 0x140fe9745: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = t311;

    // 0x140fe9753: movzx eax, al
    *(bytes<0>*)<sym> = t312;
    *(bytes<0>*)<sym> = t313;

    // 0x140fe975b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4826;

    // 0x140fe9791: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t314;
    *(uint8_t*)0x7fff001fecee = t315;
    *(uint8_t*)0x7fff001feced = t316;
    *(uint8_t*)0x7fff001fecec = t317;
    *(uint8_t*)0x7fff001feceb = t318;
    *(uint8_t*)0x7fff001fecea = t319;
    *(uint8_t*)0x7fff001fece9 = t320;
    *(uint64_t*)0x7fff001fece8 = v4897;

    // 0x140fe97be: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4949;

    // 0x140fe97ec: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4964;

    // 0x140fe980f: cmp dx, si
    *(bytes<0>*)<sym> = 0xe001;

    // 0x140fe9817: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe981f: cmp bx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe9829: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe9873: cmp ax, di
    *(bytes<0>*)<sym> = 0xe001;

    // 0x140fe987b: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe9886: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe9896: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe98a8: cmp word ptr [rbp - 0x10], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe98b8: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe9947: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x4e;
    *(uint8_t*)0x7fff001fecf6 = 0x9;
    *(uint8_t*)0x7fff001fecf5 = 0xed;
    *(uint8_t*)0x7fff001fecf4 = 0x64;
    *(uint8_t*)0x7fff001fecf3 = 0x1d;
    *(uint8_t*)0x7fff001fecf2 = 0x45;
    *(uint8_t*)0x7fff001fecf1 = 0x27;
    *(uint64_t*)0x7fff001fecf0 = v5589;

    // 0x140fe99af: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5708;

    // 0x140fe99bb: mov dword ptr [rbp - 0xc4], ecx
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x140fe99cb: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5480;

    // 0x140fe9a0e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5824;

    // 0x140fe9a1a: mov dword ptr [rbp - 0xbc], ecx
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x140fe9a66: mov dword ptr [rbp - 0xc0], r8d
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x140fe9afc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6088;

    // 0x140fe9b13: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47e74e13e6518a2;

    // 0x140fe9b1c: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140fe9b64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5e5849eda13708fa;

    // 0x140fe9b6e: mov dword ptr [rbp - 0xb0], r9d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140fe9bab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9f6bbd20c9090a5f;

    // 0x140fe9bb8: mov dword ptr [rbp - 0xb4], r9d
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x140fe9bd1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6332;

    // 0x140fe9c27: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6328;

    // 0x140fe9c31: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6473;

    // 0x140fe9c9b: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5982;

    // 0x140fe9cdd: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6598;

    // 0x140fe9ce7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6666;

    // 0x140fe9d02: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6759;

    // 0x140fe9d0d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t321;
    *(uint8_t*)0x7fff001fedae = t322;
    *(uint8_t*)0x7fff001fedad = t323;
    *(uint8_t*)0x7fff001fedac = t324;
    *(uint8_t*)0x7fff001fedab = t325;
    *(uint8_t*)0x7fff001fedaa = t326;
    *(uint8_t*)0x7fff001feda9 = t327;
    *(uint64_t*)0x7fff001feda8 = v6781;

    // 0x140fe9d8c: or eax, r9d
    *(bytes<0>*)<sym> = t328;

    // 0x140fe9d8f: lea esi, [r11 + r9]
    *(bytes<0>*)<sym> = t328;

    // 0x140fe9da3: and ecx, r12d
    *(bytes<0>*)<sym> = t329;

    // 0x140fe9dba: lea r14d, [r8 + r10]
    *(bytes<0>*)<sym> = t330;

    // 0x140fe9dbe: or r8d, r10d
    *(bytes<0>*)<sym> = t330;

    // 0x140fe9dc3: cmp edi, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x140fe9dcb: cmp esi, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x140fe9dd1: add r14d, eax
    *(bytes<0>*)<sym> = t332;

    // 0x140fe9dd7: and ecx, r12d
    *(bytes<0>*)<sym> = t333;

    // 0x140fe9dda: sub r14d, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x140fe9ddd: sub r14d, r11d
    *(bytes<0>*)<sym> = t335;

    // 0x140fe9de0: and r12d, r14d
    *(bytes<0>*)<sym> = t336;

    // 0x140fe9df6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7095;

    // 0x140fe9dfa: or edi, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x140fe9e00: cmp ebx, ecx
    *(bytes<0>*)<sym> = t338;

    // 0x140fe9e06: add r10d, eax
    *(bytes<0>*)<sym> = t339;

    // 0x140fe9e0b: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t340;

    // 0x140fe9e15: and ebx, eax
    *(bytes<0>*)<sym> = t341;

    // 0x140fe9e17: or ebx, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x140fe9e1c: cmp r12d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x140fe9e27: mov qword ptr [rcx], r10
    *(uint64_t*)0x7fff001fee40 = v7196;

    // 0x140fe9e2a: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
    *(uint64_t*)0x7fff001fee48 = v6668;

    // 0x140fe9e35: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v7220;

    // 0x140fe9e39: mov qword ptr [rcx + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6880;

    // 0x140fe9e3d: mov qword ptr [rcx + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
    *(uint64_t*)0x7fff001fee90 = v6900;

    // 0x140fe9e47: add r8d, r11d
    *(bytes<0>*)<sym> = t365;

    // 0x140fe9e4a: neg r8d
    *(bytes<0>*)<sym> = t366;

    // 0x140fe9e4f: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t367;

    // 0x140fe9e59: and ecx, r11d
    *(bytes<0>*)<sym> = t368;

    // 0x140fe9e5c: or ecx, eax
    *(bytes<0>*)<sym> = t369;

    // 0x140fe9e5e: add ecx, edi
    *(bytes<0>*)<sym> = t370;

    // 0x140fe9e64: add eax, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x140fe9e67: add eax, ebx
    *(bytes<0>*)<sym> = t371;

    // 0x140fe9e69: sub eax, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x140fe9ef3: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v7519;

    // 0x140fe9fb8: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t380;
    *(uint8_t*)0x7fff001fedfe = t381;
    *(uint8_t*)0x7fff001fedfd = t382;
    *(uint8_t*)0x7fff001fedfc = t383;
    *(uint8_t*)0x7fff001fedfb = t384;
    *(uint8_t*)0x7fff001fedfa = t385;
    *(uint8_t*)0x7fff001fedf9 = t386;
    *(uint64_t*)0x7fff001fedf8 = v7736;

    // 0x140fea01e: mov qword ptr [rax + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7903;

    // 0x140fea12a: mov qword ptr [rax + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t387;
    *(uint8_t*)0x7fff001fef46 = t388;
    *(uint8_t*)0x7fff001fef45 = t389;
    *(uint8_t*)0x7fff001fef44 = t390;
    *(uint8_t*)0x7fff001fef43 = t391;
    *(uint8_t*)0x7fff001fef42 = t392;
    *(uint8_t*)0x7fff001fef41 = t393;
    *(uint64_t*)0x7fff001fef40 = v8239;

    // 0x140fea135: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
    *(uint64_t*)0x7fff001fefb0 = v8260;

    // 0x140fea172: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee13 = 0xdf;
    *(uint8_t*)0x7fff001fee12 = 0x25;
    *(uint8_t*)0x7fff001fee11 = 0x72;
    *(uint64_t*)0x7fff001fee10 = v8307;

    // 0x140fea197: mov edi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t308;

    // 0x140fea19d: and edi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t401;

    // 0x140fea1aa: mov eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t305;

    // 0x140fea1b2: mov dword ptr [rbp - 0x14], eax
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x140fea1ce: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8293;

    // 0x140fea1f8: mov ebx, edi
    *(bytes<0>*)<sym> = t402;

    // 0x140fea1fa: sub ebx, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x140fea2d2: sub edi, esi
    *(bytes<0>*)<sym> = t404;

    // 0x140fea329: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8955;

    // 0x140fea374: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v9016;

    // 0x140232147: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v9231;

    // 0x14023215a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v9258;

    // 0x14023217b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce561;

    // 0x14023217e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14023218f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce562;

    // 0x1402321b3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v9271;

    // 0x140232238: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xa9;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x6d;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v9456;

    // 0x140232259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x89;
    *(uint8_t*)0x7fff001fee0d = 0xa3;
    *(uint8_t*)0x7fff001fee0c = 0x6c;
    *(uint8_t*)0x7fff001fee0b = 0x79;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0x44;
    *(uint64_t*)0x7fff001fee08 = v9317;

    // 0x140232284: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v9546;

    // 0x14023232d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9673;

    // 0x140232378: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t412;
    *(uint8_t*)0x7fff001fed7e = t413;
    *(uint8_t*)0x7fff001fed7d = t414;
    *(uint8_t*)0x7fff001fed7c = t415;
    *(uint8_t*)0x7fff001fed7b = t416;
    *(uint8_t*)0x7fff001fed7a = t417;
    *(uint8_t*)0x7fff001fed79 = t418;
    *(uint64_t*)0x7fff001fed78 = v9820;

    // 0x14023237f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9306;

    // 0x14023238e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x6c;
    *(uint8_t*)0x7fff001fed75 = 0x2a;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0xad;
    *(uint64_t*)0x7fff001fed70 = v9857;

    // 0x1402323e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcd7a25865c533982;

    // 0x1402323e6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v9875;

    // 0x1402323ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x61;
    *(uint8_t*)0x7fff001fedf6 = 0x17;
    *(uint8_t*)0x7fff001fedf5 = 0x59;
    *(uint8_t*)0x7fff001fedf4 = 0xbd;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0xe5;
    *(uint8_t*)0x7fff001fedf1 = 0x3a;
    *(uint64_t*)0x7fff001fedf0 = v9980;

    // 0x1402323f9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t419;
    *(uint8_t*)0x7fff001fedce = t420;
    *(uint8_t*)0x7fff001fedcd = t421;
    *(uint8_t*)0x7fff001fedcc = t422;
    *(uint8_t*)0x7fff001fedcb = t423;
    *(uint8_t*)0x7fff001fedca = t424;
    *(uint8_t*)0x7fff001fedc9 = t425;
    *(uint64_t*)0x7fff001fedc8 = v9995;

    // 0x140232401: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t426;
    *(uint8_t*)0x7fff001fede6 = t427;
    *(uint8_t*)0x7fff001fede5 = t428;
    *(uint8_t*)0x7fff001fede4 = t429;
    *(uint8_t*)0x7fff001fede3 = t430;
    *(uint8_t*)0x7fff001fede2 = t431;
    *(uint8_t*)0x7fff001fede1 = t432;
    *(uint64_t*)0x7fff001fede0 = v10008;

    // 0x14023240c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t433;
    *(uint8_t*)0x7fff001fedc6 = t434;
    *(uint8_t*)0x7fff001fedc5 = t435;
    *(uint8_t*)0x7fff001fedc4 = t436;
    *(uint8_t*)0x7fff001fedc3 = t437;
    *(uint8_t*)0x7fff001fedc2 = t438;
    *(uint8_t*)0x7fff001fedc1 = t439;
    *(uint64_t*)0x7fff001fedc0 = v10021;

    // 0x140232417: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t440;
    *(uint8_t*)0x7fff001fedae = t441;
    *(uint8_t*)0x7fff001fedad = t442;
    *(uint8_t*)0x7fff001fedac = t443;
    *(uint8_t*)0x7fff001fedab = t444;
    *(uint8_t*)0x7fff001fedaa = t445;
    *(uint8_t*)0x7fff001feda9 = t446;
    *(uint64_t*)0x7fff001feda8 = v10034;

    // 0x140232425: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t447;
    *(uint8_t*)0x7fff001fed9e = t448;
    *(uint8_t*)0x7fff001fed9d = t449;
    *(uint8_t*)0x7fff001fed9c = t450;
    *(uint8_t*)0x7fff001fed9b = t451;
    *(uint8_t*)0x7fff001fed9a = t452;
    *(uint8_t*)0x7fff001fed99 = t453;
    *(uint64_t*)0x7fff001fed98 = v10047;

    // 0x140232433: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t454;
    *(uint8_t*)0x7fff001fed96 = t455;
    *(uint8_t*)0x7fff001fed95 = t456;
    *(uint8_t*)0x7fff001fed94 = t457;
    *(uint8_t*)0x7fff001fed93 = t458;
    *(uint8_t*)0x7fff001fed92 = t459;
    *(uint8_t*)0x7fff001fed91 = t460;
    *(uint64_t*)0x7fff001fed90 = v10060;

    // 0x140232441: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t461;
    *(uint8_t*)0x7fff001fedd6 = t462;
    *(uint8_t*)0x7fff001fedd5 = t463;
    *(uint8_t*)0x7fff001fedd4 = t464;
    *(uint8_t*)0x7fff001fedd3 = t465;
    *(uint8_t*)0x7fff001fedd2 = t466;
    *(uint8_t*)0x7fff001fedd1 = t467;
    *(uint64_t*)0x7fff001fedd0 = v10073;

    // 0x14023244c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t468;
    *(uint8_t*)0x7fff001fed8e = t469;
    *(uint8_t*)0x7fff001fed8d = t470;
    *(uint8_t*)0x7fff001fed8c = t471;
    *(uint8_t*)0x7fff001fed8b = t472;
    *(uint8_t*)0x7fff001fed8a = t473;
    *(uint8_t*)0x7fff001fed89 = t474;
    *(uint64_t*)0x7fff001fed88 = v10086;

    // 0x14023246f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10109;

    // 0x1402324e9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10256;

    // 0x140232500: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1a27353f7ffea84;

    // 0x140232507: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140232544: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10352;

    // 0x140232563: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf7d47991f1e1c4d;

    // 0x14023256a: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14023257a: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10308;

    // 0x1402325aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x339b61d3fd8a344e;

    // 0x1402325b5: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14023261b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x13;
    *(uint8_t*)0x7fff001fedbe = 0x38;
    *(uint8_t*)0x7fff001fedbd = 0x3;
    *(uint8_t*)0x7fff001fedbc = 0x54;
    *(uint8_t*)0x7fff001fedbb = 0x6c;
    *(uint8_t*)0x7fff001fedba = 0x2e;
    *(uint8_t*)0x7fff001fedb9 = 0x4a;
    *(uint64_t*)0x7fff001fedb8 = v10638;

    // 0x14023266b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x13;
    *(uint8_t*)0x7fff001fee46 = 0x38;
    *(uint8_t*)0x7fff001fee45 = 0x3;
    *(uint8_t*)0x7fff001fee44 = 0x54;
    *(uint8_t*)0x7fff001fee43 = 0x6c;
    *(uint8_t*)0x7fff001fee42 = 0x2e;
    *(uint8_t*)0x7fff001fee41 = 0x4a;
    *(uint64_t*)0x7fff001fee40 = v10638;

    // 0x14023266f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v10753;

    // 0x1402326c1: or r15d, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x1402326c4: cmp rdi, r8
    *(bytes<0>*)<sym> = t483;

    // 0x1402326c7: adc r9d, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x1402326cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = v10852;

    // 0x1402326d0: sbb r9d, r15d
    *(bytes<0>*)<sym> = t485;

    // 0x1402326d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t486;
    *(uint8_t*)0x7fff001fee76 = t487;
    *(uint8_t*)0x7fff001fee75 = t488;
    *(uint8_t*)0x7fff001fee74 = t489;
    *(uint8_t*)0x7fff001fee73 = t490;
    *(uint8_t*)0x7fff001fee72 = t491;
    *(uint8_t*)0x7fff001fee71 = t492;
    *(uint64_t*)0x7fff001fee70 = v10810;

    // 0x1402326fb: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
    *(uint64_t*)0x7fff001feec8 = v10990;

    // 0x14023271f: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11021;

    // 0x140232753: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v11088;

    // 0x140232777: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11119;

    // 0x1402327e7: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t507;
    *(uint8_t*)0x7fff001fef46 = t508;
    *(uint8_t*)0x7fff001fef45 = t509;
    *(uint8_t*)0x7fff001fef44 = t510;
    *(uint8_t*)0x7fff001fef43 = t511;
    *(uint8_t*)0x7fff001fef42 = t512;
    *(uint8_t*)0x7fff001fef41 = t513;
    *(uint64_t*)0x7fff001fef40 = v11206;

    // 0x140232803: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
    *(uint64_t*)0x7fff001fef60 = v11241;

    // 0x140232834: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t521;
    *(uint8_t*)0x7fff001fefb6 = t522;
    *(uint8_t*)0x7fff001fefb5 = t523;
    *(uint8_t*)0x7fff001fefb4 = t524;
    *(uint8_t*)0x7fff001fefb3 = t525;
    *(uint8_t*)0x7fff001fefb2 = t526;
    *(uint8_t*)0x7fff001fefb1 = t527;
    *(uint64_t*)0x7fff001fefb0 = v11306;

    // 0x140232872: mov dword ptr [r12 + 0x198], esi
    *(uint32_t*)0x7fff001fefd8 = 0xa6714ecc;

    // 0x14023288b: mov dword ptr [r12 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0x2f1bd2e3;

    // 0x14023289d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11435;

    // 0x1402328b5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v11458;

    // 0x14046452a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x14046452f;

    // 0x140464537: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x14046453b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t528;
    *(uint8_t*)0x7fff001feff6 = t529;
    *(uint8_t*)0x7fff001feff5 = t530;
    *(uint8_t*)0x7fff001feff4 = t531;
    *(uint8_t*)0x7fff001feff3 = t532;
    *(uint8_t*)0x7fff001feff2 = t533;
    *(uint8_t*)0x7fff001feff1 = t534;
    *(uint64_t*)0x7fff001feff0 = v11585;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t535;
    *(uint8_t*)0x7fff001fefee = t536;
    *(uint8_t*)0x7fff001fefed = t537;
    *(uint8_t*)0x7fff001fefec = t538;
    *(uint8_t*)0x7fff001fefeb = t539;
    *(uint8_t*)0x7fff001fefea = t540;
    *(uint8_t*)0x7fff001fefe9 = t541;
    *(uint64_t*)0x7fff001fefe8 = v11593;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t542;
    *(uint8_t*)0x7fff001fefe6 = t543;
    *(uint8_t*)0x7fff001fefe5 = t544;
    *(uint8_t*)0x7fff001fefe4 = t545;
    *(uint8_t*)0x7fff001fefe3 = t546;
    *(uint8_t*)0x7fff001fefe2 = t547;
    *(uint8_t*)0x7fff001fefe1 = t548;
    *(uint64_t*)0x7fff001fefe0 = v11625;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t549;
    *(uint8_t*)0x7fff001fefde = t550;
    *(uint8_t*)0x7fff001fefdd = t551;
    *(uint8_t*)0x7fff001fefdc = t552;
    *(uint8_t*)0x7fff001fefdb = t553;
    *(uint8_t*)0x7fff001fefda = t554;
    *(uint8_t*)0x7fff001fefd9 = t555;
    *(uint64_t*)0x7fff001fefd8 = v11623;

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
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;
```
