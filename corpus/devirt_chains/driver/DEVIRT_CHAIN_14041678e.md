# Devirtualized pseudocode — chain driver_14041678e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041678e` |
| seed | `0x5acdebf799bf6f9a` |
| insns_emulated | `1108` |
| expected_insns | `964` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 973 |
| raw mem_writes | 1435 |
| stmts after lifting | 2408 |
| constant-only writes before fold | 1450 |
| constant-only writes after fold  | 1450 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 827 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x1)
    t2 = (v3070 - v3319)
    t3 = (v3321 + v3312)
    t4 = (v3377 + v3329)
    t5 = (v3641 + v3319)
    t6 = (v3709 - v3641)
    t7 = zext<?>(v3727)
    t8 = concat(extract<63:8>(v3728), 0x1)
    t9 = zext<?>(v3944)
   t10 = zext<?>(v3947)
   t11 = (v3955 >> 0x1a)
   t12 = concat(0x0, ((v3973 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3981)
   t14 = (v3990 << 0x1a)
   t15 = (v3948 | v3992)
   t16 = (v3066 >> 0x34)
   t17 = concat(0x0, ((v4025 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4029)
   t19 = zext<?>(v4037)
   t20 = (v4046 & v3999)
   t21 = (v4038 << 0x34)
   t22 = (v4048 | v4055)
   t23 = (v4089 - v4062)
   t24 = (v4114 * v3000)
   t25 = zext<?>(v4124)
   t26 = zext<?>(v4132)
   t27 = zext<?>(v4137)
   t28 = zext<?>(v4146)
   t29 = zext<?>(v4157)
   t30 = zext<?>(v4162)
   t31 = zext<?>(v4170)
   t32 = zext<?>(v4178)
   t33 = zext<?>(v4193)
   t34 = zext<?>(v4196)
   t35 = zext<?>(v4204)
   t36 = concat(extract<63:16>(v4205), (extract<15:0>(v4204) + zext<?>(v4214)))
   t37 = concat(extract<63:16>(v4197), (extract<15:0>(v4196) + zext<?>(v4230)))
   t38 = zext<?>(v4244)
   t39 = zext<?>(v4253)
   t40 = zext<?>(v4261)
   t41 = (v4271 ^ v4269)
   t42 = (v4273 * v4269)
   t43 = (v4284 >> 0x3c)
   t44 = (v4293 >> 0x20)
   t45 = (v4295 >> (zext<64>(extract<7:0>(v4286)) & 0x3f))
   t46 = (v4311 ^ v4309)
   t47 = (v4313 * v4309)
   t48 = (v4324 >> 0x3c)
   t49 = (v4333 >> 0x20)
   t50 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t51 = (v4302 ^ v4280)
   t52 = (v4349 * v4269)
   t53 = (v4342 ^ v4320)
   t54 = (v4360 * v4309)
   t55 = (v4367 ^ v4356)
   t56 = (v4378 + v4371)
   t57 = (v4390 ^ v4388)
   t58 = (v4392 * v4388)
   t59 = (v4403 >> 0x3c)
   t60 = (v4412 >> 0x20)
   t61 = (v4414 >> (zext<64>(extract<7:0>(v4405)) & 0x3f))
   t62 = (v4421 ^ v4399)
   t63 = (v4428 * v4388)
   t64 = (v4435 ^ v4356)
   t65 = (v4446 ^ v4439)
   t66 = (v4457 ^ v4455)
   t67 = (v4459 * v4455)
   t68 = (v4470 >> 0x3c)
   t69 = (v4479 >> 0x20)
   t70 = (v4481 >> (zext<64>(extract<7:0>(v4472)) & 0x3f))
   t71 = (v4488 ^ v4466)
   t72 = (v4495 * v4455)
   t73 = (v4502 ^ v4356)
   t74 = (v4513 ^ v4506)
   t75 = (v4515 | v4448)
   t76 = concat(0x0, ((v4534 == 1) ? 0x1 : 0x0))
   t77 = (v3025 ^ v4538)
   t78 = (v4540 * v4538)
   t79 = (v4551 >> 0x3c)
   t80 = (v4560 >> 0x20)
   t81 = (v4562 >> (zext<64>(extract<7:0>(v4553)) & 0x3f))
   t82 = (v4569 ^ v4547)
   t83 = (v4576 * v4538)
   t84 = (v4583 ^ v4356)
   t85 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4608)
   t87 = (v4380 * v4616)
   t88 = (v4851 - v4814)
   t89 = (v5024 - v5031)
   t90 = (v5047 + v5039)
   t91 = (v5065 ^ v5061)
   t92 = (v5067 * v5061)
   t93 = (v5078 >> 0x3c)
   t94 = (v5087 >> 0x20)
   t95 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
   t96 = (v5096 ^ v5074)
   t97 = (v5111 * v5061)
   t98 = (v5124 ^ v5122)
   t99 = (v5126 * v5122)
  t100 = (v5137 >> 0x3c)
  t101 = (v5146 >> 0x20)
  t102 = (v5148 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
  t103 = (v5155 ^ v5133)
  t104 = (v5162 * v5122)
  t105 = (v5184 - v5103)
  t106 = (v5118 ^ v5169)
  t107 = (v5218 ^ v5211)
  t108 = concat(0x0, ((v5232 == 0) ? 0x1 : 0x0))
  t109 = (v5249 ^ v5247)
  t110 = (v5253 * v5247)
  t111 = (v5264 >> 0x3c)
  t112 = (v5273 >> 0x20)
  t113 = (v5275 >> (zext<64>(extract<7:0>(v5266)) & 0x3f))
  t114 = (v5282 ^ v5260)
  t115 = (v5289 * v5247)
  t116 = (v5296 ^ v5169)
  t117 = (v5307 ^ v5300)
  t118 = concat(0x0, ((v5321 == 0) ? 0x1 : 0x0))
  t119 = (v5338 ^ v5336)
  t120 = (v5353 * v5336)
  t121 = (v5364 >> 0x3c)
  t122 = (v5373 >> 0x20)
  t123 = (v5375 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
  t124 = (v5382 ^ v5360)
  t125 = (v5400 * v5336)
  t126 = (v5407 ^ v5169)
  t127 = (v5418 ^ v5411)
  t128 = concat(0x0, ((v5432 == 0) ? 0x1 : 0x0))
  t129 = (v5316 | v5227)
  t130 = (v5447 | v5427)
  t131 = concat(0x0, ((v5466 == 1) ? 0x1 : 0x0))
  t132 = (v5472 ^ v5470)
  t133 = (v5474 * v5470)
  t134 = (v5485 >> 0x3c)
  t135 = (v5494 >> 0x20)
  t136 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
  t137 = (v5503 ^ v5481)
  t138 = (v5530 * v5470)
  t139 = (v5537 ^ v5169)
  t140 = (v5559 - v5103)
  t141 = (v5621 + v5571)
  t142 = (v5805 - v5797)
  t143 = (v5987 - v5103)
  t144 = (v6074 + v6066)
  t145 = (v5797 + v2910)
  t146 = (v6100 + v6092)
  t147 = (v6167 * v6169)
  t148 = (v6169 - v6159)
  t149 = (v6175 + v6183)
  t150 = (v6193 * v6195)
  t151 = (v6201 + v6197)
  t152 = (v6246 * v6185)
  t153 = (v6171 - v6159)
  t154 = (v6257 - v6253)
  t155 = (v6265 + v6183)
  t156 = (v6150 + v6253)
  t157 = (v6283 - v6290)
  t158 = (v6320 + v6312)
  t159 = (v6185 - v6253)
  t160 = (v6253 + v6159)
  t161 = (v6382 + v6374)
  t162 = (v6430 * v6432)
  t163 = (v6438 * v6432)
  t164 = (v6237 * v6446)
  t165 = (v6434 - v6471)
  t166 = (v6440 - v6498)
  t167 = (v6533 + v5541)
  t168 = (v6578 + v6570)
  t169 = (v6603 - v3027)
  t170 = (v6465 * v6605)
  t171 = (v6860 + v6852)
  t172 = (v6893 + v6885)
  t173 = (v6931 - v6929)
  t174 = (v6933 - v6941)
  t175 = (v6963 - v6955)
  t176 = (v6955 + v6929)
  t177 = -(v6955)
  t178 = (v7030 | v5234)
  t179 = (v7069 + v7061)
  t180 = (v7096 + v7104)
  t181 = (v7122 - v7114)
  t182 = -(v7114)
  t183 = (v7184 | v3662)
  t184 = (v7186 | v7193)
  t185 = (v7209 * v7207)
  t186 = (v7215 + v7211)
  t187 = (v7217 * v3027)
  t188 = (v7536 * v4609)
  t189 = (v7538 + v3053)
  t190 = (v7598 + v7590)
  t191 = (v7600 + v6127)
  t192 = (v7700 * v7915)
  t193 = (v7921 >> 0x20)
  t194 = (v7930 >> 0x3c)
  t195 = (v7923 >> (zext<64>(extract<7:0>(v7932)) & 0x3f))
  t196 = (v7939 ^ v7917)
  t197 = (v7948 * v7915)
  t198 = (v7955 ^ v7911)
  t199 = (v7966 * v7959)
  t200 = (v7972 ^ v7968)
  t201 = concat(extract<63:8>(v7974), 0x0)
  t202 = concat(extract<63:8>(v7974), 0x8)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v2958)
  t288 = extract<55:48>(v2958)
  t289 = extract<47:40>(v2958)
  t290 = extract<39:32>(v2958)
  t291 = extract<31:24>(v2958)
  t292 = extract<23:16>(v2958)
  t293 = extract<15:8>(v2958)
  t294 = extract<63:56>(v3000)
  t295 = extract<55:48>(v3000)
  t296 = extract<47:40>(v3000)
  t297 = extract<39:32>(v3000)
  t298 = extract<31:24>(v3000)
  t299 = extract<23:16>(v3000)
  t300 = extract<15:8>(v3000)
  t301 = extract<63:56>(v3027)
  t302 = extract<55:48>(v3027)
  t303 = extract<47:40>(v3027)
  t304 = extract<39:32>(v3027)
  t305 = extract<31:24>(v3027)
  t306 = extract<23:16>(v3027)
  t307 = extract<15:8>(v3027)
  t308 = extract<63:56>(v3098)
  t309 = extract<55:48>(v3098)
  t310 = extract<47:40>(v3098)
  t311 = extract<39:32>(v3098)
  t312 = extract<31:24>(v3098)
  t313 = extract<23:16>(v3098)
  t314 = extract<15:8>(v3098)
  t315 = extract<31:0>(v2815)
  t316 = extract<31:0>((0x1c + v3066))
  t317 = (v3944 & 0x3ffffff)
  t318 = (v3947 - 0x1c)
  t319 = (extract<31:0>(v3957) + extract<31:0>(v3979))
  t320 = (v3981 & 0x3ffffff)
  t321 = (extract<31:0>(v4027) & extract<31:0>(v3979))
  t322 = (v4029 + extract<31:0>(v4006))
  t323 = extract<63:56>(v4062)
  t324 = extract<55:48>(v4062)
  t325 = extract<47:40>(v4062)
  t326 = extract<39:32>(v4062)
  t327 = extract<31:24>(v4062)
  t328 = extract<23:16>(v4062)
  t329 = extract<15:8>(v4062)
  t330 = extract<63:56>(v4099)
  t331 = extract<55:48>(v4099)
  t332 = extract<47:40>(v4099)
  t333 = extract<39:32>(v4099)
  t334 = extract<31:24>(v4099)
  t335 = extract<23:16>(v4099)
  t336 = extract<15:8>(v4099)
  t337 = (0x4 & extract<31:0>(v4116))
  t338 = extract<31:0>((v4120 + v4116))
  t339 = (v4132 - v4124)
  t340 = (v4137 - v4124)
  t341 = extract<31:0>(v4116)
  t342 = (v4157 & 0x1ffff)
  t343 = (v4132 & 0x1ffff)
  t344 = (v4146 & 0x1ffff)
  t345 = extract<31:0>(v4160)
  t346 = (v4193 >> 0x11)
  t347 = (v4124 >> 0x10)
  t348 = (v4170 - v4178)
  t349 = (v4170 - v4162)
  t350 = (extract<31:0>(v4236) - extract<31:0>(v4220))
  t351 = (v4244 << 0x11)
  t352 = (v4253 | v4178)
  t353 = (v4587 - v4594)
  t354 = (extract<31:0>(v4606) & extract<31:0>(v4536))
  t355 = extract<63:56>(v4609)
  t356 = extract<55:48>(v4609)
  t357 = extract<47:40>(v4609)
  t358 = extract<39:32>(v4609)
  t359 = extract<31:24>(v4608)
  t360 = extract<23:16>(v4608)
  t361 = extract<15:8>(v4608)
  t362 = extract<63:56>(v5251)
  t363 = extract<55:48>(v5251)
  t364 = extract<47:40>(v5251)
  t365 = extract<39:32>(v5251)
  t366 = extract<31:24>(v5251)
  t367 = extract<23:16>(v5251)
  t368 = extract<15:8>(v5251)
  t369 = extract<31:24>(v4261)
  t370 = extract<23:16>(v4261)
  t371 = extract<15:8>(v4261)
  t372 = extract<7:0>(v4261)
  t373 = extract<63:56>(v5541)
  t374 = extract<55:48>(v5541)
  t375 = extract<47:40>(v5541)
  t376 = extract<39:32>(v5541)
  t377 = extract<31:24>(v5541)
  t378 = extract<23:16>(v5541)
  t379 = extract<15:8>(v5541)
  t380 = extract<63:56>(v6127)
  t381 = extract<55:48>(v6127)
  t382 = extract<47:40>(v6127)
  t383 = extract<39:32>(v6127)
  t384 = extract<31:24>(v6127)
  t385 = extract<23:16>(v6127)
  t386 = extract<15:8>(v6127)
  t387 = extract<63:56>(v6406)
  t388 = extract<55:48>(v6406)
  t389 = extract<47:40>(v6406)
  t390 = extract<39:32>(v6406)
  t391 = extract<31:24>(v6406)
  t392 = extract<23:16>(v6406)
  t393 = extract<15:8>(v6406)
  t394 = extract<63:56>(v6396)
  t395 = extract<55:48>(v6396)
  t396 = extract<47:40>(v6396)
  t397 = extract<39:32>(v6396)
  t398 = extract<31:24>(v6396)
  t399 = extract<23:16>(v6396)
  t400 = extract<15:8>(v6396)
  t401 = extract<63:56>(v6446)
  t402 = extract<55:48>(v6446)
  t403 = extract<47:40>(v6446)
  t404 = extract<39:32>(v6446)
  t405 = extract<31:24>(v6446)
  t406 = extract<23:16>(v6446)
  t407 = extract<15:8>(v6446)
  t408 = extract<63:56>(v6471)
  t409 = extract<55:48>(v6471)
  t410 = extract<47:40>(v6471)
  t411 = extract<39:32>(v6471)
  t412 = extract<31:24>(v6471)
  t413 = extract<23:16>(v6471)
  t414 = extract<15:8>(v6471)
  t415 = extract<63:56>(v6514)
  t416 = extract<55:48>(v6514)
  t417 = extract<47:40>(v6514)
  t418 = extract<39:32>(v6514)
  t419 = extract<31:24>(v6514)
  t420 = extract<23:16>(v6514)
  t421 = extract<15:8>(v6514)
  t422 = extract<63:56>(v6605)
  t423 = extract<55:48>(v6605)
  t424 = extract<47:40>(v6605)
  t425 = extract<39:32>(v6605)
  t426 = extract<31:24>(v6605)
  t427 = extract<23:16>(v6605)
  t428 = extract<15:8>(v6605)
  t429 = extract<63:56>(v6624)
  t430 = extract<55:48>(v6624)
  t431 = extract<47:40>(v6624)
  t432 = extract<39:32>(v6624)
  t433 = extract<31:24>(v6624)
  t434 = extract<23:16>(v6624)
  t435 = extract<15:8>(v6624)
  t436 = extract<63:56>(v7009)
  t437 = extract<55:48>(v7009)
  t438 = extract<47:40>(v7009)
  t439 = extract<39:32>(v7009)
  t440 = extract<31:24>(v7009)
  t441 = extract<23:16>(v7009)
  t442 = extract<15:8>(v7009)
  t443 = extract<63:56>(v7225)
  t444 = extract<55:48>(v7225)
  t445 = extract<47:40>(v7225)
  t446 = extract<39:32>(v7225)
  t447 = extract<31:24>(v7225)
  t448 = extract<23:16>(v7225)
  t449 = extract<15:8>(v7225)
  t450 = extract<63:56>(v7466)
  t451 = extract<55:48>(v7466)
  t452 = extract<47:40>(v7466)
  t453 = extract<39:32>(v7466)
  t454 = extract<31:24>(v7466)
  t455 = extract<23:16>(v7466)
  t456 = extract<15:8>(v7466)
  t457 = extract<63:56>(v7680)
  t458 = extract<55:48>(v7680)
  t459 = extract<47:40>(v7680)
  t460 = extract<39:32>(v7680)
  t461 = extract<31:24>(v7680)
  t462 = extract<23:16>(v7680)
  t463 = extract<15:8>(v7680)
  t464 = extract<63:56>(v7656)
  t465 = extract<55:48>(v7656)
  t466 = extract<47:40>(v7656)
  t467 = extract<39:32>(v7656)
  t468 = extract<31:24>(v7656)
  t469 = extract<23:16>(v7656)
  t470 = extract<15:8>(v7656)
  t471 = extract<63:56>(v7678)
  t472 = extract<55:48>(v7678)
  t473 = extract<47:40>(v7678)
  t474 = extract<39:32>(v7678)
  t475 = extract<31:24>(v7678)
  t476 = extract<23:16>(v7678)
  t477 = extract<15:8>(v7678)
  t478 = extract<63:56>(v7664)
  t479 = extract<55:48>(v7664)
  t480 = extract<47:40>(v7664)
  t481 = extract<39:32>(v7664)
  t482 = extract<31:24>(v7664)
  t483 = extract<23:16>(v7664)
  t484 = extract<15:8>(v7664)
  t485 = extract<63:56>(v7696)
  t486 = extract<55:48>(v7696)
  t487 = extract<47:40>(v7696)
  t488 = extract<39:32>(v7696)
  t489 = extract<31:24>(v7696)
  t490 = extract<23:16>(v7696)
  t491 = extract<15:8>(v7696)
  t492 = extract<63:56>(v7694)
  t493 = extract<55:48>(v7694)
  t494 = extract<47:40>(v7694)
  t495 = extract<39:32>(v7694)
  t496 = extract<31:24>(v7694)
  t497 = extract<23:16>(v7694)
  t498 = extract<15:8>(v7694)
  t499 = (v7974 - 0x40)
  t500 = (v7974 - 0x320)
  t501 = extract<63:56>(v7913)
  t502 = extract<55:48>(v7913)
  t503 = extract<47:40>(v7913)
  t504 = extract<39:32>(v7913)
  t505 = extract<31:24>(v7913)
  t506 = extract<23:16>(v7913)
  t507 = extract<15:8>(v7913)
  t508 = extract<63:56>(v7974)
  t509 = extract<55:48>(v7974)
  t510 = extract<47:40>(v7974)
  t511 = extract<39:32>(v7974)
  t512 = extract<31:24>(v7974)
  t513 = extract<23:16>(v7974)
  t514 = extract<15:8>(v7974)
  t515 = extract<63:56>(v7911)
  t516 = extract<55:48>(v7911)
  t517 = extract<47:40>(v7911)
  t518 = extract<39:32>(v7911)
  t519 = extract<31:24>(v7911)
  t520 = extract<23:16>(v7911)
  t521 = extract<15:8>(v7911)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14021ad38: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141697d2b: mov rbp, rsp
    rbp = v2770;

    // 0x141697d35: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141697d3d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141697d5f: setb r15b
    r15 = t1;

    // 0x141697d7a: mov r8, rdi
    r8 = v2838;

    // 0x141697d87: mov rdi, rcx
    rdi = v2844;

    // 0x141697d9e: mov r10, r8
    r10 = v2840;

    // 0x141697db9: mov r14, r8
    r14 = v2906;

    // 0x141697dbc: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141697dd7: sub rdi, rdx
    rdi = v2932;

    // 0x141697de7: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141697df3: mov rbx, r9
    rbx = v2792;

    // 0x141697dfa: add rax, rdx
    rax = v2971;

    // 0x141697dfd: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141697e0a: add rax, r8
    rax = v2992;

    // 0x141697e0d: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141697e12: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141697e21: mov rdx, r12
    rdx = v2673;

    // 0x141697e2b: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141697e3a: mov r12, qword ptr [r12 + 0xe8]
    r12 = v2051;

    // 0x141697e42: mov rsi, qword ptr [rdx + 0xf0]
    rsi = v2406;

    // 0x141697e49: mov r8, qword ptr [rdx + 0x100]
    r8 = v2055;

    // 0x141697e6c: mov rdi, qword ptr [rdx + 0x170]
    rdi = v2049;

    // 0x141697eba: sub rcx, rdi
    rcx = v3166;

    // 0x141697ecd: add rax, rdi
    rax = v3192;

    // 0x141697ed8: add rax, r10
    rax = v3200;

    // 0x141697f19: add rdi, r10
    rdi = v3277;

    // 0x141697f3b: sub r8, rax
    r8 = t2;

    // 0x141697f3e: add r8, rcx
    r8 = t3;

    // 0x141697f4b: mov rbx, rsi
    rbx = v3068;

    // 0x141697f4e: xor rbx, r11
    rbx = v3337;

    // 0x141697f55: mov rcx, rbx
    rcx = v3348;

    // 0x141697f5c: mov r10, rbx
    r10 = v3348;

    // 0x141697f70: add rdi, r8
    rdi = t4;

    // 0x141697f84: mov r11, rsi
    r11 = v3068;

    // 0x141697f87: xor r11, r8
    r11 = v3398;

    // 0x141697f8e: mov rcx, r11
    rcx = v3409;

    // 0x141697f95: mov rbx, r11
    rbx = v3409;

    // 0x141697fc0: mov rbx, rsi
    rbx = v3068;

    // 0x141697fca: xor rbx, r11
    rbx = v3465;

    // 0x141697fd1: mov rcx, rbx
    rcx = v3487;

    // 0x141697fd8: mov r14, rbx
    r14 = v3487;

    // 0x141697ffb: or rcx, r8
    rcx = v3458;

    // 0x14169800b: xor rsi, r8
    rsi = v3559;

    // 0x141698012: mov rcx, rsi
    rcx = v3568;

    // 0x141698019: mov r14, rsi
    r14 = v3568;

    // 0x141698044: imul r10, rdi
    r10 = v3379;

    // 0x14169807f: mov rcx, rsi
    rcx = v3705;

    // 0x141698085: lea r8, [r10 + rax]
    r8 = t5;

    // 0x141698089: sub rcx, r10
    rcx = t6;

    // 0x14169808c: mov eax, r15d
    rax = t7;

    // 0x14169808f: or al, dil
    rax = t8;

    // 0x141698095: imul rcx, rax
    rcx = v3719;

    // 0x14169810a: lea eax, [r12 + 0x1c]
    rax = t9;

    // 0x14169810f: and eax, 0x3ffffff
    rax = t10;

    // 0x141698114: mov rcx, r12
    rcx = v3066;

    // 0x141698117: shr rcx, 0x1a
    rcx = t11;

    // 0x141698120: setb bl
    rbx = t12;

    // 0x141698123: add ecx, ebx
    rcx = t13;

    // 0x141698125: mov r8, rcx
    r8 = v3982;

    // 0x141698128: shl r8, 0x1a
    r8 = t14;

    // 0x14169812c: or rax, r8
    rax = t15;

    // 0x14169812f: shr r12, 0x34
    r12 = t16;

    // 0x14169813c: sete r10b
    r10 = t17;

    // 0x141698140: and r10d, ebx
    r10 = t18;

    // 0x141698143: add r10d, r12d
    r10 = t19;

    // 0x141698150: and rcx, rax
    rcx = t20;

    // 0x141698153: shl r10, 0x34
    r10 = t21;

    // 0x141698157: or rcx, r10
    rcx = t22;

    // 0x14169815e: mov rax, rdx
    rax = v3662;

    // 0x141698161: or rax, qword ptr [rbp - 8]
    rax = v4080;

    // 0x141698165: mov rdx, rsi
    rdx = v3705;

    // 0x141698168: sub rdx, rcx
    rdx = t23;

    // 0x14169816b: imul rdx, rax
    rdx = v4091;

    // 0x14169817d: imul rsi, qword ptr [rbp - 0x20]
    rsi = t24;

    // 0x141698187: and edx, esi
    rdx = t25;

    // 0x141698189: lea ecx, [rax + rsi]
    rcx = t26;

    // 0x14169818c: mov ebx, ecx
    rbx = t26;

    // 0x14169818e: sub ecx, edx
    rcx = t27;

    // 0x141698190: sub ecx, edx
    rcx = t28;

    // 0x141698198: mov r11d, esi
    r11 = t29;

    // 0x14169819b: mov r12, rsi
    r12 = v4116;

    // 0x14169819e: and r11d, r10d
    r11 = t30;

    // 0x1416981a1: and ebx, r10d
    rbx = t31;

    // 0x1416981a4: and ecx, r10d
    rcx = t32;

    // 0x1416981aa: mov r10d, r12d
    r10 = t33;

    // 0x1416981ad: shr r10d, 0x11
    r10 = t34;

    // 0x1416981b1: shr edx, 0x10
    rdx = t35;

    // 0x1416981b6: adc dx, 0
    rdx = t36;

    // 0x1416981bd: adc r10w, ax
    r10 = t37;

    // 0x1416981c1: sub r10d, edx
    r10 = t38;

    // 0x1416981c4: shl r10d, 0x11
    r10 = t39;

    // 0x1416981c8: or r10d, ecx
    r10 = t40;

    // 0x1416981d5: mov r11, r9
    r11 = v3025;

    // 0x1416981d8: xor r11, rax
    r11 = t41;

    // 0x1416981db: imul r11, rax
    r11 = t42;

    // 0x1416981df: mov rcx, r11
    rcx = v4280;

    // 0x1416981e2: shr rcx, 0x3c
    rcx = t43;

    // 0x1416981e6: mov rdx, r11
    rdx = v4280;

    // 0x1416981e9: shr rdx, 0x20
    rdx = t44;

    // 0x1416981ed: shr rdx, cl
    rdx = t45;

    // 0x1416981fa: mov r14, r9
    r14 = v3025;

    // 0x1416981fd: xor r14, rbx
    r14 = t46;

    // 0x141698200: imul r14, rbx
    r14 = t47;

    // 0x141698204: mov rcx, r14
    rcx = v4320;

    // 0x141698207: shr rcx, 0x3c
    rcx = t48;

    // 0x14169820b: mov r15, r14
    r15 = v4320;

    // 0x14169820e: shr r15, 0x20
    r15 = t49;

    // 0x141698212: shr r15, cl
    r15 = t50;

    // 0x141698215: xor rdx, r11
    rdx = t51;

    // 0x141698218: imul rdx, rax
    rdx = t52;

    // 0x14169821c: xor r15, r14
    r15 = t53;

    // 0x14169821f: imul r15, rbx
    r15 = t54;

    // 0x141698223: xor r15, rdx
    r15 = t55;

    // 0x141698230: add r8, r15
    r8 = t56;

    // 0x14169823d: mov rbx, r9
    rbx = v3025;

    // 0x141698240: xor rbx, r11
    rbx = t57;

    // 0x141698243: imul rbx, r11
    rbx = t58;

    // 0x141698247: mov rcx, rbx
    rcx = v4399;

    // 0x14169824a: shr rcx, 0x3c
    rcx = t59;

    // 0x14169824e: mov r14, rbx
    r14 = v4399;

    // 0x141698251: shr r14, 0x20
    r14 = t60;

    // 0x141698255: shr r14, cl
    r14 = t61;

    // 0x141698258: xor r14, rbx
    r14 = t62;

    // 0x14169825b: imul r14, r11
    r14 = t63;

    // 0x14169825f: xor r14, rdx
    r14 = t64;

    // 0x14169826c: xor r11, r14
    r11 = t65;

    // 0x141698279: mov r14, r9
    r14 = v3025;

    // 0x14169827c: xor r14, rbx
    r14 = t66;

    // 0x14169827f: imul r14, rbx
    r14 = t67;

    // 0x141698283: mov rcx, r14
    rcx = v4466;

    // 0x141698286: shr rcx, 0x3c
    rcx = t68;

    // 0x14169828a: mov r15, r14
    r15 = v4466;

    // 0x14169828d: shr r15, 0x20
    r15 = t69;

    // 0x141698291: shr r15, cl
    r15 = t70;

    // 0x141698294: xor r15, r14
    r15 = t71;

    // 0x141698297: imul r15, rbx
    r15 = t72;

    // 0x14169829b: xor r15, rdx
    r15 = t73;

    // 0x1416982a8: xor rcx, r15
    rcx = t74;

    // 0x1416982ad: or rcx, r11
    rcx = t75;

    // 0x1416982b0: sete bl
    rbx = t76;

    // 0x1416982bd: xor r9, r11
    r9 = t77;

    // 0x1416982c0: imul r9, r11
    r9 = t78;

    // 0x1416982c4: mov rcx, r9
    rcx = v4547;

    // 0x1416982c7: shr rcx, 0x3c
    rcx = t79;

    // 0x1416982cb: mov r14, r9
    r14 = v4547;

    // 0x1416982ce: shr r14, 0x20
    r14 = t80;

    // 0x1416982d2: shr r14, cl
    r14 = t81;

    // 0x1416982d5: xor r14, r9
    r14 = t82;

    // 0x1416982d8: imul r14, r11
    r14 = t83;

    // 0x1416982dc: xor r14, rdx
    r14 = t84;

    // 0x1416982f1: sete cl
    rcx = t85;

    // 0x1416982f4: and ecx, ebx
    rcx = t86;

    // 0x1416982f6: mov rsi, rcx
    rsi = v4609;

    // 0x14169830a: mov r11, rdi
    r11 = v3743;

    // 0x14169830d: xor r11, r9
    r11 = v4629;

    // 0x141698314: mov rcx, r11
    rcx = v4640;

    // 0x14169831b: mov rdx, r11
    rdx = v4640;

    // 0x141698332: mov r14, rdi
    r14 = v3743;

    // 0x141698335: xor r14, rbx
    r14 = v4676;

    // 0x14169833c: mov rcx, r14
    rcx = v4687;

    // 0x141698343: mov r11, r14
    r11 = v4687;

    // 0x141698365: mov rbx, rdi
    rbx = v3743;

    // 0x141698368: xor rbx, r9
    rbx = v4738;

    // 0x14169836f: mov rcx, rbx
    rcx = v4749;

    // 0x141698376: mov r14, rbx
    r14 = v4749;

    // 0x1416983a4: imul r8, rsi
    r8 = t87;

    // 0x1416983af: mov rax, qword ptr [rbp - 0x18]
    rax = v2840;

    // 0x1416983c3: sub r9, r8
    r9 = t88;

    // 0x1416983da: mov r14, rdi
    r14 = v3743;

    // 0x1416983dd: xor r14, r11
    r14 = v4874;

    // 0x1416983e4: mov rcx, r14
    rcx = v4885;

    // 0x1416983eb: mov r15, r14
    r15 = v4885;

    // 0x14169841c: mov rbx, rsi
    rbx = v4955;

    // 0x14169842d: xor rdi, rsi
    rdi = v4975;

    // 0x141698434: mov rcx, rdi
    rcx = v4984;

    // 0x14169843b: mov r11, rdi
    r11 = v4984;

    // 0x14169844f: add r9, r8
    r9 = v4814;

    // 0x141698452: sub r11, r9
    r11 = t89;

    // 0x14169845f: add rdx, r11
    rdx = t90;

    // 0x141698470: mov r11, r12
    r11 = v4160;

    // 0x141698473: mov rsi, r12
    rsi = v4160;

    // 0x141698476: xor rsi, rax
    rsi = t91;

    // 0x141698479: imul rsi, rax
    rsi = t92;

    // 0x14169847d: mov rcx, rsi
    rcx = v5074;

    // 0x141698480: shr rcx, 0x3c
    rcx = t93;

    // 0x141698484: mov rdi, rsi
    rdi = v5074;

    // 0x141698487: shr rdi, 0x20
    rdi = t94;

    // 0x14169848b: shr rdi, cl
    rdi = t95;

    // 0x14169848e: add rdx, r9
    rdx = v5031;

    // 0x141698491: xor rdi, rsi
    rdi = t96;

    // 0x141698494: imul rdi, rax
    rdi = t97;

    // 0x1416984a2: mov r9, r12
    r9 = v4160;

    // 0x1416984a5: xor r9, rsi
    r9 = t98;

    // 0x1416984a8: imul r9, rsi
    r9 = t99;

    // 0x1416984ac: mov rcx, r9
    rcx = v5133;

    // 0x1416984af: shr rcx, 0x3c
    rcx = t100;

    // 0x1416984b3: mov rax, r9
    rax = v5133;

    // 0x1416984b6: shr rax, 0x20
    rax = t101;

    // 0x1416984ba: shr rax, cl
    rax = t102;

    // 0x1416984bd: xor rax, r9
    rax = t103;

    // 0x1416984c0: imul rax, rsi
    rax = t104;

    // 0x1416984c7: mov r14, qword ptr [rbp - 0x28]
    r14 = v3692;

    // 0x1416984d8: sub r12, rdx
    r12 = t105;

    // 0x1416984e9: xor rdi, rax
    rdi = t106;

    // 0x1416984f8: xor rsi, rdi
    rsi = t107;

    // 0x1416984fb: setne cl
    rcx = t108;

    // 0x14169850f: mov r9, r11
    r9 = v5063;

    // 0x141698512: mov rbx, r11
    rbx = v5063;

    // 0x141698515: xor r9, rdi
    r9 = t109;

    // 0x141698518: imul r9, rdi
    r9 = t110;

    // 0x14169851c: mov rcx, r9
    rcx = v5260;

    // 0x14169851f: shr rcx, 0x3c
    rcx = t111;

    // 0x141698523: mov r11, r9
    r11 = v5260;

    // 0x141698526: shr r11, 0x20
    r11 = t112;

    // 0x14169852a: shr r11, cl
    r11 = t113;

    // 0x14169852d: xor r11, r9
    r11 = t114;

    // 0x141698530: imul r11, rdi
    r11 = t115;

    // 0x141698534: xor r11, rax
    r11 = t116;

    // 0x141698543: xor rdi, r11
    rdi = t117;

    // 0x141698546: setne cl
    rcx = t118;

    // 0x14169855a: mov r11, rbx
    r11 = v5251;

    // 0x14169855d: mov r15, rbx
    r15 = v5251;

    // 0x141698567: xor r11, r9
    r11 = t119;

    // 0x14169856a: imul r11, r9
    r11 = t120;

    // 0x14169856e: mov rcx, r11
    rcx = v5360;

    // 0x141698571: shr rcx, 0x3c
    rcx = t121;

    // 0x141698575: mov rbx, r11
    rbx = v5360;

    // 0x141698578: shr rbx, 0x20
    rbx = t122;

    // 0x14169857c: shr rbx, cl
    rbx = t123;

    // 0x14169857f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4062;

    // 0x141698583: mov r8, qword ptr [rbp - 0x30]
    r8 = v4099;

    // 0x14169858b: xor rbx, r11
    rbx = t124;

    // 0x14169858e: imul rbx, r9
    rbx = t125;

    // 0x141698592: xor rbx, rax
    rbx = t126;

    // 0x1416985a2: xor rcx, rbx
    rcx = t127;

    // 0x1416985a5: setne r8b
    r8 = t128;

    // 0x1416985b0: or rdi, rsi
    rdi = t129;

    // 0x1416985b5: or rdi, rcx
    rdi = t130;

    // 0x1416985b8: sete sil
    rsi = t131;

    // 0x1416985c6: mov r9, r15
    r9 = v5340;

    // 0x1416985c9: xor r9, rdi
    r9 = t132;

    // 0x1416985cc: imul r9, rdi
    r9 = t133;

    // 0x1416985d0: mov rcx, r9
    rcx = v5481;

    // 0x1416985d3: shr rcx, 0x3c
    rcx = t134;

    // 0x1416985d7: mov r10, r9
    r10 = v5481;

    // 0x1416985da: shr r10, 0x20
    r10 = t135;

    // 0x1416985de: shr r10, cl
    r10 = t136;

    // 0x1416985e4: mov r8, r14
    r8 = v5510;

    // 0x1416985eb: xor r10, r9
    r10 = t137;

    // 0x1416985ee: imul r10, rdi
    r10 = t138;

    // 0x1416985f2: xor r10, rax
    r10 = t139;

    // 0x1416985f9: mov rax, r10
    rax = v5541;

    // 0x1416985fc: sub rax, rdx
    rax = t140;

    // 0x1416985ff: mov r11, r12
    r11 = v5207;

    // 0x141698602: sub rax, r12
    rax = v5561;

    // 0x14169860f: mov r15, qword ptr [rbp - 0x90]
    r15 = v3068;

    // 0x141698616: mov r9, r15
    r9 = v5581;

    // 0x141698619: xor r9, rsi
    r9 = v5579;

    // 0x141698620: mov rcx, r9
    rcx = v5592;

    // 0x141698627: mov rdi, r9
    rdi = v5592;

    // 0x14169863b: add r14, rax
    r14 = t141;

    // 0x14169864f: mov r9, r15
    r9 = v5581;

    // 0x141698652: xor r9, rax
    r9 = v5642;

    // 0x141698659: mov rcx, r9
    rcx = v5653;

    // 0x141698660: mov rsi, r9
    rsi = v5653;

    // 0x14169868b: mov r9, r15
    r9 = v5581;

    // 0x14169868e: xor r9, rdi
    r9 = v5709;

    // 0x141698695: mov rcx, r9
    rcx = v5720;

    // 0x14169869c: mov r10, r9
    r10 = v5720;

    // 0x1416986c1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2794;

    // 0x1416986c7: mov r12, qword ptr [rbp - 8]
    r12 = v2908;

    // 0x1416986d2: mov r13, r11
    r13 = v5569;

    // 0x1416986d5: add rdi, rdx
    rdi = v5103;

    // 0x1416986e2: sub r10, rdi
    r10 = t142;

    // 0x141698701: mov r9, r15
    r9 = v5581;

    // 0x141698704: xor r9, rax
    r9 = v5841;

    // 0x14169870b: mov rcx, r9
    rcx = v5852;

    // 0x141698712: mov r11, r9
    r11 = v5852;

    // 0x14169873b: mov r8, rcx
    r8 = v5923;

    // 0x141698748: xor r15, r9
    r15 = v5927;

    // 0x14169874f: mov rcx, r15
    rcx = v5936;

    // 0x141698756: mov rax, r15
    rax = v5936;

    // 0x141698766: mov rbx, r8
    rbx = v5967;

    // 0x14169877d: mov r8, qword ptr [rbp - 0x88]
    r8 = v5194;

    // 0x141698792: add rcx, rsi
    rcx = v6002;

    // 0x141698799: add rsi, rax
    rsi = v5987;

    // 0x1416987a3: sub rax, rdx
    rax = t143;

    // 0x1416987a6: sub rax, r13
    rax = v6042;

    // 0x1416987a9: sub rax, r14
    rax = v6050;

    // 0x1416987ac: sub rax, r10
    rax = v6058;

    // 0x1416987b9: add rcx, rax
    rcx = t144;

    // 0x1416987bc: add rdi, qword ptr [rbp - 0xc8]
    rdi = t145;

    // 0x1416987c3: add rdi, r10
    rdi = v6084;

    // 0x1416987d0: add rax, rdi
    rax = t146;

    // 0x1416987d3: mov r12, rbx
    r12 = v5974;

    // 0x1416987e1: add rax, rcx
    rax = v6102;

    // 0x1416987f2: mov r13, qword ptr [rbp - 0x40]
    r13 = v2794;

    // 0x1416987f9: mov r11, qword ptr [rbp - 0x68]
    r11 = v2792;

    // 0x14169880a: mov rax, qword ptr [rbp - 0x70]
    rax = v2958;

    // 0x14169880e: imul rcx, rax
    rcx = t147;

    // 0x141698812: sub rax, r11
    rax = t148;

    // 0x14169881f: add rax, rsi
    rax = t149;

    // 0x14169882c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4609;

    // 0x141698833: imul rdi, r9
    rdi = t150;

    // 0x141698841: add r15, rdi
    r15 = t151;

    // 0x141698844: mov r10, qword ptr [rbp - 0x58]
    r10 = v4833;

    // 0x141698850: or r10, r9
    r10 = v6195;

    // 0x141698853: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4955;

    // 0x141698857: or r10, rbx
    r10 = v6228;

    // 0x14169885a: mov r9, r10
    r9 = v6237;

    // 0x14169885d: or r9, r8
    r9 = v6244;

    // 0x141698860: imul r9, rax
    r9 = t152;

    // 0x141698864: sub rcx, r11
    rcx = t153;

    // 0x141698867: sub rcx, r9
    rcx = t154;

    // 0x14169886a: add rcx, rsi
    rcx = t155;

    // 0x14169887a: add rdx, r9
    rdx = t156;

    // 0x14169887d: sub rsi, rdx
    rsi = t157;

    // 0x141698880: mov r8, qword ptr [rbp - 0x28]
    r8 = v5510;

    // 0x141698888: sub rsi, rcx
    rsi = v6298;

    // 0x141698895: add rdx, rsi
    rdx = t158;

    // 0x141698898: sub rax, r9
    rax = t159;

    // 0x14169889b: add r9, r11
    r9 = t160;

    // 0x14169889e: sub rax, rcx
    rax = v6330;

    // 0x1416988a1: add r9, rcx
    r9 = v6338;

    // 0x1416988a9: sub rax, rdx
    rax = v6346;

    // 0x1416988ac: add r9, rdx
    r9 = v6354;

    // 0x1416988b9: add rcx, r9
    rcx = t161;

    // 0x1416988c0: add rcx, rax
    rcx = v6384;

    // 0x1416988c3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2673;

    // 0x1416988ca: mov rax, qword ptr [rbp - 0x30]
    rax = v6127;

    // 0x1416988df: mov rax, qword ptr [rbp - 0x78]
    rax = v3098;

    // 0x1416988e3: imul r14, rax
    r14 = t162;

    // 0x1416988f1: imul rsi, rax
    rsi = t163;

    // 0x1416988f5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3113;

    // 0x1416988f9: sub rax, rcx
    rax = v6432;

    // 0x141698900: mov r9, r10
    r9 = v6237;

    // 0x141698903: imul r10, rax
    r10 = t164;

    // 0x141698907: lea rax, [rcx + r10]
    rax = v6467;

    // 0x14169890f: sub r14, rax
    r14 = t165;

    // 0x141698912: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5194;

    // 0x14169891d: add r10, r14
    r10 = v6467;

    // 0x141698920: sub rsi, r10
    rsi = t166;

    // 0x141698923: sub rsi, rcx
    rsi = v6506;

    // 0x14169892a: mov r11, qword ptr [rbp - 0x18]
    r11 = v6004;

    // 0x14169892e: add r11, qword ptr [rbp - 0x48]
    r11 = t167;

    // 0x141698940: or rsi, rbx
    rsi = v6556;

    // 0x141698943: sub rdi, r15
    rdi = v6197;

    // 0x141698950: add r12, rdi
    r12 = t168;

    // 0x14169895b: mov rax, qword ptr [rbp - 0x20]
    rax = v3000;

    // 0x14169895f: sub rax, qword ptr [rbp - 0xa0]
    rax = t169;

    // 0x14169896a: imul r9, rax
    r9 = t170;

    // 0x141698975: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3068;

    // 0x141698998: mov r15, rsi
    r15 = v6641;

    // 0x14169899f: add rax, rsi
    rax = v6655;

    // 0x1416989b8: sub rsi, rax
    rsi = v6655;

    // 0x1416989bb: add r9, rsi
    r9 = v6688;

    // 0x1416989be: mov rax, r8
    rax = v6306;

    // 0x1416989c9: mov rbx, rdx
    rbx = v6492;

    // 0x1416989cc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3072;

    // 0x1416989f7: add r9, r8
    r9 = v6748;

    // 0x141698a02: mov r9, rdx
    r9 = v6492;

    // 0x141698a05: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3085;

    // 0x141698a33: add r13, rbx
    r13 = v6802;

    // 0x141698a36: mov rcx, rax
    rcx = v6704;

    // 0x141698a3d: mov rax, qword ptr [rbp - 8]
    rax = v6514;

    // 0x141698a51: sub rdi, r12
    rdi = v6570;

    // 0x141698a5e: add rax, rdi
    rax = t171;

    // 0x141698a69: sub rdi, rax
    rdi = v6852;

    // 0x141698a76: add rax, rdi
    rax = t172;

    // 0x141698a7d: mov r9, rax
    r9 = v6903;

    // 0x141698a87: mov r12, rcx
    r12 = v6814;

    // 0x141698a8a: or r12, rdx
    r12 = v6492;

    // 0x141698a8d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3027;

    // 0x141698a94: mov rax, qword ptr [rbp - 0xf0]
    rax = v5251;

    // 0x141698a9b: sub rax, rcx
    rax = t173;

    // 0x141698a9e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6624;

    // 0x141698aa5: sub rax, rdx
    rax = t174;

    // 0x141698aac: add rax, rdx
    rax = v6941;

    // 0x141698aaf: mov r12, qword ptr [rbp - 0x20]
    r12 = v6605;

    // 0x141698ab3: sub r12, rax
    r12 = t175;

    // 0x141698ab6: lea rdx, [rax + rcx]
    rdx = t176;

    // 0x141698aba: neg rax
    rax = t177;

    // 0x141698abd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5815;

    // 0x141698ac5: add rdx, rax
    rdx = v6973;

    // 0x141698ac8: sub r12, rax
    r12 = v6965;

    // 0x141698ad3: add r12, rdx
    r12 = v6989;

    // 0x141698ad6: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x141698ae1: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5434;

    // 0x141698ae8: or rdx, qword ptr [rbp - 0x100]
    rdx = t178;

    // 0x141698aef: mov rax, qword ptr [rbp - 0xe8]
    rax = v6023;

    // 0x141698af6: sub rax, qword ptr [rbp - 0x18]
    rax = v7039;

    // 0x141698b07: mov r12, r11
    r12 = v7051;

    // 0x141698b0a: sub rdi, r9
    rdi = v6885;

    // 0x141698b17: add r9, rdi
    r9 = t179;

    // 0x141698b1a: mov rax, rcx
    rax = v6983;

    // 0x141698b25: sub rdi, r9
    rdi = v7061;

    // 0x141698b32: add rdi, rcx
    rdi = t180;

    // 0x141698b35: add r10, qword ptr [rbp - 8]
    r10 = v6498;

    // 0x141698b39: mov r11, qword ptr [rbp - 0x68]
    r11 = v6446;

    // 0x141698b3d: sub r11, r10
    r11 = t181;

    // 0x141698b40: neg r10
    r10 = t182;

    // 0x141698b47: sub r11, r10
    r11 = v7124;

    // 0x141698b4a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5974;

    // 0x141698b61: or rcx, rax
    rcx = v7079;

    // 0x141698b64: mov rax, qword ptr [rbp - 0x108]
    rax = v5323;

    // 0x141698b6b: or rax, qword ptr [rbp - 0x110]
    rax = t183;

    // 0x141698b72: or rdx, rcx
    rdx = v7032;

    // 0x141698b75: or rax, rdx
    rax = t184;

    // 0x141698b78: mov rdx, rax
    rdx = v7200;

    // 0x141698b85: imul rax, rdx
    rax = t185;

    // 0x141698b93: add r12, rax
    r12 = t186;

    // 0x141698b96: imul r12, qword ptr [rbp - 0xa0]
    r12 = t187;

    // 0x141698b9e: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x141698bb9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3068;

    // 0x141698bd2: add r15, rax
    r15 = v7253;

    // 0x141698bd5: add r15, qword ptr [rbp - 0x48]
    r15 = v6667;

    // 0x141698bd9: mov rax, rdx
    rax = v7251;

    // 0x141698be0: add rax, rsi
    rax = v6688;

    // 0x141698be3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6706;

    // 0x141698be7: add r15, rdx
    r15 = v7293;

    // 0x141698bea: sub rax, rdx
    rax = v7285;

    // 0x141698bf1: add rax, r15
    rax = v7295;

    // 0x141698c0a: add rax, qword ptr [rbp - 0xb8]
    rax = v3072;

    // 0x141698c11: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6760;

    // 0x141698c15: add rax, rdx
    rax = v7348;

    // 0x141698c18: sub r8, rdx
    r8 = v6748;

    // 0x141698c1f: add r8, rax
    r8 = v7350;

    // 0x141698c3b: add rax, qword ptr [rbp - 0xc0]
    rax = v3085;

    // 0x141698c42: add rax, r13
    rax = v6816;

    // 0x141698c45: sub rbx, r13
    rbx = v6802;

    // 0x141698c4c: add rbx, rax
    rbx = v7403;

    // 0x141698c56: add r14, qword ptr [rbp - 0x78]
    r14 = v6471;

    // 0x141698c5a: add r14, qword ptr [rbp - 8]
    r14 = v7442;

    // 0x141698c5e: add r14, r10
    r14 = v7450;

    // 0x141698c61: add r14, r11
    r14 = v7458;

    // 0x141698c7d: add rax, qword ptr [rbp - 0xc8]
    rax = v2910;

    // 0x141698c84: add rax, qword ptr [rbp - 0x18]
    rax = v7491;

    // 0x141698c95: add rcx, qword ptr [rbp - 0x28]
    rcx = v7509;

    // 0x141698caa: imul rax, qword ptr [rbp - 0xb0]
    rax = t188;

    // 0x141698cb2: add rax, qword ptr [rbp - 0x118]
    rax = t189;

    // 0x141698cb9: add rax, qword ptr [rbp - 0x70]
    rax = v7542;

    // 0x141698cbd: add rax, qword ptr [rbp - 0x40]
    rax = v7550;

    // 0x141698cc1: add rax, qword ptr [rbp - 0x80]
    rax = v7558;

    // 0x141698cc5: add rax, qword ptr [rbp - 0xd8]
    rax = v7566;

    // 0x141698ccc: add rax, qword ptr [rbp - 0x20]
    rax = v7574;

    // 0x141698cd0: add rax, rdi
    rax = v7582;

    // 0x141698cdd: add rcx, rax
    rcx = t190;

    // 0x141698ce0: add rcx, qword ptr [rbp - 0x30]
    rcx = t191;

    // 0x141698ce4: mov r12, r9
    r12 = v7229;

    // 0x141698cee: pop rbp
    rbp = v2057;

    // 0x140411907: mov rsp, r12
    rsp = v7616;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6396;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7009;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7225;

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
    rax = v7315;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7370;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7423;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7466;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7650;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v7700;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7644;

    // 0x14001ac3d: imul rdx, rax
    rdx = t192;

    // 0x14001ac41: mov r15, rdx
    r15 = v7917;

    // 0x14001ac44: shr r15, 0x20
    r15 = t193;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7917;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t194;

    // 0x14001ac4f: shr r15, cl
    r15 = t195;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t196;

    // 0x14001ac5f: imul r15, rax
    r15 = t197;

    // 0x14001ac63: xor r15, rbx
    r15 = t198;

    // 0x14001ac70: imul rax, r15
    rax = t199;

    // 0x14001ac7e: xor r8, rax
    r8 = t200;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v7988;

    // 0x14027c200: mov rax, rcx
    rax = v7990;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t201;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t202;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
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
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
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
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404167a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14021ad49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14021ad5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141697d2a: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141697d5c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb42020a20aef2689;

    // 0x141697d73: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb42020a20aef268a;

    // 0x141697da1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2840;

    // 0x141697db2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x6958e1c822772be2;

    // 0x141697dc0: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xce;
    *(uint8_t*)0x7fff001fed6e = 0xd;
    *(uint8_t*)0x7fff001fed6d = 0xa6;
    *(uint8_t*)0x7fff001fed6c = 0xa2;
    *(uint8_t*)0x7fff001fed6b = 0xaf;
    *(uint8_t*)0x7fff001fed6a = 0x62;
    *(uint8_t*)0x7fff001fed69 = 0x8f;
    *(uint64_t*)0x7fff001fed68 = v2910;

    // 0x141697dec: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t287;
    *(uint8_t*)0x7fff001fedc6 = t288;
    *(uint8_t*)0x7fff001fedc5 = t289;
    *(uint8_t*)0x7fff001fedc4 = t290;
    *(uint8_t*)0x7fff001fedc3 = t291;
    *(uint8_t*)0x7fff001fedc2 = t292;
    *(uint8_t*)0x7fff001fedc1 = t293;
    *(uint64_t*)0x7fff001fedc0 = v2958;

    // 0x141697df6: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141697e02: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t294;
    *(uint8_t*)0x7fff001fee16 = t295;
    *(uint8_t*)0x7fff001fee15 = t296;
    *(uint8_t*)0x7fff001fee14 = t297;
    *(uint8_t*)0x7fff001fee13 = t298;
    *(uint8_t*)0x7fff001fee12 = t299;
    *(uint8_t*)0x7fff001fee11 = t300;
    *(uint64_t*)0x7fff001fee10 = v3000;

    // 0x141697e1a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t301;
    *(uint8_t*)0x7fff001fed96 = t302;
    *(uint8_t*)0x7fff001fed95 = t303;
    *(uint8_t*)0x7fff001fed94 = t304;
    *(uint8_t*)0x7fff001fed93 = t305;
    *(uint8_t*)0x7fff001fed92 = t306;
    *(uint8_t*)0x7fff001fed91 = t307;
    *(uint64_t*)0x7fff001fed90 = v3027;

    // 0x141697e24: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141697e33: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3053;

    // 0x141697e57: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3072;

    // 0x141697e65: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3085;

    // 0x141697e73: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t308;
    *(uint8_t*)0x7fff001fedbe = t309;
    *(uint8_t*)0x7fff001fedbd = t310;
    *(uint8_t*)0x7fff001fedbc = t311;
    *(uint8_t*)0x7fff001fedbb = t312;
    *(uint8_t*)0x7fff001fedba = t313;
    *(uint8_t*)0x7fff001fedb9 = t314;
    *(uint64_t*)0x7fff001fedb8 = v3098;

    // 0x141697e85: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3113;

    // 0x141697ed0: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2908;

    // 0x141697f26: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v3289;

    // 0x141697fc3: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3068;

    // 0x14169803a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141698054: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa1eb72df5e91ff83;

    // 0x14169805a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3662;

    // 0x14169806d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa1eb72df5e91ff84;

    // 0x141698074: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3692;

    // 0x14169808c: mov eax, r15d
    *(bytes<0>*)<sym> = t315;

    // 0x1416980c4: cmp r11b, al
    *(bytes<0>*)<sym> = 0x4;

    // 0x1416980d1: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416980ef: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416980f8: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14169810a: lea eax, [r12 + 0x1c]
    *(bytes<0>*)<sym> = t316;

    // 0x14169810f: and eax, 0x3ffffff
    *(bytes<0>*)<sym> = t317;

    // 0x14169811d: cmp eax, 0x1c
    *(bytes<0>*)<sym> = t318;

    // 0x141698123: add ecx, ebx
    *(bytes<0>*)<sym> = t319;

    // 0x141698136: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t320;

    // 0x141698140: and r10d, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x141698143: add r10d, r12d
    *(bytes<0>*)<sym> = t322;

    // 0x14169815a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t323;
    *(uint8_t*)0x7fff001fedfe = t324;
    *(uint8_t*)0x7fff001fedfd = t325;
    *(uint8_t*)0x7fff001fedfc = t326;
    *(uint8_t*)0x7fff001fedfb = t327;
    *(uint8_t*)0x7fff001fedfa = t328;
    *(uint8_t*)0x7fff001fedf9 = t329;
    *(uint64_t*)0x7fff001fedf8 = v4062;

    // 0x14169816f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t330;
    *(uint8_t*)0x7fff001fee06 = t331;
    *(uint8_t*)0x7fff001fee05 = t332;
    *(uint8_t*)0x7fff001fee04 = t333;
    *(uint8_t*)0x7fff001fee03 = t334;
    *(uint8_t*)0x7fff001fee02 = t335;
    *(uint8_t*)0x7fff001fee01 = t336;
    *(uint64_t*)0x7fff001fee00 = v4099;

    // 0x141698187: and edx, esi
    *(bytes<0>*)<sym> = t337;

    // 0x141698189: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t338;

    // 0x14169818e: sub ecx, edx
    *(bytes<0>*)<sym> = t339;

    // 0x141698190: sub ecx, edx
    *(bytes<0>*)<sym> = t340;

    // 0x141698198: mov r11d, esi
    *(bytes<0>*)<sym> = t341;

    // 0x14169819e: and r11d, r10d
    *(bytes<0>*)<sym> = t342;

    // 0x1416981a1: and ebx, r10d
    *(bytes<0>*)<sym> = t343;

    // 0x1416981a4: and ecx, r10d
    *(bytes<0>*)<sym> = t344;

    // 0x1416981aa: mov r10d, r12d
    *(bytes<0>*)<sym> = t345;

    // 0x1416981ad: shr r10d, 0x11
    *(bytes<0>*)<sym> = t346;

    // 0x1416981b1: shr edx, 0x10
    *(bytes<0>*)<sym> = t347;

    // 0x1416981b4: cmp ebx, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1416981ba: cmp ebx, r11d
    *(bytes<0>*)<sym> = t349;

    // 0x1416981c1: sub r10d, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1416981c4: shl r10d, 0x11
    *(bytes<0>*)<sym> = t351;

    // 0x1416981c8: or r10d, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x1416982e9: cmp r14, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x1416982f4: and ecx, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x1416982f9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t355;
    *(uint8_t*)0x7fff001fed86 = t356;
    *(uint8_t*)0x7fff001fed85 = t357;
    *(uint8_t*)0x7fff001fed84 = t358;
    *(uint8_t*)0x7fff001fed83 = t359;
    *(uint8_t*)0x7fff001fed82 = t360;
    *(uint8_t*)0x7fff001fed81 = t361;
    *(uint64_t*)0x7fff001fed80 = v4609;

    // 0x1416983a8: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x1416983b5: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4833;

    // 0x14169840b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2b89496d7eb31642;

    // 0x14169841f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4955;

    // 0x1416984de: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5194;

    // 0x1416984fe: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5234;

    // 0x141698549: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5323;

    // 0x141698560: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t362;
    *(uint8_t*)0x7fff001fed46 = t363;
    *(uint8_t*)0x7fff001fed45 = t364;
    *(uint8_t*)0x7fff001fed44 = t365;
    *(uint8_t*)0x7fff001fed43 = t366;
    *(uint8_t*)0x7fff001fed42 = t367;
    *(uint8_t*)0x7fff001fed41 = t368;
    *(uint64_t*)0x7fff001fed40 = v5251;

    // 0x141698587: mov dword ptr [r8 + rcx], r10d
    *(uint8_t*)0x7fff001fed13 = t369;
    *(uint8_t*)0x7fff001fed12 = t370;
    *(uint8_t*)0x7fff001fed11 = t371;
    *(uint8_t*)0x7fff001fed10 = t372;
    *(uint32_t*)0x7fff001fed10 = v4261;

    // 0x1416985a9: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5434;

    // 0x1416985e7: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5510;

    // 0x1416985f5: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t373;
    *(uint8_t*)0x7fff001fedee = t374;
    *(uint8_t*)0x7fff001feded = t375;
    *(uint8_t*)0x7fff001fedec = t376;
    *(uint8_t*)0x7fff001fedeb = t377;
    *(uint8_t*)0x7fff001fedea = t378;
    *(uint8_t*)0x7fff001fede9 = t379;
    *(uint64_t*)0x7fff001fede8 = v5541;

    // 0x1416986e9: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5815;

    // 0x141698735: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa735f82beb17815f;

    // 0x141698795: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6004;

    // 0x14169879c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xb4;
    *(uint8_t*)0x7fff001fed4e = 0x8f;
    *(uint8_t*)0x7fff001fed4d = 0x6;
    *(uint8_t*)0x7fff001fed4c = 0x99;
    *(uint8_t*)0x7fff001fed4b = 0xb2;
    *(uint8_t*)0x7fff001fed4a = 0x57;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v6023;

    // 0x1416987d6: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5974;

    // 0x1416987e4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t380;
    *(uint8_t*)0x7fff001fee06 = t381;
    *(uint8_t*)0x7fff001fee05 = t382;
    *(uint8_t*)0x7fff001fee04 = t383;
    *(uint8_t*)0x7fff001fee03 = t384;
    *(uint8_t*)0x7fff001fee02 = t385;
    *(uint8_t*)0x7fff001fee01 = t386;
    *(uint64_t*)0x7fff001fee00 = v6127;

    // 0x14169884c: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6213;

    // 0x1416988ce: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v6406;

    // 0x1416988d1: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v6396;

    // 0x1416988fc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t401;
    *(uint8_t*)0x7fff001fedce = t402;
    *(uint8_t*)0x7fff001fedcd = t403;
    *(uint8_t*)0x7fff001fedcc = t404;
    *(uint8_t*)0x7fff001fedcb = t405;
    *(uint8_t*)0x7fff001fedca = t406;
    *(uint8_t*)0x7fff001fedc9 = t407;
    *(uint64_t*)0x7fff001fedc8 = v6446;

    // 0x14169890b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t408;
    *(uint8_t*)0x7fff001fedbe = t409;
    *(uint8_t*)0x7fff001fedbd = t410;
    *(uint8_t*)0x7fff001fedbc = t411;
    *(uint8_t*)0x7fff001fedbb = t412;
    *(uint8_t*)0x7fff001fedba = t413;
    *(uint8_t*)0x7fff001fedb9 = t414;
    *(uint64_t*)0x7fff001fedb8 = v6471;

    // 0x141698926: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t415;
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2d = t417;
    *(uint8_t*)0x7fff001fee2c = t418;
    *(uint8_t*)0x7fff001fee2b = t419;
    *(uint8_t*)0x7fff001fee2a = t420;
    *(uint8_t*)0x7fff001fee29 = t421;
    *(uint64_t*)0x7fff001fee28 = v6514;

    // 0x141698957: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6588;

    // 0x141698966: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t422;
    *(uint8_t*)0x7fff001fee16 = t423;
    *(uint8_t*)0x7fff001fee15 = t424;
    *(uint8_t*)0x7fff001fee14 = t425;
    *(uint8_t*)0x7fff001fee13 = t426;
    *(uint8_t*)0x7fff001fee12 = t427;
    *(uint8_t*)0x7fff001fee11 = t428;
    *(uint64_t*)0x7fff001fee10 = v6605;

    // 0x14169896e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t429;
    *(uint8_t*)0x7fff001fed66 = t430;
    *(uint8_t*)0x7fff001fed65 = t431;
    *(uint8_t*)0x7fff001fed64 = t432;
    *(uint8_t*)0x7fff001fed63 = t433;
    *(uint8_t*)0x7fff001fed62 = t434;
    *(uint8_t*)0x7fff001fed61 = t435;
    *(uint64_t*)0x7fff001fed60 = v6624;

    // 0x1416989a6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6667;

    // 0x1416989c5: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6706;

    // 0x1416989d7: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6725;

    // 0x1416989fe: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6760;

    // 0x141698a10: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6779;

    // 0x141698a45: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6822;

    // 0x141698a4d: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6837;

    // 0x141698a65: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6870;

    // 0x141698a80: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6903;

    // 0x141698add: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
    *(uint64_t*)0x7fff001fee70 = v7009;

    // 0x141698b21: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7081;

    // 0x141698b59: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7158;

    // 0x141698ba5: mov qword ptr [r9 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t443;
    *(uint8_t*)0x7fff001feece = t444;
    *(uint8_t*)0x7fff001feecd = t445;
    *(uint8_t*)0x7fff001feecc = t446;
    *(uint8_t*)0x7fff001feecb = t447;
    *(uint8_t*)0x7fff001feeca = t448;
    *(uint8_t*)0x7fff001feec9 = t449;
    *(uint64_t*)0x7fff001feec8 = v7225;

    // 0x141698bf4: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7315;

    // 0x141698c22: mov qword ptr [r9 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7370;

    // 0x141698c4f: mov qword ptr [r9 + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7423;

    // 0x141698c64: mov qword ptr [r9 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v7466;

    // 0x141698c99: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7517;

    // 0x14041190a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x14041190f;

    // 0x140411917: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x14041191b;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t457;
    *(uint8_t*)0x7fff001feff6 = t458;
    *(uint8_t*)0x7fff001feff5 = t459;
    *(uint8_t*)0x7fff001feff4 = t460;
    *(uint8_t*)0x7fff001feff3 = t461;
    *(uint8_t*)0x7fff001feff2 = t462;
    *(uint8_t*)0x7fff001feff1 = t463;
    *(uint64_t*)0x7fff001feff0 = v7680;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t464;
    *(uint8_t*)0x7fff001fefee = t465;
    *(uint8_t*)0x7fff001fefed = t466;
    *(uint8_t*)0x7fff001fefec = t467;
    *(uint8_t*)0x7fff001fefeb = t468;
    *(uint8_t*)0x7fff001fefea = t469;
    *(uint8_t*)0x7fff001fefe9 = t470;
    *(uint64_t*)0x7fff001fefe8 = v7656;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t471;
    *(uint8_t*)0x7fff001fefe6 = t472;
    *(uint8_t*)0x7fff001fefe5 = t473;
    *(uint8_t*)0x7fff001fefe4 = t474;
    *(uint8_t*)0x7fff001fefe3 = t475;
    *(uint8_t*)0x7fff001fefe2 = t476;
    *(uint8_t*)0x7fff001fefe1 = t477;
    *(uint64_t*)0x7fff001fefe0 = v7678;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7654;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t478;
    *(uint8_t*)0x7fff001fefd6 = t479;
    *(uint8_t*)0x7fff001fefd5 = t480;
    *(uint8_t*)0x7fff001fefd4 = t481;
    *(uint8_t*)0x7fff001fefd3 = t482;
    *(uint8_t*)0x7fff001fefd2 = t483;
    *(uint8_t*)0x7fff001fefd1 = t484;
    *(uint64_t*)0x7fff001fefd0 = v7664;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t485;
    *(uint8_t*)0x7fff001fefce = t486;
    *(uint8_t*)0x7fff001fefcd = t487;
    *(uint8_t*)0x7fff001fefcc = t488;
    *(uint8_t*)0x7fff001fefcb = t489;
    *(uint8_t*)0x7fff001fefca = t490;
    *(uint8_t*)0x7fff001fefc9 = t491;
    *(uint64_t*)0x7fff001fefc8 = v7696;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t492;
    *(uint8_t*)0x7fff001fefc6 = t493;
    *(uint8_t*)0x7fff001fefc5 = t494;
    *(uint8_t*)0x7fff001fefc4 = t495;
    *(uint8_t*)0x7fff001fefc3 = t496;
    *(uint8_t*)0x7fff001fefc2 = t497;
    *(uint8_t*)0x7fff001fefc1 = t498;
    *(uint64_t*)0x7fff001fefc0 = v7694;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t499;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t500;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t501;
    *(uint8_t*)0x7fff001fee96 = t502;
    *(uint8_t*)0x7fff001fee95 = t503;
    *(uint8_t*)0x7fff001fee94 = t504;
    *(uint8_t*)0x7fff001fee93 = t505;
    *(uint8_t*)0x7fff001fee92 = t506;
    *(uint8_t*)0x7fff001fee91 = t507;
    *(uint64_t*)0x7fff001fee90 = v7913;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v8015;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
    *(uint64_t*)0x7fff001fee78 = v7974;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8017;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v7990;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8011;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
    *(uint64_t*)0x7fff001fee20 = v7911;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
