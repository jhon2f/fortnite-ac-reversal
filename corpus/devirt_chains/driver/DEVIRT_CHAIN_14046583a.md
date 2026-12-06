# Devirtualized pseudocode — chain driver_14046583a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046583a` |
| seed | `0xe30d200ee895e356` |
| insns_emulated | `3381` |
| expected_insns | `719` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x32760a6bbd5ef619` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 686 |
| raw mem_writes | 6179 |
| stmts after lifting | 1749 |
| constant-only writes before fold | 987 |
| constant-only writes after fold  | 987 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 446 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x32760a6bbd5ee1c9
   rcx = 0x0
   rdx = 0x32760a6bbd5ee1c9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x32760a6bbd5ef61b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3999 ^ v3997)
    t3 = (v4001 * v3997)
    t4 = (v4012 >> 0x3c)
    t5 = (v4021 >> 0x20)
    t6 = (v4023 >> (zext<64>(extract<7:0>(v4014)) & 0x3f))
    t7 = (v4039 ^ v4037)
    t8 = (v4041 * v4037)
    t9 = (v4052 >> 0x3c)
   t10 = (v4061 >> 0x20)
   t11 = (v4063 >> (zext<64>(extract<7:0>(v4054)) & 0x3f))
   t12 = (v4030 ^ v4008)
   t13 = (v4077 * v3997)
   t14 = (v4070 ^ v4048)
   t15 = (v4088 * v4037)
   t16 = (v4095 ^ v4084)
   t17 = (v4106 + v4099)
   t18 = (v4118 ^ v4116)
   t19 = (v4120 * v4116)
   t20 = (v4131 >> 0x3c)
   t21 = (v4140 >> 0x20)
   t22 = (v4142 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t23 = (v4149 ^ v4127)
   t24 = (v4156 * v4116)
   t25 = (v4163 ^ v4084)
   t26 = (v4174 ^ v4167)
   t27 = (v4185 ^ v4183)
   t28 = (v4187 * v4183)
   t29 = (v4198 >> 0x3c)
   t30 = (v4207 >> 0x20)
   t31 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t32 = (v4216 ^ v4194)
   t33 = (v4223 * v4183)
   t34 = (v4230 ^ v4084)
   t35 = (v4241 ^ v4234)
   t36 = (v4243 | v4176)
   t37 = concat(0x0, ((v4262 == 1) ? 0x1 : 0x0))
   t38 = (v4268 ^ v4266)
   t39 = (v4270 * v4266)
   t40 = (v4281 >> 0x3c)
   t41 = (v4290 >> 0x20)
   t42 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t43 = (v4299 ^ v4277)
   t44 = (v4306 * v4266)
   t45 = (v4313 ^ v4084)
   t46 = concat(0x0, ((v4339 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4343)
   t48 = (v4344 * v4108)
   t49 = (v4445 - v4351)
   t50 = (v4455 + v4351)
   t51 = (v4469 ^ v4467)
   t52 = (v4471 * v4467)
   t53 = (v4482 >> 0x3c)
   t54 = (v4491 >> 0x20)
   t55 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t56 = (v4509 ^ v4507)
   t57 = (v4511 * v4507)
   t58 = (v4522 >> 0x3c)
   t59 = (v4531 >> 0x20)
   t60 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t61 = (v4500 ^ v4478)
   t62 = (v4547 * v4467)
   t63 = (v4540 ^ v4518)
   t64 = (v4558 * v4507)
   t65 = (v4565 ^ v4554)
   t66 = (v4576 ^ v4569)
   t67 = (v4587 ^ v4585)
   t68 = (v4589 * v4585)
   t69 = (v4600 >> 0x3c)
   t70 = (v4609 >> 0x20)
   t71 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
   t72 = (v4618 ^ v4596)
   t73 = (v4625 * v4585)
   t74 = (v4632 ^ v4554)
   t75 = (v4643 ^ v4636)
   t76 = (v4654 ^ v4652)
   t77 = (v4656 * v4652)
   t78 = (v4667 >> 0x3c)
   t79 = (v4676 >> 0x20)
   t80 = (v4678 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
   t81 = (v4645 | v4578)
   t82 = (v4685 ^ v4663)
   t83 = (v4699 * v4652)
   t84 = (v4706 ^ v4554)
   t85 = (v4717 ^ v4710)
   t86 = (v4762 - v4459)
   t87 = (v4789 - v4787)
   t88 = -(v4787)
   t89 = (v4719 | v4692)
   t90 = concat(0x0, ((v4836 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4840)
   t92 = (v3482 ^ v4859)
   t93 = (v4861 * v4859)
   t94 = (v4872 >> 0x3c)
   t95 = (v4881 >> 0x20)
   t96 = (v4883 >> (zext<64>(extract<7:0>(v4874)) & 0x3f))
   t97 = (v4890 ^ v4868)
   t98 = (v4897 * v4859)
   t99 = (v4904 ^ v4554)
  t100 = (v4908 - v4459)
  t101 = (v4923 - v4820)
  t102 = (v4939 + v4931)
  t103 = (v4941 * v4841)
  t104 = (v4820 + v4949)
  t105 = (v4799 - v4953)
  t106 = (v4978 ^ v4974)
  t107 = (v4980 * v4974)
  t108 = (v4991 >> 0x3c)
  t109 = (v5000 >> 0x20)
  t110 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
  t111 = (v5016 + v4966)
  t112 = (v5009 ^ v4987)
  t113 = (v5026 * v4974)
  t114 = (v5039 ^ v5037)
  t115 = (v5041 * v5037)
  t116 = (v5052 >> 0x3c)
  t117 = (v5061 >> 0x20)
  t118 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
  t119 = (v5070 ^ v5048)
  t120 = (v5077 * v5037)
  t121 = (v5084 ^ v5033)
  t122 = (v5095 ^ v5088)
  t123 = (v5106 ^ v5104)
  t124 = (v5108 * v5104)
  t125 = (v5119 >> 0x3c)
  t126 = (v5128 >> 0x20)
  t127 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
  t128 = (v5137 ^ v5115)
  t129 = (v5144 * v5104)
  t130 = (v5151 ^ v5033)
  t131 = (v5162 ^ v5155)
  t132 = (v5164 | v5097)
  t133 = concat(extract<63:8>(v5199), ((v5204 == 1) ? 0x1 : 0x0))
  t134 = (v5210 ^ v5208)
  t135 = (v5212 * v5208)
  t136 = (v5223 >> 0x3c)
  t137 = (v5232 >> 0x20)
  t138 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
  t139 = (v5241 ^ v5219)
  t140 = (v5248 * v5208)
  t141 = concat(extract<63:8>(v5199), 0x0)
  t142 = (v5255 ^ v5033)
  t143 = concat(0x0, ((v5288 == 1) ? 0x1 : 0x0))
  t144 = (v4976 ^ v5301)
  t145 = (v5303 * v5301)
  t146 = (v5314 >> 0x3c)
  t147 = (v5323 >> 0x20)
  t148 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
  t149 = (v5332 ^ v5310)
  t150 = (v5339 * v5301)
  t151 = (v5346 ^ v5033)
  t152 = (v5357 - v4459)
  t153 = (v5367 - v4820)
  t154 = (v5375 - v4949)
  t155 = (v5399 + v5391)
  t156 = (v4459 + v5409)
  t157 = (v5419 + v4953)
  t158 = (v5443 + v5435)
  t159 = (v5350 - v5478)
  t160 = (v5521 + v5513)
  t161 = (v5718 - v5720)
  t162 = (v5722 * v5739)
  t163 = (v5757 + v5720)
  t164 = (v5885 * v5895)
  t165 = (v5902 + v5877)
  t166 = (v5730 | v5871)
  t167 = (v5932 - v5934)
  t168 = (v5687 | v5925)
  t169 = (v5944 * v5936)
  t170 = (v5953 + v5934)
  t171 = (v5993 | v5925)
  t172 = (v6000 * v3837)
  t173 = (v6011 - v6007)
  t174 = (v6035 + v6027)
  t175 = (v6070 - v6068)
  t176 = (v6072 * v5739)
  t177 = (v6080 + v6068)
  t178 = (v6243 * v5951)
  t179 = (v6233 - v6251)
  t180 = (v6263 + v6255)
  t181 = (v6285 + v6251)
  t182 = (v6309 + v6301)
  t183 = (v6311 + v5457)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2056)
  t213 = extract<55:48>(v2056)
  t214 = extract<47:40>(v2056)
  t215 = extract<39:32>(v2056)
  t216 = extract<31:24>(v2056)
  t217 = extract<23:16>(v2056)
  t218 = extract<15:8>(v2056)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2055)
  t234 = extract<55:48>(v2055)
  t235 = extract<47:40>(v2055)
  t236 = extract<39:32>(v2055)
  t237 = extract<31:24>(v2055)
  t238 = extract<23:16>(v2055)
  t239 = extract<15:8>(v2055)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v2403)
  t248 = extract<55:48>(v2403)
  t249 = extract<47:40>(v2403)
  t250 = extract<39:32>(v2403)
  t251 = extract<31:24>(v2403)
  t252 = extract<23:16>(v2403)
  t253 = extract<15:8>(v2403)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v3456)
  t269 = extract<55:48>(v3456)
  t270 = extract<47:40>(v3456)
  t271 = extract<39:32>(v3456)
  t272 = extract<31:24>(v3456)
  t273 = extract<23:16>(v3456)
  t274 = extract<15:8>(v3456)
  t275 = extract<63:56>(v3469)
  t276 = extract<55:48>(v3469)
  t277 = extract<47:40>(v3469)
  t278 = extract<39:32>(v3469)
  t279 = extract<31:24>(v3469)
  t280 = extract<23:16>(v3469)
  t281 = extract<15:8>(v3469)
  t282 = extract<63:56>(v3484)
  t283 = extract<55:48>(v3484)
  t284 = extract<47:40>(v3484)
  t285 = extract<39:32>(v3484)
  t286 = extract<31:24>(v3484)
  t287 = extract<23:16>(v3484)
  t288 = extract<15:8>(v3484)
  t289 = extract<63:56>(v3497)
  t290 = extract<55:48>(v3497)
  t291 = extract<47:40>(v3497)
  t292 = extract<39:32>(v3497)
  t293 = extract<31:24>(v3497)
  t294 = extract<23:16>(v3497)
  t295 = extract<15:8>(v3497)
  t296 = extract<63:56>(v3510)
  t297 = extract<55:48>(v3510)
  t298 = extract<47:40>(v3510)
  t299 = extract<39:32>(v3510)
  t300 = extract<31:24>(v3510)
  t301 = extract<23:16>(v3510)
  t302 = extract<15:8>(v3510)
  t303 = extract<63:56>(v3837)
  t304 = extract<55:48>(v3837)
  t305 = extract<47:40>(v3837)
  t306 = extract<39:32>(v3837)
  t307 = extract<31:24>(v3837)
  t308 = extract<23:16>(v3837)
  t309 = extract<15:8>(v3837)
  t310 = (v4317 - v4324)
  t311 = (extract<31:0>(v4341) & extract<31:0>(v4264))
  t312 = (0x1 & extract<31:0>(v4838))
  t313 = extract<63:56>(v4841)
  t314 = extract<55:48>(v4841)
  t315 = extract<47:40>(v4841)
  t316 = extract<39:32>(v4841)
  t317 = extract<31:24>(v4840)
  t318 = extract<23:16>(v4840)
  t319 = extract<15:8>(v4840)
  t320 = extract<63:56>(v4953)
  t321 = extract<55:48>(v4953)
  t322 = extract<47:40>(v4953)
  t323 = extract<39:32>(v4953)
  t324 = extract<31:24>(v4953)
  t325 = extract<23:16>(v4953)
  t326 = extract<15:8>(v4953)
  t327 = (v5266 - v5273)
  t328 = extract<63:56>(v5457)
  t329 = extract<55:48>(v5457)
  t330 = extract<47:40>(v5457)
  t331 = extract<39:32>(v5457)
  t332 = extract<31:24>(v5457)
  t333 = extract<23:16>(v5457)
  t334 = extract<15:8>(v5457)
  t335 = extract<63:56>(v5739)
  t336 = extract<55:48>(v5739)
  t337 = extract<47:40>(v5739)
  t338 = extract<39:32>(v5739)
  t339 = extract<63:56>(v5771)
  t340 = extract<55:48>(v5771)
  t341 = extract<47:40>(v5771)
  t342 = extract<39:32>(v5771)
  t343 = extract<31:24>(v5771)
  t344 = extract<23:16>(v5771)
  t345 = extract<15:8>(v5771)
  t346 = extract<63:56>(v5761)
  t347 = extract<55:48>(v5761)
  t348 = extract<47:40>(v5761)
  t349 = extract<39:32>(v5761)
  t350 = extract<31:24>(v5761)
  t351 = extract<23:16>(v5761)
  t352 = extract<15:8>(v5761)
  t353 = extract<63:56>(v5906)
  t354 = extract<55:48>(v5906)
  t355 = extract<47:40>(v5906)
  t356 = extract<39:32>(v5906)
  t357 = extract<31:24>(v5906)
  t358 = extract<23:16>(v5906)
  t359 = extract<15:8>(v5906)
  t360 = extract<63:56>(v5957)
  t361 = extract<55:48>(v5957)
  t362 = extract<47:40>(v5957)
  t363 = extract<39:32>(v5957)
  t364 = extract<31:24>(v5957)
  t365 = extract<23:16>(v5957)
  t366 = extract<15:8>(v5957)
  t367 = extract<63:56>(v6049)
  t368 = extract<55:48>(v6049)
  t369 = extract<47:40>(v6049)
  t370 = extract<39:32>(v6049)
  t371 = extract<31:24>(v6049)
  t372 = extract<23:16>(v6049)
  t373 = extract<15:8>(v6049)
  t374 = extract<63:56>(v6084)
  t375 = extract<55:48>(v6084)
  t376 = extract<47:40>(v6084)
  t377 = extract<39:32>(v6084)
  t378 = extract<31:24>(v6084)
  t379 = extract<23:16>(v6084)
  t380 = extract<15:8>(v6084)
  t381 = extract<7:0>(v6385)
  t382 = (0x2 * extract<7:0>(v6385))
  t383 = (0x3 * extract<7:0>(v6385))
  t384 = (0x4 * extract<7:0>(v6385))
  t385 = (0x5 * extract<7:0>(v6385))
  t386 = (0x6 * extract<7:0>(v6385))
  t387 = (0x7 * extract<7:0>(v6385))
  t388 = (0x8 * extract<7:0>(v6385))
  t389 = (0x9 * extract<7:0>(v6385))
  t390 = (0xa * extract<7:0>(v6385))
  t391 = (0xb * extract<7:0>(v6385))
  t392 = (0xc * extract<7:0>(v6385))
  t393 = (0xd * extract<7:0>(v6385))
  t394 = (0xe * extract<7:0>(v6385))
  t395 = (0xf * extract<7:0>(v6385))
  t396 = (0x10 * extract<7:0>(v6385))
  t397 = (0x11 * extract<7:0>(v6385))
  t398 = (0x12 * extract<7:0>(v6385))
  t399 = (0x13 * extract<7:0>(v6385))
  t400 = (0x14 * extract<7:0>(v6385))
  t401 = (0x15 * extract<7:0>(v6385))
  t402 = (0x16 * extract<7:0>(v6385))
  t403 = (0x17 * extract<7:0>(v6385))
  t404 = (0x18 * extract<7:0>(v6385))
  t405 = (0x19 * extract<7:0>(v6385))
  t406 = (0x1a * extract<7:0>(v6385))
  t407 = (0x1b * extract<7:0>(v6385))
  t408 = (0x1c * extract<7:0>(v6385))
  t409 = (0x1d * extract<7:0>(v6385))
  t410 = (0x1e * extract<7:0>(v6385))
  t411 = (0x1f * extract<7:0>(v6385))
  t412 = (0x20 * extract<7:0>(v6385))
  t413 = (0x21 * extract<7:0>(v6385))
  t414 = (0x22 * extract<7:0>(v6385))
  t415 = (0x23 * extract<7:0>(v6385))
  t416 = (0x24 * extract<7:0>(v6385))
  t417 = (0x25 * extract<7:0>(v6385))
  t418 = (0x26 * extract<7:0>(v6385))
  t419 = (0x27 * extract<7:0>(v6385))
  t420 = (0x28 * extract<7:0>(v6385))
  t421 = (0x29 * extract<7:0>(v6385))
  t422 = (0x2a * extract<7:0>(v6385))
  t423 = (0x2b * extract<7:0>(v6385))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428f564e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ed1c1c: mov rbp, rsp
    rbp = v2783;

    // 0x141ed1c26: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141ed1c2e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141ed1c36: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141ed1c58: seta bl
    rbx = t1;

    // 0x141ed1c9c: mov rdx, rsi
    rdx = v2918;

    // 0x141ed1cb9: mov rdx, rcx
    rdx = v2805;

    // 0x141ed1cc0: add r15, rdi
    r15 = v2952;

    // 0x141ed1cec: add rcx, rdi
    rcx = v2990;

    // 0x141ed1cf8: mov rcx, r8
    rcx = v2807;

    // 0x141ed1cfb: mov r11, r8
    r11 = v2807;

    // 0x141ed1d08: mov r14, r8
    r14 = v2807;

    // 0x141ed1d16: mov r9, rax
    r9 = v3052;

    // 0x141ed1d24: add r9, r8
    r9 = v3092;

    // 0x141ed1d2e: mov r10, rbx
    r10 = v3104;

    // 0x141ed1d35: add r10, r9
    r10 = v3096;

    // 0x141ed1d45: add r13, r13
    r13 = v3127;

    // 0x141ed1d52: add rsi, r10
    rsi = v3142;

    // 0x141ed1d55: mov rdi, rsi
    rdi = v3144;

    // 0x141ed1d58: sub rsi, r13
    rsi = v3144;

    // 0x141ed1d88: mov rax, rdx
    rax = v2960;

    // 0x141ed1da4: mov rbx, r9
    rbx = v3096;

    // 0x141ed1dc7: mov rcx, r14
    rcx = v3279;

    // 0x141ed1e0e: mov rdx, rcx
    rdx = v3423;

    // 0x141ed1e18: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141ed1e20: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141ed1e2c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141ed1e38: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x141ed1e40: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141ed1e4f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141ed1e5b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141ed1e6a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141ed1e80: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141ed1eae: mov r15, qword ptr [rbp - 0x20]
    r15 = v3250;

    // 0x141ed1ec3: mov rbx, r8
    rbx = v3600;

    // 0x141ed1ecd: mov rcx, rbx
    rcx = v3613;

    // 0x141ed1ed4: mov r10, rbx
    r10 = v3613;

    // 0x141ed1efc: mov rbx, r8
    rbx = v3600;

    // 0x141ed1f06: mov rcx, rbx
    rcx = v3674;

    // 0x141ed1f0d: mov r9, rbx
    r9 = v3674;

    // 0x141ed1f14: shr r9, cl
    r9 = v3689;

    // 0x141ed1f38: mov rbx, r8
    rbx = v3600;

    // 0x141ed1f42: mov rcx, rbx
    rcx = v3741;

    // 0x141ed1f49: mov r13, rbx
    r13 = v3741;

    // 0x141ed1f6d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2807;

    // 0x141ed1f90: add rsi, rax
    rsi = v3547;

    // 0x141ed1f9c: or rcx, r11
    rcx = v3723;

    // 0x141ed1fb3: mov rcx, r8
    rcx = v3881;

    // 0x141ed1fba: mov r11, r8
    r11 = v3881;

    // 0x141ed1fe5: imul rax, rdi
    rax = v3797;

    // 0x141ed1fe9: mov rsi, rax
    rsi = v3949;

    // 0x141ed2004: mov r15, rax
    r15 = v3976;

    // 0x141ed2018: mov r8, r14
    r8 = v3482;

    // 0x141ed201b: xor r8, rdi
    r8 = t2;

    // 0x141ed201e: imul r8, rdi
    r8 = t3;

    // 0x141ed2022: mov rcx, r8
    rcx = v4008;

    // 0x141ed2025: shr rcx, 0x3c
    rcx = t4;

    // 0x141ed2029: mov rax, r8
    rax = v4008;

    // 0x141ed202c: shr rax, 0x20
    rax = t5;

    // 0x141ed2030: shr rax, cl
    rax = t6;

    // 0x141ed203d: mov r10, r14
    r10 = v3482;

    // 0x141ed2040: xor r10, r9
    r10 = t7;

    // 0x141ed2043: imul r10, r9
    r10 = t8;

    // 0x141ed2047: mov rcx, r10
    rcx = v4048;

    // 0x141ed204a: shr rcx, 0x3c
    rcx = t9;

    // 0x141ed204e: mov r11, r10
    r11 = v4048;

    // 0x141ed2051: shr r11, 0x20
    r11 = t10;

    // 0x141ed2055: shr r11, cl
    r11 = t11;

    // 0x141ed2058: xor rax, r8
    rax = t12;

    // 0x141ed205b: imul rax, rdi
    rax = t13;

    // 0x141ed205f: xor r11, r10
    r11 = t14;

    // 0x141ed2062: imul r11, r9
    r11 = t15;

    // 0x141ed2066: xor r11, rax
    r11 = t16;

    // 0x141ed2073: add rdi, r11
    rdi = t17;

    // 0x141ed2080: mov r9, r14
    r9 = v3482;

    // 0x141ed2083: xor r9, r8
    r9 = t18;

    // 0x141ed2086: imul r9, r8
    r9 = t19;

    // 0x141ed208a: mov rcx, r9
    rcx = v4127;

    // 0x141ed208d: shr rcx, 0x3c
    rcx = t20;

    // 0x141ed2091: mov r10, r9
    r10 = v4127;

    // 0x141ed2094: shr r10, 0x20
    r10 = t21;

    // 0x141ed2098: shr r10, cl
    r10 = t22;

    // 0x141ed209b: xor r10, r9
    r10 = t23;

    // 0x141ed209e: imul r10, r8
    r10 = t24;

    // 0x141ed20a2: xor r10, rax
    r10 = t25;

    // 0x141ed20af: xor r8, r10
    r8 = t26;

    // 0x141ed20bc: mov r10, r14
    r10 = v3482;

    // 0x141ed20bf: xor r10, r9
    r10 = t27;

    // 0x141ed20c2: imul r10, r9
    r10 = t28;

    // 0x141ed20c6: mov rcx, r10
    rcx = v4194;

    // 0x141ed20c9: shr rcx, 0x3c
    rcx = t29;

    // 0x141ed20cd: mov r11, r10
    r11 = v4194;

    // 0x141ed20d0: shr r11, 0x20
    r11 = t30;

    // 0x141ed20d4: shr r11, cl
    r11 = t31;

    // 0x141ed20d7: xor r11, r10
    r11 = t32;

    // 0x141ed20da: imul r11, r9
    r11 = t33;

    // 0x141ed20de: xor r11, rax
    r11 = t34;

    // 0x141ed20eb: xor rcx, r11
    rcx = t35;

    // 0x141ed20f0: or rcx, r8
    rcx = t36;

    // 0x141ed20f3: sete bl
    rbx = t37;

    // 0x141ed2100: mov r9, r14
    r9 = v3482;

    // 0x141ed2103: xor r9, r8
    r9 = t38;

    // 0x141ed2106: imul r9, r8
    r9 = t39;

    // 0x141ed210a: mov rcx, r9
    rcx = v4277;

    // 0x141ed210d: shr rcx, 0x3c
    rcx = t40;

    // 0x141ed2111: mov r10, r9
    r10 = v4277;

    // 0x141ed2114: shr r10, 0x20
    r10 = t41;

    // 0x141ed2118: shr r10, cl
    r10 = t42;

    // 0x141ed211b: xor r10, r9
    r10 = t43;

    // 0x141ed211e: imul r10, r8
    r10 = t44;

    // 0x141ed2122: xor r10, rax
    r10 = t45;

    // 0x141ed2134: sete cl
    rcx = t46;

    // 0x141ed2137: and ecx, ebx
    rcx = t47;

    // 0x141ed2139: imul rcx, rdi
    rcx = t48;

    // 0x141ed2149: mov r9, qword ptr [rbp - 8]
    r9 = v2809;

    // 0x141ed2178: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3020;

    // 0x141ed2183: mov rbx, r9
    rbx = v4364;

    // 0x141ed2196: sub rsi, rcx
    rsi = t49;

    // 0x141ed2199: imul rsi, rdi
    rsi = v4447;

    // 0x141ed219d: add rsi, rcx
    rsi = t50;

    // 0x141ed21aa: mov r9, r14
    r9 = v3482;

    // 0x141ed21ad: xor r9, rdi
    r9 = t51;

    // 0x141ed21b0: imul r9, rdi
    r9 = t52;

    // 0x141ed21b4: mov rcx, r9
    rcx = v4478;

    // 0x141ed21b7: shr rcx, 0x3c
    rcx = t53;

    // 0x141ed21bb: mov r8, r9
    r8 = v4478;

    // 0x141ed21be: shr r8, 0x20
    r8 = t54;

    // 0x141ed21c2: shr r8, cl
    r8 = t55;

    // 0x141ed21cf: mov r11, r14
    r11 = v3482;

    // 0x141ed21d2: xor r11, r10
    r11 = t56;

    // 0x141ed21d5: imul r11, r10
    r11 = t57;

    // 0x141ed21d9: mov rcx, r11
    rcx = v4518;

    // 0x141ed21dc: shr rcx, 0x3c
    rcx = t58;

    // 0x141ed21e0: mov r13, r11
    r13 = v4518;

    // 0x141ed21e3: shr r13, 0x20
    r13 = t59;

    // 0x141ed21e7: shr r13, cl
    r13 = t60;

    // 0x141ed21ea: xor r8, r9
    r8 = t61;

    // 0x141ed21ed: imul r8, rdi
    r8 = t62;

    // 0x141ed21f1: xor r13, r11
    r13 = t63;

    // 0x141ed21f4: imul r13, r10
    r13 = t64;

    // 0x141ed21f8: xor r13, r8
    r13 = t65;

    // 0x141ed2205: xor r9, r13
    r9 = t66;

    // 0x141ed2212: mov r10, r14
    r10 = v3482;

    // 0x141ed2215: xor r10, rdi
    r10 = t67;

    // 0x141ed2218: imul r10, rdi
    r10 = t68;

    // 0x141ed221c: mov rcx, r10
    rcx = v4596;

    // 0x141ed221f: shr rcx, 0x3c
    rcx = t69;

    // 0x141ed2223: mov r11, r10
    r11 = v4596;

    // 0x141ed2226: shr r11, 0x20
    r11 = t70;

    // 0x141ed222a: shr r11, cl
    r11 = t71;

    // 0x141ed222d: xor r11, r10
    r11 = t72;

    // 0x141ed2230: imul r11, rdi
    r11 = t73;

    // 0x141ed2234: xor r11, r8
    r11 = t74;

    // 0x141ed2241: xor rdi, r11
    rdi = t75;

    // 0x141ed224e: mov r11, r14
    r11 = v3482;

    // 0x141ed2251: xor r11, r10
    r11 = t76;

    // 0x141ed2254: imul r11, r10
    r11 = t77;

    // 0x141ed2258: mov rcx, r11
    rcx = v4663;

    // 0x141ed225b: shr rcx, 0x3c
    rcx = t78;

    // 0x141ed225f: mov r13, r11
    r13 = v4663;

    // 0x141ed2262: shr r13, 0x20
    r13 = t79;

    // 0x141ed2266: shr r13, cl
    r13 = t80;

    // 0x141ed2269: or rdi, r9
    rdi = t81;

    // 0x141ed226c: xor r13, r11
    r13 = t82;

    // 0x141ed226f: imul r13, r10
    r13 = t83;

    // 0x141ed2273: xor r13, r8
    r13 = t84;

    // 0x141ed2280: xor rcx, r13
    rcx = t85;

    // 0x141ed22a2: sub r15, rsi
    r15 = t86;

    // 0x141ed22ab: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2853;

    // 0x141ed22b1: lea r11, [rsi + r15]
    r11 = v4459;

    // 0x141ed22bf: sub r10, r11
    r10 = t87;

    // 0x141ed22c2: neg r11
    r11 = t88;

    // 0x141ed22cc: imul r10, rax
    r10 = v4791;

    // 0x141ed22d2: or rcx, rdi
    rcx = t89;

    // 0x141ed22d5: sete al
    rax = t90;

    // 0x141ed22d8: and edx, eax
    rdx = t91;

    // 0x141ed22e8: xor r14, rax
    r14 = t92;

    // 0x141ed22eb: imul r14, rax
    r14 = t93;

    // 0x141ed22ef: mov rcx, r14
    rcx = v4868;

    // 0x141ed22f2: shr rcx, 0x3c
    rcx = t94;

    // 0x141ed22f6: mov r13, r14
    r13 = v4868;

    // 0x141ed22f9: shr r13, 0x20
    r13 = t95;

    // 0x141ed22fd: shr r13, cl
    r13 = t96;

    // 0x141ed2300: xor r13, r14
    r13 = t97;

    // 0x141ed2303: imul r13, rax
    r13 = t98;

    // 0x141ed2307: xor r13, r8
    r13 = t99;

    // 0x141ed230a: sub r13, rsi
    r13 = t100;

    // 0x141ed230d: sub r13, r15
    r13 = v4915;

    // 0x141ed2310: sub r13, r10
    r13 = t101;

    // 0x141ed231d: add r9, r13
    r9 = t102;

    // 0x141ed2320: imul r9, rdx
    r9 = t103;

    // 0x141ed2324: lea rax, [r10 + r9]
    rax = t104;

    // 0x141ed232c: sub r11, rax
    r11 = t105;

    // 0x141ed2339: mov r12, qword ptr [rbp - 0x30]
    r12 = v3497;

    // 0x141ed233d: mov rax, r12
    rax = v4976;

    // 0x141ed2340: xor rax, r8
    rax = t106;

    // 0x141ed2343: imul rax, r8
    rax = t107;

    // 0x141ed2347: mov rcx, rax
    rcx = v4987;

    // 0x141ed234a: shr rcx, 0x3c
    rcx = t108;

    // 0x141ed234e: mov rdx, rax
    rdx = v4987;

    // 0x141ed2351: shr rdx, 0x20
    rdx = t109;

    // 0x141ed2355: shr rdx, cl
    rdx = t110;

    // 0x141ed2362: add rdi, r11
    rdi = t111;

    // 0x141ed2365: xor rdx, rax
    rdx = t112;

    // 0x141ed2368: imul rdx, r8
    rdx = t113;

    // 0x141ed2376: mov r8, r12
    r8 = v4976;

    // 0x141ed2379: xor r8, rax
    r8 = t114;

    // 0x141ed237c: imul r8, rax
    r8 = t115;

    // 0x141ed2380: mov rcx, r8
    rcx = v5048;

    // 0x141ed2383: shr rcx, 0x3c
    rcx = t116;

    // 0x141ed2387: mov r11, r8
    r11 = v5048;

    // 0x141ed238a: shr r11, 0x20
    r11 = t117;

    // 0x141ed238e: shr r11, cl
    r11 = t118;

    // 0x141ed2391: xor r11, r8
    r11 = t119;

    // 0x141ed2394: imul r11, rax
    r11 = t120;

    // 0x141ed2398: xor r11, rdx
    r11 = t121;

    // 0x141ed23a5: xor r8, r11
    r8 = t122;

    // 0x141ed23b2: mov r14, r12
    r14 = v4976;

    // 0x141ed23b5: xor r14, rax
    r14 = t123;

    // 0x141ed23b8: imul r14, rax
    r14 = t124;

    // 0x141ed23bc: mov rcx, r14
    rcx = v5115;

    // 0x141ed23bf: shr rcx, 0x3c
    rcx = t125;

    // 0x141ed23c3: mov r11, r14
    r11 = v5115;

    // 0x141ed23c6: shr r11, 0x20
    r11 = t126;

    // 0x141ed23ca: shr r11, cl
    r11 = t127;

    // 0x141ed23cd: xor r11, r14
    r11 = t128;

    // 0x141ed23d0: imul r11, rax
    r11 = t129;

    // 0x141ed23d4: xor r11, rdx
    r11 = t130;

    // 0x141ed23e1: xor rax, r11
    rax = t131;

    // 0x141ed23f7: or rax, r8
    rax = t132;

    // 0x141ed23fa: sete al
    rax = t133;

    // 0x141ed2407: mov r11, r12
    r11 = v4976;

    // 0x141ed240a: xor r11, r8
    r11 = t134;

    // 0x141ed240d: imul r11, r8
    r11 = t135;

    // 0x141ed2411: mov rcx, r11
    rcx = v5219;

    // 0x141ed2414: shr rcx, 0x3c
    rcx = t136;

    // 0x141ed2418: mov r14, r11
    r14 = v5219;

    // 0x141ed241b: shr r14, 0x20
    r14 = t137;

    // 0x141ed241f: shr r14, cl
    r14 = t138;

    // 0x141ed2422: xor r14, r11
    r14 = t139;

    // 0x141ed2425: imul r14, r8
    r14 = t140;

    // 0x141ed2429: and al, bl
    rax = t141;

    // 0x141ed242b: xor r14, rdx
    r14 = t142;

    // 0x141ed243e: sete r13b
    r13 = t143;

    // 0x141ed2452: xor r12, rax
    r12 = t144;

    // 0x141ed2455: imul r12, rax
    r12 = t145;

    // 0x141ed2459: mov rcx, r12
    rcx = v5310;

    // 0x141ed245c: shr rcx, 0x3c
    rcx = t146;

    // 0x141ed2460: mov r8, r12
    r8 = v5310;

    // 0x141ed2463: shr r8, 0x20
    r8 = t147;

    // 0x141ed2467: shr r8, cl
    r8 = t148;

    // 0x141ed246a: xor r8, r12
    r8 = t149;

    // 0x141ed246d: imul r8, rax
    r8 = t150;

    // 0x141ed2471: xor r8, rdx
    r8 = t151;

    // 0x141ed2474: mov rax, r8
    rax = v5350;

    // 0x141ed2477: sub rax, rsi
    rax = t152;

    // 0x141ed247a: sub rax, r15
    rax = v5359;

    // 0x141ed247d: sub rax, r10
    rax = t153;

    // 0x141ed2480: sub rax, r9
    rax = t154;

    // 0x141ed2483: sub rax, rdi
    rax = v5383;

    // 0x141ed2490: add rdx, rax
    rdx = t155;

    // 0x141ed2493: mov r12, qword ptr [rbp - 0x68]
    r12 = v3443;

    // 0x141ed2497: add rsi, r12
    rsi = t156;

    // 0x141ed249a: add rsi, r15
    rsi = v5411;

    // 0x141ed249d: add rsi, qword ptr [rbp - 0x70]
    rsi = t157;

    // 0x141ed24a1: add rsi, rdi
    rsi = v5427;

    // 0x141ed24ae: add rax, rsi
    rax = t158;

    // 0x141ed24b5: add rax, rdx
    rax = v5445;

    // 0x141ed24c6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x141ed24cd: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5182;

    // 0x141ed24d9: sub r8, rcx
    r8 = t159;

    // 0x141ed24dc: sub r8, rax
    r8 = v5505;

    // 0x141ed24e9: add r10, r8
    r10 = t160;

    // 0x141ed24f6: mov rax, qword ptr [rbp - 8]
    rax = v2809;

    // 0x141ed2514: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2894;

    // 0x141ed2518: or rcx, rax
    rcx = v5557;

    // 0x141ed251b: or rax, qword ptr [rbp - 0x20]
    rax = v4374;

    // 0x141ed251f: mov r14, qword ptr [rbp - 0x28]
    r14 = v4749;

    // 0x141ed2523: or rax, r14
    rax = v5580;

    // 0x141ed2526: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3229;

    // 0x141ed2556: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4427;

    // 0x141ed255a: imul r15, rdx
    r15 = v5634;

    // 0x141ed2573: or r14, rdi
    r14 = v5488;

    // 0x141ed2576: or r14, rdx
    r14 = v5642;

    // 0x141ed2579: or r14, r13
    r14 = v5680;

    // 0x141ed2584: mov r11, r13
    r11 = v5294;

    // 0x141ed2587: or r11, rdi
    r11 = v5488;

    // 0x141ed258a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3456;

    // 0x141ed2591: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3469;

    // 0x141ed2598: sub rdx, r10
    rdx = t161;

    // 0x141ed259b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4841;

    // 0x141ed259f: or rcx, rdi
    rcx = v5730;

    // 0x141ed25a2: or rcx, r11
    rcx = v5732;

    // 0x141ed25a9: imul rdx, rcx
    rdx = t162;

    // 0x141ed25ad: add rdx, r10
    rdx = t163;

    // 0x141ed25b0: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x141ed25b7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5457;

    // 0x141ed25d2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2807;

    // 0x141ed25e8: mov r10, rax
    r10 = v5805;

    // 0x141ed25ef: add r10, r13
    r10 = v5801;

    // 0x141ed25fe: add rbx, qword ptr [rbp - 0x88]
    rbx = v3976;

    // 0x141ed2605: add rbx, rax
    rbx = v5835;

    // 0x141ed2613: add rcx, rax
    rcx = v5825;

    // 0x141ed2616: mov r13, qword ptr [rbp - 0x80]
    r13 = v4807;

    // 0x141ed261a: imul rbx, r13
    rbx = v5851;

    // 0x141ed261e: add r10, rbx
    r10 = v5873;

    // 0x141ed2624: mov rax, r11
    rax = v5711;

    // 0x141ed2627: or rax, rdi
    rax = v5730;

    // 0x141ed262a: imul rcx, rax
    rcx = t164;

    // 0x141ed262e: add rcx, r10
    rcx = t165;

    // 0x141ed2639: or rdi, r13
    rdi = t166;

    // 0x141ed263c: mov rax, qword ptr [rbp - 0xd8]
    rax = v3484;

    // 0x141ed2643: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3523;

    // 0x141ed264a: sub rax, rcx
    rax = t167;

    // 0x141ed264d: or r14, rdi
    r14 = t168;

    // 0x141ed2650: mov r10, rdi
    r10 = v5925;

    // 0x141ed2653: imul r14, rax
    r14 = t169;

    // 0x141ed2657: add r14, rcx
    r14 = t170;

    // 0x141ed267d: or rcx, qword ptr [rbp - 0x20]
    rcx = v5991;

    // 0x141ed2681: or rcx, rdi
    rcx = t171;

    // 0x141ed2684: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t172;

    // 0x141ed268c: add r8, qword ptr [rbp - 0xb0]
    r8 = v5535;

    // 0x141ed2693: add rax, rcx
    rax = v6007;

    // 0x141ed2696: sub r8, rcx
    r8 = t173;

    // 0x141ed26a3: add rcx, r8
    rcx = t174;

    // 0x141ed26aa: add rcx, rax
    rcx = v6019;

    // 0x141ed26b5: mov rax, qword ptr [rbp - 0xb8]
    rax = v3423;

    // 0x141ed26bc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3510;

    // 0x141ed26c3: sub rcx, rax
    rcx = t175;

    // 0x141ed26c6: imul rcx, qword ptr [rbp - 0x50]
    rcx = t176;

    // 0x141ed26cb: add rcx, rax
    rcx = t177;

    // 0x141ed26d6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5591;

    // 0x141ed26da: sub rcx, r9
    rcx = v6103;

    // 0x141ed26ea: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x141ed26f1: add rsi, r9
    rsi = v6125;

    // 0x141ed2705: add rcx, rax
    rcx = v6143;

    // 0x141ed2710: mov rax, qword ptr [rbp - 0x68]
    rax = v3443;

    // 0x141ed2717: mov rsi, rdx
    rsi = v6123;

    // 0x141ed271a: add rax, qword ptr [rbp - 0x30]
    rax = v6176;

    // 0x141ed271e: mov rcx, rax
    rcx = v6186;

    // 0x141ed272e: add rax, qword ptr [rbp - 0x28]
    rax = v6198;

    // 0x141ed2744: imul rax, qword ptr [rbp - 0x18]
    rax = v6225;

    // 0x141ed2749: mov rdi, qword ptr [rbp - 8]
    rdi = v5658;

    // 0x141ed274d: sub r15, rdi
    r15 = v5644;

    // 0x141ed275d: imul rcx, r10
    rcx = t178;

    // 0x141ed2761: sub r15, rcx
    r15 = t179;

    // 0x141ed276e: add rdx, r15
    rdx = t180;

    // 0x141ed2778: add rax, rdi
    rax = v6277;

    // 0x141ed277b: add rax, rcx
    rax = t181;

    // 0x141ed277e: add rax, rdx
    rax = v6293;

    // 0x141ed278b: add rcx, rax
    rcx = t182;

    // 0x141ed278e: add rcx, qword ptr [rbp - 0x10]
    rcx = t183;

    // 0x141ed2799: pop rbp
    rbp = v2057;

    // 0x140405036: mov rsp, r12
    rsp = v5769;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5761;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5906;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5957;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6049;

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
    rdx = v6084;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140405046: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee77 = t191;
    *(uint8_t*)0x7fff001fee76 = t192;
    *(uint8_t*)0x7fff001fee75 = t193;
    *(uint8_t*)0x7fff001fee74 = t194;
    *(uint8_t*)0x7fff001fee73 = t195;
    *(uint8_t*)0x7fff001fee72 = t196;
    *(uint8_t*)0x7fff001fee71 = t197;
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
    *(uint8_t*)0x7fff001fee97 = t198;
    *(uint8_t*)0x7fff001fee96 = t199;
    *(uint8_t*)0x7fff001fee95 = t200;
    *(uint8_t*)0x7fff001fee94 = t201;
    *(uint8_t*)0x7fff001fee93 = t202;
    *(uint8_t*)0x7fff001fee92 = t203;
    *(uint8_t*)0x7fff001fee91 = t204;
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
    *(uint8_t*)0x7fff001feecf = t205;
    *(uint8_t*)0x7fff001feece = t206;
    *(uint8_t*)0x7fff001feecd = t207;
    *(uint8_t*)0x7fff001feecc = t208;
    *(uint8_t*)0x7fff001feecb = t209;
    *(uint8_t*)0x7fff001feeca = t210;
    *(uint8_t*)0x7fff001feec9 = t211;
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
    *(uint8_t*)0x7fff001fee27 = t212;
    *(uint8_t*)0x7fff001fee26 = t213;
    *(uint8_t*)0x7fff001fee25 = t214;
    *(uint8_t*)0x7fff001fee24 = t215;
    *(uint8_t*)0x7fff001fee23 = t216;
    *(uint8_t*)0x7fff001fee22 = t217;
    *(uint8_t*)0x7fff001fee21 = t218;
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
    *(uint8_t*)0x7fff001fef2f = t219;
    *(uint8_t*)0x7fff001fef2e = t220;
    *(uint8_t*)0x7fff001fef2d = t221;
    *(uint8_t*)0x7fff001fef2c = t222;
    *(uint8_t*)0x7fff001fef2b = t223;
    *(uint8_t*)0x7fff001fef2a = t224;
    *(uint8_t*)0x7fff001fef29 = t225;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t226;
    *(uint8_t*)0x7fff001fef3e = t227;
    *(uint8_t*)0x7fff001fef3d = t228;
    *(uint8_t*)0x7fff001fef3c = t229;
    *(uint8_t*)0x7fff001fef3b = t230;
    *(uint8_t*)0x7fff001fef3a = t231;
    *(uint8_t*)0x7fff001fef39 = t232;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t233;
    *(uint8_t*)0x7fff001fef46 = t234;
    *(uint8_t*)0x7fff001fef45 = t235;
    *(uint8_t*)0x7fff001fef44 = t236;
    *(uint8_t*)0x7fff001fef43 = t237;
    *(uint8_t*)0x7fff001fef42 = t238;
    *(uint8_t*)0x7fff001fef41 = t239;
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
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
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
    *(uint8_t*)0x7fff001fef97 = t247;
    *(uint8_t*)0x7fff001fef96 = t248;
    *(uint8_t*)0x7fff001fef95 = t249;
    *(uint8_t*)0x7fff001fef94 = t250;
    *(uint8_t*)0x7fff001fef93 = t251;
    *(uint8_t*)0x7fff001fef92 = t252;
    *(uint8_t*)0x7fff001fef91 = t253;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t254;
    *(uint8_t*)0x7fff001fef9e = t255;
    *(uint8_t*)0x7fff001fef9d = t256;
    *(uint8_t*)0x7fff001fef9c = t257;
    *(uint8_t*)0x7fff001fef9b = t258;
    *(uint8_t*)0x7fff001fef9a = t259;
    *(uint8_t*)0x7fff001fef99 = t260;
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
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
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

    // 0x140465851: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428f565f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428f566d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1428f5682: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141ed1c1b: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ed1c55: cmp r9, rax
    *(bytes<0>*)<sym> = 0xeeb9a87a6ca7b9f4;

    // 0x141ed1c6a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x96b0aeac8415222;

    // 0x141ed1c70: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2853;

    // 0x141ed1c80: cmp r9, rax
    *(bytes<0>*)<sym> = 0x96b0aeac8415221;

    // 0x141ed1c83: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2809;

    // 0x141ed1c8a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2894;

    // 0x141ed1cbc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141ed1cef: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3020;

    // 0x141ed1d0b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x141ed1d8e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3229;

    // 0x141ed1da0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3250;

    // 0x141ed1dd1: cmp r8, rbx
    *(bytes<0>*)<sym> = v3092;

    // 0x141ed1dd8: cmp r14, rbx
    *(bytes<0>*)<sym> = v3279;

    // 0x141ed1df3: cmp rdi, r10
    *(bytes<0>*)<sym> = v3295;

    // 0x141ed1dfc: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed1e11: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x32;
    *(uint8_t*)0x7fff001fed7e = 0x76;
    *(uint8_t*)0x7fff001fed7d = 0xa;
    *(uint8_t*)0x7fff001fed7c = 0x6b;
    *(uint8_t*)0x7fff001fed7b = 0xbd;
    *(uint8_t*)0x7fff001fed7a = 0x5e;
    *(uint8_t*)0x7fff001fed79 = 0xe1;
    *(uint64_t*)0x7fff001fed78 = v3423;

    // 0x141ed1e1c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb0;
    *(uint8_t*)0x7fff001fedce = 0x38;
    *(uint8_t*)0x7fff001fedcd = 0x39;
    *(uint8_t*)0x7fff001fedcc = 0xa1;
    *(uint8_t*)0x7fff001fedcb = 0xe2;
    *(uint8_t*)0x7fff001fedca = 0x8a;
    *(uint8_t*)0x7fff001fedc9 = 0xbe;
    *(uint64_t*)0x7fff001fedc8 = v3443;

    // 0x141ed1e25: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t268;
    *(uint8_t*)0x7fff001fed6e = t269;
    *(uint8_t*)0x7fff001fed6d = t270;
    *(uint8_t*)0x7fff001fed6c = t271;
    *(uint8_t*)0x7fff001fed6b = t272;
    *(uint8_t*)0x7fff001fed6a = t273;
    *(uint8_t*)0x7fff001fed69 = t274;
    *(uint64_t*)0x7fff001fed68 = v3456;

    // 0x141ed1e31: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t275;
    *(uint8_t*)0x7fff001fed76 = t276;
    *(uint8_t*)0x7fff001fed75 = t277;
    *(uint8_t*)0x7fff001fed74 = t278;
    *(uint8_t*)0x7fff001fed73 = t279;
    *(uint8_t*)0x7fff001fed72 = t280;
    *(uint8_t*)0x7fff001fed71 = t281;
    *(uint64_t*)0x7fff001fed70 = v3469;

    // 0x141ed1e48: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t282;
    *(uint8_t*)0x7fff001fed5e = t283;
    *(uint8_t*)0x7fff001fed5d = t284;
    *(uint8_t*)0x7fff001fed5c = t285;
    *(uint8_t*)0x7fff001fed5b = t286;
    *(uint8_t*)0x7fff001fed5a = t287;
    *(uint8_t*)0x7fff001fed59 = t288;
    *(uint64_t*)0x7fff001fed58 = v3484;

    // 0x141ed1e57: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t289;
    *(uint8_t*)0x7fff001fee06 = t290;
    *(uint8_t*)0x7fff001fee05 = t291;
    *(uint8_t*)0x7fff001fee04 = t292;
    *(uint8_t*)0x7fff001fee03 = t293;
    *(uint8_t*)0x7fff001fee02 = t294;
    *(uint8_t*)0x7fff001fee01 = t295;
    *(uint64_t*)0x7fff001fee00 = v3497;

    // 0x141ed1e63: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t296;
    *(uint8_t*)0x7fff001fed56 = t297;
    *(uint8_t*)0x7fff001fed55 = t298;
    *(uint8_t*)0x7fff001fed54 = t299;
    *(uint8_t*)0x7fff001fed53 = t300;
    *(uint8_t*)0x7fff001fed52 = t301;
    *(uint8_t*)0x7fff001fed51 = t302;
    *(uint64_t*)0x7fff001fed50 = v3510;

    // 0x141ed1e72: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141ed1e79: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x52;
    *(uint8_t*)0x7fff001fed66 = 0xdc;
    *(uint8_t*)0x7fff001fed65 = 0x80;
    *(uint8_t*)0x7fff001fed64 = 0x57;
    *(uint8_t*)0x7fff001fed63 = 0xcc;
    *(uint8_t*)0x7fff001fed62 = 0xc;
    *(uint8_t*)0x7fff001fed61 = 0x8f;
    *(uint64_t*)0x7fff001fed60 = v3523;

    // 0x141ed1f74: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3807;

    // 0x141ed1f89: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3822;

    // 0x141ed1f93: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t303;
    *(uint8_t*)0x7fff001fed8e = t304;
    *(uint8_t*)0x7fff001fed8d = t305;
    *(uint8_t*)0x7fff001fed8c = t306;
    *(uint8_t*)0x7fff001fed8b = t307;
    *(uint8_t*)0x7fff001fed8a = t308;
    *(uint8_t*)0x7fff001fed89 = t309;
    *(uint64_t*)0x7fff001fed88 = v3837;

    // 0x141ed1fd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed1fec: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x32;
    *(uint8_t*)0x7fff001feda6 = 0x76;
    *(uint8_t*)0x7fff001feda5 = 0xa;
    *(uint8_t*)0x7fff001feda4 = 0x6a;
    *(uint8_t*)0x7fff001feda3 = 0x7d;
    *(uint8_t*)0x7fff001feda2 = 0x4d;
    *(uint8_t*)0x7fff001feda1 = 0xcc;
    *(uint64_t*)0x7fff001feda0 = v3949;

    // 0x141ed2007: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x11;
    *(uint8_t*)0x7fff001feda9 = 0x14;
    *(uint64_t*)0x7fff001feda8 = v3976;

    // 0x141ed2131: cmp r10, rax
    *(bytes<0>*)<sym> = t310;

    // 0x141ed2137: and ecx, ebx
    *(bytes<0>*)<sym> = t311;

    // 0x141ed214d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x245c3b5cd50c3db9;

    // 0x141ed2154: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4374;

    // 0x141ed2164: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x245c3b5cd50c3dba;

    // 0x141ed217c: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x32;
    *(uint8_t*)0x7fff001ff00e = 0x76;
    *(uint8_t*)0x7fff001ff00d = 0xa;
    *(uint8_t*)0x7fff001ff00c = 0x6b;
    *(uint8_t*)0x7fff001ff00b = 0xbd;
    *(uint8_t*)0x7fff001ff00a = 0x5e;
    *(uint8_t*)0x7fff001ff009 = 0xe1;
    *(uint64_t*)0x7fff001ff008 = v4406;

    // 0x141ed2188: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4427;

    // 0x141ed228a: mov dword ptr [rbp - 0x54], r9d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141ed2294: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4749;

    // 0x141ed22c8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4807;

    // 0x141ed22d8: and edx, eax
    *(bytes<0>*)<sym> = t312;

    // 0x141ed22da: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t313;
    *(uint8_t*)0x7fff001fedfe = t314;
    *(uint8_t*)0x7fff001fedfd = t315;
    *(uint8_t*)0x7fff001fedfc = t316;
    *(uint8_t*)0x7fff001fedfb = t317;
    *(uint8_t*)0x7fff001fedfa = t318;
    *(uint8_t*)0x7fff001fedf9 = t319;
    *(uint64_t*)0x7fff001fedf8 = v4841;

    // 0x141ed2328: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t320;
    *(uint8_t*)0x7fff001fedc6 = t321;
    *(uint8_t*)0x7fff001fedc5 = t322;
    *(uint8_t*)0x7fff001fedc4 = t323;
    *(uint8_t*)0x7fff001fedc3 = t324;
    *(uint8_t*)0x7fff001fedc2 = t325;
    *(uint8_t*)0x7fff001fedc1 = t326;
    *(uint64_t*)0x7fff001fedc0 = v4953;

    // 0x141ed23ef: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5182;

    // 0x141ed243b: cmp r14, rcx
    *(bytes<0>*)<sym> = t327;

    // 0x141ed24b8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
    *(uint64_t*)0x7fff001fee20 = v5457;

    // 0x141ed24d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5490;

    // 0x141ed252d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xbf;
    *(uint8_t*)0x7fff001fedee = 0x96;
    *(uint8_t*)0x7fff001feded = 0x4b;
    *(uint8_t*)0x7fff001fedec = 0x9d;
    *(uint8_t*)0x7fff001fedeb = 0xb7;
    *(uint8_t*)0x7fff001fedea = 0xa1;
    *(uint8_t*)0x7fff001fede9 = 0x64;
    *(uint64_t*)0x7fff001fede8 = v5591;

    // 0x141ed256f: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5658;

    // 0x141ed2580: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5694;

    // 0x141ed25a5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t335;
    *(uint8_t*)0x7fff001fede6 = t336;
    *(uint8_t*)0x7fff001fede5 = t337;
    *(uint8_t*)0x7fff001fede4 = t338;
    *(uint8_t*)0x7fff001fede3 = t317;
    *(uint8_t*)0x7fff001fede2 = t318;
    *(uint8_t*)0x7fff001fede1 = t319;
    *(uint64_t*)0x7fff001fede0 = v5739;

    // 0x141ed25bb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t339;
    *(uint8_t*)0x7fff001fee46 = t340;
    *(uint8_t*)0x7fff001fee45 = t341;
    *(uint8_t*)0x7fff001fee44 = t342;
    *(uint8_t*)0x7fff001fee43 = t343;
    *(uint8_t*)0x7fff001fee42 = t344;
    *(uint8_t*)0x7fff001fee41 = t345;
    *(uint64_t*)0x7fff001fee40 = v5771;

    // 0x141ed25bf: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
    *(uint64_t*)0x7fff001fee48 = v5761;

    // 0x141ed2631: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
    *(uint64_t*)0x7fff001fef30 = v5906;

    // 0x141ed265a: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
    *(uint64_t*)0x7fff001fef40 = v5957;

    // 0x141ed26ad: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
    *(uint64_t*)0x7fff001fef60 = v6049;

    // 0x141ed26ce: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
    *(uint64_t*)0x7fff001fefb0 = v6084;

    // 0x141ed2708: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xda;
    *(uint8_t*)0x7fff001fefde = 0x1f;
    *(uint8_t*)0x7fff001fefdd = 0xc1;
    *(uint8_t*)0x7fff001fefdc = 0xb4;
    *(uint8_t*)0x7fff001fefdb = 0x85;
    *(uint8_t*)0x7fff001fefda = 0x57;
    *(uint8_t*)0x7fff001fefd9 = 0x41;
    *(uint64_t*)0x7fff001fefd8 = v6155;

    // 0x141ed2732: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x78;
    *(uint64_t*)0x7fff001fefe0 = v6206;

    // 0x140405039: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x14040503e;

    // 0x140405046: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x14040504a;

    // 0x32760a6bbd5ee1c9: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t381;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t381;

    // 0x32760a6bbd5ee1cb: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t382;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t382;

    // 0x32760a6bbd5ee1cd: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t383;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t383;

    // 0x32760a6bbd5ee1cf: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t384;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t384;

    // 0x32760a6bbd5ee1d1: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t385;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t385;

    // 0x32760a6bbd5ee1d3: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t386;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t386;

    // 0x32760a6bbd5ee1d5: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t387;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t387;

    // 0x32760a6bbd5ee1d7: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t388;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t388;

    // 0x32760a6bbd5ee1d9: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t389;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t389;

    // 0x32760a6bbd5ee1db: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t390;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t390;

    // 0x32760a6bbd5ee1dd: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t391;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t391;

    // 0x32760a6bbd5ee1df: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t392;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t392;

    // 0x32760a6bbd5ee1e1: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t393;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t393;

    // 0x32760a6bbd5ee1e3: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t394;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t394;

    // 0x32760a6bbd5ee1e5: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t395;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t395;

    // 0x32760a6bbd5ee1e7: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t396;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t396;

    // 0x32760a6bbd5ee1e9: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t397;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t397;

    // 0x32760a6bbd5ee1eb: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t398;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t398;

    // 0x32760a6bbd5ee1ed: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t399;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t399;

    // 0x32760a6bbd5ee1ef: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t400;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t400;

    // 0x32760a6bbd5ee1f1: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t401;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t401;

    // 0x32760a6bbd5ee1f3: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t402;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t402;

    // 0x32760a6bbd5ee1f5: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t403;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t403;

    // 0x32760a6bbd5ee1f7: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t404;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t404;

    // 0x32760a6bbd5ee1f9: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t405;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t405;

    // 0x32760a6bbd5ee1fb: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t406;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t406;

    // 0x32760a6bbd5ee1fd: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t407;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t407;

    // 0x32760a6bbd5ee1ff: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t408;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t408;

    // 0x32760a6bbd5ee201: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t409;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t409;

    // 0x32760a6bbd5ee203: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t410;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t410;

    // 0x32760a6bbd5ee205: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t411;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t411;

    // 0x32760a6bbd5ee207: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t412;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t412;

    // 0x32760a6bbd5ee209: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t413;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t413;

    // 0x32760a6bbd5ee20b: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t414;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t414;

    // 0x32760a6bbd5ee20d: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t415;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t415;

    // 0x32760a6bbd5ee20f: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t416;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t416;

    // 0x32760a6bbd5ee211: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t417;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t417;

    // 0x32760a6bbd5ee213: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t418;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t418;

    // 0x32760a6bbd5ee215: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t419;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t419;

    // 0x32760a6bbd5ee217: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t420;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t420;

    // 0x32760a6bbd5ee219: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t421;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t421;

    // 0x32760a6bbd5ee21b: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t422;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t422;

    // 0x32760a6bbd5ee21d: add byte ptr [rax], al
    *(uint8_t*)0x32760a6bbd5ee1c9 = t423;
    *(uint8_t*)0x32760a6bbd5ee1c9 = t423;
```
