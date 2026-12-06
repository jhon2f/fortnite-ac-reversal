# Devirtualized pseudocode — chain driver_1403f0f96

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f0f96` |
| seed | `0x6f6442c740af0fd4` |
| insns_emulated | `3326` |
| expected_insns | `796` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb70487d1e86efa03` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 772 |
| raw mem_writes | 5834 |
| stmts after lifting | 1754 |
| constant-only writes before fold | 1012 |
| constant-only writes after fold  | 1012 |
| byte-stores coalesced | 82 |
| stmts killed by DCE | 523 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0xb70487d1e86ee6bb
   rcx = 0x140329ec8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb70487d1e86efa05
```

## CSE common sub-expressions

```
    t1 = (v3972 ^ v3970)
    t2 = (v3976 * v3970)
    t3 = (v3987 >> 0x3c)
    t4 = (v3996 >> 0x20)
    t5 = (v3998 >> (zext<64>(extract<7:0>(v3989)) & 0x3f))
    t6 = (v4014 ^ v4012)
    t7 = (v4016 * v4012)
    t8 = (v4027 >> 0x3c)
    t9 = (v4036 >> 0x20)
   t10 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t11 = (v4005 ^ v3983)
   t12 = (v4052 * v3970)
   t13 = (v4045 ^ v4023)
   t14 = (v4063 * v4012)
   t15 = (v4059 ^ v4070)
   t16 = (v4081 + v4074)
   t17 = (v4093 ^ v4091)
   t18 = (v4095 * v4091)
   t19 = (v4106 >> 0x3c)
   t20 = (v4115 >> 0x20)
   t21 = (v4117 >> (zext<64>(extract<7:0>(v4108)) & 0x3f))
   t22 = (v4124 ^ v4102)
   t23 = (v4131 * v4091)
   t24 = (v4138 ^ v4070)
   t25 = (v4149 ^ v4142)
   t26 = (v4160 ^ v4158)
   t27 = (v4173 * v4158)
   t28 = (v4184 >> 0x3c)
   t29 = (v4193 >> 0x20)
   t30 = (v4195 >> (zext<64>(extract<7:0>(v4186)) & 0x3f))
   t31 = (v4202 ^ v4180)
   t32 = (v4209 * v4158)
   t33 = (v4216 ^ v4070)
   t34 = (v4227 ^ v4220)
   t35 = (v4229 | v4151)
   t36 = concat(0x0, ((v4281 == 1) ? 0x1 : 0x0))
   t37 = (v4287 ^ v4285)
   t38 = (v4289 * v4285)
   t39 = (v4300 >> 0x3c)
   t40 = (v4309 >> 0x20)
   t41 = (v4311 >> (zext<64>(extract<7:0>(v4302)) & 0x3f))
   t42 = (v4318 ^ v4296)
   t43 = (v4325 * v4285)
   t44 = (v4332 ^ v4070)
   t45 = concat(0x0, ((v4358 == 1) ? 0x1 : 0x0))
   t46 = (v4366 ^ v4364)
   t47 = (v4368 * v4364)
   t48 = (v4379 >> 0x3c)
   t49 = (v4388 >> 0x20)
   t50 = (v4390 >> (zext<64>(extract<7:0>(v4381)) & 0x3f))
   t51 = zext<?>(v4404)
   t52 = (v4405 * v4083)
   t53 = (v4397 ^ v4375)
   t54 = (v4416 * v4364)
   t55 = (v4429 ^ v4427)
   t56 = (v4431 * v4427)
   t57 = (v4442 >> 0x3c)
   t58 = (v4451 >> 0x20)
   t59 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
   t60 = (v4460 ^ v4438)
   t61 = (v4467 * v4427)
   t62 = (v4474 ^ v4423)
   t63 = (v4487 ^ v4485)
   t64 = (v4489 * v4485)
   t65 = (v4500 >> 0x3c)
   t66 = (v4509 >> 0x20)
   t67 = (v4511 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
   t68 = (v4525 ^ v4478)
   t69 = (v4518 ^ v4496)
   t70 = (v4547 * v4485)
   t71 = (v4554 ^ v4423)
   t72 = (v4565 ^ v4558)
   t73 = (v4589 + v4412)
   t74 = (v4647 - v4412)
   t75 = (v4649 + 0xb009d)
   t76 = (v4669 | v4574)
   t77 = concat(0x0, ((v4676 == 1) ? 0x1 : 0x0))
   t78 = (v4682 ^ v4680)
   t79 = (v4684 * v4680)
   t80 = (v4695 >> 0x3c)
   t81 = (v4704 >> 0x20)
   t82 = (v4706 >> (zext<64>(extract<7:0>(v4697)) & 0x3f))
   t83 = (v4713 ^ v4691)
   t84 = (v4776 * v4680)
   t85 = concat(0x0, (0x1 & ((v4676 == 1) ? 0x1 : 0x0)))
   t86 = (v4783 ^ v4423)
   t87 = (v4803 ^ v4796)
   t88 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4828)
   t90 = zext<?>(v4831)
   t91 = (v4362 ^ v4852)
   t92 = (v4854 * v4852)
   t93 = (v4865 >> 0x3c)
   t94 = (v4874 >> 0x20)
   t95 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t96 = (v4883 ^ v4861)
   t97 = (v4890 * v4852)
   t98 = (v4897 ^ v4423)
   t99 = (v4901 - v4412)
  t100 = (v4958 + v4908)
  t101 = (v4960 - v4665)
  t102 = (v5126 * v4839)
  t103 = (v4412 + v4665)
  t104 = (v5151 + v5134)
  t105 = (v5167 - v5159)
  t106 = (v5353 - v5159)
  t107 = (v5376 + v5368)
  t108 = (v5411 - v5403)
  t109 = (v5787 - v5159)
  t110 = (v5826 + v5818)
  t111 = (v4665 + v4591)
  t112 = (v5836 + v5134)
  t113 = (v5868 + v5860)
  t114 = (v5928 * v5924)
  t115 = (v5934 * v5926)
  t116 = (v5926 * v5945)
  t117 = (v5951 + v5930)
  t118 = (v5916 + v5967)
  t119 = (v5930 - v5979)
  t120 = (v5959 + v5983)
  t121 = (v6001 + v5967)
  t122 = (v5991 * v4832)
  t123 = (v6008 - v5979)
  t124 = (v5979 + v6016)
  t125 = (v6020 - v6016)
  t126 = (v6044 + v6036)
  t127 = (v5947 + v6028)
  t128 = (v5941 - v6028)
  t129 = (v4761 - v6120)
  t130 = (v6142 | v4567)
  t131 = (v6144 | v4527)
  t132 = concat(extract<63:8>(v5890), ((v6165 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v5159), 0x0)
  t134 = zext<?>(v6236)
  t135 = zext<?>(v6239)
  t136 = (v6254 * v6247)
  t137 = (v6260 + v6256)
  t138 = (v6262 * v2816)
  t139 = (v6314 * v6330)
  t140 = (v6229 + v6332)
  t141 = (v6322 - v6332)
  t142 = -(v6336)
  t143 = (v6420 - v6413)
  t144 = (v6430 + v6422)
  t145 = concat(extract<63:8>(v6422), 0x32)
  t146 = concat(0x0, (0x32 & v6235))
  t147 = zext<?>(v6461)
  t148 = (v6464 * v6432)
  t149 = (v6504 + v4591)
  t150 = (v6514 * v6330)
  t151 = (v6506 + v6516)
  t152 = (v6553 * v6546)
  t153 = (v6559 * v6546)
  t154 = (v6565 + v6561)
  t155 = (v6587 + v6579)
  t156 = (v6609 + v6601)
  t157 = (v6623 + v4735)
  t158 = (v6659 + v6657)
  t159 = (v6661 + v5882)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2050)
  t168 = extract<55:48>(v2050)
  t169 = extract<47:40>(v2050)
  t170 = extract<39:32>(v2050)
  t171 = extract<31:24>(v2050)
  t172 = extract<23:16>(v2050)
  t173 = extract<15:8>(v2050)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2058)
  t182 = extract<55:48>(v2058)
  t183 = extract<47:40>(v2058)
  t184 = extract<39:32>(v2058)
  t185 = extract<31:24>(v2058)
  t186 = extract<23:16>(v2058)
  t187 = extract<15:8>(v2058)
  t188 = extract<63:56>(v2056)
  t189 = extract<55:48>(v2056)
  t190 = extract<47:40>(v2056)
  t191 = extract<39:32>(v2056)
  t192 = extract<31:24>(v2056)
  t193 = extract<23:16>(v2056)
  t194 = extract<15:8>(v2056)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2055)
  t210 = extract<55:48>(v2055)
  t211 = extract<47:40>(v2055)
  t212 = extract<39:32>(v2055)
  t213 = extract<31:24>(v2055)
  t214 = extract<23:16>(v2055)
  t215 = extract<15:8>(v2055)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v2403)
  t224 = extract<55:48>(v2403)
  t225 = extract<47:40>(v2403)
  t226 = extract<39:32>(v2403)
  t227 = extract<31:24>(v2403)
  t228 = extract<23:16>(v2403)
  t229 = extract<15:8>(v2403)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2049)
  t238 = extract<55:48>(v2049)
  t239 = extract<47:40>(v2049)
  t240 = extract<39:32>(v2049)
  t241 = extract<31:24>(v2049)
  t242 = extract<23:16>(v2049)
  t243 = extract<15:8>(v2049)
  t244 = extract<63:56>(v3974)
  t245 = extract<55:48>(v3974)
  t246 = extract<47:40>(v3974)
  t247 = extract<39:32>(v3974)
  t248 = extract<31:24>(v3974)
  t249 = extract<23:16>(v3974)
  t250 = extract<15:8>(v3974)
  t251 = (v4336 - v4343)
  t252 = (extract<31:0>(v4360) & extract<31:0>(v4283))
  t253 = extract<63:56>(v4527)
  t254 = extract<55:48>(v4527)
  t255 = extract<47:40>(v4527)
  t256 = extract<39:32>(v4527)
  t257 = extract<31:24>(v4527)
  t258 = extract<23:16>(v4527)
  t259 = extract<15:8>(v4527)
  t260 = extract<63:56>(v4567)
  t261 = extract<55:48>(v4567)
  t262 = extract<47:40>(v4567)
  t263 = extract<39:32>(v4567)
  t264 = extract<31:24>(v4567)
  t265 = extract<23:16>(v4567)
  t266 = extract<15:8>(v4567)
  t267 = extract<63:56>(v4591)
  t268 = extract<55:48>(v4591)
  t269 = extract<47:40>(v4591)
  t270 = extract<39:32>(v4591)
  t271 = extract<31:24>(v4591)
  t272 = extract<23:16>(v4591)
  t273 = extract<15:8>(v4591)
  t274 = extract<63:56>(v4722)
  t275 = extract<55:48>(v4722)
  t276 = extract<47:40>(v4722)
  t277 = extract<39:32>(v4722)
  t278 = extract<31:24>(v4722)
  t279 = extract<23:16>(v4722)
  t280 = extract<15:8>(v4722)
  t281 = extract<63:56>(v4748)
  t282 = extract<55:48>(v4748)
  t283 = extract<47:40>(v4748)
  t284 = extract<39:32>(v4748)
  t285 = extract<31:24>(v4748)
  t286 = extract<23:16>(v4748)
  t287 = extract<15:8>(v4748)
  t288 = extract<63:56>(v4805)
  t289 = extract<55:48>(v4805)
  t290 = extract<47:40>(v4805)
  t291 = extract<39:32>(v4805)
  t292 = extract<31:24>(v4805)
  t293 = extract<23:16>(v4805)
  t294 = extract<15:8>(v4805)
  t295 = (0x1 & ((v4676 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v4827)
  t297 = (extract<31:0>(v4825) & v4828)
  t298 = extract<63:56>(v4832)
  t299 = extract<55:48>(v4832)
  t300 = extract<47:40>(v4832)
  t301 = extract<39:32>(v4832)
  t302 = extract<31:24>(v4831)
  t303 = extract<23:16>(v4831)
  t304 = extract<15:8>(v4831)
  t305 = extract<63:56>(v4960)
  t306 = extract<55:48>(v4960)
  t307 = extract<47:40>(v4960)
  t308 = extract<39:32>(v4960)
  t309 = extract<31:24>(v4960)
  t310 = extract<23:16>(v4960)
  t311 = extract<15:8>(v4960)
  t312 = extract<63:56>(v5882)
  t313 = extract<55:48>(v5882)
  t314 = extract<47:40>(v5882)
  t315 = extract<39:32>(v5882)
  t316 = extract<31:24>(v5882)
  t317 = extract<23:16>(v5882)
  t318 = extract<15:8>(v5882)
  t319 = extract<63:56>(v5890)
  t320 = extract<55:48>(v5890)
  t321 = extract<47:40>(v5890)
  t322 = extract<39:32>(v5890)
  t323 = extract<31:24>(v5890)
  t324 = extract<23:16>(v5890)
  t325 = extract<15:8>(v5890)
  t326 = extract<63:56>(v6112)
  t327 = extract<55:48>(v6112)
  t328 = extract<47:40>(v6112)
  t329 = extract<39:32>(v6112)
  t330 = extract<31:24>(v6112)
  t331 = extract<23:16>(v6112)
  t332 = extract<15:8>(v6112)
  t333 = extract<63:56>(v6134)
  t334 = extract<55:48>(v6134)
  t335 = extract<47:40>(v6134)
  t336 = extract<39:32>(v6134)
  t337 = extract<31:24>(v6134)
  t338 = extract<23:16>(v6134)
  t339 = extract<15:8>(v6134)
  t340 = ((v6165 == 0) ? 0x1 : 0x0)
  t341 = zext<?>(v6235)
  t342 = (0x1 & v6236)
  t343 = extract<63:56>(v6270)
  t344 = extract<55:48>(v6270)
  t345 = extract<47:40>(v6270)
  t346 = extract<39:32>(v6270)
  t347 = extract<31:24>(v6270)
  t348 = extract<23:16>(v6270)
  t349 = extract<15:8>(v6270)
  t350 = extract<63:56>(v6392)
  t351 = extract<55:48>(v6392)
  t352 = extract<47:40>(v6392)
  t353 = extract<39:32>(v6392)
  t354 = extract<31:24>(v6392)
  t355 = extract<23:16>(v6392)
  t356 = extract<15:8>(v6392)
  t357 = (0x32 & v6235)
  t358 = zext<?>(v6460)
  t359 = extract<63:56>(v6485)
  t360 = extract<55:48>(v6485)
  t361 = extract<47:40>(v6485)
  t362 = extract<39:32>(v6485)
  t363 = extract<31:24>(v6485)
  t364 = extract<23:16>(v6485)
  t365 = extract<15:8>(v6485)
  t366 = extract<63:56>(v6520)
  t367 = extract<55:48>(v6520)
  t368 = extract<47:40>(v6520)
  t369 = extract<39:32>(v6520)
  t370 = extract<31:24>(v6520)
  t371 = extract<23:16>(v6520)
  t372 = extract<15:8>(v6520)
  t373 = extract<7:0>(v6735)
  t374 = (0x2 * extract<7:0>(v6735))
  t375 = (0x3 * extract<7:0>(v6735))
  t376 = (0x4 * extract<7:0>(v6735))
  t377 = (0x5 * extract<7:0>(v6735))
  t378 = (0x6 * extract<7:0>(v6735))
  t379 = (0x7 * extract<7:0>(v6735))
  t380 = (0x8 * extract<7:0>(v6735))
  t381 = (0x9 * extract<7:0>(v6735))
  t382 = (0xa * extract<7:0>(v6735))
  t383 = (0xb * extract<7:0>(v6735))
  t384 = (0xc * extract<7:0>(v6735))
  t385 = (0xd * extract<7:0>(v6735))
  t386 = (0xe * extract<7:0>(v6735))
  t387 = (0xf * extract<7:0>(v6735))
  t388 = (0x10 * extract<7:0>(v6735))
  t389 = (0x11 * extract<7:0>(v6735))
  t390 = (0x12 * extract<7:0>(v6735))
  t391 = (0x13 * extract<7:0>(v6735))
  t392 = (0x14 * extract<7:0>(v6735))
  t393 = (0x15 * extract<7:0>(v6735))
  t394 = (0x16 * extract<7:0>(v6735))
  t395 = (0x17 * extract<7:0>(v6735))
  t396 = (0x18 * extract<7:0>(v6735))
  t397 = (0x19 * extract<7:0>(v6735))
  t398 = (0x1a * extract<7:0>(v6735))
  t399 = (0x1b * extract<7:0>(v6735))
  t400 = (0x1c * extract<7:0>(v6735))
  t401 = (0x1d * extract<7:0>(v6735))
  t402 = (0x1e * extract<7:0>(v6735))
  t403 = (0x1f * extract<7:0>(v6735))
  t404 = (0x20 * extract<7:0>(v6735))
  t405 = (0x21 * extract<7:0>(v6735))
  t406 = (0x22 * extract<7:0>(v6735))
  t407 = (0x23 * extract<7:0>(v6735))
  t408 = (0x24 * extract<7:0>(v6735))
  t409 = (0x25 * extract<7:0>(v6735))
  t410 = (0x26 * extract<7:0>(v6735))
  t411 = (0x27 * extract<7:0>(v6735))
  t412 = (0x28 * extract<7:0>(v6735))
  t413 = (0x29 * extract<7:0>(v6735))
  t414 = (0x2a * extract<7:0>(v6735))
  t415 = (0x2b * extract<7:0>(v6735))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412dc824: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f136e5: mov rbp, rsp
    rbp = v2783;

    // 0x141f136f3: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141f13702: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x141f1372d: mov rsi, rcx
    rsi = v2862;

    // 0x141f13734: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141f13763: imul rcx, rsi
    rcx = v2908;

    // 0x141f137a6: add r15, rcx
    r15 = v2916;

    // 0x141f137bb: mov r9, rcx
    r9 = v3025;

    // 0x141f137cf: mov r13, rdi
    r13 = v2877;

    // 0x141f137e0: mov rax, rdi
    rax = v3051;

    // 0x141f137e6: mov rcx, rax
    rcx = v3062;

    // 0x141f137e9: mov r8, rdx
    r8 = v3063;

    // 0x141f137fe: mov rax, rsi
    rax = v3042;

    // 0x141f13827: add rax, rcx
    rax = v3067;

    // 0x141f1385b: mov rcx, rax
    rcx = v3137;

    // 0x141f13866: mov r9, rax
    r9 = v3137;

    // 0x141f1389b: mov r10, rax
    r10 = v3137;

    // 0x141f138f1: mov rdi, r13
    rdi = v3049;

    // 0x141f13902: mov rax, rdi
    rax = v3482;

    // 0x141f13908: mov rsi, rax
    rsi = v3493;

    // 0x141f1390b: mov rcx, rdx
    rcx = v3494;

    // 0x141f13940: add rax, rsi
    rax = v3498;

    // 0x141f13970: mov r8, rax
    r8 = v3566;

    // 0x141f13977: mov rdi, rax
    rdi = v3566;

    // 0x141f139bc: mov r14, rax
    r14 = v3566;

    // 0x141f13a24: mov r10, rax
    r10 = v3946;

    // 0x141f13a2e: mov r13, qword ptr [rbp - 0x48]
    r13 = v2673;

    // 0x141f13a32: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141f13a43: mov rdi, rax
    rdi = v3968;

    // 0x141f13a46: mov r11, rax
    r11 = v3968;

    // 0x141f13a49: xor rdi, rsi
    rdi = t1;

    // 0x141f13a4c: imul rdi, rsi
    rdi = t2;

    // 0x141f13a50: mov rcx, rdi
    rcx = v3983;

    // 0x141f13a53: shr rcx, 0x3c
    rcx = t3;

    // 0x141f13a57: mov rdx, rdi
    rdx = v3983;

    // 0x141f13a5a: shr rdx, 0x20
    rdx = t4;

    // 0x141f13a5e: shr rdx, cl
    rdx = t5;

    // 0x141f13a6b: mov r9, rax
    r9 = v3968;

    // 0x141f13a6e: xor r9, r8
    r9 = t6;

    // 0x141f13a71: imul r9, r8
    r9 = t7;

    // 0x141f13a75: mov rcx, r9
    rcx = v4023;

    // 0x141f13a78: shr rcx, 0x3c
    rcx = t8;

    // 0x141f13a7c: mov rax, r9
    rax = v4023;

    // 0x141f13a7f: shr rax, 0x20
    rax = t9;

    // 0x141f13a83: shr rax, cl
    rax = t10;

    // 0x141f13a86: xor rdx, rdi
    rdx = t11;

    // 0x141f13a89: imul rdx, rsi
    rdx = t12;

    // 0x141f13a8d: xor rax, r9
    rax = t13;

    // 0x141f13a90: imul rax, r8
    rax = t14;

    // 0x141f13a94: xor rdx, rax
    rdx = t15;

    // 0x141f13aa1: add rsi, rdx
    rsi = t16;

    // 0x141f13aae: mov rdi, r11
    rdi = v3974;

    // 0x141f13ab1: xor rdi, rdx
    rdi = t17;

    // 0x141f13ab4: imul rdi, rdx
    rdi = t18;

    // 0x141f13ab8: mov rcx, rdi
    rcx = v4102;

    // 0x141f13abb: shr rcx, 0x3c
    rcx = t19;

    // 0x141f13abf: mov r8, rdi
    r8 = v4102;

    // 0x141f13ac2: shr r8, 0x20
    r8 = t20;

    // 0x141f13ac6: shr r8, cl
    r8 = t21;

    // 0x141f13ac9: xor r8, rdi
    r8 = t22;

    // 0x141f13acc: imul r8, rdx
    r8 = t23;

    // 0x141f13ad0: xor r8, rax
    r8 = t24;

    // 0x141f13add: xor rdx, r8
    rdx = t25;

    // 0x141f13aea: mov r8, r11
    r8 = v3974;

    // 0x141f13af4: xor r8, rdi
    r8 = t26;

    // 0x141f13af7: imul r8, rdi
    r8 = t27;

    // 0x141f13afb: mov rcx, r8
    rcx = v4180;

    // 0x141f13afe: shr rcx, 0x3c
    rcx = t28;

    // 0x141f13b02: mov r9, r8
    r9 = v4180;

    // 0x141f13b05: shr r9, 0x20
    r9 = t29;

    // 0x141f13b09: shr r9, cl
    r9 = t30;

    // 0x141f13b0c: xor r9, r8
    r9 = t31;

    // 0x141f13b0f: imul r9, rdi
    r9 = t32;

    // 0x141f13b13: xor r9, rax
    r9 = t33;

    // 0x141f13b20: xor rcx, r9
    rcx = t34;

    // 0x141f13b23: mov rdi, r10
    rdi = v3953;

    // 0x141f13b35: add rdi, r12
    rdi = v3473;

    // 0x141f13b3a: or rcx, rdx
    rcx = t35;

    // 0x141f13b3d: sete bl
    rbx = t36;

    // 0x141f13b4a: mov r8, r11
    r8 = v3974;

    // 0x141f13b4d: xor r8, rdx
    r8 = t37;

    // 0x141f13b50: imul r8, rdx
    r8 = t38;

    // 0x141f13b54: mov rcx, r8
    rcx = v4296;

    // 0x141f13b57: shr rcx, 0x3c
    rcx = t39;

    // 0x141f13b5b: mov r9, r8
    r9 = v4296;

    // 0x141f13b5e: shr r9, 0x20
    r9 = t40;

    // 0x141f13b62: shr r9, cl
    r9 = t41;

    // 0x141f13b65: xor r9, r8
    r9 = t42;

    // 0x141f13b68: imul r9, rdx
    r9 = t43;

    // 0x141f13b6c: xor r9, rax
    r9 = t44;

    // 0x141f13b7f: sete r14b
    r14 = t45;

    // 0x141f13b83: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x141f13b94: mov r10, rdx
    r10 = v4362;

    // 0x141f13b97: xor r10, r9
    r10 = t46;

    // 0x141f13b9a: imul r10, r9
    r10 = t47;

    // 0x141f13b9e: mov rcx, r10
    rcx = v4375;

    // 0x141f13ba1: shr rcx, 0x3c
    rcx = t48;

    // 0x141f13ba5: mov rax, r10
    rax = v4375;

    // 0x141f13ba8: shr rax, 0x20
    rax = t49;

    // 0x141f13bac: shr rax, cl
    rax = t50;

    // 0x141f13baf: and r14d, ebx
    r14 = t51;

    // 0x141f13bb2: imul r14, rsi
    r14 = t52;

    // 0x141f13bb6: xor rax, r10
    rax = t53;

    // 0x141f13bb9: imul rax, r9
    rax = t54;

    // 0x141f13bc7: mov r10, rdx
    r10 = v4362;

    // 0x141f13bca: xor r10, r9
    r10 = t55;

    // 0x141f13bcd: imul r10, r9
    r10 = t56;

    // 0x141f13bd1: mov rcx, r10
    rcx = v4438;

    // 0x141f13bd4: shr rcx, 0x3c
    rcx = t57;

    // 0x141f13bd8: mov rsi, r10
    rsi = v4438;

    // 0x141f13bdb: shr rsi, 0x20
    rsi = t58;

    // 0x141f13bdf: shr rsi, cl
    rsi = t59;

    // 0x141f13be2: xor rsi, r10
    rsi = t60;

    // 0x141f13be5: imul rsi, r9
    rsi = t61;

    // 0x141f13be9: xor rsi, rax
    rsi = t62;

    // 0x141f13bf6: mov r10, rdx
    r10 = v4362;

    // 0x141f13bf9: xor r10, r9
    r10 = t63;

    // 0x141f13bfc: imul r10, r9
    r10 = t64;

    // 0x141f13c00: mov rcx, r10
    rcx = v4496;

    // 0x141f13c03: shr rcx, 0x3c
    rcx = t65;

    // 0x141f13c07: mov r11, r10
    r11 = v4496;

    // 0x141f13c0a: shr r11, 0x20
    r11 = t66;

    // 0x141f13c0e: shr r11, cl
    r11 = t67;

    // 0x141f13c1b: xor rcx, rsi
    rcx = t68;

    // 0x141f13c1e: mov r12, rcx
    r12 = v4527;

    // 0x141f13c28: xor r11, r10
    r11 = t69;

    // 0x141f13c2b: imul r11, r9
    r11 = t70;

    // 0x141f13c2f: xor r11, rax
    r11 = t71;

    // 0x141f13c3c: xor rcx, r11
    rcx = t72;

    // 0x141f13c3f: mov r10, rcx
    r10 = v4567;

    // 0x141f13c49: mov rsi, r13
    rsi = v3966;

    // 0x141f13c4c: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141f13c50: add rcx, r14
    rcx = t73;

    // 0x141f13c57: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2829;

    // 0x141f13c66: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2862;

    // 0x141f13c7b: sub r8, r14
    r8 = t74;

    // 0x141f13c7e: add r8, 0xb009d
    r8 = t75;

    // 0x141f13c85: imul r8, r9
    r8 = v4657;

    // 0x141f13c89: mov rcx, r12
    rcx = v4534;

    // 0x141f13c8c: or rcx, r10
    rcx = t76;

    // 0x141f13c8f: sete r9b
    r9 = t77;

    // 0x141f13c9d: mov r11, rdx
    r11 = v4362;

    // 0x141f13ca0: xor r11, r10
    r11 = t78;

    // 0x141f13ca3: imul r11, r10
    r11 = t79;

    // 0x141f13ca7: mov rcx, r11
    rcx = v4691;

    // 0x141f13caa: shr rcx, 0x3c
    rcx = t80;

    // 0x141f13cae: mov r13, r11
    r13 = v4691;

    // 0x141f13cb1: shr r13, 0x20
    r13 = t81;

    // 0x141f13cb5: shr r13, cl
    r13 = t82;

    // 0x141f13cb8: mov rcx, rsi
    rcx = v4587;

    // 0x141f13cbb: mov rsi, qword ptr [rsi + 8]
    rsi = v2048;

    // 0x141f13cc3: mov rsi, qword ptr [rcx + 0xc0]
    rsi = v2390;

    // 0x141f13cce: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x141f13cdc: mov r12, qword ptr [rcx + 0x198]
    r12 = v2729;

    // 0x141f13ce3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3106;

    // 0x141f13ceb: xor r13, r11
    r13 = t83;

    // 0x141f13cee: imul r13, r10
    r13 = t84;

    // 0x141f13cf2: mov rcx, rbx
    rcx = v4627;

    // 0x141f13cf5: and cl, r9b
    rcx = t85;

    // 0x141f13cf8: xor r13, rax
    r13 = t86;

    // 0x141f13d05: xor rsi, r13
    rsi = t87;

    // 0x141f13d11: sete sil
    rsi = t88;

    // 0x141f13d15: movzx ecx, cl
    rcx = t89;

    // 0x141f13d18: and esi, ecx
    rsi = t90;

    // 0x141f13d1a: mov r11, rsi
    r11 = v4832;

    // 0x141f13d2b: xor rdx, r9
    rdx = t91;

    // 0x141f13d2e: imul rdx, r9
    rdx = t92;

    // 0x141f13d32: mov rcx, rdx
    rcx = v4861;

    // 0x141f13d35: shr rcx, 0x3c
    rcx = t93;

    // 0x141f13d39: mov rdi, rdx
    rdi = v4861;

    // 0x141f13d3c: shr rdi, 0x20
    rdi = t94;

    // 0x141f13d40: shr rdi, cl
    rdi = t95;

    // 0x141f13d43: xor rdi, rdx
    rdi = t96;

    // 0x141f13d46: imul rdi, r9
    rdi = t97;

    // 0x141f13d4a: xor rdi, rax
    rdi = t98;

    // 0x141f13d4d: sub rdi, r14
    rdi = t99;

    // 0x141f13d5a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3049;

    // 0x141f13d5e: mov rdx, rsi
    rdx = v4918;

    // 0x141f13d61: xor rdx, rax
    rdx = v4916;

    // 0x141f13d68: mov rcx, rdx
    rcx = v4929;

    // 0x141f13d6f: mov r9, rdx
    r9 = v4929;

    // 0x141f13d83: add r15, rdi
    r15 = t100;

    // 0x141f13d9b: mov rdi, rsi
    rdi = v4918;

    // 0x141f13d9e: mov r13, rsi
    r13 = v4918;

    // 0x141f13da1: xor rdi, rdx
    rdi = v4990;

    // 0x141f13da8: mov rcx, rdi
    rcx = v5003;

    // 0x141f13daf: mov rax, rdi
    rax = v5003;

    // 0x141f13dda: mov r9, rsi
    r9 = v4918;

    // 0x141f13ddd: xor r9, rdi
    r9 = v5059;

    // 0x141f13de4: mov rcx, r9
    rcx = v5070;

    // 0x141f13deb: mov r10, r9
    r10 = v5070;

    // 0x141f13e0c: sub r15, r8
    r15 = t101;

    // 0x141f13e0f: imul r15, r11
    r15 = t102;

    // 0x141f13e13: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2829;

    // 0x141f13e19: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2937;

    // 0x141f13e20: add r14, r8
    r14 = t103;

    // 0x141f13e23: add r14, r15
    r14 = t104;

    // 0x141f13e30: sub rbx, r14
    rbx = t105;

    // 0x141f13e52: mov r9, r13
    r9 = v4994;

    // 0x141f13e55: xor r9, rdi
    r9 = v5210;

    // 0x141f13e5c: mov rcx, r9
    rcx = v5221;

    // 0x141f13e63: mov r11, r9
    r11 = v5221;

    // 0x141f13ea0: mov rdi, r13
    rdi = v4994;

    // 0x141f13ea3: xor rdi, rdx
    rdi = v5302;

    // 0x141f13eaa: mov rcx, rdi
    rcx = v5313;

    // 0x141f13eb1: mov r9, rdi
    r9 = v5313;

    // 0x141f13ec5: sub r9, r14
    r9 = t106;

    // 0x141f13ec8: sub r9, rbx
    r9 = v5360;

    // 0x141f13ed5: add r10, r9
    r10 = t107;

    // 0x141f13ee4: add rax, r14
    rax = v5159;

    // 0x141f13ef1: sub r13, rax
    r13 = t108;

    // 0x141f13efe: mov r11, r12
    r11 = v4761;

    // 0x141f13f08: mov rcx, r11
    rcx = v5432;

    // 0x141f13f0f: mov r9, r11
    r9 = v5432;

    // 0x141f13f23: mov rax, r12
    rax = v4761;

    // 0x141f13f2d: mov rcx, rax
    rcx = v5472;

    // 0x141f13f34: mov rdx, rax
    rdx = v5472;

    // 0x141f13f66: mov rsi, r12
    rsi = v4761;

    // 0x141f13f70: mov rcx, rsi
    rcx = v5550;

    // 0x141f13f77: mov r9, rsi
    r9 = v5550;

    // 0x141f13f98: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2829;

    // 0x141f13f9c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3025;

    // 0x141f13fc1: mov rdi, r12
    rdi = v4761;

    // 0x141f13fcb: mov rcx, rdi
    rcx = v5661;

    // 0x141f13fd2: mov r11, rdi
    r11 = v5661;

    // 0x141f1400a: mov rsi, r12
    rsi = v4761;

    // 0x141f14014: mov rcx, rsi
    rcx = v5747;

    // 0x141f1401b: mov rdi, rsi
    rdi = v5747;

    // 0x141f1402f: sub rdi, r14
    rdi = t109;

    // 0x141f14032: sub rdi, rbx
    rdi = v5794;

    // 0x141f14035: sub rdi, r10
    rdi = v5802;

    // 0x141f14038: sub rdi, r13
    rdi = v5810;

    // 0x141f14045: add rcx, rdi
    rcx = t110;

    // 0x141f14048: add r8, qword ptr [rbp - 0x50]
    r8 = t111;

    // 0x141f1404c: add r8, r15
    r8 = t112;

    // 0x141f1404f: add r8, qword ptr [rbp - 0x58]
    r8 = v5844;

    // 0x141f14053: add r8, r13
    r8 = v5852;

    // 0x141f14060: add rax, r8
    rax = t113;

    // 0x141f14067: add rax, rcx
    rax = v5870;

    // 0x141f1406a: mov rbx, rax
    rbx = v5882;

    // 0x141f1407b: mov r11, qword ptr [rbp - 0x18]
    r11 = v2829;

    // 0x141f14099: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4722;

    // 0x141f1409d: mov rdx, rdi
    rdx = v5926;

    // 0x141f140a0: imul rdx, rsi
    rdx = t114;

    // 0x141f140a7: imul rsi, rdi
    rsi = t115;

    // 0x141f140b5: imul rdi, r8
    rdi = t116;

    // 0x141f140b9: mov rax, qword ptr [rbp - 0x38]
    rax = v4735;

    // 0x141f140ce: lea r8, [rax + rdx]
    r8 = t117;

    // 0x141f140d2: add rcx, r8
    rcx = t118;

    // 0x141f140d5: mov rax, qword ptr [rbp - 0x78]
    rax = v4629;

    // 0x141f140d9: imul rcx, rax
    rcx = v5969;

    // 0x141f140dd: sub rdx, rcx
    rdx = t119;

    // 0x141f140e0: add r10, rdx
    r10 = t120;

    // 0x141f140f0: add rdx, r8
    rdx = t121;

    // 0x141f140f3: imul r10, qword ptr [rbp - 0x20]
    r10 = t122;

    // 0x141f140f8: sub rdx, rcx
    rdx = t123;

    // 0x141f140fb: add rcx, r10
    rcx = t124;

    // 0x141f140fe: sub rdx, r10
    rdx = t125;

    // 0x141f1410b: add r8, rdx
    r8 = t126;

    // 0x141f1410e: or r9, qword ptr [rbp - 0x60]
    r9 = v5617;

    // 0x141f14112: add rdi, rcx
    rdi = t127;

    // 0x141f14115: sub rsi, rcx
    rsi = t128;

    // 0x141f14118: mov r13, qword ptr [rbp - 0x68]
    r13 = v5177;

    // 0x141f14120: add rdi, r8
    rdi = v6061;

    // 0x141f14123: sub rsi, r8
    rsi = v6069;

    // 0x141f14126: mov rdx, r9
    rdx = v6054;

    // 0x141f14129: or rdx, qword ptr [rbp - 0x10]
    rdx = v5284;

    // 0x141f14131: add rsi, rdi
    rsi = v6083;

    // 0x141f14134: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3974;

    // 0x141f1413b: sub r12, rcx
    r12 = t129;

    // 0x141f14142: add r12, rcx
    r12 = v6120;

    // 0x141f14145: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4805;

    // 0x141f14149: or rdi, qword ptr [rbp - 0x88]
    rdi = t130;

    // 0x141f14150: mov rcx, rdx
    rcx = v6101;

    // 0x141f14153: or rcx, r13
    rcx = v6077;

    // 0x141f14156: or rdi, qword ptr [rbp - 0x90]
    rdi = t131;

    // 0x141f1415d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2673;

    // 0x141f1416f: mov r12, rdi
    r12 = v6167;

    // 0x141f14172: setne bl
    rbx = t132;

    // 0x141f14175: mov r14b, byte ptr [rbp - 2]
    r14 = t133;

    // 0x141f14179: or bl, r14b
    rbx = t132;

    // 0x141f14186: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3049;

    // 0x141f1418a: mov r8, rsi
    r8 = v6217;

    // 0x141f14191: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3473;

    // 0x141f14198: lea r10, [r15 + r8]
    r10 = v6225;

    // 0x141f1419c: imul r10, rax
    r10 = v6227;

    // 0x141f141a3: movzx eax, bl
    rax = t134;

    // 0x141f141a6: and r11d, eax
    r11 = t135;

    // 0x141f141a9: or r11, rcx
    r11 = v6240;

    // 0x141f141b6: imul rbx, r11
    rbx = t136;

    // 0x141f141c4: add r11, rbx
    r11 = t137;

    // 0x141f141c7: imul r11, qword ptr [rbp - 0xb8]
    r11 = t138;

    // 0x141f141fd: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4832;

    // 0x141f14201: imul r15, rbx
    r15 = t139;

    // 0x141f14205: add r10, r15
    r10 = t140;

    // 0x141f14208: sub r8, r15
    r8 = t141;

    // 0x141f1420b: add rsi, r10
    rsi = v6336;

    // 0x141f1420e: sub rdi, r10
    rdi = t142;

    // 0x141f14215: add rsi, r8
    rsi = v6352;

    // 0x141f14218: sub rdi, r8
    rdi = v6360;

    // 0x141f1421f: add rdi, rsi
    rdi = v6372;

    // 0x141f14238: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4748;

    // 0x141f1423f: sub rdx, rdi
    rdx = t143;

    // 0x141f1424c: add r8, rdx
    r8 = t144;

    // 0x141f1424f: mov dl, byte ptr [rbp - 1]
    rdx = t145;

    // 0x141f14252: or dl, r14b
    rdx = t145;

    // 0x141f1425c: and r10b, al
    r10 = t146;

    // 0x141f1425f: movzx esi, r10b
    rsi = t147;

    // 0x141f14263: or rsi, rcx
    rsi = v6462;

    // 0x141f14266: imul rsi, r8
    rsi = t148;

    // 0x141f14277: add rcx, rsi
    rcx = v6471;

    // 0x141f1428c: add rcx, qword ptr [rbp - 0x50]
    rcx = t149;

    // 0x141f14290: mov rax, qword ptr [rbp - 0x28]
    rax = v4960;

    // 0x141f14294: imul rax, rbx
    rax = t150;

    // 0x141f14298: add rcx, rax
    rcx = t151;

    // 0x141f142a6: or rdx, rbx
    rdx = v6330;

    // 0x141f142b3: imul r8, rdx
    r8 = t152;

    // 0x141f142c1: imul rcx, rdx
    rcx = t153;

    // 0x141f142cf: add rdx, rcx
    rdx = t154;

    // 0x141f142d6: sub rcx, rdx
    rcx = v6561;

    // 0x141f142e3: add rsi, rcx
    rsi = t155;

    // 0x141f142eb: sub rcx, rsi
    rcx = v6579;

    // 0x141f142f8: add rdi, rcx
    rdi = t156;

    // 0x141f142ff: mov rcx, r8
    rcx = v6555;

    // 0x141f14302: add rcx, qword ptr [rbp - 0x38]
    rcx = t157;

    // 0x141f14306: add rcx, rdx
    rcx = v6625;

    // 0x141f14309: add rcx, rsi
    rcx = v6633;

    // 0x141f1430c: add rcx, rdi
    rcx = v6641;

    // 0x141f1430f: mov rdx, rcx
    rdx = v6649;

    // 0x141f1431c: add rcx, rdx
    rcx = t158;

    // 0x141f1431f: add rcx, qword ptr [rbp - 0x30]
    rcx = t159;

    // 0x141f1432a: pop rbp
    rbp = v2057;

    // 0x140480c88: mov rsp, r12
    rsp = v6202;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6112;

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
    rsi = v6134;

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
    rax = v6392;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6485;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140480c98: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee77 = t167;
    *(uint8_t*)0x7fff001fee76 = t168;
    *(uint8_t*)0x7fff001fee75 = t169;
    *(uint8_t*)0x7fff001fee74 = t170;
    *(uint8_t*)0x7fff001fee73 = t171;
    *(uint8_t*)0x7fff001fee72 = t172;
    *(uint8_t*)0x7fff001fee71 = t173;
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
    *(uint8_t*)0x7fff001fee97 = t174;
    *(uint8_t*)0x7fff001fee96 = t175;
    *(uint8_t*)0x7fff001fee95 = t176;
    *(uint8_t*)0x7fff001fee94 = t177;
    *(uint8_t*)0x7fff001fee93 = t178;
    *(uint8_t*)0x7fff001fee92 = t179;
    *(uint8_t*)0x7fff001fee91 = t180;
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
    *(uint8_t*)0x7fff001feecf = t181;
    *(uint8_t*)0x7fff001feece = t182;
    *(uint8_t*)0x7fff001feecd = t183;
    *(uint8_t*)0x7fff001feecc = t184;
    *(uint8_t*)0x7fff001feecb = t185;
    *(uint8_t*)0x7fff001feeca = t186;
    *(uint8_t*)0x7fff001feec9 = t187;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t188;
    *(uint8_t*)0x7fff001fee26 = t189;
    *(uint8_t*)0x7fff001fee25 = t190;
    *(uint8_t*)0x7fff001fee24 = t191;
    *(uint8_t*)0x7fff001fee23 = t192;
    *(uint8_t*)0x7fff001fee22 = t193;
    *(uint8_t*)0x7fff001fee21 = t194;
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
    *(uint8_t*)0x7fff001fef2f = t195;
    *(uint8_t*)0x7fff001fef2e = t196;
    *(uint8_t*)0x7fff001fef2d = t197;
    *(uint8_t*)0x7fff001fef2c = t198;
    *(uint8_t*)0x7fff001fef2b = t199;
    *(uint8_t*)0x7fff001fef2a = t200;
    *(uint8_t*)0x7fff001fef29 = t201;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t202;
    *(uint8_t*)0x7fff001fef3e = t203;
    *(uint8_t*)0x7fff001fef3d = t204;
    *(uint8_t*)0x7fff001fef3c = t205;
    *(uint8_t*)0x7fff001fef3b = t206;
    *(uint8_t*)0x7fff001fef3a = t207;
    *(uint8_t*)0x7fff001fef39 = t208;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t209;
    *(uint8_t*)0x7fff001fef46 = t210;
    *(uint8_t*)0x7fff001fef45 = t211;
    *(uint8_t*)0x7fff001fef44 = t212;
    *(uint8_t*)0x7fff001fef43 = t213;
    *(uint8_t*)0x7fff001fef42 = t214;
    *(uint8_t*)0x7fff001fef41 = t215;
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
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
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
    *(uint8_t*)0x7fff001fef97 = t223;
    *(uint8_t*)0x7fff001fef96 = t224;
    *(uint8_t*)0x7fff001fef95 = t225;
    *(uint8_t*)0x7fff001fef94 = t226;
    *(uint8_t*)0x7fff001fef93 = t227;
    *(uint8_t*)0x7fff001fef92 = t228;
    *(uint8_t*)0x7fff001fef91 = t229;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t230;
    *(uint8_t*)0x7fff001fef9e = t231;
    *(uint8_t*)0x7fff001fef9d = t232;
    *(uint8_t*)0x7fff001fef9c = t233;
    *(uint8_t*)0x7fff001fef9b = t234;
    *(uint8_t*)0x7fff001fef9a = t235;
    *(uint8_t*)0x7fff001fef99 = t236;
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
    *(uint8_t*)0x7fff001fefb7 = t237;
    *(uint8_t*)0x7fff001fefb6 = t238;
    *(uint8_t*)0x7fff001fefb5 = t239;
    *(uint8_t*)0x7fff001fefb4 = t240;
    *(uint8_t*)0x7fff001fefb3 = t241;
    *(uint8_t*)0x7fff001fefb2 = t242;
    *(uint8_t*)0x7fff001fefb1 = t243;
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

    // 0x1403f0fad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412dc835: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412dc843: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412dc858: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x64;
    *(uint8_t*)0x7fff001fefe6 = 0x88;
    *(uint8_t*)0x7fff001fefe5 = 0x83;
    *(uint8_t*)0x7fff001fefe4 = 0xc;
    *(uint8_t*)0x7fff001fefe3 = 0xf3;
    *(uint8_t*)0x7fff001fefe2 = 0x69;
    *(uint8_t*)0x7fff001fefe1 = 0x28;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141f136e4: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f136ef: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141f136fb: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2816;

    // 0x141f13714: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf24aeaa49378745;

    // 0x141f13717: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f13727: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf24aeaa49378746;

    // 0x141f13730: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2862;

    // 0x141f13773: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc88d7da6a02f75e4;

    // 0x141f1377a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2937;

    // 0x141f1378b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x64;
    *(uint8_t*)0x7fff001fee1e = 0x88;
    *(uint8_t*)0x7fff001fee1d = 0x83;
    *(uint8_t*)0x7fff001fee1c = 0xc;
    *(uint8_t*)0x7fff001fee1b = 0xf3;
    *(uint8_t*)0x7fff001fee1a = 0x69;
    *(uint8_t*)0x7fff001fee19 = 0x28;
    *(uint64_t*)0x7fff001fee18 = v2829;

    // 0x141f137b5: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa3d9c93ea11432ee;

    // 0x141f137be: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3025;

    // 0x141f1381c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3106;

    // 0x141f13876: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1387c: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x286ee6bb;

    // 0x141f138b6: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f138c2: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f138cc: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x1c121f47;

    // 0x141f13927: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3049;

    // 0x141f13987: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f13990: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f139d2: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f139db: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f139f9: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f13a27: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb9;
    *(uint8_t*)0x7fff001fed86 = 0x14;
    *(uint8_t*)0x7fff001fed85 = 0x61;
    *(uint8_t*)0x7fff001fed84 = 0x89;
    *(uint8_t*)0x7fff001fed83 = 0xb3;
    *(uint8_t*)0x7fff001fed82 = 0x63;
    *(uint8_t*)0x7fff001fed81 = 0xb;
    *(uint64_t*)0x7fff001fed80 = v3946;

    // 0x141f13aed: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t244;
    *(uint8_t*)0x7fff001fed96 = t245;
    *(uint8_t*)0x7fff001fed95 = t246;
    *(uint8_t*)0x7fff001fed94 = t247;
    *(uint8_t*)0x7fff001fed93 = t248;
    *(uint8_t*)0x7fff001fed92 = t249;
    *(uint8_t*)0x7fff001fed91 = t250;
    *(uint64_t*)0x7fff001fed90 = v3974;

    // 0x141f13b26: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0xb7;
    *(uint8_t*)0x7fff001fed8e = 0x4;
    *(uint8_t*)0x7fff001fed8d = 0x87;
    *(uint8_t*)0x7fff001fed8c = 0xd1;
    *(uint8_t*)0x7fff001fed8b = 0xe8;
    *(uint8_t*)0x7fff001fed8a = 0x6e;
    *(uint8_t*)0x7fff001fed89 = 0xe6;
    *(uint64_t*)0x7fff001fed88 = v3473;

    // 0x141f13b7c: cmp r9, rax
    *(bytes<0>*)<sym> = t251;

    // 0x141f13baf: and r14d, ebx
    *(bytes<0>*)<sym> = t252;

    // 0x141f13c21: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t253;
    *(uint8_t*)0x7fff001feda6 = t254;
    *(uint8_t*)0x7fff001feda5 = t255;
    *(uint8_t*)0x7fff001feda4 = t256;
    *(uint8_t*)0x7fff001feda3 = t257;
    *(uint8_t*)0x7fff001feda2 = t258;
    *(uint8_t*)0x7fff001feda1 = t259;
    *(uint64_t*)0x7fff001feda0 = v4527;

    // 0x141f13c42: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t260;
    *(uint8_t*)0x7fff001fedae = t261;
    *(uint8_t*)0x7fff001fedad = t262;
    *(uint8_t*)0x7fff001fedac = t263;
    *(uint8_t*)0x7fff001fedab = t264;
    *(uint8_t*)0x7fff001fedaa = t265;
    *(uint8_t*)0x7fff001feda9 = t266;
    *(uint64_t*)0x7fff001feda8 = v4567;

    // 0x141f13c53: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t267;
    *(uint8_t*)0x7fff001fede6 = t268;
    *(uint8_t*)0x7fff001fede5 = t269;
    *(uint8_t*)0x7fff001fede4 = t270;
    *(uint8_t*)0x7fff001fede3 = t271;
    *(uint8_t*)0x7fff001fede2 = t272;
    *(uint8_t*)0x7fff001fede1 = t273;
    *(uint64_t*)0x7fff001fede0 = v4591;

    // 0x141f13c60: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x32;

    // 0x141f13c6d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4629;

    // 0x141f13cbf: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t274;
    *(uint8_t*)0x7fff001fedc6 = t275;
    *(uint8_t*)0x7fff001fedc5 = t276;
    *(uint8_t*)0x7fff001fedc4 = t277;
    *(uint8_t*)0x7fff001fedc3 = t278;
    *(uint8_t*)0x7fff001fedc2 = t279;
    *(uint8_t*)0x7fff001fedc1 = t280;
    *(uint64_t*)0x7fff001fedc0 = v4722;

    // 0x141f13cca: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v4735;

    // 0x141f13cd5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t281;
    *(uint8_t*)0x7fff001fed9e = t282;
    *(uint8_t*)0x7fff001fed9d = t283;
    *(uint8_t*)0x7fff001fed9c = t284;
    *(uint8_t*)0x7fff001fed9b = t285;
    *(uint8_t*)0x7fff001fed9a = t286;
    *(uint8_t*)0x7fff001fed99 = t287;
    *(uint64_t*)0x7fff001fed98 = v4748;

    // 0x141f13ce7: mov qword ptr [r15 + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x4;
    *(uint8_t*)0x7fff001ff00d = 0x87;
    *(uint8_t*)0x7fff001ff00c = 0xd1;
    *(uint8_t*)0x7fff001ff00b = 0xe8;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xe6;
    *(uint64_t*)0x7fff001ff008 = v4261;

    // 0x141f13d08: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t288;
    *(uint8_t*)0x7fff001fedb6 = t289;
    *(uint8_t*)0x7fff001fedb5 = t290;
    *(uint8_t*)0x7fff001fedb4 = t291;
    *(uint8_t*)0x7fff001fedb3 = t292;
    *(uint8_t*)0x7fff001fedb2 = t293;
    *(uint8_t*)0x7fff001fedb1 = t294;
    *(uint64_t*)0x7fff001fedb0 = v4805;

    // 0x141f13d15: movzx ecx, cl
    *(bytes<0>*)<sym> = t295;
    *(bytes<0>*)<sym> = t296;

    // 0x141f13d18: and esi, ecx
    *(bytes<0>*)<sym> = t297;

    // 0x141f13d1d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t298;
    *(uint8_t*)0x7fff001fee16 = t299;
    *(uint8_t*)0x7fff001fee15 = t300;
    *(uint8_t*)0x7fff001fee14 = t301;
    *(uint8_t*)0x7fff001fee13 = t302;
    *(uint8_t*)0x7fff001fee12 = t303;
    *(uint8_t*)0x7fff001fee11 = t304;
    *(uint64_t*)0x7fff001fee10 = v4832;

    // 0x141f13d86: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t305;
    *(uint8_t*)0x7fff001fee0e = t306;
    *(uint8_t*)0x7fff001fee0d = t307;
    *(uint8_t*)0x7fff001fee0c = t308;
    *(uint8_t*)0x7fff001fee0b = t309;
    *(uint8_t*)0x7fff001fee0a = t310;
    *(uint8_t*)0x7fff001fee09 = t311;
    *(uint64_t*)0x7fff001fee08 = v4960;

    // 0x141f13e37: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5177;

    // 0x141f13e81: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe41f6334d62df28b;

    // 0x141f13e92: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5284;

    // 0x141f13ee0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5390;

    // 0x141f13fa6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5617;

    // 0x141f13ff3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2bb0aab25cde41eb;

    // 0x141f1406d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t312;
    *(uint8_t*)0x7fff001fee06 = t313;
    *(uint8_t*)0x7fff001fee05 = t314;
    *(uint8_t*)0x7fff001fee04 = t315;
    *(uint8_t*)0x7fff001fee03 = t316;
    *(uint8_t*)0x7fff001fee02 = t317;
    *(uint8_t*)0x7fff001fee01 = t318;
    *(uint64_t*)0x7fff001fee00 = v5882;

    // 0x141f14161: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t319;
    *(uint8_t*)0x7fff001fee46 = t320;
    *(uint8_t*)0x7fff001fee45 = t321;
    *(uint8_t*)0x7fff001fee44 = t322;
    *(uint8_t*)0x7fff001fee43 = t323;
    *(uint8_t*)0x7fff001fee42 = t324;
    *(uint8_t*)0x7fff001fee41 = t325;
    *(uint64_t*)0x7fff001fee40 = v5890;

    // 0x141f14164: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v6112;

    // 0x141f14168: mov qword ptr [rdi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
    *(uint64_t*)0x7fff001feec8 = v6134;

    // 0x141f141a3: movzx eax, bl
    *(bytes<0>*)<sym> = t340;
    *(bytes<0>*)<sym> = t341;

    // 0x141f141a6: and r11d, eax
    *(bytes<0>*)<sym> = t342;

    // 0x141f141cf: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t343;
    *(uint8_t*)0x7fff001feeee = t344;
    *(uint8_t*)0x7fff001feeed = t345;
    *(uint8_t*)0x7fff001feeec = t346;
    *(uint8_t*)0x7fff001feeeb = t347;
    *(uint8_t*)0x7fff001feeea = t348;
    *(uint8_t*)0x7fff001feee9 = t349;
    *(uint64_t*)0x7fff001feee8 = v6270;

    // 0x141f14222: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t350;
    *(uint8_t*)0x7fff001fef36 = t351;
    *(uint8_t*)0x7fff001fef35 = t352;
    *(uint8_t*)0x7fff001fef34 = t353;
    *(uint8_t*)0x7fff001fef33 = t354;
    *(uint8_t*)0x7fff001fef32 = t355;
    *(uint8_t*)0x7fff001fef31 = t356;
    *(uint64_t*)0x7fff001fef30 = v6392;

    // 0x141f1425f: movzx esi, r10b
    *(bytes<0>*)<sym> = t357;
    *(bytes<0>*)<sym> = t358;

    // 0x141f1427a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
    *(uint64_t*)0x7fff001fefb0 = v6485;

    // 0x141f1429b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t366;
    *(uint8_t*)0x7fff001fefde = t367;
    *(uint8_t*)0x7fff001fefdd = t368;
    *(uint8_t*)0x7fff001fefdc = t369;
    *(uint8_t*)0x7fff001fefdb = t370;
    *(uint8_t*)0x7fff001fefda = t371;
    *(uint8_t*)0x7fff001fefd9 = t372;
    *(uint64_t*)0x7fff001fefd8 = v6520;

    // 0x140480c8b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x140480c90;

    // 0x140480c98: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x140480c9c;

    // 0xb70487d1e86ee6bb: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t373;
    *(uint8_t*)0xb70487d1e86ee6bb = t373;

    // 0xb70487d1e86ee6bd: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t374;
    *(uint8_t*)0xb70487d1e86ee6bb = t374;

    // 0xb70487d1e86ee6bf: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t375;
    *(uint8_t*)0xb70487d1e86ee6bb = t375;

    // 0xb70487d1e86ee6c1: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t376;
    *(uint8_t*)0xb70487d1e86ee6bb = t376;

    // 0xb70487d1e86ee6c3: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t377;
    *(uint8_t*)0xb70487d1e86ee6bb = t377;

    // 0xb70487d1e86ee6c5: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t378;
    *(uint8_t*)0xb70487d1e86ee6bb = t378;

    // 0xb70487d1e86ee6c7: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t379;
    *(uint8_t*)0xb70487d1e86ee6bb = t379;

    // 0xb70487d1e86ee6c9: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t380;
    *(uint8_t*)0xb70487d1e86ee6bb = t380;

    // 0xb70487d1e86ee6cb: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t381;
    *(uint8_t*)0xb70487d1e86ee6bb = t381;

    // 0xb70487d1e86ee6cd: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t382;
    *(uint8_t*)0xb70487d1e86ee6bb = t382;

    // 0xb70487d1e86ee6cf: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t383;
    *(uint8_t*)0xb70487d1e86ee6bb = t383;

    // 0xb70487d1e86ee6d1: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t384;
    *(uint8_t*)0xb70487d1e86ee6bb = t384;

    // 0xb70487d1e86ee6d3: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t385;
    *(uint8_t*)0xb70487d1e86ee6bb = t385;

    // 0xb70487d1e86ee6d5: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t386;
    *(uint8_t*)0xb70487d1e86ee6bb = t386;

    // 0xb70487d1e86ee6d7: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t387;
    *(uint8_t*)0xb70487d1e86ee6bb = t387;

    // 0xb70487d1e86ee6d9: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t388;
    *(uint8_t*)0xb70487d1e86ee6bb = t388;

    // 0xb70487d1e86ee6db: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t389;
    *(uint8_t*)0xb70487d1e86ee6bb = t389;

    // 0xb70487d1e86ee6dd: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t390;
    *(uint8_t*)0xb70487d1e86ee6bb = t390;

    // 0xb70487d1e86ee6df: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t391;
    *(uint8_t*)0xb70487d1e86ee6bb = t391;

    // 0xb70487d1e86ee6e1: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t392;
    *(uint8_t*)0xb70487d1e86ee6bb = t392;

    // 0xb70487d1e86ee6e3: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t393;
    *(uint8_t*)0xb70487d1e86ee6bb = t393;

    // 0xb70487d1e86ee6e5: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t394;
    *(uint8_t*)0xb70487d1e86ee6bb = t394;

    // 0xb70487d1e86ee6e7: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t395;
    *(uint8_t*)0xb70487d1e86ee6bb = t395;

    // 0xb70487d1e86ee6e9: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t396;
    *(uint8_t*)0xb70487d1e86ee6bb = t396;

    // 0xb70487d1e86ee6eb: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t397;
    *(uint8_t*)0xb70487d1e86ee6bb = t397;

    // 0xb70487d1e86ee6ed: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t398;
    *(uint8_t*)0xb70487d1e86ee6bb = t398;

    // 0xb70487d1e86ee6ef: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t399;
    *(uint8_t*)0xb70487d1e86ee6bb = t399;

    // 0xb70487d1e86ee6f1: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t400;
    *(uint8_t*)0xb70487d1e86ee6bb = t400;

    // 0xb70487d1e86ee6f3: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t401;
    *(uint8_t*)0xb70487d1e86ee6bb = t401;

    // 0xb70487d1e86ee6f5: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t402;
    *(uint8_t*)0xb70487d1e86ee6bb = t402;

    // 0xb70487d1e86ee6f7: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t403;
    *(uint8_t*)0xb70487d1e86ee6bb = t403;

    // 0xb70487d1e86ee6f9: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t404;
    *(uint8_t*)0xb70487d1e86ee6bb = t404;

    // 0xb70487d1e86ee6fb: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t405;
    *(uint8_t*)0xb70487d1e86ee6bb = t405;

    // 0xb70487d1e86ee6fd: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t406;
    *(uint8_t*)0xb70487d1e86ee6bb = t406;

    // 0xb70487d1e86ee6ff: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t407;
    *(uint8_t*)0xb70487d1e86ee6bb = t407;

    // 0xb70487d1e86ee701: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t408;
    *(uint8_t*)0xb70487d1e86ee6bb = t408;

    // 0xb70487d1e86ee703: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t409;
    *(uint8_t*)0xb70487d1e86ee6bb = t409;

    // 0xb70487d1e86ee705: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t410;
    *(uint8_t*)0xb70487d1e86ee6bb = t410;

    // 0xb70487d1e86ee707: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t411;
    *(uint8_t*)0xb70487d1e86ee6bb = t411;

    // 0xb70487d1e86ee709: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t412;
    *(uint8_t*)0xb70487d1e86ee6bb = t412;

    // 0xb70487d1e86ee70b: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t413;
    *(uint8_t*)0xb70487d1e86ee6bb = t413;

    // 0xb70487d1e86ee70d: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t414;
    *(uint8_t*)0xb70487d1e86ee6bb = t414;

    // 0xb70487d1e86ee70f: add byte ptr [rax], al
    *(uint8_t*)0xb70487d1e86ee6bb = t415;
    *(uint8_t*)0xb70487d1e86ee6bb = t415;
```
