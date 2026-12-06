# Devirtualized pseudocode — chain driver_14038eeb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038eeb9` |
| seed | `0x955dce5bbe34910a` |
| insns_emulated | `3288` |
| expected_insns | `825` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760eca2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 793 |
| raw mem_writes | 5741 |
| stmts after lifting | 1816 |
| constant-only writes before fold | 1032 |
| constant-only writes after fold  | 1032 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 484 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x14032baf0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760eca4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3867 ^ v3865)
    t3 = (v3869 * v3865)
    t4 = (v3880 >> 0x3c)
    t5 = (v3889 >> 0x20)
    t6 = (v3891 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
    t7 = (v3898 ^ v3876)
    t8 = (v3914 ^ v3912)
    t9 = (v3916 * v3912)
   t10 = (v3927 >> 0x3c)
   t11 = (v3936 >> 0x20)
   t12 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t13 = (v3905 * v3865)
   t14 = (v3945 ^ v3923)
   t15 = (v3956 * v3912)
   t16 = (v3952 ^ v3963)
   t17 = (v3976 ^ v3974)
   t18 = (v3980 * v3974)
   t19 = (v3991 >> 0x3c)
   t20 = (v4000 >> 0x20)
   t21 = (v4002 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t22 = (v4016 + v3967)
   t23 = (v4009 ^ v3987)
   t24 = (v4026 * v3974)
   t25 = (v4033 ^ v3963)
   t26 = (v4044 ^ v4037)
   t27 = (v4055 ^ v4053)
   t28 = (v4068 * v4053)
   t29 = (v4079 >> 0x3c)
   t30 = (v4088 >> 0x20)
   t31 = (v4090 >> (zext<64>(extract<7:0>(v4081)) & 0x3f))
   t32 = (v4097 ^ v4075)
   t33 = (v4104 * v4053)
   t34 = (v4111 ^ v3963)
   t35 = (v4122 ^ v4115)
   t36 = (v4124 | v4046)
   t37 = concat(0x0, ((v4143 == 1) ? 0x1 : 0x0))
   t38 = (v4149 ^ v4147)
   t39 = (v4151 * v4147)
   t40 = (v4162 >> 0x3c)
   t41 = (v4171 >> 0x20)
   t42 = (v4173 >> (zext<64>(extract<7:0>(v4164)) & 0x3f))
   t43 = (v4180 ^ v4158)
   t44 = (v4187 * v4147)
   t45 = (v4194 ^ v3963)
   t46 = concat(0x0, ((v4220 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4224)
   t48 = (v4225 * v4018)
   t49 = (v4238 ^ v4236)
   t50 = (v4240 * v4236)
   t51 = (v4251 >> 0x3c)
   t52 = (v4260 >> 0x20)
   t53 = (v4262 >> (zext<64>(extract<7:0>(v4253)) & 0x3f))
   t54 = (v4278 ^ v4276)
   t55 = (v4280 * v4276)
   t56 = (v4291 >> 0x3c)
   t57 = (v4300 >> 0x20)
   t58 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t59 = (v4269 ^ v4247)
   t60 = (v4316 * v4236)
   t61 = (v4309 ^ v4287)
   t62 = (v4327 * v4276)
   t63 = (v4323 ^ v4334)
   t64 = (v4345 ^ v4338)
   t65 = (v4356 ^ v4354)
   t66 = (v4358 * v4354)
   t67 = (v4369 >> 0x3c)
   t68 = (v4378 >> 0x20)
   t69 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t70 = (v4387 ^ v4365)
   t71 = (v4394 * v4354)
   t72 = (v4401 ^ v4334)
   t73 = (v4412 ^ v4405)
   t74 = (v4423 ^ v4421)
   t75 = (v4425 * v4421)
   t76 = (v4436 >> 0x3c)
   t77 = (v4445 >> 0x20)
   t78 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
   t79 = (v4414 | v4347)
   t80 = (v4454 ^ v4432)
   t81 = (v4468 * v4421)
   t82 = (v4475 ^ v4334)
   t83 = (v4486 ^ v4479)
   t84 = (v4534 - v4232)
   t85 = (v4488 | v4461)
   t86 = concat(0x0, ((v4560 == 1) ? 0x1 : 0x0))
   t87 = (v3705 ^ v4566)
   t88 = (v4568 * v4566)
   t89 = (v4579 >> 0x3c)
   t90 = (v4588 >> 0x20)
   t91 = (v4590 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t92 = zext<?>(v4604)
   t93 = (v4597 ^ v4575)
   t94 = (v4623 * v4566)
   t95 = (v4630 ^ v4334)
   t96 = (v4544 + v4232)
   t97 = (v4634 - v4641)
   t98 = (v4657 + v4649)
   t99 = (v4659 * v4605)
  t100 = (v4667 + v4641)
  t101 = (v4905 - v4671)
  t102 = (v5130 - v4671)
  t103 = (v5132 - v4928)
  t104 = (v5152 ^ v5148)
  t105 = (v5154 * v5148)
  t106 = (v5165 >> 0x3c)
  t107 = (v5174 >> 0x20)
  t108 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
  t109 = (v5190 + v5140)
  t110 = (v5183 ^ v5161)
  t111 = (v5200 * v5148)
  t112 = (v5213 ^ v5211)
  t113 = (v5215 * v5211)
  t114 = (v5226 >> 0x3c)
  t115 = (v5235 >> 0x20)
  t116 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
  t117 = (v5244 ^ v5222)
  t118 = (v5251 * v5211)
  t119 = (v5207 ^ v5258)
  t120 = (v5271 ^ v5269)
  t121 = (v5273 * v5269)
  t122 = (v5284 >> 0x3c)
  t123 = (v5293 >> 0x20)
  t124 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
  t125 = (v5309 ^ v5262)
  t126 = (v5302 ^ v5280)
  t127 = (v5318 * v5269)
  t128 = (v5325 ^ v5258)
  t129 = (v5336 ^ v5329)
  t130 = (v5338 | v5311)
  t131 = (v5354 ^ v5352)
  t132 = (v5356 * v5352)
  t133 = (v5367 >> 0x3c)
  t134 = (v5376 >> 0x20)
  t135 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
  t136 = (v5385 ^ v5363)
  t137 = (v5392 * v5352)
  t138 = (v5399 ^ v5258)
  t139 = (v5410 ^ v5403)
  t140 = (v5434 + v4671)
  t141 = (v5444 - v5436)
  t142 = (v5412 | v5345)
  t143 = concat(0x0, ((v5483 == 1) ? 0x1 : 0x0))
  t144 = (v5489 ^ v5487)
  t145 = (v5491 * v5487)
  t146 = (v5502 >> 0x3c)
  t147 = (v5511 >> 0x20)
  t148 = (v5513 >> (zext<64>(extract<7:0>(v5504)) & 0x3f))
  t149 = zext<?>(v5544)
  t150 = (v5520 ^ v5498)
  t151 = (v5552 * v5487)
  t152 = (v5559 ^ v5258)
  t153 = (v5563 - v4671)
  t154 = (v5570 - v4928)
  t155 = (v5586 - v5467)
  t156 = (v5602 + v5594)
  t157 = (v5436 + v3677)
  t158 = (v5612 + v5467)
  t159 = (v5628 + v5620)
  t160 = (v5604 * v5545)
  t161 = (v5630 + v5638)
  t162 = (v5678 * v5674)
  t163 = (v5684 * v5674)
  t164 = (v5680 + v5672)
  t165 = (v5700 - v5672)
  t166 = (v5702 + v5714)
  t167 = (v5729 + v5721)
  t168 = (v5731 + v5686)
  t169 = (v5690 + v5749)
  t170 = (v5686 - v5749)
  t171 = (v5761 * v5545)
  t172 = (v5769 + v5753)
  t173 = (v5781 | v4516)
  t174 = (v5783 * v5801)
  t175 = (v5807 * v5803)
  t176 = (v5809 + v5801)
  t177 = (v5803 * v5831)
  t178 = (v5827 + v5833)
  t179 = (v5821 + v5845)
  t180 = (v5833 - v5845)
  t181 = (v5865 | v5747)
  t182 = (v5857 * v5867)
  t183 = (v5874 + v5849)
  t184 = concat(extract<63:8>(v5845), 0xcc)
  t185 = concat(extract<63:8>(v5849), 0x0)
  t186 = (v5938 * v5931)
  t187 = (v5944 + v5940)
  t188 = (v5946 * v3978)
  t189 = (v6446 * v5545)
  t190 = (v6454 + v6438)
  t191 = (v6479 | v4605)
  t192 = (v6495 - v6493)
  t193 = (v6486 | v5867)
  t194 = (v6514 * v6497)
  t195 = (v6521 + v6493)
  t196 = concat(extract<63:8>(v5878), 0x0)
  t197 = concat(extract<63:8>(v6571), 0x0)
  t198 = (v6569 - v6575)
  t199 = (v6562 * v6577)
  t200 = (v6585 + v6575)
  t201 = (v6651 * v6653)
  t202 = (v6661 * v6653)
  t203 = (v6673 + v6669)
  t204 = (v6669 - v6683)
  t205 = (v6697 + v6695)
  t206 = (v6699 * v5867)
  t207 = (v6655 + v3612)
  t208 = (v6711 + v6683)
  t209 = (v6719 + v6707)
  t210 = (v6735 + v6727)
  t211 = (v6737 + v6324)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2051)
  t248 = extract<55:48>(v2051)
  t249 = extract<47:40>(v2051)
  t250 = extract<39:32>(v2051)
  t251 = extract<31:24>(v2051)
  t252 = extract<23:16>(v2051)
  t253 = extract<15:8>(v2051)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2403)
  t276 = extract<55:48>(v2403)
  t277 = extract<47:40>(v2403)
  t278 = extract<39:32>(v2403)
  t279 = extract<31:24>(v2403)
  t280 = extract<23:16>(v2403)
  t281 = extract<15:8>(v2403)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v3690)
  t297 = extract<55:48>(v3690)
  t298 = extract<47:40>(v3690)
  t299 = extract<39:32>(v3690)
  t300 = extract<31:24>(v3690)
  t301 = extract<23:16>(v3690)
  t302 = extract<15:8>(v3690)
  t303 = extract<63:56>(v3709)
  t304 = extract<55:48>(v3709)
  t305 = extract<47:40>(v3709)
  t306 = extract<39:32>(v3709)
  t307 = extract<31:24>(v3709)
  t308 = extract<23:16>(v3709)
  t309 = extract<15:8>(v3709)
  t310 = extract<63:56>(v3722)
  t311 = extract<55:48>(v3722)
  t312 = extract<47:40>(v3722)
  t313 = extract<39:32>(v3722)
  t314 = extract<31:24>(v3722)
  t315 = extract<23:16>(v3722)
  t316 = extract<15:8>(v3722)
  t317 = extract<63:56>(v3978)
  t318 = extract<55:48>(v3978)
  t319 = extract<47:40>(v3978)
  t320 = extract<39:32>(v3978)
  t321 = extract<31:24>(v3978)
  t322 = extract<23:16>(v3978)
  t323 = extract<15:8>(v3978)
  t324 = (v4198 - v4205)
  t325 = (extract<31:0>(v4222) & extract<31:0>(v4145))
  t326 = (extract<31:0>(v4564) & 0x1)
  t327 = extract<63:56>(v4605)
  t328 = extract<55:48>(v4605)
  t329 = extract<47:40>(v4605)
  t330 = extract<39:32>(v4605)
  t331 = extract<31:24>(v4604)
  t332 = extract<23:16>(v4604)
  t333 = extract<15:8>(v4604)
  t334 = (extract<31:0>(v5485) & 0x1)
  t335 = extract<63:56>(v5642)
  t336 = extract<55:48>(v5642)
  t337 = extract<47:40>(v5642)
  t338 = extract<39:32>(v5642)
  t339 = extract<31:24>(v5642)
  t340 = extract<23:16>(v5642)
  t341 = extract<15:8>(v5642)
  t342 = extract<63:56>(v5783)
  t343 = extract<55:48>(v5783)
  t344 = extract<47:40>(v5783)
  t345 = extract<39:32>(v5783)
  t346 = extract<31:24>(v5783)
  t347 = extract<23:16>(v5783)
  t348 = extract<15:8>(v5783)
  t349 = extract<63:56>(v6324)
  t350 = extract<55:48>(v6324)
  t351 = extract<47:40>(v6324)
  t352 = extract<39:32>(v6324)
  t353 = extract<31:24>(v6324)
  t354 = extract<23:16>(v6324)
  t355 = extract<15:8>(v6324)
  t356 = extract<63:56>(v5773)
  t357 = extract<55:48>(v5773)
  t358 = extract<47:40>(v5773)
  t359 = extract<39:32>(v5773)
  t360 = extract<31:24>(v5773)
  t361 = extract<23:16>(v5773)
  t362 = extract<15:8>(v5773)
  t363 = extract<63:56>(v5878)
  t364 = extract<55:48>(v5878)
  t365 = extract<47:40>(v5878)
  t366 = extract<39:32>(v5878)
  t367 = extract<31:24>(v5878)
  t368 = extract<23:16>(v5878)
  t369 = extract<15:8>(v5878)
  t370 = extract<63:56>(v5954)
  t371 = extract<55:48>(v5954)
  t372 = extract<47:40>(v5954)
  t373 = extract<39:32>(v5954)
  t374 = extract<31:24>(v5954)
  t375 = extract<23:16>(v5954)
  t376 = extract<15:8>(v5954)
  t377 = extract<63:56>(v6458)
  t378 = extract<55:48>(v6458)
  t379 = extract<47:40>(v6458)
  t380 = extract<39:32>(v6458)
  t381 = extract<31:24>(v6458)
  t382 = extract<23:16>(v6458)
  t383 = extract<15:8>(v6458)
  t384 = extract<63:56>(v6525)
  t385 = extract<55:48>(v6525)
  t386 = extract<47:40>(v6525)
  t387 = extract<39:32>(v6525)
  t388 = extract<31:24>(v6525)
  t389 = extract<23:16>(v6525)
  t390 = extract<15:8>(v6525)
  t391 = extract<63:56>(v6589)
  t392 = extract<55:48>(v6589)
  t393 = extract<47:40>(v6589)
  t394 = extract<39:32>(v6589)
  t395 = extract<31:24>(v6589)
  t396 = extract<23:16>(v6589)
  t397 = extract<15:8>(v6589)
  t398 = extract<7:0>(v6811)
  t399 = (0x2 * extract<7:0>(v6811))
  t400 = (0x3 * extract<7:0>(v6811))
  t401 = (0x4 * extract<7:0>(v6811))
  t402 = (0x5 * extract<7:0>(v6811))
  t403 = (0x6 * extract<7:0>(v6811))
  t404 = (0x7 * extract<7:0>(v6811))
  t405 = (0x8 * extract<7:0>(v6811))
  t406 = (0x9 * extract<7:0>(v6811))
  t407 = (0xa * extract<7:0>(v6811))
  t408 = (0xb * extract<7:0>(v6811))
  t409 = (0xc * extract<7:0>(v6811))
  t410 = (0xd * extract<7:0>(v6811))
  t411 = (0xe * extract<7:0>(v6811))
  t412 = (0xf * extract<7:0>(v6811))
  t413 = (0x10 * extract<7:0>(v6811))
  t414 = (0x11 * extract<7:0>(v6811))
  t415 = (0x12 * extract<7:0>(v6811))
  t416 = (0x13 * extract<7:0>(v6811))
  t417 = (0x14 * extract<7:0>(v6811))
  t418 = (0x15 * extract<7:0>(v6811))
  t419 = (0x16 * extract<7:0>(v6811))
  t420 = (0x17 * extract<7:0>(v6811))
  t421 = (0x18 * extract<7:0>(v6811))
  t422 = (0x19 * extract<7:0>(v6811))
  t423 = (0x1a * extract<7:0>(v6811))
  t424 = (0x1b * extract<7:0>(v6811))
  t425 = (0x1c * extract<7:0>(v6811))
  t426 = (0x1d * extract<7:0>(v6811))
  t427 = (0x1e * extract<7:0>(v6811))
  t428 = (0x1f * extract<7:0>(v6811))
  t429 = (0x20 * extract<7:0>(v6811))
  t430 = (0x21 * extract<7:0>(v6811))
  t431 = (0x22 * extract<7:0>(v6811))
  t432 = (0x23 * extract<7:0>(v6811))
  t433 = (0x24 * extract<7:0>(v6811))
  t434 = (0x25 * extract<7:0>(v6811))
  t435 = (0x26 * extract<7:0>(v6811))
  t436 = (0x27 * extract<7:0>(v6811))
  t437 = (0x28 * extract<7:0>(v6811))
  t438 = (0x29 * extract<7:0>(v6811))
  t439 = (0x2a * extract<7:0>(v6811))
  t440 = (0x2b * extract<7:0>(v6811))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141397fee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142368132: mov rbp, rsp
    rbp = v2783;

    // 0x14236813c: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142368144: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x14236816f: mov rdi, rcx
    rdi = v2840;

    // 0x142368183: mov rcx, rsi
    rcx = v2805;

    // 0x142368199: imul rax, rdi
    rax = v2875;

    // 0x1423681a1: mov r11, rdi
    r11 = v2842;

    // 0x1423681b9: mov rdi, rsi
    rdi = v2805;

    // 0x1423681ee: seta bl
    rbx = t1;

    // 0x142368248: imul rsi, rcx
    rsi = v3048;

    // 0x14236824c: mov rcx, rdi
    rcx = v2924;

    // 0x142368280: imul rcx, r11
    rcx = v3121;

    // 0x14236828b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142368298: mov r15, rcx
    r15 = v3168;

    // 0x14236829e: mov r13, rcx
    r13 = v3168;

    // 0x1423682b3: mov rax, r14
    rax = v3208;

    // 0x1423682c1: mov rdx, rbx
    rdx = v3221;

    // 0x1423682d3: add rdx, r12
    rdx = v3245;

    // 0x1423682d6: mov rsi, rdx
    rsi = v3249;

    // 0x1423682d9: add rdx, rax
    rdx = v3214;

    // 0x1423682f6: mov rax, rdx
    rax = v3259;

    // 0x1423682fc: add rax, rax
    rax = v3287;

    // 0x1423682ff: add rdx, rdi
    rdx = v3283;

    // 0x142368302: mov rdi, rdx
    rdi = v3302;

    // 0x142368305: sub rdx, rax
    rdx = v3302;

    // 0x142368330: mov r10, r8
    r10 = v3276;

    // 0x14236833b: mov rax, rcx
    rax = v3168;

    // 0x1423683c9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x1423683cd: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x1423683f4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2842;

    // 0x1423683f8: imul rcx, rdi
    rcx = v3632;

    // 0x142368403: mov rax, rdx
    rax = v3610;

    // 0x142368406: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14236840d: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x142368418: mov r14, qword ptr [rdx + 0x50]
    r14 = v2054;

    // 0x14236841c: mov rdx, qword ptr [rdx + 0x88]
    rdx = v2058;

    // 0x142368423: mov r10, qword ptr [rax + 0xe8]
    r10 = v2051;

    // 0x14236842a: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x142368438: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142368446: mov rcx, qword ptr [rax + 0x198]
    rcx = v2729;

    // 0x142368458: mov rax, qword ptr [rbp - 0x20]
    rax = v2883;

    // 0x14236846c: mov r15, qword ptr [rbp - 0x40]
    r15 = v2807;

    // 0x14236847d: mov r8, rcx
    r8 = v3788;

    // 0x142368493: mov r12, rdi
    r12 = v3650;

    // 0x142368499: imul rdi, rcx
    rdi = v3800;

    // 0x1423684c2: mov rsi, r10
    rsi = v3707;

    // 0x1423684c5: xor rsi, rax
    rsi = t2;

    // 0x1423684c8: imul rsi, rax
    rsi = t3;

    // 0x1423684cc: mov rcx, rsi
    rcx = v3876;

    // 0x1423684cf: shr rcx, 0x3c
    rcx = t4;

    // 0x1423684d3: mov rdi, rsi
    rdi = v3876;

    // 0x1423684d6: shr rdi, 0x20
    rdi = t5;

    // 0x1423684da: shr rdi, cl
    rdi = t6;

    // 0x1423684dd: xor rdi, rsi
    rdi = t7;

    // 0x1423684ea: mov r9, r10
    r9 = v3707;

    // 0x1423684ed: xor r9, r8
    r9 = t8;

    // 0x1423684f0: imul r9, r8
    r9 = t9;

    // 0x1423684f4: mov rcx, r9
    rcx = v3923;

    // 0x1423684f7: shr rcx, 0x3c
    rcx = t10;

    // 0x1423684fb: mov rsi, r9
    rsi = v3923;

    // 0x1423684fe: shr rsi, 0x20
    rsi = t11;

    // 0x142368502: shr rsi, cl
    rsi = t12;

    // 0x142368505: imul rdi, rax
    rdi = t13;

    // 0x142368509: xor rsi, r9
    rsi = t14;

    // 0x14236850c: imul rsi, r8
    rsi = t15;

    // 0x142368510: xor rdi, rsi
    rdi = t16;

    // 0x14236851d: mov r9, r10
    r9 = v3707;

    // 0x142368520: mov r11, r10
    r11 = v3707;

    // 0x142368523: xor r9, r8
    r9 = t17;

    // 0x142368526: imul r9, r8
    r9 = t18;

    // 0x14236852a: mov rcx, r9
    rcx = v3987;

    // 0x14236852d: shr rcx, 0x3c
    rcx = t19;

    // 0x142368531: mov r10, r9
    r10 = v3987;

    // 0x142368534: shr r10, 0x20
    r10 = t20;

    // 0x142368538: shr r10, cl
    r10 = t21;

    // 0x142368545: add rax, rdi
    rax = t22;

    // 0x142368548: xor r10, r9
    r10 = t23;

    // 0x14236854b: imul r10, r8
    r10 = t24;

    // 0x14236854f: xor r10, rsi
    r10 = t25;

    // 0x14236855c: xor r8, r10
    r8 = t26;

    // 0x142368569: mov r9, r11
    r9 = v3978;

    // 0x142368573: xor r9, rdi
    r9 = t27;

    // 0x142368576: imul r9, rdi
    r9 = t28;

    // 0x14236857a: mov rcx, r9
    rcx = v4075;

    // 0x14236857d: shr rcx, 0x3c
    rcx = t29;

    // 0x142368581: mov r10, r9
    r10 = v4075;

    // 0x142368584: shr r10, 0x20
    r10 = t30;

    // 0x142368588: shr r10, cl
    r10 = t31;

    // 0x14236858b: xor r10, r9
    r10 = t32;

    // 0x14236858e: imul r10, rdi
    r10 = t33;

    // 0x142368592: xor r10, rsi
    r10 = t34;

    // 0x14236859f: xor rcx, r10
    rcx = t35;

    // 0x1423685a4: or rcx, r8
    rcx = t36;

    // 0x1423685a7: sete dil
    rdi = t37;

    // 0x1423685b5: mov r9, r11
    r9 = v3978;

    // 0x1423685b8: xor r9, r8
    r9 = t38;

    // 0x1423685bb: imul r9, r8
    r9 = t39;

    // 0x1423685bf: mov rcx, r9
    rcx = v4158;

    // 0x1423685c2: shr rcx, 0x3c
    rcx = t40;

    // 0x1423685c6: mov r10, r9
    r10 = v4158;

    // 0x1423685c9: shr r10, 0x20
    r10 = t41;

    // 0x1423685cd: shr r10, cl
    r10 = t42;

    // 0x1423685d0: xor r10, r9
    r10 = t43;

    // 0x1423685d3: imul r10, r8
    r10 = t44;

    // 0x1423685d7: xor r10, rsi
    r10 = t45;

    // 0x1423685e9: sete sil
    rsi = t46;

    // 0x1423685ed: and esi, edi
    rsi = t47;

    // 0x1423685ef: imul rsi, rax
    rsi = t48;

    // 0x1423685fd: mov r8, rdx
    r8 = v3705;

    // 0x142368600: xor r8, rax
    r8 = t49;

    // 0x142368603: imul r8, rax
    r8 = t50;

    // 0x142368607: mov rcx, r8
    rcx = v4247;

    // 0x14236860a: shr rcx, 0x3c
    rcx = t51;

    // 0x14236860e: mov rdi, r8
    rdi = v4247;

    // 0x142368611: shr rdi, 0x20
    rdi = t52;

    // 0x142368615: shr rdi, cl
    rdi = t53;

    // 0x142368622: mov r11, rdx
    r11 = v3705;

    // 0x142368625: xor r11, r9
    r11 = t54;

    // 0x142368628: imul r11, r9
    r11 = t55;

    // 0x14236862c: mov rcx, r11
    rcx = v4287;

    // 0x14236862f: shr rcx, 0x3c
    rcx = t56;

    // 0x142368633: mov r10, r11
    r10 = v4287;

    // 0x142368636: shr r10, 0x20
    r10 = t57;

    // 0x14236863a: shr r10, cl
    r10 = t58;

    // 0x14236863d: xor rdi, r8
    rdi = t59;

    // 0x142368640: imul rdi, rax
    rdi = t60;

    // 0x142368644: xor r10, r11
    r10 = t61;

    // 0x142368647: imul r10, r9
    r10 = t62;

    // 0x14236864b: xor rdi, r10
    rdi = t63;

    // 0x142368658: xor rax, rdi
    rax = t64;

    // 0x142368665: mov r8, rdx
    r8 = v3705;

    // 0x142368668: xor r8, rdi
    r8 = t65;

    // 0x14236866b: imul r8, rdi
    r8 = t66;

    // 0x14236866f: mov rcx, r8
    rcx = v4365;

    // 0x142368672: shr rcx, 0x3c
    rcx = t67;

    // 0x142368676: mov r11, r8
    r11 = v4365;

    // 0x142368679: shr r11, 0x20
    r11 = t68;

    // 0x14236867d: shr r11, cl
    r11 = t69;

    // 0x142368680: xor r11, r8
    r11 = t70;

    // 0x142368683: imul r11, rdi
    r11 = t71;

    // 0x142368687: xor r11, r10
    r11 = t72;

    // 0x142368694: xor r9, r11
    r9 = t73;

    // 0x1423686a1: mov r8, rdx
    r8 = v3705;

    // 0x1423686a4: xor r8, rdi
    r8 = t74;

    // 0x1423686a7: imul r8, rdi
    r8 = t75;

    // 0x1423686ab: mov rcx, r8
    rcx = v4432;

    // 0x1423686ae: shr rcx, 0x3c
    rcx = t76;

    // 0x1423686b2: mov r11, r8
    r11 = v4432;

    // 0x1423686b5: shr r11, 0x20
    r11 = t77;

    // 0x1423686b9: shr r11, cl
    r11 = t78;

    // 0x1423686bc: or r9, rax
    r9 = t79;

    // 0x1423686bf: xor r11, r8
    r11 = t80;

    // 0x1423686c2: imul r11, rdi
    r11 = t81;

    // 0x1423686c6: xor r11, r10
    r11 = t82;

    // 0x1423686d3: xor rax, r11
    rax = t83;

    // 0x1423686d6: mov rcx, r15
    rcx = v3760;

    // 0x1423686e4: mov r11, r15
    r11 = v3760;

    // 0x1423686fb: sub rdi, rsi
    rdi = t84;

    // 0x1423686fe: imul rdi, r8
    rdi = v4536;

    // 0x142368704: or rax, r9
    rax = t85;

    // 0x142368707: sete cl
    rcx = t86;

    // 0x14236870a: mov r8, rcx
    r8 = v4562;

    // 0x142368717: xor rdx, rax
    rdx = t87;

    // 0x14236871a: imul rdx, rax
    rdx = t88;

    // 0x14236871e: mov rcx, rdx
    rcx = v4575;

    // 0x142368721: shr rcx, 0x3c
    rcx = t89;

    // 0x142368725: mov r9, rdx
    r9 = v4575;

    // 0x142368728: shr r9, 0x20
    r9 = t90;

    // 0x14236872c: shr r9, cl
    r9 = t91;

    // 0x14236872f: and r8d, ebx
    r8 = t92;

    // 0x142368736: xor r9, rdx
    r9 = t93;

    // 0x142368739: imul r9, rax
    r9 = t94;

    // 0x14236873d: xor r9, r10
    r9 = t95;

    // 0x142368740: add rdi, rsi
    rdi = t96;

    // 0x142368743: sub r9, rdi
    r9 = t97;

    // 0x142368750: add rbx, r9
    rbx = t98;

    // 0x142368753: imul rbx, r8
    rbx = t99;

    // 0x142368757: add rbx, rdi
    rbx = t100;

    // 0x142368764: mov r8, qword ptr [rbp - 0x50]
    r8 = v3168;

    // 0x142368768: mov rdi, r8
    rdi = v4681;

    // 0x14236876b: xor rdi, rsi
    rdi = v4679;

    // 0x142368772: mov rcx, rdi
    rcx = v4692;

    // 0x142368779: mov rdx, rdi
    rdx = v4692;

    // 0x142368790: mov r10, r8
    r10 = v4681;

    // 0x142368793: mov rax, r8
    rax = v4681;

    // 0x142368796: xor r10, r9
    r10 = v4728;

    // 0x14236879d: mov rcx, r10
    rcx = v4741;

    // 0x1423687a4: mov rdi, r10
    rdi = v4741;

    // 0x1423687c6: mov r9, r8
    r9 = v4681;

    // 0x1423687c9: xor r9, rsi
    r9 = v4792;

    // 0x1423687d0: mov rcx, r9
    rcx = v4803;

    // 0x1423687d7: mov r10, r9
    r10 = v4803;

    // 0x1423687ee: mov rdi, rcx
    rdi = v4834;

    // 0x142368819: mov r10, r15
    r10 = v3760;

    // 0x14236882d: sub r13, rbx
    r13 = t101;

    // 0x142368837: imul r13, rcx
    r13 = v4907;

    // 0x14236883b: mov rcx, rdi
    rcx = v4841;

    // 0x14236884f: mov r9, rax
    r9 = v4732;

    // 0x142368852: xor r9, rsi
    r9 = v4943;

    // 0x142368859: mov rcx, r9
    rcx = v4954;

    // 0x142368860: mov r11, r9
    r11 = v4954;

    // 0x142368890: mov rsi, rcx
    rsi = v5035;

    // 0x14236889d: mov r11, rax
    r11 = v4732;

    // 0x1423688a0: xor r11, r9
    r11 = v5039;

    // 0x1423688a7: mov rcx, r11
    rcx = v5050;

    // 0x1423688ae: mov rax, r11
    rax = v5050;

    // 0x1423688be: mov r8, rsi
    r8 = v5081;

    // 0x1423688d6: mov rdi, rax
    rdi = v5112;

    // 0x1423688d9: sub rdi, rbx
    rdi = t102;

    // 0x1423688dc: sub rdi, r13
    rdi = t103;

    // 0x1423688e9: mov rsi, r14
    rsi = v3703;

    // 0x1423688ec: mov r11, r14
    r11 = v3703;

    // 0x1423688ef: xor r11, r9
    r11 = t104;

    // 0x1423688f2: imul r11, r9
    r11 = t105;

    // 0x1423688f6: mov rcx, r11
    rcx = v5161;

    // 0x1423688f9: shr rcx, 0x3c
    rcx = t106;

    // 0x1423688fd: mov rdx, r11
    rdx = v5161;

    // 0x142368900: shr rdx, 0x20
    rdx = t107;

    // 0x142368904: shr rdx, cl
    rdx = t108;

    // 0x142368911: add r14, rdi
    r14 = t109;

    // 0x142368914: xor rdx, r11
    rdx = t110;

    // 0x142368917: imul rdx, r9
    rdx = t111;

    // 0x142368925: mov r9, rsi
    r9 = v5150;

    // 0x142368928: xor r9, rdi
    r9 = t112;

    // 0x14236892b: imul r9, rdi
    r9 = t113;

    // 0x14236892f: mov rcx, r9
    rcx = v5222;

    // 0x142368932: shr rcx, 0x3c
    rcx = t114;

    // 0x142368936: mov r15, r9
    r15 = v5222;

    // 0x142368939: shr r15, 0x20
    r15 = t115;

    // 0x14236893d: shr r15, cl
    r15 = t116;

    // 0x142368940: xor r15, r9
    r15 = t117;

    // 0x142368943: imul r15, rdi
    r15 = t118;

    // 0x142368947: xor rdx, r15
    rdx = t119;

    // 0x142368954: mov r9, rsi
    r9 = v5150;

    // 0x142368957: xor r9, rdi
    r9 = t120;

    // 0x14236895a: imul r9, rdi
    r9 = t121;

    // 0x14236895e: mov rcx, r9
    rcx = v5280;

    // 0x142368961: shr rcx, 0x3c
    rcx = t122;

    // 0x142368965: mov r11, r9
    r11 = v5280;

    // 0x142368968: shr r11, 0x20
    r11 = t123;

    // 0x14236896c: shr r11, cl
    r11 = t124;

    // 0x142368979: xor rcx, rdx
    rcx = t125;

    // 0x14236897c: xor r11, r9
    r11 = t126;

    // 0x14236897f: imul r11, rdi
    r11 = t127;

    // 0x142368983: xor r11, r15
    r11 = t128;

    // 0x142368990: xor rdx, r11
    rdx = t129;

    // 0x142368993: or rdx, rcx
    rdx = t130;

    // 0x1423689a0: mov r9, rsi
    r9 = v5150;

    // 0x1423689a3: xor r9, rdi
    r9 = t131;

    // 0x1423689a6: imul r9, rdi
    r9 = t132;

    // 0x1423689aa: mov rcx, r9
    rcx = v5363;

    // 0x1423689ad: shr rcx, 0x3c
    rcx = t133;

    // 0x1423689b1: mov r11, r9
    r11 = v5363;

    // 0x1423689b4: shr r11, 0x20
    r11 = t134;

    // 0x1423689b8: shr r11, cl
    r11 = t135;

    // 0x1423689bb: xor r11, r9
    r11 = t136;

    // 0x1423689be: imul r11, rdi
    r11 = t137;

    // 0x1423689c2: xor r11, r15
    r11 = t138;

    // 0x1423689cf: xor rcx, r11
    rcx = t139;

    // 0x1423689d9: mov r10, r12
    r10 = v3817;

    // 0x1423689df: lea rdi, [r14 + r13]
    rdi = v4928;

    // 0x1423689e3: add rdi, rbx
    rdi = t140;

    // 0x1423689f0: sub r12, rdi
    r12 = t141;

    // 0x1423689fb: imul r12, rax
    r12 = v5446;

    // 0x142368a02: or rcx, rdx
    rcx = t142;

    // 0x142368a05: sete r9b
    r9 = t143;

    // 0x142368a13: mov rax, rsi
    rax = v5150;

    // 0x142368a16: xor rax, rdx
    rax = t144;

    // 0x142368a19: imul rax, rdx
    rax = t145;

    // 0x142368a1d: mov rcx, rax
    rcx = v5498;

    // 0x142368a20: shr rcx, 0x3c
    rcx = t146;

    // 0x142368a24: mov r11, rax
    r11 = v5498;

    // 0x142368a27: shr r11, 0x20
    r11 = t147;

    // 0x142368a2b: shr r11, cl
    r11 = t148;

    // 0x142368a38: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3149;

    // 0x142368a3c: mov r8, qword ptr [rbp - 0x30]
    r8 = v3656;

    // 0x142368a44: and r9d, r10d
    r9 = t149;

    // 0x142368a47: xor r11, rax
    r11 = t150;

    // 0x142368a4a: imul r11, rdx
    r11 = t151;

    // 0x142368a4e: xor r11, r15
    r11 = t152;

    // 0x142368a51: sub r11, rbx
    r11 = t153;

    // 0x142368a54: sub r11, r13
    r11 = t154;

    // 0x142368a57: sub r11, r14
    r11 = v5578;

    // 0x142368a5a: sub r11, r12
    r11 = t155;

    // 0x142368a67: add rax, r11
    rax = t156;

    // 0x142368a6a: add rdi, qword ptr [rbp - 0x28]
    rdi = t157;

    // 0x142368a6e: add rdi, r12
    rdi = t158;

    // 0x142368a7b: add rcx, rdi
    rcx = t159;

    // 0x142368a7e: imul rax, r9
    rax = t160;

    // 0x142368a82: add rcx, rax
    rcx = t161;

    // 0x142368a89: mov r15, qword ptr [rbp - 0x10]
    r15 = v5081;

    // 0x142368a8d: or r15, qword ptr [rbp - 0x58]
    r15 = v4915;

    // 0x142368a91: mov rcx, r15
    rcx = v5663;

    // 0x142368a94: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3690;

    // 0x142368a9b: imul rcx, rdx
    rcx = v5672;

    // 0x142368aa9: imul rax, rcx
    rax = t162;

    // 0x142368ab7: imul r8, rcx
    r8 = t163;

    // 0x142368abb: add rax, rdx
    rax = t164;

    // 0x142368abe: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3612;

    // 0x142368ac2: mov rcx, rsi
    rcx = v5698;

    // 0x142368ac5: sub rcx, rdx
    rcx = t165;

    // 0x142368ad2: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x142368ad9: add rcx, rdi
    rcx = t166;

    // 0x142368ae6: add rdi, rcx
    rdi = t167;

    // 0x142368ae9: add rdi, r8
    rdi = t168;

    // 0x142368aec: mov r10, qword ptr [rbp - 0x48]
    r10 = v5454;

    // 0x142368af0: imul rdi, r10
    rdi = v5739;

    // 0x142368af4: add rax, rdi
    rax = t169;

    // 0x142368af7: sub r8, rdi
    r8 = t170;

    // 0x142368afa: imul r8, r9
    r8 = t171;

    // 0x142368afe: add r8, rax
    r8 = t172;

    // 0x142368b01: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4605;

    // 0x142368b05: or rbx, qword ptr [rbp - 0x68]
    rbx = t173;

    // 0x142368b0d: mov rax, qword ptr [rbp - 0xc0]
    rax = v2805;

    // 0x142368b14: imul rbx, rax
    rbx = t174;

    // 0x142368b22: imul rcx, rbx
    rcx = t175;

    // 0x142368b26: add rcx, rax
    rcx = t176;

    // 0x142368b29: mov rdx, rcx
    rdx = v5813;

    // 0x142368b2c: mov rcx, rax
    rcx = v5801;

    // 0x142368b47: imul rbx, rcx
    rbx = t177;

    // 0x142368b4b: add rax, rbx
    rax = t178;

    // 0x142368b4e: imul rax, r15
    rax = v5837;

    // 0x142368b52: add rdx, rax
    rdx = t179;

    // 0x142368b55: sub rbx, rax
    rbx = t180;

    // 0x142368b58: mov r14, r9
    r14 = v5545;

    // 0x142368b5b: or r14, r10
    r14 = t181;

    // 0x142368b5e: imul rbx, r14
    rbx = t182;

    // 0x142368b62: add rbx, rdx
    rbx = t183;

    // 0x142368b65: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5017;

    // 0x142368b73: mov al, byte ptr [rbp - 1]
    rax = t184;

    // 0x142368b76: mov dl, byte ptr [rbp - 2]
    rdx = t185;

    // 0x142368b79: or al, dl
    rax = t184;

    // 0x142368b8c: or rax, r14
    rax = v5867;

    // 0x142368b99: imul rcx, rax
    rcx = t186;

    // 0x142368ba7: add r10, rcx
    r10 = t187;

    // 0x142368baa: imul r10, qword ptr [rbp - 0xa8]
    r10 = t188;

    // 0x142368bcc: mov rax, qword ptr [rbp - 0x20]
    rax = v3846;

    // 0x142368bd0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3821;

    // 0x142368be9: mov r11, rdx
    r11 = v5983;

    // 0x142368bef: lea r13, [rdx + rax]
    r13 = v5983;

    // 0x142368c14: mov r13, rdx
    r13 = v6044;

    // 0x142368c1e: mov rcx, r13
    rcx = v6062;

    // 0x142368c25: mov rsi, r13
    rsi = v6062;

    // 0x142368c40: mov r12, rdx
    r12 = v6044;

    // 0x142368c4a: mov rcx, r12
    rcx = v6113;

    // 0x142368c51: mov r13, r12
    r13 = v6113;

    // 0x142368c58: shr r13, cl
    r13 = v6128;

    // 0x142368c6f: mov rax, rdx
    rax = v6044;

    // 0x142368c79: mov rcx, rax
    rcx = v6171;

    // 0x142368c80: mov r11, rax
    r11 = v6171;

    // 0x142368cb2: mov rcx, rdx
    rcx = v6236;

    // 0x142368cb9: mov rsi, rdx
    rsi = v6236;

    // 0x142368cef: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x142368cf3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5642;

    // 0x142368d13: mov rax, qword ptr [rbp - 0x20]
    rax = v3846;

    // 0x142368d2e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3168;

    // 0x142368d32: sub rax, rcx
    rax = v6390;

    // 0x142368d35: imul rax, r15
    rax = v6396;

    // 0x142368d39: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3592;

    // 0x142368d40: sub rdx, rcx
    rdx = v6408;

    // 0x142368d46: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6418;

    // 0x142368d4e: add rcx, rdx
    rcx = v6430;

    // 0x142368d54: imul rdx, r9
    rdx = t189;

    // 0x142368d58: add rdx, rcx
    rdx = t190;

    // 0x142368d63: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4516;

    // 0x142368d6b: or rdx, qword ptr [rbp - 0x18]
    rdx = t191;

    // 0x142368d6f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3735;

    // 0x142368d76: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3709;

    // 0x142368d7d: sub rcx, rax
    rcx = t192;

    // 0x142368d80: or rdx, r14
    rdx = t193;

    // 0x142368d83: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5081;

    // 0x142368d87: or rdx, rsi
    rdx = v6505;

    // 0x142368d8a: imul rdx, rcx
    rdx = t194;

    // 0x142368d8e: add rdx, rax
    rdx = t195;

    // 0x142368da5: or rax, r9
    rax = v5545;

    // 0x142368da8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3722;

    // 0x142368daf: mov rcx, rdx
    rcx = v6569;

    // 0x142368db2: mov bl, byte ptr [rbp - 3]
    rbx = t196;

    // 0x142368db5: mov cl, bl
    rcx = t197;

    // 0x142368db7: sub rdx, rcx
    rdx = t198;

    // 0x142368dba: imul rax, rdx
    rax = t199;

    // 0x142368dbe: add rax, rcx
    rax = t200;

    // 0x142368dec: add rcx, rax
    rcx = v6624;

    // 0x142368e01: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5783;

    // 0x142368e05: imul rax, rcx
    rax = t201;

    // 0x142368e1a: imul rdx, rcx
    rdx = t202;

    // 0x142368e28: add rcx, rdx
    rcx = t203;

    // 0x142368e2b: imul rcx, r15
    rcx = v6675;

    // 0x142368e2f: sub rdx, rcx
    rdx = t204;

    // 0x142368e32: mov rsi, rdx
    rsi = v6687;

    // 0x142368e3f: add rdx, rsi
    rdx = t205;

    // 0x142368e42: imul rdx, r14
    rdx = t206;

    // 0x142368e46: add rax, qword ptr [rbp - 0x60]
    rax = t207;

    // 0x142368e4a: add rax, rcx
    rax = t208;

    // 0x142368e4d: add rax, rdx
    rax = t209;

    // 0x142368e5a: add rcx, rax
    rcx = t210;

    // 0x142368e5d: add rcx, rdi
    rcx = t211;

    // 0x142368e67: pop rbp
    rbp = v2057;

    // 0x14048386b: mov rsp, r12
    rsp = v6322;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5773;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v5954;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6458;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6525;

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
    rdx = v6589;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048387b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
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
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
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
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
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
    *(uint8_t*)0x7fff001feecf = t233;
    *(uint8_t*)0x7fff001feece = t234;
    *(uint8_t*)0x7fff001feecd = t235;
    *(uint8_t*)0x7fff001feecc = t236;
    *(uint8_t*)0x7fff001feecb = t237;
    *(uint8_t*)0x7fff001feeca = t238;
    *(uint8_t*)0x7fff001feec9 = t239;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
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
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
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

    // 0x14038eed0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141397fff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14139800d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141398022: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xec;
    *(uint8_t*)0x7fff001fefe6 = 0x6f;
    *(uint8_t*)0x7fff001fefe5 = 0x6b;
    *(uint8_t*)0x7fff001fefe4 = 0x7e;
    *(uint8_t*)0x7fff001fefe3 = 0x1a;
    *(uint8_t*)0x7fff001fefe2 = 0x81;
    *(uint8_t*)0x7fff001fefe1 = 0xe3;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142368131: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142368156: cmp r10, rax
    *(bytes<0>*)<sym> = 0x31ea56592f7d25ad;

    // 0x142368159: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142368169: cmp r10, rax
    *(bytes<0>*)<sym> = 0x31ea56592f7d25ae;

    // 0x14236819d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2883;

    // 0x1423681a4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2842;

    // 0x1423681bc: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x1423681da: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7d4134826416d42b;

    // 0x1423681dd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1423681eb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7d4134826416d42c;

    // 0x142368200: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaf5076f2ebe2c432;

    // 0x142368207: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x142368214: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaf5076f2ebe2c431;

    // 0x142368260: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xec;
    *(uint8_t*)0x7fff001fedf6 = 0x6f;
    *(uint8_t*)0x7fff001fedf5 = 0x6b;
    *(uint8_t*)0x7fff001fedf4 = 0x7e;
    *(uint8_t*)0x7fff001fedf3 = 0x1a;
    *(uint8_t*)0x7fff001fedf2 = 0x81;
    *(uint8_t*)0x7fff001fedf1 = 0xe3;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x142368287: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3149;

    // 0x1423682a1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3168;

    // 0x1423682c8: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142368327: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14236832d: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14236835a: cmp r12, rsi
    *(bytes<0>*)<sym> = v3245;

    // 0x142368382: cmp r8, rsi
    *(bytes<0>*)<sym> = v3276;

    // 0x1423683ab: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423683c2: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x95;
    *(uint8_t*)0x7fff001fed6e = 0x37;
    *(uint8_t*)0x7fff001fed6d = 0x66;
    *(uint8_t*)0x7fff001fed6c = 0x91;
    *(uint8_t*)0x7fff001fed6b = 0xa7;
    *(uint8_t*)0x7fff001fed6a = 0x60;
    *(uint8_t*)0x7fff001fed69 = 0xd9;
    *(uint64_t*)0x7fff001fed68 = v3592;

    // 0x1423683ff: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3656;

    // 0x142368409: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x7e;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xa1;
    *(uint8_t*)0x7fff001fee0c = 0xb6;
    *(uint8_t*)0x7fff001fee0b = 0xf6;
    *(uint8_t*)0x7fff001fee0a = 0xfc;
    *(uint8_t*)0x7fff001fee09 = 0x4d;
    *(uint64_t*)0x7fff001fee08 = v3677;

    // 0x142368411: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v3690;

    // 0x142368431: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t303;
    *(uint8_t*)0x7fff001fed5e = t304;
    *(uint8_t*)0x7fff001fed5d = t305;
    *(uint8_t*)0x7fff001fed5c = t306;
    *(uint8_t*)0x7fff001fed5b = t307;
    *(uint8_t*)0x7fff001fed5a = t308;
    *(uint8_t*)0x7fff001fed59 = t309;
    *(uint64_t*)0x7fff001fed58 = v3709;

    // 0x14236843f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t310;
    *(uint8_t*)0x7fff001fed56 = t311;
    *(uint8_t*)0x7fff001fed55 = t312;
    *(uint8_t*)0x7fff001fed54 = t313;
    *(uint8_t*)0x7fff001fed53 = t314;
    *(uint8_t*)0x7fff001fed52 = t315;
    *(uint8_t*)0x7fff001fed51 = t316;
    *(uint64_t*)0x7fff001fed50 = v3722;

    // 0x14236844d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x10;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x40;
    *(uint8_t*)0x7fff001fed64 = 0xa0;
    *(uint8_t*)0x7fff001fed63 = 0xd5;
    *(uint8_t*)0x7fff001fed62 = 0xd2;
    *(uint8_t*)0x7fff001fed61 = 0xf6;
    *(uint64_t*)0x7fff001fed60 = v3735;

    // 0x14236845f: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142368473: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3612;

    // 0x14236849d: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xa8;
    *(uint8_t*)0x7fff001fed7e = 0xfe;
    *(uint8_t*)0x7fff001fed7d = 0x5f;
    *(uint8_t*)0x7fff001fed7c = 0x67;
    *(uint8_t*)0x7fff001fed7b = 0xfa;
    *(uint8_t*)0x7fff001fed7a = 0xf1;
    *(uint8_t*)0x7fff001fed79 = 0x8;
    *(uint64_t*)0x7fff001fed78 = v3821;

    // 0x1423684b4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x57;
    *(uint8_t*)0x7fff001fee16 = 0x2;
    *(uint8_t*)0x7fff001fee15 = 0x20;
    *(uint8_t*)0x7fff001fee14 = 0x97;
    *(uint8_t*)0x7fff001fee13 = 0x5;
    *(uint8_t*)0x7fff001fee12 = 0x2e;
    *(uint8_t*)0x7fff001fee11 = 0xe5;
    *(uint64_t*)0x7fff001fee10 = v3846;

    // 0x14236856c: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v3978;

    // 0x1423685e6: cmp r10, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x1423685ed: and esi, edi
    *(bytes<0>*)<sym> = t325;

    // 0x1423686de: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xcc;

    // 0x1423686ed: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4516;

    // 0x14236872f: and r8d, ebx
    *(bytes<0>*)<sym> = t326;

    // 0x142368732: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t327;
    *(uint8_t*)0x7fff001fee1e = t328;
    *(uint8_t*)0x7fff001fee1d = t329;
    *(uint8_t*)0x7fff001fee1c = t330;
    *(uint8_t*)0x7fff001fee1b = t331;
    *(uint8_t*)0x7fff001fee1a = t332;
    *(uint8_t*)0x7fff001fee19 = t333;
    *(uint64_t*)0x7fff001fee18 = v4605;

    // 0x1423687f1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xbc;
    *(uint8_t*)0x7fff001feda6 = 0x8f;
    *(uint8_t*)0x7fff001feda5 = 0x15;
    *(uint8_t*)0x7fff001feda4 = 0x46;
    *(uint8_t*)0x7fff001feda3 = 0x67;
    *(uint8_t*)0x7fff001feda2 = 0xb0;
    *(uint8_t*)0x7fff001feda1 = 0x39;
    *(uint64_t*)0x7fff001feda0 = v4834;

    // 0x14236880f: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x64;
    *(uint8_t*)0x7fff001fed9e = 0x2a;
    *(uint8_t*)0x7fff001fed9d = 0x3d;
    *(uint8_t*)0x7fff001fed9c = 0x98;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0xf7;
    *(uint8_t*)0x7fff001fed99 = 0x46;
    *(uint64_t*)0x7fff001fed98 = v4874;

    // 0x142368833: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4915;

    // 0x142368886: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x18;
    *(uint8_t*)0x7fff001fedae = 0x13;
    *(uint8_t*)0x7fff001fedad = 0x1a;
    *(uint8_t*)0x7fff001fedac = 0xea;
    *(uint8_t*)0x7fff001fedab = 0x18;
    *(uint8_t*)0x7fff001fedaa = 0xd8;
    *(uint8_t*)0x7fff001feda9 = 0xac;
    *(uint64_t*)0x7fff001feda8 = v5017;

    // 0x1423688c1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5081;

    // 0x1423688cf: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xac;
    *(uint8_t*)0x7fff001fed96 = 0x72;
    *(uint8_t*)0x7fff001fed95 = 0xc0;
    *(uint8_t*)0x7fff001fed94 = 0x30;
    *(uint8_t*)0x7fff001fed93 = 0xbd;
    *(uint8_t*)0x7fff001fed92 = 0xf3;
    *(uint8_t*)0x7fff001fed91 = 0x4e;
    *(uint64_t*)0x7fff001fed90 = v5112;

    // 0x1423689f7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5454;

    // 0x142368a40: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v5531;

    // 0x142368a44: and r9d, r10d
    *(bytes<0>*)<sym> = t334;

    // 0x142368a85: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t335;
    *(uint8_t*)0x7fff001fee06 = t336;
    *(uint8_t*)0x7fff001fee05 = t337;
    *(uint8_t*)0x7fff001fee04 = t338;
    *(uint8_t*)0x7fff001fee03 = t339;
    *(uint8_t*)0x7fff001fee02 = t340;
    *(uint8_t*)0x7fff001fee01 = t341;
    *(uint64_t*)0x7fff001fee00 = v5642;

    // 0x142368b09: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t342;
    *(uint8_t*)0x7fff001fedfe = t343;
    *(uint8_t*)0x7fff001fedfd = t344;
    *(uint8_t*)0x7fff001fedfc = t345;
    *(uint8_t*)0x7fff001fedfb = t346;
    *(uint8_t*)0x7fff001fedfa = t347;
    *(uint8_t*)0x7fff001fedf9 = t348;
    *(uint64_t*)0x7fff001fedf8 = v5783;

    // 0x142368bfe: cmp r13, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142368cf7: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t349;
    *(uint8_t*)0x7fff001fee46 = t350;
    *(uint8_t*)0x7fff001fee45 = t351;
    *(uint8_t*)0x7fff001fee44 = t352;
    *(uint8_t*)0x7fff001fee43 = t353;
    *(uint8_t*)0x7fff001fee42 = t354;
    *(uint8_t*)0x7fff001fee41 = t355;
    *(uint64_t*)0x7fff001fee40 = v6324;

    // 0x142368cfb: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t356;
    *(uint8_t*)0x7fff001fee4e = t357;
    *(uint8_t*)0x7fff001fee4d = t358;
    *(uint8_t*)0x7fff001fee4c = t359;
    *(uint8_t*)0x7fff001fee4b = t360;
    *(uint8_t*)0x7fff001fee4a = t361;
    *(uint8_t*)0x7fff001fee49 = t362;
    *(uint64_t*)0x7fff001fee48 = v5773;

    // 0x142368d00: mov qword ptr [r12 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t363;
    *(uint8_t*)0x7fff001feeee = t364;
    *(uint8_t*)0x7fff001feeed = t365;
    *(uint8_t*)0x7fff001feeec = t366;
    *(uint8_t*)0x7fff001feeeb = t367;
    *(uint8_t*)0x7fff001feeea = t368;
    *(uint8_t*)0x7fff001feee9 = t369;
    *(uint64_t*)0x7fff001feee8 = v5878;

    // 0x142368d08: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v5954;

    // 0x142368d5b: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t377;
    *(uint8_t*)0x7fff001fef36 = t378;
    *(uint8_t*)0x7fff001fef35 = t379;
    *(uint8_t*)0x7fff001fef34 = t380;
    *(uint8_t*)0x7fff001fef33 = t381;
    *(uint8_t*)0x7fff001fef32 = t382;
    *(uint8_t*)0x7fff001fef31 = t383;
    *(uint64_t*)0x7fff001fef30 = v6458;

    // 0x142368d91: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t384;
    *(uint8_t*)0x7fff001fef46 = t385;
    *(uint8_t*)0x7fff001fef45 = t386;
    *(uint8_t*)0x7fff001fef44 = t387;
    *(uint8_t*)0x7fff001fef43 = t388;
    *(uint8_t*)0x7fff001fef42 = t389;
    *(uint8_t*)0x7fff001fef41 = t390;
    *(uint64_t*)0x7fff001fef40 = v6525;

    // 0x142368dc1: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
    *(uint64_t*)0x7fff001fefb0 = v6589;

    // 0x142368def: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf1;
    *(uint8_t*)0x7fff001fefde = 0x25;
    *(uint8_t*)0x7fff001fefdd = 0xa2;
    *(uint8_t*)0x7fff001fefdc = 0x39;
    *(uint8_t*)0x7fff001fefdb = 0x68;
    *(uint8_t*)0x7fff001fefda = 0x32;
    *(uint8_t*)0x7fff001fefd9 = 0xb5;
    *(uint64_t*)0x7fff001fefd8 = v6632;

    // 0x14048386e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x140483873;

    // 0x14048387b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x14048387f;

    // 0x95376691a760d9e0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t398;
    *(uint8_t*)0x95376691a760d9e0 = t398;

    // 0x95376691a760d9e2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t399;
    *(uint8_t*)0x95376691a760d9e0 = t399;

    // 0x95376691a760d9e4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t400;
    *(uint8_t*)0x95376691a760d9e0 = t400;

    // 0x95376691a760d9e6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t401;
    *(uint8_t*)0x95376691a760d9e0 = t401;

    // 0x95376691a760d9e8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t402;
    *(uint8_t*)0x95376691a760d9e0 = t402;

    // 0x95376691a760d9ea: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t403;
    *(uint8_t*)0x95376691a760d9e0 = t403;

    // 0x95376691a760d9ec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t404;
    *(uint8_t*)0x95376691a760d9e0 = t404;

    // 0x95376691a760d9ee: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t405;
    *(uint8_t*)0x95376691a760d9e0 = t405;

    // 0x95376691a760d9f0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t406;
    *(uint8_t*)0x95376691a760d9e0 = t406;

    // 0x95376691a760d9f2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t407;
    *(uint8_t*)0x95376691a760d9e0 = t407;

    // 0x95376691a760d9f4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t408;
    *(uint8_t*)0x95376691a760d9e0 = t408;

    // 0x95376691a760d9f6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t409;
    *(uint8_t*)0x95376691a760d9e0 = t409;

    // 0x95376691a760d9f8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t410;
    *(uint8_t*)0x95376691a760d9e0 = t410;

    // 0x95376691a760d9fa: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t411;
    *(uint8_t*)0x95376691a760d9e0 = t411;

    // 0x95376691a760d9fc: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t412;
    *(uint8_t*)0x95376691a760d9e0 = t412;

    // 0x95376691a760d9fe: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t413;
    *(uint8_t*)0x95376691a760d9e0 = t413;

    // 0x95376691a760da00: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t414;
    *(uint8_t*)0x95376691a760d9e0 = t414;

    // 0x95376691a760da02: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t415;
    *(uint8_t*)0x95376691a760d9e0 = t415;

    // 0x95376691a760da04: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t416;
    *(uint8_t*)0x95376691a760d9e0 = t416;

    // 0x95376691a760da06: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t417;
    *(uint8_t*)0x95376691a760d9e0 = t417;

    // 0x95376691a760da08: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t418;
    *(uint8_t*)0x95376691a760d9e0 = t418;

    // 0x95376691a760da0a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t419;
    *(uint8_t*)0x95376691a760d9e0 = t419;

    // 0x95376691a760da0c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t420;
    *(uint8_t*)0x95376691a760d9e0 = t420;

    // 0x95376691a760da0e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t421;
    *(uint8_t*)0x95376691a760d9e0 = t421;

    // 0x95376691a760da10: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t422;
    *(uint8_t*)0x95376691a760d9e0 = t422;

    // 0x95376691a760da12: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t423;
    *(uint8_t*)0x95376691a760d9e0 = t423;

    // 0x95376691a760da14: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t424;
    *(uint8_t*)0x95376691a760d9e0 = t424;

    // 0x95376691a760da16: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t425;
    *(uint8_t*)0x95376691a760d9e0 = t425;

    // 0x95376691a760da18: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t426;
    *(uint8_t*)0x95376691a760d9e0 = t426;

    // 0x95376691a760da1a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t427;
    *(uint8_t*)0x95376691a760d9e0 = t427;

    // 0x95376691a760da1c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t428;
    *(uint8_t*)0x95376691a760d9e0 = t428;

    // 0x95376691a760da1e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t429;
    *(uint8_t*)0x95376691a760d9e0 = t429;

    // 0x95376691a760da20: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t430;
    *(uint8_t*)0x95376691a760d9e0 = t430;

    // 0x95376691a760da22: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t431;
    *(uint8_t*)0x95376691a760d9e0 = t431;

    // 0x95376691a760da24: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t432;
    *(uint8_t*)0x95376691a760d9e0 = t432;

    // 0x95376691a760da26: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t433;
    *(uint8_t*)0x95376691a760d9e0 = t433;

    // 0x95376691a760da28: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t434;
    *(uint8_t*)0x95376691a760d9e0 = t434;

    // 0x95376691a760da2a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t435;
    *(uint8_t*)0x95376691a760d9e0 = t435;

    // 0x95376691a760da2c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t436;
    *(uint8_t*)0x95376691a760d9e0 = t436;

    // 0x95376691a760da2e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t437;
    *(uint8_t*)0x95376691a760d9e0 = t437;

    // 0x95376691a760da30: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t438;
    *(uint8_t*)0x95376691a760d9e0 = t438;

    // 0x95376691a760da32: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t439;
    *(uint8_t*)0x95376691a760d9e0 = t439;

    // 0x95376691a760da34: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t440;
    *(uint8_t*)0x95376691a760d9e0 = t440;
```
