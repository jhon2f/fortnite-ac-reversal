# Devirtualized pseudocode — chain driver_140429c3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140429c3d` |
| seed | `0xbd0790bde42ba022` |
| insns_emulated | `3435` |
| expected_insns | `778` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1446` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 751 |
| raw mem_writes | 6142 |
| stmts after lifting | 1787 |
| constant-only writes before fold | 970 |
| constant-only writes after fold  | 970 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 449 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x6
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1448
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v2885 + v2805)
    t3 = (v2910 - v2805)
    t4 = (v2912 - v2885)
    t5 = (v2889 + v2928)
    t6 = (v2813 - v2885)
    t7 = (v2959 - v2928)
    t8 = zext<?>(v3111)
    t9 = (v4171 ^ v4169)
   t10 = (v4173 * v4169)
   t11 = (v4184 >> 0x3c)
   t12 = (v4193 >> 0x20)
   t13 = (v4195 >> (zext<64>(extract<7:0>(v4186)) & 0x3f))
   t14 = (v4202 ^ v4180)
   t15 = (v4221 * v4169)
   t16 = (v4234 ^ v4232)
   t17 = (v4236 * v4232)
   t18 = (v4247 >> 0x3c)
   t19 = (v4256 >> 0x20)
   t20 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t21 = (v4265 ^ v4243)
   t22 = (v4272 * v4232)
   t23 = (v4228 ^ v4279)
   t24 = (v4292 ^ v4290)
   t25 = (v4294 * v4290)
   t26 = (v4305 >> 0x3c)
   t27 = (v4314 >> 0x20)
   t28 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t29 = (v4330 ^ v4283)
   t30 = (v4323 ^ v4301)
   t31 = (v4339 * v4290)
   t32 = (v4346 ^ v4279)
   t33 = (v4357 ^ v4350)
   t34 = (v4359 | v4332)
   t35 = (v4375 ^ v4373)
   t36 = (v4377 * v4373)
   t37 = (v4388 >> 0x3c)
   t38 = (v4397 >> 0x20)
   t39 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t40 = (v4406 ^ v4384)
   t41 = (v4413 * v4373)
   t42 = (v4420 ^ v4279)
   t43 = (v4431 ^ v4424)
   t44 = (v4433 | v4366)
   t45 = concat(0x0, ((v4488 == 1) ? 0x1 : 0x0))
   t46 = (v3044 ^ v4492)
   t47 = (v4494 * v4492)
   t48 = (v4505 >> 0x3c)
   t49 = (v4514 >> 0x20)
   t50 = (v4516 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
   t51 = zext<?>(v4530)
   t52 = (v4523 ^ v4501)
   t53 = (v4549 * v4492)
   t54 = (v4556 ^ v4279)
   t55 = (v4560 - v4213)
   t56 = (v4567 - v4472)
   t57 = (v4583 + v4575)
   t58 = (v4597 ^ v4593)
   t59 = (v4599 * v4593)
   t60 = (v4610 >> 0x3c)
   t61 = (v4619 >> 0x20)
   t62 = (v4621 >> (zext<64>(extract<7:0>(v4612)) & 0x3f))
   t63 = (v4637 ^ v4635)
   t64 = (v4639 * v4635)
   t65 = (v4650 >> 0x3c)
   t66 = (v4659 >> 0x20)
   t67 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
   t68 = (v4628 ^ v4606)
   t69 = (v4675 * v4593)
   t70 = (v4668 ^ v4646)
   t71 = (v4686 * v4635)
   t72 = (v4682 ^ v4693)
   t73 = (v4704 ^ v4697)
   t74 = (v4715 ^ v4713)
   t75 = (v4717 * v4713)
   t76 = (v4728 >> 0x3c)
   t77 = (v4737 >> 0x20)
   t78 = (v4739 >> (zext<64>(extract<7:0>(v4730)) & 0x3f))
   t79 = (v4746 ^ v4724)
   t80 = (v4753 * v4713)
   t81 = (v4760 ^ v4693)
   t82 = (v4771 ^ v4764)
   t83 = (v4782 ^ v4780)
   t84 = (v4784 * v4780)
   t85 = (v4795 >> 0x3c)
   t86 = (v4804 >> 0x20)
   t87 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t88 = (v4773 | v4706)
   t89 = (v4813 ^ v4791)
   t90 = (v4827 * v4780)
   t91 = (v4834 ^ v4693)
   t92 = (v4845 ^ v4838)
   t93 = (v4585 * v4531)
   t94 = (v4472 + v4854)
   t95 = (v4869 + v4213)
   t96 = (v4879 - v4871)
   t97 = (v4847 | v4820)
   t98 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t99 = (v4928 ^ v4926)
  t100 = (v4930 * v4926)
  t101 = (v4941 >> 0x3c)
  t102 = (v4950 >> 0x20)
  t103 = (v4952 >> (zext<64>(extract<7:0>(v4943)) & 0x3f))
  t104 = (v4959 ^ v4937)
  t105 = (v4966 * v4926)
  t106 = (v4973 ^ v4693)
  t107 = (v4995 - v4213)
  t108 = (v4997 - v4472)
  t109 = (v5005 - v4854)
  t110 = (v5029 + v5021)
  t111 = (v4871 + v2967)
  t112 = (v5055 + v5047)
  t113 = (v5176 - v5168)
  t114 = (v5186 + v5178)
  t115 = (v5255 | v4459)
  t116 = (v5231 * v5257)
  t117 = (v5239 - v5264)
  t118 = (v5247 + v5264)
  t119 = (v5284 + v5276)
  t120 = (v5352 - v5354)
  t121 = (v5366 + v5354)
  t122 = (v5378 - v5370)
  t123 = (v5398 - v5370)
  t124 = (v5421 + v5413)
  t125 = (v5423 * v5257)
  t126 = (v5431 + v5447)
  t127 = (v5439 - v5447)
  t128 = (v4595 - v5510)
  t129 = (v5512 - v5503)
  t130 = (v5528 + v5520)
  t131 = (v5560 - v5547)
  t132 = (v5576 + v5568)
  t133 = (v5530 - v5547)
  t134 = (v5594 + v5547)
  t135 = (v5578 * v5257)
  t136 = (v5586 - v5623)
  t137 = (v5604 + v5623)
  t138 = (v5643 + v5635)
  t139 = (v5710 * v5769)
  t140 = (v5747 + v5776)
  t141 = (v5799 - v5602)
  t142 = (v5801 - v5101)
  t143 = (v5819 + v5817)
  t144 = (v5821 * v5769)
  t145 = (v5854 & v5850)
  t146 = (v5872 >> 0x17)
  t147 = (v5874 & v5850)
  t148 = (v5852 >> 0x2e)
  t149 = (v5125 + v5829)
  t150 = (v6022 - v6242)
  t151 = (v6249 * v5769)
  t152 = (v6257 + v6242)
  t153 = (v6242 - v6280)
  t154 = (v6292 + v6280)
  t155 = (v6304 - v6296)
  t156 = (v6322 - v6296)
  t157 = (v6332 * v5257)
  t158 = (v6344 - v6340)
  t159 = (v6352 + v6340)
  t160 = (v6431 + v4977)
  t161 = (v6562 * v4531)
  t162 = (v6552 - v6570)
  t163 = (v6582 + v6574)
  t164 = (v6620 + v6570)
  t165 = (v6644 + v6636)
  t166 = (v6646 + v5069)
  t167 = extract<63:56>(v2048)
  t168 = extract<55:48>(v2048)
  t169 = extract<47:40>(v2048)
  t170 = extract<39:32>(v2048)
  t171 = extract<31:24>(v2048)
  t172 = extract<23:16>(v2048)
  t173 = extract<15:8>(v2048)
  t174 = extract<63:56>(v2050)
  t175 = extract<55:48>(v2050)
  t176 = extract<47:40>(v2050)
  t177 = extract<39:32>(v2050)
  t178 = extract<31:24>(v2050)
  t179 = extract<23:16>(v2050)
  t180 = extract<15:8>(v2050)
  t181 = extract<63:56>(v2054)
  t182 = extract<55:48>(v2054)
  t183 = extract<47:40>(v2054)
  t184 = extract<39:32>(v2054)
  t185 = extract<31:24>(v2054)
  t186 = extract<23:16>(v2054)
  t187 = extract<15:8>(v2054)
  t188 = extract<63:56>(v2058)
  t189 = extract<55:48>(v2058)
  t190 = extract<47:40>(v2058)
  t191 = extract<39:32>(v2058)
  t192 = extract<31:24>(v2058)
  t193 = extract<23:16>(v2058)
  t194 = extract<15:8>(v2058)
  t195 = extract<63:56>(v2056)
  t196 = extract<55:48>(v2056)
  t197 = extract<47:40>(v2056)
  t198 = extract<39:32>(v2056)
  t199 = extract<31:24>(v2056)
  t200 = extract<23:16>(v2056)
  t201 = extract<15:8>(v2056)
  t202 = extract<63:56>(v2051)
  t203 = extract<55:48>(v2051)
  t204 = extract<47:40>(v2051)
  t205 = extract<39:32>(v2051)
  t206 = extract<31:24>(v2051)
  t207 = extract<23:16>(v2051)
  t208 = extract<15:8>(v2051)
  t209 = extract<63:56>(v2053)
  t210 = extract<55:48>(v2053)
  t211 = extract<47:40>(v2053)
  t212 = extract<39:32>(v2053)
  t213 = extract<31:24>(v2053)
  t214 = extract<23:16>(v2053)
  t215 = extract<15:8>(v2053)
  t216 = extract<63:56>(v2055)
  t217 = extract<55:48>(v2055)
  t218 = extract<47:40>(v2055)
  t219 = extract<39:32>(v2055)
  t220 = extract<31:24>(v2055)
  t221 = extract<23:16>(v2055)
  t222 = extract<15:8>(v2055)
  t223 = extract<63:56>(v2057)
  t224 = extract<55:48>(v2057)
  t225 = extract<47:40>(v2057)
  t226 = extract<39:32>(v2057)
  t227 = extract<31:24>(v2057)
  t228 = extract<23:16>(v2057)
  t229 = extract<15:8>(v2057)
  t230 = extract<63:56>(v2403)
  t231 = extract<55:48>(v2403)
  t232 = extract<47:40>(v2403)
  t233 = extract<39:32>(v2403)
  t234 = extract<31:24>(v2403)
  t235 = extract<23:16>(v2403)
  t236 = extract<15:8>(v2403)
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2049)
  t245 = extract<55:48>(v2049)
  t246 = extract<47:40>(v2049)
  t247 = extract<39:32>(v2049)
  t248 = extract<31:24>(v2049)
  t249 = extract<23:16>(v2049)
  t250 = extract<15:8>(v2049)
  t251 = extract<63:56>(v2792)
  t252 = extract<55:48>(v2792)
  t253 = extract<47:40>(v2792)
  t254 = extract<39:32>(v2792)
  t255 = extract<31:24>(v2792)
  t256 = extract<23:16>(v2792)
  t257 = extract<15:8>(v2792)
  t258 = extract<63:56>(v2805)
  t259 = extract<55:48>(v2805)
  t260 = extract<47:40>(v2805)
  t261 = extract<39:32>(v2805)
  t262 = extract<31:24>(v2805)
  t263 = extract<23:16>(v2805)
  t264 = extract<15:8>(v2805)
  t265 = extract<63:56>(v2988)
  t266 = extract<55:48>(v2988)
  t267 = extract<47:40>(v2988)
  t268 = extract<39:32>(v2988)
  t269 = extract<31:24>(v2988)
  t270 = extract<23:16>(v2988)
  t271 = extract<15:8>(v2988)
  t272 = extract<63:56>(v3018)
  t273 = extract<55:48>(v3018)
  t274 = extract<47:40>(v3018)
  t275 = extract<39:32>(v3018)
  t276 = extract<31:24>(v3018)
  t277 = extract<23:16>(v3018)
  t278 = extract<15:8>(v3018)
  t279 = extract<63:56>(v3072)
  t280 = extract<55:48>(v3072)
  t281 = extract<47:40>(v3072)
  t282 = extract<39:32>(v3072)
  t283 = extract<31:24>(v3072)
  t284 = extract<23:16>(v3072)
  t285 = extract<15:8>(v3072)
  t286 = extract<63:56>(v3098)
  t287 = extract<55:48>(v3098)
  t288 = extract<47:40>(v3098)
  t289 = extract<39:32>(v3098)
  t290 = extract<31:24>(v3098)
  t291 = extract<23:16>(v3098)
  t292 = extract<15:8>(v3098)
  t293 = extract<31:0>(v2057)
  t294 = extract<63:56>(v3112)
  t295 = extract<55:48>(v3112)
  t296 = extract<47:40>(v3112)
  t297 = extract<39:32>(v3112)
  t298 = extract<63:56>(v3125)
  t299 = extract<55:48>(v3125)
  t300 = extract<47:40>(v3125)
  t301 = extract<39:32>(v3125)
  t302 = extract<31:24>(v3125)
  t303 = extract<23:16>(v3125)
  t304 = extract<15:8>(v3125)
  t305 = extract<63:56>(v3138)
  t306 = extract<55:48>(v3138)
  t307 = extract<47:40>(v3138)
  t308 = extract<39:32>(v3138)
  t309 = extract<31:24>(v3138)
  t310 = extract<23:16>(v3138)
  t311 = extract<15:8>(v3138)
  t312 = (extract<31:0>(v4490) & 0x1)
  t313 = extract<63:56>(v4531)
  t314 = extract<55:48>(v4531)
  t315 = extract<47:40>(v4531)
  t316 = extract<39:32>(v4531)
  t317 = extract<31:24>(v4530)
  t318 = extract<23:16>(v4530)
  t319 = extract<15:8>(v4530)
  t320 = extract<63:56>(v4977)
  t321 = extract<55:48>(v4977)
  t322 = extract<47:40>(v4977)
  t323 = extract<39:32>(v4977)
  t324 = extract<31:24>(v4977)
  t325 = extract<23:16>(v4977)
  t326 = extract<15:8>(v4977)
  t327 = extract<63:56>(v5069)
  t328 = extract<55:48>(v5069)
  t329 = extract<47:40>(v5069)
  t330 = extract<39:32>(v5069)
  t331 = extract<31:24>(v5069)
  t332 = extract<23:16>(v5069)
  t333 = extract<15:8>(v5069)
  t334 = extract<63:56>(v5077)
  t335 = extract<55:48>(v5077)
  t336 = extract<47:40>(v5077)
  t337 = extract<39:32>(v5077)
  t338 = extract<31:24>(v5077)
  t339 = extract<23:16>(v5077)
  t340 = extract<15:8>(v5077)
  t341 = extract<63:56>(v5320)
  t342 = extract<55:48>(v5320)
  t343 = extract<47:40>(v5320)
  t344 = extract<39:32>(v5320)
  t345 = extract<31:24>(v5320)
  t346 = extract<23:16>(v5320)
  t347 = extract<15:8>(v5320)
  t348 = extract<63:56>(v5482)
  t349 = extract<55:48>(v5482)
  t350 = extract<47:40>(v5482)
  t351 = extract<39:32>(v5482)
  t352 = extract<31:24>(v5482)
  t353 = extract<23:16>(v5482)
  t354 = extract<15:8>(v5482)
  t355 = extract<63:56>(v5257)
  t356 = extract<55:48>(v5257)
  t357 = extract<47:40>(v5257)
  t358 = extract<39:32>(v5257)
  t359 = extract<31:24>(v5257)
  t360 = extract<23:16>(v5257)
  t361 = extract<15:8>(v5257)
  t362 = extract<63:56>(v5657)
  t363 = extract<55:48>(v5657)
  t364 = extract<47:40>(v5657)
  t365 = extract<39:32>(v5657)
  t366 = extract<31:24>(v5657)
  t367 = extract<23:16>(v5657)
  t368 = extract<15:8>(v5657)
  t369 = extract<63:56>(v5780)
  t370 = extract<55:48>(v5780)
  t371 = extract<47:40>(v5780)
  t372 = extract<39:32>(v5780)
  t373 = extract<31:24>(v5780)
  t374 = extract<23:16>(v5780)
  t375 = extract<15:8>(v5780)
  t376 = extract<63:56>((v5125 + v5829))
  t377 = extract<55:48>((v5125 + v5829))
  t378 = extract<47:40>((v5125 + v5829))
  t379 = extract<39:32>((v5125 + v5829))
  t380 = extract<31:24>((v5125 + v5829))
  t381 = extract<23:16>((v5125 + v5829))
  t382 = extract<15:8>((v5125 + v5829))
  t383 = extract<63:56>(v6214)
  t384 = extract<55:48>(v6214)
  t385 = extract<47:40>(v6214)
  t386 = extract<39:32>(v6214)
  t387 = extract<31:24>(v6214)
  t388 = extract<23:16>(v6214)
  t389 = extract<15:8>(v6214)
  t390 = extract<63:56>(v6261)
  t391 = extract<55:48>(v6261)
  t392 = extract<47:40>(v6261)
  t393 = extract<39:32>(v6261)
  t394 = extract<31:24>(v6261)
  t395 = extract<23:16>(v6261)
  t396 = extract<15:8>(v6261)
  t397 = extract<63:56>(v6382)
  t398 = extract<55:48>(v6382)
  t399 = extract<47:40>(v6382)
  t400 = extract<39:32>(v6382)
  t401 = extract<31:24>(v6382)
  t402 = extract<23:16>(v6382)
  t403 = extract<15:8>(v6382)
  t404 = extract<7:0>(v6720)
  t405 = (0x2 * extract<7:0>(v6720))
  t406 = (0x3 * extract<7:0>(v6720))
  t407 = (0x4 * extract<7:0>(v6720))
  t408 = (0x5 * extract<7:0>(v6720))
  t409 = (0x6 * extract<7:0>(v6720))
  t410 = (0x7 * extract<7:0>(v6720))
  t411 = (0x8 * extract<7:0>(v6720))
  t412 = (0x9 * extract<7:0>(v6720))
  t413 = (0xa * extract<7:0>(v6720))
  t414 = (0xb * extract<7:0>(v6720))
  t415 = (0xc * extract<7:0>(v6720))
  t416 = (0xd * extract<7:0>(v6720))
  t417 = (0xe * extract<7:0>(v6720))
  t418 = (0xf * extract<7:0>(v6720))
  t419 = (0x10 * extract<7:0>(v6720))
  t420 = (0x11 * extract<7:0>(v6720))
  t421 = (0x12 * extract<7:0>(v6720))
  t422 = (0x13 * extract<7:0>(v6720))
  t423 = (0x14 * extract<7:0>(v6720))
  t424 = (0x15 * extract<7:0>(v6720))
  t425 = (0x16 * extract<7:0>(v6720))
  t426 = (0x17 * extract<7:0>(v6720))
  t427 = (0x18 * extract<7:0>(v6720))
  t428 = (0x19 * extract<7:0>(v6720))
  t429 = (0x1a * extract<7:0>(v6720))
  t430 = (0x1b * extract<7:0>(v6720))
  t431 = (0x1c * extract<7:0>(v6720))
  t432 = (0x1d * extract<7:0>(v6720))
  t433 = (0x1e * extract<7:0>(v6720))
  t434 = (0x1f * extract<7:0>(v6720))
  t435 = (0x20 * extract<7:0>(v6720))
  t436 = (0x21 * extract<7:0>(v6720))
  t437 = (0x22 * extract<7:0>(v6720))
  t438 = (0x23 * extract<7:0>(v6720))
  t439 = (0x24 * extract<7:0>(v6720))
  t440 = (0x25 * extract<7:0>(v6720))
  t441 = (0x26 * extract<7:0>(v6720))
  t442 = (0x27 * extract<7:0>(v6720))
  t443 = (0x28 * extract<7:0>(v6720))
  t444 = (0x29 * extract<7:0>(v6720))
  t445 = (0x2a * extract<7:0>(v6720))
  t446 = (0x2b * extract<7:0>(v6720))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14178021a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e4f3e7: mov rbp, rsp
    rbp = v2770;

    // 0x141e4f3f1: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141e4f400: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141e4f408: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141e4f417: mov rcx, rax
    rcx = v2809;

    // 0x141e4f41a: sub rcx, r9
    rcx = t1;

    // 0x141e4f437: mov r15, rsi
    r15 = v2849;

    // 0x141e4f455: mov rsi, r14
    rsi = v2881;

    // 0x141e4f458: imul rsi, rcx
    rsi = v2813;

    // 0x141e4f45c: lea rdx, [rsi + r9]
    rdx = t2;

    // 0x141e4f474: mov rdi, r8
    rdi = v2792;

    // 0x141e4f477: sub rdi, r9
    rdi = t3;

    // 0x141e4f47a: sub rdi, rsi
    rdi = t4;

    // 0x141e4f47d: imul rdi, r11
    rdi = v2920;

    // 0x141e4f481: add rdx, rdi
    rdx = t5;

    // 0x141e4f498: sub rcx, rsi
    rcx = t6;

    // 0x141e4f49b: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141e4f4a3: sub rcx, rdi
    rcx = t7;

    // 0x141e4f4a6: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141e4f4b3: mov rbx, r9
    rbx = v2957;

    // 0x141e4f4ba: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141e4f4d2: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141e4f4da: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141e4f4e6: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141e4f4f5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141e4f504: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141e4f510: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141e4f51f: mov esi, dword ptr [r12 + 0x120]
    rsi = t8;

    // 0x141e4f52e: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141e4f53d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141e4f57a: imul rcx, r14
    rcx = v3181;

    // 0x141e4f59e: imul rdi, r11
    rdi = v3220;

    // 0x141e4f5c2: add rcx, rdx
    rcx = v3274;

    // 0x141e4f5d5: mov rdx, rsi
    rdx = v3151;

    // 0x141e4f5e8: mov rdx, r15
    rdx = v2851;

    // 0x141e4f5eb: or rdx, r11
    rdx = v2908;

    // 0x141e4f5ee: imul rdx, rdi
    rdx = v3323;

    // 0x141e4f61a: mov r9, rsi
    r9 = v3151;

    // 0x141e4f61d: xor r9, rdx
    r9 = v3375;

    // 0x141e4f624: mov rcx, r9
    rcx = v3386;

    // 0x141e4f62b: mov rdi, r9
    rdi = v3386;

    // 0x141e4f632: shr rdi, cl
    rdi = v3401;

    // 0x141e4f643: mov r12, rsi
    r12 = v3151;

    // 0x141e4f646: xor r12, r15
    r12 = v3415;

    // 0x141e4f64d: mov rcx, r12
    rcx = v3437;

    // 0x141e4f654: mov rax, r12
    rax = v3437;

    // 0x141e4f686: mov r9, rsi
    r9 = v3151;

    // 0x141e4f689: xor r9, rdi
    r9 = v3505;

    // 0x141e4f690: mov rcx, r9
    rcx = v3516;

    // 0x141e4f697: mov r15, r9
    r15 = v3516;

    // 0x141e4f6c2: mov r15, rsi
    r15 = v3151;

    // 0x141e4f6c5: xor r15, rdi
    r15 = v3572;

    // 0x141e4f6cc: mov rcx, r15
    rcx = v3583;

    // 0x141e4f6d3: mov r12, r15
    r12 = v3583;

    // 0x141e4f707: xor rsi, r9
    rsi = v3655;

    // 0x141e4f70e: mov rcx, rsi
    rcx = v3664;

    // 0x141e4f715: mov r15, rsi
    r15 = v3664;

    // 0x141e4f751: mov r12, qword ptr [rbp - 0x38]
    r12 = v3085;

    // 0x141e4f755: mov rsi, r12
    rsi = v3745;

    // 0x141e4f758: xor rsi, rax
    rsi = v3743;

    // 0x141e4f75f: mov rcx, rsi
    rcx = v3756;

    // 0x141e4f766: mov r15, rsi
    r15 = v3756;

    // 0x141e4f77d: mov r9, r12
    r9 = v3745;

    // 0x141e4f780: xor r9, rdi
    r9 = v3792;

    // 0x141e4f787: mov rcx, r9
    rcx = v3803;

    // 0x141e4f78e: mov rsi, r9
    rsi = v3803;

    // 0x141e4f7b0: mov rdi, r12
    rdi = v3745;

    // 0x141e4f7b3: xor rdi, rax
    rdi = v3854;

    // 0x141e4f7ba: mov rcx, rdi
    rcx = v3865;

    // 0x141e4f7c1: mov r9, rdi
    r9 = v3865;

    // 0x141e4f807: sub rax, r8
    rax = v3954;

    // 0x141e4f80a: imul rax, rdx
    rax = v3956;

    // 0x141e4f81f: mov r9, r12
    r9 = v3745;

    // 0x141e4f822: mov rbx, r12
    rbx = v3745;

    // 0x141e4f825: xor r9, rdi
    r9 = v3977;

    // 0x141e4f82c: mov rcx, r9
    rcx = v3990;

    // 0x141e4f833: mov r12, r9
    r12 = v3990;

    // 0x141e4f86a: mov r9, rbx
    r9 = v3981;

    // 0x141e4f86d: xor r9, rdi
    r9 = v4065;

    // 0x141e4f874: mov rcx, r9
    rcx = v4076;

    // 0x141e4f87b: mov r14, r9
    r14 = v4076;

    // 0x141e4f887: mov rbx, rdx
    rbx = v4105;

    // 0x141e4f898: add rax, r8
    rax = v3964;

    // 0x141e4f8b5: mov r9, r10
    r9 = v3044;

    // 0x141e4f8b8: xor r9, rdi
    r9 = t9;

    // 0x141e4f8bb: imul r9, rdi
    r9 = t10;

    // 0x141e4f8bf: mov rcx, r9
    rcx = v4180;

    // 0x141e4f8c2: shr rcx, 0x3c
    rcx = t11;

    // 0x141e4f8c6: mov rdx, r9
    rdx = v4180;

    // 0x141e4f8c9: shr rdx, 0x20
    rdx = t12;

    // 0x141e4f8cd: shr rdx, cl
    rdx = t13;

    // 0x141e4f8d4: add rsi, rax
    rsi = v4143;

    // 0x141e4f8d7: xor rdx, r9
    rdx = t14;

    // 0x141e4f8da: imul rdx, rdi
    rdx = t15;

    // 0x141e4f8e8: mov rdi, r10
    rdi = v3044;

    // 0x141e4f8eb: xor rdi, rax
    rdi = t16;

    // 0x141e4f8ee: imul rdi, rax
    rdi = t17;

    // 0x141e4f8f2: mov rcx, rdi
    rcx = v4243;

    // 0x141e4f8f5: shr rcx, 0x3c
    rcx = t18;

    // 0x141e4f8f9: mov r15, rdi
    r15 = v4243;

    // 0x141e4f8fc: shr r15, 0x20
    r15 = t19;

    // 0x141e4f900: shr r15, cl
    r15 = t20;

    // 0x141e4f903: xor r15, rdi
    r15 = t21;

    // 0x141e4f906: imul r15, rax
    r15 = t22;

    // 0x141e4f90a: xor rdx, r15
    rdx = t23;

    // 0x141e4f917: mov rdi, r10
    rdi = v3044;

    // 0x141e4f91a: xor rdi, rax
    rdi = t24;

    // 0x141e4f91d: imul rdi, rax
    rdi = t25;

    // 0x141e4f921: mov rcx, rdi
    rcx = v4301;

    // 0x141e4f924: shr rcx, 0x3c
    rcx = t26;

    // 0x141e4f928: mov r9, rdi
    r9 = v4301;

    // 0x141e4f92b: shr r9, 0x20
    r9 = t27;

    // 0x141e4f92f: shr r9, cl
    r9 = t28;

    // 0x141e4f93c: xor rcx, rdx
    rcx = t29;

    // 0x141e4f93f: xor r9, rdi
    r9 = t30;

    // 0x141e4f942: imul r9, rax
    r9 = t31;

    // 0x141e4f946: xor r9, r15
    r9 = t32;

    // 0x141e4f953: xor rax, r9
    rax = t33;

    // 0x141e4f956: or rax, rcx
    rax = t34;

    // 0x141e4f963: mov rdi, r10
    rdi = v3044;

    // 0x141e4f966: xor rdi, rdx
    rdi = t35;

    // 0x141e4f969: imul rdi, rdx
    rdi = t36;

    // 0x141e4f96d: mov rcx, rdi
    rcx = v4384;

    // 0x141e4f970: shr rcx, 0x3c
    rcx = t37;

    // 0x141e4f974: mov r9, rdi
    r9 = v4384;

    // 0x141e4f977: shr r9, 0x20
    r9 = t38;

    // 0x141e4f97b: shr r9, cl
    r9 = t39;

    // 0x141e4f97e: xor r9, rdi
    r9 = t40;

    // 0x141e4f981: imul r9, rdx
    r9 = t41;

    // 0x141e4f985: xor r9, r15
    r9 = t42;

    // 0x141e4f992: xor rcx, r9
    rcx = t43;

    // 0x141e4f9af: imul r14, rdx
    r14 = v4451;

    // 0x141e4f9b5: or rcx, rax
    rcx = t44;

    // 0x141e4f9b8: sete bl
    rbx = t45;

    // 0x141e4f9c5: xor r10, rax
    r10 = t46;

    // 0x141e4f9c8: imul r10, rax
    r10 = t47;

    // 0x141e4f9cc: mov rcx, r10
    rcx = v4501;

    // 0x141e4f9cf: shr rcx, 0x3c
    rcx = t48;

    // 0x141e4f9d3: mov rdi, r10
    rdi = v4501;

    // 0x141e4f9d6: shr rdi, 0x20
    rdi = t49;

    // 0x141e4f9da: shr rdi, cl
    rdi = t50;

    // 0x141e4f9dd: and ebx, r11d
    rbx = t51;

    // 0x141e4f9e4: xor rdi, r10
    rdi = t52;

    // 0x141e4f9e7: imul rdi, rax
    rdi = t53;

    // 0x141e4f9eb: xor rdi, r15
    rdi = t54;

    // 0x141e4f9ee: sub rdi, rsi
    rdi = t55;

    // 0x141e4f9f1: sub rdi, r14
    rdi = t56;

    // 0x141e4f9fe: add rdx, rdi
    rdx = t57;

    // 0x141e4fa0b: mov r12, qword ptr [rbp - 0x90]
    r12 = v3072;

    // 0x141e4fa12: mov r8, r12
    r8 = v4595;

    // 0x141e4fa15: xor r8, rax
    r8 = t58;

    // 0x141e4fa18: imul r8, rax
    r8 = t59;

    // 0x141e4fa1c: mov rcx, r8
    rcx = v4606;

    // 0x141e4fa1f: shr rcx, 0x3c
    rcx = t60;

    // 0x141e4fa23: mov rdi, r8
    rdi = v4606;

    // 0x141e4fa26: shr rdi, 0x20
    rdi = t61;

    // 0x141e4fa2a: shr rdi, cl
    rdi = t62;

    // 0x141e4fa37: mov r11, r12
    r11 = v4595;

    // 0x141e4fa3a: xor r11, r9
    r11 = t63;

    // 0x141e4fa3d: imul r11, r9
    r11 = t64;

    // 0x141e4fa41: mov rcx, r11
    rcx = v4646;

    // 0x141e4fa44: shr rcx, 0x3c
    rcx = t65;

    // 0x141e4fa48: mov r15, r11
    r15 = v4646;

    // 0x141e4fa4b: shr r15, 0x20
    r15 = t66;

    // 0x141e4fa4f: shr r15, cl
    r15 = t67;

    // 0x141e4fa52: xor rdi, r8
    rdi = t68;

    // 0x141e4fa55: imul rdi, rax
    rdi = t69;

    // 0x141e4fa59: xor r15, r11
    r15 = t70;

    // 0x141e4fa5c: imul r15, r9
    r15 = t71;

    // 0x141e4fa60: xor rdi, r15
    rdi = t72;

    // 0x141e4fa6d: xor rax, rdi
    rax = t73;

    // 0x141e4fa7a: mov r8, r12
    r8 = v4595;

    // 0x141e4fa7d: xor r8, rdi
    r8 = t74;

    // 0x141e4fa80: imul r8, rdi
    r8 = t75;

    // 0x141e4fa84: mov rcx, r8
    rcx = v4724;

    // 0x141e4fa87: shr rcx, 0x3c
    rcx = t76;

    // 0x141e4fa8b: mov r9, r8
    r9 = v4724;

    // 0x141e4fa8e: shr r9, 0x20
    r9 = t77;

    // 0x141e4fa92: shr r9, cl
    r9 = t78;

    // 0x141e4fa95: xor r9, r8
    r9 = t79;

    // 0x141e4fa98: imul r9, rdi
    r9 = t80;

    // 0x141e4fa9c: xor r9, r15
    r9 = t81;

    // 0x141e4faa9: xor r8, r9
    r8 = t82;

    // 0x141e4fab6: mov r9, r12
    r9 = v4595;

    // 0x141e4fab9: xor r9, rdi
    r9 = t83;

    // 0x141e4fabc: imul r9, rdi
    r9 = t84;

    // 0x141e4fac0: mov rcx, r9
    rcx = v4791;

    // 0x141e4fac3: shr rcx, 0x3c
    rcx = t85;

    // 0x141e4fac7: mov r11, r9
    r11 = v4791;

    // 0x141e4faca: shr r11, 0x20
    r11 = t86;

    // 0x141e4face: shr r11, cl
    r11 = t87;

    // 0x141e4fad1: or r8, rax
    r8 = t88;

    // 0x141e4fad4: xor r11, r9
    r11 = t89;

    // 0x141e4fad7: imul r11, rdi
    r11 = t90;

    // 0x141e4fadb: xor r11, r15
    r11 = t91;

    // 0x141e4fae8: xor rcx, r11
    rcx = t92;

    // 0x141e4faeb: imul rdx, rbx
    rdx = t93;

    // 0x141e4faef: mov r11, qword ptr [rbp - 8]
    r11 = v2957;

    // 0x141e4faf9: lea rax, [r14 + rdx]
    rax = t94;

    // 0x141e4fafd: add rax, rsi
    rax = t95;

    // 0x141e4fb0a: sub rdi, rax
    rdi = t96;

    // 0x141e4fb19: or rcx, r8
    rcx = t97;

    // 0x141e4fb21: sete cl
    rcx = t98;

    // 0x141e4fb27: mov r11, rcx
    r11 = v4917;

    // 0x141e4fb34: mov r9, r12
    r9 = v4595;

    // 0x141e4fb37: xor r9, r8
    r9 = t99;

    // 0x141e4fb3a: imul r9, r8
    r9 = t100;

    // 0x141e4fb3e: mov rcx, r9
    rcx = v4937;

    // 0x141e4fb41: shr rcx, 0x3c
    rcx = t101;

    // 0x141e4fb45: mov rbx, r9
    rbx = v4937;

    // 0x141e4fb48: shr rbx, 0x20
    rbx = t102;

    // 0x141e4fb4c: shr rbx, cl
    rbx = t103;

    // 0x141e4fb4f: xor rbx, r9
    rbx = t104;

    // 0x141e4fb52: imul rbx, r8
    rbx = t105;

    // 0x141e4fb56: xor rbx, r15
    rbx = t106;

    // 0x141e4fb60: mov rcx, rbx
    rcx = v4977;

    // 0x141e4fb63: sub rcx, rsi
    rcx = t107;

    // 0x141e4fb66: sub rcx, r14
    rcx = t108;

    // 0x141e4fb69: sub rcx, rdx
    rcx = t109;

    // 0x141e4fb6c: sub rcx, rdi
    rcx = v5013;

    // 0x141e4fb79: add rdx, rcx
    rdx = t110;

    // 0x141e4fb7c: add rax, qword ptr [rbp - 0x58]
    rax = t111;

    // 0x141e4fb80: add rax, rdi
    rax = v5039;

    // 0x141e4fb8d: add rcx, rax
    rcx = t112;

    // 0x141e4fb94: add rcx, rdx
    rcx = v5057;

    // 0x141e4fb97: mov r14, rcx
    r14 = v5069;

    // 0x141e4fbbc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3046;

    // 0x141e4fbe5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3936;

    // 0x141e4fbe9: imul rcx, rbx
    rcx = v5154;

    // 0x141e4fbf0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2988;

    // 0x141e4fbf4: sub rsi, rcx
    rsi = t113;

    // 0x141e4fc01: add rax, rsi
    rax = t114;

    // 0x141e4fc04: mov r9, qword ptr [rbp - 0x28]
    r9 = v4105;

    // 0x141e4fc08: mov rsi, r9
    rsi = v5196;

    // 0x141e4fc1f: sub rdi, rsi
    rdi = v5213;

    // 0x141e4fc2f: sub rax, rsi
    rax = v5188;

    // 0x141e4fc32: add rsi, rcx
    rsi = v5168;

    // 0x141e4fc35: mov r10, qword ptr [rbp - 0x20]
    r10 = v4531;

    // 0x141e4fc39: or r10, qword ptr [rbp - 0x48]
    r10 = t115;

    // 0x141e4fc3d: imul r8, r10
    r8 = t116;

    // 0x141e4fc41: sub rax, r8
    rax = t117;

    // 0x141e4fc44: add rsi, r8
    rsi = t118;

    // 0x141e4fc51: add rcx, rsi
    rcx = t119;

    // 0x141e4fc54: mov r15, r11
    r15 = v4924;

    // 0x141e4fc5b: mov rdx, r11
    rdx = v4924;

    // 0x141e4fc5e: or rdx, qword ptr [rbp - 0x18]
    rdx = v4889;

    // 0x141e4fc66: add rcx, rax
    rcx = v5286;

    // 0x141e4fc69: mov r11, qword ptr [rbp - 0x50]
    r11 = v2673;

    // 0x141e4fc74: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3098;

    // 0x141e4fc7b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3112;

    // 0x141e4fc82: sub rdi, rax
    rdi = t120;

    // 0x141e4fc85: mov r8, rbx
    r8 = v5162;

    // 0x141e4fc88: imul rdi, rbx
    rdi = v5356;

    // 0x141e4fc8c: add rdi, rax
    rdi = t121;

    // 0x141e4fc8f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3018;

    // 0x141e4fc96: sub rbx, rdi
    rbx = t122;

    // 0x141e4fc99: mov rax, r9
    rax = v5196;

    // 0x141e4fc9c: mov r14, r9
    r14 = v5196;

    // 0x141e4fcb0: sub rcx, rdi
    rcx = t123;

    // 0x141e4fcb3: sub rcx, rax
    rcx = v5405;

    // 0x141e4fcc0: add rsi, rcx
    rsi = t124;

    // 0x141e4fcc3: add rdi, rax
    rdi = v5370;

    // 0x141e4fcc6: sub rbx, rax
    rbx = v5380;

    // 0x141e4fcc9: imul rsi, r10
    rsi = t125;

    // 0x141e4fccd: add rdi, rsi
    rdi = t126;

    // 0x141e4fcd0: sub rbx, rsi
    rbx = t127;

    // 0x141e4fcdb: add rbx, rdi
    rbx = v5451;

    // 0x141e4fcef: mov r9, qword ptr [rbp - 0x40]
    r9 = v3046;

    // 0x141e4fcf3: sub r12, r9
    r12 = t128;

    // 0x141e4fcf6: sub r12, rax
    r12 = t129;

    // 0x141e4fd03: add rcx, r12
    rcx = t130;

    // 0x141e4fd06: mov rsi, r14
    rsi = v5390;

    // 0x141e4fd09: or rsi, r8
    rsi = v5364;

    // 0x141e4fd0c: imul rsi, rcx
    rsi = v5530;

    // 0x141e4fd20: sub rdi, rsi
    rdi = t131;

    // 0x141e4fd2d: add r8, rdi
    r8 = t132;

    // 0x141e4fd30: sub rcx, rsi
    rcx = t133;

    // 0x141e4fd36: mov rdi, r9
    rdi = v5510;

    // 0x141e4fd39: add rax, rsi
    rax = t134;

    // 0x141e4fd40: imul r8, r10
    r8 = t135;

    // 0x141e4fd44: sub rcx, r8
    rcx = t136;

    // 0x141e4fd47: add rax, r8
    rax = t137;

    // 0x141e4fd54: add rsi, rax
    rsi = t138;

    // 0x141e4fd5b: add rsi, rcx
    rsi = v5645;

    // 0x141e4fd76: mov r12, qword ptr [rbp - 0x38]
    r12 = v3085;

    // 0x141e4fd7a: mov rcx, r12
    rcx = v5696;

    // 0x141e4fd9a: or r9, qword ptr [rbp - 0xa0]
    r9 = v2849;

    // 0x141e4fda1: or r9, qword ptr [rbp - 0x18]
    r9 = v4889;

    // 0x141e4fdb2: or r9, r15
    r9 = v5294;

    // 0x141e4fdb5: or r9, r10
    r9 = v5257;

    // 0x141e4fdb8: or r9, r14
    r9 = v5762;

    // 0x141e4fdbb: imul rsi, r9
    rsi = t139;

    // 0x141e4fdbf: add rcx, rsi
    rcx = t140;

    // 0x141e4fdc9: mov rax, qword ptr [rbp - 0xc8]
    rax = v2805;

    // 0x141e4fdd0: sub rax, rdi
    rax = t141;

    // 0x141e4fdd3: sub rax, qword ptr [rbp - 0x78]
    rax = t142;

    // 0x141e4fdd7: mov rcx, rax
    rcx = v5809;

    // 0x141e4fde4: add rax, rcx
    rax = t143;

    // 0x141e4fde7: imul rax, r9
    rax = t144;

    // 0x141e4fdf4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3125;

    // 0x141e4fdfb: mov r13, rcx
    r13 = v5852;

    // 0x141e4fdfe: and r13, rax
    r13 = t145;

    // 0x141e4fe01: mov rsi, r12
    rsi = v5696;

    // 0x141e4fe07: mov r14, rcx
    r14 = v5852;

    // 0x141e4fe0a: shr r14, 0x17
    r14 = t146;

    // 0x141e4fe0e: and r14, rax
    r14 = t147;

    // 0x141e4fe11: mov r11, r12
    r11 = v5696;

    // 0x141e4fe23: mov r8, r13
    r8 = v5856;

    // 0x141e4fe2a: mov rbx, r14
    rbx = v5881;

    // 0x141e4fe31: mov rdi, rbx
    rdi = v5923;

    // 0x141e4fe38: add rdi, r13
    rdi = v5917;

    // 0x141e4fe3f: mov r10, r8
    r10 = v5944;

    // 0x141e4fe46: add r10, rdi
    r10 = v5936;

    // 0x141e4fe66: add rax, rax
    rax = v5983;

    // 0x141e4fe73: add r10, r15
    r10 = v5998;

    // 0x141e4fe76: mov r15, r10
    r15 = v6000;

    // 0x141e4fe79: sub r10, rax
    r10 = v6000;

    // 0x141e4fe80: mov r11, rcx
    r11 = v5852;

    // 0x141e4fe83: shr rcx, 0x2e
    rcx = t148;

    // 0x141e4fe97: mov rsi, rdx
    rsi = v5974;

    // 0x141e4fef5: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x141e4fef9: mov rax, qword ptr [rbp - 8]
    rax = t149;

    // 0x141e4ff12: sub r11, rsi
    r11 = t150;

    // 0x141e4ff15: imul r11, r9
    r11 = t151;

    // 0x141e4ff19: add r11, rsi
    r11 = t152;

    // 0x141e4ff24: mov rax, qword ptr [rbp - 0xe8]
    rax = v2792;

    // 0x141e4ff2b: sub rsi, rax
    rsi = t153;

    // 0x141e4ff2e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3936;

    // 0x141e4ff32: imul rsi, rdi
    rsi = v6282;

    // 0x141e4ff36: add rsi, rax
    rsi = t154;

    // 0x141e4ff39: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3138;

    // 0x141e4ff40: sub rdx, rsi
    rdx = t155;

    // 0x141e4ff43: mov r8, qword ptr [rbp - 0x28]
    r8 = v4105;

    // 0x141e4ff47: mov rax, r8
    rax = v6314;

    // 0x141e4ff4e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3031;

    // 0x141e4ff55: sub rcx, rsi
    rcx = t156;

    // 0x141e4ff58: sub rcx, rax
    rcx = v6324;

    // 0x141e4ff5b: imul rcx, qword ptr [rbp - 0x60]
    rcx = t157;

    // 0x141e4ff60: sub rdx, rax
    rdx = v6306;

    // 0x141e4ff63: add rax, rsi
    rax = v6296;

    // 0x141e4ff66: sub rdx, rcx
    rdx = t158;

    // 0x141e4ff69: add rax, rcx
    rax = t159;

    // 0x141e4ff6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v5309;

    // 0x141e4ff74: add rax, rdx
    rax = v6368;

    // 0x141e4ffac: add rax, qword ptr [rbp - 0x88]
    rax = t160;

    // 0x141e4ffb8: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3059;

    // 0x141e4ffbf: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2967;

    // 0x141e4ffd3: add rcx, rax
    rcx = v6459;

    // 0x141e4ffe8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3725;

    // 0x141e5000b: add rcx, rdx
    rcx = v6500;

    // 0x141e5000e: imul rcx, rdi
    rcx = v6502;

    // 0x141e50015: mov rsi, r8
    rsi = v6314;

    // 0x141e5001c: sub rdx, rsi
    rdx = v6514;

    // 0x141e5001f: mov r10, rsi
    r10 = v6524;

    // 0x141e5002f: imul rsi, qword ptr [rbp - 0x48]
    rsi = v6540;

    // 0x141e50044: imul rdi, qword ptr [rbp - 0x20]
    rdi = t161;

    // 0x141e50049: sub rdx, rdi
    rdx = t162;

    // 0x141e50056: add r8, rdx
    r8 = t163;

    // 0x141e5005d: add rax, r9
    rax = v6445;

    // 0x141e50063: add rax, r10
    rax = v6604;

    // 0x141e50069: add rax, rdi
    rax = t164;

    // 0x141e5006c: add rax, r8
    rax = v6628;

    // 0x141e50079: add rcx, rax
    rcx = t165;

    // 0x141e5007c: add rcx, qword ptr [rbp - 0x80]
    rcx = t166;

    // 0x141e50087: pop rbp
    rbp = v2057;

    // 0x1403fb09c: mov rsp, r12
    rsp = v6212;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5320;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5482;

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
    r9 = v5657;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5780;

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
    rbx = v6214;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6261;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6382;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fb0ac: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t167;
    *(uint8_t*)0x7fff001fee4e = t168;
    *(uint8_t*)0x7fff001fee4d = t169;
    *(uint8_t*)0x7fff001fee4c = t170;
    *(uint8_t*)0x7fff001fee4b = t171;
    *(uint8_t*)0x7fff001fee4a = t172;
    *(uint8_t*)0x7fff001fee49 = t173;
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
    *(uint8_t*)0x7fff001fee77 = t174;
    *(uint8_t*)0x7fff001fee76 = t175;
    *(uint8_t*)0x7fff001fee75 = t176;
    *(uint8_t*)0x7fff001fee74 = t177;
    *(uint8_t*)0x7fff001fee73 = t178;
    *(uint8_t*)0x7fff001fee72 = t179;
    *(uint8_t*)0x7fff001fee71 = t180;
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
    *(uint8_t*)0x7fff001fee97 = t181;
    *(uint8_t*)0x7fff001fee96 = t182;
    *(uint8_t*)0x7fff001fee95 = t183;
    *(uint8_t*)0x7fff001fee94 = t184;
    *(uint8_t*)0x7fff001fee93 = t185;
    *(uint8_t*)0x7fff001fee92 = t186;
    *(uint8_t*)0x7fff001fee91 = t187;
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
    *(uint8_t*)0x7fff001feecf = t188;
    *(uint8_t*)0x7fff001feece = t189;
    *(uint8_t*)0x7fff001feecd = t190;
    *(uint8_t*)0x7fff001feecc = t191;
    *(uint8_t*)0x7fff001feecb = t192;
    *(uint8_t*)0x7fff001feeca = t193;
    *(uint8_t*)0x7fff001feec9 = t194;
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
    *(uint8_t*)0x7fff001fee27 = t195;
    *(uint8_t*)0x7fff001fee26 = t196;
    *(uint8_t*)0x7fff001fee25 = t197;
    *(uint8_t*)0x7fff001fee24 = t198;
    *(uint8_t*)0x7fff001fee23 = t199;
    *(uint8_t*)0x7fff001fee22 = t200;
    *(uint8_t*)0x7fff001fee21 = t201;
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
    *(uint8_t*)0x7fff001fef2f = t202;
    *(uint8_t*)0x7fff001fef2e = t203;
    *(uint8_t*)0x7fff001fef2d = t204;
    *(uint8_t*)0x7fff001fef2c = t205;
    *(uint8_t*)0x7fff001fef2b = t206;
    *(uint8_t*)0x7fff001fef2a = t207;
    *(uint8_t*)0x7fff001fef29 = t208;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t209;
    *(uint8_t*)0x7fff001fef3e = t210;
    *(uint8_t*)0x7fff001fef3d = t211;
    *(uint8_t*)0x7fff001fef3c = t212;
    *(uint8_t*)0x7fff001fef3b = t213;
    *(uint8_t*)0x7fff001fef3a = t214;
    *(uint8_t*)0x7fff001fef39 = t215;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t216;
    *(uint8_t*)0x7fff001fef46 = t217;
    *(uint8_t*)0x7fff001fef45 = t218;
    *(uint8_t*)0x7fff001fef44 = t219;
    *(uint8_t*)0x7fff001fef43 = t220;
    *(uint8_t*)0x7fff001fef42 = t221;
    *(uint8_t*)0x7fff001fef41 = t222;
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
    *(uint8_t*)0x7fff001fef67 = t223;
    *(uint8_t*)0x7fff001fef66 = t224;
    *(uint8_t*)0x7fff001fef65 = t225;
    *(uint8_t*)0x7fff001fef64 = t226;
    *(uint8_t*)0x7fff001fef63 = t227;
    *(uint8_t*)0x7fff001fef62 = t228;
    *(uint8_t*)0x7fff001fef61 = t229;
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
    *(uint8_t*)0x7fff001fef97 = t230;
    *(uint8_t*)0x7fff001fef96 = t231;
    *(uint8_t*)0x7fff001fef95 = t232;
    *(uint8_t*)0x7fff001fef94 = t233;
    *(uint8_t*)0x7fff001fef93 = t234;
    *(uint8_t*)0x7fff001fef92 = t235;
    *(uint8_t*)0x7fff001fef91 = t236;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t237;
    *(uint8_t*)0x7fff001fef9e = t238;
    *(uint8_t*)0x7fff001fef9d = t239;
    *(uint8_t*)0x7fff001fef9c = t240;
    *(uint8_t*)0x7fff001fef9b = t241;
    *(uint8_t*)0x7fff001fef9a = t242;
    *(uint8_t*)0x7fff001fef99 = t243;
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
    *(uint8_t*)0x7fff001fefb7 = t244;
    *(uint8_t*)0x7fff001fefb6 = t245;
    *(uint8_t*)0x7fff001fefb5 = t246;
    *(uint8_t*)0x7fff001fefb4 = t247;
    *(uint8_t*)0x7fff001fefb3 = t248;
    *(uint8_t*)0x7fff001fefb2 = t249;
    *(uint8_t*)0x7fff001fefb1 = t250;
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

    // 0x140429c54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14178022b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14178023c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e4f3e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t223;
    *(uint8_t*)0x7fff001fee36 = t224;
    *(uint8_t*)0x7fff001fee35 = t225;
    *(uint8_t*)0x7fff001fee34 = t226;
    *(uint8_t*)0x7fff001fee33 = t227;
    *(uint8_t*)0x7fff001fee32 = t228;
    *(uint8_t*)0x7fff001fee31 = t229;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e4f3f9: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t251;
    *(uint8_t*)0x7fff001fed4e = t252;
    *(uint8_t*)0x7fff001fed4d = t253;
    *(uint8_t*)0x7fff001fed4c = t254;
    *(uint8_t*)0x7fff001fed4b = t255;
    *(uint8_t*)0x7fff001fed4a = t256;
    *(uint8_t*)0x7fff001fed49 = t257;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141e4f41d: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t258;
    *(uint8_t*)0x7fff001fed6e = t259;
    *(uint8_t*)0x7fff001fed6d = t260;
    *(uint8_t*)0x7fff001fed6c = t261;
    *(uint8_t*)0x7fff001fed6b = t262;
    *(uint8_t*)0x7fff001fed6a = t263;
    *(uint8_t*)0x7fff001fed69 = t264;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x141e4f430: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7c7ec5325c0e6dab;

    // 0x141e4f43a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2849;

    // 0x141e4f44e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7c7ec5325c0e6dac;

    // 0x141e4f46d: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x51841fe6d6bdca08;

    // 0x141e4f491: cmp r13, r8
    *(bytes<0>*)<sym> = 0xaf25d1b2390dc368;

    // 0x141e4f49f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x3c;
    *(uint8_t*)0x7fff001fedde = 0xa5;
    *(uint8_t*)0x7fff001feddd = 0xbb;
    *(uint8_t*)0x7fff001feddc = 0x9b;
    *(uint8_t*)0x7fff001feddb = 0xb1;
    *(uint8_t*)0x7fff001fedda = 0xa4;
    *(uint8_t*)0x7fff001fedd9 = 0xe5;
    *(uint64_t*)0x7fff001fedd8 = v2967;

    // 0x141e4f4ab: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x141e4f4b6: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2957;

    // 0x141e4f4bf: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t272;
    *(uint8_t*)0x7fff001fed9e = t273;
    *(uint8_t*)0x7fff001fed9d = t274;
    *(uint8_t*)0x7fff001fed9c = t275;
    *(uint8_t*)0x7fff001fed9b = t276;
    *(uint8_t*)0x7fff001fed9a = t277;
    *(uint8_t*)0x7fff001fed99 = t278;
    *(uint64_t*)0x7fff001fed98 = v3018;

    // 0x141e4f4cb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3031;

    // 0x141e4f4e2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v3046;

    // 0x141e4f4ee: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3059;

    // 0x141e4f4fd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t279;
    *(uint8_t*)0x7fff001feda6 = t280;
    *(uint8_t*)0x7fff001feda5 = t281;
    *(uint8_t*)0x7fff001feda4 = t282;
    *(uint8_t*)0x7fff001feda3 = t283;
    *(uint8_t*)0x7fff001feda2 = t284;
    *(uint8_t*)0x7fff001feda1 = t285;
    *(uint64_t*)0x7fff001feda0 = v3072;

    // 0x141e4f50c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3085;

    // 0x141e4f518: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t286;
    *(uint8_t*)0x7fff001fed86 = t287;
    *(uint8_t*)0x7fff001fed85 = t288;
    *(uint8_t*)0x7fff001fed84 = t289;
    *(uint8_t*)0x7fff001fed83 = t290;
    *(uint8_t*)0x7fff001fed82 = t291;
    *(uint8_t*)0x7fff001fed81 = t292;
    *(uint64_t*)0x7fff001fed80 = v3098;

    // 0x141e4f51f: mov esi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t293;

    // 0x141e4f527: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t294;
    *(uint8_t*)0x7fff001fed8e = t295;
    *(uint8_t*)0x7fff001fed8d = t296;
    *(uint8_t*)0x7fff001fed8c = t297;
    *(uint8_t*)0x7fff001fed8b = t227;
    *(uint8_t*)0x7fff001fed8a = t228;
    *(uint8_t*)0x7fff001fed89 = t229;
    *(uint64_t*)0x7fff001fed88 = v3112;

    // 0x141e4f536: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t298;
    *(uint8_t*)0x7fff001fed76 = t299;
    *(uint8_t*)0x7fff001fed75 = t300;
    *(uint8_t*)0x7fff001fed74 = t301;
    *(uint8_t*)0x7fff001fed73 = t302;
    *(uint8_t*)0x7fff001fed72 = t303;
    *(uint8_t*)0x7fff001fed71 = t304;
    *(uint64_t*)0x7fff001fed70 = v3125;

    // 0x141e4f545: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t305;
    *(uint8_t*)0x7fff001fed5e = t306;
    *(uint8_t*)0x7fff001fed5d = t307;
    *(uint8_t*)0x7fff001fed5c = t308;
    *(uint8_t*)0x7fff001fed5b = t309;
    *(uint8_t*)0x7fff001fed5a = t310;
    *(uint8_t*)0x7fff001fed59 = t311;
    *(uint64_t*)0x7fff001fed58 = v3138;

    // 0x141e4f60c: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3354;

    // 0x141e4f63f: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141e4f733: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8614ebcf674e7dc3;

    // 0x141e4f740: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3725;

    // 0x141e4f7f9: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3936;

    // 0x141e4f856: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdb983ffa7e293956;

    // 0x141e4f88a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4105;

    // 0x141e4f9ab: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4459;

    // 0x141e4f9dd: and ebx, r11d
    *(bytes<0>*)<sym> = t312;

    // 0x141e4f9e0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t313;
    *(uint8_t*)0x7fff001fee16 = t314;
    *(uint8_t*)0x7fff001fee15 = t315;
    *(uint8_t*)0x7fff001fee14 = t316;
    *(uint8_t*)0x7fff001fee13 = t317;
    *(uint8_t*)0x7fff001fee12 = t318;
    *(uint8_t*)0x7fff001fee11 = t319;
    *(uint64_t*)0x7fff001fee10 = v4531;

    // 0x141e4fb11: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4889;

    // 0x141e4fb59: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t320;
    *(uint8_t*)0x7fff001fedae = t321;
    *(uint8_t*)0x7fff001fedad = t322;
    *(uint8_t*)0x7fff001fedac = t323;
    *(uint8_t*)0x7fff001fedab = t324;
    *(uint8_t*)0x7fff001fedaa = t325;
    *(uint8_t*)0x7fff001feda9 = t326;
    *(uint64_t*)0x7fff001feda8 = v4977;

    // 0x141e4fb9a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t327;
    *(uint8_t*)0x7fff001fedb6 = t328;
    *(uint8_t*)0x7fff001fedb5 = t329;
    *(uint8_t*)0x7fff001fedb4 = t330;
    *(uint8_t*)0x7fff001fedb3 = t331;
    *(uint8_t*)0x7fff001fedb2 = t332;
    *(uint8_t*)0x7fff001fedb1 = t333;
    *(uint64_t*)0x7fff001fedb0 = v5069;

    // 0x141e4fbb8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xd;
    *(uint8_t*)0x7fff001fedbe = 0xd3;
    *(uint8_t*)0x7fff001fedbd = 0x5;
    *(uint8_t*)0x7fff001fedbc = 0x1a;
    *(uint8_t*)0x7fff001fedbb = 0xc;
    *(uint8_t*)0x7fff001fedba = 0xfc;
    *(uint8_t*)0x7fff001fedb9 = 0x77;
    *(uint64_t*)0x7fff001fedb8 = v5101;

    // 0x141e4fbd1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5125;

    // 0x141e4fc57: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4924;

    // 0x141e4fc6d: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t334;
    *(uint8_t*)0x7fff001fee46 = t335;
    *(uint8_t*)0x7fff001fee45 = t336;
    *(uint8_t*)0x7fff001fee44 = t337;
    *(uint8_t*)0x7fff001fee43 = t338;
    *(uint8_t*)0x7fff001fee42 = t339;
    *(uint8_t*)0x7fff001fee41 = t340;
    *(uint64_t*)0x7fff001fee40 = v5077;

    // 0x141e4fc70: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
    *(uint64_t*)0x7fff001fee48 = v5320;

    // 0x141e4fcd7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5309;

    // 0x141e4fcde: mov qword ptr [r11 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
    *(uint64_t*)0x7fff001fee70 = v5482;

    // 0x141e4fd3c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t355;
    *(uint8_t*)0x7fff001fedd6 = t356;
    *(uint8_t*)0x7fff001fedd5 = t357;
    *(uint8_t*)0x7fff001fedd4 = t358;
    *(uint8_t*)0x7fff001fedd3 = t359;
    *(uint8_t*)0x7fff001fedd2 = t360;
    *(uint8_t*)0x7fff001fedd1 = t361;
    *(uint64_t*)0x7fff001fedd0 = v5257;

    // 0x141e4fd5e: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v5657;

    // 0x141e4fd6f: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x87;
    *(uint8_t*)0x7fff001fedce = 0xc3;
    *(uint8_t*)0x7fff001fedcd = 0x8a;
    *(uint8_t*)0x7fff001fedcc = 0x80;
    *(uint8_t*)0x7fff001fedcb = 0xd5;
    *(uint8_t*)0x7fff001fedca = 0x80;
    *(uint8_t*)0x7fff001fedc9 = 0x9;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x141e4fdc2: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t369;
    *(uint8_t*)0x7fff001fef36 = t370;
    *(uint8_t*)0x7fff001fef35 = t371;
    *(uint8_t*)0x7fff001fef34 = t372;
    *(uint8_t*)0x7fff001fef33 = t373;
    *(uint8_t*)0x7fff001fef32 = t374;
    *(uint8_t*)0x7fff001fef31 = t375;
    *(uint64_t*)0x7fff001fef30 = v5780;

    // 0x141e4fdeb: add qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t376;
    *(uint8_t*)0x7fff001fee2e = t377;
    *(uint8_t*)0x7fff001fee2d = t378;
    *(uint8_t*)0x7fff001fee2c = t379;
    *(uint8_t*)0x7fff001fee2b = t380;
    *(uint8_t*)0x7fff001fee2a = t381;
    *(uint8_t*)0x7fff001fee29 = t382;
    *(uint64_t*)0x7fff001fee28 = t149;

    // 0x141e4fea8: cmp r13, rdi
    *(bytes<0>*)<sym> = v5917;

    // 0x141e4feba: cmp rdx, rdi
    *(bytes<0>*)<sym> = v5974;

    // 0x141e4fede: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4fef0: cmp r15, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4fefd: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v6214;

    // 0x141e4ff1c: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v6261;

    // 0x141e4ff77: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v6382;

    // 0x141e4ff9a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xde;
    *(uint8_t*)0x7fff001fefde = 0x98;
    *(uint8_t*)0x7fff001fefdd = 0xf8;
    *(uint8_t*)0x7fff001fefdc = 0x48;
    *(uint8_t*)0x7fff001fefdb = 0x51;
    *(uint8_t*)0x7fff001fefda = 0x59;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v6412;

    // 0x141e4ffd6: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0x4f;
    *(uint64_t*)0x7fff001fefe0 = v6467;

    // 0x1403fb09f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x1403fb0a4;

    // 0x1403fb0ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x1403fb0b0;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;
```
