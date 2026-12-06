# Devirtualized pseudocode — chain driver_1403b212a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b212a` |
| seed | `0xde30b5770d7d2fe4` |
| insns_emulated | `3349` |
| expected_insns | `880` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25896` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 870 |
| raw mem_writes | 5856 |
| stmts after lifting | 2070 |
| constant-only writes before fold | 1112 |
| constant-only writes after fold  | 1112 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 549 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.91 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25898
```

## CSE common sub-expressions

```
    t1 = (v3795 ^ v3793)
    t2 = (v3799 * v3793)
    t3 = (v3810 >> 0x3c)
    t4 = (v3819 >> 0x20)
    t5 = (v3821 >> (zext<64>(extract<7:0>(v3812)) & 0x3f))
    t6 = (v3828 ^ v3806)
    t7 = (v3846 ^ v3844)
    t8 = (v3850 * v3844)
    t9 = (v3861 >> 0x3c)
   t10 = (v3870 >> 0x20)
   t11 = (v3872 >> (zext<64>(extract<7:0>(v3863)) & 0x3f))
   t12 = (v3842 * v3793)
   t13 = (v3879 ^ v3857)
   t14 = (v3890 * v3844)
   t15 = (v3903 ^ v3901)
   t16 = (v3905 * v3901)
   t17 = (v3916 >> 0x3c)
   t18 = (v3925 >> 0x20)
   t19 = (v3927 >> (zext<64>(extract<7:0>(v3918)) & 0x3f))
   t20 = (v3934 ^ v3912)
   t21 = (v3941 * v3901)
   t22 = (v3948 ^ v3897)
   t23 = (v3959 ^ v3952)
   t24 = (v3970 ^ v3968)
   t25 = (v3985 * v3968)
   t26 = (v3996 >> 0x3c)
   t27 = (v4005 >> 0x20)
   t28 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t29 = (v4014 ^ v3992)
   t30 = (v4021 * v3968)
   t31 = (v4028 ^ v3897)
   t32 = (v4039 ^ v4032)
   t33 = (v3886 ^ v3897)
   t34 = (v4066 + v4048)
   t35 = (v4041 | v3961)
   t36 = concat(0x0, ((v4088 == 1) ? 0x1 : 0x0))
   t37 = (v4094 ^ v4092)
   t38 = (v4096 * v4092)
   t39 = (v4107 >> 0x3c)
   t40 = (v4116 >> 0x20)
   t41 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t42 = (v4125 ^ v4103)
   t43 = (v4132 * v4092)
   t44 = (v4139 ^ v3897)
   t45 = concat(0x0, ((v4158 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4300)
   t47 = (v4068 * v4308)
   t48 = (v4519 - v4506)
   t49 = (v4542 + v4506)
   t50 = (v4739 - v4746)
   t51 = (v4762 + v4754)
   t52 = (v5071 - v4784)
   t53 = (v5189 - v4784)
   t54 = (v5196 - v5094)
   t55 = (v5229 ^ v5225)
   t56 = (v5231 * v5225)
   t57 = (v5242 >> 0x3c)
   t58 = (v5251 >> 0x20)
   t59 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t60 = (v5267 + v5217)
   t61 = (v5260 ^ v5238)
   t62 = (v5277 * v5225)
   t63 = (v5290 ^ v5288)
   t64 = (v5292 * v5288)
   t65 = (v5303 >> 0x3c)
   t66 = (v5312 >> 0x20)
   t67 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
   t68 = (v5321 ^ v5299)
   t69 = (v5328 * v5288)
   t70 = (v5335 ^ v5284)
   t71 = (v5346 ^ v5339)
   t72 = (v5357 ^ v5355)
   t73 = (v5359 * v5355)
   t74 = (v5370 >> 0x3c)
   t75 = (v5379 >> 0x20)
   t76 = (v5381 >> (zext<64>(extract<7:0>(v5372)) & 0x3f))
   t77 = (v5388 ^ v5366)
   t78 = (v5395 * v5355)
   t79 = (v5402 ^ v5284)
   t80 = (v5415 ^ v5413)
   t81 = (v5417 * v5413)
   t82 = (v5428 >> 0x3c)
   t83 = (v5437 >> 0x20)
   t84 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t85 = (v5453 ^ v5406)
   t86 = (v5455 | v5348)
   t87 = (v5446 ^ v5424)
   t88 = (v5469 * v5413)
   t89 = (v5476 ^ v5284)
   t90 = (v5487 ^ v5480)
   t91 = (v5511 + v5204)
   t92 = (v5521 - v5513)
   t93 = (v5489 | v5462)
   t94 = concat(0x0, ((v5560 == 1) ? 0x1 : 0x0))
   t95 = (v5566 ^ v5564)
   t96 = (v5568 * v5564)
   t97 = (v5579 >> 0x3c)
   t98 = (v5588 >> 0x20)
   t99 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
  t100 = (v5597 ^ v5575)
  t101 = (v5628 * v5564)
  t102 = (v5635 ^ v5284)
  t103 = (v5639 - v4784)
  t104 = (v5657 - v5094)
  t105 = (v5689 + v5681)
  t106 = (v5513 + v4160)
  t107 = (v5715 + v5707)
  t108 = (v5763 - v5765)
  t109 = (v5775 * v5767)
  t110 = (v5765 + v5777)
  t111 = -(v5781)
  t112 = (v5869 + v5879)
  t113 = (v5883 - v5879)
  t114 = (v5879 + v5777)
  t115 = (v5767 - v5909)
  t116 = (v5899 + v5934)
  t117 = (v5946 - v5934)
  t118 = (v5227 - v5981)
  t119 = concat(extract<63:8>(v5971), 0x0)
  t120 = zext<?>(v6002)
  t121 = concat(extract<63:8>(v6003), 0x20)
  t122 = concat(extract<63:8>(v5909), 0x0)
  t123 = concat(extract<63:8>(v5971), 0x1)
  t124 = (v6237 - v6228)
  t125 = (v6247 & v6249)
  t126 = (v6258 & v6249)
  t127 = (v6276 >> 0x2a)
  t128 = zext<?>(v6287)
  t129 = zext<?>(v6303)
  t130 = (v6312 & v6249)
  t131 = zext<?>(v6329)
  t132 = (v6330 << 0x2a)
  t133 = (v6314 - v6345)
  t134 = (v6347 + v6338)
  t135 = (v6371 & v6369)
  t136 = (v6235 & v6369)
  t137 = (v6387 >> 0x27)
  t138 = zext<?>(v6405)
  t139 = zext<?>(v6421)
  t140 = (v6239 & v6369)
  t141 = zext<?>(v6445)
  t142 = (v6446 << 0x27)
  t143 = (v6454 | v6430)
  t144 = (v6468 - v6345)
  t145 = (v6472 - v6365)
  t146 = (v6488 + v6365)
  t147 = (v6345 + v6492)
  t148 = -(v6492)
  t149 = (v6616 * v6618)
  t150 = (v6645 & v6647)
  t151 = (v6635 & v6647)
  t152 = (v6620 >> 0x2a)
  t153 = zext<?>(v6677)
  t154 = zext<?>(v6695)
  t155 = (v6637 & v6647)
  t156 = (v6719 << 0x2a)
  t157 = (v6727 | v6704)
  t158 = (v6741 - v6734)
  t159 = (v6751 + v6734)
  t160 = (v6226 - v6470)
  t161 = (v6891 + v6893)
  t162 = (v6884 - v6895)
  t163 = (v6913 + v6903)
  t164 = (v6923 + v6911)
  t165 = (v6956 + v5639)
  t166 = (v7009 * v7011)
  t167 = (v7017 * v7011)
  t168 = (v7023 + v7019)
  t169 = (v7019 - v7033)
  t170 = (v7037 + v7045)
  t171 = (v7061 + v7053)
  t172 = (v7053 - v7071)
  t173 = (v7045 + v7075)
  t174 = (v7103 + v7095)
  t175 = (v7013 + v6970)
  t176 = (v7117 + v7033)
  t177 = (v7133 + v7071)
  t178 = (v7165 + v7157)
  t179 = (v7167 + v5742)
  t180 = (v7349 * v7347)
  t181 = (v7355 >> 0x20)
  t182 = (v7364 >> 0x3c)
  t183 = (v7357 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t184 = (v7373 ^ v7351)
  t185 = (v7382 * v7347)
  t186 = (v7389 ^ v7343)
  t187 = (v7345 << 0x30)
  t188 = (v7400 | v7239)
  t189 = (v7414 * v7393)
  t190 = -(v7416)
  t191 = (v7432 * v7393)
  t192 = (v7438 ^ v7343)
  t193 = (v7440 ^ v7434)
  t194 = (v7454 * v7393)
  t195 = (v7460 - v7456)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v3848)
  t281 = extract<55:48>(v3848)
  t282 = extract<47:40>(v3848)
  t283 = extract<39:32>(v3848)
  t284 = extract<31:24>(v3848)
  t285 = extract<23:16>(v3848)
  t286 = extract<15:8>(v3848)
  t287 = extract<63:56>(v4048)
  t288 = extract<55:48>(v4048)
  t289 = extract<47:40>(v4048)
  t290 = extract<39:32>(v4048)
  t291 = extract<31:24>(v4048)
  t292 = extract<23:16>(v4048)
  t293 = extract<15:8>(v4048)
  t294 = (v4143 - v4150)
  t295 = extract<63:56>(v4173)
  t296 = extract<55:48>(v4173)
  t297 = extract<47:40>(v4173)
  t298 = extract<39:32>(v4173)
  t299 = extract<31:24>(v4173)
  t300 = extract<23:16>(v4173)
  t301 = extract<15:8>(v4173)
  t302 = extract<63:56>(v4186)
  t303 = extract<55:48>(v4186)
  t304 = extract<47:40>(v4186)
  t305 = extract<39:32>(v4186)
  t306 = extract<31:24>(v4186)
  t307 = extract<23:16>(v4186)
  t308 = extract<15:8>(v4186)
  t309 = extract<63:56>(v4201)
  t310 = extract<55:48>(v4201)
  t311 = extract<47:40>(v4201)
  t312 = extract<39:32>(v4201)
  t313 = extract<31:24>(v4201)
  t314 = extract<23:16>(v4201)
  t315 = extract<15:8>(v4201)
  t316 = extract<63:56>(v4214)
  t317 = extract<55:48>(v4214)
  t318 = extract<47:40>(v4214)
  t319 = extract<39:32>(v4214)
  t320 = extract<31:24>(v4214)
  t321 = extract<23:16>(v4214)
  t322 = extract<15:8>(v4214)
  t323 = extract<63:56>(v4227)
  t324 = extract<55:48>(v4227)
  t325 = extract<47:40>(v4227)
  t326 = extract<39:32>(v4227)
  t327 = extract<31:24>(v4227)
  t328 = extract<23:16>(v4227)
  t329 = extract<15:8>(v4227)
  t330 = extract<63:56>(v4240)
  t331 = extract<55:48>(v4240)
  t332 = extract<47:40>(v4240)
  t333 = extract<39:32>(v4240)
  t334 = extract<31:24>(v4240)
  t335 = extract<23:16>(v4240)
  t336 = extract<15:8>(v4240)
  t337 = extract<63:56>(v4253)
  t338 = extract<55:48>(v4253)
  t339 = extract<47:40>(v4253)
  t340 = extract<39:32>(v4253)
  t341 = extract<31:24>(v4253)
  t342 = extract<23:16>(v4253)
  t343 = extract<15:8>(v4253)
  t344 = extract<63:56>(v4266)
  t345 = extract<55:48>(v4266)
  t346 = extract<47:40>(v4266)
  t347 = extract<39:32>(v4266)
  t348 = extract<31:24>(v4266)
  t349 = extract<23:16>(v4266)
  t350 = extract<15:8>(v4266)
  t351 = (extract<31:0>(v4298) & extract<31:0>(v4090))
  t352 = extract<63:56>(v4301)
  t353 = extract<55:48>(v4301)
  t354 = extract<47:40>(v4301)
  t355 = extract<39:32>(v4301)
  t356 = extract<31:24>(v4300)
  t357 = extract<23:16>(v4300)
  t358 = extract<15:8>(v4300)
  t359 = extract<63:56>(v4784)
  t360 = extract<55:48>(v4784)
  t361 = extract<47:40>(v4784)
  t362 = extract<39:32>(v4784)
  t363 = extract<31:24>(v4784)
  t364 = extract<23:16>(v4784)
  t365 = extract<15:8>(v4784)
  t366 = extract<63:56>(v5639)
  t367 = extract<55:48>(v5639)
  t368 = extract<47:40>(v5639)
  t369 = extract<39:32>(v5639)
  t370 = extract<31:24>(v5639)
  t371 = extract<23:16>(v5639)
  t372 = extract<15:8>(v5639)
  t373 = extract<63:56>(v5742)
  t374 = extract<55:48>(v5742)
  t375 = extract<47:40>(v5742)
  t376 = extract<39:32>(v5742)
  t377 = extract<31:24>(v5742)
  t378 = extract<23:16>(v5742)
  t379 = extract<15:8>(v5742)
  t380 = extract<31:0>(v6000)
  t381 = extract<63:56>(v5750)
  t382 = extract<55:48>(v5750)
  t383 = extract<47:40>(v5750)
  t384 = extract<39:32>(v5750)
  t385 = extract<31:24>(v5750)
  t386 = extract<23:16>(v5750)
  t387 = extract<15:8>(v5750)
  t388 = extract<63:56>(v5979)
  t389 = extract<55:48>(v5979)
  t390 = extract<47:40>(v5979)
  t391 = extract<39:32>(v5979)
  t392 = extract<31:24>(v5979)
  t393 = extract<23:16>(v5979)
  t394 = extract<15:8>(v5979)
  t395 = extract<63:56>(v6136)
  t396 = extract<55:48>(v6136)
  t397 = extract<47:40>(v6136)
  t398 = extract<39:32>(v6136)
  t399 = extract<31:24>(v6136)
  t400 = extract<23:16>(v6136)
  t401 = extract<15:8>(v6136)
  t402 = extract<63:56>(v6207)
  t403 = extract<55:48>(v6207)
  t404 = extract<47:40>(v6207)
  t405 = extract<39:32>(v6207)
  t406 = extract<31:24>(v6207)
  t407 = extract<23:16>(v6207)
  t408 = extract<15:8>(v6207)
  t409 = extract<31:0>(v6278)
  t410 = (v6260 - v6251)
  t411 = (extract<31:0>(v6278) + zext<?>(v6297))
  t412 = (v6260 - v6314)
  t413 = (v6303 - (v6287 + zext<?>(v6323)))
  t414 = extract<31:0>(v6389)
  t415 = (v6380 - v6430)
  t416 = (v6421 - (v6405 + zext<?>(v6439)))
  t417 = extract<63:56>(v6524)
  t418 = extract<55:48>(v6524)
  t419 = extract<47:40>(v6524)
  t420 = extract<39:32>(v6524)
  t421 = extract<31:24>(v6524)
  t422 = extract<23:16>(v6524)
  t423 = extract<15:8>(v6524)
  t424 = extract<31:0>(v6670)
  t425 = (v6656 - v6649)
  t426 = (extract<31:0>(v6670) + zext<?>(v6689))
  t427 = extract<63:56>(v6755)
  t428 = extract<55:48>(v6755)
  t429 = extract<47:40>(v6755)
  t430 = extract<39:32>(v6755)
  t431 = extract<31:24>(v6755)
  t432 = extract<23:16>(v6755)
  t433 = extract<15:8>(v6755)
  t434 = extract<63:56>(v6792)
  t435 = extract<55:48>(v6792)
  t436 = extract<47:40>(v6792)
  t437 = extract<39:32>(v6792)
  t438 = extract<31:24>(v6792)
  t439 = extract<23:16>(v6792)
  t440 = extract<15:8>(v6792)
  t441 = extract<63:56>(v6828)
  t442 = extract<55:48>(v6828)
  t443 = extract<47:40>(v6828)
  t444 = extract<39:32>(v6828)
  t445 = extract<31:24>(v6828)
  t446 = extract<23:16>(v6828)
  t447 = extract<15:8>(v6828)
  t448 = extract<63:56>(v6937)
  t449 = extract<55:48>(v6937)
  t450 = extract<47:40>(v6937)
  t451 = extract<39:32>(v6937)
  t452 = extract<31:24>(v6937)
  t453 = extract<23:16>(v6937)
  t454 = extract<15:8>(v6937)
  t455 = extract<63:56>(v7221)
  t456 = extract<55:48>(v7221)
  t457 = extract<47:40>(v7221)
  t458 = extract<39:32>(v7221)
  t459 = extract<31:24>(v7221)
  t460 = extract<23:16>(v7221)
  t461 = extract<15:8>(v7221)
  t462 = extract<63:56>(v7229)
  t463 = extract<55:48>(v7229)
  t464 = extract<47:40>(v7229)
  t465 = extract<39:32>(v7229)
  t466 = extract<31:24>(v7229)
  t467 = extract<23:16>(v7229)
  t468 = extract<15:8>(v7229)
  t469 = extract<63:56>(v7261)
  t470 = extract<55:48>(v7261)
  t471 = extract<47:40>(v7261)
  t472 = extract<39:32>(v7261)
  t473 = extract<31:24>(v7261)
  t474 = extract<23:16>(v7261)
  t475 = extract<15:8>(v7261)
  t476 = extract<63:56>(v7259)
  t477 = extract<55:48>(v7259)
  t478 = extract<47:40>(v7259)
  t479 = extract<39:32>(v7259)
  t480 = extract<31:24>(v7259)
  t481 = extract<23:16>(v7259)
  t482 = extract<15:8>(v7259)
  t483 = extract<7:0>(v7407)
  t484 = (0x2 * extract<7:0>(v7407))
  t485 = (0x3 * extract<7:0>(v7407))
  t486 = (0x4 * extract<7:0>(v7407))
  t487 = (0x5 * extract<7:0>(v7407))
  t488 = (0x6 * extract<7:0>(v7407))
  t489 = (0x7 * extract<7:0>(v7407))
  t490 = (0x8 * extract<7:0>(v7407))
  t491 = (0x9 * extract<7:0>(v7407))
  t492 = (0xa * extract<7:0>(v7407))
  t493 = (0xb * extract<7:0>(v7407))
  t494 = (0xc * extract<7:0>(v7407))
  t495 = (0xd * extract<7:0>(v7407))
  t496 = (0xe * extract<7:0>(v7407))
  t497 = (0xf * extract<7:0>(v7407))
  t498 = (0x10 * extract<7:0>(v7407))
  t499 = (0x11 * extract<7:0>(v7407))
  t500 = (0x12 * extract<7:0>(v7407))
  t501 = (0x13 * extract<7:0>(v7407))
  t502 = (0x14 * extract<7:0>(v7407))
  t503 = (0x15 * extract<7:0>(v7407))
  t504 = (0x16 * extract<7:0>(v7407))
  t505 = (0x17 * extract<7:0>(v7407))
  t506 = (0x18 * extract<7:0>(v7407))
  t507 = (0x19 * extract<7:0>(v7407))
  t508 = (0x1a * extract<7:0>(v7407))
  t509 = (0x1b * extract<7:0>(v7407))
  t510 = (0x1c * extract<7:0>(v7407))
  t511 = (0x1d * extract<7:0>(v7407))
  t512 = (0x1e * extract<7:0>(v7407))
  t513 = (0x1f * extract<7:0>(v7407))
  t514 = (0x20 * extract<7:0>(v7407))
  t515 = (0x21 * extract<7:0>(v7407))
  t516 = (0x22 * extract<7:0>(v7407))
  t517 = (0x23 * extract<7:0>(v7407))
  t518 = (0x24 * extract<7:0>(v7407))
  t519 = (0x25 * extract<7:0>(v7407))
  t520 = (0x26 * extract<7:0>(v7407))
  t521 = (0x27 * extract<7:0>(v7407))
  t522 = (0x28 * extract<7:0>(v7407))
  t523 = (0x29 * extract<7:0>(v7407))
  t524 = (0x2a * extract<7:0>(v7407))
  t525 = (0x2b * extract<7:0>(v7407))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eb8198: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419fb1ab: mov rbp, rsp
    rbp = v2770;

    // 0x1419fb1b5: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1419fb1c4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1419fb1cc: mov rbx, r12
    rbx = v2673;

    // 0x1419fb1f2: mov r8, rcx
    r8 = v2840;

    // 0x1419fb21c: imul rdi, r8
    rdi = v2873;

    // 0x1419fb220: mov r9, r8
    r9 = v2842;

    // 0x1419fb268: imul r12, r8
    r12 = v2947;

    // 0x1419fb2a0: imul rdi, r9
    rdi = v3005;

    // 0x1419fb2a4: mov r11, r9
    r11 = v2885;

    // 0x1419fb2cb: imul r10, r8
    r10 = v3057;

    // 0x1419fb2cf: mov r9, r8
    r9 = v2918;

    // 0x1419fb307: imul r8, r11
    r8 = v3129;

    // 0x1419fb32f: mov rsi, qword ptr [rbx + 0xa8]
    rsi = v2315;

    // 0x1419fb336: imul rax, r9
    rax = v3168;

    // 0x1419fb353: mov r9, qword ptr [rbx + 0xf0]
    r9 = v2406;

    // 0x1419fb361: add r8, rdi
    r8 = v3241;

    // 0x1419fb36d: mov rdi, r9
    rdi = v3235;

    // 0x1419fb373: mov rdx, r9
    rdx = v3235;

    // 0x1419fb38b: mov r11, r14
    r11 = v3306;

    // 0x1419fb399: add r11, rbx
    r11 = v3319;

    // 0x1419fb3a3: mov rcx, r15
    rcx = v3331;

    // 0x1419fb3aa: add rcx, r11
    rcx = v3323;

    // 0x1419fb3ba: add rax, rax
    rax = v3354;

    // 0x1419fb3c7: add rsi, rcx
    rsi = v3369;

    // 0x1419fb3ca: mov r8, rsi
    r8 = v3371;

    // 0x1419fb3cd: sub rsi, rax
    rsi = v3371;

    // 0x1419fb43d: mov r9, rdx
    r9 = v3525;

    // 0x1419fb493: mov r13, qword ptr [rbp - 0x58]
    r13 = v2805;

    // 0x1419fb4a7: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x1419fb4cb: mov r14, qword ptr [rbp - 0x18]
    r14 = v2885;

    // 0x1419fb4cf: imul rcx, r14
    rcx = v3709;

    // 0x1419fb4e3: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3750;

    // 0x1419fb4f2: mov r15, qword ptr [rbp - 0x60]
    r15 = v2807;

    // 0x1419fb4f6: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x1419fb504: mov rdx, rcx
    rdx = v3791;

    // 0x1419fb507: mov r8, rcx
    r8 = v3791;

    // 0x1419fb50a: xor rdx, rax
    rdx = t1;

    // 0x1419fb50d: imul rdx, rax
    rdx = t2;

    // 0x1419fb511: mov rcx, rdx
    rcx = v3806;

    // 0x1419fb514: shr rcx, 0x3c
    rcx = t3;

    // 0x1419fb518: mov rsi, rdx
    rsi = v3806;

    // 0x1419fb51b: shr rsi, 0x20
    rsi = t4;

    // 0x1419fb51f: shr rsi, cl
    rsi = t5;

    // 0x1419fb522: xor rsi, rdx
    rsi = t6;

    // 0x1419fb525: mov r11, rsi
    r11 = v3835;

    // 0x1419fb532: mov rsi, r8
    rsi = v3797;

    // 0x1419fb535: mov r9, r8
    r9 = v3797;

    // 0x1419fb538: xor rsi, rdx
    rsi = t7;

    // 0x1419fb53b: imul rsi, rdx
    rsi = t8;

    // 0x1419fb53f: mov rcx, rsi
    rcx = v3857;

    // 0x1419fb542: shr rcx, 0x3c
    rcx = t9;

    // 0x1419fb546: mov r8, rsi
    r8 = v3857;

    // 0x1419fb549: shr r8, 0x20
    r8 = t10;

    // 0x1419fb54d: shr r8, cl
    r8 = t11;

    // 0x1419fb550: imul r11, rax
    r11 = t12;

    // 0x1419fb554: xor r8, rsi
    r8 = t13;

    // 0x1419fb557: imul r8, rdx
    r8 = t14;

    // 0x1419fb565: mov rdx, r9
    rdx = v3848;

    // 0x1419fb568: xor rdx, rax
    rdx = t15;

    // 0x1419fb56b: imul rdx, rax
    rdx = t16;

    // 0x1419fb56f: mov rcx, rdx
    rcx = v3912;

    // 0x1419fb572: shr rcx, 0x3c
    rcx = t17;

    // 0x1419fb576: mov rsi, rdx
    rsi = v3912;

    // 0x1419fb579: shr rsi, 0x20
    rsi = t18;

    // 0x1419fb57d: shr rsi, cl
    rsi = t19;

    // 0x1419fb580: xor rsi, rdx
    rsi = t20;

    // 0x1419fb583: imul rsi, rax
    rsi = t21;

    // 0x1419fb587: xor rsi, r8
    rsi = t22;

    // 0x1419fb594: xor rax, rsi
    rax = t23;

    // 0x1419fb5a1: mov rsi, r9
    rsi = v3848;

    // 0x1419fb5a4: mov rbx, r9
    rbx = v3848;

    // 0x1419fb5ae: xor rsi, rdx
    rsi = t24;

    // 0x1419fb5b1: imul rsi, rdx
    rsi = t25;

    // 0x1419fb5b5: mov rcx, rsi
    rcx = v3992;

    // 0x1419fb5b8: shr rcx, 0x3c
    rcx = t26;

    // 0x1419fb5bc: mov r9, rsi
    r9 = v3992;

    // 0x1419fb5bf: shr r9, 0x20
    r9 = t27;

    // 0x1419fb5c3: shr r9, cl
    r9 = t28;

    // 0x1419fb5c6: xor r9, rsi
    r9 = t29;

    // 0x1419fb5c9: imul r9, rdx
    r9 = t30;

    // 0x1419fb5cd: xor r9, r8
    r9 = t31;

    // 0x1419fb5da: xor rcx, r9
    rcx = t32;

    // 0x1419fb5dd: xor r11, r8
    r11 = t33;

    // 0x1419fb5f1: add rsi, r11
    rsi = t34;

    // 0x1419fb5f7: or rcx, rax
    rcx = t35;

    // 0x1419fb5fa: sete r9b
    r9 = t36;

    // 0x1419fb608: mov rdx, rbx
    rdx = v3972;

    // 0x1419fb60b: xor rdx, rax
    rdx = t37;

    // 0x1419fb60e: imul rdx, rax
    rdx = t38;

    // 0x1419fb612: mov rcx, rdx
    rcx = v4103;

    // 0x1419fb615: shr rcx, 0x3c
    rcx = t39;

    // 0x1419fb619: mov r11, rdx
    r11 = v4103;

    // 0x1419fb61c: shr r11, 0x20
    r11 = t40;

    // 0x1419fb620: shr r11, cl
    r11 = t41;

    // 0x1419fb623: xor r11, rdx
    r11 = t42;

    // 0x1419fb626: imul r11, rax
    r11 = t43;

    // 0x1419fb62a: xor r11, r8
    r11 = t44;

    // 0x1419fb63a: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x1419fb641: mov rax, qword ptr [r15 + 8]
    rax = v2048;

    // 0x1419fb649: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x1419fb658: mov rax, qword ptr [r15 + 0xe8]
    rax = v2051;

    // 0x1419fb666: mov rax, qword ptr [r15 + 0xf8]
    rax = v2053;

    // 0x1419fb674: mov rax, qword ptr [r15 + 0x100]
    rax = v2055;

    // 0x1419fb682: mov rax, qword ptr [r15 + 0x150]
    rax = v2403;

    // 0x1419fb690: mov rax, qword ptr [r15 + 0x158]
    rax = v2059;

    // 0x1419fb69e: mov rax, qword ptr [r15 + 0x170]
    rax = v2049;

    // 0x1419fb6b7: mov rax, qword ptr [rbp - 0x20]
    rax = v3485;

    // 0x1419fb6c4: sete al
    rax = t45;

    // 0x1419fb6c7: and eax, r9d
    rax = t46;

    // 0x1419fb6ca: mov r10, rax
    r10 = v4301;

    // 0x1419fb6db: mov rdi, r15
    rdi = v4294;

    // 0x1419fb6de: xor rdi, rax
    rdi = v4321;

    // 0x1419fb6e5: mov rcx, rdi
    rcx = v4332;

    // 0x1419fb6ec: mov rdx, rdi
    rdx = v4332;

    // 0x1419fb703: mov r9, r15
    r9 = v4294;

    // 0x1419fb706: xor r9, r8
    r9 = v4368;

    // 0x1419fb70d: mov rcx, r9
    rcx = v4379;

    // 0x1419fb714: mov rdi, r9
    rdi = v4379;

    // 0x1419fb71b: shr rdi, cl
    rdi = v4394;

    // 0x1419fb736: mov r8, r15
    r8 = v4294;

    // 0x1419fb739: xor r8, rax
    r8 = v4430;

    // 0x1419fb740: mov rcx, r8
    rcx = v4441;

    // 0x1419fb747: mov r9, r8
    r9 = v4441;

    // 0x1419fb775: imul rsi, r10
    rsi = t47;

    // 0x1419fb789: sub r8, rsi
    r8 = t48;

    // 0x1419fb793: imul r8, rax
    r8 = v4521;

    // 0x1419fb7ae: mov r9, r15
    r9 = v4294;

    // 0x1419fb7b8: xor r9, rdi
    r9 = v4566;

    // 0x1419fb7bf: mov rcx, r9
    rcx = v4588;

    // 0x1419fb7c6: mov r10, r9
    r10 = v4588;

    // 0x1419fb7fe: mov rbx, rcx
    rbx = v4668;

    // 0x1419fb80f: mov rdi, r15
    rdi = v4294;

    // 0x1419fb812: xor rdi, rax
    rdi = v4688;

    // 0x1419fb819: mov rcx, rdi
    rcx = v4699;

    // 0x1419fb820: mov r9, rdi
    r9 = v4699;

    // 0x1419fb834: add r8, rsi
    r8 = t49;

    // 0x1419fb837: sub r9, r8
    r9 = t50;

    // 0x1419fb844: add rax, r9
    rax = t51;

    // 0x1419fb84b: add rax, r8
    rax = v4746;

    // 0x1419fb84e: mov r10, rax
    r10 = v4776;

    // 0x1419fb85b: mov rdi, r11
    rdi = v4199;

    // 0x1419fb865: mov rcx, rdi
    rcx = v4797;

    // 0x1419fb86c: mov rsi, rdi
    rsi = v4797;

    // 0x1419fb880: mov r9, r11
    r9 = v4199;

    // 0x1419fb88a: mov rcx, r9
    rcx = v4837;

    // 0x1419fb891: mov rax, r9
    rax = v4837;

    // 0x1419fb8c3: mov rdi, r11
    rdi = v4199;

    // 0x1419fb8cd: mov rcx, rdi
    rcx = v4915;

    // 0x1419fb8d4: mov r8, rdi
    r8 = v4915;

    // 0x1419fb8ff: mov r8, r11
    r8 = v4199;

    // 0x1419fb902: mov r15, r11
    r15 = v4199;

    // 0x1419fb913: mov rcx, r8
    rcx = v4995;

    // 0x1419fb91a: mov r9, r8
    r9 = v4995;

    // 0x1419fb93e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2918;

    // 0x1419fb945: mov r8, r13
    r8 = v3669;

    // 0x1419fb955: sub r11, r10
    r11 = t52;

    // 0x1419fb95f: imul r11, rdx
    r11 = v5073;

    // 0x1419fb96b: mov r14, rdx
    r14 = v5112;

    // 0x1419fb97c: mov rdi, r15
    rdi = v4975;

    // 0x1419fb986: mov rcx, rdi
    rcx = v5131;

    // 0x1419fb98d: mov rdx, rdi
    rdx = v5131;

    // 0x1419fb9a8: sub rdx, r10
    rdx = t53;

    // 0x1419fb9ab: mov rdi, r10
    rdi = v4784;

    // 0x1419fb9b5: sub rdx, r11
    rdx = t54;

    // 0x1419fb9c2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4186;

    // 0x1419fb9c9: mov r9, r12
    r9 = v5227;

    // 0x1419fb9cc: xor r9, rax
    r9 = t55;

    // 0x1419fb9cf: imul r9, rax
    r9 = t56;

    // 0x1419fb9d3: mov rcx, r9
    rcx = v5238;

    // 0x1419fb9d6: shr rcx, 0x3c
    rcx = t57;

    // 0x1419fb9da: mov rsi, r9
    rsi = v5238;

    // 0x1419fb9dd: shr rsi, 0x20
    rsi = t58;

    // 0x1419fb9e1: shr rsi, cl
    rsi = t59;

    // 0x1419fb9ee: add r10, rdx
    r10 = t60;

    // 0x1419fb9f1: xor rsi, r9
    rsi = t61;

    // 0x1419fb9f4: imul rsi, rax
    rsi = t62;

    // 0x1419fba02: mov rdx, r12
    rdx = v5227;

    // 0x1419fba05: xor rdx, rax
    rdx = t63;

    // 0x1419fba08: imul rdx, rax
    rdx = t64;

    // 0x1419fba0c: mov rcx, rdx
    rcx = v5299;

    // 0x1419fba0f: shr rcx, 0x3c
    rcx = t65;

    // 0x1419fba13: mov r9, rdx
    r9 = v5299;

    // 0x1419fba16: shr r9, 0x20
    r9 = t66;

    // 0x1419fba1a: shr r9, cl
    r9 = t67;

    // 0x1419fba1d: xor r9, rdx
    r9 = t68;

    // 0x1419fba20: imul r9, rax
    r9 = t69;

    // 0x1419fba24: xor r9, rsi
    r9 = t70;

    // 0x1419fba31: xor rax, r9
    rax = t71;

    // 0x1419fba3e: mov r13, r12
    r13 = v5227;

    // 0x1419fba41: xor r13, r9
    r13 = t72;

    // 0x1419fba44: imul r13, r9
    r13 = t73;

    // 0x1419fba48: mov rcx, r13
    rcx = v5366;

    // 0x1419fba4b: shr rcx, 0x3c
    rcx = t74;

    // 0x1419fba4f: mov rdx, r13
    rdx = v5366;

    // 0x1419fba52: shr rdx, 0x20
    rdx = t75;

    // 0x1419fba56: shr rdx, cl
    rdx = t76;

    // 0x1419fba59: xor rdx, r13
    rdx = t77;

    // 0x1419fba5c: imul rdx, r9
    rdx = t78;

    // 0x1419fba60: xor rdx, rsi
    rdx = t79;

    // 0x1419fba6d: mov r15, r12
    r15 = v5227;

    // 0x1419fba70: xor r15, r9
    r15 = t80;

    // 0x1419fba73: imul r15, r9
    r15 = t81;

    // 0x1419fba77: mov rcx, r15
    rcx = v5424;

    // 0x1419fba7a: shr rcx, 0x3c
    rcx = t82;

    // 0x1419fba7e: mov r13, r15
    r13 = v5424;

    // 0x1419fba81: shr r13, 0x20
    r13 = t83;

    // 0x1419fba85: shr r13, cl
    r13 = t84;

    // 0x1419fba92: xor rcx, rdx
    rcx = t85;

    // 0x1419fba95: or rcx, rax
    rcx = t86;

    // 0x1419fba98: xor r13, r15
    r13 = t87;

    // 0x1419fba9b: imul r13, r9
    r13 = t88;

    // 0x1419fba9f: xor r13, rsi
    r13 = t89;

    // 0x1419fbaac: xor r9, r13
    r9 = t90;

    // 0x1419fbab3: mov r13, qword ptr [rbp - 0x38]
    r13 = v2984;

    // 0x1419fbabd: lea rdx, [r11 + r10]
    rdx = v5094;

    // 0x1419fbac1: add rdx, rdi
    rdx = t91;

    // 0x1419fbace: sub rdi, rdx
    rdi = t92;

    // 0x1419fbae0: or r9, rcx
    r9 = t93;

    // 0x1419fbae3: sete r8b
    r8 = t94;

    // 0x1419fbaf1: mov r9, r12
    r9 = v5227;

    // 0x1419fbaf4: xor r9, r15
    r9 = t95;

    // 0x1419fbaf7: imul r9, r15
    r9 = t96;

    // 0x1419fbafb: mov rcx, r9
    rcx = v5575;

    // 0x1419fbafe: shr rcx, 0x3c
    rcx = t97;

    // 0x1419fbb02: mov rax, r9
    rax = v5575;

    // 0x1419fbb05: shr rax, 0x20
    rax = t98;

    // 0x1419fbb09: shr rax, cl
    rax = t99;

    // 0x1419fbb16: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3249;

    // 0x1419fbb1a: mov r14, qword ptr [rbp - 0x30]
    r14 = v3770;

    // 0x1419fbb25: xor rax, r9
    rax = t100;

    // 0x1419fbb28: imul rax, r15
    rax = t101;

    // 0x1419fbb2c: xor rax, rsi
    rax = t102;

    // 0x1419fbb33: sub rax, qword ptr [rbp - 0x98]
    rax = t103;

    // 0x1419fbb3a: sub rax, r11
    rax = t104;

    // 0x1419fbb3d: sub rax, r10
    rax = v5665;

    // 0x1419fbb40: sub rax, rdi
    rax = v5673;

    // 0x1419fbb4d: add rsi, rax
    rsi = t105;

    // 0x1419fbb50: add rdx, qword ptr [rbp - 0x80]
    rdx = t106;

    // 0x1419fbb54: add rdx, rdi
    rdx = v5699;

    // 0x1419fbb61: add rcx, rdx
    rcx = t107;

    // 0x1419fbb68: mov r10, r8
    r10 = v5621;

    // 0x1419fbb6f: add rcx, rsi
    rcx = v5717;

    // 0x1419fbb72: mov r11, rcx
    r11 = v5742;

    // 0x1419fbb79: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4173;

    // 0x1419fbb7d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4199;

    // 0x1419fbb84: sub rdi, r8
    rdi = t108;

    // 0x1419fbb87: mov rax, qword ptr [rbp - 0x20]
    rax = v4301;

    // 0x1419fbb8b: imul rax, rdi
    rax = t109;

    // 0x1419fbb8f: add r8, rax
    r8 = t110;

    // 0x1419fbb92: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4668;

    // 0x1419fbb96: or rcx, qword ptr [rbp - 0x78]
    rcx = v4529;

    // 0x1419fbb9a: mov r9, rcx
    r9 = v5791;

    // 0x1419fbba1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2805;

    // 0x1419fbbad: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4279;

    // 0x1419fbbb4: mov rdx, rbx
    rdx = v5830;

    // 0x1419fbbbc: mov r14, rsi
    r14 = v5811;

    // 0x1419fbbc5: mov rsi, rbx
    rsi = v5830;

    // 0x1419fbbcb: mov rcx, r8
    rcx = v5781;

    // 0x1419fbbce: sub rdx, r8
    rdx = t111;

    // 0x1419fbbd1: imul rdx, r9
    rdx = v5871;

    // 0x1419fbbd5: sub rsi, r8
    rsi = t111;

    // 0x1419fbbd8: add rcx, rdx
    rcx = t112;

    // 0x1419fbbdb: mov r9, rcx
    r9 = v5891;

    // 0x1419fbbde: sub rsi, rdx
    rsi = t113;

    // 0x1419fbbe1: add rdx, rax
    rdx = t114;

    // 0x1419fbbe4: sub rdi, rdx
    rdi = t115;

    // 0x1419fbbe7: mov r8, qword ptr [rbp - 0x68]
    r8 = v5160;

    // 0x1419fbbeb: or r8, qword ptr [rbp - 0x70]
    r8 = v5081;

    // 0x1419fbbef: imul rsi, r8
    rsi = v5901;

    // 0x1419fbbf3: add r9, rsi
    r9 = t116;

    // 0x1419fbbf6: mov rax, rdi
    rax = v5917;

    // 0x1419fbbf9: sub rax, rsi
    rax = t117;

    // 0x1419fbbfc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5531;

    // 0x1419fbc00: or rcx, r10
    rcx = v5729;

    // 0x1419fbc07: mov r15, rcx
    r15 = v5958;

    // 0x1419fbc0a: add rax, r9
    rax = v5938;

    // 0x1419fbc0d: mov r9, rax
    r9 = v5971;

    // 0x1419fbc10: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4240;

    // 0x1419fbc17: sub r12, r10
    r12 = t118;

    // 0x1419fbc20: mov al, byte ptr [rbp - 0x50]
    rax = t119;

    // 0x1419fbc23: mov esi, eax
    rsi = t120;

    // 0x1419fbc25: or sil, cl
    rsi = t121;

    // 0x1419fbc28: mov dl, byte ptr [rbp - 0x48]
    rdx = t122;

    // 0x1419fbc2d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4644;

    // 0x1419fbc3b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2807;

    // 0x1419fbc46: mov r11, rdi
    r11 = v6030;

    // 0x1419fbc50: mov al, byte ptr [rbp - 1]
    rax = t123;

    // 0x1419fbc53: or al, dl
    rax = t123;

    // 0x1419fbc55: and al, cl
    rax = t119;

    // 0x1419fbc6f: or rcx, r15
    rcx = v5969;

    // 0x1419fbc7a: add r12, r10
    r12 = v5981;

    // 0x1419fbc88: mov rax, r15
    rax = v5969;

    // 0x1419fbc8b: or rax, r8
    rax = v5927;

    // 0x1419fbc92: or rdi, rax
    rdi = v6166;

    // 0x1419fbc9f: imul r9, rdi
    r9 = v6191;

    // 0x1419fbcb0: imul r10, qword ptr [rbp - 0xd8]
    r10 = v3848;

    // 0x1419fbcbc: mov rdx, rbx
    rdx = v5830;

    // 0x1419fbcbf: mov r9, rbx
    r9 = v5830;

    // 0x1419fbcc2: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4253;

    // 0x1419fbcc9: or r9, rbx
    r9 = v6226;

    // 0x1419fbccc: lea r10, [rdx + rbx]
    r10 = v6226;

    // 0x1419fbcd0: mov r11, r10
    r11 = v6235;

    // 0x1419fbcd3: sub r11, r9
    r11 = t124;

    // 0x1419fbcd6: mov r9, rbx
    r9 = v6226;

    // 0x1419fbce3: and r9, rcx
    r9 = t125;

    // 0x1419fbce6: mov r15, r10
    r15 = v6235;

    // 0x1419fbce9: and r15, rcx
    r15 = t126;

    // 0x1419fbcec: mov r12, rdx
    r12 = v6222;

    // 0x1419fbcf3: mov r14, rbx
    r14 = v6226;

    // 0x1419fbcf6: shr r14, 0x2a
    r14 = t127;

    // 0x1419fbcfd: or eax, r14d
    rax = t128;

    // 0x1419fbd03: adc r12d, r14d
    r12 = t129;

    // 0x1419fbd06: mov r14, r11
    r14 = v6239;

    // 0x1419fbd09: and r14, rcx
    r14 = t130;

    // 0x1419fbd0f: sbb r12d, eax
    r12 = t131;

    // 0x1419fbd12: shl r12, 0x2a
    r12 = t132;

    // 0x1419fbd16: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4201;

    // 0x1419fbd1d: sub r14, rcx
    r14 = t133;

    // 0x1419fbd20: add r14, r12
    r14 = t134;

    // 0x1419fbd23: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5791;

    // 0x1419fbd27: imul r14, rsi
    r14 = v6355;

    // 0x1419fbd35: mov r9, rbx
    r9 = v6226;

    // 0x1419fbd38: and r9, rax
    r9 = t135;

    // 0x1419fbd3b: and r10, rax
    r10 = t136;

    // 0x1419fbd3e: mov r15, rbx
    r15 = v6226;

    // 0x1419fbd41: shr r15, 0x27
    r15 = t137;

    // 0x1419fbd4c: or r12d, r15d
    r12 = t138;

    // 0x1419fbd52: adc edx, r15d
    rdx = t139;

    // 0x1419fbd55: and r11, rax
    r11 = t140;

    // 0x1419fbd5b: sbb edx, r12d
    rdx = t141;

    // 0x1419fbd5e: shl rdx, 0x27
    rdx = t142;

    // 0x1419fbd62: or rdx, r11
    rdx = t143;

    // 0x1419fbd65: mov rax, rdx
    rax = v6461;

    // 0x1419fbd68: mov r15, rdx
    r15 = v6461;

    // 0x1419fbd6b: sub rax, rcx
    rax = t144;

    // 0x1419fbd6e: sub rax, r14
    rax = t145;

    // 0x1419fbd71: imul rax, r8
    rax = v6480;

    // 0x1419fbd75: add rax, r14
    rax = t146;

    // 0x1419fbd78: add rcx, rax
    rcx = t147;

    // 0x1419fbd7b: mov r9, rcx
    r9 = v6500;

    // 0x1419fbd7e: neg rax
    rax = t148;

    // 0x1419fbd81: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5969;

    // 0x1419fbd89: add rax, r9
    rax = v6508;

    // 0x1419fbd8c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2807;

    // 0x1419fbda1: mov r10, qword ptr [rbp - 0x118]
    r10 = v3235;

    // 0x1419fbdac: mov r8, rax
    r8 = v6549;

    // 0x1419fbdaf: mov r9, qword ptr [rbp - 0x110]
    r9 = v3660;

    // 0x1419fbdb9: imul r8, rsi
    r8 = v6557;

    // 0x1419fbdcb: add r10, r9
    r10 = v6577;

    // 0x1419fbddf: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4214;

    // 0x1419fbde6: imul rsi, r12
    rsi = t149;

    // 0x1419fbdea: mov r8, rsi
    r8 = v6620;

    // 0x1419fbdf0: lea r9, [rsi + rax]
    r9 = v6620;

    // 0x1419fbdf4: mov r10, r9
    r10 = v6633;

    // 0x1419fbdf7: sub r9, r8
    r9 = v6633;

    // 0x1419fbdfa: mov r8, rsi
    r8 = v6620;

    // 0x1419fbe07: and r8, r14
    r8 = t150;

    // 0x1419fbe0a: and r10, r14
    r10 = t151;

    // 0x1419fbe11: shr rsi, 0x2a
    rsi = t152;

    // 0x1419fbe15: mov r11d, esi
    r11 = t153;

    // 0x1419fbe1e: adc esi, eax
    rsi = t154;

    // 0x1419fbe20: and r9, r14
    r9 = t155;

    // 0x1419fbe26: sbb esi, r11d
    rsi = t154;

    // 0x1419fbe29: shl rsi, 0x2a
    rsi = t156;

    // 0x1419fbe2d: or rsi, r9
    rsi = t157;

    // 0x1419fbe30: mov rax, r12
    rax = v6618;

    // 0x1419fbe33: sub rax, rsi
    rax = t158;

    // 0x1419fbe36: imul rax, rdi
    rax = v6743;

    // 0x1419fbe3a: add rax, rsi
    rax = t159;

    // 0x1419fbe3d: mov r12, rdx
    r12 = v6532;

    // 0x1419fbe51: imul rax, rdi
    rax = v6776;

    // 0x1419fbe62: imul rsi, qword ptr [rbp - 0xf8]
    rsi = v4227;

    // 0x1419fbe71: sub rbx, r15
    rbx = t160;

    // 0x1419fbe74: mov r11, rcx
    r11 = v6518;

    // 0x1419fbe77: or r13, rcx
    r13 = v6518;

    // 0x1419fbe7e: add r13, r15
    r13 = v6470;

    // 0x1419fbe88: mov rax, qword ptr [rbp - 0x100]
    rax = v4266;

    // 0x1419fbe8f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4294;

    // 0x1419fbe96: sub rax, rcx
    rax = v6847;

    // 0x1419fbe9e: add rax, rcx
    rax = v6849;

    // 0x1419fbeb6: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4048;

    // 0x1419fbebd: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4160;

    // 0x1419fbec1: add rcx, rsi
    rcx = t161;

    // 0x1419fbec4: sub rax, rcx
    rax = t162;

    // 0x1419fbec7: mov rdx, rcx
    rdx = v6895;

    // 0x1419fbed4: add rcx, rax
    rcx = t163;

    // 0x1419fbee1: add rax, rdx
    rax = t164;

    // 0x1419fbee8: add rax, rcx
    rax = v6925;

    // 0x1419fbefd: add rax, qword ptr [rbp - 0x40]
    rax = t165;

    // 0x1419fbf06: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x1419fbf1d: add rcx, rax
    rcx = v6982;

    // 0x1419fbf32: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4301;

    // 0x1419fbf36: imul rax, rcx
    rax = t166;

    // 0x1419fbf44: imul rsi, rcx
    rsi = t167;

    // 0x1419fbf52: add rcx, rsi
    rcx = t168;

    // 0x1419fbf55: imul rcx, qword ptr [rbp - 0x78]
    rcx = v7025;

    // 0x1419fbf5a: sub rsi, rcx
    rsi = t169;

    // 0x1419fbf67: lea rdi, [rsi + rdx]
    rdi = t170;

    // 0x1419fbf70: sub rsi, rdi
    rsi = v7037;

    // 0x1419fbf7d: add r8, rsi
    r8 = t171;

    // 0x1419fbf80: imul r8, qword ptr [rbp - 0x70]
    r8 = v7063;

    // 0x1419fbf85: sub rsi, r8
    rsi = t172;

    // 0x1419fbf88: add rdx, rsi
    rdx = t173;

    // 0x1419fbf90: sub rsi, rdx
    rsi = v7075;

    // 0x1419fbf9d: add r9, rsi
    r9 = t174;

    // 0x1419fbfa4: add rax, r10
    rax = t175;

    // 0x1419fbfa7: add rax, rcx
    rax = t176;

    // 0x1419fbfaa: add rax, rdi
    rax = v7125;

    // 0x1419fbfad: add rax, r8
    rax = t177;

    // 0x1419fbfb0: add rax, rdx
    rax = v7141;

    // 0x1419fbfb3: add rax, r9
    rax = v7149;

    // 0x1419fbfc0: add rcx, rax
    rcx = t178;

    // 0x1419fbfc3: add rcx, qword ptr [rbp - 0x38]
    rcx = t179;

    // 0x1419fbfce: pop rbp
    rbp = v2057;

    // 0x14043420f: mov rsp, r12
    rsp = v6763;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5979;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6136;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6207;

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
    r9 = v6524;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6597;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6755;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6792;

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
    rdi = v6828;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6863;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7215;

    // 0x14014ff7b: mov rax, rcx
    rax = v7209;

    // 0x14014ff88: mov r10, rsi
    r10 = v7343;

    // 0x14014ff8b: imul r10, r8
    r10 = t180;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7351;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t181;

    // 0x14014ff96: mov rcx, r10
    rcx = v7351;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t182;

    // 0x14014ff9d: shr rbx, cl
    rbx = t183;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7265;

    // 0x14014ffa3: xor rbx, r10
    rbx = t184;

    // 0x14014ffa6: imul rbx, r8
    rbx = t185;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t186;

    // 0x14014ffad: shl rax, 0x30
    rax = t187;

    // 0x14014ffb1: or rax, r9
    rax = t188;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t189;

    // 0x14014ffc9: neg rcx
    rcx = t190;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t191;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t192;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t193;

    // 0x14014fff8: imul rdx, rbx
    rdx = t194;

    // 0x140150003: sub r9, rdx
    r9 = t195;

    // 0x140150006: mov rdx, rax
    rdx = v7407;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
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
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403b2141: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eb81a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eb81ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419fb1aa: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419fb1bd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1419fb1d9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x88e97d65e3c51bfb;

    // 0x1419fb1ec: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x88e97d65e3c51bfc;

    // 0x1419fb22d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2a85a93aba72a641;

    // 0x1419fb241: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2a85a93aba72a642;

    // 0x1419fb27c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe7b9a3bf52e04952;

    // 0x1419fb2a7: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x1419fb2d2: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2918;

    // 0x1419fb2f3: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xc9;
    *(uint8_t*)0x7fff001fedde = 0xed;
    *(uint8_t*)0x7fff001feddd = 0xd9;
    *(uint8_t*)0x7fff001feddc = 0xc4;
    *(uint8_t*)0x7fff001feddb = 0x2b;
    *(uint8_t*)0x7fff001fedda = 0x48;
    *(uint8_t*)0x7fff001fedd9 = 0x7f;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1419fb32b: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1419fb364: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3249;

    // 0x1419fb376: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3235;

    // 0x1419fb402: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2984;

    // 0x1419fb415: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3485;

    // 0x1419fb447: cmp rbx, r11
    *(bytes<0>*)<sym> = v3319;

    // 0x1419fb44e: cmp rdx, r11
    *(bytes<0>*)<sym> = v3525;

    // 0x1419fb46c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fb475: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fb4b1: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xb4;
    *(uint8_t*)0x7fff001fed26 = 0x73;
    *(uint8_t*)0x7fff001fed25 = 0xee;
    *(uint8_t*)0x7fff001fed24 = 0x7a;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xba;
    *(uint64_t*)0x7fff001fed20 = v3660;

    // 0x1419fb4ee: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3770;

    // 0x1419fb5a7: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t280;
    *(uint8_t*)0x7fff001fed5e = t281;
    *(uint8_t*)0x7fff001fed5d = t282;
    *(uint8_t*)0x7fff001fed5c = t283;
    *(uint8_t*)0x7fff001fed5b = t284;
    *(uint8_t*)0x7fff001fed5a = t285;
    *(uint8_t*)0x7fff001fed59 = t286;
    *(uint64_t*)0x7fff001fed58 = v3848;

    // 0x1419fb5e0: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t287;
    *(uint8_t*)0x7fff001fed2e = t288;
    *(uint8_t*)0x7fff001fed2d = t289;
    *(uint8_t*)0x7fff001fed2c = t290;
    *(uint8_t*)0x7fff001fed2b = t291;
    *(uint8_t*)0x7fff001fed2a = t292;
    *(uint8_t*)0x7fff001fed29 = t293;
    *(uint64_t*)0x7fff001fed28 = v4048;

    // 0x1419fb637: cmp r11, rax
    *(bytes<0>*)<sym> = t294;

    // 0x1419fb63d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x67;
    *(uint8_t*)0x7fff001fedb6 = 0xc9;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0xbb;
    *(uint8_t*)0x7fff001fedb3 = 0x95;
    *(uint8_t*)0x7fff001fedb2 = 0x9f;
    *(uint8_t*)0x7fff001fedb1 = 0xc8;
    *(uint64_t*)0x7fff001fedb0 = v4160;

    // 0x1419fb645: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t295;
    *(uint8_t*)0x7fff001fee0e = t296;
    *(uint8_t*)0x7fff001fee0d = t297;
    *(uint8_t*)0x7fff001fee0c = t298;
    *(uint8_t*)0x7fff001fee0b = t299;
    *(uint8_t*)0x7fff001fee0a = t300;
    *(uint8_t*)0x7fff001fee09 = t301;
    *(uint64_t*)0x7fff001fee08 = v4173;

    // 0x1419fb64d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t302;
    *(uint8_t*)0x7fff001fed8e = t303;
    *(uint8_t*)0x7fff001fed8d = t304;
    *(uint8_t*)0x7fff001fed8c = t305;
    *(uint8_t*)0x7fff001fed8b = t306;
    *(uint8_t*)0x7fff001fed8a = t307;
    *(uint8_t*)0x7fff001fed89 = t308;
    *(uint64_t*)0x7fff001fed88 = v4186;

    // 0x1419fb65f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t309;
    *(uint8_t*)0x7fff001fed4e = t310;
    *(uint8_t*)0x7fff001fed4d = t311;
    *(uint8_t*)0x7fff001fed4c = t312;
    *(uint8_t*)0x7fff001fed4b = t313;
    *(uint8_t*)0x7fff001fed4a = t314;
    *(uint8_t*)0x7fff001fed49 = t315;
    *(uint64_t*)0x7fff001fed48 = v4201;

    // 0x1419fb66d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t316;
    *(uint8_t*)0x7fff001fed46 = t317;
    *(uint8_t*)0x7fff001fed45 = t318;
    *(uint8_t*)0x7fff001fed44 = t319;
    *(uint8_t*)0x7fff001fed43 = t320;
    *(uint8_t*)0x7fff001fed42 = t321;
    *(uint8_t*)0x7fff001fed41 = t322;
    *(uint64_t*)0x7fff001fed40 = v4214;

    // 0x1419fb67b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t323;
    *(uint8_t*)0x7fff001fed3e = t324;
    *(uint8_t*)0x7fff001fed3d = t325;
    *(uint8_t*)0x7fff001fed3c = t326;
    *(uint8_t*)0x7fff001fed3b = t327;
    *(uint8_t*)0x7fff001fed3a = t328;
    *(uint8_t*)0x7fff001fed39 = t329;
    *(uint64_t*)0x7fff001fed38 = v4227;

    // 0x1419fb689: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t330;
    *(uint8_t*)0x7fff001fed6e = t331;
    *(uint8_t*)0x7fff001fed6d = t332;
    *(uint8_t*)0x7fff001fed6c = t333;
    *(uint8_t*)0x7fff001fed6b = t334;
    *(uint8_t*)0x7fff001fed6a = t335;
    *(uint8_t*)0x7fff001fed69 = t336;
    *(uint64_t*)0x7fff001fed68 = v4240;

    // 0x1419fb697: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t337;
    *(uint8_t*)0x7fff001fed66 = t338;
    *(uint8_t*)0x7fff001fed65 = t339;
    *(uint8_t*)0x7fff001fed64 = t340;
    *(uint8_t*)0x7fff001fed63 = t341;
    *(uint8_t*)0x7fff001fed62 = t342;
    *(uint8_t*)0x7fff001fed61 = t343;
    *(uint64_t*)0x7fff001fed60 = v4253;

    // 0x1419fb6a5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t344;
    *(uint8_t*)0x7fff001fed36 = t345;
    *(uint8_t*)0x7fff001fed35 = t346;
    *(uint8_t*)0x7fff001fed34 = t347;
    *(uint8_t*)0x7fff001fed33 = t348;
    *(uint8_t*)0x7fff001fed32 = t349;
    *(uint8_t*)0x7fff001fed31 = t350;
    *(uint64_t*)0x7fff001fed30 = v4266;

    // 0x1419fb6b0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4279;

    // 0x1419fb6c7: and eax, r9d
    *(bytes<0>*)<sym> = t351;

    // 0x1419fb6cd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t352;
    *(uint8_t*)0x7fff001fee16 = t353;
    *(uint8_t*)0x7fff001fee15 = t354;
    *(uint8_t*)0x7fff001fee14 = t355;
    *(uint8_t*)0x7fff001fee13 = t356;
    *(uint8_t*)0x7fff001fee12 = t357;
    *(uint8_t*)0x7fff001fee11 = t358;
    *(uint64_t*)0x7fff001fee10 = v4301;

    // 0x1419fb78f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4529;

    // 0x1419fb79a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x39;
    *(uint8_t*)0x7fff001fed7e = 0xdd;
    *(uint8_t*)0x7fff001fed7d = 0xbf;
    *(uint8_t*)0x7fff001fed7c = 0xdf;
    *(uint8_t*)0x7fff001fed7b = 0xde;
    *(uint8_t*)0x7fff001fed7a = 0xb7;
    *(uint8_t*)0x7fff001fed79 = 0xb3;
    *(uint64_t*)0x7fff001fed78 = v4546;

    // 0x1419fb7b1: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4294;

    // 0x1419fb7ea: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc8;
    *(uint8_t*)0x7fff001fed86 = 0x1b;
    *(uint8_t*)0x7fff001fed85 = 0xe8;
    *(uint8_t*)0x7fff001fed84 = 0x15;
    *(uint8_t*)0x7fff001fed83 = 0x9c;
    *(uint8_t*)0x7fff001fed82 = 0x68;
    *(uint8_t*)0x7fff001fed81 = 0xe9;
    *(uint64_t*)0x7fff001fed80 = v4644;

    // 0x1419fb801: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4668;

    // 0x1419fb905: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4199;

    // 0x1419fb95b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5081;

    // 0x1419fb96e: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1419fb99a: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5160;

    // 0x1419fb9ae: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t359;
    *(uint8_t*)0x7fff001fed9e = t360;
    *(uint8_t*)0x7fff001fed9d = t361;
    *(uint8_t*)0x7fff001fed9c = t362;
    *(uint8_t*)0x7fff001fed9b = t363;
    *(uint8_t*)0x7fff001fed9a = t364;
    *(uint8_t*)0x7fff001fed99 = t365;
    *(uint64_t*)0x7fff001fed98 = v4784;

    // 0x1419fbad5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5531;

    // 0x1419fbb1e: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5608;

    // 0x1419fbb2f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v5639;

    // 0x1419fbb6b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5621;

    // 0x1419fbb75: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t373;
    *(uint8_t*)0x7fff001fedfe = t374;
    *(uint8_t*)0x7fff001fedfd = t375;
    *(uint8_t*)0x7fff001fedfc = t376;
    *(uint8_t*)0x7fff001fedfb = t377;
    *(uint8_t*)0x7fff001fedfa = t378;
    *(uint8_t*)0x7fff001fedf9 = t379;
    *(uint64_t*)0x7fff001fedf8 = v5742;

    // 0x1419fbb9d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5791;

    // 0x1419fbc23: mov esi, eax
    *(bytes<0>*)<sym> = t380;

    // 0x1419fbc3f: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = t381;
    *(uint8_t*)0x7fff001fee46 = t382;
    *(uint8_t*)0x7fff001fee45 = t383;
    *(uint8_t*)0x7fff001fee44 = t384;
    *(uint8_t*)0x7fff001fee43 = t385;
    *(uint8_t*)0x7fff001fee42 = t386;
    *(uint8_t*)0x7fff001fee41 = t387;
    *(uint64_t*)0x7fff001fee40 = v5750;

    // 0x1419fbc42: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v5979;

    // 0x1419fbc6b: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5969;

    // 0x1419fbc72: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6114;

    // 0x1419fbc7d: mov qword ptr [r11 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v6136;

    // 0x1419fbc8e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6166;

    // 0x1419fbcb8: mov qword ptr [r11 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t402;
    *(uint8_t*)0x7fff001fee96 = t403;
    *(uint8_t*)0x7fff001fee95 = t404;
    *(uint8_t*)0x7fff001fee94 = t405;
    *(uint8_t*)0x7fff001fee93 = t406;
    *(uint8_t*)0x7fff001fee92 = t407;
    *(uint8_t*)0x7fff001fee91 = t408;
    *(uint64_t*)0x7fff001fee90 = v6207;

    // 0x1419fbcfd: or eax, r14d
    *(bytes<0>*)<sym> = t409;

    // 0x1419fbd00: cmp r15, r9
    *(bytes<0>*)<sym> = t410;

    // 0x1419fbd03: adc r12d, r14d
    *(bytes<0>*)<sym> = t411;

    // 0x1419fbd0c: cmp r15, r14
    *(bytes<0>*)<sym> = t412;

    // 0x1419fbd0f: sbb r12d, eax
    *(bytes<0>*)<sym> = t413;

    // 0x1419fbd4c: or r12d, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x1419fbd4f: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fbd52: adc edx, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x1419fbd58: cmp r10, r11
    *(bytes<0>*)<sym> = t415;

    // 0x1419fbd5b: sbb edx, r12d
    *(bytes<0>*)<sym> = t416;

    // 0x1419fbd90: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t417;
    *(uint8_t*)0x7fff001fef2e = t418;
    *(uint8_t*)0x7fff001fef2d = t419;
    *(uint8_t*)0x7fff001fef2c = t420;
    *(uint8_t*)0x7fff001fef2b = t421;
    *(uint8_t*)0x7fff001fef2a = t422;
    *(uint8_t*)0x7fff001fef29 = t423;
    *(uint64_t*)0x7fff001fef28 = v6524;

    // 0x1419fbdce: mov qword ptr [rdx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6597;

    // 0x1419fbe15: mov r11d, esi
    *(bytes<0>*)<sym> = t424;

    // 0x1419fbe1b: cmp r10, r8
    *(bytes<0>*)<sym> = t425;

    // 0x1419fbe1e: adc esi, eax
    *(bytes<0>*)<sym> = t426;

    // 0x1419fbe23: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fbe40: mov qword ptr [rdx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t427;
    *(uint8_t*)0x7fff001fef3e = t428;
    *(uint8_t*)0x7fff001fef3d = t429;
    *(uint8_t*)0x7fff001fef3c = t430;
    *(uint8_t*)0x7fff001fef3b = t431;
    *(uint8_t*)0x7fff001fef3a = t432;
    *(uint8_t*)0x7fff001fef39 = t433;
    *(uint64_t*)0x7fff001fef38 = v6755;

    // 0x1419fbe6a: mov qword ptr [rdx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t434;
    *(uint8_t*)0x7fff001fef46 = t435;
    *(uint8_t*)0x7fff001fef45 = t436;
    *(uint8_t*)0x7fff001fef44 = t437;
    *(uint8_t*)0x7fff001fef43 = t438;
    *(uint8_t*)0x7fff001fef42 = t439;
    *(uint8_t*)0x7fff001fef41 = t440;
    *(uint64_t*)0x7fff001fef40 = v6792;

    // 0x1419fbe81: mov qword ptr [rdx + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t441;
    *(uint8_t*)0x7fff001fef9e = t442;
    *(uint8_t*)0x7fff001fef9d = t443;
    *(uint8_t*)0x7fff001fef9c = t444;
    *(uint8_t*)0x7fff001fef9b = t445;
    *(uint8_t*)0x7fff001fef9a = t446;
    *(uint8_t*)0x7fff001fef99 = t447;
    *(uint64_t*)0x7fff001fef98 = v6828;

    // 0x1419fbea1: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6863;

    // 0x1419fbeeb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t448;
    *(uint8_t*)0x7fff001fefde = t449;
    *(uint8_t*)0x7fff001fefdd = t450;
    *(uint8_t*)0x7fff001fefdc = t451;
    *(uint8_t*)0x7fff001fefdb = t452;
    *(uint8_t*)0x7fff001fefda = t453;
    *(uint8_t*)0x7fff001fefd9 = t454;
    *(uint64_t*)0x7fff001fefd8 = v6937;

    // 0x1419fbf20: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6990;

    // 0x140434212: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x140434217;

    // 0x14043421f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x140434223;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t455;
    *(uint8_t*)0x7fff001feff6 = t456;
    *(uint8_t*)0x7fff001feff5 = t457;
    *(uint8_t*)0x7fff001feff4 = t458;
    *(uint8_t*)0x7fff001feff3 = t459;
    *(uint8_t*)0x7fff001feff2 = t460;
    *(uint8_t*)0x7fff001feff1 = t461;
    *(uint64_t*)0x7fff001feff0 = v7221;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t462;
    *(uint8_t*)0x7fff001fefee = t463;
    *(uint8_t*)0x7fff001fefed = t464;
    *(uint8_t*)0x7fff001fefec = t465;
    *(uint8_t*)0x7fff001fefeb = t466;
    *(uint8_t*)0x7fff001fefea = t467;
    *(uint8_t*)0x7fff001fefe9 = t468;
    *(uint64_t*)0x7fff001fefe8 = v7229;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t469;
    *(uint8_t*)0x7fff001fefe6 = t470;
    *(uint8_t*)0x7fff001fefe5 = t471;
    *(uint8_t*)0x7fff001fefe4 = t472;
    *(uint8_t*)0x7fff001fefe3 = t473;
    *(uint8_t*)0x7fff001fefe2 = t474;
    *(uint8_t*)0x7fff001fefe1 = t475;
    *(uint64_t*)0x7fff001fefe0 = v7261;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t476;
    *(uint8_t*)0x7fff001fefde = t477;
    *(uint8_t*)0x7fff001fefdd = t478;
    *(uint8_t*)0x7fff001fefdc = t479;
    *(uint8_t*)0x7fff001fefdb = t480;
    *(uint8_t*)0x7fff001fefda = t481;
    *(uint8_t*)0x7fff001fefd9 = t482;
    *(uint64_t*)0x7fff001fefd8 = v7259;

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
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;
```
