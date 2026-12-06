# Devirtualized pseudocode — chain bdll_1803bc6f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bc6f3` |
| seed | `0x5e91ee658fa03b98` |
| insns_emulated | `3761` |
| expected_insns | `1024` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe73c9cd05d10326` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 6592 |
| stmts after lifting | 2469 |
| constant-only writes before fold | 1383 |
| constant-only writes after fold  | 1383 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 806 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0xfa6609449faf880c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x360eafe3aeb92b01
   r13 = 0x29f7c3
   rsp = 0x7fff001fef98
   rip = 0xfe73c9cd05d10328
```

## CSE common sub-expressions

```
    t1 = (v4326 ^ v4324)
    t2 = (v4328 * v4324)
    t3 = (v4339 >> 0x3c)
    t4 = (v4365 >> 0x20)
    t5 = zext<?>(v4376)
    t6 = (v4369 >> (zext<64>(extract<7:0>(v4341)) & 0x3f))
    t7 = (v4379 ^ v4335)
    t8 = (v4386 * v4324)
    t9 = (v4399 ^ v4397)
   t10 = (v4401 * v4397)
   t11 = (v4412 >> 0x3c)
   t12 = (v4421 >> 0x20)
   t13 = zext<?>(v4432)
   t14 = (v4425 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t15 = (v4435 ^ v4408)
   t16 = (v4442 * v4397)
   t17 = (v4393 ^ v4449)
   t18 = (v4460 + v4453)
   t19 = (v4472 ^ v4470)
   t20 = (v4474 * v4470)
   t21 = (v4485 >> 0x3c)
   t22 = (v4494 >> 0x20)
   t23 = zext<?>(v4505)
   t24 = (v4498 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t25 = (v4508 ^ v4481)
   t26 = (v4515 * v4470)
   t27 = (v4522 ^ v4449)
   t28 = (v4533 ^ v4526)
   t29 = (v4544 ^ v4542)
   t30 = (v4546 * v4542)
   t31 = (v4557 >> 0x3c)
   t32 = (v4566 >> 0x20)
   t33 = zext<?>(v4577)
   t34 = (v4570 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t35 = (v4580 ^ v4553)
   t36 = (v4587 * v4542)
   t37 = (v4594 ^ v4449)
   t38 = (v4605 ^ v4598)
   t39 = (v4607 | v4535)
   t40 = concat(0x0, ((v4658 == 1) ? 0x1 : 0x0))
   t41 = (v3812 ^ v4662)
   t42 = (v4664 * v4662)
   t43 = (v4675 >> 0x3c)
   t44 = (v4684 >> 0x20)
   t45 = zext<?>(v4695)
   t46 = (v4688 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t47 = (v4698 ^ v4671)
   t48 = (v4705 * v4662)
   t49 = (v4712 ^ v4449)
   t50 = concat(0x0, ((v4738 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4742)
   t52 = (v4743 * v4462)
   t53 = (v4833 - v4750)
   t54 = (v4835 + 0x27c18)
   t55 = (v4820 - v4855)
   t56 = (v4871 + v4863)
   t57 = (v4885 ^ v4881)
   t58 = (v4887 * v4881)
   t59 = (v4898 >> 0x3c)
   t60 = (v4907 >> 0x2c)
   t61 = zext<?>(v4918)
   t62 = (v4911 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t63 = (v4921 ^ v4894)
   t64 = (v4928 * v4881)
   t65 = (v4941 ^ v4939)
   t66 = (v4945 * v4939)
   t67 = (v4956 >> 0x3c)
   t68 = (v4965 >> 0x2c)
   t69 = zext<?>(v4976)
   t70 = (v4969 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t71 = (v4979 ^ v4952)
   t72 = (v4986 * v4939)
   t73 = (v4993 ^ v4935)
   t74 = (v5004 ^ v4997)
   t75 = (v5015 ^ v5013)
   t76 = (v5019 * v5013)
   t77 = (v5030 >> 0x3c)
   t78 = (v5039 >> 0x2c)
   t79 = zext<?>(v5050)
   t80 = (v5043 >> (zext<64>(extract<7:0>(v5032)) & 0x3f))
   t81 = (v5053 ^ v5026)
   t82 = (v5060 * v5013)
   t83 = (v5067 ^ v4935)
   t84 = (v5078 ^ v5071)
   t85 = (v5080 | v5006)
   t86 = concat(extract<63:8>(v5006), ((v5116 == 1) ? 0x1 : 0x0))
   t87 = (v5122 ^ v5120)
   t88 = (v5124 * v5120)
   t89 = (v5135 >> 0x3c)
   t90 = (v5144 >> 0x2c)
   t91 = zext<?>(v5155)
   t92 = (v5148 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t93 = (v5158 ^ v5131)
   t94 = (v5165 * v5120)
   t95 = (v5172 ^ v4935)
   t96 = concat(0x0, ((v5207 == 1) ? 0x1 : 0x0))
   t97 = (v5213 ^ v5211)
   t98 = (v5215 * v5211)
   t99 = (v5226 >> 0x3c)
  t100 = (v5235 >> 0x2c)
  t101 = zext<?>(v5246)
  t102 = (v5239 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
  t103 = (v5249 ^ v5222)
  t104 = (v5276 * v5211)
  t105 = (v5283 ^ v4935)
  t106 = (v5304 - v5296)
  t107 = (v5373 + v5306)
  t108 = (v5564 - v5562)
  t109 = (v5875 + v5287)
  t110 = (v5885 + v5857)
  t111 = (v5877 + v5922)
  t112 = (v5848 - v5946)
  t113 = (v6022 + v5968)
  t114 = (v6043 - v5946)
  t115 = (v6107 + v6099)
  t116 = (v6125 + v6137)
  t117 = zext<?>(v6187)
  t118 = (v6195 - v6188)
  t119 = (v6262 - v6188)
  t120 = (v6286 + v6278)
  t121 = (v6397 - v6355)
  t122 = (v6437 >> 0x9)
  t123 = (v6355 ^ v6459)
  t124 = zext<?>(v6477)
  t125 = zext<?>(v6486)
  t126 = (v6506 * v6487)
  t127 = (v6508 - v6461)
  t128 = (v6526 * v6185)
  t129 = (v6528 - v6446)
  t130 = (v6863 - v6461)
  t131 = (v6865 + v6856)
  t132 = (v6881 - v6461)
  t133 = (v6909 + v6907)
  t134 = (v6987 - v6980)
  t135 = (v6989 + v6997)
  t136 = (v6399 - v7013)
  t137 = (v7021 + v6997)
  t138 = (v7120 - v7098)
  t139 = (v7165 - v7167)
  t140 = (v7118 - v7167)
  t141 = (v7140 - v7286)
  t142 = (v7302 + v7294)
  t143 = (v7316 - v7286)
  t144 = (v7349 - v7286)
  t145 = -(v7568)
  t146 = (v7590 - v7568)
  t147 = (v7775 + v6147)
  t148 = (v7993 * v7991)
  t149 = (v7999 >> 0x20)
  t150 = (v8008 >> 0x3c)
  t151 = zext<?>(v8019)
  t152 = (v8017 >> (zext<64>(extract<7:0>(v8010)) & 0x3f))
  t153 = (v8022 ^ v7995)
  t154 = (v8029 * v7991)
  t155 = (v8036 ^ v7989)
  t156 = (v7987 << 0x9)
  t157 = (v8047 | v7823)
  t158 = zext<?>(v8062)
  t159 = (v8001 >> (zext<64>(extract<7:0>(v8010)) & 0x3f))
  t160 = (v7995 ^ v8065)
  t161 = (v8072 * v7991)
  t162 = (v8079 ^ v7989)
  t163 = (v8090 * v8040)
  t164 = -(v8092)
  t165 = (v8108 * v8040)
  t166 = -(v8110)
  t167 = (v8126 * v8040)
  t168 = -(v8128)
  t169 = (v8144 * v8040)
  t170 = -(v8146)
  t171 = (v8162 * v8083)
  t172 = (v8168 ^ v7989)
  t173 = (v8170 ^ v8164)
  t174 = (v8184 * v8040)
  t175 = (v8190 - v8186)
  t176 = extract<63:56>(v2059)
  t177 = extract<55:48>(v2059)
  t178 = extract<47:40>(v2059)
  t179 = extract<39:32>(v2059)
  t180 = extract<31:24>(v2059)
  t181 = extract<23:16>(v2059)
  t182 = extract<15:8>(v2059)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2247)
  t233 = extract<55:48>(v2247)
  t234 = extract<47:40>(v2247)
  t235 = extract<39:32>(v2247)
  t236 = extract<31:24>(v2247)
  t237 = extract<23:16>(v2247)
  t238 = extract<15:8>(v2247)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v3814)
  t261 = extract<55:48>(v3814)
  t262 = extract<47:40>(v3814)
  t263 = extract<39:32>(v3814)
  t264 = extract<31:24>(v3814)
  t265 = extract<23:16>(v3814)
  t266 = extract<15:8>(v3814)
  t267 = extract<63:56>(v3827)
  t268 = extract<55:48>(v3827)
  t269 = extract<47:40>(v3827)
  t270 = extract<39:32>(v3827)
  t271 = extract<31:24>(v3827)
  t272 = extract<23:16>(v3827)
  t273 = extract<15:8>(v3827)
  t274 = extract<63:56>(v3840)
  t275 = extract<55:48>(v3840)
  t276 = extract<47:40>(v3840)
  t277 = extract<39:32>(v3840)
  t278 = extract<31:24>(v3840)
  t279 = extract<23:16>(v3840)
  t280 = extract<15:8>(v3840)
  t281 = extract<63:56>(v3853)
  t282 = extract<55:48>(v3853)
  t283 = extract<47:40>(v3853)
  t284 = extract<39:32>(v3853)
  t285 = extract<31:24>(v3853)
  t286 = extract<23:16>(v3853)
  t287 = extract<15:8>(v3853)
  t288 = extract<63:56>(v3866)
  t289 = extract<55:48>(v3866)
  t290 = extract<47:40>(v3866)
  t291 = extract<39:32>(v3866)
  t292 = extract<31:24>(v3866)
  t293 = extract<23:16>(v3866)
  t294 = extract<15:8>(v3866)
  t295 = extract<63:56>(v3879)
  t296 = extract<55:48>(v3879)
  t297 = extract<47:40>(v3879)
  t298 = extract<39:32>(v3879)
  t299 = extract<31:24>(v3879)
  t300 = extract<23:16>(v3879)
  t301 = extract<15:8>(v3879)
  t302 = extract<63:56>(v3905)
  t303 = extract<55:48>(v3905)
  t304 = extract<47:40>(v3905)
  t305 = extract<39:32>(v3905)
  t306 = extract<31:24>(v3905)
  t307 = extract<23:16>(v3905)
  t308 = extract<15:8>(v3905)
  t309 = extract<63:56>(v3918)
  t310 = extract<55:48>(v3918)
  t311 = extract<47:40>(v3918)
  t312 = extract<39:32>(v3918)
  t313 = extract<31:24>(v3918)
  t314 = extract<23:16>(v3918)
  t315 = extract<15:8>(v3918)
  t316 = extract<31:0>(v4341)
  t317 = extract<31:0>(v4414)
  t318 = extract<31:0>(v4487)
  t319 = extract<31:0>(v4559)
  t320 = extract<31:0>(v4677)
  t321 = (v4716 - v4723)
  t322 = (extract<31:0>(v4740) & extract<31:0>(v4660))
  t323 = extract<31:0>(v4900)
  t324 = extract<31:0>(v4958)
  t325 = extract<31:0>(v5032)
  t326 = extract<31:0>(v5137)
  t327 = (v5185 - v5192)
  t328 = extract<31:0>(v5228)
  t329 = extract<63:56>(v5296)
  t330 = extract<55:48>(v5296)
  t331 = extract<47:40>(v5296)
  t332 = extract<39:32>(v5296)
  t333 = extract<31:24>(v5296)
  t334 = extract<23:16>(v5296)
  t335 = extract<15:8>(v5296)
  t336 = extract<63:56>(v5690)
  t337 = extract<55:48>(v5690)
  t338 = extract<47:40>(v5690)
  t339 = extract<39:32>(v5690)
  t340 = extract<31:24>(v5690)
  t341 = extract<23:16>(v5690)
  t342 = extract<15:8>(v5690)
  t343 = extract<63:56>(v5707)
  t344 = extract<55:48>(v5707)
  t345 = extract<47:40>(v5707)
  t346 = extract<39:32>(v5707)
  t347 = extract<31:24>(v5707)
  t348 = extract<23:16>(v5707)
  t349 = extract<15:8>(v5707)
  t350 = extract<63:56>(v6147)
  t351 = extract<55:48>(v6147)
  t352 = extract<47:40>(v6147)
  t353 = extract<39:32>(v6147)
  t354 = extract<31:24>(v6147)
  t355 = extract<23:16>(v6147)
  t356 = extract<15:8>(v6147)
  t357 = (0x1ff & extract<31:0>(v6185))
  t358 = extract<63:56>(v6197)
  t359 = extract<55:48>(v6197)
  t360 = extract<47:40>(v6197)
  t361 = extract<39:32>(v6197)
  t362 = extract<31:24>(v6197)
  t363 = extract<23:16>(v6197)
  t364 = extract<15:8>(v6197)
  t365 = extract<63:56>(v6401)
  t366 = extract<55:48>(v6401)
  t367 = extract<47:40>(v6401)
  t368 = extract<39:32>(v6401)
  t369 = extract<31:24>(v6401)
  t370 = extract<23:16>(v6401)
  t371 = extract<15:8>(v6401)
  t372 = extract<63:56>(v6439)
  t373 = extract<55:48>(v6439)
  t374 = extract<47:40>(v6439)
  t375 = extract<39:32>(v6439)
  t376 = extract<31:24>(v6439)
  t377 = extract<23:16>(v6439)
  t378 = extract<15:8>(v6439)
  t379 = (0x96a9eb31 + extract<31:0>(v6459))
  t380 = (v6477 + 0x707b69fc)
  t381 = extract<63:56>(v6487)
  t382 = extract<55:48>(v6487)
  t383 = extract<47:40>(v6487)
  t384 = extract<39:32>(v6487)
  t385 = extract<31:24>(v6486)
  t386 = extract<23:16>(v6486)
  t387 = extract<15:8>(v6486)
  t388 = extract<63:56>(v6828)
  t389 = extract<55:48>(v6828)
  t390 = extract<47:40>(v6828)
  t391 = extract<39:32>(v6828)
  t392 = extract<31:24>(v6828)
  t393 = extract<23:16>(v6828)
  t394 = extract<15:8>(v6828)
  t395 = extract<63:56>(v6818)
  t396 = extract<55:48>(v6818)
  t397 = extract<47:40>(v6818)
  t398 = extract<39:32>(v6818)
  t399 = extract<31:24>(v6187)
  t400 = extract<23:16>(v6187)
  t401 = extract<15:8>(v6187)
  t402 = extract<63:56>(v6959)
  t403 = extract<55:48>(v6959)
  t404 = extract<47:40>(v6959)
  t405 = extract<39:32>(v6959)
  t406 = extract<31:24>(v6959)
  t407 = extract<23:16>(v6959)
  t408 = extract<15:8>(v6959)
  t409 = extract<63:56>(v7422)
  t410 = extract<55:48>(v7422)
  t411 = extract<47:40>(v7422)
  t412 = extract<39:32>(v7422)
  t413 = extract<31:24>(v7422)
  t414 = extract<23:16>(v7422)
  t415 = extract<15:8>(v7422)
  t416 = extract<63:56>(v7457)
  t417 = extract<55:48>(v7457)
  t418 = extract<47:40>(v7457)
  t419 = extract<39:32>(v7457)
  t420 = extract<31:24>(v7457)
  t421 = extract<23:16>(v7457)
  t422 = extract<15:8>(v7457)
  t423 = extract<63:56>(v7486)
  t424 = extract<55:48>(v7486)
  t425 = extract<47:40>(v7486)
  t426 = extract<39:32>(v7486)
  t427 = extract<31:24>(v7486)
  t428 = extract<23:16>(v7486)
  t429 = extract<15:8>(v7486)
  t430 = extract<63:56>(v7620)
  t431 = extract<55:48>(v7620)
  t432 = extract<47:40>(v7620)
  t433 = extract<39:32>(v7620)
  t434 = extract<31:24>(v7620)
  t435 = extract<23:16>(v7620)
  t436 = extract<15:8>(v7620)
  t437 = extract<63:56>(v7668)
  t438 = extract<55:48>(v7668)
  t439 = extract<47:40>(v7668)
  t440 = extract<39:32>(v7668)
  t441 = extract<31:24>(v7668)
  t442 = extract<23:16>(v7668)
  t443 = extract<15:8>(v7668)
  t444 = extract<63:56>(v7839)
  t445 = extract<55:48>(v7839)
  t446 = extract<47:40>(v7839)
  t447 = extract<39:32>(v7839)
  t448 = extract<31:24>(v7839)
  t449 = extract<23:16>(v7839)
  t450 = extract<15:8>(v7839)
  t451 = extract<63:56>(v7843)
  t452 = extract<55:48>(v7843)
  t453 = extract<47:40>(v7843)
  t454 = extract<39:32>(v7843)
  t455 = extract<31:24>(v7843)
  t456 = extract<23:16>(v7843)
  t457 = extract<15:8>(v7843)
  t458 = extract<63:56>(v7863)
  t459 = extract<55:48>(v7863)
  t460 = extract<47:40>(v7863)
  t461 = extract<39:32>(v7863)
  t462 = extract<31:24>(v7863)
  t463 = extract<23:16>(v7863)
  t464 = extract<15:8>(v7863)
  t465 = extract<63:56>(v7859)
  t466 = extract<55:48>(v7859)
  t467 = extract<47:40>(v7859)
  t468 = extract<39:32>(v7859)
  t469 = extract<31:24>(v7859)
  t470 = extract<23:16>(v7859)
  t471 = extract<15:8>(v7859)
  t472 = extract<63:56>(v7817)
  t473 = extract<55:48>(v7817)
  t474 = extract<47:40>(v7817)
  t475 = extract<39:32>(v7817)
  t476 = extract<31:24>(v7817)
  t477 = extract<23:16>(v7817)
  t478 = extract<15:8>(v7817)
  t479 = extract<63:56>(v7851)
  t480 = extract<55:48>(v7851)
  t481 = extract<47:40>(v7851)
  t482 = extract<39:32>(v7851)
  t483 = extract<31:24>(v7851)
  t484 = extract<23:16>(v7851)
  t485 = extract<15:8>(v7851)
  t486 = extract<31:0>(v8010)
  t487 = extract<7:0>(v8186)
  t488 = (0x2 * extract<7:0>(v8186))
  t489 = (0x3 * extract<7:0>(v8186))
  t490 = (0x4 * extract<7:0>(v8186))
  t491 = (0x5 * extract<7:0>(v8186))
  t492 = (0x6 * extract<7:0>(v8186))
  t493 = (0x7 * extract<7:0>(v8186))
  t494 = (0x8 * extract<7:0>(v8186))
  t495 = (0x9 * extract<7:0>(v8186))
  t496 = (0xa * extract<7:0>(v8186))
  t497 = (0xb * extract<7:0>(v8186))
  t498 = (0xc * extract<7:0>(v8186))
  t499 = (0xd * extract<7:0>(v8186))
  t500 = (0xe * extract<7:0>(v8186))
  t501 = (0xf * extract<7:0>(v8186))
  t502 = (0x10 * extract<7:0>(v8186))
  t503 = (0x11 * extract<7:0>(v8186))
  t504 = (0x12 * extract<7:0>(v8186))
  t505 = (0x13 * extract<7:0>(v8186))
  t506 = (0x14 * extract<7:0>(v8186))
  t507 = (0x15 * extract<7:0>(v8186))
  t508 = (0x16 * extract<7:0>(v8186))
  t509 = (0x17 * extract<7:0>(v8186))
  t510 = (0x18 * extract<7:0>(v8186))
  t511 = (0x19 * extract<7:0>(v8186))
  t512 = (0x1a * extract<7:0>(v8186))
  t513 = (0x1b * extract<7:0>(v8186))
  t514 = (0x1c * extract<7:0>(v8186))
  t515 = (0x1d * extract<7:0>(v8186))
  t516 = (0x1e * extract<7:0>(v8186))
  t517 = (0x1f * extract<7:0>(v8186))
  t518 = (0x20 * extract<7:0>(v8186))
  t519 = (0x21 * extract<7:0>(v8186))
  t520 = (0x22 * extract<7:0>(v8186))
  t521 = (0x23 * extract<7:0>(v8186))
  t522 = (0x24 * extract<7:0>(v8186))
  t523 = (0x25 * extract<7:0>(v8186))
  t524 = (0x26 * extract<7:0>(v8186))
  t525 = (0x27 * extract<7:0>(v8186))
  t526 = (0x28 * extract<7:0>(v8186))
  t527 = (0x29 * extract<7:0>(v8186))
  t528 = (0x2a * extract<7:0>(v8186))
  t529 = (0x2b * extract<7:0>(v8186))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a5269b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f02bc6: mov rbp, rsp
    rbp = v2770;

    // 0x180f02bd0: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180f02bd8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f02be0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180f02bef: mov rsi, rax
    rsi = v2792;

    // 0x180f02bf2: mov r8, rax
    r8 = v2792;

    // 0x180f02c22: mov r9, rcx
    r9 = v2794;

    // 0x180f02c33: mov r10, rax
    r10 = v2861;

    // 0x180f02c36: mov r14, rax
    r14 = v2861;

    // 0x180f02c39: xor r10, rdi
    r10 = v2876;

    // 0x180f02c40: mov rax, r10
    rax = v2889;

    // 0x180f02c4f: mov rsi, r10
    rsi = v2889;

    // 0x180f02c69: mov r10, r14
    r10 = v2880;

    // 0x180f02c6c: xor r14, r11
    r14 = v2946;

    // 0x180f02c73: mov rax, r14
    rax = v2957;

    // 0x180f02c7a: mov r15, r14
    r15 = v2957;

    // 0x180f02c9f: mov r11, r10
    r11 = v2948;

    // 0x180f02ca6: xor r11, rdi
    r11 = v3012;

    // 0x180f02cad: mov rax, r11
    rax = v3034;

    // 0x180f02cb4: mov r14, r11
    r14 = v3034;

    // 0x180f02d02: mov r11, r10
    r11 = v2948;

    // 0x180f02d05: xor r11, rdi
    r11 = v3134;

    // 0x180f02d0c: mov rax, r11
    rax = v3145;

    // 0x180f02d13: mov r14, r11
    r14 = v3145;

    // 0x180f02d5f: mov rsi, rcx
    rsi = v3260;

    // 0x180f02d98: or rax, rsi
    rax = v3317;

    // 0x180f02dac: sub rdi, r13
    rdi = v3341;

    // 0x180f02daf: imul rdi, rax
    rdi = v3349;

    // 0x180f02dbd: mov rbx, rdx
    rbx = v2796;

    // 0x180f02dc7: mov r13, rcx
    r13 = v3339;

    // 0x180f02dcd: mov r14, r13
    r14 = v3385;

    // 0x180f02de1: mov rsi, r9
    rsi = v3403;

    // 0x180f02de4: xor rsi, r10
    rsi = v3405;

    // 0x180f02deb: mov r15, rsi
    r15 = v3416;

    // 0x180f02dfc: mov r12, rsi
    r12 = v3416;

    // 0x180f02e21: mov r14, r9
    r14 = v3403;

    // 0x180f02e24: xor r14, r8
    r14 = v3477;

    // 0x180f02e2b: mov rdx, r14
    rdx = v3488;

    // 0x180f02e32: mov rax, r14
    rax = v3488;

    // 0x180f02e50: mov r10, rax
    r10 = v3539;

    // 0x180f02e61: mov rdx, r9
    rdx = v3403;

    // 0x180f02e64: xor rdx, rax
    rdx = v3552;

    // 0x180f02e6b: mov rsi, rdx
    rsi = v3574;

    // 0x180f02e72: mov r8, rdx
    r8 = v3574;

    // 0x180f02eaa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2796;

    // 0x180f02ec3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x180f02eca: add rdx, qword ptr [r14 + 0x50]
    rdx = v2234;

    // 0x180f02ee9: xor r9, rax
    r9 = v3721;

    // 0x180f02ef0: mov rsi, r9
    rsi = v3730;

    // 0x180f02ef7: mov r8, r9
    r8 = v3730;

    // 0x180f02f22: mov rax, qword ptr [rbp - 0x28]
    rax = v3228;

    // 0x180f02f26: lea rax, [rax + rbx]
    rax = v3791;

    // 0x180f02f2a: mov r9, r14
    r9 = v3684;

    // 0x180f02f2d: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x180f02f37: mov r14, qword ptr [r14 + 8]
    r14 = v2059;

    // 0x180f02f3b: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x180f02f46: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180f02f51: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180f02f5f: mov rcx, qword ptr [r9 + 0xb8]
    rcx = v2054;

    // 0x180f02f6d: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x180f02f7b: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x180f02f94: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x180f02fa2: mov rdx, qword ptr [r9 + 0x178]
    rdx = v2057;

    // 0x180f02fc6: mov rsi, rax
    rsi = v3948;

    // 0x180f02fc9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x180f02fee: mov rdi, rsi
    rdi = v3955;

    // 0x180f02ff1: add rax, r15
    rax = v3979;

    // 0x180f02ff4: mov r12, qword ptr [rbp - 0x18]
    r12 = v3260;

    // 0x180f03000: mov r15, r8
    r15 = v3959;

    // 0x180f0300d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2796;

    // 0x180f03014: mov r11, qword ptr [rbp - 0x38]
    r11 = v2815;

    // 0x180f03035: mov rdx, r13
    rdx = v3385;

    // 0x180f03053: add rax, rsi
    rax = v4095;

    // 0x180f03056: mov rdx, rbx
    rdx = v3791;

    // 0x180f0305c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3210;

    // 0x180f03064: add r8, rdx
    r8 = v4113;

    // 0x180f03067: mov rsi, rdx
    rsi = v4113;

    // 0x180f0306a: mov r9, qword ptr [rbp - 0x20]
    r9 = v3292;

    // 0x180f03072: sub rax, r8
    rax = v4103;

    // 0x180f030a7: add rax, rsi
    rax = v4135;

    // 0x180f030ce: add rdx, rsi
    rdx = v4238;

    // 0x180f030d1: mov rcx, r15
    rcx = v4018;

    // 0x180f030d4: add r8, r15
    r8 = v4018;

    // 0x180f030e2: mov r15, r9
    r15 = v4137;

    // 0x180f030e5: add rcx, rax
    rcx = v4258;

    // 0x180f030ef: sub rdx, rax
    rdx = v4250;

    // 0x180f030ff: mov r13, rax
    r13 = v4314;

    // 0x180f0310c: mov rdi, r14
    rdi = v3812;

    // 0x180f0310f: xor rdi, rdx
    rdi = t1;

    // 0x180f03112: imul rdi, rdx
    rdi = t2;

    // 0x180f03116: mov rsi, rdi
    rsi = v4335;

    // 0x180f03119: shr rsi, 0x3c
    rsi = t3;

    // 0x180f03126: mov rax, rdi
    rax = v4335;

    // 0x180f0312b: shr rax, cl
    rax = t4;

    // 0x180f0312e: mov ecx, esi
    rcx = t5;

    // 0x180f03130: shr rax, cl
    rax = t6;

    // 0x180f03133: xor rax, rdi
    rax = t7;

    // 0x180f03136: imul rax, rdx
    rax = t8;

    // 0x180f03144: mov r8, r14
    r8 = v3812;

    // 0x180f03147: xor r8, rdx
    r8 = t9;

    // 0x180f0314a: imul r8, rdx
    r8 = t10;

    // 0x180f0314e: mov rsi, r8
    rsi = v4408;

    // 0x180f03151: shr rsi, 0x3c
    rsi = t11;

    // 0x180f03155: mov rdi, r8
    rdi = v4408;

    // 0x180f0315a: shr rdi, cl
    rdi = t12;

    // 0x180f0315d: mov ecx, esi
    rcx = t13;

    // 0x180f0315f: shr rdi, cl
    rdi = t14;

    // 0x180f03162: xor rdi, r8
    rdi = t15;

    // 0x180f03165: imul rdi, rdx
    rdi = t16;

    // 0x180f03169: xor rax, rdi
    rax = t17;

    // 0x180f03176: add r8, rax
    r8 = t18;

    // 0x180f03183: mov rdx, r14
    rdx = v3812;

    // 0x180f03186: xor rdx, rax
    rdx = t19;

    // 0x180f03189: imul rdx, rax
    rdx = t20;

    // 0x180f0318d: mov rsi, rdx
    rsi = v4481;

    // 0x180f03190: shr rsi, 0x3c
    rsi = t21;

    // 0x180f03194: mov r9, rdx
    r9 = v4481;

    // 0x180f03199: shr r9, cl
    r9 = t22;

    // 0x180f0319c: mov ecx, esi
    rcx = t23;

    // 0x180f0319e: shr r9, cl
    r9 = t24;

    // 0x180f031a1: xor r9, rdx
    r9 = t25;

    // 0x180f031a4: imul r9, rax
    r9 = t26;

    // 0x180f031a8: xor r9, rdi
    r9 = t27;

    // 0x180f031b5: xor rdx, r9
    rdx = t28;

    // 0x180f031c2: mov r9, r14
    r9 = v3812;

    // 0x180f031c5: xor r9, rax
    r9 = t29;

    // 0x180f031c8: imul r9, rax
    r9 = t30;

    // 0x180f031cc: mov rsi, r9
    rsi = v4553;

    // 0x180f031cf: shr rsi, 0x3c
    rsi = t31;

    // 0x180f031d3: mov r11, r9
    r11 = v4553;

    // 0x180f031d8: shr r11, cl
    r11 = t32;

    // 0x180f031db: mov ecx, esi
    rcx = t33;

    // 0x180f031dd: shr r11, cl
    r11 = t34;

    // 0x180f031e0: xor r11, r9
    r11 = t35;

    // 0x180f031e3: imul r11, rax
    r11 = t36;

    // 0x180f031e7: xor r11, rdi
    r11 = t37;

    // 0x180f031f4: xor rcx, r11
    rcx = t38;

    // 0x180f031f7: mov rax, qword ptr [rbp - 8]
    rax = v4153;

    // 0x180f0320d: or rcx, rdx
    rcx = t39;

    // 0x180f03210: sete al
    rax = t40;

    // 0x180f0321d: xor r14, rdx
    r14 = t41;

    // 0x180f03220: imul r14, rdx
    r14 = t42;

    // 0x180f03224: mov rsi, r14
    rsi = v4671;

    // 0x180f03227: shr rsi, 0x3c
    rsi = t43;

    // 0x180f0322b: mov r9, r14
    r9 = v4671;

    // 0x180f03230: shr r9, cl
    r9 = t44;

    // 0x180f03233: mov ecx, esi
    rcx = t45;

    // 0x180f03235: shr r9, cl
    r9 = t46;

    // 0x180f03238: xor r9, r14
    r9 = t47;

    // 0x180f0323b: imul r9, rdx
    r9 = t48;

    // 0x180f0323f: xor r9, rdi
    r9 = t49;

    // 0x180f03252: sete r11b
    r11 = t50;

    // 0x180f03256: and r11d, eax
    r11 = t51;

    // 0x180f03259: imul r11, r8
    r11 = t52;

    // 0x180f03267: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2948;

    // 0x180f0326b: xor rcx, rax
    rcx = v4754;

    // 0x180f03272: mov rsi, rcx
    rsi = v4765;

    // 0x180f03279: mov rdx, rcx
    rdx = v4765;

    // 0x180f0327c: mov rdi, rcx
    rdi = v4765;

    // 0x180f0329c: mov rax, rdx
    rax = v4813;

    // 0x180f032ad: sub rdi, r11
    rdi = t53;

    // 0x180f032b0: add rdi, 0x27c18
    rdi = t54;

    // 0x180f032bc: add rdi, r11
    rdi = v4750;

    // 0x180f032bf: sub rax, rdi
    rax = t55;

    // 0x180f032cc: add rbx, rax
    rbx = t56;

    // 0x180f032d9: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3905;

    // 0x180f032e0: mov rdx, r9
    rdx = v4883;

    // 0x180f032e3: xor rdx, rax
    rdx = t57;

    // 0x180f032e6: imul rdx, rax
    rdx = t58;

    // 0x180f032ea: mov rsi, rdx
    rsi = v4894;

    // 0x180f032ed: shr rsi, 0x3c
    rsi = t59;

    // 0x180f032f1: mov r10, rdx
    r10 = v4894;

    // 0x180f032f7: shr r10, cl
    r10 = t60;

    // 0x180f032fa: mov ecx, esi
    rcx = t61;

    // 0x180f032fc: shr r10, cl
    r10 = t62;

    // 0x180f032ff: xor r10, rdx
    r10 = t63;

    // 0x180f03302: imul r10, rax
    r10 = t64;

    // 0x180f03310: mov rdx, r9
    rdx = v4883;

    // 0x180f03313: mov r11, r9
    r11 = v4883;

    // 0x180f03316: xor rdx, rax
    rdx = t65;

    // 0x180f03319: imul rdx, rax
    rdx = t66;

    // 0x180f0331d: mov rsi, rdx
    rsi = v4952;

    // 0x180f03320: shr rsi, 0x3c
    rsi = t67;

    // 0x180f03324: mov r9, rdx
    r9 = v4952;

    // 0x180f0332a: shr r9, cl
    r9 = t68;

    // 0x180f0332d: mov ecx, esi
    rcx = t69;

    // 0x180f0332f: shr r9, cl
    r9 = t70;

    // 0x180f03332: xor r9, rdx
    r9 = t71;

    // 0x180f03335: imul r9, rax
    r9 = t72;

    // 0x180f03339: xor r9, r10
    r9 = t73;

    // 0x180f03346: xor rax, r9
    rax = t74;

    // 0x180f03353: mov r9, r11
    r9 = v4943;

    // 0x180f03356: mov r14, r11
    r14 = v4943;

    // 0x180f03359: xor r9, rdx
    r9 = t75;

    // 0x180f0335c: imul r9, rdx
    r9 = t76;

    // 0x180f03360: mov rsi, r9
    rsi = v5026;

    // 0x180f03363: shr rsi, 0x3c
    rsi = t77;

    // 0x180f03367: mov r11, r9
    r11 = v5026;

    // 0x180f0336d: shr r11, cl
    r11 = t78;

    // 0x180f03370: mov ecx, esi
    rcx = t79;

    // 0x180f03372: shr r11, cl
    r11 = t80;

    // 0x180f03375: xor r11, r9
    r11 = t81;

    // 0x180f03378: imul r11, rdx
    r11 = t82;

    // 0x180f0337c: xor r11, r10
    r11 = t83;

    // 0x180f03389: xor rcx, r11
    rcx = t84;

    // 0x180f0338c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3210;

    // 0x180f0339b: or rcx, rax
    rcx = t85;

    // 0x180f0339e: sete al
    rax = t86;

    // 0x180f033ab: mov r9, r14
    r9 = v5017;

    // 0x180f033ae: xor r9, rdx
    r9 = t87;

    // 0x180f033b1: imul r9, rdx
    r9 = t88;

    // 0x180f033b5: mov rsi, r9
    rsi = v5131;

    // 0x180f033b8: shr rsi, 0x3c
    rsi = t89;

    // 0x180f033bc: mov r11, r9
    r11 = v5131;

    // 0x180f033c2: shr r11, cl
    r11 = t90;

    // 0x180f033c5: mov ecx, esi
    rcx = t91;

    // 0x180f033c7: shr r11, cl
    r11 = t92;

    // 0x180f033ca: xor r11, r9
    r11 = t93;

    // 0x180f033cd: imul r11, rdx
    r11 = t94;

    // 0x180f033d4: mov r8, r15
    r8 = v5176;

    // 0x180f033d7: xor r11, r10
    r11 = t95;

    // 0x180f033ea: sete r15b
    r15 = t96;

    // 0x180f033f8: mov rdx, r14
    rdx = v5017;

    // 0x180f033fb: xor rdx, rax
    rdx = t97;

    // 0x180f033fe: imul rdx, rax
    rdx = t98;

    // 0x180f03402: mov rsi, rdx
    rsi = v5222;

    // 0x180f03405: shr rsi, 0x3c
    rsi = t99;

    // 0x180f03409: mov r12, rdx
    r12 = v5222;

    // 0x180f0340f: shr r12, cl
    r12 = t100;

    // 0x180f03412: mov ecx, esi
    rcx = t101;

    // 0x180f03414: shr r12, cl
    r12 = t102;

    // 0x180f03422: xor r12, rdx
    r12 = t103;

    // 0x180f03425: imul r12, rax
    r12 = t104;

    // 0x180f03429: xor r12, r10
    r12 = t105;

    // 0x180f0342c: mov r9, rbx
    r9 = v5107;

    // 0x180f0342f: add r9, rdi
    r9 = v4855;

    // 0x180f03432: mov r10, r12
    r10 = v5287;

    // 0x180f03435: sub r10, r9
    r10 = t106;

    // 0x180f03449: mov r14, qword ptr [rbp - 0x58]
    r14 = v2794;

    // 0x180f0344d: mov rdi, r14
    rdi = v5327;

    // 0x180f03450: xor rdi, r8
    rdi = v5325;

    // 0x180f03457: mov rdx, rdi
    rdx = v5338;

    // 0x180f0345e: mov rax, rdi
    rax = v5338;

    // 0x180f0347a: add rsi, r10
    rsi = t107;

    // 0x180f03487: mov r11, r14
    r11 = v5327;

    // 0x180f0348a: xor r11, r10
    r11 = v5383;

    // 0x180f03491: mov rdx, r11
    rdx = v5394;

    // 0x180f03498: mov rbx, r11
    rbx = v5394;

    // 0x180f034c1: mov rdi, r14
    rdi = v5327;

    // 0x180f034c4: xor rdi, r8
    rdi = v5456;

    // 0x180f034cb: mov rdx, rdi
    rdx = v5467;

    // 0x180f034d2: mov r10, rdi
    r10 = v5467;

    // 0x180f034dd: shr r10, cl
    r10 = v5484;

    // 0x180f0350f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2796;

    // 0x180f03513: mov r8, qword ptr [rbp - 0x18]
    r8 = v3260;

    // 0x180f0351a: lea r10, [r9 + rsi]
    r10 = v5296;

    // 0x180f03528: sub r11, r10
    r11 = t108;

    // 0x180f0354a: mov rsi, r14
    rsi = v5327;

    // 0x180f0354d: xor rsi, rax
    rsi = v5600;

    // 0x180f03554: mov rdx, rsi
    rdx = v5611;

    // 0x180f0355b: mov rdi, rsi
    rdi = v5611;

    // 0x180f03585: mov rax, qword ptr [rbp - 8]
    rax = v4616;

    // 0x180f03589: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4260;

    // 0x180f03590: mov rax, qword ptr [rax + rdx]
    rax = v3918;

    // 0x180f03598: mov rax, qword ptr [rbp - 0x90]
    rax = v4285;

    // 0x180f0359f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4631;

    // 0x180f035a3: mov rax, qword ptr [rdx + rax]
    rax = v3918;

    // 0x180f035ae: mov r9, rcx
    r9 = v5720;

    // 0x180f035b1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3991;

    // 0x180f035c6: mov rax, r14
    rax = v5327;

    // 0x180f035d1: add rdx, r14
    rdx = v5327;

    // 0x180f035e5: xor rax, rdi
    rax = v5775;

    // 0x180f035ec: mov rdx, rax
    rdx = v5784;

    // 0x180f035f3: mov rsi, rax
    rsi = v5784;

    // 0x180f03620: mov rax, qword ptr [rbp - 0xb0]
    rax = v3799;

    // 0x180f03638: add r15, r12
    r15 = t109;

    // 0x180f0363b: mov r14, r10
    r14 = v5562;

    // 0x180f0363e: add r14, rax
    r14 = t110;

    // 0x180f03641: mov r13, qword ptr [rbp - 0x30]
    r13 = v5089;

    // 0x180f0365a: sub rax, rdi
    rax = v5857;

    // 0x180f0365d: add r15, rax
    r15 = t111;

    // 0x180f03663: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5296;

    // 0x180f0366a: sub rsi, rbx
    rsi = t112;

    // 0x180f0366d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5536;

    // 0x180f03674: sub rsi, r12
    rsi = v5948;

    // 0x180f03677: mov r8, r11
    r8 = v5587;

    // 0x180f0367a: sub rsi, r11
    rsi = v5958;

    // 0x180f03687: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3403;

    // 0x180f0368b: xor rcx, r10
    rcx = v5976;

    // 0x180f03692: mov rdx, rcx
    rdx = v5987;

    // 0x180f03699: mov r9, rcx
    r9 = v5987;

    // 0x180f0369c: mov r11, rcx
    r11 = v5987;

    // 0x180f036b4: add rcx, rsi
    rcx = t113;

    // 0x180f036d3: sub r9, rbx
    r9 = t114;

    // 0x180f036d6: sub r9, r12
    r9 = v6071;

    // 0x180f036de: sub r9, r8
    r9 = v6079;

    // 0x180f036e1: sub r9, rcx
    r9 = v6091;

    // 0x180f036ee: add rdx, r9
    rdx = t115;

    // 0x180f036f1: add r14, r8
    r14 = v5887;

    // 0x180f036f4: add r14, rcx
    r14 = v6117;

    // 0x180f03706: add r14, rcx
    r14 = t116;

    // 0x180f03709: add r14, rdx
    r14 = v6139;

    // 0x180f03710: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2796;

    // 0x180f03722: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3905;

    // 0x180f03729: and edx, r12d
    rdx = t117;

    // 0x180f0372c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3814;

    // 0x180f03733: sub rcx, rdx
    rcx = t118;

    // 0x180f0373d: mov r10, qword ptr [rbp - 0x70]
    r10 = v5258;

    // 0x180f03741: mov rbx, r10
    rbx = v6216;

    // 0x180f03744: mov r8, qword ptr [rbp - 0x78]
    r8 = v3660;

    // 0x180f03748: or rbx, r8
    rbx = v6220;

    // 0x180f0374b: or rbx, r13
    rbx = v5895;

    // 0x180f03763: mov r13, rsi
    r13 = v6166;

    // 0x180f0376d: sub rcx, rdx
    rcx = t119;

    // 0x180f03770: sub rcx, rbx
    rcx = v6270;

    // 0x180f0377d: add r9, rcx
    r9 = t120;

    // 0x180f03784: mov r11, r10
    r11 = v6216;

    // 0x180f03787: sub rax, r15
    rax = v5938;

    // 0x180f03797: add r15, rdi
    r15 = v5897;

    // 0x180f0379a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5819;

    // 0x180f037a2: add r15, rcx
    r15 = v6330;

    // 0x180f037a9: mov rcx, r8
    rcx = v6220;

    // 0x180f037ac: mov r14, qword ptr [rbp - 0x50]
    r14 = v3892;

    // 0x180f037c9: add rax, r14
    rax = v6355;

    // 0x180f037d3: mov rax, qword ptr [rbp - 0x40]
    rax = v5690;

    // 0x180f037d7: mov rsi, rax
    rsi = v6397;

    // 0x180f037da: sub rax, r14
    rax = t121;

    // 0x180f037ea: mov rax, r12
    rax = v6185;

    // 0x180f037ed: shr rax, cl
    rax = t122;

    // 0x180f037f0: mov r15, rax
    r15 = v6439;

    // 0x180f037f7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3879;

    // 0x180f037fe: xor r14, rcx
    r14 = t123;

    // 0x180f03809: add eax, ecx
    rax = t124;

    // 0x180f0380b: add eax, 0x707b69fc
    rax = t125;

    // 0x180f0381e: imul r13, rax
    r13 = t126;

    // 0x180f03822: sub r13, r14
    r13 = t127;

    // 0x180f03825: mov rax, r8
    rax = v6220;

    // 0x180f03836: imul rcx, r12
    rcx = t128;

    // 0x180f0383a: sub rcx, r15
    rcx = t129;

    // 0x180f03845: mov r12, r8
    r12 = v6220;

    // 0x180f03860: add r10, rax
    r10 = v6563;

    // 0x180f03868: sub rax, r10
    rax = v6559;

    // 0x180f03875: add rcx, rax
    rcx = v6585;

    // 0x180f03883: sub rax, rcx
    rax = v6577;

    // 0x180f03890: add rcx, rax
    rcx = v6618;

    // 0x180f03893: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5574;

    // 0x180f038a5: sub rax, rcx
    rax = v6610;

    // 0x180f038b2: add rcx, rax
    rcx = v6653;

    // 0x180f038c7: mov r11, rdi
    r11 = v6328;

    // 0x180f038ca: sub rax, rcx
    rax = v6645;

    // 0x180f038d7: add rax, rcx
    rax = v6696;

    // 0x180f038da: mov rdi, rax
    rdi = v6698;

    // 0x180f038e7: sub rcx, qword ptr [rbp - 0x60]
    rcx = v6708;

    // 0x180f038eb: mov rax, qword ptr [rbp - 0x28]
    rax = v5726;

    // 0x180f038fa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6052;

    // 0x180f0390e: mov rdi, rax
    rdi = v6718;

    // 0x180f03911: or rdi, r11
    rdi = v6686;

    // 0x180f03914: add rdx, rbx
    rdx = v6188;

    // 0x180f03917: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6197;

    // 0x180f0391e: sub rcx, rbx
    rcx = v6784;

    // 0x180f03925: add rdx, r9
    rdx = v6776;

    // 0x180f03928: sub rcx, r9
    rcx = v6786;

    // 0x180f0392f: add rcx, rdx
    rcx = v6798;

    // 0x180f03932: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2673;

    // 0x180f03939: mov rax, qword ptr [rbp - 0x68]
    rax = v6147;

    // 0x180f0394e: mov r11, qword ptr [rbp - 0x48]
    r11 = v2796;

    // 0x180f03955: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2792;

    // 0x180f0395c: sub r9, r14
    r9 = t130;

    // 0x180f0395f: add r9, rdx
    r9 = t131;

    // 0x180f03962: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3827;

    // 0x180f03969: sub rcx, r14
    rcx = t132;

    // 0x180f0396c: mov rax, qword ptr [rbp - 8]
    rax = v6229;

    // 0x180f03970: mov rdx, rax
    rdx = v6891;

    // 0x180f03977: sub r9, rdx
    r9 = v6873;

    // 0x180f0397a: mov rbx, r9
    rbx = v6899;

    // 0x180f03987: add r9, rbx
    r9 = t133;

    // 0x180f0398a: sub rcx, rdx
    rcx = v6883;

    // 0x180f0398d: add rdx, r14
    rdx = v6461;

    // 0x180f03994: add rdx, r9
    rdx = v6927;

    // 0x180f03997: sub rcx, r9
    rcx = v6919;

    // 0x180f0399e: add rcx, rdx
    rcx = v6939;

    // 0x180f039b2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3840;

    // 0x180f039b9: sub rcx, rdx
    rcx = t134;

    // 0x180f039c6: add rcx, r9
    rcx = t135;

    // 0x180f039c9: mov rbx, rax
    rbx = v6891;

    // 0x180f039d0: add rdx, rbx
    rdx = v6980;

    // 0x180f039d3: sub rsi, rdx
    rsi = t136;

    // 0x180f039d6: add rsi, r9
    rsi = t137;

    // 0x180f039dd: sub rcx, rsi
    rcx = v6999;

    // 0x180f039e0: sub rcx, rbx
    rcx = v7041;

    // 0x180f039e3: add rsi, rdx
    rsi = v7013;

    // 0x180f039f7: add rdx, rcx
    rdx = v7067;

    // 0x180f03a01: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3853;

    // 0x180f03a1a: add r8, rcx
    r8 = v7098;

    // 0x180f03a1d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5707;

    // 0x180f03a21: mov rsi, rbx
    rsi = v7118;

    // 0x180f03a24: sub rsi, rcx
    rsi = t138;

    // 0x180f03a3f: mov rdx, r11
    rdx = v6854;

    // 0x180f03a4d: or rdx, qword ptr [rbp - 0x130]
    rdx = v3317;

    // 0x180f03a54: mov r11, qword ptr [rbp - 0x110]
    r11 = v3866;

    // 0x180f03a5b: mov rax, qword ptr [rbp - 0x50]
    rax = v6439;

    // 0x180f03a5f: sub r11, rax
    r11 = t139;

    // 0x180f03a62: mov rcx, qword ptr [rbp - 8]
    rcx = v6229;

    // 0x180f03a6a: sub rbx, rax
    rbx = t140;

    // 0x180f03a6d: sub rbx, rcx
    rbx = v7183;

    // 0x180f03a7c: sub r11, rcx
    r11 = v7169;

    // 0x180f03a7f: sub r11, rbx
    r11 = v7225;

    // 0x180f03a86: or rdx, r15
    rdx = v7158;

    // 0x180f03a89: mov rcx, r15
    rcx = v6628;

    // 0x180f03a8c: mov rax, qword ptr [rbp - 0x70]
    rax = v5258;

    // 0x180f03a90: or rdx, rax
    rdx = v7245;

    // 0x180f03a93: mov r15, qword ptr [rbp - 0x30]
    r15 = v5089;

    // 0x180f03a97: or rdx, r15
    rdx = v7256;

    // 0x180f03a9a: or rdx, rdi
    rdx = v7265;

    // 0x180f03a9d: or rdi, rcx
    rdi = v7252;

    // 0x180f03aa0: add r13, r14
    r13 = v6461;

    // 0x180f03aa3: sub r12, r13
    r12 = t141;

    // 0x180f03ab0: add r14, r12
    r14 = t142;

    // 0x180f03ab7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6487;

    // 0x180f03abb: sub rcx, r13
    rcx = t143;

    // 0x180f03abe: sub rcx, r14
    rcx = v7318;

    // 0x180f03ac9: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3879;

    // 0x180f03ad0: sub r12, r13
    r12 = t144;

    // 0x180f03ad3: sub r12, r14
    r12 = v7351;

    // 0x180f03ad6: sub r12, rcx
    r12 = v7359;

    // 0x180f03add: mov rcx, r12
    rcx = v7375;

    // 0x180f03ae0: mov rbx, rdi
    rbx = v7279;

    // 0x180f03ae3: or rbx, rax
    rbx = v7254;

    // 0x180f03ae6: add rsi, r9
    rsi = v7122;

    // 0x180f03aed: add r8, rsi
    r8 = v7110;

    // 0x180f03af0: sub r9, rsi
    r9 = v7132;

    // 0x180f03af7: add r9, r8
    r9 = v7402;

    // 0x180f03afa: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x180f03b09: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6439;

    // 0x180f03b0d: mov rax, qword ptr [rbp - 8]
    rax = v7179;

    // 0x180f03b11: lea rsi, [rax + rdi]
    rsi = v7443;

    // 0x180f03b15: add rsi, qword ptr [rbp - 0x20]
    rsi = v7447;

    // 0x180f03b19: add r11, rsi
    r11 = v7449;

    // 0x180f03b24: lea rsi, [r14 + r13]
    rsi = v7286;

    // 0x180f03b28: add rsi, qword ptr [rbp - 0x18]
    rsi = v7476;

    // 0x180f03b2c: add rcx, rsi
    rcx = v7478;

    // 0x180f03b49: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6401;

    // 0x180f03b4d: add rcx, rsi
    rcx = v7511;

    // 0x180f03b54: mov rax, qword ptr [rbp - 0xb0]
    rax = v6378;

    // 0x180f03b5b: add rax, rcx
    rax = v7525;

    // 0x180f03b5e: sub rsi, rcx
    rsi = v7507;

    // 0x180f03b65: add rsi, rax
    rsi = v7527;

    // 0x180f03b70: mov rax, qword ptr [rbp - 0x80]
    rax = v6540;

    // 0x180f03b74: add rax, rdi
    rax = v7443;

    // 0x180f03b77: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3931;

    // 0x180f03b7e: sub rdi, rax
    rdi = t145;

    // 0x180f03b85: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3905;

    // 0x180f03b8c: sub rsi, rax
    rsi = t146;

    // 0x180f03b8f: add rax, rdi
    rax = v7568;

    // 0x180f03b92: sub rsi, rdi
    rsi = v7592;

    // 0x180f03b99: add rsi, rax
    rsi = v7600;

    // 0x180f03ba4: mov rax, qword ptr [rbp - 0x98]
    rax = v5756;

    // 0x180f03bbd: imul rax, rdx
    rax = v7652;

    // 0x180f03bce: imul rdx, qword ptr [rbp - 0x118]
    rdx = v3918;

    // 0x180f03be8: add rax, qword ptr [rbp - 0x60]
    rax = v7683;

    // 0x180f03bec: add rax, qword ptr [rbp - 0xe8]
    rax = v7685;

    // 0x180f03bfb: mov rax, qword ptr [rbp - 0x38]
    rax = v5903;

    // 0x180f03bff: add rax, qword ptr [rbp - 0x10]
    rax = v7712;

    // 0x180f03c0b: add r10, qword ptr [rbp - 0x128]
    r10 = v3686;

    // 0x180f03c12: add r10, qword ptr [rbp - 0x90]
    r10 = v7733;

    // 0x180f03c19: add r10, qword ptr [rbp - 0x88]
    r10 = v7741;

    // 0x180f03c20: add r10, qword ptr [rbp - 0xf0]
    r10 = v7749;

    // 0x180f03c27: add r10, qword ptr [rbp - 0x78]
    r10 = v7757;

    // 0x180f03c38: add rax, qword ptr [rbp - 0x68]
    rax = t147;

    // 0x180f03c43: pop rbp
    rbp = v2057;

    // 0x18039d42e: mov rsp, r12
    rsp = v7430;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6818;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6959;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7079;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7422;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7457;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7486;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7547;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7620;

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
    rax = v7639;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7668;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v7845;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7831;

    // 0x180185f57: mov r15, rcx
    r15 = v7831;

    // 0x180185f5a: imul r15, r14
    r15 = t148;

    // 0x180185f5e: mov r13, r15
    r13 = v7995;

    // 0x180185f61: shr r13, 0x20
    r13 = t149;

    // 0x180185f65: mov rbx, r15
    rbx = v7995;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t150;

    // 0x180185f6c: mov r12, r13
    r12 = v8001;

    // 0x180185f6f: mov ecx, ebx
    rcx = t151;

    // 0x180185f71: shr r12, cl
    r12 = t152;

    // 0x180185f74: xor r12, r15
    r12 = t153;

    // 0x180185f77: imul r12, r14
    r12 = t154;

    // 0x180185f7b: xor r12, rdi
    r12 = t155;

    // 0x180185f7e: shl rsi, 9
    rsi = t156;

    // 0x180185f82: or rsi, r8
    rsi = t157;

    // 0x180185f97: mov ecx, ebx
    rcx = t158;

    // 0x180185f99: shr r13, cl
    r13 = t159;

    // 0x180185f9c: xor r15, r13
    r15 = t160;

    // 0x180185f9f: imul r15, r14
    r15 = t161;

    // 0x180185fa3: xor r15, rdi
    r15 = t162;

    // 0x180185fb0: imul rax, r12
    rax = t163;

    // 0x180185fbb: neg rax
    rax = t164;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t165;

    // 0x180185fd7: neg rax
    rax = t166;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t167;

    // 0x180185ff3: neg rax
    rax = t168;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t169;

    // 0x18018600f: neg rax
    rax = t170;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t171;

    // 0x18018602e: xor r8, rdi
    r8 = t172;

    // 0x180186031: xor r8, rax
    r8 = t173;

    // 0x18018603e: imul rax, r12
    rax = t174;

    // 0x180186049: sub r9, rax
    r9 = t175;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee7f = t183;
    *(uint8_t*)0x7fff001fee7e = t184;
    *(uint8_t*)0x7fff001fee7d = t185;
    *(uint8_t*)0x7fff001fee7c = t186;
    *(uint8_t*)0x7fff001fee7b = t187;
    *(uint8_t*)0x7fff001fee7a = t188;
    *(uint8_t*)0x7fff001fee79 = t189;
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
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001feebf = t197;
    *(uint8_t*)0x7fff001feebe = t198;
    *(uint8_t*)0x7fff001feebd = t199;
    *(uint8_t*)0x7fff001feebc = t200;
    *(uint8_t*)0x7fff001feebb = t201;
    *(uint8_t*)0x7fff001feeba = t202;
    *(uint8_t*)0x7fff001feeb9 = t203;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t204;
    *(uint8_t*)0x7fff001feec6 = t205;
    *(uint8_t*)0x7fff001feec5 = t206;
    *(uint8_t*)0x7fff001feec4 = t207;
    *(uint8_t*)0x7fff001feec3 = t208;
    *(uint8_t*)0x7fff001feec2 = t209;
    *(uint8_t*)0x7fff001feec1 = t210;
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
    *(uint8_t*)0x7fff001feee7 = t211;
    *(uint8_t*)0x7fff001feee6 = t212;
    *(uint8_t*)0x7fff001feee5 = t213;
    *(uint8_t*)0x7fff001feee4 = t214;
    *(uint8_t*)0x7fff001feee3 = t215;
    *(uint8_t*)0x7fff001feee2 = t216;
    *(uint8_t*)0x7fff001feee1 = t217;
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
    *(uint8_t*)0x7fff001feeff = t218;
    *(uint8_t*)0x7fff001feefe = t219;
    *(uint8_t*)0x7fff001feefd = t220;
    *(uint8_t*)0x7fff001feefc = t221;
    *(uint8_t*)0x7fff001feefb = t222;
    *(uint8_t*)0x7fff001feefa = t223;
    *(uint8_t*)0x7fff001feef9 = t224;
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
    *(uint8_t*)0x7fff001fef0f = t225;
    *(uint8_t*)0x7fff001fef0e = t226;
    *(uint8_t*)0x7fff001fef0d = t227;
    *(uint8_t*)0x7fff001fef0c = t228;
    *(uint8_t*)0x7fff001fef0b = t229;
    *(uint8_t*)0x7fff001fef0a = t230;
    *(uint8_t*)0x7fff001fef09 = t231;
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
    *(uint8_t*)0x7fff001fef37 = t232;
    *(uint8_t*)0x7fff001fef36 = t233;
    *(uint8_t*)0x7fff001fef35 = t234;
    *(uint8_t*)0x7fff001fef34 = t235;
    *(uint8_t*)0x7fff001fef33 = t236;
    *(uint8_t*)0x7fff001fef32 = t237;
    *(uint8_t*)0x7fff001fef31 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef7f = t246;
    *(uint8_t*)0x7fff001fef7e = t247;
    *(uint8_t*)0x7fff001fef7d = t248;
    *(uint8_t*)0x7fff001fef7c = t249;
    *(uint8_t*)0x7fff001fef7b = t250;
    *(uint8_t*)0x7fff001fef7a = t251;
    *(uint8_t*)0x7fff001fef79 = t252;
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
    *(uint8_t*)0x7fff001fefbf = t253;
    *(uint8_t*)0x7fff001fefbe = t254;
    *(uint8_t*)0x7fff001fefbd = t255;
    *(uint8_t*)0x7fff001fefbc = t256;
    *(uint8_t*)0x7fff001fefbb = t257;
    *(uint8_t*)0x7fff001fefba = t258;
    *(uint8_t*)0x7fff001fefb9 = t259;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bc70a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a526ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a526bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f02bc5: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f02bf5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180f02bff: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2815;

    // 0x180f02c25: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x180f02ca2: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2948;

    // 0x180f02cdb: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3001;

    // 0x180f02d34: cmp r14, rax
    *(bytes<0>*)<sym> = 0x28f557324dd29a9c;

    // 0x180f02d41: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3210;

    // 0x180f02d49: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3228;

    // 0x180f02d59: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x80c2be70c97de804;

    // 0x180f02d62: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3260;

    // 0x180f02d72: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9127946f70016738;

    // 0x180f02d78: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3292;

    // 0x180f02d86: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9127946f70016737;

    // 0x180f02d91: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3317;

    // 0x180f02dc0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x25;
    *(uint8_t*)0x7fff001fedee = 0x2a;
    *(uint8_t*)0x7fff001feded = 0x47;
    *(uint8_t*)0x7fff001fedec = 0xbd;
    *(uint8_t*)0x7fff001fedeb = 0x4e;
    *(uint8_t*)0x7fff001fedea = 0xbe;
    *(uint8_t*)0x7fff001fede9 = 0x53;
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x180f02df5: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180f02e5d: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3403;

    // 0x180f02e99: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3550;

    // 0x180f02eb1: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3660;

    // 0x180f02ece: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3686;

    // 0x180f02f18: cmp r8, rax
    *(bytes<0>*)<sym> = 0xec03baa16ffcdff1;

    // 0x180f02f30: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3799;

    // 0x180f02f3f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t260;
    *(uint8_t*)0x7fff001fed6e = t261;
    *(uint8_t*)0x7fff001fed6d = t262;
    *(uint8_t*)0x7fff001fed6c = t263;
    *(uint8_t*)0x7fff001fed6b = t264;
    *(uint8_t*)0x7fff001fed6a = t265;
    *(uint8_t*)0x7fff001fed69 = t266;
    *(uint64_t*)0x7fff001fed68 = v3814;

    // 0x180f02f4a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t267;
    *(uint8_t*)0x7fff001fed3e = t268;
    *(uint8_t*)0x7fff001fed3d = t269;
    *(uint8_t*)0x7fff001fed3c = t270;
    *(uint8_t*)0x7fff001fed3b = t271;
    *(uint8_t*)0x7fff001fed3a = t272;
    *(uint8_t*)0x7fff001fed39 = t273;
    *(uint64_t*)0x7fff001fed38 = v3827;

    // 0x180f02f58: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v3840;

    // 0x180f02f66: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t281;
    *(uint8_t*)0x7fff001fed2e = t282;
    *(uint8_t*)0x7fff001fed2d = t283;
    *(uint8_t*)0x7fff001fed2c = t284;
    *(uint8_t*)0x7fff001fed2b = t285;
    *(uint8_t*)0x7fff001fed2a = t286;
    *(uint8_t*)0x7fff001fed29 = t287;
    *(uint64_t*)0x7fff001fed28 = v3853;

    // 0x180f02f74: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v3866;

    // 0x180f02f82: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t295;
    *(uint8_t*)0x7fff001fed5e = t296;
    *(uint8_t*)0x7fff001fed5d = t297;
    *(uint8_t*)0x7fff001fed5c = t298;
    *(uint8_t*)0x7fff001fed5b = t299;
    *(uint8_t*)0x7fff001fed5a = t300;
    *(uint8_t*)0x7fff001fed59 = t301;
    *(uint64_t*)0x7fff001fed58 = v3879;

    // 0x180f02f90: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3892;

    // 0x180f02f9b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t302;
    *(uint8_t*)0x7fff001fed7e = t303;
    *(uint8_t*)0x7fff001fed7d = t304;
    *(uint8_t*)0x7fff001fed7c = t305;
    *(uint8_t*)0x7fff001fed7b = t306;
    *(uint8_t*)0x7fff001fed7a = t307;
    *(uint8_t*)0x7fff001fed79 = t308;
    *(uint64_t*)0x7fff001fed78 = v3905;

    // 0x180f02fa9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t309;
    *(uint8_t*)0x7fff001fed1e = t310;
    *(uint8_t*)0x7fff001fed1d = t311;
    *(uint8_t*)0x7fff001fed1c = t312;
    *(uint8_t*)0x7fff001fed1b = t313;
    *(uint8_t*)0x7fff001fed1a = t314;
    *(uint8_t*)0x7fff001fed19 = t315;
    *(uint64_t*)0x7fff001fed18 = v3918;

    // 0x180f02fb4: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3931;

    // 0x180f02ffc: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001fecff = t309;
    *(uint8_t*)0x7fff001fecfe = t310;
    *(uint8_t*)0x7fff001fecfd = t311;
    *(uint8_t*)0x7fff001fecfc = t312;
    *(uint8_t*)0x7fff001fecfb = t313;
    *(uint8_t*)0x7fff001fecfa = t314;
    *(uint8_t*)0x7fff001fecf9 = t315;
    *(uint64_t*)0x7fff001fecf8 = v3918;

    // 0x180f03048: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3991;

    // 0x180f03082: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4153;

    // 0x180f030d7: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4260;

    // 0x180f030e8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4285;

    // 0x180f0312e: mov ecx, esi
    *(bytes<0>*)<sym> = t316;

    // 0x180f0315d: mov ecx, esi
    *(bytes<0>*)<sym> = t317;

    // 0x180f0319c: mov ecx, esi
    *(bytes<0>*)<sym> = t318;

    // 0x180f031db: mov ecx, esi
    *(bytes<0>*)<sym> = t319;

    // 0x180f031ff: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4616;

    // 0x180f03207: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4631;

    // 0x180f03233: mov ecx, esi
    *(bytes<0>*)<sym> = t320;

    // 0x180f0324f: cmp r9, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x180f03256: and r11d, eax
    *(bytes<0>*)<sym> = t322;

    // 0x180f0329f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4813;

    // 0x180f032fa: mov ecx, esi
    *(bytes<0>*)<sym> = t323;

    // 0x180f0332d: mov ecx, esi
    *(bytes<0>*)<sym> = t324;

    // 0x180f03370: mov ecx, esi
    *(bytes<0>*)<sym> = t325;

    // 0x180f03393: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5089;

    // 0x180f033c5: mov ecx, esi
    *(bytes<0>*)<sym> = t326;

    // 0x180f033e7: cmp r11, rax
    *(bytes<0>*)<sym> = t327;

    // 0x180f03412: mov ecx, esi
    *(bytes<0>*)<sym> = t328;

    // 0x180f0341e: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5258;

    // 0x180f03438: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v5296;

    // 0x180f03508: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5536;

    // 0x180f0352e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5574;

    // 0x180f03582: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x78f156d02d13d695;

    // 0x180f03594: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t336;
    *(uint8_t*)0x7fff001fedf6 = t337;
    *(uint8_t*)0x7fff001fedf5 = t338;
    *(uint8_t*)0x7fff001fedf4 = t339;
    *(uint8_t*)0x7fff001fedf3 = t340;
    *(uint8_t*)0x7fff001fedf2 = t341;
    *(uint8_t*)0x7fff001fedf1 = t342;
    *(uint64_t*)0x7fff001fedf0 = v5690;

    // 0x180f035a7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t343;
    *(uint8_t*)0x7fff001fee16 = t344;
    *(uint8_t*)0x7fff001fee15 = t345;
    *(uint8_t*)0x7fff001fee14 = t346;
    *(uint8_t*)0x7fff001fee13 = t347;
    *(uint8_t*)0x7fff001fee12 = t348;
    *(uint8_t*)0x7fff001fee11 = t349;
    *(uint64_t*)0x7fff001fee10 = v5707;

    // 0x180f035b8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5726;

    // 0x180f035d4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5756;

    // 0x180f03608: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5819;

    // 0x180f03656: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xcc;
    *(uint8_t*)0x7fff001fedfe = 0x28;
    *(uint8_t*)0x7fff001fedfd = 0x4d;
    *(uint8_t*)0x7fff001fedfc = 0x2d;
    *(uint8_t*)0x7fff001fedfb = 0x30;
    *(uint8_t*)0x7fff001fedfa = 0xce;
    *(uint8_t*)0x7fff001fedf9 = 0x20;
    *(uint64_t*)0x7fff001fedf8 = v5903;

    // 0x180f036cf: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6052;

    // 0x180f0370c: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t350;
    *(uint8_t*)0x7fff001fedce = t351;
    *(uint8_t*)0x7fff001fedcd = t352;
    *(uint8_t*)0x7fff001fedcc = t353;
    *(uint8_t*)0x7fff001fedcb = t354;
    *(uint8_t*)0x7fff001fedca = t355;
    *(uint8_t*)0x7fff001fedc9 = t356;
    *(uint64_t*)0x7fff001fedc8 = v6147;

    // 0x180f03729: and edx, r12d
    *(bytes<0>*)<sym> = t357;

    // 0x180f03736: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t358;
    *(uint8_t*)0x7fff001fed6e = t359;
    *(uint8_t*)0x7fff001fed6d = t360;
    *(uint8_t*)0x7fff001fed6c = t361;
    *(uint8_t*)0x7fff001fed6b = t362;
    *(uint8_t*)0x7fff001fed6a = t363;
    *(uint8_t*)0x7fff001fed69 = t364;
    *(uint64_t*)0x7fff001fed68 = v6197;

    // 0x180f0374e: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6229;

    // 0x180f037a5: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6334;

    // 0x180f037b4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6357;

    // 0x180f037cc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v6378;

    // 0x180f037dd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v6401;

    // 0x180f037f3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t372;
    *(uint8_t*)0x7fff001fede6 = t373;
    *(uint8_t*)0x7fff001fede5 = t374;
    *(uint8_t*)0x7fff001fede4 = t375;
    *(uint8_t*)0x7fff001fede3 = t376;
    *(uint8_t*)0x7fff001fede2 = t377;
    *(uint8_t*)0x7fff001fede1 = t378;
    *(uint64_t*)0x7fff001fede0 = v6439;

    // 0x180f03809: add eax, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x180f0380b: add eax, 0x707b69fc
    *(bytes<0>*)<sym> = t380;

    // 0x180f03810: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t381;
    *(uint8_t*)0x7fff001fee1e = t382;
    *(uint8_t*)0x7fff001fee1d = t383;
    *(uint8_t*)0x7fff001fee1c = t384;
    *(uint8_t*)0x7fff001fee1b = t385;
    *(uint8_t*)0x7fff001fee1a = t386;
    *(uint8_t*)0x7fff001fee19 = t387;
    *(uint64_t*)0x7fff001fee18 = v6487;

    // 0x180f03841: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6540;

    // 0x180f0387c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6595;

    // 0x180f0389e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6630;

    // 0x180f038c0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6671;

    // 0x180f038f3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6720;

    // 0x180f03902: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6737;

    // 0x180f0390a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6752;

    // 0x180f0393d: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t388;
    *(uint8_t*)0x7fff001fee46 = t389;
    *(uint8_t*)0x7fff001fee45 = t390;
    *(uint8_t*)0x7fff001fee44 = t391;
    *(uint8_t*)0x7fff001fee43 = t392;
    *(uint8_t*)0x7fff001fee42 = t393;
    *(uint8_t*)0x7fff001fee41 = t394;
    *(uint64_t*)0x7fff001fee40 = v6828;

    // 0x180f03940: mov qword ptr [r8 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t395;
    *(uint8_t*)0x7fff001fee7e = t396;
    *(uint8_t*)0x7fff001fee7d = t397;
    *(uint8_t*)0x7fff001fee7c = t398;
    *(uint8_t*)0x7fff001fee7b = t399;
    *(uint8_t*)0x7fff001fee7a = t400;
    *(uint8_t*)0x7fff001fee79 = t401;
    *(uint64_t*)0x7fff001fee78 = v6818;

    // 0x180f039a1: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t402;
    *(uint8_t*)0x7fff001feebe = t403;
    *(uint8_t*)0x7fff001feebd = t404;
    *(uint8_t*)0x7fff001feebc = t405;
    *(uint8_t*)0x7fff001feebb = t406;
    *(uint8_t*)0x7fff001feeba = t407;
    *(uint8_t*)0x7fff001feeb9 = t408;
    *(uint64_t*)0x7fff001feeb8 = v6959;

    // 0x180f039fa: mov qword ptr [r8 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7079;

    // 0x180f03a70: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7179;

    // 0x180f03a78: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7210;

    // 0x180f03ac5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7334;

    // 0x180f03b01: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t409;
    *(uint8_t*)0x7fff001feefe = t410;
    *(uint8_t*)0x7fff001feefd = t411;
    *(uint8_t*)0x7fff001feefc = t412;
    *(uint8_t*)0x7fff001feefb = t413;
    *(uint8_t*)0x7fff001feefa = t414;
    *(uint8_t*)0x7fff001feef9 = t415;
    *(uint64_t*)0x7fff001feef8 = v7422;

    // 0x180f03b1c: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t416;
    *(uint8_t*)0x7fff001fef0e = t417;
    *(uint8_t*)0x7fff001fef0d = t418;
    *(uint8_t*)0x7fff001fef0c = t419;
    *(uint8_t*)0x7fff001fef0b = t420;
    *(uint8_t*)0x7fff001fef0a = t421;
    *(uint8_t*)0x7fff001fef09 = t422;
    *(uint64_t*)0x7fff001fef08 = v7457;

    // 0x180f03b2f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
    *(uint64_t*)0x7fff001fef30 = v7486;

    // 0x180f03b68: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7547;

    // 0x180f03b9c: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
    *(uint64_t*)0x7fff001fef60 = v7620;

    // 0x180f03bab: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7639;

    // 0x180f03bd6: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t437;
    *(uint8_t*)0x7fff001fefbe = t438;
    *(uint8_t*)0x7fff001fefbd = t439;
    *(uint8_t*)0x7fff001fefbc = t440;
    *(uint8_t*)0x7fff001fefbb = t441;
    *(uint8_t*)0x7fff001fefba = t442;
    *(uint8_t*)0x7fff001fefb9 = t443;
    *(uint64_t*)0x7fff001fefb8 = v7668;

    // 0x180f03bf3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7693;

    // 0x180f03c03: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7714;

    // 0x18039d431: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x18039d436;

    // 0x18039d43e: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x18039d443;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t444;
    *(uint8_t*)0x7fff001feff6 = t445;
    *(uint8_t*)0x7fff001feff5 = t446;
    *(uint8_t*)0x7fff001feff4 = t447;
    *(uint8_t*)0x7fff001feff3 = t448;
    *(uint8_t*)0x7fff001feff2 = t449;
    *(uint8_t*)0x7fff001feff1 = t450;
    *(uint64_t*)0x7fff001feff0 = v7839;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t451;
    *(uint8_t*)0x7fff001fefee = t452;
    *(uint8_t*)0x7fff001fefed = t453;
    *(uint8_t*)0x7fff001fefec = t454;
    *(uint8_t*)0x7fff001fefeb = t455;
    *(uint8_t*)0x7fff001fefea = t456;
    *(uint8_t*)0x7fff001fefe9 = t457;
    *(uint64_t*)0x7fff001fefe8 = v7843;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t458;
    *(uint8_t*)0x7fff001fefe6 = t459;
    *(uint8_t*)0x7fff001fefe5 = t460;
    *(uint8_t*)0x7fff001fefe4 = t461;
    *(uint8_t*)0x7fff001fefe3 = t462;
    *(uint8_t*)0x7fff001fefe2 = t463;
    *(uint8_t*)0x7fff001fefe1 = t464;
    *(uint64_t*)0x7fff001fefe0 = v7863;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7853;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t465;
    *(uint8_t*)0x7fff001fefd6 = t466;
    *(uint8_t*)0x7fff001fefd5 = t467;
    *(uint8_t*)0x7fff001fefd4 = t468;
    *(uint8_t*)0x7fff001fefd3 = t469;
    *(uint8_t*)0x7fff001fefd2 = t470;
    *(uint8_t*)0x7fff001fefd1 = t471;
    *(uint64_t*)0x7fff001fefd0 = v7859;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t472;
    *(uint8_t*)0x7fff001fefce = t473;
    *(uint8_t*)0x7fff001fefcd = t474;
    *(uint8_t*)0x7fff001fefcc = t475;
    *(uint8_t*)0x7fff001fefcb = t476;
    *(uint8_t*)0x7fff001fefca = t477;
    *(uint8_t*)0x7fff001fefc9 = t478;
    *(uint64_t*)0x7fff001fefc8 = v7817;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t479;
    *(uint8_t*)0x7fff001fefc6 = t480;
    *(uint8_t*)0x7fff001fefc5 = t481;
    *(uint8_t*)0x7fff001fefc4 = t482;
    *(uint8_t*)0x7fff001fefc3 = t483;
    *(uint8_t*)0x7fff001fefc2 = t484;
    *(uint8_t*)0x7fff001fefc1 = t485;
    *(uint64_t*)0x7fff001fefc0 = v7851;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xfe73c9cd05d0eeba: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t487;
    *(uint8_t*)0xfa6609449faf880c = t487;

    // 0xfe73c9cd05d0eebc: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t488;
    *(uint8_t*)0xfa6609449faf880c = t488;

    // 0xfe73c9cd05d0eebe: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t489;
    *(uint8_t*)0xfa6609449faf880c = t489;

    // 0xfe73c9cd05d0eec0: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t490;
    *(uint8_t*)0xfa6609449faf880c = t490;

    // 0xfe73c9cd05d0eec2: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t491;
    *(uint8_t*)0xfa6609449faf880c = t491;

    // 0xfe73c9cd05d0eec4: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t492;
    *(uint8_t*)0xfa6609449faf880c = t492;

    // 0xfe73c9cd05d0eec6: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t493;
    *(uint8_t*)0xfa6609449faf880c = t493;

    // 0xfe73c9cd05d0eec8: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t494;
    *(uint8_t*)0xfa6609449faf880c = t494;

    // 0xfe73c9cd05d0eeca: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t495;
    *(uint8_t*)0xfa6609449faf880c = t495;

    // 0xfe73c9cd05d0eecc: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t496;
    *(uint8_t*)0xfa6609449faf880c = t496;

    // 0xfe73c9cd05d0eece: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t497;
    *(uint8_t*)0xfa6609449faf880c = t497;

    // 0xfe73c9cd05d0eed0: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t498;
    *(uint8_t*)0xfa6609449faf880c = t498;

    // 0xfe73c9cd05d0eed2: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t499;
    *(uint8_t*)0xfa6609449faf880c = t499;

    // 0xfe73c9cd05d0eed4: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t500;
    *(uint8_t*)0xfa6609449faf880c = t500;

    // 0xfe73c9cd05d0eed6: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t501;
    *(uint8_t*)0xfa6609449faf880c = t501;

    // 0xfe73c9cd05d0eed8: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t502;
    *(uint8_t*)0xfa6609449faf880c = t502;

    // 0xfe73c9cd05d0eeda: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t503;
    *(uint8_t*)0xfa6609449faf880c = t503;

    // 0xfe73c9cd05d0eedc: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t504;
    *(uint8_t*)0xfa6609449faf880c = t504;

    // 0xfe73c9cd05d0eede: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t505;
    *(uint8_t*)0xfa6609449faf880c = t505;

    // 0xfe73c9cd05d0eee0: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t506;
    *(uint8_t*)0xfa6609449faf880c = t506;

    // 0xfe73c9cd05d0eee2: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t507;
    *(uint8_t*)0xfa6609449faf880c = t507;

    // 0xfe73c9cd05d0eee4: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t508;
    *(uint8_t*)0xfa6609449faf880c = t508;

    // 0xfe73c9cd05d0eee6: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t509;
    *(uint8_t*)0xfa6609449faf880c = t509;

    // 0xfe73c9cd05d0eee8: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t510;
    *(uint8_t*)0xfa6609449faf880c = t510;

    // 0xfe73c9cd05d0eeea: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t511;
    *(uint8_t*)0xfa6609449faf880c = t511;

    // 0xfe73c9cd05d0eeec: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t512;
    *(uint8_t*)0xfa6609449faf880c = t512;

    // 0xfe73c9cd05d0eeee: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t513;
    *(uint8_t*)0xfa6609449faf880c = t513;

    // 0xfe73c9cd05d0eef0: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t514;
    *(uint8_t*)0xfa6609449faf880c = t514;

    // 0xfe73c9cd05d0eef2: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t515;
    *(uint8_t*)0xfa6609449faf880c = t515;

    // 0xfe73c9cd05d0eef4: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t516;
    *(uint8_t*)0xfa6609449faf880c = t516;

    // 0xfe73c9cd05d0eef6: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t517;
    *(uint8_t*)0xfa6609449faf880c = t517;

    // 0xfe73c9cd05d0eef8: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t518;
    *(uint8_t*)0xfa6609449faf880c = t518;

    // 0xfe73c9cd05d0eefa: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t519;
    *(uint8_t*)0xfa6609449faf880c = t519;

    // 0xfe73c9cd05d0eefc: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t520;
    *(uint8_t*)0xfa6609449faf880c = t520;

    // 0xfe73c9cd05d0eefe: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t521;
    *(uint8_t*)0xfa6609449faf880c = t521;

    // 0xfe73c9cd05d0ef00: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t522;
    *(uint8_t*)0xfa6609449faf880c = t522;

    // 0xfe73c9cd05d0ef02: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t523;
    *(uint8_t*)0xfa6609449faf880c = t523;

    // 0xfe73c9cd05d0ef04: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t524;
    *(uint8_t*)0xfa6609449faf880c = t524;

    // 0xfe73c9cd05d0ef06: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t525;
    *(uint8_t*)0xfa6609449faf880c = t525;

    // 0xfe73c9cd05d0ef08: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t526;
    *(uint8_t*)0xfa6609449faf880c = t526;

    // 0xfe73c9cd05d0ef0a: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t527;
    *(uint8_t*)0xfa6609449faf880c = t527;

    // 0xfe73c9cd05d0ef0c: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t528;
    *(uint8_t*)0xfa6609449faf880c = t528;

    // 0xfe73c9cd05d0ef0e: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = t529;
    *(uint8_t*)0xfa6609449faf880c = t529;
```
