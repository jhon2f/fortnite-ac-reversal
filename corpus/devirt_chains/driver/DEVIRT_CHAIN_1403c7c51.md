# Devirtualized pseudocode — chain driver_1403c7c51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c7c51` |
| seed | `0x762cefb923dcd38b` |
| insns_emulated | `3632` |
| expected_insns | `1144` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1088 |
| raw mem_writes | 6066 |
| stmts after lifting | 2386 |
| constant-only writes before fold | 1394 |
| constant-only writes after fold  | 1394 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 710 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12f6
```

## CSE common sub-expressions

```
    t1 = (v4007 & v4020)
    t2 = (v4020 >> 0x21)
    t3 = (v4161 >> 0x29)
    t4 = (v4121 & v4186)
    t5 = (v4102 >> 0x2a)
    t6 = zext<?>(v4217)
    t7 = (v4123 & v4186)
    t8 = (v4241 << 0x2a)
    t9 = (v4249 | v4226)
   t10 = (v4272 - v4256)
   t11 = (v4305 ^ v4301)
   t12 = (v4307 * v4301)
   t13 = (v4318 >> 0x3c)
   t14 = (v4327 >> 0x20)
   t15 = (v4329 >> (zext<64>(extract<7:0>(v4320)) & 0x3f))
   t16 = (v4343 + v4280)
   t17 = (v4336 ^ v4314)
   t18 = (v4353 * v4301)
   t19 = (v4366 ^ v4364)
   t20 = (v4368 * v4364)
   t21 = (v4379 >> 0x3c)
   t22 = (v4388 >> 0x20)
   t23 = (v4390 >> (zext<64>(extract<7:0>(v4381)) & 0x3f))
   t24 = (v4397 ^ v4375)
   t25 = (v4404 * v4364)
   t26 = (v4360 ^ v4411)
   t27 = (v4424 ^ v4422)
   t28 = (v4426 * v4422)
   t29 = (v4437 >> 0x3c)
   t30 = (v4446 >> 0x20)
   t31 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t32 = (v4462 + v4415)
   t33 = (v4455 ^ v4433)
   t34 = (v4472 * v4422)
   t35 = (v4479 ^ v4411)
   t36 = (v4492 ^ v4490)
   t37 = (v4494 * v4490)
   t38 = (v4505 >> 0x3c)
   t39 = (v4514 >> 0x20)
   t40 = (v4516 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
   t41 = (v4530 ^ v4483)
   t42 = (v4523 ^ v4501)
   t43 = (v4539 * v4490)
   t44 = (v4546 ^ v4411)
   t45 = (v4557 ^ v4550)
   t46 = (v4559 | v4532)
   t47 = concat(0x0, ((v4601 == 1) ? 0x1 : 0x0))
   t48 = (v4607 ^ v4605)
   t49 = (v4609 * v4605)
   t50 = (v4620 >> 0x3c)
   t51 = (v4629 >> 0x20)
   t52 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
   t53 = (v4638 ^ v4616)
   t54 = (v4645 * v4605)
   t55 = (v4652 ^ v4411)
   t56 = concat(0x0, ((v4678 == 1) ? 0x1 : 0x0))
   t57 = (v4684 ^ v4682)
   t58 = (v4686 * v4682)
   t59 = (v4697 >> 0x3c)
   t60 = (v4706 >> 0x20)
   t61 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t62 = zext<?>(v4722)
   t63 = (v4723 * v4464)
   t64 = (v4715 ^ v4693)
   t65 = (v4734 * v4682)
   t66 = (v4747 ^ v4745)
   t67 = (v4749 * v4745)
   t68 = (v4760 >> 0x3c)
   t69 = (v4769 >> 0x20)
   t70 = (v4771 >> (zext<64>(extract<7:0>(v4762)) & 0x3f))
   t71 = (v4778 ^ v4756)
   t72 = (v4785 * v4745)
   t73 = (v4831 - v4730)
   t74 = (v4833 + 0x8781e)
   t75 = (v4792 ^ v4741)
   t76 = concat(0x0, ((v4875 == 1) ? 0x1 : 0x0))
   t77 = (v4894 ^ v4892)
   t78 = (v4896 * v4892)
   t79 = (v4907 >> 0x3c)
   t80 = (v4916 >> 0x20)
   t81 = (v4918 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
   t82 = (v4925 ^ v4903)
   t83 = (v4932 * v4892)
   t84 = (v4939 ^ v4741)
   t85 = concat(0x0, ((v4965 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4969)
   t87 = (v4981 ^ v4979)
   t88 = (v4983 * v4979)
   t89 = (v4994 >> 0x3c)
   t90 = (v5003 >> 0x20)
   t91 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
   t92 = (v5012 ^ v4990)
   t93 = (v5019 * v4979)
   t94 = zext<?>(v5030)
   t95 = concat(extract<63:8>(v5031), (((v4875 == 1) ? 0x1 : 0x0) & ((v4965 == 1) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v5031), 0x0)
   t97 = (v5026 ^ v4741)
   t98 = concat(0x0, ((v5071 == 1) ? 0x1 : 0x0))
   t99 = (v5084 ^ v5082)
  t100 = (v5086 * v5082)
  t101 = (v5097 >> 0x3c)
  t102 = (v5106 >> 0x20)
  t103 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
  t104 = (v5115 ^ v5093)
  t105 = (v5122 * v5082)
  t106 = (v5129 ^ v4741)
  t107 = (v5159 - v5151)
  t108 = (v5169 + v5161)
  t109 = (v5622 - v5614)
  t110 = (v5672 + v5624)
  t111 = (v5750 - v5748)
  t112 = (v5700 - v5614)
  t113 = (v5843 + v5793)
  t114 = (v6186 - v5614)
  t115 = (v6225 + v6217)
  t116 = (v5748 + v2975)
  t117 = (v6259 + v6251)
  t118 = (v6303 * v6305)
  t119 = (v6307 - v6311)
  t120 = (v6333 * v6305)
  t121 = (v6305 - v6325)
  t122 = (v6335 - v6325)
  t123 = -(v6325)
  t124 = zext<?>(v6547)
  t125 = zext<?>(v6557)
  t126 = (v7193 & v7191)
  t127 = (v7157 & v7191)
  t128 = (v7146 >> 0x23)
  t129 = zext<?>(v7225)
  t130 = zext<?>(v7241)
  t131 = zext<?>(v7265)
  t132 = -(v7171)
  t133 = (v7266 << 0x23)
  t134 = (v7306 + v7299)
  t135 = -(v7377)
  t136 = -(v7391)
  t137 = (v8090 & 0xffffffffffffff00)
  t138 = (v8099 | v8092)
  t139 = (v8108 * v8101)
  t140 = (v8110 - v8088)
  t141 = -(v8114)
  t142 = (v8201 + v5133)
  t143 = (v8490 + v6284)
  t144 = extract<63:56>(v2048)
  t145 = extract<55:48>(v2048)
  t146 = extract<47:40>(v2048)
  t147 = extract<39:32>(v2048)
  t148 = extract<31:24>(v2048)
  t149 = extract<23:16>(v2048)
  t150 = extract<15:8>(v2048)
  t151 = extract<63:56>(v2050)
  t152 = extract<55:48>(v2050)
  t153 = extract<47:40>(v2050)
  t154 = extract<39:32>(v2050)
  t155 = extract<31:24>(v2050)
  t156 = extract<23:16>(v2050)
  t157 = extract<15:8>(v2050)
  t158 = extract<63:56>(v2054)
  t159 = extract<55:48>(v2054)
  t160 = extract<47:40>(v2054)
  t161 = extract<39:32>(v2054)
  t162 = extract<31:24>(v2054)
  t163 = extract<23:16>(v2054)
  t164 = extract<15:8>(v2054)
  t165 = extract<63:56>(v2058)
  t166 = extract<55:48>(v2058)
  t167 = extract<47:40>(v2058)
  t168 = extract<39:32>(v2058)
  t169 = extract<31:24>(v2058)
  t170 = extract<23:16>(v2058)
  t171 = extract<15:8>(v2058)
  t172 = extract<63:56>(v2056)
  t173 = extract<55:48>(v2056)
  t174 = extract<47:40>(v2056)
  t175 = extract<39:32>(v2056)
  t176 = extract<31:24>(v2056)
  t177 = extract<23:16>(v2056)
  t178 = extract<15:8>(v2056)
  t179 = extract<63:56>(v2051)
  t180 = extract<55:48>(v2051)
  t181 = extract<47:40>(v2051)
  t182 = extract<39:32>(v2051)
  t183 = extract<31:24>(v2051)
  t184 = extract<23:16>(v2051)
  t185 = extract<15:8>(v2051)
  t186 = extract<63:56>(v2053)
  t187 = extract<55:48>(v2053)
  t188 = extract<47:40>(v2053)
  t189 = extract<39:32>(v2053)
  t190 = extract<31:24>(v2053)
  t191 = extract<23:16>(v2053)
  t192 = extract<15:8>(v2053)
  t193 = extract<63:56>(v2055)
  t194 = extract<55:48>(v2055)
  t195 = extract<47:40>(v2055)
  t196 = extract<39:32>(v2055)
  t197 = extract<31:24>(v2055)
  t198 = extract<23:16>(v2055)
  t199 = extract<15:8>(v2055)
  t200 = extract<63:56>(v2057)
  t201 = extract<55:48>(v2057)
  t202 = extract<47:40>(v2057)
  t203 = extract<39:32>(v2057)
  t204 = extract<31:24>(v2057)
  t205 = extract<23:16>(v2057)
  t206 = extract<15:8>(v2057)
  t207 = extract<63:56>(v2403)
  t208 = extract<55:48>(v2403)
  t209 = extract<47:40>(v2403)
  t210 = extract<39:32>(v2403)
  t211 = extract<31:24>(v2403)
  t212 = extract<23:16>(v2403)
  t213 = extract<15:8>(v2403)
  t214 = extract<63:56>(v2059)
  t215 = extract<55:48>(v2059)
  t216 = extract<47:40>(v2059)
  t217 = extract<39:32>(v2059)
  t218 = extract<31:24>(v2059)
  t219 = extract<23:16>(v2059)
  t220 = extract<15:8>(v2059)
  t221 = extract<63:56>(v2049)
  t222 = extract<55:48>(v2049)
  t223 = extract<47:40>(v2049)
  t224 = extract<39:32>(v2049)
  t225 = extract<31:24>(v2049)
  t226 = extract<23:16>(v2049)
  t227 = extract<15:8>(v2049)
  t228 = extract<63:56>(v2988)
  t229 = extract<55:48>(v2988)
  t230 = extract<47:40>(v2988)
  t231 = extract<39:32>(v2988)
  t232 = extract<31:24>(v2988)
  t233 = extract<23:16>(v2988)
  t234 = extract<15:8>(v2988)
  t235 = extract<63:56>(v3027)
  t236 = extract<55:48>(v3027)
  t237 = extract<47:40>(v3027)
  t238 = extract<39:32>(v3027)
  t239 = extract<31:24>(v3027)
  t240 = extract<23:16>(v3027)
  t241 = extract<15:8>(v3027)
  t242 = extract<63:56>(v3040)
  t243 = extract<55:48>(v3040)
  t244 = extract<47:40>(v3040)
  t245 = extract<39:32>(v3040)
  t246 = extract<31:24>(v3040)
  t247 = extract<23:16>(v3040)
  t248 = extract<15:8>(v3040)
  t249 = extract<63:56>(v3053)
  t250 = extract<55:48>(v3053)
  t251 = extract<47:40>(v3053)
  t252 = extract<39:32>(v3053)
  t253 = extract<31:24>(v3053)
  t254 = extract<23:16>(v3053)
  t255 = extract<15:8>(v3053)
  t256 = extract<63:56>(v3066)
  t257 = extract<55:48>(v3066)
  t258 = extract<47:40>(v3066)
  t259 = extract<39:32>(v3066)
  t260 = extract<31:24>(v3066)
  t261 = extract<23:16>(v3066)
  t262 = extract<15:8>(v3066)
  t263 = extract<63:56>(v3092)
  t264 = extract<55:48>(v3092)
  t265 = extract<47:40>(v3092)
  t266 = extract<39:32>(v3092)
  t267 = extract<31:24>(v3092)
  t268 = extract<23:16>(v3092)
  t269 = extract<15:8>(v3092)
  t270 = extract<63:56>(v3118)
  t271 = extract<55:48>(v3118)
  t272 = extract<47:40>(v3118)
  t273 = extract<39:32>(v3118)
  t274 = extract<31:24>(v3118)
  t275 = extract<23:16>(v3118)
  t276 = extract<15:8>(v3118)
  t277 = extract<63:56>(v3157)
  t278 = extract<55:48>(v3157)
  t279 = extract<47:40>(v3157)
  t280 = extract<39:32>(v3157)
  t281 = extract<31:24>(v3157)
  t282 = extract<23:16>(v3157)
  t283 = extract<15:8>(v3157)
  t284 = (extract<31:0>(v4202) + zext<?>(v4211))
  t285 = extract<63:56>(v4256)
  t286 = extract<55:48>(v4256)
  t287 = extract<47:40>(v4256)
  t288 = extract<39:32>(v4256)
  t289 = extract<31:24>(v4256)
  t290 = extract<23:16>(v4256)
  t291 = extract<15:8>(v4256)
  t292 = extract<63:56>(v4570)
  t293 = extract<55:48>(v4570)
  t294 = extract<47:40>(v4570)
  t295 = extract<39:32>(v4570)
  t296 = extract<31:24>(v4570)
  t297 = extract<23:16>(v4570)
  t298 = extract<15:8>(v4570)
  t299 = (v4656 - v4663)
  t300 = (extract<31:0>(v4680) & extract<31:0>(v4603))
  t301 = (v4853 - v4860)
  t302 = (v4943 - v4950)
  t303 = extract<31:0>(v4967)
  t304 = ((v4965 == 1) ? 0x1 : 0x0)
  t305 = extract<31:0>(v4879)
  t306 = (v5049 - v5056)
  t307 = ((v5071 == 1) ? 0x1 : 0x0)
  t308 = extract<31:0>(v5073)
  t309 = extract<63:56>(v5133)
  t310 = extract<55:48>(v5133)
  t311 = extract<47:40>(v5133)
  t312 = extract<39:32>(v5133)
  t313 = extract<31:24>(v5133)
  t314 = extract<23:16>(v5133)
  t315 = extract<15:8>(v5133)
  t316 = extract<63:56>(v6284)
  t317 = extract<55:48>(v6284)
  t318 = extract<47:40>(v6284)
  t319 = extract<39:32>(v6284)
  t320 = extract<31:24>(v6284)
  t321 = extract<23:16>(v6284)
  t322 = extract<15:8>(v6284)
  t323 = (extract<31:0>(v6545) & extract<31:0>(v4967))
  t324 = extract<63:56>(v6831)
  t325 = extract<55:48>(v6831)
  t326 = extract<47:40>(v6831)
  t327 = extract<39:32>(v6831)
  t328 = extract<31:24>(v6831)
  t329 = extract<23:16>(v6831)
  t330 = extract<15:8>(v6831)
  t331 = extract<63:56>(v6951)
  t332 = extract<55:48>(v6951)
  t333 = extract<47:40>(v6951)
  t334 = extract<39:32>(v6951)
  t335 = extract<31:24>(v6951)
  t336 = extract<23:16>(v6951)
  t337 = extract<15:8>(v6951)
  t338 = extract<63:56>(v6485)
  t339 = extract<55:48>(v6485)
  t340 = extract<47:40>(v6485)
  t341 = extract<39:32>(v6485)
  t342 = extract<31:24>(v6485)
  t343 = extract<23:16>(v6485)
  t344 = extract<15:8>(v6485)
  t345 = extract<63:56>(v7099)
  t346 = extract<55:48>(v7099)
  t347 = extract<47:40>(v7099)
  t348 = extract<39:32>(v7099)
  t349 = extract<31:24>(v7099)
  t350 = extract<23:16>(v7099)
  t351 = extract<15:8>(v7099)
  t352 = extract<31:0>(v7216)
  t353 = (v7202 - v7195)
  t354 = (extract<31:0>(v7216) + zext<?>(v7235))
  t355 = (v7241 - (v7225 + zext<?>(v7259)))
  t356 = extract<63:56>(v7134)
  t357 = extract<55:48>(v7134)
  t358 = extract<47:40>(v7134)
  t359 = extract<39:32>(v7134)
  t360 = extract<31:24>(v7134)
  t361 = extract<23:16>(v7134)
  t362 = extract<15:8>(v7134)
  t363 = extract<63:56>(v7350)
  t364 = extract<55:48>(v7350)
  t365 = extract<47:40>(v7350)
  t366 = extract<39:32>(v7350)
  t367 = extract<31:24>(v7350)
  t368 = extract<23:16>(v7350)
  t369 = extract<15:8>(v7350)
  t370 = extract<63:56>(v7524)
  t371 = extract<55:48>(v7524)
  t372 = extract<47:40>(v7524)
  t373 = extract<39:32>(v7524)
  t374 = extract<31:24>(v7524)
  t375 = extract<23:16>(v7524)
  t376 = extract<15:8>(v7524)
  t377 = extract<63:56>(v8182)
  t378 = extract<55:48>(v8182)
  t379 = extract<47:40>(v8182)
  t380 = extract<39:32>(v8182)
  t381 = extract<31:24>(v8182)
  t382 = extract<23:16>(v8182)
  t383 = extract<15:8>(v8182)
  t384 = extract<7:0>(v8564)
  t385 = (0x2 * extract<7:0>(v8564))
  t386 = (0x3 * extract<7:0>(v8564))
  t387 = (0x4 * extract<7:0>(v8564))
  t388 = (0x5 * extract<7:0>(v8564))
  t389 = (0x6 * extract<7:0>(v8564))
  t390 = (0x7 * extract<7:0>(v8564))
  t391 = (0x8 * extract<7:0>(v8564))
  t392 = (0x9 * extract<7:0>(v8564))
  t393 = (0xa * extract<7:0>(v8564))
  t394 = (0xb * extract<7:0>(v8564))
  t395 = (0xc * extract<7:0>(v8564))
  t396 = (0xd * extract<7:0>(v8564))
  t397 = (0xe * extract<7:0>(v8564))
  t398 = (0xf * extract<7:0>(v8564))
  t399 = (0x10 * extract<7:0>(v8564))
  t400 = (0x11 * extract<7:0>(v8564))
  t401 = (0x12 * extract<7:0>(v8564))
  t402 = (0x13 * extract<7:0>(v8564))
  t403 = (0x14 * extract<7:0>(v8564))
  t404 = (0x15 * extract<7:0>(v8564))
  t405 = (0x16 * extract<7:0>(v8564))
  t406 = (0x17 * extract<7:0>(v8564))
  t407 = (0x18 * extract<7:0>(v8564))
  t408 = (0x19 * extract<7:0>(v8564))
  t409 = (0x1a * extract<7:0>(v8564))
  t410 = (0x1b * extract<7:0>(v8564))
  t411 = (0x1c * extract<7:0>(v8564))
  t412 = (0x1d * extract<7:0>(v8564))
  t413 = (0x1e * extract<7:0>(v8564))
  t414 = (0x1f * extract<7:0>(v8564))
  t415 = (0x20 * extract<7:0>(v8564))
  t416 = (0x21 * extract<7:0>(v8564))
  t417 = (0x22 * extract<7:0>(v8564))
  t418 = (0x23 * extract<7:0>(v8564))
  t419 = (0x24 * extract<7:0>(v8564))
  t420 = (0x25 * extract<7:0>(v8564))
  t421 = (0x26 * extract<7:0>(v8564))
  t422 = (0x27 * extract<7:0>(v8564))
  t423 = (0x28 * extract<7:0>(v8564))
  t424 = (0x29 * extract<7:0>(v8564))
  t425 = (0x2a * extract<7:0>(v8564))
  t426 = (0x2b * extract<7:0>(v8564))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dc902: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14148b8b8: mov rbp, rsp
    rbp = v2770;

    // 0x14148b8c2: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14148b8ce: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14148b903: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14148b927: mov rcx, r8
    rcx = v2792;

    // 0x14148b955: mov r10, r13
    r10 = v2939;

    // 0x14148b95b: mov rdx, r10
    rdx = v2943;

    // 0x14148b972: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14148b97d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14148b99e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14148b9aa: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14148b9b6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14148b9c5: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14148b9d4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14148b9e3: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14148b9fe: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14148ba28: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14148ba5e: mov r12, rsi
    r12 = v3195;

    // 0x14148ba61: xor r12, r11
    r12 = v3197;

    // 0x14148ba68: mov rcx, r12
    rcx = v3219;

    // 0x14148ba6f: mov rbx, r12
    rbx = v3219;

    // 0x14148ba86: mov rdx, rsi
    rdx = v3195;

    // 0x14148ba89: xor rdx, r12
    rdx = v3255;

    // 0x14148ba90: mov rcx, rdx
    rcx = v3266;

    // 0x14148ba97: mov rax, rdx
    rax = v3266;

    // 0x14148ba9e: shr rax, cl
    rax = v3281;

    // 0x14148bad1: mov rdx, rsi
    rdx = v3195;

    // 0x14148bad4: mov r12, rsi
    r12 = v3195;

    // 0x14148bade: xor rdx, rax
    rdx = v3343;

    // 0x14148bae5: mov rcx, rdx
    rcx = v3367;

    // 0x14148baec: mov r11, rdx
    r11 = v3367;

    // 0x14148bb24: mov rdx, r12
    rdx = v3347;

    // 0x14148bb27: xor rdx, rax
    rdx = v3451;

    // 0x14148bb2e: mov rcx, rdx
    rcx = v3462;

    // 0x14148bb35: mov r11, rdx
    r11 = v3462;

    // 0x14148bb65: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2856;

    // 0x14148bb81: imul r15, rax
    r15 = v2963;

    // 0x14148bb85: mov rsi, rax
    rsi = v3576;

    // 0x14148bb95: mov r8, qword ptr [rbp - 0x10]
    r8 = v2805;

    // 0x14148bbbc: imul r14, rsi
    r14 = v3618;

    // 0x14148bbd0: mov r14, r8
    r14 = v3599;

    // 0x14148bbd3: mov r12, qword ptr [rbp - 0x20]
    r12 = v2792;

    // 0x14148bbda: mov rdx, r13
    rdx = v3669;

    // 0x14148bbfe: imul rbx, rsi
    rbx = v3689;

    // 0x14148bc02: mov r15, rsi
    r15 = v3587;

    // 0x14148bc0c: mov rbx, r9
    rbx = v2854;

    // 0x14148bcb4: sub rax, rcx
    rax = v3919;

    // 0x14148bcc4: imul rdx, r15
    rdx = v3907;

    // 0x14148bcce: add r10, rcx
    r10 = v3957;

    // 0x14148bcdc: add r10, rsi
    r10 = v3965;

    // 0x14148bcf0: mov r12, qword ptr [rbp - 0x98]
    r12 = v3079;

    // 0x14148bcf7: mov rcx, r12
    rcx = v4009;

    // 0x14148bcfd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3092;

    // 0x14148bd01: and rax, rdx
    rax = t1;

    // 0x14148bd04: mov rdi, r12
    rdi = v4009;

    // 0x14148bd0f: shr rdx, 0x21
    rdx = t2;

    // 0x14148bd17: add rdi, rdx
    rdi = v4049;

    // 0x14148bd1d: mov rcx, rdi
    rcx = v4053;

    // 0x14148bd28: mov r9, rdi
    r9 = v4075;

    // 0x14148bd2b: add rcx, rax
    rcx = v4061;

    // 0x14148bd31: mov rsi, rcx
    rsi = v4084;

    // 0x14148bd34: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3040;

    // 0x14148bd3e: add rsi, rsi
    rsi = v4104;

    // 0x14148bd41: lea rax, [rcx + r8]
    rax = v4102;

    // 0x14148bd45: mov rdx, rax
    rdx = v4119;

    // 0x14148bd48: sub rax, rsi
    rax = v4119;

    // 0x14148bd4f: mov rsi, rcx
    rsi = v4084;

    // 0x14148bd5d: mov rsi, r8
    rsi = v4102;

    // 0x14148bd60: shr rsi, 0x29
    rsi = t3;

    // 0x14148bd64: mov rdi, rcx
    rdi = v4084;

    // 0x14148bd7a: and rdx, rsi
    rdx = t4;

    // 0x14148bd7d: shr r8, 0x2a
    r8 = t5;

    // 0x14148bd84: adc r9d, r8d
    r9 = t6;

    // 0x14148bd87: and rax, rsi
    rax = t7;

    // 0x14148bd8d: sbb r9d, ecx
    r9 = t6;

    // 0x14148bd90: shl r9, 0x2a
    r9 = t8;

    // 0x14148bd94: or r9, rax
    r9 = t9;

    // 0x14148bda8: sub rax, r9
    rax = t10;

    // 0x14148bdab: mov r11, r9
    r11 = v4256;

    // 0x14148bdbf: mov r13, qword ptr [rbp - 0x30]
    r13 = v3118;

    // 0x14148bdc3: mov rdi, r13
    rdi = v4303;

    // 0x14148bdc6: xor rdi, rdx
    rdi = t11;

    // 0x14148bdc9: imul rdi, rdx
    rdi = t12;

    // 0x14148bdcd: mov rcx, rdi
    rcx = v4314;

    // 0x14148bdd0: shr rcx, 0x3c
    rcx = t13;

    // 0x14148bdd4: mov rsi, rdi
    rsi = v4314;

    // 0x14148bdd7: shr rsi, 0x20
    rsi = t14;

    // 0x14148bddb: shr rsi, cl
    rsi = t15;

    // 0x14148bde8: add r15, rax
    r15 = t16;

    // 0x14148bdeb: xor rsi, rdi
    rsi = t17;

    // 0x14148bdee: imul rsi, rdx
    rsi = t18;

    // 0x14148bdfc: mov rdi, r13
    rdi = v4303;

    // 0x14148bdff: xor rdi, rdx
    rdi = t19;

    // 0x14148be02: imul rdi, rdx
    rdi = t20;

    // 0x14148be06: mov rcx, rdi
    rcx = v4375;

    // 0x14148be09: shr rcx, 0x3c
    rcx = t21;

    // 0x14148be0d: mov rax, rdi
    rax = v4375;

    // 0x14148be10: shr rax, 0x20
    rax = t22;

    // 0x14148be14: shr rax, cl
    rax = t23;

    // 0x14148be17: xor rax, rdi
    rax = t24;

    // 0x14148be1a: imul rax, rdx
    rax = t25;

    // 0x14148be1e: xor rsi, rax
    rsi = t26;

    // 0x14148be2b: mov r9, r13
    r9 = v4303;

    // 0x14148be2e: xor r9, r8
    r9 = t27;

    // 0x14148be31: imul r9, r8
    r9 = t28;

    // 0x14148be35: mov rcx, r9
    rcx = v4433;

    // 0x14148be38: shr rcx, 0x3c
    rcx = t29;

    // 0x14148be3c: mov rdi, r9
    rdi = v4433;

    // 0x14148be3f: shr rdi, 0x20
    rdi = t30;

    // 0x14148be43: shr rdi, cl
    rdi = t31;

    // 0x14148be50: add rdx, rsi
    rdx = t32;

    // 0x14148be53: xor rdi, r9
    rdi = t33;

    // 0x14148be56: imul rdi, r8
    rdi = t34;

    // 0x14148be5a: xor rdi, rax
    rdi = t35;

    // 0x14148be67: mov r8, r13
    r8 = v4303;

    // 0x14148be6a: xor r8, rsi
    r8 = t36;

    // 0x14148be6d: imul r8, rsi
    r8 = t37;

    // 0x14148be71: mov rcx, r8
    rcx = v4501;

    // 0x14148be74: shr rcx, 0x3c
    rcx = t38;

    // 0x14148be78: mov r9, r8
    r9 = v4501;

    // 0x14148be7b: shr r9, 0x20
    r9 = t39;

    // 0x14148be7f: shr r9, cl
    r9 = t40;

    // 0x14148be8c: xor rcx, rdi
    rcx = t41;

    // 0x14148be8f: xor r9, r8
    r9 = t42;

    // 0x14148be92: imul r9, rsi
    r9 = t43;

    // 0x14148be96: xor r9, rax
    r9 = t44;

    // 0x14148bea3: xor rsi, r9
    rsi = t45;

    // 0x14148beaa: add r15, r11
    r15 = v4288;

    // 0x14148beb6: or rsi, rcx
    rsi = t46;

    // 0x14148beb9: sete dil
    rdi = t47;

    // 0x14148bec7: mov r8, r13
    r8 = v4303;

    // 0x14148beca: xor r8, rsi
    r8 = t48;

    // 0x14148becd: imul r8, rsi
    r8 = t49;

    // 0x14148bed1: mov rcx, r8
    rcx = v4616;

    // 0x14148bed4: shr rcx, 0x3c
    rcx = t50;

    // 0x14148bed8: mov r9, r8
    r9 = v4616;

    // 0x14148bedb: shr r9, 0x20
    r9 = t51;

    // 0x14148bedf: shr r9, cl
    r9 = t52;

    // 0x14148bee2: xor r9, r8
    r9 = t53;

    // 0x14148bee5: imul r9, rsi
    r9 = t54;

    // 0x14148bee9: xor r9, rax
    r9 = t55;

    // 0x14148befb: sete al
    rax = t56;

    // 0x14148bf08: mov r9, r13
    r9 = v4303;

    // 0x14148bf0b: xor r9, r8
    r9 = t57;

    // 0x14148bf0e: imul r9, r8
    r9 = t58;

    // 0x14148bf12: mov rcx, r9
    rcx = v4693;

    // 0x14148bf15: shr rcx, 0x3c
    rcx = t59;

    // 0x14148bf19: mov rsi, r9
    rsi = v4693;

    // 0x14148bf1c: shr rsi, 0x20
    rsi = t60;

    // 0x14148bf20: shr rsi, cl
    rsi = t61;

    // 0x14148bf23: and eax, edi
    rax = t62;

    // 0x14148bf25: imul rax, rdx
    rax = t63;

    // 0x14148bf29: xor rsi, r9
    rsi = t64;

    // 0x14148bf2c: imul rsi, r8
    rsi = t65;

    // 0x14148bf3a: mov rdi, r13
    rdi = v4303;

    // 0x14148bf3d: xor rdi, rdx
    rdi = t66;

    // 0x14148bf40: imul rdi, rdx
    rdi = t67;

    // 0x14148bf44: mov rcx, rdi
    rcx = v4756;

    // 0x14148bf47: shr rcx, 0x3c
    rcx = t68;

    // 0x14148bf4b: mov r8, rdi
    r8 = v4756;

    // 0x14148bf4e: shr r8, 0x20
    r8 = t69;

    // 0x14148bf52: shr r8, cl
    r8 = t70;

    // 0x14148bf55: xor r8, rdi
    r8 = t71;

    // 0x14148bf58: imul r8, rdx
    r8 = t72;

    // 0x14148bf68: mov r14, qword ptr [rbp - 0x88]
    r14 = v3849;

    // 0x14148bf80: sub rdx, rax
    rdx = t73;

    // 0x14148bf83: add rdx, 0x8781e
    rdx = t74;

    // 0x14148bf8e: xor r8, rsi
    r8 = t75;

    // 0x14148bfa0: sete dil
    rdi = t76;

    // 0x14148bfa4: mov r11, rdi
    r11 = v4877;

    // 0x14148bfb5: mov r8, r13
    r8 = v4303;

    // 0x14148bfb8: xor r8, rdi
    r8 = t77;

    // 0x14148bfbb: imul r8, rdi
    r8 = t78;

    // 0x14148bfbf: mov rcx, r8
    rcx = v4903;

    // 0x14148bfc2: shr rcx, 0x3c
    rcx = t79;

    // 0x14148bfc6: mov r9, r8
    r9 = v4903;

    // 0x14148bfc9: shr r9, 0x20
    r9 = t80;

    // 0x14148bfcd: shr r9, cl
    r9 = t81;

    // 0x14148bfd0: xor r9, r8
    r9 = t82;

    // 0x14148bfd3: imul r9, rdi
    r9 = t83;

    // 0x14148bfd7: xor r9, rsi
    r9 = t84;

    // 0x14148bfe9: sete dil
    rdi = t85;

    // 0x14148bfed: mov r15d, edi
    r15 = t86;

    // 0x14148bffd: mov r8, r13
    r8 = v4303;

    // 0x14148c000: xor r8, rdi
    r8 = t87;

    // 0x14148c003: imul r8, rdi
    r8 = t88;

    // 0x14148c007: mov rcx, r8
    rcx = v4990;

    // 0x14148c00a: shr rcx, 0x3c
    rcx = t89;

    // 0x14148c00e: mov r9, r8
    r9 = v4990;

    // 0x14148c011: shr r9, 0x20
    r9 = t90;

    // 0x14148c015: shr r9, cl
    r9 = t91;

    // 0x14148c018: xor r9, r8
    r9 = t92;

    // 0x14148c01b: imul r9, rdi
    r9 = t93;

    // 0x14148c01f: mov ebx, r11d
    rbx = t94;

    // 0x14148c022: and bl, r15b
    rbx = t95;

    // 0x14148c025: and bl, r14b
    rbx = t96;

    // 0x14148c028: mov r15, r14
    r15 = v4811;

    // 0x14148c02b: xor r9, rsi
    r9 = t97;

    // 0x14148c03e: sete r10b
    r10 = t98;

    // 0x14148c050: mov r9, r13
    r9 = v4303;

    // 0x14148c053: xor r9, rdi
    r9 = t99;

    // 0x14148c056: imul r9, rdi
    r9 = t100;

    // 0x14148c05a: mov rcx, r9
    rcx = v5093;

    // 0x14148c05d: shr rcx, 0x3c
    rcx = t101;

    // 0x14148c061: mov r8, r9
    r8 = v5093;

    // 0x14148c064: shr r8, 0x20
    r8 = t102;

    // 0x14148c068: shr r8, cl
    r8 = t103;

    // 0x14148c06b: xor r8, r9
    r8 = t104;

    // 0x14148c06e: imul r8, rdi
    r8 = t105;

    // 0x14148c072: xor r8, rsi
    r8 = t106;

    // 0x14148c07c: add rdx, rax
    rdx = v4730;

    // 0x14148c07f: mov rax, r8
    rax = v5133;

    // 0x14148c082: sub rax, rdx
    rax = t107;

    // 0x14148c08f: add r13, rax
    r13 = t108;

    // 0x14148c09f: mov r11, rax
    r11 = v5179;

    // 0x14148c0a2: mov r8, rax
    r8 = v5179;

    // 0x14148c0a5: xor r11, rdi
    r11 = v5181;

    // 0x14148c0ac: mov rcx, r11
    rcx = v5194;

    // 0x14148c0b3: mov rsi, r11
    rsi = v5194;

    // 0x14148c0c7: mov r14, rax
    r14 = v5179;

    // 0x14148c0ca: xor r14, r9
    r14 = v5223;

    // 0x14148c0d1: mov rcx, r14
    rcx = v5234;

    // 0x14148c0d8: mov rax, r14
    rax = v5234;

    // 0x14148c123: mov rdi, r8
    rdi = v5185;

    // 0x14148c126: xor rdi, rsi
    rdi = v5344;

    // 0x14148c12d: mov rcx, rdi
    rcx = v5355;

    // 0x14148c134: mov r9, rdi
    r9 = v5355;

    // 0x14148c15b: mov r11, rsi
    r11 = v5419;

    // 0x14148c16c: mov rdi, r8
    rdi = v5185;

    // 0x14148c176: xor rdi, rsi
    rdi = v5434;

    // 0x14148c17d: mov rcx, rdi
    rcx = v5456;

    // 0x14148c184: mov r9, rdi
    r9 = v5456;

    // 0x14148c1c1: mov rdi, r8
    rdi = v5185;

    // 0x14148c1c4: xor rdi, rsi
    rdi = v5545;

    // 0x14148c1cb: mov rcx, rdi
    rcx = v5556;

    // 0x14148c1d2: mov r8, rdi
    r8 = v5556;

    // 0x14148c1ed: add r13, rdx
    r13 = v5151;

    // 0x14148c1f0: mov rax, r8
    rax = v5596;

    // 0x14148c1f3: sub rax, r13
    rax = t109;

    // 0x14148c200: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3195;

    // 0x14148c207: xor rsi, rdx
    rsi = v5632;

    // 0x14148c20e: mov rcx, rsi
    rcx = v5643;

    // 0x14148c215: mov rdi, rsi
    rdi = v5643;

    // 0x14148c229: add r15, rax
    r15 = t110;

    // 0x14148c237: mov r9, rdi
    r9 = v5693;

    // 0x14148c24f: mov r12, qword ptr [rbp - 0x90]
    r12 = v2854;

    // 0x14148c25c: lea rdi, [r15 + r13]
    rdi = v5614;

    // 0x14148c26a: sub r10, rdi
    r10 = t111;

    // 0x14148c278: sub r9, r13
    r9 = t112;

    // 0x14148c27b: sub r9, r15
    r9 = v5777;

    // 0x14148c27e: sub r9, r10
    r9 = v5785;

    // 0x14148c28b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3105;

    // 0x14148c292: mov rbx, rsi
    rbx = v5803;

    // 0x14148c295: xor rbx, r11
    rbx = v5801;

    // 0x14148c29c: mov rcx, rbx
    rcx = v5814;

    // 0x14148c2a3: mov rdx, rbx
    rdx = v5814;

    // 0x14148c2b7: add r8, r9
    r8 = t113;

    // 0x14148c2cb: mov r11, rsi
    r11 = v5803;

    // 0x14148c2ce: xor r11, r9
    r11 = v5864;

    // 0x14148c2d5: mov rcx, r11
    rcx = v5875;

    // 0x14148c2dc: mov r14, r11
    r14 = v5875;

    // 0x14148c2ed: mov rax, qword ptr [rbp - 0x48]
    rax = v3587;

    // 0x14148c31b: mov r11, rsi
    r11 = v5803;

    // 0x14148c31e: xor r11, r9
    r11 = v5965;

    // 0x14148c325: mov rcx, r11
    rcx = v5976;

    // 0x14148c32c: mov r14, r11
    r14 = v5976;

    // 0x14148c35e: mov rax, rsi
    rax = v5803;

    // 0x14148c361: xor rax, r9
    rax = v6042;

    // 0x14148c368: mov rcx, rax
    rcx = v6053;

    // 0x14148c36f: mov r14, rax
    r14 = v6053;

    // 0x14148c3a0: mov rbx, rax
    rbx = v6128;

    // 0x14148c3ad: xor rsi, rax
    rsi = v6137;

    // 0x14148c3b4: mov rcx, rsi
    rcx = v6146;

    // 0x14148c3bb: mov r11, rsi
    r11 = v6146;

    // 0x14148c3cf: sub r11, r13
    r11 = t114;

    // 0x14148c3d2: sub r11, r15
    r11 = v6193;

    // 0x14148c3d5: sub r11, r10
    r11 = v6201;

    // 0x14148c3d8: sub r11, r8
    r11 = v6209;

    // 0x14148c3e5: add rax, r11
    rax = t115;

    // 0x14148c3e8: add rdi, qword ptr [rbp - 0xf0]
    rdi = t116;

    // 0x14148c3ef: add rdi, r10
    rdi = v6235;

    // 0x14148c3f2: add rdi, r8
    rdi = v6243;

    // 0x14148c3ff: add rcx, rdi
    rcx = t117;

    // 0x14148c40a: add rcx, rax
    rcx = v6261;

    // 0x14148c41e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2988;

    // 0x14148c422: imul rax, rsi
    rax = t118;

    // 0x14148c426: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3053;

    // 0x14148c42d: sub rax, rcx
    rax = t119;

    // 0x14148c435: add rax, rcx
    rax = v6311;

    // 0x14148c442: imul rdx, rsi
    rdx = t120;

    // 0x14148c446: sub rsi, rax
    rsi = t121;

    // 0x14148c449: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5287;

    // 0x14148c451: sub rdx, rax
    rdx = t122;

    // 0x14148c454: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2805;

    // 0x14148c45e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3810;

    // 0x14148c468: sub rdx, rdi
    rdx = v6353;

    // 0x14148c470: sub r8, rax
    r8 = t123;

    // 0x14148c473: sub r8, rdi
    r8 = v6399;

    // 0x14148c47a: sub r8, rdx
    r8 = v6407;

    // 0x14148c47d: add rax, rcx
    rax = v6325;

    // 0x14148c480: sub rsi, rcx
    rsi = v6339;

    // 0x14148c488: add rax, r8
    rax = v6425;

    // 0x14148c48b: sub rsi, r8
    rsi = v6433;

    // 0x14148c48e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5917;

    // 0x14148c492: or rcx, rbx
    rcx = v6135;

    // 0x14148c49d: add rsi, rax
    rsi = v6445;

    // 0x14148c4aa: mov r9, qword ptr [rbp - 0x140]
    r9 = v3014;

    // 0x14148c4b1: mov rcx, r9
    rcx = v6495;

    // 0x14148c4c2: mov rax, r9
    rax = v6495;

    // 0x14148c4cf: add rdx, rcx
    rdx = v6499;

    // 0x14148c4d2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3001;

    // 0x14148c4dd: add r11, rdx
    r11 = v6523;

    // 0x14148c4e0: mov r14, qword ptr [rbp - 0x20]
    r14 = v4877;

    // 0x14148c4e4: and r14d, dword ptr [rbp - 0x70]
    r14 = t124;

    // 0x14148c4e8: mov r15, qword ptr [rbp - 0x88]
    r15 = v3849;

    // 0x14148c4ef: mov eax, dword ptr [rbp - 0x6c]
    rax = t125;

    // 0x14148c507: or r14, rax
    r14 = v6585;

    // 0x14148c50a: mov r10, r14
    r10 = v6592;

    // 0x14148c51f: mov rdi, r10
    rdi = v6612;

    // 0x14148c530: mov rax, r10
    rax = v6612;

    // 0x14148c536: mov r12, rax
    r12 = v6628;

    // 0x14148c539: add rdx, rdi
    rdx = v6620;

    // 0x14148c540: mov rdi, r14
    rdi = v6643;

    // 0x14148c547: add rdi, rdx
    rdi = v6635;

    // 0x14148c54a: add r12, qword ptr [rbp - 0xf8]
    r12 = v6507;

    // 0x14148c55a: mov r8, qword ptr [rbp - 0x50]
    r8 = v5419;

    // 0x14148c57d: mov rax, r9
    rax = v6495;

    // 0x14148c580: mov r13, r9
    r13 = v6495;

    // 0x14148c586: mov r9, rax
    r9 = v6714;

    // 0x14148c589: add rdx, r15
    rdx = v6704;

    // 0x14148c590: add r11, rdx
    r11 = v6721;

    // 0x14148c5a1: mov rax, r10
    rax = v6612;

    // 0x14148c5a7: mov r10, rax
    r10 = v6749;

    // 0x14148c5aa: add rdx, rbx
    rdx = v6741;

    // 0x14148c5b1: add r14, rdx
    r14 = v6756;

    // 0x14148c5b4: add r9, rax
    r9 = v6749;

    // 0x14148c5c6: add r12, r9
    r12 = v6807;

    // 0x14148c5d6: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3988;

    // 0x14148c5dd: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4570;

    // 0x14148c5e8: mov rax, qword ptr [rbp - 0x90]
    rax = v2854;

    // 0x14148c5ef: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2805;

    // 0x14148c615: mov rax, r13
    rax = v6712;

    // 0x14148c625: add rdx, r8
    rdx = v6896;

    // 0x14148c628: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3001;

    // 0x14148c633: add r8, rdx
    r8 = v6909;

    // 0x14148c636: add rax, r10
    rax = v6754;

    // 0x14148c63c: mov rdx, r8
    rdx = v6939;

    // 0x14148c63f: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x14148c646: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6284;

    // 0x14148c655: sub rax, r9
    rax = v6931;

    // 0x14148c658: sbb rdx, r11
    rdx = v6947;

    // 0x14148c663: mov r8, rdx
    r8 = v7002;

    // 0x14148c669: or rdx, r8
    rdx = v7006;

    // 0x14148c66c: add rax, r12
    rax = v6811;

    // 0x14148c67a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3027;

    // 0x14148c681: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3836;

    // 0x14148c688: sub rdx, rsi
    rdx = v7058;

    // 0x14148c692: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2824;

    // 0x14148c699: or rcx, rax
    rcx = v7079;

    // 0x14148c69c: or rcx, qword ptr [rbp - 0x18]
    rcx = v7081;

    // 0x14148c6a0: imul rdx, rcx
    rdx = v7062;

    // 0x14148c6a4: add rdx, rsi
    rdx = v7095;

    // 0x14148c6ab: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3053;

    // 0x14148c6b2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3195;

    // 0x14148c6b9: sub r11, rdx
    r11 = v7118;

    // 0x14148c6bc: imul r11, rcx
    r11 = v7122;

    // 0x14148c6c0: add r11, rdx
    r11 = v7130;

    // 0x14148c6c3: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3810;

    // 0x14148c6ca: mov rdx, r15
    rdx = v7142;

    // 0x14148c6cd: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3040;

    // 0x14148c6d4: or rdx, r14
    rdx = v7146;

    // 0x14148c6d7: lea rcx, [r15 + r14]
    rcx = v7146;

    // 0x14148c6db: mov rdi, rcx
    rdi = v7155;

    // 0x14148c6e1: mov r12, qword ptr [rbp - 0x58]
    r12 = v5715;

    // 0x14148c6e5: mov rsi, r12
    rsi = v7167;

    // 0x14148c6e8: mov r10, qword ptr [rbp - 0x150]
    r10 = v3066;

    // 0x14148c701: add rdx, r10
    rdx = v7171;

    // 0x14148c70e: mov r9, r14
    r9 = v7146;

    // 0x14148c711: and r9, r8
    r9 = t126;

    // 0x14148c714: and rdi, r8
    rdi = t127;

    // 0x14148c71b: shr r14, 0x23
    r14 = t128;

    // 0x14148c722: or ebx, r14d
    rbx = t129;

    // 0x14148c728: adc r15d, r14d
    r15 = t130;

    // 0x14148c731: sbb r15d, ebx
    r15 = t131;

    // 0x14148c749: sub rcx, r10
    rcx = t132;

    // 0x14148c74c: shl r15, 0x23
    r15 = t133;

    // 0x14148c750: add rcx, rdi
    rcx = v7291;

    // 0x14148c753: add rcx, r15
    rcx = t134;

    // 0x14148c756: mov r10, qword ptr [rbp - 0x28]
    r10 = v5760;

    // 0x14148c75e: add rdx, rcx
    rdx = v7183;

    // 0x14148c761: sub rdi, rcx
    rdi = v7287;

    // 0x14148c764: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6463;

    // 0x14148c76c: add rdi, rdx
    rdi = v7328;

    // 0x14148c780: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3079;

    // 0x14148c78b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4256;

    // 0x14148c792: sub rcx, rsi
    rcx = t135;

    // 0x14148c79a: add rcx, rsi
    rcx = v7377;

    // 0x14148c7ab: sub rdx, rcx
    rdx = t136;

    // 0x14148c7ae: mov rdi, rdx
    rdi = v7405;

    // 0x14148c7b1: mov r9, qword ptr [rbp - 0x30]
    r9 = v5287;

    // 0x14148c7b9: sub rsi, rcx
    rsi = t136;

    // 0x14148c7bc: sub rsi, rdi
    rsi = v7421;

    // 0x14148c7c3: mov r8, qword ptr [rbp - 0x160]
    r8 = v3170;

    // 0x14148c7ca: sub r8, rcx
    r8 = t136;

    // 0x14148c7cd: sub r8, rdi
    r8 = v7443;

    // 0x14148c7d0: add rdi, rsi
    rdi = v7437;

    // 0x14148c7d3: sub r8, rsi
    r8 = v7451;

    // 0x14148c7d6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5917;

    // 0x14148c7da: or rsi, r10
    rsi = v7322;

    // 0x14148c7e1: add rcx, rdi
    rcx = v7391;

    // 0x14148c7e4: sub rdx, rdi
    rdx = v7405;

    // 0x14148c7e7: add rcx, r8
    rcx = v7488;

    // 0x14148c7ea: sub rdx, r8
    rdx = v7496;

    // 0x14148c7f2: add rdx, rcx
    rdx = v7504;

    // 0x14148c7fc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3780;

    // 0x14148c803: or rcx, rax
    rcx = v7543;

    // 0x14148c806: or rcx, r10
    rcx = v7545;

    // 0x14148c809: or rcx, r12
    rcx = v7552;

    // 0x14148c80c: or rcx, r9
    rcx = v7559;

    // 0x14148c80f: or rcx, rbx
    rcx = v7566;

    // 0x14148c81c: imul rax, rcx
    rax = v7580;

    // 0x14148c83f: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3144;

    // 0x14148c846: mov rcx, rsi
    rcx = v7602;

    // 0x14148c857: mov rax, rsi
    rax = v7602;

    // 0x14148c85d: mov rdi, rax
    rdi = v7614;

    // 0x14148c860: add rdx, rcx
    rdx = v7606;

    // 0x14148c863: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3131;

    // 0x14148c86e: add r8, rdx
    r8 = v7621;

    // 0x14148c871: mov r12, qword ptr [rbp - 0x20]
    r12 = v6592;

    // 0x14148c875: mov r10, r12
    r10 = v7643;

    // 0x14148c886: mov r9, r12
    r9 = v7647;

    // 0x14148c897: mov rax, r12
    rax = v7647;

    // 0x14148c89d: mov rcx, rax
    rcx = v7663;

    // 0x14148c8a0: add rdx, r9
    rdx = v7655;

    // 0x14148c8a7: mov r9, r10
    r9 = v7678;

    // 0x14148c8ae: add r9, rdx
    r9 = v7670;

    // 0x14148c8b1: add rcx, rdi
    rcx = v7619;

    // 0x14148c8cf: mov rax, rsi
    rax = v7602;

    // 0x14148c8d5: mov rdi, rax
    rdi = v7722;

    // 0x14148c8d8: add rdx, r8
    rdx = v7714;

    // 0x14148c8df: add r15, rdx
    r15 = v7729;

    // 0x14148c8f0: mov rax, r12
    rax = v7647;

    // 0x14148c8f6: mov r8, rax
    r8 = v7757;

    // 0x14148c8f9: add rdx, r14
    rdx = v7749;

    // 0x14148c900: add r10, rdx
    r10 = v7764;

    // 0x14148c903: add rdi, rax
    rdi = v7757;

    // 0x14148c909: mov rax, qword ptr [rbp - 0x50]
    rax = v6695;

    // 0x14148c915: add rcx, rdi
    rcx = v7806;

    // 0x14148c91f: mov rax, rsi
    rax = v7602;

    // 0x14148c92f: add rdx, r11
    rdx = v7826;

    // 0x14148c932: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3131;

    // 0x14148c93d: add r11, rdx
    r11 = v7839;

    // 0x14148c940: add rax, r8
    rax = v7762;

    // 0x14148c946: sub rax, rdi
    rax = v7861;

    // 0x14148c949: sbb r11, r15
    r11 = v7869;

    // 0x14148c94c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6887;

    // 0x14148c957: or rdx, r11
    rdx = v7895;

    // 0x14148c95a: add rax, rcx
    rax = v7810;

    // 0x14148c960: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x14148c989: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5185;

    // 0x14148c990: mov rdx, rdi
    rdx = v7964;

    // 0x14148c993: xor rdx, rax
    rdx = v7962;

    // 0x14148c99a: mov rcx, rdx
    rcx = v7975;

    // 0x14148c9a1: mov rsi, rdx
    rsi = v7975;

    // 0x14148c9ba: mov rsi, rdi
    rsi = v7964;

    // 0x14148c9bd: xor rsi, rdx
    rsi = v8015;

    // 0x14148c9c4: mov rcx, rsi
    rcx = v8026;

    // 0x14148c9c7: mov rdi, rsi
    rdi = v8026;

    // 0x14148c9e2: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3157;

    // 0x14148c9e9: mov rax, rsi
    rax = v8088;

    // 0x14148c9ec: and rax, 0xffffffffffffff00
    rax = t137;

    // 0x14148c9f5: or rcx, rax
    rcx = t138;

    // 0x14148ca02: imul rax, rcx
    rax = t139;

    // 0x14148ca06: mov rcx, rsi
    rcx = v8088;

    // 0x14148ca09: sub rax, rsi
    rax = t140;

    // 0x14148ca0c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5715;

    // 0x14148ca14: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3823;

    // 0x14148ca1b: sub rdx, rcx
    rdx = t141;

    // 0x14148ca1e: sub rdx, rax
    rdx = v8132;

    // 0x14148ca21: mov r10, qword ptr [rbp - 0x28]
    r10 = v5760;

    // 0x14148ca29: add rdx, rax
    rdx = v8126;

    // 0x14148ca2c: add rcx, rdx
    rcx = v8114;

    // 0x14148ca37: add rdx, rcx
    rdx = v8162;

    // 0x14148ca4c: add rax, qword ptr [rbp - 0x130]
    rax = t142;

    // 0x14148ca53: mov r11, qword ptr [rbp - 0x30]
    r11 = v5287;

    // 0x14148ca5b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5596;

    // 0x14148ca62: sub rdx, rax
    rdx = v8217;

    // 0x14148ca76: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5693;

    // 0x14148ca7d: sub rdx, rax
    rdx = v8241;

    // 0x14148ca80: sub rdx, rcx
    rdx = v8243;

    // 0x14148ca83: mov rdi, rdx
    rdi = v8251;

    // 0x14148ca93: add rax, qword ptr [rbp - 0xf0]
    rax = v2975;

    // 0x14148ca9a: add rax, rcx
    rax = v8271;

    // 0x14148caaa: mov r9, qword ptr [rbp - 0x48]
    r9 = v5917;

    // 0x14148cab2: add rcx, rdx
    rcx = v8289;

    // 0x14148cabd: mov r8, qword ptr [rbp - 0x40]
    r8 = v4813;

    // 0x14148cac1: mov rax, r8
    rax = v8322;

    // 0x14148cadc: add rcx, r8
    rcx = v8332;

    // 0x14148caf1: sub r8, rcx
    r8 = v8328;

    // 0x14148caf4: add rdx, r8
    rdx = v8346;

    // 0x14148cafb: sub r8, rdx
    r8 = v8352;

    // 0x14148cb08: add rsi, r8
    rsi = v8380;

    // 0x14148cb0f: sub r8, rsi
    r8 = v8372;

    // 0x14148cb1c: add rdi, r8
    rdi = v8402;

    // 0x14148cb23: sub r8, rdi
    r8 = v8394;

    // 0x14148cb26: mov r9, r8
    r9 = v8416;

    // 0x14148cb33: add r8, r9
    r8 = v8426;

    // 0x14148cb3b: add rax, qword ptr [rbp - 0x60]
    rax = v2856;

    // 0x14148cb3f: add rax, rcx
    rax = v8440;

    // 0x14148cb42: add rax, rdx
    rax = v8448;

    // 0x14148cb45: add rax, rsi
    rax = v8456;

    // 0x14148cb48: add rax, rdi
    rax = v8464;

    // 0x14148cb4b: add rax, r8
    rax = v8472;

    // 0x14148cb5b: add rcx, qword ptr [rbp - 0xa0]
    rcx = t143;

    // 0x14148cb69: pop rbp
    rbp = v2057;

    // 0x140414782: mov rsp, r12
    rsp = v7927;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6485;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7099;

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
    rsi = v7134;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7350;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7524;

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
    r10 = v7596;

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
    rdx = v8182;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140414792: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t144;
    *(uint8_t*)0x7fff001fee4e = t145;
    *(uint8_t*)0x7fff001fee4d = t146;
    *(uint8_t*)0x7fff001fee4c = t147;
    *(uint8_t*)0x7fff001fee4b = t148;
    *(uint8_t*)0x7fff001fee4a = t149;
    *(uint8_t*)0x7fff001fee49 = t150;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t151;
    *(uint8_t*)0x7fff001fee76 = t152;
    *(uint8_t*)0x7fff001fee75 = t153;
    *(uint8_t*)0x7fff001fee74 = t154;
    *(uint8_t*)0x7fff001fee73 = t155;
    *(uint8_t*)0x7fff001fee72 = t156;
    *(uint8_t*)0x7fff001fee71 = t157;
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
    *(uint8_t*)0x7fff001fee97 = t158;
    *(uint8_t*)0x7fff001fee96 = t159;
    *(uint8_t*)0x7fff001fee95 = t160;
    *(uint8_t*)0x7fff001fee94 = t161;
    *(uint8_t*)0x7fff001fee93 = t162;
    *(uint8_t*)0x7fff001fee92 = t163;
    *(uint8_t*)0x7fff001fee91 = t164;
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
    *(uint8_t*)0x7fff001feecf = t165;
    *(uint8_t*)0x7fff001feece = t166;
    *(uint8_t*)0x7fff001feecd = t167;
    *(uint8_t*)0x7fff001feecc = t168;
    *(uint8_t*)0x7fff001feecb = t169;
    *(uint8_t*)0x7fff001feeca = t170;
    *(uint8_t*)0x7fff001feec9 = t171;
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
    *(uint8_t*)0x7fff001fee27 = t172;
    *(uint8_t*)0x7fff001fee26 = t173;
    *(uint8_t*)0x7fff001fee25 = t174;
    *(uint8_t*)0x7fff001fee24 = t175;
    *(uint8_t*)0x7fff001fee23 = t176;
    *(uint8_t*)0x7fff001fee22 = t177;
    *(uint8_t*)0x7fff001fee21 = t178;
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
    *(uint8_t*)0x7fff001fef2f = t179;
    *(uint8_t*)0x7fff001fef2e = t180;
    *(uint8_t*)0x7fff001fef2d = t181;
    *(uint8_t*)0x7fff001fef2c = t182;
    *(uint8_t*)0x7fff001fef2b = t183;
    *(uint8_t*)0x7fff001fef2a = t184;
    *(uint8_t*)0x7fff001fef29 = t185;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t186;
    *(uint8_t*)0x7fff001fef3e = t187;
    *(uint8_t*)0x7fff001fef3d = t188;
    *(uint8_t*)0x7fff001fef3c = t189;
    *(uint8_t*)0x7fff001fef3b = t190;
    *(uint8_t*)0x7fff001fef3a = t191;
    *(uint8_t*)0x7fff001fef39 = t192;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t193;
    *(uint8_t*)0x7fff001fef46 = t194;
    *(uint8_t*)0x7fff001fef45 = t195;
    *(uint8_t*)0x7fff001fef44 = t196;
    *(uint8_t*)0x7fff001fef43 = t197;
    *(uint8_t*)0x7fff001fef42 = t198;
    *(uint8_t*)0x7fff001fef41 = t199;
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
    *(uint8_t*)0x7fff001fef67 = t200;
    *(uint8_t*)0x7fff001fef66 = t201;
    *(uint8_t*)0x7fff001fef65 = t202;
    *(uint8_t*)0x7fff001fef64 = t203;
    *(uint8_t*)0x7fff001fef63 = t204;
    *(uint8_t*)0x7fff001fef62 = t205;
    *(uint8_t*)0x7fff001fef61 = t206;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t207;
    *(uint8_t*)0x7fff001fef96 = t208;
    *(uint8_t*)0x7fff001fef95 = t209;
    *(uint8_t*)0x7fff001fef94 = t210;
    *(uint8_t*)0x7fff001fef93 = t211;
    *(uint8_t*)0x7fff001fef92 = t212;
    *(uint8_t*)0x7fff001fef91 = t213;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t214;
    *(uint8_t*)0x7fff001fef9e = t215;
    *(uint8_t*)0x7fff001fef9d = t216;
    *(uint8_t*)0x7fff001fef9c = t217;
    *(uint8_t*)0x7fff001fef9b = t218;
    *(uint8_t*)0x7fff001fef9a = t219;
    *(uint8_t*)0x7fff001fef99 = t220;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t221;
    *(uint8_t*)0x7fff001fefb6 = t222;
    *(uint8_t*)0x7fff001fefb5 = t223;
    *(uint8_t*)0x7fff001fefb4 = t224;
    *(uint8_t*)0x7fff001fefb3 = t225;
    *(uint8_t*)0x7fff001fefb2 = t226;
    *(uint8_t*)0x7fff001fefb1 = t227;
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

    // 0x1403c7c68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dc913: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dc924: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14148b8b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t200;
    *(uint8_t*)0x7fff001fee36 = t201;
    *(uint8_t*)0x7fff001fee35 = t202;
    *(uint8_t*)0x7fff001fee34 = t203;
    *(uint8_t*)0x7fff001fee33 = t204;
    *(uint8_t*)0x7fff001fee32 = t205;
    *(uint8_t*)0x7fff001fee31 = t206;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14148b8ca: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14148b8e2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x83f3dcd1c6bf8b31;

    // 0x14148b8e8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2824;

    // 0x14148b8fc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x83f3dcd1c6bf8b32;

    // 0x14148b90b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2856;

    // 0x14148b91c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14148b92d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2893;

    // 0x14148b976: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x37;
    *(uint8_t*)0x7fff001fed46 = 0x4e;
    *(uint8_t*)0x7fff001fed45 = 0x1d;
    *(uint8_t*)0x7fff001fed44 = 0x20;
    *(uint8_t*)0x7fff001fed43 = 0xb5;
    *(uint8_t*)0x7fff001fed42 = 0x53;
    *(uint8_t*)0x7fff001fed41 = 0xde;
    *(uint64_t*)0x7fff001fed40 = v2975;

    // 0x14148b982: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t228;
    *(uint8_t*)0x7fff001fee1e = t229;
    *(uint8_t*)0x7fff001fee1d = t230;
    *(uint8_t*)0x7fff001fee1c = t231;
    *(uint8_t*)0x7fff001fee1b = t232;
    *(uint8_t*)0x7fff001fee1a = t233;
    *(uint8_t*)0x7fff001fee19 = t234;
    *(uint64_t*)0x7fff001fee18 = v2988;

    // 0x14148b98b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3001;

    // 0x14148b997: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3014;

    // 0x14148b9a3: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t235;
    *(uint8_t*)0x7fff001fecee = t236;
    *(uint8_t*)0x7fff001feced = t237;
    *(uint8_t*)0x7fff001fecec = t238;
    *(uint8_t*)0x7fff001feceb = t239;
    *(uint8_t*)0x7fff001fecea = t240;
    *(uint8_t*)0x7fff001fece9 = t241;
    *(uint64_t*)0x7fff001fece8 = v3027;

    // 0x14148b9af: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t242;
    *(uint8_t*)0x7fff001fed7e = t243;
    *(uint8_t*)0x7fff001fed7d = t244;
    *(uint8_t*)0x7fff001fed7c = t245;
    *(uint8_t*)0x7fff001fed7b = t246;
    *(uint8_t*)0x7fff001fed7a = t247;
    *(uint8_t*)0x7fff001fed79 = t248;
    *(uint64_t*)0x7fff001fed78 = v3040;

    // 0x14148b9be: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t249;
    *(uint8_t*)0x7fff001fed76 = t250;
    *(uint8_t*)0x7fff001fed75 = t251;
    *(uint8_t*)0x7fff001fed74 = t252;
    *(uint8_t*)0x7fff001fed73 = t253;
    *(uint8_t*)0x7fff001fed72 = t254;
    *(uint8_t*)0x7fff001fed71 = t255;
    *(uint64_t*)0x7fff001fed70 = v3053;

    // 0x14148b9cd: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t256;
    *(uint8_t*)0x7fff001fece6 = t257;
    *(uint8_t*)0x7fff001fece5 = t258;
    *(uint8_t*)0x7fff001fece4 = t259;
    *(uint8_t*)0x7fff001fece3 = t260;
    *(uint8_t*)0x7fff001fece2 = t261;
    *(uint8_t*)0x7fff001fece1 = t262;
    *(uint64_t*)0x7fff001fece0 = v3066;

    // 0x14148b9dc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3079;

    // 0x14148b9eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t263;
    *(uint8_t*)0x7fff001fedf6 = t264;
    *(uint8_t*)0x7fff001fedf5 = t265;
    *(uint8_t*)0x7fff001fedf4 = t266;
    *(uint8_t*)0x7fff001fedf3 = t267;
    *(uint8_t*)0x7fff001fedf2 = t268;
    *(uint8_t*)0x7fff001fedf1 = t269;
    *(uint64_t*)0x7fff001fedf0 = v3092;

    // 0x14148b9f7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3105;

    // 0x14148ba06: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t270;
    *(uint8_t*)0x7fff001fee06 = t271;
    *(uint8_t*)0x7fff001fee05 = t272;
    *(uint8_t*)0x7fff001fee04 = t273;
    *(uint8_t*)0x7fff001fee03 = t274;
    *(uint8_t*)0x7fff001fee02 = t275;
    *(uint8_t*)0x7fff001fee01 = t276;
    *(uint64_t*)0x7fff001fee00 = v3118;

    // 0x14148ba12: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3131;

    // 0x14148ba21: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3144;

    // 0x14148ba30: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t277;
    *(uint8_t*)0x7fff001fecbe = t278;
    *(uint8_t*)0x7fff001fecbd = t279;
    *(uint8_t*)0x7fff001fecbc = t280;
    *(uint8_t*)0x7fff001fecbb = t281;
    *(uint8_t*)0x7fff001fecba = t282;
    *(uint8_t*)0x7fff001fecb9 = t283;
    *(uint64_t*)0x7fff001fecb8 = v3157;

    // 0x14148ba3b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3170;

    // 0x14148ba57: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x14148babc: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148bac3: mov dword ptr [rbp - 0x78], r8d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x14148bad7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3195;

    // 0x14148bb00: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3295;

    // 0x14148bb10: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148bb17: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x14148bb5a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148bb62: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x14148bc05: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3587;

    // 0x14148bc34: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9454e18d95209861;

    // 0x14148bc3b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3780;

    // 0x14148bc4e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9454e18d95209862;

    // 0x14148bc55: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3810;

    // 0x14148bc60: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3823;

    // 0x14148bc6b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3836;

    // 0x14148bc76: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3849;

    // 0x14148bcd5: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2854;

    // 0x14148bcdf: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xe7;
    *(uint8_t*)0x7fff001fed0e = 0x31;
    *(uint8_t*)0x7fff001fed0d = 0x28;
    *(uint8_t*)0x7fff001fed0c = 0x31;
    *(uint8_t*)0x7fff001fed0b = 0xeb;
    *(uint8_t*)0x7fff001fed0a = 0x5;
    *(uint8_t*)0x7fff001fed09 = 0x45;
    *(uint64_t*)0x7fff001fed08 = v3988;

    // 0x14148bd81: cmp rdx, rdi
    *(bytes<0>*)<sym> = v4195;

    // 0x14148bd84: adc r9d, r8d
    *(bytes<0>*)<sym> = t284;

    // 0x14148bd8a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148bdae: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t285;
    *(uint8_t*)0x7fff001fed16 = t286;
    *(uint8_t*)0x7fff001fed15 = t287;
    *(uint8_t*)0x7fff001fed14 = t288;
    *(uint8_t*)0x7fff001fed13 = t289;
    *(uint8_t*)0x7fff001fed12 = t290;
    *(uint8_t*)0x7fff001fed11 = t291;
    *(uint64_t*)0x7fff001fed10 = v4256;

    // 0x14148bead: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t292;
    *(uint8_t*)0x7fff001fed36 = t293;
    *(uint8_t*)0x7fff001fed35 = t294;
    *(uint8_t*)0x7fff001fed34 = t295;
    *(uint8_t*)0x7fff001fed33 = t296;
    *(uint8_t*)0x7fff001fed32 = t297;
    *(uint8_t*)0x7fff001fed31 = t298;
    *(uint64_t*)0x7fff001fed30 = v4570;

    // 0x14148bef8: cmp r9, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x14148bf23: and eax, edi
    *(bytes<0>*)<sym> = t300;

    // 0x14148bf62: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xf0;

    // 0x14148bf72: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4813;

    // 0x14148bf9d: cmp r8, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x14148bfa7: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4877;

    // 0x14148bfe6: cmp r9, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x14148bfed: mov r15d, edi
    *(bytes<0>*)<sym> = t303;

    // 0x14148bff0: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t304;
    *(uint32_t*)0x7fff001fedc0 = t303;

    // 0x14148c01f: mov ebx, r11d
    *(bytes<0>*)<sym> = t305;

    // 0x14148c03b: cmp r9, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x14148c042: mov dword ptr [rbp - 0x6c], r10d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t307;
    *(uint32_t*)0x7fff001fedc4 = t308;

    // 0x14148c075: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t309;
    *(uint8_t*)0x7fff001fed06 = t310;
    *(uint8_t*)0x7fff001fed05 = t311;
    *(uint8_t*)0x7fff001fed04 = t312;
    *(uint8_t*)0x7fff001fed03 = t313;
    *(uint8_t*)0x7fff001fed02 = t314;
    *(uint8_t*)0x7fff001fed01 = t315;
    *(uint64_t*)0x7fff001fed00 = v5133;

    // 0x14148c0f6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5287;

    // 0x14148c10d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148c116: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x1;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14148c154: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148c15e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5419;

    // 0x14148c16f: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5185;

    // 0x14148c1aa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148c1b4: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x14148c1e6: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x6a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0xe2;
    *(uint8_t*)0x7fff001fed1c = 0x6a;
    *(uint8_t*)0x7fff001fed1b = 0xda;
    *(uint8_t*)0x7fff001fed1a = 0xeb;
    *(uint8_t*)0x7fff001fed19 = 0xfc;
    *(uint64_t*)0x7fff001fed18 = v5596;

    // 0x14148c23a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0x70;
    *(uint8_t*)0x7fff001fed25 = 0x48;
    *(uint8_t*)0x7fff001fed24 = 0xd3;
    *(uint8_t*)0x7fff001fed23 = 0xae;
    *(uint8_t*)0x7fff001fed22 = 0x47;
    *(uint8_t*)0x7fff001fed21 = 0x67;
    *(uint64_t*)0x7fff001fed20 = v5693;

    // 0x14148c247: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5715;

    // 0x14148c270: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5760;

    // 0x14148c2f4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5917;

    // 0x14148c30b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x18b12767af6eecba;

    // 0x14148c34d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa15501fb54c7debd;

    // 0x14148c38d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x723b57a281377067;

    // 0x14148c402: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6135;

    // 0x14148c40d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t316;
    *(uint8_t*)0x7fff001fed96 = t317;
    *(uint8_t*)0x7fff001fed95 = t318;
    *(uint8_t*)0x7fff001fed94 = t319;
    *(uint8_t*)0x7fff001fed93 = t320;
    *(uint8_t*)0x7fff001fed92 = t321;
    *(uint8_t*)0x7fff001fed91 = t322;
    *(uint64_t*)0x7fff001fed90 = v6284;

    // 0x14148c495: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6463;

    // 0x14148c4c8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6507;

    // 0x14148c4e4: and r14d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t323;

    // 0x14148c4ef: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t308;

    // 0x14148c50d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6592;

    // 0x14148c5ba: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6695;

    // 0x14148c5e4: mov qword ptr [rax + rdx], rbx
    *(uint8_t*)0x7fff001ff00f = t324;
    *(uint8_t*)0x7fff001ff00e = t325;
    *(uint8_t*)0x7fff001ff00d = t326;
    *(uint8_t*)0x7fff001ff00c = t327;
    *(uint8_t*)0x7fff001ff00b = t328;
    *(uint8_t*)0x7fff001ff00a = t329;
    *(uint8_t*)0x7fff001ff009 = t330;
    *(uint64_t*)0x7fff001ff008 = v6831;

    // 0x14148c64d: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t331;
    *(uint8_t*)0x7fff001fee46 = t332;
    *(uint8_t*)0x7fff001fee45 = t333;
    *(uint8_t*)0x7fff001fee44 = t334;
    *(uint8_t*)0x7fff001fee43 = t335;
    *(uint8_t*)0x7fff001fee42 = t336;
    *(uint8_t*)0x7fff001fee41 = t337;
    *(uint64_t*)0x7fff001fee40 = v6951;

    // 0x14148c651: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
    *(uint64_t*)0x7fff001fee48 = v6485;

    // 0x14148c65b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6887;

    // 0x14148c672: mov qword ptr [r13 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7028;

    // 0x14148c676: mov qword ptr [r13 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7020;

    // 0x14148c6a7: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
    *(uint64_t*)0x7fff001fee70 = v7099;

    // 0x14148c722: or ebx, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x14148c725: cmp rdi, r9
    *(bytes<0>*)<sym> = t353;

    // 0x14148c728: adc r15d, r14d
    *(bytes<0>*)<sym> = t354;

    // 0x14148c72e: cmp rdi, rcx
    *(bytes<0>*)<sym> = v7202;

    // 0x14148c731: sbb r15d, ebx
    *(bytes<0>*)<sym> = t355;

    // 0x14148c734: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t356;
    *(uint8_t*)0x7fff001feece = t357;
    *(uint8_t*)0x7fff001feecd = t358;
    *(uint8_t*)0x7fff001feecc = t359;
    *(uint8_t*)0x7fff001feecb = t360;
    *(uint8_t*)0x7fff001feeca = t361;
    *(uint8_t*)0x7fff001feec9 = t362;
    *(uint64_t*)0x7fff001feec8 = v7134;

    // 0x14148c76f: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v7350;

    // 0x14148c7f5: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t370;
    *(uint8_t*)0x7fff001fef36 = t371;
    *(uint8_t*)0x7fff001fef35 = t372;
    *(uint8_t*)0x7fff001fef34 = t373;
    *(uint8_t*)0x7fff001fef33 = t374;
    *(uint8_t*)0x7fff001fef32 = t375;
    *(uint8_t*)0x7fff001fef31 = t376;
    *(uint64_t*)0x7fff001fef30 = v7524;

    // 0x14148c967: mov qword ptr [r12 + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7596;

    // 0x14148c96f: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7919;

    // 0x14148c977: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7911;

    // 0x14148ca3a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
    *(uint64_t*)0x7fff001fefb0 = v8182;

    // 0x14148cab5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x12;
    *(uint8_t*)0x7fff001fefde = 0x45;
    *(uint8_t*)0x7fff001fefdd = 0xec;
    *(uint8_t*)0x7fff001fefdc = 0x26;
    *(uint8_t*)0x7fff001fefdb = 0x50;
    *(uint8_t*)0x7fff001fefda = 0x86;
    *(uint8_t*)0x7fff001fefd9 = 0x3c;
    *(uint64_t*)0x7fff001fefd8 = v8303;

    // 0x140414785: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x14041478a;

    // 0x140414792: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x140414796;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;
```
