# Devirtualized pseudocode — chain driver_140414723

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140414723` |
| seed | `0xed96239c32e0f7b1` |
| insns_emulated | `4000` |
| expected_insns | `859` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 814 |
| raw mem_writes | 7243 |
| stmts after lifting | 8057 |
| constant-only writes before fold | 7304 |
| constant-only writes after fold  | 7304 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6694 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1810
```

## CSE common sub-expressions

```
    t1 = (v3113 + v3094)
    t2 = (v3094 + v2059)
    t3 = (v4032 ^ v4028)
    t4 = (v4034 * v4028)
    t5 = (v4045 >> 0x3c)
    t6 = (v4054 >> 0x20)
    t7 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
    t8 = (v4063 ^ v4041)
    t9 = (v4079 ^ v4077)
   t10 = (v4081 * v4077)
   t11 = (v4092 >> 0x3c)
   t12 = (v4101 >> 0x20)
   t13 = (v4103 >> (zext<64>(extract<7:0>(v4094)) & 0x3f))
   t14 = (v4070 * v4028)
   t15 = (v4110 ^ v4088)
   t16 = (v4121 * v4077)
   t17 = (v4117 ^ v4128)
   t18 = (v4141 ^ v4139)
   t19 = (v4143 * v4139)
   t20 = (v4154 >> 0x3c)
   t21 = (v4163 >> 0x20)
   t22 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t23 = (v4179 + v4132)
   t24 = (v4172 ^ v4150)
   t25 = (v4189 * v4139)
   t26 = (v4196 ^ v4128)
   t27 = (v4207 ^ v4200)
   t28 = (v4218 ^ v4216)
   t29 = (v4220 * v4216)
   t30 = (v4231 >> 0x3c)
   t31 = (v4240 >> 0x20)
   t32 = (v4242 >> (zext<64>(extract<7:0>(v4233)) & 0x3f))
   t33 = (v4249 ^ v4227)
   t34 = (v4256 * v4216)
   t35 = (v4263 ^ v4128)
   t36 = (v4274 ^ v4267)
   t37 = (v4276 | v4209)
   t38 = concat(0x0, ((v4318 == 1) ? 0x1 : 0x0))
   t39 = (v4324 ^ v4322)
   t40 = (v4326 * v4322)
   t41 = (v4337 >> 0x3c)
   t42 = (v4346 >> 0x20)
   t43 = (v4348 >> (zext<64>(extract<7:0>(v4339)) & 0x3f))
   t44 = (v4355 ^ v4333)
   t45 = (v4377 * v4322)
   t46 = (v4384 ^ v4128)
   t47 = concat(0x0, ((v4410 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4414)
   t49 = (v4415 * v4181)
   t50 = (v4430 ^ v4426)
   t51 = (v4432 * v4426)
   t52 = (v4443 >> 0x3c)
   t53 = (v4452 >> 0x20)
   t54 = (v4454 >> (zext<64>(extract<7:0>(v4445)) & 0x3f))
   t55 = (v4461 ^ v4439)
   t56 = (v4477 ^ v4475)
   t57 = (v4479 * v4475)
   t58 = (v4490 >> 0x3c)
   t59 = (v4499 >> 0x20)
   t60 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t61 = (v4468 * v4426)
   t62 = (v4508 ^ v4486)
   t63 = (v4519 * v4475)
   t64 = (v4526 ^ v4515)
   t65 = (v4539 ^ v4537)
   t66 = (v4541 * v4537)
   t67 = (v4552 >> 0x3c)
   t68 = (v4561 >> 0x20)
   t69 = (v4563 >> (zext<64>(extract<7:0>(v4554)) & 0x3f))
   t70 = (v4577 ^ v4530)
   t71 = (v4570 ^ v4548)
   t72 = (v4597 * v4537)
   t73 = (v4604 ^ v4515)
   t74 = (v4615 ^ v4608)
   t75 = (v4657 - v4422)
   t76 = (v4579 | v4617)
   t77 = concat(0x0, ((v4676 == 1) ? 0x1 : 0x0))
   t78 = (v4682 ^ v4680)
   t79 = (v4684 * v4680)
   t80 = (v4695 >> 0x3c)
   t81 = (v4704 >> 0x20)
   t82 = (v4706 >> (zext<64>(extract<7:0>(v4697)) & 0x3f))
   t83 = (v4713 ^ v4691)
   t84 = (v4720 * v4680)
   t85 = (v4727 ^ v4515)
   t86 = (v4747 ^ v4740)
   t87 = concat(0x0, ((v4761 == 1) ? 0x1 : 0x0))
   t88 = (v4782 ^ v4780)
   t89 = (v4784 * v4780)
   t90 = (v4795 >> 0x3c)
   t91 = (v4804 >> 0x20)
   t92 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t93 = (v4813 ^ v4791)
   t94 = (v4840 * v4780)
   t95 = (v4847 ^ v4515)
   t96 = (v4851 - v4858)
   t97 = (v4874 + v4866)
   t98 = (v4888 ^ v4884)
   t99 = (v4890 * v4884)
  t100 = (v4901 >> 0x3c)
  t101 = (v4910 >> 0x20)
  t102 = (v4912 >> (zext<64>(extract<7:0>(v4903)) & 0x3f))
  t103 = (v4928 ^ v4926)
  t104 = (v4932 * v4926)
  t105 = (v4943 >> 0x3c)
  t106 = (v4952 >> 0x20)
  t107 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
  t108 = (v4919 ^ v4897)
  t109 = (v4968 * v4884)
  t110 = (v4961 ^ v4939)
  t111 = (v4979 * v4926)
  t112 = (v4975 ^ v4986)
  t113 = (v4997 ^ v4990)
  t114 = (v5008 ^ v5006)
  t115 = (v5010 * v5006)
  t116 = (v5021 >> 0x3c)
  t117 = (v5030 >> 0x20)
  t118 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
  t119 = (v5039 ^ v5017)
  t120 = (v5046 * v5006)
  t121 = (v5053 ^ v4986)
  t122 = (v5064 ^ v5057)
  t123 = (v5077 ^ v5075)
  t124 = (v5079 * v5075)
  t125 = (v5090 >> 0x3c)
  t126 = (v5099 >> 0x20)
  t127 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
  t128 = (v5073 | v4999)
  t129 = (v5108 ^ v5086)
  t130 = (v5133 * v5075)
  t131 = (v5140 ^ v4986)
  t132 = (v5155 ^ v5144)
  t133 = concat(0x0, ((v5169 == 1) ? 0x1 : 0x0))
  t134 = (v5164 | v5115)
  t135 = concat(0x0, ((v5185 == 0) ? 0x1 : 0x0))
  t136 = (v5402 - v5229)
  t137 = (v5638 - v5229)
  t138 = (v5680 + v5672)
  t139 = (v5908 - v5900)
  t140 = (v6105 - v5229)
  t141 = (v6144 + v6136)
  t142 = (v5900 + v3153)
  t143 = (v6170 + v6162)
  t144 = concat(0x0, ((v6205 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6209)
  t146 = (v6210 | v2919)
  t147 = (v6226 * v3115)
  t148 = (v6237 - v6233)
  t149 = (v6233 + v3074)
  t150 = (v6255 + v6247)
  t151 = (v6297 - v6299)
  t152 = (v6301 + v6290)
  t153 = (v6317 + v6309)
  t154 = (v6341 - v6348)
  t155 = (v6358 + v6350)
  t156 = (v6609 | v4579)
  t157 = (v6622 - v6624)
  t158 = (v6611 | v4617)
  t159 = concat(extract<63:8>(v6643), ((v6648 == 0) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v6643), (((v6648 == 0) ? 0x1 : 0x0) | 0x1))
  t161 = concat(extract<63:8>(v6643), ((((v6648 == 0) ? 0x1 : 0x0) | 0x1) & 0xad))
  t162 = (v6723 - v6725)
  t163 = zext<?>(v6753)
  t164 = (v6763 * v6626)
  t165 = (v6770 + v6624)
  t166 = (v7011 + v6184)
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
  t251 = extract<63:56>(v3115)
  t252 = extract<55:48>(v3115)
  t253 = extract<47:40>(v3115)
  t254 = extract<39:32>(v3115)
  t255 = extract<31:24>(v3115)
  t256 = extract<23:16>(v3115)
  t257 = extract<15:8>(v3115)
  t258 = extract<63:56>(v3134)
  t259 = extract<55:48>(v3134)
  t260 = extract<47:40>(v3134)
  t261 = extract<39:32>(v3134)
  t262 = extract<31:24>(v3134)
  t263 = extract<23:16>(v3134)
  t264 = extract<15:8>(v3134)
  t265 = extract<63:56>(v3166)
  t266 = extract<55:48>(v3166)
  t267 = extract<47:40>(v3166)
  t268 = extract<39:32>(v3166)
  t269 = extract<31:24>(v3166)
  t270 = extract<23:16>(v3166)
  t271 = extract<15:8>(v3166)
  t272 = extract<63:56>(v3179)
  t273 = extract<55:48>(v3179)
  t274 = extract<47:40>(v3179)
  t275 = extract<39:32>(v3179)
  t276 = extract<31:24>(v3179)
  t277 = extract<23:16>(v3179)
  t278 = extract<15:8>(v3179)
  t279 = extract<63:56>(v3192)
  t280 = extract<55:48>(v3192)
  t281 = extract<47:40>(v3192)
  t282 = extract<39:32>(v3192)
  t283 = extract<31:24>(v3192)
  t284 = extract<23:16>(v3192)
  t285 = extract<15:8>(v3192)
  t286 = extract<63:56>(v3218)
  t287 = extract<55:48>(v3218)
  t288 = extract<47:40>(v3218)
  t289 = extract<39:32>(v3218)
  t290 = extract<31:24>(v3218)
  t291 = extract<23:16>(v3218)
  t292 = extract<15:8>(v3218)
  t293 = extract<63:56>(v3244)
  t294 = extract<55:48>(v3244)
  t295 = extract<47:40>(v3244)
  t296 = extract<39:32>(v3244)
  t297 = extract<31:24>(v3244)
  t298 = extract<23:16>(v3244)
  t299 = extract<15:8>(v3244)
  t300 = extract<63:56>(v3257)
  t301 = extract<55:48>(v3257)
  t302 = extract<47:40>(v3257)
  t303 = extract<39:32>(v3257)
  t304 = extract<31:24>(v3257)
  t305 = extract<23:16>(v3257)
  t306 = extract<15:8>(v3257)
  t307 = extract<63:56>(v3270)
  t308 = extract<55:48>(v3270)
  t309 = extract<47:40>(v3270)
  t310 = extract<39:32>(v3270)
  t311 = extract<31:24>(v3270)
  t312 = extract<23:16>(v3270)
  t313 = extract<15:8>(v3270)
  t314 = (v4388 - v4395)
  t315 = (extract<31:0>(v4412) & extract<31:0>(v4320))
  t316 = extract<63:56>(v4579)
  t317 = extract<55:48>(v4579)
  t318 = extract<47:40>(v4579)
  t319 = extract<39:32>(v4579)
  t320 = extract<31:24>(v4579)
  t321 = extract<23:16>(v4579)
  t322 = extract<15:8>(v4579)
  t323 = extract<63:56>(v4617)
  t324 = extract<55:48>(v4617)
  t325 = extract<47:40>(v4617)
  t326 = extract<39:32>(v4617)
  t327 = extract<31:24>(v4617)
  t328 = extract<23:16>(v4617)
  t329 = extract<15:8>(v4617)
  t330 = extract<63:56>(v4756)
  t331 = extract<55:48>(v4756)
  t332 = extract<47:40>(v4756)
  t333 = extract<39:32>(v4756)
  t334 = extract<31:24>(v4756)
  t335 = extract<23:16>(v4756)
  t336 = extract<15:8>(v4756)
  t337 = extract<63:56>(v5115)
  t338 = extract<55:48>(v5115)
  t339 = extract<47:40>(v5115)
  t340 = extract<39:32>(v5115)
  t341 = extract<31:24>(v5115)
  t342 = extract<23:16>(v5115)
  t343 = extract<15:8>(v5115)
  t344 = extract<63:56>(v5229)
  t345 = extract<55:48>(v5229)
  t346 = extract<47:40>(v5229)
  t347 = extract<39:32>(v5229)
  t348 = extract<31:24>(v5229)
  t349 = extract<23:16>(v5229)
  t350 = extract<15:8>(v5229)
  t351 = (extract<31:0>(v5171) & extract<31:0>(v6207))
  t352 = extract<63:56>(v6184)
  t353 = extract<55:48>(v6184)
  t354 = extract<47:40>(v6184)
  t355 = extract<39:32>(v6184)
  t356 = extract<31:24>(v6184)
  t357 = extract<23:16>(v6184)
  t358 = extract<15:8>(v6184)
  t359 = extract<63:56>(v6278)
  t360 = extract<55:48>(v6278)
  t361 = extract<47:40>(v6278)
  t362 = extract<39:32>(v6278)
  t363 = extract<31:24>(v6278)
  t364 = extract<23:16>(v6278)
  t365 = extract<15:8>(v6278)
  t366 = extract<63:56>(v6331)
  t367 = extract<55:48>(v6331)
  t368 = extract<47:40>(v6331)
  t369 = extract<39:32>(v6331)
  t370 = extract<31:24>(v6331)
  t371 = extract<23:16>(v6331)
  t372 = extract<15:8>(v6331)
  t373 = extract<63:56>(v6372)
  t374 = extract<55:48>(v6372)
  t375 = extract<47:40>(v6372)
  t376 = extract<39:32>(v6372)
  t377 = extract<31:24>(v6372)
  t378 = extract<23:16>(v6372)
  t379 = extract<15:8>(v6372)
  t380 = ((((v6648 == 0) ? 0x1 : 0x0) | 0x1) & 0xad)
  t381 = zext<?>(v6752)
  t382 = extract<63:56>(v6774)
  t383 = extract<55:48>(v6774)
  t384 = extract<47:40>(v6774)
  t385 = extract<39:32>(v6774)
  t386 = extract<31:24>(v6774)
  t387 = extract<23:16>(v6774)
  t388 = extract<15:8>(v6774)
  t389 = extract<63:56>(v6793)
  t390 = extract<55:48>(v6793)
  t391 = extract<47:40>(v6793)
  t392 = extract<39:32>(v6793)
  t393 = extract<31:24>(v6793)
  t394 = extract<23:16>(v6793)
  t395 = extract<15:8>(v6793)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400125dd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aa2296: mov rbp, rsp
    rbp = v2783;

    // 0x141aa22a0: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141aa22a8: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141aa22e9: mov rcx, rax
    rcx = v2851;

    // 0x141aa22ec: mov rbx, rax
    rbx = v2851;

    // 0x141aa22f2: mov rdx, rcx
    rdx = v2857;

    // 0x141aa2305: mov rdx, rax
    rdx = v2877;

    // 0x141aa2352: sub r9, rdx
    r9 = v2971;

    // 0x141aa237a: sub rax, rdx
    rax = v2877;

    // 0x141aa2380: add rdi, rdx
    rdi = v3028;

    // 0x141aa2383: sub rax, r10
    rax = v3020;

    // 0x141aa238a: add rdi, r10
    rdi = v3036;

    // 0x141aa238d: add rdi, rax
    rdi = v3056;

    // 0x141aa23b8: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141aa23bd: add rdx, rax
    rdx = t1;

    // 0x141aa23c7: add rax, qword ptr [r12 + 0x158]
    rax = t2;

    // 0x141aa23d6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141aa23de: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141aa23ea: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141aa23f3: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141aa23ff: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141aa240b: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141aa241a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141aa2429: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141aa2435: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141aa2444: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141aa2453: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141aa24a1: mov r10, r11
    r10 = v2805;

    // 0x141aa253b: mov rdx, rsi
    rdx = v3466;

    // 0x141aa2551: mov rsi, r14
    rsi = v2807;

    // 0x141aa2575: sub r9, r10
    r9 = v3346;

    // 0x141aa2585: add rax, r10
    rax = v3354;

    // 0x141aa258c: add rax, rcx
    rax = v3599;

    // 0x141aa259b: mov r11, qword ptr [rbp - 0x60]
    r11 = v3298;

    // 0x141aa261f: mov r14, r10
    r14 = v3834;

    // 0x141aa2626: or r9, r14
    r9 = v3844;

    // 0x141aa262c: mov r15, r11
    r15 = v3632;

    // 0x141aa2671: or rdx, rcx
    rdx = v3955;

    // 0x141aa2681: mov rax, rsi
    rax = v3547;

    // 0x141aa268c: sub rcx, rdx
    rcx = v3991;

    // 0x141aa26ad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3179;

    // 0x141aa26b1: mov r9, rdi
    r9 = v4030;

    // 0x141aa26b4: xor r9, r10
    r9 = t3;

    // 0x141aa26b7: imul r9, r10
    r9 = t4;

    // 0x141aa26bb: mov rcx, r9
    rcx = v4041;

    // 0x141aa26be: shr rcx, 0x3c
    rcx = t5;

    // 0x141aa26c2: mov rbx, r9
    rbx = v4041;

    // 0x141aa26c5: shr rbx, 0x20
    rbx = t6;

    // 0x141aa26c9: shr rbx, cl
    rbx = t7;

    // 0x141aa26cc: xor rbx, r9
    rbx = t8;

    // 0x141aa26d9: mov r14, rdi
    r14 = v4030;

    // 0x141aa26dc: xor r14, r11
    r14 = t9;

    // 0x141aa26df: imul r14, r11
    r14 = t10;

    // 0x141aa26e3: mov rcx, r14
    rcx = v4088;

    // 0x141aa26e6: shr rcx, 0x3c
    rcx = t11;

    // 0x141aa26ea: mov r9, r14
    r9 = v4088;

    // 0x141aa26ed: shr r9, 0x20
    r9 = t12;

    // 0x141aa26f1: shr r9, cl
    r9 = t13;

    // 0x141aa26f4: imul rbx, r10
    rbx = t14;

    // 0x141aa26f8: xor r9, r14
    r9 = t15;

    // 0x141aa26fb: imul r9, r11
    r9 = t16;

    // 0x141aa26ff: xor rbx, r9
    rbx = t17;

    // 0x141aa270c: mov r14, rdi
    r14 = v4030;

    // 0x141aa270f: xor r14, r11
    r14 = t18;

    // 0x141aa2712: imul r14, r11
    r14 = t19;

    // 0x141aa2716: mov rcx, r14
    rcx = v4150;

    // 0x141aa2719: shr rcx, 0x3c
    rcx = t20;

    // 0x141aa271d: mov r13, r14
    r13 = v4150;

    // 0x141aa2720: shr r13, 0x20
    r13 = t21;

    // 0x141aa2724: shr r13, cl
    r13 = t22;

    // 0x141aa2731: add r10, rbx
    r10 = t23;

    // 0x141aa2734: xor r13, r14
    r13 = t24;

    // 0x141aa2737: imul r13, r11
    r13 = t25;

    // 0x141aa273b: xor r13, r9
    r13 = t26;

    // 0x141aa2748: xor r14, r13
    r14 = t27;

    // 0x141aa2755: mov rbx, rdi
    rbx = v4030;

    // 0x141aa2758: xor rbx, r11
    rbx = t28;

    // 0x141aa275b: imul rbx, r11
    rbx = t29;

    // 0x141aa275f: mov rcx, rbx
    rcx = v4227;

    // 0x141aa2762: shr rcx, 0x3c
    rcx = t30;

    // 0x141aa2766: mov r13, rbx
    r13 = v4227;

    // 0x141aa2769: shr r13, 0x20
    r13 = t31;

    // 0x141aa276d: shr r13, cl
    r13 = t32;

    // 0x141aa2770: xor r13, rbx
    r13 = t33;

    // 0x141aa2773: imul r13, r11
    r13 = t34;

    // 0x141aa2777: xor r13, r9
    r13 = t35;

    // 0x141aa2784: xor rcx, r13
    rcx = t36;

    // 0x141aa278b: add rsi, rdx
    rsi = v3962;

    // 0x141aa2797: or rcx, r14
    rcx = t37;

    // 0x141aa279a: sete bl
    rbx = t38;

    // 0x141aa27a7: mov rdx, rdi
    rdx = v4030;

    // 0x141aa27aa: xor rdx, r11
    rdx = t39;

    // 0x141aa27ad: imul rdx, r11
    rdx = t40;

    // 0x141aa27b1: mov rcx, rdx
    rcx = v4333;

    // 0x141aa27b4: shr rcx, 0x3c
    rcx = t41;

    // 0x141aa27b8: mov r14, rdx
    r14 = v4333;

    // 0x141aa27bb: shr r14, 0x20
    r14 = t42;

    // 0x141aa27bf: shr r14, cl
    r14 = t43;

    // 0x141aa27c9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3401;

    // 0x141aa27d1: xor r14, rdx
    r14 = t44;

    // 0x141aa27d4: imul r14, r11
    r14 = t45;

    // 0x141aa27d8: xor r14, r9
    r14 = t46;

    // 0x141aa27ea: sete sil
    rsi = t47;

    // 0x141aa27ee: and esi, ebx
    rsi = t48;

    // 0x141aa27f0: imul rsi, r10
    rsi = t49;

    // 0x141aa27fe: mov r14, qword ptr [rbp - 0x10]
    r14 = v3244;

    // 0x141aa2802: mov r9, r14
    r9 = v4428;

    // 0x141aa2805: xor r9, rdx
    r9 = t50;

    // 0x141aa2808: imul r9, rdx
    r9 = t51;

    // 0x141aa280c: mov rcx, r9
    rcx = v4439;

    // 0x141aa280f: shr rcx, 0x3c
    rcx = t52;

    // 0x141aa2813: mov rdi, r9
    rdi = v4439;

    // 0x141aa2816: shr rdi, 0x20
    rdi = t53;

    // 0x141aa281a: shr rdi, cl
    rdi = t54;

    // 0x141aa281d: xor rdi, r9
    rdi = t55;

    // 0x141aa282a: mov r11, r14
    r11 = v4428;

    // 0x141aa282d: xor r11, r10
    r11 = t56;

    // 0x141aa2830: imul r11, r10
    r11 = t57;

    // 0x141aa2834: mov rcx, r11
    rcx = v4486;

    // 0x141aa2837: shr rcx, 0x3c
    rcx = t58;

    // 0x141aa283b: mov r9, r11
    r9 = v4486;

    // 0x141aa283e: shr r9, 0x20
    r9 = t59;

    // 0x141aa2842: shr r9, cl
    r9 = t60;

    // 0x141aa2845: imul rdi, rdx
    rdi = t61;

    // 0x141aa2849: xor r9, r11
    r9 = t62;

    // 0x141aa284c: imul r9, r10
    r9 = t63;

    // 0x141aa2850: xor r9, rdi
    r9 = t64;

    // 0x141aa285d: mov r10, r14
    r10 = v4428;

    // 0x141aa2860: xor r10, rdx
    r10 = t65;

    // 0x141aa2863: imul r10, rdx
    r10 = t66;

    // 0x141aa2867: mov rcx, r10
    rcx = v4548;

    // 0x141aa286a: shr rcx, 0x3c
    rcx = t67;

    // 0x141aa286e: mov r11, r10
    r11 = v4548;

    // 0x141aa2871: shr r11, 0x20
    r11 = t68;

    // 0x141aa2875: shr r11, cl
    r11 = t69;

    // 0x141aa2882: xor rcx, r9
    rcx = t70;

    // 0x141aa2889: xor r11, r10
    r11 = t71;

    // 0x141aa288c: imul r11, rdx
    r11 = t72;

    // 0x141aa2890: xor r11, rdi
    r11 = t73;

    // 0x141aa289d: xor r9, r11
    r9 = t74;

    // 0x141aa28a7: mov rax, qword ptr [rbp - 0x18]
    rax = v2849;

    // 0x141aa28bf: sub rdx, rsi
    rdx = t75;

    // 0x141aa28c6: or rcx, r9
    rcx = t76;

    // 0x141aa28c9: sete bl
    rbx = t77;

    // 0x141aa28d6: mov r10, r14
    r10 = v4428;

    // 0x141aa28d9: xor r10, r9
    r10 = t78;

    // 0x141aa28dc: imul r10, r9
    r10 = t79;

    // 0x141aa28e0: mov rcx, r10
    rcx = v4691;

    // 0x141aa28e3: shr rcx, 0x3c
    rcx = t80;

    // 0x141aa28e7: mov r11, r10
    r11 = v4691;

    // 0x141aa28ea: shr r11, 0x20
    r11 = t81;

    // 0x141aa28ee: shr r11, cl
    r11 = t82;

    // 0x141aa28f1: xor r11, r10
    r11 = t83;

    // 0x141aa28f4: imul r11, r9
    r11 = t84;

    // 0x141aa28f8: mov rcx, rax
    rcx = v4637;

    // 0x141aa28fd: xor r11, rdi
    r11 = t85;

    // 0x141aa290d: xor rax, r11
    rax = t86;

    // 0x141aa2917: sete r8b
    r8 = t87;

    // 0x141aa291b: mov r10, r8
    r10 = v4774;

    // 0x141aa292b: mov rax, r14
    rax = v4428;

    // 0x141aa292e: xor rax, r8
    rax = t88;

    // 0x141aa2931: imul rax, r8
    rax = t89;

    // 0x141aa2935: mov rcx, rax
    rcx = v4791;

    // 0x141aa2938: shr rcx, 0x3c
    rcx = t90;

    // 0x141aa293c: mov r9, rax
    r9 = v4791;

    // 0x141aa293f: shr r9, 0x20
    r9 = t91;

    // 0x141aa2943: shr r9, cl
    r9 = t92;

    // 0x141aa2949: mov rbx, r10
    rbx = v4820;

    // 0x141aa2950: xor r9, rax
    r9 = t93;

    // 0x141aa2953: imul r9, r8
    r9 = t94;

    // 0x141aa2957: xor r9, rdi
    r9 = t95;

    // 0x141aa295a: add rdx, rsi
    rdx = v4422;

    // 0x141aa295d: sub r9, rdx
    r9 = t96;

    // 0x141aa296a: add r14, r9
    r14 = t97;

    // 0x141aa2977: mov rax, qword ptr [rbp - 0x68]
    rax = v3192;

    // 0x141aa297b: mov r8, rax
    r8 = v4886;

    // 0x141aa297e: xor r8, rsi
    r8 = t98;

    // 0x141aa2981: imul r8, rsi
    r8 = t99;

    // 0x141aa2985: mov rcx, r8
    rcx = v4897;

    // 0x141aa2988: shr rcx, 0x3c
    rcx = t100;

    // 0x141aa298c: mov rdi, r8
    rdi = v4897;

    // 0x141aa298f: shr rdi, 0x20
    rdi = t101;

    // 0x141aa2993: shr rdi, cl
    rdi = t102;

    // 0x141aa29a0: mov r11, rax
    r11 = v4886;

    // 0x141aa29a3: mov r10, rax
    r10 = v4886;

    // 0x141aa29a6: xor r11, r9
    r11 = t103;

    // 0x141aa29a9: imul r11, r9
    r11 = t104;

    // 0x141aa29ad: mov rcx, r11
    rcx = v4939;

    // 0x141aa29b0: shr rcx, 0x3c
    rcx = t105;

    // 0x141aa29b4: mov rax, r11
    rax = v4939;

    // 0x141aa29b7: shr rax, 0x20
    rax = t106;

    // 0x141aa29bb: shr rax, cl
    rax = t107;

    // 0x141aa29be: xor rdi, r8
    rdi = t108;

    // 0x141aa29c1: imul rdi, rsi
    rdi = t109;

    // 0x141aa29c5: xor rax, r11
    rax = t110;

    // 0x141aa29c8: imul rax, r9
    rax = t111;

    // 0x141aa29cc: xor rdi, rax
    rdi = t112;

    // 0x141aa29d9: xor rsi, rdi
    rsi = t113;

    // 0x141aa29e6: mov r8, r10
    r8 = v4930;

    // 0x141aa29e9: xor r8, rdi
    r8 = t114;

    // 0x141aa29ec: imul r8, rdi
    r8 = t115;

    // 0x141aa29f0: mov rcx, r8
    rcx = v5017;

    // 0x141aa29f3: shr rcx, 0x3c
    rcx = t116;

    // 0x141aa29f7: mov r9, r8
    r9 = v5017;

    // 0x141aa29fa: shr r9, 0x20
    r9 = t117;

    // 0x141aa29fe: shr r9, cl
    r9 = t118;

    // 0x141aa2a01: xor r9, r8
    r9 = t119;

    // 0x141aa2a04: imul r9, rdi
    r9 = t120;

    // 0x141aa2a08: xor r9, rax
    r9 = t121;

    // 0x141aa2a15: xor rcx, r9
    rcx = t122;

    // 0x141aa2a18: mov r11, rcx
    r11 = v5066;

    // 0x141aa2a25: mov r8, r10
    r8 = v4930;

    // 0x141aa2a28: xor r8, rdi
    r8 = t123;

    // 0x141aa2a2b: imul r8, rdi
    r8 = t124;

    // 0x141aa2a2f: mov rcx, r8
    rcx = v5086;

    // 0x141aa2a32: shr rcx, 0x3c
    rcx = t125;

    // 0x141aa2a36: mov r9, r8
    r9 = v5086;

    // 0x141aa2a39: shr r9, 0x20
    r9 = t126;

    // 0x141aa2a3d: shr r9, cl
    r9 = t127;

    // 0x141aa2a40: or r11, rsi
    r11 = t128;

    // 0x141aa2a4a: xor r9, r8
    r9 = t129;

    // 0x141aa2a4d: imul r9, rdi
    r9 = t130;

    // 0x141aa2a51: xor r9, rax
    r9 = t131;

    // 0x141aa2a64: xor rax, r9
    rax = t132;

    // 0x141aa2a67: sete bl
    rbx = t133;

    // 0x141aa2a6d: or rax, r11
    rax = t134;

    // 0x141aa2a70: setne r10b
    r10 = t135;

    // 0x141aa2a7e: mov rdi, r15
    rdi = v3860;

    // 0x141aa2a81: xor rdi, rax
    rdi = v5189;

    // 0x141aa2a88: mov rcx, rdi
    rcx = v5200;

    // 0x141aa2a8f: mov rsi, rdi
    rsi = v5200;

    // 0x141aa2a99: add r14, rdx
    r14 = v4858;

    // 0x141aa2aad: mov rdi, r15
    rdi = v3860;

    // 0x141aa2ab0: xor rdi, rdx
    rdi = v5248;

    // 0x141aa2ab7: mov rcx, rdi
    rcx = v5259;

    // 0x141aa2abe: mov rax, rdi
    rax = v5259;

    // 0x141aa2ae9: mov rdi, r15
    rdi = v3860;

    // 0x141aa2aec: xor rdi, rsi
    rdi = v5315;

    // 0x141aa2af3: mov rcx, rdi
    rcx = v5326;

    // 0x141aa2afa: mov r9, rdi
    r9 = v5326;

    // 0x141aa2b01: shr r9, cl
    r9 = v5341;

    // 0x141aa2b1b: mov r8, qword ptr [rbp - 0x20]
    r8 = v2949;

    // 0x141aa2b30: sub r12, r14
    r12 = t136;

    // 0x141aa2b37: or rcx, rdx
    rcx = v5308;

    // 0x141aa2b3a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3715;

    // 0x141aa2b3e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3683;

    // 0x141aa2b56: mov r9, r15
    r9 = v3860;

    // 0x141aa2b59: xor r9, rsi
    r9 = v5440;

    // 0x141aa2b60: mov rcx, r9
    rcx = v5451;

    // 0x141aa2b67: mov r11, r9
    r11 = v5451;

    // 0x141aa2b71: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3520;

    // 0x141aa2b75: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3733;

    // 0x141aa2b80: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3748;

    // 0x141aa2b93: mov rsi, r8
    rsi = v5382;

    // 0x141aa2bb7: mov r8, rdx
    r8 = v5549;

    // 0x141aa2bc8: mov rsi, r15
    rsi = v3860;

    // 0x141aa2bcb: xor rsi, rdx
    rsi = v5569;

    // 0x141aa2bd2: mov rcx, rsi
    rcx = v5580;

    // 0x141aa2bd9: mov rdi, rsi
    rdi = v5580;

    // 0x141aa2be0: shr rdi, cl
    rdi = v5595;

    // 0x141aa2bf1: mov rax, rdi
    rax = v5620;

    // 0x141aa2bf4: mov r11, r14
    r11 = v5229;

    // 0x141aa2bfe: sub rax, r14
    rax = t137;

    // 0x141aa2c08: sub rax, r12
    rax = v5653;

    // 0x141aa2c15: add r14, rax
    r14 = t138;

    // 0x141aa2c22: mov rax, qword ptr [rbp - 0x70]
    rax = v3283;

    // 0x141aa2c26: mov rsi, rax
    rsi = v5692;

    // 0x141aa2c30: mov rcx, rsi
    rcx = v5703;

    // 0x141aa2c37: mov rdi, rsi
    rdi = v5703;

    // 0x141aa2c4b: mov rdx, rax
    rdx = v5692;

    // 0x141aa2c4e: mov r9, rax
    r9 = v5692;

    // 0x141aa2c58: mov rcx, rdx
    rcx = v5745;

    // 0x141aa2c5f: mov rax, rdx
    rax = v5745;

    // 0x141aa2c91: mov rdx, r9
    rdx = v5736;

    // 0x141aa2c94: mov r10, r9
    r10 = v5736;

    // 0x141aa2c9e: mov rcx, rdx
    rcx = v5825;

    // 0x141aa2ca5: mov rsi, rdx
    rsi = v5825;

    // 0x141aa2cca: mov rax, qword ptr [rbp - 0x58]
    rax = v3547;

    // 0x141aa2cd0: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3018;

    // 0x141aa2cde: add rsi, r11
    rsi = v5640;

    // 0x141aa2ceb: sub r8, rsi
    r8 = t139;

    // 0x141aa2d0a: mov rax, r10
    rax = v5816;

    // 0x141aa2d0d: mov rdx, r10
    rdx = v5816;

    // 0x141aa2d17: mov rcx, rax
    rcx = v5957;

    // 0x141aa2d1e: mov r10, rax
    r10 = v5957;

    // 0x141aa2d25: shr r10, cl
    r10 = v5972;

    // 0x141aa2d32: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3611;

    // 0x141aa2d39: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4287;

    // 0x141aa2d7d: mov rcx, rdx
    rcx = v6065;

    // 0x141aa2d84: mov r13, rdx
    r13 = v6065;

    // 0x141aa2d98: sub r13, qword ptr [rbp - 0x88]
    r13 = t140;

    // 0x141aa2d9f: sub r13, qword ptr [rbp - 0x90]
    r13 = v6112;

    // 0x141aa2da6: sub r13, r14
    r13 = v6120;

    // 0x141aa2da9: sub r13, r8
    r13 = v6128;

    // 0x141aa2db6: add rax, r13
    rax = t141;

    // 0x141aa2db9: add rsi, qword ptr [rbp - 0x80]
    rsi = t142;

    // 0x141aa2dbd: add rsi, r8
    rsi = v6154;

    // 0x141aa2dca: add r11, rsi
    r11 = t143;

    // 0x141aa2dd1: add r11, rax
    r11 = v6172;

    // 0x141aa2dde: sete al
    rax = t144;

    // 0x141aa2de1: and ebx, eax
    rbx = t145;

    // 0x141aa2de3: or rbx, qword ptr [rbp - 0x118]
    rbx = t146;

    // 0x141aa2dea: mov r9, qword ptr [rbp - 0x28]
    r9 = v5549;

    // 0x141aa2dee: or rbx, r9
    rbx = v6217;

    // 0x141aa2df1: imul rbx, qword ptr [rbp - 0xe8]
    rbx = t147;

    // 0x141aa2df9: mov rax, qword ptr [rbp - 0xf0]
    rax = v3134;

    // 0x141aa2e00: sub rax, rbx
    rax = t148;

    // 0x141aa2e03: add rbx, qword ptr [rbp - 0xf8]
    rbx = t149;

    // 0x141aa2e14: add rdi, rbx
    rdi = t150;

    // 0x141aa2e17: mov rdx, r12
    rdx = v6049;

    // 0x141aa2e1a: or rdx, qword ptr [rbp - 0x20]
    rdx = v5918;

    // 0x141aa2e22: add rdi, rax
    rdi = v6257;

    // 0x141aa2e2f: mov r15, qword ptr [rbp - 0x58]
    r15 = v3547;

    // 0x141aa2e36: mov r8, qword ptr [rbp - 0x48]
    r8 = v3205;

    // 0x141aa2e3a: mov rax, qword ptr [rbp - 0x100]
    rax = v3166;

    // 0x141aa2e41: sub r8, rax
    r8 = t151;

    // 0x141aa2e44: add r8, rcx
    r8 = t152;

    // 0x141aa2e51: add rsi, r8
    rsi = t153;

    // 0x141aa2e58: add rsi, rax
    rsi = v6299;

    // 0x141aa2e68: mov rax, qword ptr [rbp - 0x108]
    rax = v3218;

    // 0x141aa2e6f: sub rcx, rax
    rcx = t154;

    // 0x141aa2e7c: add r8, rcx
    r8 = t155;

    // 0x141aa2e83: add r8, rax
    r8 = v6348;

    // 0x141aa2e86: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4820;

    // 0x141aa2e8a: or rcx, qword ptr [rbp - 0xb8]
    rcx = v4639;

    // 0x141aa2e95: or rcx, qword ptr [rbp - 0x18]
    rcx = v5384;

    // 0x141aa2e99: mov r13, qword ptr [rbp - 0x110]
    r13 = v3231;

    // 0x141aa2ea0: mov rax, qword ptr [rbp - 0xd0]
    rax = v3962;

    // 0x141aa2ea7: sub r13, rax
    r13 = v6407;

    // 0x141aa2eae: add r13, rax
    r13 = v6409;

    // 0x141aa2ebb: mov rax, qword ptr [rbp - 0x60]
    rax = v3298;

    // 0x141aa2ebf: mov rbx, rax
    rbx = v6433;

    // 0x141aa2ec2: xor rbx, r10
    rbx = v6431;

    // 0x141aa2ec9: mov rcx, rbx
    rcx = v6444;

    // 0x141aa2ed0: mov r14, rbx
    r14 = v6444;

    // 0x141aa2ed7: shr r14, cl
    r14 = v6459;

    // 0x141aa2eeb: xor rax, r10
    rax = v6484;

    // 0x141aa2ef2: mov rcx, rax
    rcx = v6493;

    // 0x141aa2ef9: mov rbx, rax
    rbx = v6493;

    // 0x141aa2f00: shr rbx, cl
    rbx = v6508;

    // 0x141aa2f1a: sub rcx, r13
    rcx = v6542;

    // 0x141aa2f2e: mov rax, qword ptr [rbp - 0x78]
    rax = v3715;

    // 0x141aa2f32: sub rax, r13
    rax = v6571;

    // 0x141aa2f35: add r13, r10
    r13 = v6567;

    // 0x141aa2f38: sub rax, r10
    rax = v6573;

    // 0x141aa2f3f: add rax, r13
    rax = v6581;

    // 0x141aa2f42: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4756;

    // 0x141aa2f49: or rbx, qword ptr [rbp - 0x38]
    rbx = t156;

    // 0x141aa2f52: mov r14, qword ptr [rbp - 0x120]
    r14 = v3257;

    // 0x141aa2f59: mov r13, qword ptr [rbp - 0x70]
    r13 = v3283;

    // 0x141aa2f5d: sub r14, r13
    r14 = t157;

    // 0x141aa2f67: or rbx, qword ptr [rbp - 0x40]
    rbx = t158;

    // 0x141aa2f6b: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x141aa2f8b: setne bl
    rbx = t159;

    // 0x141aa2f8e: or bl, r10b
    rbx = t160;

    // 0x141aa2f91: and bl, cl
    rbx = t161;

    // 0x141aa2f93: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3192;

    // 0x141aa2f97: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3270;

    // 0x141aa2f9e: sub rcx, rdi
    rcx = t162;

    // 0x141aa2fa5: mov rsi, rcx
    rsi = v6735;

    // 0x141aa2fa8: mov rax, rdx
    rax = v6267;

    // 0x141aa2fab: mov r8, qword ptr [rbp - 0x18]
    r8 = v5384;

    // 0x141aa2faf: or rax, r8
    rax = v6743;

    // 0x141aa2fb2: movzx ecx, bl
    rcx = t163;

    // 0x141aa2fb5: or rax, rcx
    rax = v6754;

    // 0x141aa2fb8: or rax, r9
    rax = v6756;

    // 0x141aa2fbb: imul rax, r14
    rax = t164;

    // 0x141aa2fbf: add rax, r13
    rax = t165;

    // 0x141aa2fc9: add rsi, rdi
    rsi = v6725;

    // 0x141aa2fe1: mov r10, qword ptr [rbp - 0x48]
    r10 = v3205;

    // 0x141aa2fe5: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3153;

    // 0x141aa2ffd: add rcx, rax
    rcx = v6836;

    // 0x141aa3011: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6382;

    // 0x141aa3038: add rcx, rdx
    rcx = v6889;

    // 0x141aa303f: sub rdx, rcx
    rdx = v6885;

    // 0x141aa304c: add rsi, rdx
    rsi = v6911;

    // 0x141aa3053: sub rdx, rsi
    rdx = v6903;

    // 0x141aa3060: add rdi, rdx
    rdi = v6933;

    // 0x141aa3068: sub rdx, rdi
    rdx = v6925;

    // 0x141aa3075: add r8, rdx
    r8 = v6955;

    // 0x141aa307c: add rax, r10
    rax = v6822;

    // 0x141aa307f: add rax, rcx
    rax = v6969;

    // 0x141aa3082: add rax, rsi
    rax = v6977;

    // 0x141aa3085: add rax, rdi
    rax = v6985;

    // 0x141aa3088: add rax, r8
    rax = v6993;

    // 0x141aa3098: add rcx, r11
    rcx = t166;

    // 0x141aa309b: mov r12, r15
    r12 = v6650;

    // 0x141aa30a5: pop rbp
    rbp = v2057;

    // 0x1403fa6f3: mov rsp, r12
    rsp = v7027;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6278;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6331;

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
    r9 = v6372;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6601;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6774;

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
    rdx = v6793;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fa703: call qword ptr [rsp + 8]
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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

    // 0x14041473a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400125ee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400125fc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140012611: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x18;
    *(uint8_t*)0x7fff001fefe6 = 0xfd;
    *(uint8_t*)0x7fff001fefe5 = 0xc3;
    *(uint8_t*)0x7fff001fefe4 = 0x51;
    *(uint8_t*)0x7fff001fefe3 = 0x8e;
    *(uint8_t*)0x7fff001fefe2 = 0x30;
    *(uint8_t*)0x7fff001fefe1 = 0xfa;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141aa2295: push rbp
    *(uint8_t*)0x7fff001fee37 = t223;
    *(uint8_t*)0x7fff001fee36 = t224;
    *(uint8_t*)0x7fff001fee35 = t225;
    *(uint8_t*)0x7fff001fee34 = t226;
    *(uint8_t*)0x7fff001fee33 = t227;
    *(uint8_t*)0x7fff001fee32 = t228;
    *(uint8_t*)0x7fff001fee31 = t229;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aa22c7: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe99c8e7f65fa4b15;

    // 0x141aa22ca: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141aa22db: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe99c8e7f65fa4b16;

    // 0x141aa230c: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2849;

    // 0x141aa231d: cmp r14, r9
    *(bytes<0>*)<sym> = 0x9c72546cf8342933;

    // 0x141aa2324: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2919;

    // 0x141aa2337: cmp r14, r9
    *(bytes<0>*)<sym> = 0x9c72546cf8342934;

    // 0x141aa233e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2949;

    // 0x141aa2373: cmp r14, r9
    *(bytes<0>*)<sym> = 0x85bdd80e27efcc70;

    // 0x141aa239d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xf0;
    *(uint8_t*)0x7fff001fed3e = 0x8f;
    *(uint8_t*)0x7fff001fed3d = 0x48;
    *(uint8_t*)0x7fff001fed3c = 0x32;
    *(uint8_t*)0x7fff001fed3b = 0x25;
    *(uint8_t*)0x7fff001fed3a = 0x8f;
    *(uint8_t*)0x7fff001fed39 = 0x64;
    *(uint64_t*)0x7fff001fed38 = v3074;

    // 0x141aa23b1: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141aa23c0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t251;
    *(uint8_t*)0x7fff001fed4e = t252;
    *(uint8_t*)0x7fff001fed4d = t253;
    *(uint8_t*)0x7fff001fed4c = t254;
    *(uint8_t*)0x7fff001fed4b = t255;
    *(uint8_t*)0x7fff001fed4a = t256;
    *(uint8_t*)0x7fff001fed49 = t257;
    *(uint64_t*)0x7fff001fed48 = v3115;

    // 0x141aa23cf: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t258;
    *(uint8_t*)0x7fff001fed46 = t259;
    *(uint8_t*)0x7fff001fed45 = t260;
    *(uint8_t*)0x7fff001fed44 = t261;
    *(uint8_t*)0x7fff001fed43 = t262;
    *(uint8_t*)0x7fff001fed42 = t263;
    *(uint8_t*)0x7fff001fed41 = t264;
    *(uint64_t*)0x7fff001fed40 = v3134;

    // 0x141aa23da: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x71;
    *(uint8_t*)0x7fff001fedb6 = 0x77;
    *(uint8_t*)0x7fff001fedb5 = 0x7c;
    *(uint8_t*)0x7fff001fedb4 = 0xab;
    *(uint8_t*)0x7fff001fedb3 = 0x2d;
    *(uint8_t*)0x7fff001fedb2 = 0xc1;
    *(uint8_t*)0x7fff001fedb1 = 0x70;
    *(uint64_t*)0x7fff001fedb0 = v3153;

    // 0x141aa23e3: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t265;
    *(uint8_t*)0x7fff001fed36 = t266;
    *(uint8_t*)0x7fff001fed35 = t267;
    *(uint8_t*)0x7fff001fed34 = t268;
    *(uint8_t*)0x7fff001fed33 = t269;
    *(uint8_t*)0x7fff001fed32 = t270;
    *(uint8_t*)0x7fff001fed31 = t271;
    *(uint64_t*)0x7fff001fed30 = v3166;

    // 0x141aa23ef: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t272;
    *(uint8_t*)0x7fff001fedf6 = t273;
    *(uint8_t*)0x7fff001fedf5 = t274;
    *(uint8_t*)0x7fff001fedf4 = t275;
    *(uint8_t*)0x7fff001fedf3 = t276;
    *(uint8_t*)0x7fff001fedf2 = t277;
    *(uint8_t*)0x7fff001fedf1 = t278;
    *(uint64_t*)0x7fff001fedf0 = v3179;

    // 0x141aa23fb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t279;
    *(uint8_t*)0x7fff001fedce = t280;
    *(uint8_t*)0x7fff001fedcd = t281;
    *(uint8_t*)0x7fff001fedcc = t282;
    *(uint8_t*)0x7fff001fedcb = t283;
    *(uint8_t*)0x7fff001fedca = t284;
    *(uint8_t*)0x7fff001fedc9 = t285;
    *(uint64_t*)0x7fff001fedc8 = v3192;

    // 0x141aa2407: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v3205;

    // 0x141aa2413: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t286;
    *(uint8_t*)0x7fff001fed2e = t287;
    *(uint8_t*)0x7fff001fed2d = t288;
    *(uint8_t*)0x7fff001fed2c = t289;
    *(uint8_t*)0x7fff001fed2b = t290;
    *(uint8_t*)0x7fff001fed2a = t291;
    *(uint8_t*)0x7fff001fed29 = t292;
    *(uint64_t*)0x7fff001fed28 = v3218;

    // 0x141aa2422: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3231;

    // 0x141aa2431: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
    *(uint64_t*)0x7fff001fee20 = v3244;

    // 0x141aa243d: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t300;
    *(uint8_t*)0x7fff001fed16 = t301;
    *(uint8_t*)0x7fff001fed15 = t302;
    *(uint8_t*)0x7fff001fed14 = t303;
    *(uint8_t*)0x7fff001fed13 = t304;
    *(uint8_t*)0x7fff001fed12 = t305;
    *(uint8_t*)0x7fff001fed11 = t306;
    *(uint64_t*)0x7fff001fed10 = v3257;

    // 0x141aa244c: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t307;
    *(uint8_t*)0x7fff001fed0e = t308;
    *(uint8_t*)0x7fff001fed0d = t309;
    *(uint8_t*)0x7fff001fed0c = t310;
    *(uint8_t*)0x7fff001fed0b = t311;
    *(uint8_t*)0x7fff001fed0a = t312;
    *(uint8_t*)0x7fff001fed09 = t313;
    *(uint64_t*)0x7fff001fed08 = v3270;

    // 0x141aa245b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x29;
    *(uint8_t*)0x7fff001fedc6 = 0x28;
    *(uint8_t*)0x7fff001fedc5 = 0x63;
    *(uint8_t*)0x7fff001fedc4 = 0xdc;
    *(uint8_t*)0x7fff001fedc3 = 0xe7;
    *(uint8_t*)0x7fff001fedc2 = 0xe5;
    *(uint8_t*)0x7fff001fedc1 = 0xd8;
    *(uint64_t*)0x7fff001fedc0 = v3283;

    // 0x141aa246d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3298;

    // 0x141aa24d1: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3401;

    // 0x141aa2540: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3520;

    // 0x141aa258f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xe2;
    *(uint8_t*)0x7fff001fed5e = 0x36;
    *(uint8_t*)0x7fff001fed5d = 0xba;
    *(uint8_t*)0x7fff001fed5c = 0x71;
    *(uint8_t*)0x7fff001fed5b = 0x63;
    *(uint8_t*)0x7fff001fed5a = 0x5f;
    *(uint8_t*)0x7fff001fed59 = 0x57;
    *(uint64_t*)0x7fff001fed58 = v3611;

    // 0x141aa25c8: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3683;

    // 0x141aa25da: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3715;

    // 0x141aa25e2: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3733;

    // 0x141aa25ed: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3748;

    // 0x141aa25f1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3018;

    // 0x141aa2606: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x9f;
    *(uint8_t*)0x7fff001fede6 = 0xe3;
    *(uint8_t*)0x7fff001fede5 = 0x4a;
    *(uint8_t*)0x7fff001fede4 = 0xf2;
    *(uint32_t*)0x7fff001fede4 = 0x9fe34af2;

    // 0x141aa260b: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa2613: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x141aa2643: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa2684: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x18;
    *(uint8_t*)0x7fff001fedde = 0xfd;
    *(uint8_t*)0x7fff001feddd = 0xc3;
    *(uint8_t*)0x7fff001feddc = 0x51;
    *(uint8_t*)0x7fff001feddb = 0x8e;
    *(uint8_t*)0x7fff001fedda = 0x30;
    *(uint8_t*)0x7fff001fedd9 = 0xfa;
    *(uint64_t*)0x7fff001fedd8 = v3547;

    // 0x141aa268f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3962;

    // 0x141aa278e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4287;

    // 0x141aa27cd: mov qword ptr [r12 + r13], rcx
    *(uint64_t*)0x7fff001fed00 = v4364;

    // 0x141aa27e7: cmp r14, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x141aa27ee: and esi, ebx
    *(bytes<0>*)<sym> = t315;

    // 0x141aa2885: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t316;
    *(uint8_t*)0x7fff001fedfe = t317;
    *(uint8_t*)0x7fff001fedfd = t318;
    *(uint8_t*)0x7fff001fedfc = t319;
    *(uint8_t*)0x7fff001fedfb = t320;
    *(uint8_t*)0x7fff001fedfa = t321;
    *(uint8_t*)0x7fff001fedf9 = t322;
    *(uint64_t*)0x7fff001fedf8 = v4579;

    // 0x141aa28a0: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t323;
    *(uint8_t*)0x7fff001fedf6 = t324;
    *(uint8_t*)0x7fff001fedf5 = t325;
    *(uint8_t*)0x7fff001fedf4 = t326;
    *(uint8_t*)0x7fff001fedf3 = t327;
    *(uint8_t*)0x7fff001fedf2 = t328;
    *(uint8_t*)0x7fff001fedf1 = t329;
    *(uint64_t*)0x7fff001fedf0 = v4617;

    // 0x141aa28ae: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4639;

    // 0x141aa2910: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t330;
    *(uint8_t*)0x7fff001fed6e = t331;
    *(uint8_t*)0x7fff001fed6d = t332;
    *(uint8_t*)0x7fff001fed6c = t333;
    *(uint8_t*)0x7fff001fed6b = t334;
    *(uint8_t*)0x7fff001fed6a = t335;
    *(uint8_t*)0x7fff001fed69 = t336;
    *(uint64_t*)0x7fff001fed68 = v4756;

    // 0x141aa294c: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4820;

    // 0x141aa2a43: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t337;
    *(uint8_t*)0x7fff001fed9e = t338;
    *(uint8_t*)0x7fff001fed9d = t339;
    *(uint8_t*)0x7fff001fed9c = t340;
    *(uint8_t*)0x7fff001fed9b = t341;
    *(uint8_t*)0x7fff001fed9a = t342;
    *(uint8_t*)0x7fff001fed99 = t343;
    *(uint64_t*)0x7fff001fed98 = v5115;

    // 0x141aa2b22: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5384;

    // 0x141aa2b45: mov qword ptr [rdx + r13], rcx
    *(uint64_t*)0x7fff001fed00 = v5423;

    // 0x141aa2b7c: mov qword ptr [r10 + r13], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5480;

    // 0x141aa2b88: mov dword ptr [rdi + r13], r10d
    *(uint8_t*)0x7fff001fed03 = 0x9f;
    *(uint8_t*)0x7fff001fed02 = 0xe3;
    *(uint8_t*)0x7fff001fed01 = 0x4a;
    *(uint32_t*)0x7fff001fed00 = 0x9fe34af2;

    // 0x141aa2ba6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa2bba: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5549;

    // 0x141aa2bed: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xc;
    *(uint8_t*)0x7fff001fee06 = 0xad;
    *(uint8_t*)0x7fff001fee05 = 0x57;
    *(uint8_t*)0x7fff001fee04 = 0x8;
    *(uint8_t*)0x7fff001fee03 = 0x8e;
    *(uint8_t*)0x7fff001fee02 = 0x14;
    *(uint8_t*)0x7fff001fee01 = 0x46;
    *(uint64_t*)0x7fff001fee00 = v5620;

    // 0x141aa2bf7: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t344;
    *(uint8_t*)0x7fff001fedae = t345;
    *(uint8_t*)0x7fff001fedad = t346;
    *(uint8_t*)0x7fff001fedac = t347;
    *(uint8_t*)0x7fff001fedab = t348;
    *(uint8_t*)0x7fff001fedaa = t349;
    *(uint8_t*)0x7fff001feda9 = t350;
    *(uint64_t*)0x7fff001feda8 = v5229;

    // 0x141aa2c01: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5412;

    // 0x141aa2cf1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5918;

    // 0x141aa2d40: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5990;

    // 0x141aa2d5e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xef1e41840528cad7;

    // 0x141aa2dd6: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v5115;

    // 0x141aa2de1: and ebx, eax
    *(bytes<0>*)<sym> = t351;

    // 0x141aa2e91: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6382;

    // 0x141aa2f72: mov qword ptr [r15], r11
    *(uint8_t*)0x7fff001fee47 = t352;
    *(uint8_t*)0x7fff001fee46 = t353;
    *(uint8_t*)0x7fff001fee45 = t354;
    *(uint8_t*)0x7fff001fee44 = t355;
    *(uint8_t*)0x7fff001fee43 = t356;
    *(uint8_t*)0x7fff001fee42 = t357;
    *(uint8_t*)0x7fff001fee41 = t358;
    *(uint64_t*)0x7fff001fee40 = v6184;

    // 0x141aa2f75: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
    *(uint64_t*)0x7fff001fee48 = v6278;

    // 0x141aa2f79: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
    *(uint64_t*)0x7fff001fee70 = v6331;

    // 0x141aa2f7d: mov qword ptr [r15 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v6372;

    // 0x141aa2f84: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6601;

    // 0x141aa2fb2: movzx ecx, bl
    *(bytes<0>*)<sym> = t380;
    *(bytes<0>*)<sym> = t381;

    // 0x141aa2fc2: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
    *(uint64_t*)0x7fff001fef40 = v6774;

    // 0x141aa2fcc: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
    *(uint64_t*)0x7fff001fefb0 = v6793;

    // 0x141aa3000: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x40;
    *(uint8_t*)0x7fff001fefd9 = 0xc6;
    *(uint64_t*)0x7fff001fefd8 = v6848;

    // 0x1403fa6f6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403fa6fb;

    // 0x1403fa703: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1403fa707;

    // 0x180e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
